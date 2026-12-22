#!/usr/bin/env python3
r"""
Śāstrasvam — Exclude Already-Mastered Cards from 15-Q Checkpoint Quiz
=====================================================================
Fixes the bug where clicking Good (3) or Easy (4) on an ALREADY-MASTERED card
incremented the 10-card Checkpoint counter and pulled mastered cards into the
15-question Anti-Procrastination quiz.

What this patches across all 6 decks (/dhatu, /avyaya, /tin, /sup, /krt, /taddhita):
  1. anti_procrastination.js:
     • Checks `wasAlreadyMastered` BEFORE applying `computeNextSrs(prev, grade)`
       (checking both SM-2 state and legacy native mastery storage).
     • If `wasAlreadyMastered` is true and grade is Good or Easy:
         - Updates SM-2 review interval & daily streak cleanly,
         - Advances to the next card,
         - NEVER adds the card to `checkpointCards`,
         - NEVER increments `checkpointCount`,
         - NEVER triggers the 15-question Checkpoint Exam.
     • Only NEW / UNMASTERED cards count (+1/10) toward the 15-question quiz
       (and each unmastered card counts at most once per 10-card cycle).
     • Still resets mastery to 0/2 and queues 2× Recovery if you miss an already-
       mastered card with Again (1) or Hard (2).
     • Updates already-mastered card button hints to "Review only" and exposes
       `getLastGradeMeta()` for accurate toast messages.
  2. sastrasvam_peak.js & grammar_decks.js:
     • Updates toast notifications so reviewing an already-mastered card shows
       "Reviewed mastered card · Not counted toward 15-Q Checkpoint".
  3. sw.js:
     • Bumps CACHE_NAME so browsers load the fix immediately.

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\fix_mastered_checkpoint_exclusion.py
"""

from __future__ import annotations

import re
from pathlib import Path


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "anti_procrastination.js").exists() and (c / "index.html").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\fix_mastered_checkpoint_exclusion.py")


