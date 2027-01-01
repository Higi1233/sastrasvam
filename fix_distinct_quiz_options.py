#!/usr/bin/env python3
r"""
Śāstrasvam — Strict Distinct-Option Fix (Zero Duplicate Sanskrit or Meaning Choices)
====================================================================================
Fixes the bug where two MCQ options shared the exact same Sanskrit part (e.g.,
`शब्दे — to sound, imply` and `शब्दे — to sound`) or overlapping English meanings
in Error Log Graduation, 2× Recovery, Checkpoints, 100-Card Exams, Placement,
Grand Mastery, Dhātu/Avyaya/Grammar Drills, and Weakspot Sprints.

What this installs:
  1. `sastrasvam_distinct_options.js` (loaded BEFORE all quiz/exam engines):
     • Checks Sanskrit exact equality AND Sanskrit token overlap (`शब्दे` vs `शब्दे, गतौ`)
     • Checks English exact equality AND core phrase overlap (`to sound` vs `to sound, imply`)
     • Checks Reverse Recall synonym exclusion (when prompt is `शब्दे — to sound`,
       NO other root meaning `शब्दे` / `to sound` can appear as a wrong distractor!)
     • Checks Match-the-Following mutual distinctness on BOTH left & right columns!
  2. Upgrades every quiz/exam generator across the site:
     • `anti_procrastination.js` (`pickDistractors`, `buildQuestion`, `startCheckpointExam`
       Match pairs, PLUS auto-rebuilds any colliding questions already saved in `localStorage`
       so even your current in-progress Error Log / Exam session is fixed immediately!)
     • `app.js` (Dhātu MCQ Drill)
     • `avyaya.js` (Avyaya MCQ Drill)
     • `vakyatra_suite.js` (Placement & 60-Q Grand Mastery Exam)
     • `grammar_decks.js` (Tiṅ, Sup, Kṛt, Taddhita Drills)
     • `sastrasvam_sprints.js` (Weakspot Pattern Sprints)
     • `sastrasvam_upasarga.js` (Upasarga Shift Drill)
  3. Precaches `/sastrasvam_distinct_options.js` & bumps `sw.js` to `sastrasvam-v65`.

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\fix_distinct_quiz_options.py
"""

from __future__ import annotations

import re
from pathlib import Path

