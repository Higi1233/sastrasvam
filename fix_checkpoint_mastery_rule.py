#!/usr/bin/env python3
r"""
Śāstrasvam — Exact Checkpoint Counting Rule (Match VakYatra / VerbaVia)
=======================================================================
Fixes the bug where clicking Good (3) the FIRST time (1/2 toward Mastery)
immediately incremented the 10-card / 15-question Checkpoint Exam counter.

Exact Rule Now Enforced Across All 6 Decks (/dhatu, /avyaya, /tin, /sup, /krt, /taddhita):
  • 1st Good on an unmastered card (0/2 -> 1/2): NOT yet mastered -> NOT counted (0).
  • 2nd Good on a 1/2-Good card   (1/2 -> 2/2): Newly mastered    -> COUNTED (+1/10).
  • Easy on an unmastered card    (0/2 or 1/2 -> Mastered): Newly mastered -> COUNTED (+1/10).
  • Good or Easy on an ALREADY-MASTERED card: Review only         -> NOT counted (0).
  • Again or Hard: Mastery reset to 0/2, removed from current uncompleted checkpoint
    cycle if present, queued for 2× Recovery & Day+1 Error Log.
  • Startup sanitizer automatically strips any stale 1/2-Good cards left in
    checkpointCards from before this fix while preserving newly-mastered cycle cards.

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\fix_checkpoint_mastery_rule.py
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
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\fix_checkpoint_mastery_rule.py")


def patch_anti_procrastination(root: Path) -> None:
    p = root / "anti_procrastination.js"
    js = read_norm(p)

    # 1. Fix sanitizeAllDecks(): keep newly-mastered cards in active checkpointCards,
    #    strip any non-mastered (e.g. stale 1/2-Good) cards from checkpointCards!
    old_san = """      // Deduplicate checkpointCards and strip any already-mastered cards unless checkpoint is already triggered
      const seen = new Set();
      const cleaned = [];
      for (const cid of ds.checkpointCards) {
        if (!cid || seen.has(cid)) continue;
        seen.add(cid);
        if (!ds.pendingCheckpoint && ds.srs[cid] && isCardMastered(ds.srs[cid])) continue;
        cleaned.push(cid);
      }"""

    new_san = """      // Deduplicate checkpointCards and remove any unmastered (e.g. 1/2-Good) cards from active cycle
      const seen = new Set();
      const cleaned = [];
      for (const cid of ds.checkpointCards) {
        if (!cid || seen.has(cid)) continue;
        seen.add(cid);
        if (!ds.pendingCheckpoint && !isCardMastered(ds.srs[cid])) continue;
        cleaned.push(cid);
      }"""

    if old_san in js:
        js = js.replace(old_san, new_san, 1)

    # 2. Fix gradeCard(): count toward checkpoint ONLY when (!wasAlreadyMastered && isNowMastered)!
    # Match either the post-worldclass gradeCard or the pre-worldclass gradeCard cleanly.
    grade_block_re = re.compile(
        r"""    const ds = state\.decks\[deck\];
    const prev = ds\.srs\[cardId\];
    const wasAlreadyMastered = wasCardMasteredBeforeGrade\(deck, cardId, prev\);
    ds\.srs\[cardId\] = computeNextSrs\(prev, grade\);

    const isGoodEasy = grade === "good" \|\| grade === "easy";
    recordDailyActivity\(isGoodEasy\);

    let countedForCheckpoint = false;.*?    lastGradeMeta = \{.*?    \};""",
        re.S,
    )

    new_grade_block = """    const ds = state.decks[deck];
    const prev = ds.srs[cardId];
    const wasAlreadyMastered = wasCardMasteredBeforeGrade(deck, cardId, prev);
    ds.srs[cardId] = computeNextSrs(prev, grade);
    const isNowMastered = isCardMastered(ds.srs[cardId]);
    const newlyMastered = !wasAlreadyMastered && isNowMastered;

    const isGoodEasy = grade === "good" || grade === "easy";
    recordDailyActivity(isGoodEasy);

    let countedForCheckpoint = false;
    if (grade === "again" || grade === "hard") {
      // If card was counted earlier in this same uncompleted cycle, remove it so checkpointCount stays exact
      const cpIdx = ds.checkpointCards.indexOf(cardId);
      if (cpIdx >= 0 && !ds.pendingCheckpoint) {
        ds.checkpointCards.splice(cpIdx, 1);
        ds.checkpointCount = ds.checkpointCards.length;
      }
      enqueueRecovery(deck, cardId, `flashcard_${grade}`);
      logError(deck, cardId, `flashcard_${grade}`, grade === "again" ? "blackout" : "hesitation", null);
      window.SastrasvamWC?.sfx?.miss?.();
    } else if (newlyMastered) {
      // STRICT RULE (VakYatra / VerbaVia parity): ONLY cards newly crossing into Mastered
      // (2nd Good or 1st Easy) count +1/10 toward the 15-Q Checkpoint Exam!
      if (!ds.checkpointCards.includes(cardId)) {
        ds.checkpointCards.push(cardId);
        ds.checkpointCount = ds.checkpointCards.length;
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
      window.SastrasvamWC?.sfx?.mastered?.();
    } else {
      // Either 1st Good (1/2 toward Mastery, not yet mastered) OR reviewing an already-mastered card:
      // NEVER increments the 15-Q Checkpoint counter!
      window.SastrasvamWC?.sfx?.good?.();
    }

    lastGradeMeta = {
      deck,
      cardId,
      grade,
      wasAlreadyMastered,
      isNowMastered,
      newlyMastered,
      countedForCheckpoint,
      ts: Date.now(),
    };"""

    if "const newlyMastered = !wasAlreadyMastered && isNowMastered;" not in js:
        m = grade_block_re.search(js)
        assert m, "Could not locate gradeCard() body in anti_procrastination.js"
        js = js[: m.start()] + new_grade_block + js[m.end() :]

    # 3. Make inline button hints crystal clear on when +1 Checkpoint triggers
    js = js.replace(
        'const goodMasteryHint = curMastered ? "Review only" : (curStreak >= 1 ? "2/2 ★ Master" : "1/2 Good");',
        'const goodMasteryHint = curMastered ? "Review only" : (curStreak >= 1 ? "2/2 ★ Master (+1 CP)" : "1/2 Good");',
    )
    js = js.replace(
        'const easyMasteryHint = curMastered ? "Review only" : "★ Master";',
        'const easyMasteryHint = curMastered ? "Review only" : "★ Master (+1 CP)";',
    )
    js = js.replace(
        "You completed ${CHECKPOINT_TARGET} Good/Easy cards!",
        "You mastered ${CHECKPOINT_TARGET} new cards!",
    )

    p.write_text(js, encoding="utf-8")
    print("anti_procrastination.js: enforced strict newly-mastered-only checkpoint counting (1st Good = 0, 2nd Good / 1st Easy = +1, Already Mastered = 0)")


def patch_sastrasvam_peak(root: Path) -> None:
    p = root / "sastrasvam_peak.js"
    if not p.exists():
        return
    js = read_norm(p)

    old_toast = """        if (sameAction && meta.wasAlreadyMastered && (g === "easy" || g === "good")) {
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

    new_toast = """        if (sameAction && meta.wasAlreadyMastered && (g === "easy" || g === "good")) {
          showToast("Reviewed mastered card · Not counted toward 15-Q Checkpoint", "ok");
        } else if (g === "easy") {
          const cpTxt = sameAction && meta.countedForCheckpoint ? "+1/10 Checkpoint" : "Mastered";
          showToast(`Graded EASY · Mastered! (${cpTxt})`, "ok");
        } else if (g === "good") {
          const isM = ap && ap.isCardMastered(rec);
          if (isM) {
            const cpTxt = sameAction && meta.countedForCheckpoint ? "+1/10 Checkpoint" : "Already counted";
            showToast(`Graded GOOD · 2/2 Mastered! (${cpTxt})`, "ok");
          } else {
            showToast("Graded GOOD · 1/2 toward Mastery (1 more Good or Easy to count)", "ok");
          }
        } else {
          showToast(`Graded ${g.toUpperCase()} · Mastery reset to 0/2 · Queued for 2× Recovery`, "warn");
        }"""

    if old_toast in js:
        js = js.replace(old_toast, new_toast, 1)
        p.write_text(js, encoding="utf-8")
        print("sastrasvam_peak.js: updated 1st-Good toast to reflect 1/2 progress without +1 Checkpoint")
    elif "1 more Good or Easy to count" in js:
        print("sastrasvam_peak.js: already updated")
    else:
        print("sastrasvam_peak.js: toast pattern not found (skipped)")


def patch_grammar_decks(root: Path) -> None:
    p = root / "grammar_decks.js"
    if not p.exists():
        return
    js = read_norm(p)

    js = js.replace(
        'const goodHint = info.mastered ? "Review only" : (info.streak >= 1 ? "2/2 ★ Master" : "1/2 Good");',
        'const goodHint = info.mastered ? "Review only" : (info.streak >= 1 ? "2/2 ★ Master (+1 CP)" : "1/2 Good");',
    )
    js = js.replace(
        'const easyHint = info.mastered ? "Review only" : "★ Master";',
        'const easyHint = info.mastered ? "Review only" : "★ Master (+1 CP)";',
    )

    old_gd = """        if (sameAction && meta.wasAlreadyMastered && (grade === "easy" || grade === "good")) {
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
        }"""

    new_gd = """        if (sameAction && meta.wasAlreadyMastered && (grade === "easy" || grade === "good")) {
          window.SastrasvamToast("Reviewed mastered card · Not counted toward 15-Q Checkpoint", "ok");
        } else if (grade === "easy") {
          const cpTxt = sameAction && meta.countedForCheckpoint ? "+1/10 Checkpoint" : "Mastered";
          window.SastrasvamToast(`Graded EASY · Mastered! (${cpTxt})`, "ok");
        } else if (grade === "good") {
          const isM = ap.isCardMastered && ap.isCardMastered(rec);
          if (isM) {
            const cpTxt = sameAction && meta.countedForCheckpoint ? "+1/10 Checkpoint" : "Already counted";
            window.SastrasvamToast(`Graded GOOD · 2/2 Mastered! (${cpTxt})`, "ok");
          } else {
            window.SastrasvamToast("Graded GOOD · 1/2 toward Mastery (1 more Good or Easy to count)", "ok");
          }
        } else {
          window.SastrasvamToast(`Graded ${grade.toUpperCase()} · Mastery reset to 0/2 · Queued for 2× Recovery`, "warn");
        }"""

    if old_gd in js:
        js = js.replace(old_gd, new_gd, 1)
    p.write_text(js, encoding="utf-8")
    print("grammar_decks.js: updated Good/Easy hints & toasts across /tin, /sup, /krt, /taddhita")


def patch_worldclass(root: Path) -> None:
    p = root / "sastrasvam_worldclass.js"
    if not p.exists():
        return
    js = read_norm(p)
    old_txt = "• <strong>Already-mastered cards</strong> rated Good/Easy update SM-2 intervals quietly and are <strong>never counted</strong> toward the 15-question Checkpoint Exam.<br>"
    new_txt = "• <strong>Only newly mastered cards</strong> (2nd Good or 1st Easy) count +1/10 toward the 15-question Checkpoint Exam — a 1st Good (1/2) or reviewing an already-mastered card <strong>never</strong> increments it.<br>"
    if old_txt in js:
        js = js.replace(old_txt, new_txt, 1)
        p.write_text(js, encoding="utf-8")
        print("sastrasvam_worldclass.js: updated Mastery Criteria cheat-sheet")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 46)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        p.write_text(sw, encoding="utf-8")
        print(f"sw.js: ensured cache sastrasvam-v{next_v}")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")
    patch_anti_procrastination(root)
    patch_sastrasvam_peak(root)
    patch_grammar_decks(root)
    patch_worldclass(root)
    patch_sw_js(root)
    print("\nDONE! Now a 1st Good (1/2) does NOT count toward the 15-Q Checkpoint — only newly mastered cards (2nd Good or 1st Easy) count.")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "Count checkpoint +1 only when card becomes newly mastered (2nd Good or 1st Easy), never on 1st Good or already-mastered"')
    print("  git push")


if __name__ == "__main__":
    main()