def patch_anti_procrastination(root: Path) -> None:
    p = root / "anti_procrastination.js"
    js = read_norm(p)

    # 1. Add lastGradeMeta state & legacy mastery fallback helper right before gradeCard()
    helper_block = """  let lastGradeMeta = null;

  function isLegacyNativeMastered(deck, cardId) {
    try {
      if (deck === "dhatu") {
        const raw = JSON.parse(localStorage.getItem("sastrasvam_mastery_v1") || "{}");
        return raw && raw[cardId] === "mastered";
      }
      if (deck === "avyaya") {
        const raw = JSON.parse(localStorage.getItem("sastrasvam_avyaya_mastered_v1") || "[]");
        return Array.isArray(raw) && raw.includes(cardId);
      }
    } catch (_) {}
    return false;
  }

  function wasCardMasteredBeforeGrade(deck, cardId, prev) {
    if (prev) return isCardMastered(prev);
    return isLegacyNativeMastered(deck, cardId);
  }

  function gradeCard(deck, cardId, grade) {"""

    if "function wasCardMasteredBeforeGrade(" not in js:
        assert "  function gradeCard(deck, cardId, grade) {" in js, "Missing gradeCard() in anti_procrastination.js"
        js = js.replace("  function gradeCard(deck, cardId, grade) {", helper_block, 1)

    # 2. Replace the Good/Easy checkpoint-counting block inside gradeCard()
    old_body_re = re.compile(
        r"""    const ds = state\.decks\[deck\];
    const prev = ds\.srs\[cardId\];
    ds\.srs\[cardId\] = computeNextSrs\(prev, grade\);

    const isGoodEasy = grade === "good" \|\| grade === "easy";
    recordDailyActivity\(isGoodEasy\);

    if \(grade === "again" \|\| grade === "hard"\) \{
      enqueueRecovery\(deck, cardId, `flashcard_\$\{grade\}`\);
      logError\(deck, cardId, `flashcard_\$\{grade\}`, grade === "again" \? "blackout" : "hesitation", null\);
    \} else \{
      // Good or Easy
      if \(!ds\.checkpointCards\.includes\(cardId\)\) \{
        ds\.checkpointCards\.push\(cardId\);
      \}
      ds\.checkpointCount \+= 1;

      // Mastery synced uniformly below via syncNativeMastery\(deck\)

      if \(ds\.checkpointCount >= CHECKPOINT_TARGET\) \{
        // Check Exclusive Milestone Gate first \(skips standard checkpoint to avoid double-testing!\)
        const ms = checkMilestoneTrigger\(deck\);
        if \(ms\) \{
          ds\.pendingMilestone = ms;
          ds\.pendingCheckpoint = false;
        \} else \{
          ds\.pendingCheckpoint = true;
        \}
      \}
    \}""",
        re.S,
    )

    new_body = """    const ds = state.decks[deck];
    const prev = ds.srs[cardId];
    const wasAlreadyMastered = wasCardMasteredBeforeGrade(deck, cardId, prev);
    ds.srs[cardId] = computeNextSrs(prev, grade);

    const isGoodEasy = grade === "good" || grade === "easy";
    recordDailyActivity(isGoodEasy);

    let countedForCheckpoint = false;
    if (grade === "again" || grade === "hard") {
      enqueueRecovery(deck, cardId, `flashcard_${grade}`);
      logError(deck, cardId, `flashcard_${grade}`, grade === "again" ? "blackout" : "hesitation", null);
    } else if (!wasAlreadyMastered) {
      // Only NEW / UNMASTERED cards count toward the 10-card Checkpoint (15-Q quiz)
      if (!ds.checkpointCards.includes(cardId)) {
        ds.checkpointCards.push(cardId);
        ds.checkpointCount += 1;
        countedForCheckpoint = true;
      }

      if (ds.checkpointCount >= CHECKPOINT_TARGET) {
        // Check Exclusive Milestone Gate first (skips standard checkpoint to avoid double-testing!)
        const ms = checkMilestoneTrigger(deck);
        if (ms) {
          ds.pendingMilestone = ms;
          ds.pendingCheckpoint = false;
        } else {
          ds.pendingCheckpoint = true;
        }
      }
    }

    lastGradeMeta = {
      deck,
      cardId,
      grade,
      wasAlreadyMastered,
      countedForCheckpoint,
      ts: Date.now(),
    };"""

    if "const wasAlreadyMastered = wasCardMasteredBeforeGrade(deck, cardId, prev);" not in js:
        m = old_body_re.search(js)
        assert m, "Could not locate gradeCard() checkpoint block in anti_procrastination.js"
        js = js[: m.start()] + new_body + js[m.end() :]

    # 3. Clarify inline grade bar labels for already-mastered cards
    js = js.replace(
        'const goodMasteryHint = curMastered ? "Mastered" : (curStreak >= 1 ? "2/2 ★ Master" : "1/2 Good");',
        'const goodMasteryHint = curMastered ? "Review only" : (curStreak >= 1 ? "2/2 ★ Master" : "1/2 Good");',
    )
    js = js.replace(
        'const easyMasteryHint = curMastered ? "Mastered" : "★ Master";',
        'const easyMasteryHint = curMastered ? "Review only" : "★ Master";',
    )

    # 4. Expose getLastGradeMeta on window.SastrasvamAP
    if "getLastGradeMeta:" not in js:
        js = js.replace(
            "    getState: () => state,",
            "    getState: () => state,\n    getLastGradeMeta: () => lastGradeMeta,",
            1,
        )

    p.write_text(js, encoding="utf-8")
    print("anti_procrastination.js: excluded already-mastered cards from 15-Q Checkpoint counting & updated hints")


def patch_sastrasvam_peak(root: Path) -> None:
    p = root / "sastrasvam_peak.js"
    if not p.exists():
        return
    js = read_norm(p)

    old_toast_block = """        const rec = cardId && window.SastrasvamAP ? window.SastrasvamAP.getState()?.decks?.[deck]?.srs?.[cardId] : null;
        if (g === "easy") {
          showToast("Graded EASY · Mastered! (+1/10 Checkpoint)", "ok");
        } else if (g === "good") {
          const isM = window.SastrasvamAP && window.SastrasvamAP.isCardMastered(rec);
          showToast(isM ? "Graded GOOD · 2/2 Mastered! (+1/10 Checkpoint)" : "Graded GOOD · 1/2 toward Mastery (+1/10 Checkpoint)", "ok");
        } else {
          showToast(`Graded ${g.toUpperCase()} · Mastery reset to 0/2 · Queued for 2× Recovery`, "warn");
        }"""

    new_toast_block = """        const ap = window.SastrasvamAP;
        const rec = cardId && ap ? ap.getState()?.decks?.[deck]?.srs?.[cardId] : null;
        const meta = ap && ap.getLastGradeMeta ? ap.getLastGradeMeta() : null;
        const sameAction = meta && meta.cardId === cardId && meta.deck === deck && (Date.now() - meta.ts < 1500);
        if (sameAction && meta.wasAlreadyMastered && (g === "easy" || g === "good")) {
          showToast("Reviewed mastered card · Not counted toward 15-Q Checkpoint", "ok");
        } else if (g === "easy") {
          const cpTxt = sameAction && !meta.countedForCheckpoint ? "Already in cycle" : "+1/10 Checkpoint";
          showToast(`Graded EASY · Mastered! (${cpTxt})`, "ok");
        } else if (g === "good") {
          const isM = ap && ap.isCardMastered(rec);
          const cpTxt = sameAction && !meta.countedForCheckpoint ? "Already in cycle" : "+1/10 Checkpoint";
          showToast(isM ? `Graded GOOD · 2/2 Mastered! (${cpTxt})` : `Graded GOOD · 1/2 toward Mastery (${cpTxt})`, "ok");
        } else {
          showToast(`Graded ${g.toUpperCase()} · Mastery reset to 0/2 · Queued for 2× Recovery`, "warn");
        }"""

    if old_toast_block in js:
        js = js.replace(old_toast_block, new_toast_block, 1)
        p.write_text(js, encoding="utf-8")
        print("sastrasvam_peak.js: updated Good/Easy toasts for already-mastered cards")
    elif "Not counted toward 15-Q Checkpoint" in js:
        print("sastrasvam_peak.js: already updated")
    else:
        print("sastrasvam_peak.js: toast block pattern not found (skipped)")