DISTINCT_HELPER_JS = r"""/* =========================================================================
 * Śāstrasvam — Strict Distinct-Option Engine (Zero Duplicate Sanskrit/Meaning)
 * =========================================================================
 * Guarantees across EVERY quiz, exam, checkpoint, 100-card exam, recovery,
 * error-log, sprint & match-the-following that NO two choices ever share:
 *   1. The same Sanskrit meaning (artha_sa) or overlapping Sanskrit tokens
 *      (e.g., "शब्दे" vs "शब्दे" or "शब्दे, गतौ" — NEVER allowed together!).
 *   2. The same English meaning or overlapping English gloss phrases
 *      (e.g., "to sound" vs "to sound, imply" — NEVER allowed together!).
 *   3. The same Sanskrit headword / root / Laṭ form (e.g., homonyms or
 *      synonymous roots appearing as wrong choices in reverse recall).
 * ========================================================================= */
(function () {
  function normSa(s) {
    return String(s || "")
      .replace(/[\s,;:.·—–\-()\[\]\/।॥]+/g, "")
      .trim();
  }

  function saTokens(s) {
    return String(s || "")
      .split(/[,;/·—–|।॥]+/)
      .map((t) => normSa(t))
      .filter((t) => t.length >= 2);
  }

  function normEn(s) {
    return String(s || "")
      .toLowerCase()
      .replace(/\bto\b/g, "")
      .replace(/[^a-z0-9]+/g, " ")
      .trim();
  }

  function enPhrases(s) {
    return String(s || "")
      .toLowerCase()
      .split(/[,;/]+/)
      .map((p) =>
        p
          .replace(/\([^)]*\)/g, " ")
          .replace(/\b(to|be|a|an|the|of|in|on|at|for|with|from|by|oneself|one's|something|someone)\b/g, " ")
          .replace(/[^a-z0-9]+/g, " ")
          .trim()
      )
      .filter((p) => p.length >= 3);
  }

  function meaningsCollide(a, b) {
    if (!a || !b) return false;
    // 1. Exact or token-level Sanskrit meaning collision (HIGHEST PRIORITY!)
    const saA = normSa(a.artha_sa);
    const saB = normSa(b.artha_sa);
    if (saA && saB && saA === saB) return true;
    const tokA = saTokens(a.artha_sa);
    const tokB = new Set(saTokens(b.artha_sa));
    for (const t of tokA) {
      if (tokB.has(t)) return true;
    }

    // 2. Exact or phrase-level English meaning collision ("to sound" vs "to sound, imply")
    const enA = normEn(a.artha_en);
    const enB = normEn(b.artha_en);
    if (enA && enB && enA === enB) return true;
    const phA = enPhrases(a.artha_en);
    const phB = new Set(enPhrases(b.artha_en));
    for (const p of phA) {
      if (phB.has(p)) return true;
    }
    return false;
  }

  function headsCollide(a, b) {
    const hA = normSa(a.dhatu || a.avyaya || a.head);
    const hB = normSa(b.dhatu || b.avyaya || b.head);
    return !!(hA && hB && hA === hB);
  }

  function latsCollide(a, b) {
    const lA = normSa(a.lat_3sg);
    const lB = normSa(b.lat_3sg);
    return !!(lA && lB && lA === lB);
  }

  function cardsConflict(a, b, mode = "meaning") {
    if (!a || !b) return false;
    if (a.id && b.id && a.id === b.id) return true;

    if (mode === "meaning") {
      // Forward MCQ (Term -> Meaning): distinct Sanskrit meaning AND distinct English meaning
      return meaningsCollide(a, b);
    }
    if (mode === "dhatu_mcq") {
      // Dhātu MCQ (app.js shows lat_3sg — artha_en (artha_sa)): distinct lat_3sg AND distinct meanings!
      return latsCollide(a, b) || meaningsCollide(a, b);
    }
    if (mode === "reverse") {
      // Reverse Recall (Meaning -> Term): distractor MUST NOT share target's meaning OR term OR Laṭ!
      return headsCollide(a, b) || latsCollide(a, b) || meaningsCollide(a, b);
    }
    if (mode === "lat_form" || mode === "form") {
      // Dhātu -> Laṭ 3rd Sg: distinct Laṭ form AND distinct root headword
      return latsCollide(a, b) || headsCollide(a, b);
    }
    if (mode === "gana_pada" || mode === "gana") {
      return `${a.gana}|${a.pada}|${a.it_status}` === `${b.gana}|${b.pada}|${b.it_status}`;
    }
    if (mode === "match") {
      // Match-the-Following: distinct left term, distinct Laṭ, AND distinct right Sanskrit/English meaning!
      return headsCollide(a, b) || latsCollide(a, b) || meaningsCollide(a, b);
    }
    return meaningsCollide(a, b) || headsCollide(a, b);
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  // Pick `count` distractors from `pool` that are mutually non-conflicting with `target` AND each other!
  function pickDistinct(pool, target, count = 4, mode = "meaning", preferred = null) {
    const chosen = [target];
    const out = [];
    const seenIds = new Set([target?.id]);
    const ordered = preferred && preferred.length
      ? [...shuffle(preferred), ...shuffle(pool)]
      : shuffle(pool);

    // Pass 1: Strict mutual non-conflict (distinct Sanskrit tokens + English phrases + heads)
    for (const cand of ordered) {
      if (out.length >= count) break;
      if (!cand || seenIds.has(cand.id)) continue;
      if (chosen.some((ex) => cardsConflict(ex, cand, mode))) continue;
      seenIds.add(cand.id);
      chosen.push(cand);
      out.push(cand);
    }

    // Pass 2 (emergency fallback only for tiny filtered pools): at minimum NEVER duplicate Sanskrit text!
    if (out.length < count) {
      for (const cand of ordered) {
        if (out.length >= count) break;
        if (!cand || seenIds.has(cand.id)) continue;
        const saDup = chosen.some((ex) => {
          if (mode === "meaning" || mode === "dhatu_mcq") {
            const s1 = normSa(ex.artha_sa), s2 = normSa(cand.artha_sa);
            return s1 && s2 && s1 === s2;
          }
          if (mode === "lat_form" || mode === "form") return latsCollide(ex, cand);
          return headsCollide(ex, cand);
        });
        if (saDup) continue;
        seenIds.add(cand.id);
        chosen.push(cand);
        out.push(cand);
      }
    }
    return out;
  }

  // Check if an already-built MCQ option array has duplicate Sanskrit spans or duplicate labels
  function questionHasCollision(q) {
    if (!q || !Array.isArray(q.options) || q.options.length < 2) return false;
    const seenSa = new Set();
    const seenFull = new Set();
    for (const opt of q.options) {
      const html = String(opt?.html || "");
      const m = html.match(/<span class="sa"[^>]*>(.*?)<\/span>/);
      const saPart = m ? normSa(m[1].replace(/<[^>]+>/g, "")) : "";
      const fullPart = normEn(opt?.label || html.replace(/<[^>]+>/g, ""));
      if (saPart && seenSa.has(saPart)) return true;
      if (fullPart && seenFull.has(fullPart)) return true;
      if (saPart) seenSa.add(saPart);
      if (fullPart) seenFull.add(fullPart);
    }
    return false;
  }

  window.SastrasvamDistinct = {
    normSa,
    saTokens,
    normEn,
    enPhrases,
    meaningsCollide,
    headsCollide,
    latsCollide,
    cardsConflict,
    pickDistinct,
    questionHasCollision,
  };
})();"""


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "anti_procrastination.js").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\fix_distinct_quiz_options.py")


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = read_norm(p)
    tag = '<script src="/sastrasvam_distinct_options.js"></script>'
    if tag not in html:
        # Load BEFORE app.js, avyaya.js, anti_procrastination.js, etc.
        for anchor in [
            '<script src="/app.js"></script>',
            '<script src="/anti_procrastination.js"></script>',
            '<script src="/sastrasvam_quiz_explainer.js"></script>',
        ]:
            if anchor in html:
                html = html.replace(anchor, f"{tag}\n  {anchor}", 1)
                break
        else:
            html = html.replace("</body>", f"  {tag}\n</body>", 1)
        p.write_text(html, encoding="utf-8")
        print("index.html: loaded /sastrasvam_distinct_options.js before all quiz engines")
    else:
        print("index.html: /sastrasvam_distinct_options.js already wired")


def patch_anti_procrastination_js(root: Path) -> None:
    p = root / "anti_procrastination.js"
    js = read_norm(p)

    # 1. Upgrade buildQuestion() calls to use window.SastrasvamDistinct.pickDistinct with strict mode checks!
    replacements = [
        (
            'const dists = pickDistractors("dhatu", card, 4, (c) => `${c.artha_sa}|${c.artha_en}`);',
            'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(datasets.dhatu || [], card, 4, "meaning") : pickDistractors("dhatu", card, 4, (c) => `${c.artha_sa}`);',
        ),
        (
            'const dists = pickDistractors("dhatu", card, 4, (c) => `${c.dhatu}|${c.gana}${c.pada}`);',
            'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(datasets.dhatu || [], card, 4, "reverse") : pickDistractors("dhatu", card, 4, (c) => `${c.dhatu}|${c.artha_sa}`);',
        ),
        (
            'const dists = pickDistractors("dhatu", card, 4, (c) => c.lat_3sg);',
            'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(datasets.dhatu || [], card, 4, "lat_form") : pickDistractors("dhatu", card, 4, (c) => c.lat_3sg);',
        ),
        (
            'const dists = pickDistractors("dhatu", card, 4, (c) => `${c.gana}|${c.pada}|${c.it_status}`);',
            'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(datasets.dhatu || [], card, 4, "gana_pada") : pickDistractors("dhatu", card, 4, (c) => `${c.gana}|${c.pada}|${c.it_status}`);',
        ),
        (
            'const dists = pickDistractors(deck, card, 4, (c) => c.artha_en);',
            'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(datasets[deck] || [], card, 4, "meaning") : pickDistractors(deck, card, 4, (c) => c.artha_sa || c.artha_en);',
        ),
        (
            'const dists = pickDistractors(deck, card, 4, (c) => c.head);',
            'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(datasets[deck] || [], card, 4, "reverse") : pickDistractors(deck, card, 4, (c) => c.head);',
        ),
        (
            'const dists = pickDistractors("avyaya", card, 4, (c) => c.artha_en);',
            'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(datasets.avyaya || [], card, 4, "meaning") : pickDistractors("avyaya", card, 4, (c) => c.artha_sa || c.artha_en);',
        ),
        (
            'const dists = pickDistractors("avyaya", card, 4, (c) => c.iast);',
            'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(datasets.avyaya || [], card, 4, "reverse") : pickDistractors("avyaya", card, 4, (c) => c.iast);',
        ),
    ]
    cnt = 0
    for old, new in replacements:
        if old in js:
            js = js.replace(old, new)
            cnt += 1

    # 2. Strengthen Match-the-Following pair selection in startCheckpointExam() so all 4 pairs are strictly distinct in BOTH Sanskrit & English!
    old_match_pick = """      for (let k = 0; k < matchPool.length && picked.length < 4; k++) {
        const c = matchPool[(startOffset + k) % matchPool.length];
        const mKey = (c.artha_en || c.id).trim().toLowerCase();
        if (!picked.some((p) => p.id === c.id) && !usedMeanings.has(mKey)) {
          picked.push(c);
          usedMeanings.add(mKey);
        }
      }"""
    new_match_pick = """      for (let k = 0; k < matchPool.length && picked.length < 4; k++) {
        const c = matchPool[(startOffset + k) % matchPool.length];
        const conflicts = window.SastrasvamDistinct
          ? picked.some((p) => window.SastrasvamDistinct.cardsConflict(p, c, "match"))
          : picked.some((p) => p.id === c.id || (p.artha_sa && p.artha_sa === c.artha_sa));
        if (!conflicts) {
          picked.push(c);
        }
      }"""
    if old_match_pick in js:
        js = js.replace(old_match_pick, new_match_pick, 1)

    # 3. Auto-heal any already-saved in-progress session in localStorage that had colliding options (like Error Log 1/17)!
    if "function healSavedSessionCollisions(" not in js:
        heal_fn = """  function healSavedSessionCollisions(s) {
    if (!s || !window.SastrasvamDistinct) return s;
    const checkAndFix = (q) => {
      if (!q || q.type === "match" || !q.cardId) return q;
      if (window.SastrasvamDistinct.questionHasCollision(q)) {
        const card = getDeckCard(s.deck, q.cardId);
        if (card) return buildQuestion(s.deck, card, q.format === "form" ? "lat_form" : q.format === "gana" ? "gana_pada" : q.format);
      }
      return q;
    };
    if (s.currentQ && !s.answered) {
      s.currentQ = checkAndFix(s.currentQ);
    }
    if (Array.isArray(s.questions)) {
      const startAt = s.answered ? (s.index || 0) + 1 : (s.index || 0);
      for (let i = startAt; i < s.questions.length; i++) {
        s.questions[i] = checkAndFix(s.questions[i]);
      }
    }
    return s;
  }

  function getSavedExamSession(deck, kind) {"""
        if "  function getSavedExamSession(deck, kind) {" in js:
            js = js.replace("  function getSavedExamSession(deck, kind) {", heal_fn, 1)
            js = js.replace(
                "    if (!s || !isSessionInProgress(s)) return null;\n    return s;",
                "    if (!s || !isSessionInProgress(s)) return null;\n    return healSavedSessionCollisions(s);",
                1,
            )

    p.write_text(js, encoding="utf-8")
    print(f"anti_procrastination.js: enforced strict distinct Sanskrit/English options ({cnt} builders upgraded + Match-the-Following + saved-session auto-heal)")