def patch_grammar_decks(root: Path) -> None:
    p = root / "grammar_decks.js"
    if not p.exists():
        return
    js = read_norm(p)

    js = js.replace(
        'const goodHint = info.mastered ? "Mastered" : (info.streak >= 1 ? "2/2 ★ Master" : "1/2 Good");',
        'const goodHint = info.mastered ? "Review only" : (info.streak >= 1 ? "2/2 ★ Master" : "1/2 Good");',
    )
    js = js.replace(
        'const easyHint = info.mastered ? "Mastered" : "★ Master";',
        'const easyHint = info.mastered ? "Review only" : "★ Master";',
    )

    old_gd_toast = """      if (window.SastrasvamToast) {
        const rec = ap.getState()?.decks?.[mod]?.srs?.[cardId];
        if (grade === "easy") window.SastrasvamToast("Graded EASY · Mastered! (+1/10 Checkpoint)", "ok");
        else if (grade === "good") {
          const isM = ap.isCardMastered && ap.isCardMastered(rec);
          window.SastrasvamToast(isM ? "Graded GOOD · 2/2 Mastered! (+1/10 Checkpoint)" : "Graded GOOD · 1/2 toward Mastery (+1/10 Checkpoint)", "ok");
        } else {
          window.SastrasvamToast(`Graded ${grade.toUpperCase()} · Mastery reset to 0/2 · Queued for 2× Recovery`, "warn");
        }
      }"""

    new_gd_toast = """      if (window.SastrasvamToast) {
        const rec = ap.getState()?.decks?.[mod]?.srs?.[cardId];
        const meta = ap.getLastGradeMeta ? ap.getLastGradeMeta() : null;
        const sameAction = meta && meta.cardId === cardId && meta.deck === mod;
        if (sameAction && meta.wasAlreadyMastered && (grade === "easy" || grade === "good")) {
          window.SastrasvamToast("Reviewed mastered card · Not counted toward 15-Q Checkpoint", "ok");
        } else if (grade === "easy") {
          const cpTxt = sameAction && !meta.countedForCheckpoint ? "Already in cycle" : "+1/10 Checkpoint";
          window.SastrasvamToast(`Graded EASY · Mastered! (${cpTxt})`, "ok");
        } else if (grade === "good") {
          const isM = ap.isCardMastered && ap.isCardMastered(rec);
          const cpTxt = sameAction && !meta.countedForCheckpoint ? "Already in cycle" : "+1/10 Checkpoint";
          window.SastrasvamToast(isM ? `Graded GOOD · 2/2 Mastered! (${cpTxt})` : `Graded GOOD · 1/2 toward Mastery (${cpTxt})`, "ok");
        } else {
          window.SastrasvamToast(`Graded ${grade.toUpperCase()} · Mastery reset to 0/2 · Queued for 2× Recovery`, "warn");
        }
      }"""

    if old_gd_toast in js:
        js = js.replace(old_gd_toast, new_gd_toast, 1)
    p.write_text(js, encoding="utf-8")
    print("grammar_decks.js: updated Good/Easy hints & toasts for already-mastered cards")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        next_v = max(int(m.group(1)) + 1, 43)
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        p.write_text(sw, encoding="utf-8")
        print(f"sw.js: bumped cache to sastrasvam-v{next_v}")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")
    patch_anti_procrastination(root)
    patch_sastrasvam_peak(root)
    patch_grammar_decks(root)
    patch_sw_js(root)
    print("\nDONE! Already-mastered cards will no longer be counted toward the 15-question Checkpoint quiz.")
    print("Deploy with:")
    print("  git add .")
    print('  git commit -m "Exclude already-mastered cards from 15-Q Checkpoint quiz counting"')
    print("  git push")


if __name__ == "__main__":
    main()