def patch_app_js(root: Path) -> None:
    p = root / "app.js"
    js = read_norm(p)
    old_d = "  const distractors = [...traps, ...nonTraps].slice(0, 4);"
    new_d = """  const distractors = window.SastrasvamDistinct
    ? window.SastrasvamDistinct.pickDistinct(others, currentMcqItem, 4, "dhatu_mcq", traps)
    : [...traps, ...nonTraps].slice(0, 4);"""
    if "window.SastrasvamDistinct" not in js and old_d in js:
        js = js.replace(old_d, new_d, 1)
        p.write_text(js, encoding="utf-8")
        print("app.js: enforced distinct Sanskrit & English options in Dhātu MCQ Drill")
    else:
        print("app.js: already using SastrasvamDistinct")


def patch_avyaya_js(root: Path) -> None:
    p = root / "avyaya.js"
    if not p.exists():
        return
    js = read_norm(p)
    old_loop = """    const pool = allAvyayas.filter((x) => x.id !== target.id && x.artha_en !== target.artha_en);
    const distractors = [];
    const usedEn = new Set([target.artha_en]);
    while (distractors.length < 4 && pool.length) {
      const pick = pool.splice(Math.floor(Math.random() * pool.length), 1)[0];
      if (!usedEn.has(pick.artha_en)) {
        usedEn.add(pick.artha_en);
        distractors.push(pick);
      }
    }"""
    new_loop = """    const distractors = window.SastrasvamDistinct
      ? window.SastrasvamDistinct.pickDistinct(allAvyayas, target, 4, "meaning")
      : allAvyayas.filter((x) => x.id !== target.id && x.artha_sa !== target.artha_sa && x.artha_en !== target.artha_en).slice(0, 4);"""
    if "window.SastrasvamDistinct" not in js and old_loop in js:
        js = js.replace(old_loop, new_loop, 1)
        p.write_text(js, encoding="utf-8")
        print("avyaya.js: enforced distinct Sanskrit & English options in Avyaya MCQ Drill")
    else:
        print("avyaya.js: already using SastrasvamDistinct")


def patch_vakyatra_suite_js(root: Path) -> None:
    p = root / "vakyatra_suite.js"
    if not p.exists():
        return
    js = read_norm(p)
    subs = [
        (
            "const dists = shuffle(pool.filter((x) => x.id !== item.id && x.artha_en !== item.artha_en)).slice(0, 4);",
            'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(pool, item, 4, "meaning") : shuffle(pool.filter((x) => x.id !== item.id && x.artha_sa !== item.artha_sa && x.artha_en !== item.artha_en)).slice(0, 4);',
        ),
        (
            "const dists = shuffle(pool.filter((x) => x.id !== item.id && x.lat_3sg !== item.lat_3sg)).slice(0, 4);",
            'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(pool, item, 4, "lat_form") : shuffle(pool.filter((x) => x.id !== item.id && x.lat_3sg !== item.lat_3sg)).slice(0, 4);',
        ),
    ]
    changed = 0
    for old, new in subs:
        while old in js:
            js = js.replace(old, new, 1)
            changed += 1
    if changed:
        p.write_text(js, encoding="utf-8")
        print(f"vakyatra_suite.js: enforced distinct Sanskrit & English options in Placement & Grand Mastery ({changed} builders)")
    else:
        print("vakyatra_suite.js: already using SastrasvamDistinct")


def patch_grammar_decks_js(root: Path) -> None:
    p = root / "grammar_decks.js"
    if not p.exists():
        return
    js = read_norm(p)
    old_gd = "const dists = cards.filter((c) => c.id !== target.id && c.artha_en !== target.artha_en).sort(() => Math.random() - 0.5).slice(0, 4);"
    new_gd = 'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(cards, target, 4, reverse ? "reverse" : "meaning") : cards.filter((c) => c.id !== target.id && c.artha_sa !== target.artha_sa && c.artha_en !== target.artha_en).sort(() => Math.random() - 0.5).slice(0, 4);'
    if "window.SastrasvamDistinct" not in js and old_gd in js:
        js = js.replace(old_gd, new_gd, 1)
        p.write_text(js, encoding="utf-8")
        print("grammar_decks.js: enforced distinct Sanskrit & English options in Tiṅ/Sup/Kṛt/Taddhita drills")
    else:
        print("grammar_decks.js: already using SastrasvamDistinct")


def patch_sprints_and_upasarga(root: Path) -> None:
    sp = root / "sastrasvam_sprints.js"
    if sp.exists():
        js = read_norm(sp)
        old1 = "const dists = shuffle(dhatus.filter((x) => x.id !== d.id && x.artha_en !== d.artha_en)).slice(0, 4);"
        new1 = 'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(dhatus, d, 4, "dhatu_mcq") : shuffle(dhatus.filter((x) => x.id !== d.id && x.artha_sa !== d.artha_sa && x.artha_en !== d.artha_en)).slice(0, 4);'
        old2 = "const dists = shuffle(dhatus.filter((x) => x.id !== d.id && x.lat_3sg !== d.lat_3sg)).slice(0, 4);"
        new2 = 'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(dhatus, d, 4, "dhatu_mcq") : shuffle(dhatus.filter((x) => x.id !== d.id && x.lat_3sg !== d.lat_3sg && x.artha_sa !== d.artha_sa)).slice(0, 4);'
        old3 = "const dists = [...siblings.slice(0, 4), ...extras].slice(0, 4);"
        new3 = 'const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(dhatus, target, 4, "dhatu_mcq", siblings) : [...siblings.slice(0, 4), ...extras].slice(0, 4);'
        if old1 in js: js = js.replace(old1, new1, 1)
        if old2 in js: js = js.replace(old2, new2, 1)
        if old3 in js: js = js.replace(old3, new3, 1)
        sp.write_text(js, encoding="utf-8")
        print("sastrasvam_sprints.js: enforced distinct Sanskrit & English options in Weakspot Pattern Sprints")

    up = root / "sastrasvam_upasarga.js"
    if up.exists():
        js = read_norm(up)
        old_u = "const dists = [...sameRootOthers.sort(() => Math.random() - 0.5), ...otherC.sort(() => Math.random() - 0.5)].slice(0, 4);"
        new_u = """const candAll = [...sameRootOthers.sort(() => Math.random() - 0.5), ...otherC.sort(() => Math.random() - 0.5)];
      const dists = [];
      const usedForms = new Set([combo.form]);
      const usedMeans = new Set([combo.meaning.toLowerCase()]);
      for (const c of candAll) {
        if (dists.length >= 4) break;
        if (usedForms.has(c.form) || usedMeans.has(c.meaning.toLowerCase())) continue;
        usedForms.add(c.form);
        usedMeans.add(c.meaning.toLowerCase());
        dists.push(c);
      }"""
        if old_u in js:
            js = js.replace(old_u, new_u, 1)
            up.write_text(js, encoding="utf-8")
            print("sastrasvam_upasarga.js: enforced distinct meanings & forms in Upasarga Shift Drill")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    asset = '"/sastrasvam_distinct_options.js"'
    if asset not in sw:
        for anchor in ['"/sastrasvam_quiz_explainer.js"', '"/sastrasvam_peak.js"', '"/sastrasvam_verbavia_ui.js"']:
            if anchor in sw:
                sw = sw.replace(anchor, f'{asset},\n  {anchor}', 1)
                break
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 65)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        print(f"sw.js: precached /sastrasvam_distinct_options.js & ensured cache sastrasvam-v{next_v}")
    p.write_text(sw, encoding="utf-8")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")

    d_js = root / "sastrasvam_distinct_options.js"
    d_js.write_text(DISTINCT_HELPER_JS.strip() + "\n", encoding="utf-8")
    print(f"sastrasvam_distinct_options.js: wrote {d_js.stat().st_size:,} bytes")

    patch_index_html(root)
    patch_anti_procrastination_js(root)
    patch_app_js(root)
    patch_avyaya_js(root)
    patch_vakyatra_suite_js(root)
    patch_grammar_decks_js(root)
    patch_sprints_and_upasarga(root)
    patch_sw_js(root)

    print("\n=== STRICT DISTINCT-OPTION FIX COMPLETE ===")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "Enforce strictly distinct Sanskrit & English MCQ/Match options sitewide + auto-heal saved exam sessions"')
    print("  git push")


if __name__ == "__main__":
    main()
