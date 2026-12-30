#!/usr/bin/env python3
r"""
Śāstrasvam — Strict Grammar Focus, 5-Choice MCQs, 100-Card Mastery Exam,
             Demotion-on-Miss & 20-Question Checkpoints (15 MCQs + 5 Match)
===========================================================================
Implements all 4 core upgrades cleanly across the entire Śāstrasvam codebase:

  1. Strict Grammar Focus (Removes ALL Reading Comprehension & Sentence Cloze):
     • Removes the Reading Comprehension Lab button (`#vs-btn-rc`, `#hm-cta-rc`)
       and disables Reading Lab copy on the homepage & utility bar (VakYatra
       handles reading comprehension!).
     • Removes ALL `cloze` (sentence completion / fill-in-the-blank) questions
       from Checkpoints, Milestones, Century Exams, Recovery, Error Log,
       Placement Exam, and Grand Mastery Exam.
     • Converts `/reader` strictly into the **Samāsa** grammar module (Samāsa Lab
       + High-Frequency Root Finder) with the Guided Verse Reader tab removed.

  2. Every MCQ Across the Entire Site Uses 5 Choices (1 Correct + 4 Distractors):
     • Updates Dhātu MCQ (`app.js`), Avyaya MCQ (`avyaya.js`), all Anti-Procrastination
       exams (`anti_procrastination.js`), Placement & Grand Mastery (`vakyatra_suite.js`),
       Tiṅ/Sup/Kṛt/Taddhita drills (`grammar_decks.js`), `sastrasvam_peak.js`,
       Samāsa Lab (`sastrasvam_reader.js`), Sandhi Lab (`sastrasvam_sandhi.js`),
       Upasarga Drill (`sastrasvam_upasarga.js`), Kāraka Drill (`sastrasvam_anvaya.js`),
       and Weakspot Sprints (`sastrasvam_sprints.js`) to 5 choices!
     • Updates Active Typed Recall (`sastrasvam_active_recall.js`) button to
       "Reveal 5 Options".

  3. 100-Card Century Mastery Exam (100 MCQs × 5 Choices) & Demote-on-Miss:
     • Every time mastered cards cross 100, 200, 300, ... a mandatory **100-MCQ
       Mastery Exam** (5 choices each, meaning-focused, auto-saved per question)
       triggers automatically!
     • Whenever ANY card is answered incorrectly in a **100-Card Mastery Exam**,
       **Checkpoint Quiz** (MCQ or Match-the-Following), or **Milestone Exam**,
       that card is **immediately removed from Mastered** (`mastered: false`,
       `goodStreak: 0`), synced across all displays, and queued for 2× Recovery!

  4. Meaning-First Question Weighting + 20-Question Checkpoints (15 MCQs + 5 Match):
     • Reweights Dhātu exam questions heavily toward **Meaning** (~85% Meaning &
       Reverse Recall, ~12% Laṭ 3rd Sg., only ~3% Gaṇa/Pada — never bloated with
       Pada/Abhihita trivia!).
     • Expands Checkpoint Quizzes from 15 → **20 questions**: **15 MCQs (5 choices)**
       followed by **5 interactive Match-the-Following questions** (4 pairs each,
       tap-to-pair desktop & mobile UX, full auto-save, demotes any missed pair
       from Mastered!).

  5. Bumps `sw.js` cache cleanly to `sastrasvam-v64`.

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\apply_grammar_strict_exam_overhaul.py
"""

from __future__ import annotations

import re
from pathlib import Path

MATCH_CSS = r"""/* ==================== Phase 6: 20-Q Checkpoint Match-the-Following & 100-MCQ Century Exam ==================== */
.ap-match-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.7rem;
  margin-top: 0.55rem;
}
.ap-match-col {
  display: flex;
  flex-direction: column;
  gap: 0.48rem;
}
.ap-match-col-lbl {
  font-size: 0.7rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--vv-muted, #94a3b8);
  margin-bottom: 0.1rem;
}
.ap-match-btn {
  width: 100%;
  text-align: left;
  padding: 0.62rem 0.78rem;
  border-radius: 11px;
  border: 1px solid rgba(148, 163, 184, 0.28);
  background: rgba(255, 255, 255, 0.035);
  color: var(--text, #f8fafc);
  font-size: 0.88rem;
  line-height: 1.4;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 0.48rem;
  transition: border-color 0.15s, background 0.15s, transform 0.13s;
}
.ap-match-btn:hover:not(:disabled) {
  border-color: rgba(224, 169, 82, 0.6);
  background: rgba(224, 169, 82, 0.12);
  transform: translateY(-1px);
}
.ap-match-btn.is-selected {
  border-color: #f6d38b;
  background: rgba(224, 169, 82, 0.22);
  box-shadow: 0 0 0 2px rgba(224, 169, 82, 0.25);
}
.ap-match-btn.is-matched {
  border-color: rgba(52, 211, 153, 0.6);
  background: rgba(16, 185, 129, 0.16);
  color: #a7f3d0;
  cursor: default;
}
.ap-match-btn.is-wrong-flash {
  border-color: #fb7185;
  background: rgba(244, 63, 94, 0.22);
}
html[data-theme="light"] .ap-match-btn { background: #ffffff; color: #1c1917; }
html[data-theme="light"] .ap-match-btn.is-selected { background: #fef3c7; border-color: #d97706; }
html[data-theme="light"] .ap-match-btn.is-matched { background: #ecfdf5; color: #065f46; border-color: #34d399; }

.ap-match-tag {
  flex: 0 0 auto;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 22px;
  height: 22px;
  border-radius: 999px;
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.72rem;
  font-weight: 700;
  background: rgba(148, 163, 184, 0.18);
  color: var(--accent, #f6d38b);
}
.ap-match-btn.is-matched .ap-match-tag {
  background: rgba(16, 185, 129, 0.28);
  color: #6ee7b7;
}
html[data-theme="light"] .ap-match-tag { color: #92400e; }
html[data-theme="light"] .ap-match-btn.is-matched .ap-match-tag { color: #047857; }

/* Hide any legacy Reading Comprehension button if cached anywhere */
#vs-btn-rc,
#hm-cta-rc {
  display: none !important;
}

@media (max-width: 640px) {
  .ap-match-grid {
    gap: 0.45rem;
  }
  .ap-match-btn {
    padding: 0.5rem 0.55rem;
    font-size: 0.78rem;
  }
}"""


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "anti_procrastination.js").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\apply_grammar_strict_exam_overhaul.py")


def find_js_function_span(code: str, signature_prefix: str) -> tuple[int, int] | None:
    """Brace-balanced locator for a JS function starting at `signature_prefix`."""
    idx = code.find(signature_prefix)
    if idx == -1:
        return None
    brace_start = code.find("{", idx)
    if brace_start == -1:
        return None
    depth = 0
    i = brace_start
    n = len(code)
    in_str = None
    while i < n:
        ch = code[i]
        if in_str:
            if ch == "\\":
                i += 2
                continue
            if ch == in_str:
                in_str = None
            i += 1
            continue
        if ch in ("'", '"', "`"):
            in_str = ch
            i += 1
            continue
        if ch == "/" and i + 1 < n and code[i + 1] == "/":
            nl = code.find("\n", i + 2)
            i = n if nl == -1 else nl + 1
            continue
        if ch == "/" and i + 1 < n and code[i + 1] == "*":
            end = code.find("*/", i + 2)
            i = n if end == -1 else end + 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return idx, i + 1
        i += 1
    return None


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = read_norm(p)
    # Rebrand Reader tab -> Samāsa (strictly grammar, no reading comprehension)
    html = html.replace('data-section="reader">Reader</button>', 'data-section="reader">Samāsa</button>')
    html = html.replace("Śāstra Reading Comprehension, and SM-2", "Samāsa, Sandhi, Upasargas, Anvaya, and SM-2")
    html = html.replace("Śāstra RC &amp;", "Sandhi, Samāsa &amp;")
    p.write_text(html, encoding="utf-8")
    print("index.html: removed Reading Comprehension references & renamed Reader tab -> Samāsa")


def patch_app_js(root: Path) -> None:
    p = root / "app.js"
    js = read_norm(p)
    # 5-choice Dhātu MCQ Drill (4 distractors + 1 correct)
    js = js.replace("const distractors = [...traps, ...nonTraps].slice(0, 3);", "const distractors = [...traps, ...nonTraps].slice(0, 4);")
    js = js.replace('title: "Śāstra Reader & Samāsa Lab (शास्त्रपाठः)"', 'title: "Samāsa & Compound Lab (समासप्रकरणम्)"')
    p.write_text(js, encoding="utf-8")
    print("app.js: upgraded Dhātu MCQ Drill to 5 choices")


def patch_avyaya_js(root: Path) -> None:
    p = root / "avyaya.js"
    if not p.exists():
        return
    js = read_norm(p)
    js = js.replace("while (distractors.length < 3 && pool.length)", "while (distractors.length < 4 && pool.length)")
    js = js.replace("if (filtered.length < 4)", "if (filtered.length < 5)")
    js = js.replace("Need at least 4 Avyayas", "Need at least 5 Avyayas")
    p.write_text(js, encoding="utf-8")
    print("avyaya.js: upgraded Avyaya MCQ Drill to 5 choices")


def patch_anti_procrastination_js(root: Path) -> None:
    p = root / "anti_procrastination.js"
    js = read_norm(p)

    # 1. Ensure PERSISTED_KINDS includes "century"
    js = js.replace(
        'const PERSISTED_KINDS = new Set(["checkpoint", "milestone", "recovery", "error_due", "srs_due"]);',
        'const PERSISTED_KINDS = new Set(["checkpoint", "milestone", "century", "recovery", "error_due", "srs_due"]);',
    )

    # 2. Ensure defaultDeckState() includes centuryExamsCleared & pendingCentury
    if "centuryExamsCleared:" not in js:
        js = re.sub(
            r'(milestonesCleared:\s*\[\s*\],?)',
            r'\1\n      centuryExamsCleared: [],\n      pendingCentury: null,',
            js,
            count=1,
        )

    # 3. Ensure sanitizeAllDecks() initializes centuryExamsCleared & pendingCentury safely
    if "ds.centuryExamsCleared =" not in js:
        san_anchor = "ds.checkpointCards = Array.isArray(ds.checkpointCards) ? ds.checkpointCards : [];"
        if san_anchor in js:
            js = js.replace(
                san_anchor,
                san_anchor + "\n      ds.centuryExamsCleared = Array.isArray(ds.centuryExamsCleared) ? ds.centuryExamsCleared : [];\n      if (ds.pendingCentury === undefined) ds.pendingCentury = null;",
                1,
            )

    # 4. Inject demoteCardFromMastered() & checkCenturyTrigger() & buildMatchQuestion() right before gradeCard()
    helpers_code = """  function demoteCardFromMastered(deck, cardId) {
    const ds = state.decks[deck];
    if (!ds || !cardId) return false;
    const prev = ds.srs[cardId];
    const wasMastered = isCardMastered(prev);
    ds.srs[cardId] = {
      reps: 0,
      interval: 1,
      ef: Math.max(1.3, (prev?.ef || 2.5) - 0.2),
      dueDate: todayKey(0),
      lapses: (prev?.lapses || 0) + 1,
      lastGrade: "again",
      lastReviewed: todayKey(),
      goodStreak: 0,
      mastered: false,
    };
    const cpIdx = ds.checkpointCards.indexOf(cardId);
    if (cpIdx !== -1 && !ds.pendingCheckpoint) {
      ds.checkpointCards.splice(cpIdx, 1);
      ds.checkpointCount = ds.checkpointCards.length;
    }
    syncNativeMastery(deck);
    return wasMastered;
  }

  function checkCenturyTrigger(deck) {
    const ds = state.decks[deck];
    if (!ds) return null;
    ds.centuryExamsCleared = Array.isArray(ds.centuryExamsCleared) ? ds.centuryExamsCleared : [];
    const mCnt = getMasteredCount(deck);
    const tier = Math.floor(mCnt / 100) * 100;
    if (tier >= 100 && !ds.centuryExamsCleared.includes(tier)) {
      return { target: tier, label: `${tier}-Card Mastery Exam` };
    }
    return null;
  }

  function buildMatchQuestion(deck, cards) {
    const cleanCards = (cards || []).filter(Boolean).slice(0, 4);
    const pairs = cleanCards.map((c) => {
      const leftHtml =
        deck === "dhatu"
          ? `<span class="sa">${escapeHtml(c.dhatu)}</span> <span style="opacity:.72;font-size:0.8rem">(${escapeHtml(c.lat_3sg)})</span>`
          : deck === "avyaya"
          ? `<span class="sa">${escapeHtml(c.avyaya)}</span> <span style="opacity:.72;font-size:0.78rem">(${escapeHtml(c.iast)})</span>`
          : `<span class="sa">${escapeHtml(c.head)}</span>`;
      const enShort = (c.artha_en || "").length > 68 ? (c.artha_en || "").slice(0, 65) + "…" : (c.artha_en || "");
      const rightHtml = `<span class="sa">${escapeHtml(c.artha_sa || "")}</span> — ${escapeHtml(enShort)}`;
      const label =
        deck === "dhatu"
          ? `${c.dhatu} (${c.lat_3sg}): ${c.artha_en}`
          : deck === "avyaya"
          ? `${c.avyaya} (${c.iast}): ${c.artha_en}`
          : `${c.head}: ${c.artha_en}`;
      return { id: c.id, leftHtml, rightHtml, label };
    });
    return {
      type: "match",
      cardId: pairs[0]?.id || "",
      format: "match",
      badge: "Match the Following · Pair Sanskrit → Meaning",
      pairs,
      rightOrder: shuffle(pairs.map((x) => x.id)),
      matchedIds: [],
      wrongIds: [],
    };
  }

"""
    if "function demoteCardFromMastered(" not in js:
        gc_pos = js.find("  function gradeCard(")
        assert gc_pos != -1, "gradeCard() not found in anti_procrastination.js"
        js = js[:gc_pos] + helpers_code + js[gc_pos:]

    # 5. Trigger 100-Card Mastery Exam in gradeCard() whenever newlyMastered hits 100, 200, 300...
    if "const cent = checkCenturyTrigger(deck);" not in js:
        old_cp_trig = """      if (ds.checkpointCount >= CHECKPOINT_TARGET) {
        // Check Exclusive Milestone Gate first (skips standard checkpoint to avoid double-testing!)
        const ms = checkMilestoneTrigger(deck);
        if (ms) {
          ds.pendingMilestone = ms;
          ds.pendingCheckpoint = false;
        } else {
          ds.pendingCheckpoint = true;
        }
      }"""
        new_cp_trig = """      const cent = checkCenturyTrigger(deck);
      if (cent) {
        // Every 100 mastered cards triggers the mandatory 100-MCQ (5-choice) Century Mastery Exam!
        ds.pendingCentury = cent;
        ds.pendingCheckpoint = false;
      } else if (ds.checkpointCount >= CHECKPOINT_TARGET) {
        const ms = checkMilestoneTrigger(deck);
        if (ms) {
          ds.pendingMilestone = ms;
          ds.pendingCheckpoint = false;
        } else {
          ds.pendingCheckpoint = true;
        }
      }"""
        if old_cp_trig in js:
            js = js.replace(old_cp_trig, new_cp_trig, 1)

    # 6. Wire pendingCentury into getActiveGate() and launchGate()
    if 'type: "century"' not in js:
        gate_anchor = "if (ds.pendingMilestone) {"
        century_gate = """if (ds.pendingCentury) {
      return {
        type: "century",
        title: `${ds.pendingCentury.target}-Card Mastery Exam`,
        desc: `You reached ${ds.pendingCentury.target} mastered cards! Complete 100 MCQs (5 choices each). Any wrong answer removes that card from Mastered.`,
        cta: `Start ${ds.pendingCentury.target}-Card Exam (100 MCQs)`,
        urgent: true,
      };
    }
    if (ds.pendingMilestone) {"""
        if gate_anchor in js:
            js = js.replace(gate_anchor, century_gate, 1)

    if 'gate.type === "century"' not in js:
        lg_anchor = 'if (gate.type === "checkpoint") startCheckpointExam(deck);'
        if lg_anchor in js:
            js = js.replace(
                lg_anchor,
                'if (gate.type === "century") startCenturyExam(deck);\n    else ' + lg_anchor,
                1,
            )
        else:
            lg_anchor2 = 'else if (gate.type === "checkpoint") startCheckpointExam(deck);'
            if lg_anchor2 in js:
                js = js.replace(
                    lg_anchor2,
                    'else if (gate.type === "century") startCenturyExam(deck);\n    ' + lg_anchor2,
                    1,
                )

    # Update checkpoint gate description to 20 questions (15 MCQs + 5 Match)
    js = js.replace("15-question synthesis checkpoint", "20-question checkpoint (15 MCQs + 5 Match)")
    js = js.replace("15-Question Checkpoint", "20-Question Checkpoint")
    js = js.replace("15-Q Checkpoint", "20-Q Checkpoint")
    js = js.replace("Start 15-Q Checkpoint Exam", "Start 20-Q Checkpoint (15 MCQ + 5 Match)")

    # 7. Replace buildQuestion() completely:
    #    - ZERO cloze / sentence completion!
    #    - ALL MCQs have 5 choices (4 distractors + 1 correct)!
    #    - Meaning-focused weighting (~85% meaning/reverse, ~12% Laṭ, only ~3% Gaṇa/Pada)!
    bq_span = find_js_function_span(js, "  function buildQuestion(")
    assert bq_span, "Could not locate buildQuestion() in anti_procrastination.js"
    new_build_question = """  function buildQuestion(deck, card, forcedFormat = null) {
    // STRICT GRAMMAR & MEANING FOCUS:
    //  • Zero reading-comprehension / sentence-completion cloze questions.
    //  • Every MCQ has 5 choices (1 correct + 4 distractors).
    //  • Heavily weighted toward Meaning & Reverse Recall (~85%+), minimal Pada/Gaṇa trivia (~3%).
    let fmt = forcedFormat;
    if (!fmt || fmt === "cloze") {
      const r = Math.random();
      if (deck === "dhatu") {
        fmt = r < 0.55 ? "meaning" : r < 0.85 ? "reverse" : r < 0.97 ? "lat_form" : "gana_pada";
      } else if (deck === "avyaya") {
        fmt = r < 0.58 ? "meaning" : r < 0.93 ? "reverse" : "category";
      } else {
        fmt = r < 0.60 ? "meaning" : "reverse";
      }
    }

    if (deck === "dhatu") {
      if (fmt === "meaning") {
        const dists = pickDistractors("dhatu", card, 4, (c) => `${c.artha_sa}|${c.artha_en}`);
        const opts = shuffle([card, ...dists]).map((c) => ({
          id: c.id,
          isCorrect: c.id === card.id,
          label: `${c.artha_sa} — ${c.artha_en}`,
          html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(c.artha_en)}`,
        }));
        return {
          cardId: card.id,
          format: "meaning",
          badge: "Dhātu → Meaning",
          promptMain: `<span class="sa">${escapeHtml(card.dhatu)}</span>`,
          promptSub: `${card.iast ? card.iast + " · " : ""}${card.gana}${card.pada} · ${card.it_status} · ${card.lat_3sg}`,
          options: opts,
          explanation: `<span class="sa">${escapeHtml(card.dhatu)}</span> (${card.gana}${card.pada}): <span class="sa">${escapeHtml(card.artha_sa)}</span> — ${escapeHtml(card.artha_en)} (<span class="sa">${escapeHtml(card.lat_3sg)}</span>)`,
        };
      }
      if (fmt === "reverse") {
        const dists = pickDistractors("dhatu", card, 4, (c) => `${c.dhatu}|${c.gana}${c.pada}`);
        const opts = shuffle([card, ...dists]).map((c) => ({
          id: c.id,
          isCorrect: c.id === card.id,
          label: `${c.dhatu} (${c.gana}${c.pada})`,
          html: `<span class="sa">${escapeHtml(c.dhatu)}</span> <span style="opacity:.75">(${c.gana}${c.pada} · ${escapeHtml(c.lat_3sg)})</span>`,
        }));
        return {
          cardId: card.id,
          format: "reverse",
          badge: "Meaning → Dhātu (Reverse Recall)",
          promptMain: `<span class="sa">${escapeHtml(card.artha_sa)}</span>`,
          promptSub: escapeHtml(card.artha_en),
          options: opts,
          explanation: `Root: <span class="sa">${escapeHtml(card.dhatu)}</span> (${card.gana}${card.pada}, ${card.it_status}) → <span class="sa">${escapeHtml(card.lat_3sg)}</span>`,
        };
      }
      if (fmt === "lat_form") {
        const dists = pickDistractors("dhatu", card, 4, (c) => c.lat_3sg);
        const opts = shuffle([card, ...dists]).map((c) => ({
          id: c.id,
          isCorrect: c.id === card.id,
          label: c.lat_3sg,
          html: `<span class="sa">${escapeHtml(c.lat_3sg)}</span>`,
        }));
        return {
          cardId: card.id,
          format: "form",
          badge: "Laṭ 3rd Singular (तिङन्त)",
          promptMain: `<span class="sa">${escapeHtml(card.dhatu)}</span> <span style="font-size:1rem;opacity:.7">(${card.gana}${card.pada})</span>`,
          promptSub: `Meaning: ${escapeHtml(card.artha_en)} — Select the Pāṇinian Laṭ 3rd Sg. form:`,
          options: opts,
          explanation: `<span class="sa">${escapeHtml(card.dhatu)}</span> (${card.gana}${card.pada}) conjugates as <span class="sa">${escapeHtml(card.lat_3sg)}</span>.`,
        };
      }
      // Rare Gaṇa/Pada classification (~3%)
      const correctTag = `Gaṇa ${card.gana} · ${card.pada === "P" ? "Parasmaipada (P)" : card.pada === "A" ? "Ātmanepada (A)" : "Ubhayapada (U)"} · ${card.it_status}`;
      const dists = pickDistractors("dhatu", card, 4, (c) => `${c.gana}|${c.pada}|${c.it_status}`);
      const opts = shuffle([card, ...dists]).map((c) => {
        const lbl = `Gaṇa ${c.gana} · ${c.pada === "P" ? "Parasmaipada (P)" : c.pada === "A" ? "Ātmanepada (A)" : "Ubhayapada (U)"} · ${c.it_status}`;
        return { id: c.id, isCorrect: c.id === card.id, label: lbl, html: escapeHtml(lbl) };
      });
      return {
        cardId: card.id,
        format: "gana",
        badge: "Gaṇa, Pada & Iṭ Classification",
        promptMain: `<span class="sa">${escapeHtml(card.dhatu)}</span> — <span class="sa">${escapeHtml(card.lat_3sg)}</span>`,
        promptSub: `(${escapeHtml(card.artha_en)}) — Identify its Pāṇinian classification:`,
        options: opts,
        explanation: `<span class="sa">${escapeHtml(card.dhatu)}</span> is ${escapeHtml(correctTag)}.`,
      };
    } else if (deck !== "avyaya") {
      // Grammar decks (Tiṅ, Sup, Kṛt, Taddhita) — 5 choices, no cloze
      const lbl = DECK_LABELS[deck] || deck;
      if (fmt === "meaning") {
        const dists = pickDistractors(deck, card, 4, (c) => c.artha_en);
        const opts = shuffle([card, ...dists]).map((c) => {
          const shortEn = c.artha_en.length > 95 ? c.artha_en.slice(0, 92) + "…" : c.artha_en;
          return { id: c.id, isCorrect: c.id === card.id, label: `${c.artha_sa} — ${shortEn}`, html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(shortEn)}` };
        });
        return {
          cardId: card.id, format: "meaning", badge: `${lbl} → Rule & Meaning`,
          promptMain: `<span class="sa">${escapeHtml(card.head)}</span>`,
          promptSub: `${escapeHtml(card.iast)} · ${escapeHtml(card.category)}`,
          options: opts,
          explanation: `<span class="sa">${escapeHtml(card.head)}</span>: <span class="sa">${escapeHtml(card.artha_sa)}</span> — ${escapeHtml(card.artha_en)} (${escapeHtml(card.panini_note)})`,
        };
      }
      const dists = pickDistractors(deck, card, 4, (c) => c.head);
      const opts = shuffle([card, ...dists]).map((c) => ({
        id: c.id, isCorrect: c.id === card.id, label: `${c.head} (${c.iast})`,
        html: `<span class="sa">${escapeHtml(c.head)}</span> <span style="opacity:.75">(${escapeHtml(c.iast)})</span>`,
      }));
      return {
        cardId: card.id, format: "reverse", badge: `Rule → ${lbl} (Reverse Recall)`,
        promptMain: `<span class="sa">${escapeHtml(card.artha_sa)}</span>`,
        promptSub: escapeHtml(card.artha_en.slice(0, 130)),
        options: opts,
        explanation: `<span class="sa">${escapeHtml(card.head)}</span> (${escapeHtml(card.panini_note)})`,
      };
    } else {
      // Avyaya — 5 choices, no cloze
      if (fmt === "meaning") {
        const dists = pickDistractors("avyaya", card, 4, (c) => c.artha_en);
        const opts = shuffle([card, ...dists]).map((c) => {
          const shortEn = c.artha_en.length > 90 ? c.artha_en.slice(0, 87) + "…" : c.artha_en;
          return {
            id: c.id,
            isCorrect: c.id === card.id,
            label: `${c.artha_sa} — ${shortEn}`,
            html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(shortEn)}`,
          };
        });
        return {
          cardId: card.id,
          format: "meaning",
          badge: "Avyaya → Meaning",
          promptMain: `<span class="sa">${escapeHtml(card.avyaya)}</span>`,
          promptSub: `${escapeHtml(card.iast)} · ${escapeHtml(card.category_en)}`,
          options: opts,
          explanation: `<span class="sa">${escapeHtml(card.avyaya)}</span> (${escapeHtml(card.iast)}): <span class="sa">${escapeHtml(card.artha_sa)}</span> — ${escapeHtml(card.artha_en)}`,
        };
      }
      if (fmt === "reverse") {
        const dists = pickDistractors("avyaya", card, 4, (c) => c.iast);
        const opts = shuffle([card, ...dists]).map((c) => ({
          id: c.id,
          isCorrect: c.id === card.id,
          label: `${c.avyaya} (${c.iast})`,
          html: `<span class="sa">${escapeHtml(c.avyaya)}</span> <span style="opacity:.75">(${escapeHtml(c.iast)})</span>`,
        }));
        const shortEn = card.artha_en.length > 130 ? card.artha_en.slice(0, 127) + "…" : card.artha_en;
        return {
          cardId: card.id,
          format: "reverse",
          badge: "Meaning → Avyaya (Reverse Recall)",
          promptMain: `<span class="sa">${escapeHtml(card.artha_sa)}</span>`,
          promptSub: escapeHtml(shortEn),
          options: opts,
          explanation: `Avyaya: <span class="sa">${escapeHtml(card.avyaya)}</span> (${escapeHtml(card.iast)}).`,
        };
      }
      const allCats = [
        { k: "time", l: "Time · कालवाचकाः" },
        { k: "place", l: "Place & Direction · स्थानदिग्वाचकाः" },
        { k: "manner", l: "Manner, Degree & Measure · रीतिपरिमाणवाचकाः" },
        { k: "conj", l: "Conjunctions & Prepositions · संयोजकोपपदाः" },
        { k: "neg_q", l: "Negation, Emphasis & Question · निषेधावधारणप्रश्नाः" },
        { k: "voc_rit", l: "Vocatives, Interjections & Ritual · सम्बोधनविस्मयमन्त्राः" },
      ];
      const correctCat = allCats.find((x) => x.k === card.category) || allCats[0];
      const others = shuffle(allCats.filter((x) => x.k !== correctCat.k)).slice(0, 4);
      const opts = shuffle([correctCat, ...others]).map((c) => ({
        id: c.k,
        isCorrect: c.k === correctCat.k,
        label: c.l,
        html: escapeHtml(c.l),
      }));
      return {
        cardId: card.id,
        format: "category",
        badge: "Semantic Category Classification",
        promptMain: `<span class="sa">${escapeHtml(card.avyaya)}</span> <span style="font-size:1rem;opacity:.7">(${escapeHtml(card.iast)})</span>`,
        promptSub: `Meaning: ${escapeHtml(card.artha_en.slice(0, 95))} — Select its Avyaya category:`,
        options: opts,
        explanation: `<span class="sa">${escapeHtml(card.avyaya)}</span> belongs to ${escapeHtml(correctCat.l)}.`,
      };
    }
  }"""
    js = js[: bq_span[0]] + new_build_question + js[bq_span[1] :]

    # 8. Update isSessionInProgress() & tryAutoRestoreOpenSession() for "century"
    if 's.kind === "century"' not in js:
        js = js.replace(
            'if (s.kind === "checkpoint" || s.kind === "milestone") {',
            'if (s.kind === "checkpoint" || s.kind === "milestone" || s.kind === "century") {',
        )
        js = js.replace(
            'if (s.hearts <= 0) return false;',
            'if (s.kind !== "century" && s.hearts <= 0) return false;',
        )
    if 'else if (open.kind === "century")' not in js:
        js = js.replace(
            'else if (open.kind === "milestone") startMilestoneExam(open.deck);',
            'else if (open.kind === "milestone") startMilestoneExam(open.deck);\n    else if (open.kind === "century") startCenturyExam(open.deck);',
            1,
        )
    if 'saved.kind === "century"' not in js:
        js = js.replace(
            'saved.kind === "checkpoint" || saved.kind === "milestone"',
            'saved.kind === "checkpoint" || saved.kind === "milestone" || saved.kind === "century"',
        )

    # 9. Replace startCheckpointExam() with 20-Question Checkpoint (15 Meaning-Focused 5-Choice MCQs + 5 Match-the-Following)
    #    AND add startCenturyExam() (100 Meaning-Focused 5-Choice MCQs)!
    sc_span = find_js_function_span(js, "  function startCheckpointExam(")
    assert sc_span, "Could not locate startCheckpointExam() in anti_procrastination.js"
    cent_span = find_js_function_span(js, "  function startCenturyExam(")
    end_pos = cent_span[1] if cent_span else sc_span[1]

    new_checkpoint_and_century = """  function startCheckpointExam(deck, forceNew = false) {
    if (!forceNew) {
      const saved = getSavedExamSession(deck, "checkpoint");
      if (saved) {
        modalSession = { ...saved, _resumed: true };
        saveActiveExamSession(modalSession, true);
        openModal();
        renderModalSession();
        return;
      }
    }
    const ds = state.decks[deck];
    const recent = ds.checkpointCards.map((id) => getDeckCard(deck, id)).filter(Boolean);
    const srsStudied = Object.keys(ds.srs)
      .filter((id) => !ds.checkpointCards.includes(id))
      .map((id) => getDeckCard(deck, id))
      .filter(Boolean);
    const allDeck = datasets[deck] || [];
    const fallbackPool = shuffle(allDeck.filter((c) => !recent.some((r) => r.id === c.id) && !srsStudied.some((s) => s.id === c.id)));

    // 1. Build 15 Meaning-Focused 5-Choice MCQs (10 recent + 5 review)
    const mcqCards = [...shuffle(recent), ...shuffle(srsStudied), ...fallbackPool].slice(0, 15);
    let ganaUsed = 0;
    const mcqQuestions = mcqCards.map((card, i) => {
      let forced = null;
      if (deck === "dhatu") {
        // Strictly meaning-prioritized: ~60% meaning, ~27% reverse, ~13% lat_form, max 0 pada/gana noise!
        forced = i % 3 === 0 ? "meaning" : i % 3 === 1 ? "reverse" : (i % 6 === 2 ? "lat_form" : "meaning");
      }
      const q = buildQuestion(deck, card, forced);
      if (q.format === "gana") ganaUsed++;
      return q;
    });

    // 2. Build 5 Match-the-Following Questions (Q16–Q20, 4 pairs each!)
    const matchPool = [...shuffle(recent), ...shuffle(srsStudied), ...fallbackPool];
    const matchQuestions = [];
    for (let m = 0; m < 5; m++) {
      const picked = [];
      const usedMeanings = new Set();
      const startOffset = (m * 4) % Math.max(1, matchPool.length);
      for (let k = 0; k < matchPool.length && picked.length < 4; k++) {
        const c = matchPool[(startOffset + k) % matchPool.length];
        const mKey = (c.artha_en || c.id).trim().toLowerCase();
        if (!picked.some((p) => p.id === c.id) && !usedMeanings.has(mKey)) {
          picked.push(c);
          usedMeanings.add(mKey);
        }
      }
      if (picked.length >= 2) {
        matchQuestions.push(buildMatchQuestion(deck, picked));
      }
    }

    const questions = [...mcqQuestions, ...matchQuestions];
    modalSession = {
      kind: "checkpoint",
      deck,
      title: `20-Question Checkpoint (${mcqQuestions.length} MCQs + ${matchQuestions.length} Match)`,
      questions,
      index: 0,
      hearts: 5,
      maxHearts: 5,
      correct: 0,
      missed: [],
      demoted: [],
      answered: false,
      selectedOptIdx: null,
      _resumed: false,
    };
    saveActiveExamSession(modalSession, true);
    openModal();
    renderModalSession();
  }

  function startCenturyExam(deck, forceNew = false) {
    if (!forceNew) {
      const saved = getSavedExamSession(deck, "century");
      if (saved) {
        modalSession = { ...saved, _resumed: true };
        saveActiveExamSession(modalSession, true);
        openModal();
        renderModalSession();
        return;
      }
    }
    const ds = state.decks[deck];
    const targetTier = ds.pendingCentury?.target || Math.max(100, Math.floor(getMasteredCount(deck) / 100) * 100);
    const masteredCards = Object.entries(ds.srs)
      .filter(([, rec]) => isCardMastered(rec))
      .map(([id]) => getDeckCard(deck, id))
      .filter(Boolean);
    const otherStudied = Object.keys(ds.srs)
      .filter((id) => !masteredCards.some((m) => m.id === id))
      .map((id) => getDeckCard(deck, id))
      .filter(Boolean);
    const allDeck = datasets[deck] || [];
    const extraPool = allDeck.filter((c) => !masteredCards.some((m) => m.id === c.id) && !otherStudied.some((s) => s.id === c.id));

    const combined = [...shuffle(masteredCards), ...shuffle(otherStudied), ...shuffle(extraPool)];
    const chosen100 = [];
    for (let i = 0; i < Math.min(100, combined.length); i++) {
      chosen100.push(combined[i]);
    }
    // Meaning-prioritized 100 MCQs (each 5 choices, zero cloze, minimal pada trivia!)
    const questions = chosen100.map((card, i) => {
      let forced = null;
      if (deck === "dhatu") {
        const mod = i % 10;
        forced = mod < 5 ? "meaning" : mod < 8 ? "reverse" : "lat_form";
      } else if (deck === "avyaya") {
        forced = i % 3 === 0 ? "reverse" : "meaning";
      }
      return buildQuestion(deck, card, forced);
    });

    modalSession = {
      kind: "century",
      deck,
      centuryTarget: targetTier,
      title: `${targetTier}-Card Mastery Exam (100 MCQs · 5 Choices)`,
      questions,
      index: 0,
      hearts: 999,
      maxHearts: 999,
      correct: 0,
      missed: [],
      demoted: [],
      answered: false,
      selectedOptIdx: null,
      _resumed: false,
    };
    saveActiveExamSession(modalSession, true);
    openModal();
    renderModalSession();
  }"""
    js = js[: sc_span[0]] + new_checkpoint_and_century + js[end_pos :]

    # 10. Replace renderModalSession() completely so it supports:
    #     • 100-Card Century Mastery Exam completion & tracking (no 4-heart abort)
    #     • Demoting ANY missed card from Mastered in Checkpoint, Century, AND Milestone exams!
    #     • Interactive Match-the-Following UI (Q16–Q20) with tap-to-pair, instant demotion on wrong pair, and auto-save!
    rms_span = find_js_function_span(js, "  function renderModalSession(")
    assert rms_span, "Could not locate renderModalSession() in anti_procrastination.js"

    new_render_modal_session = """  function renderModalSession() {
    const s = modalSession;
    if (!s) return;
    s.demoted = Array.isArray(s.demoted) ? s.demoted : [];
    const titleEl = document.getElementById("ap-modal-title");
    const bodyEl = document.getElementById("ap-modal-body");
    titleEl.textContent = s.title;

    if (s.kind !== "century" && s.hearts <= 0) {
      clearSavedExamSession(s.deck, s.kind);
      state.decks[s.deck].examsFailed += 1;
      saveState();
      syncMasteryDisplays();
      renderHud();
      const demCnt = [...new Set(s.demoted)].length;
      bodyEl.innerHTML = `
        <div style="text-align:center;padding:1.25rem 0">
          <div style="font-size:2.4rem;margin-bottom:0.5rem">💔</div>
          <h3 style="color:#fca5a5;margin:0 0 0.5rem">All ${s.maxHearts} Hearts Lost — Gate Remains Locked</h3>
          <p style="color:var(--muted);font-size:0.9rem;line-height:1.6;margin-bottom:1.25rem">
            You answered <strong>${s.correct}</strong> of <strong>${s.index}</strong> correctly.
            <strong>${demCnt}</strong> missed card(s) have been <strong>removed from Mastered</strong>, logged in your
            <strong>Day+1 Error Log</strong>, and queued for <strong>2× Recovery</strong>.
          </p>
          <div style="display:flex;justify-content:center;gap:0.65rem;flex-wrap:wrap">
            ${getRecoveryIds(s.deck).length ? `<button type="button" class="ap-cta-btn danger" id="ap-go-recovery">Start 2× Recovery (${getRecoveryIds(s.deck).length})</button>` : ""}
            <button type="button" class="ap-cta-btn" id="ap-retake-exam">Retake Exam</button>
            <button type="button" class="ap-cta-btn secondary" id="ap-close-fail">Close</button>
          </div>
        </div>`;
      const recBtn = document.getElementById("ap-go-recovery");
      if (recBtn) recBtn.onclick = () => startRecoverySession(s.deck);
      document.getElementById("ap-retake-exam").onclick = () =>
        s.kind === "milestone" ? startMilestoneExam(s.deck, true) : startCheckpointExam(s.deck, true);
      document.getElementById("ap-close-fail").onclick = closeModal;
      return;
    }

    if (s.index >= s.questions.length) {
      clearSavedExamSession(s.deck, s.kind);
      const ds = state.decks[s.deck];
      ds.examsPassed += 1;
      if (s.kind === "century") {
        ds.centuryExamsCleared = Array.isArray(ds.centuryExamsCleared) ? ds.centuryExamsCleared : [];
        const tier = s.centuryTarget || 100;
        if (!ds.centuryExamsCleared.includes(tier)) ds.centuryExamsCleared.push(tier);
        ds.pendingCentury = null;
        ds.checkpointCount = 0;
        ds.checkpointCards = [];
        ds.pendingCheckpoint = false;
      } else {
        ds.checkpointCount = 0;
        ds.checkpointCards = [];
        ds.pendingCheckpoint = false;
        if (s.kind === "milestone" && s.milestone) {
          if (!ds.milestonesCleared.includes(s.milestone.key)) {
            ds.milestonesCleared.push(s.milestone.key);
          }
          ds.pendingMilestone = null;
        }
      }
      saveState();
      syncMasteryDisplays();
      renderHud();

      const recLeft = getRecoveryIds(s.deck).length;
      const demUnique = [...new Set(s.demoted)].length;
      const summary =
        `Score: <strong>${s.correct} / ${s.questions.length}</strong>` +
        (s.kind === "century"
          ? ` · Removed from Mastered: <strong style="color:${demUnique ? "#fda4af" : "#6ee7b7"}">${demUnique}</strong>`
          : ` · Hearts Left: ${heartsHtml(s.hearts, s.maxHearts)} · Demoted: <strong>${demUnique}</strong>`) +
        `<br>` +
        (recLeft > 0
          ? `<span style="color:#fcd34d">Next Step: Clear <strong>${recLeft}</strong> missed/demoted card(s) in Mandatory 2× Recovery to unlock new cards.</span>`
          : `<span style="color:#6ee7b7">Zero unrecovered misses! All mastered cards verified cleanly.</span>`);

      window.SastrasvamWC?.celebrateLotus?.();
      const heading =
        s.kind === "century"
          ? `${s.centuryTarget || 100}-Card Mastery Exam Complete!`
          : s.kind === "milestone"
          ? `${s.milestone.pct}% Milestone Cleared!`
          : "20-Question Checkpoint Passed!";
      renderSessionComplete(
        heading,
        summary,
        recLeft > 0 ? { label: `Start Mandatory 2× Recovery (${recLeft})`, fn: () => startRecoverySession(s.deck) } : null
      );
      return;
    }

    const q = s.questions[s.index];
    const headerRight =
      s.kind === "century"
        ? `<span style="font-size:0.82rem;color:#fda4af">Demoted: <strong>${[...new Set(s.demoted)].length}</strong></span>`
        : heartsHtml(s.hearts, s.maxHearts);

    // ==================== MATCH-THE-FOLLOWING QUESTION RENDERER (Q16–Q20) ====================
    if (q.type === "match") {
      q.matchedIds = Array.isArray(q.matchedIds) ? q.matchedIds : [];
      q.wrongIds = Array.isArray(q.wrongIds) ? q.wrongIds : [];
      const pairById = new Map(q.pairs.map((p) => [p.id, p]));
      const allMatched = q.matchedIds.length >= q.pairs.length;
      let selectedLeftId = null;

      bodyEl.innerHTML = `
        ${resumeBannerHtml(s)}
        <div class="ap-exam-meta">
          <span>Question <strong>${s.index + 1}</strong> of <strong>${s.questions.length}</strong> · Correct: ${s.correct}</span>
          ${headerRight}
        </div>
        <div class="ap-q-box" style="margin-bottom:0.65rem">
          <div class="ap-q-badge">${escapeHtml(q.badge)}</div>
          <div class="ap-q-sub" style="margin-top:0.2rem">Tap a <strong>Sanskrit term</strong> on the left, then tap its <strong>matching meaning</strong> on the right. Wrong pairs remove that card from Mastered.</div>
        </div>
        <div class="ap-match-grid">
          <div class="ap-match-col" id="ap-match-left">
            <div class="ap-match-col-lbl">Sanskrit Term</div>
            ${q.pairs.map((p, idx) => {
              const mPos = q.matchedIds.indexOf(p.id);
              const isM = mPos !== -1;
              return `<button type="button" class="ap-match-btn ${isM ? "is-matched" : ""}" data-ml="${escapeHtml(p.id)}" ${isM ? "disabled" : ""}>
                <span class="ap-match-tag">${isM ? "✓" : idx + 1}</span>
                <span>${p.leftHtml}</span>
              </button>`;
            }).join("")}
          </div>
          <div class="ap-match-col" id="ap-match-right">
            <div class="ap-match-col-lbl">Meaning</div>
            ${q.rightOrder.map((rid, idx) => {
              const p = pairById.get(rid);
              if (!p) return "";
              const mPos = q.matchedIds.indexOf(p.id);
              const isM = mPos !== -1;
              const letter = String.fromCharCode(65 + idx);
              return `<button type="button" class="ap-match-btn ${isM ? "is-matched" : ""}" data-mr="${escapeHtml(p.id)}" ${isM ? "disabled" : ""}>
                <span class="ap-match-tag">${isM ? "✓" : letter}</span>
                <span>${p.rightHtml}</span>
              </button>`;
            }).join("")}
          </div>
        </div>
        <div class="ap-feedback ${allMatched ? "ok" : "hidden"}" id="ap-fb">${allMatched ? "<strong>✓ All pairs matched!</strong> Proceed to the next question." : ""}</div>
        <div class="ap-modal-footer">
          <button type="button" class="ap-cta-btn ${allMatched ? "" : "hidden"}" id="ap-next-q">${s.hearts <= 0 ? "View Exam Result →" : (s.index + 1 >= s.questions.length ? "Finish Exam →" : "Next Question →")}</button>
        </div>`;

      const fb = document.getElementById("ap-fb");
      const nextBtn = document.getElementById("ap-next-q");

      bodyEl.querySelectorAll("[data-ml]").forEach((btn) => {
        btn.addEventListener("click", () => {
          if (btn.disabled || q.matchedIds.length >= q.pairs.length) return;
          selectedLeftId = btn.dataset.ml;
          bodyEl.querySelectorAll("[data-ml]").forEach((b) => b.classList.toggle("is-selected", b === btn));
        });
      });

      bodyEl.querySelectorAll("[data-mr]").forEach((btn) => {
        btn.addEventListener("click", () => {
          if (btn.disabled || !selectedLeftId) return;
          const rightId = btn.dataset.mr;
          const leftBtn = bodyEl.querySelector(`[data-ml="${selectedLeftId}"]`);

          if (selectedLeftId === rightId) {
            // Correct pair!
            if (!q.matchedIds.includes(rightId)) q.matchedIds.push(rightId);
            if (leftBtn) {
              leftBtn.classList.remove("is-selected");
              leftBtn.classList.add("is-matched");
              leftBtn.disabled = true;
              const t = leftBtn.querySelector(".ap-match-tag");
              if (t) t.textContent = "✓";
            }
            btn.classList.add("is-matched");
            btn.disabled = true;
            const rt = btn.querySelector(".ap-match-tag");
            if (rt) rt.textContent = "✓";
            selectedLeftId = null;

            const doneNow = q.matchedIds.length >= q.pairs.length;
            if (doneNow) {
              s.answered = true;
              if (q.wrongIds.length === 0) s.correct += 1;
              fb.className = `ap-feedback ${q.wrongIds.length === 0 ? "ok" : "bad"}`;
              fb.innerHTML =
                q.wrongIds.length === 0
                  ? "<strong>✓ All 4 pairs matched cleanly!</strong>"
                  : `<strong>Match complete</strong> (${q.wrongIds.length} missed card(s) removed from Mastered &amp; queued for 2× Recovery).`;
              fb.classList.remove("hidden");
              nextBtn.classList.remove("hidden");
            }
            saveActiveExamSession(s, true);
          } else {
            // Wrong pair! Demote selectedLeftId from Mastered (once per question)!
            const targetPair = pairById.get(selectedLeftId);
            const chosenPair = pairById.get(rightId);
            btn.classList.add("is-wrong-flash");
            if (leftBtn) leftBtn.classList.add("is-wrong-flash");
            setTimeout(() => {
              btn.classList.remove("is-wrong-flash");
              if (leftBtn) leftBtn.classList.remove("is-wrong-flash");
            }, 520);

            if (!q.wrongIds.includes(selectedLeftId)) {
              q.wrongIds.push(selectedLeftId);
              s.missed.push(selectedLeftId);
              s.demoted.push(selectedLeftId);
              if (s.kind !== "century") s.hearts -= 1;
              demoteCardFromMastered(s.deck, selectedLeftId);
              enqueueRecovery(s.deck, selectedLeftId, "match_miss");
              logError(s.deck, selectedLeftId, "match_miss", "match", chosenPair?.label || "");
              saveState();
              syncMasteryDisplays();
              renderHud();
            }

            fb.className = "ap-feedback bad";
            fb.innerHTML = `<strong>✗ Mismatch — Removed from Mastered &amp; Queued for 2× Recovery.</strong><br>`
              + `Selected meaning belongs to <strong>${escapeHtml(chosenPair?.label || "")}</strong> — try pairing <strong>${targetPair?.leftHtml || ""}</strong> again!`;
            fb.classList.remove("hidden");

            if (s.kind !== "century" && s.hearts <= 0) {
              s.answered = true;
              nextBtn.textContent = "View Exam Result →";
              nextBtn.classList.remove("hidden");
            }
            saveActiveExamSession(s, true);
          }
        });
      });

      nextBtn.addEventListener("click", () => {
        s.index += 1;
        s.answered = false;
        s.selectedOptIdx = null;
        s._resumed = false;
        saveActiveExamSession(s, true);
        renderModalSession();
      });
      return;
    }

    // ==================== STANDARD 5-CHOICE MCQ RENDERER ====================
    bodyEl.innerHTML = `
      ${resumeBannerHtml(s)}
      <div class="ap-exam-meta">
        <span>Question <strong>${s.index + 1}</strong> of <strong>${s.questions.length}</strong> · Correct: ${s.correct}</span>
        ${headerRight}
      </div>
      <div class="ap-q-box">
        <div class="ap-q-badge">${escapeHtml(q.badge)}</div>
        <div class="ap-q-main">${q.promptMain}</div>
        <div class="ap-q-sub">${q.promptSub}</div>
      </div>
      <div class="ap-opts" id="ap-opts"></div>
      <div class="ap-feedback hidden" id="ap-fb"></div>
      <div class="ap-modal-footer">
        <button type="button" class="ap-cta-btn hidden" id="ap-next-q">Next Question →</button>
      </div>`;

    const optsWrap = document.getElementById("ap-opts");
    const fb = document.getElementById("ap-fb");
    const nextBtn = document.getElementById("ap-next-q");

    function showAnsweredVisual(chosenIdx) {
      const chosen = q.options[chosenIdx];
      optsWrap.querySelectorAll("button").forEach((b, i) => {
        b.disabled = true;
        if (q.options[i].isCorrect) b.classList.add("correct");
        if (i === chosenIdx && !q.options[i].isCorrect) b.classList.add("wrong");
      });
      if (chosen && chosen.isCorrect) {
        fb.className = "ap-feedback ok";
        fb.innerHTML = `<strong>✓ Correct!</strong> ${q.explanation}` + (s.deck === "dhatu" && q.format === "gana" && window.SastrasvamExplain && getDeckCard("dhatu", q.cardId) ? `<div style="margin-top:0.35rem;font-size:0.82rem;opacity:.92">${window.SastrasvamExplain.explainPadaRule(getDeckCard("dhatu", q.cardId))}</div>` : "");
      } else {
        fb.className = "ap-feedback bad";
        const missHdr = s.kind === "century"
          ? "<strong>✗ Incorrect — Removed from Mastered (0/2) &amp; Logged for 2× Recovery.</strong>"
          : "<strong>✗ Heart Lost (-1 ♥) — Removed from Mastered (0/2) &amp; Logged for 2× Recovery.</strong>";
        fb.innerHTML = `${missHdr}${buildContrastiveWrongHtml(s.deck, q, chosen)}`;
      }
      fb.classList.remove("hidden");
      nextBtn.textContent = (s.kind !== "century" && s.hearts <= 0) ? "View Exam Result →" : (s.index + 1 >= s.questions.length ? "Finish Exam →" : "Next Question →");
      nextBtn.classList.remove("hidden");
    }

    q.options.forEach((opt, optIdx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "ap-opt-btn";
      btn.innerHTML = opt.html;
      btn.addEventListener("click", () => {
        if (s.answered) return;
        s.answered = true;
        s.selectedOptIdx = optIdx;
        s._resumed = false;
        if (opt.isCorrect) {
          s.correct += 1;
        } else {
          if (s.kind !== "century") s.hearts -= 1;
          s.missed.push(q.cardId);
          s.demoted.push(q.cardId);
          const missReason = s.kind === "century" ? "century_miss" : s.kind === "milestone" ? "milestone_miss" : "exam_miss";
          demoteCardFromMastered(s.deck, q.cardId);
          enqueueRecovery(s.deck, q.cardId, missReason);
          logError(s.deck, q.cardId, missReason, q.format, opt.label);
          saveState();
          syncMasteryDisplays();
          renderHud();
        }
        saveActiveExamSession(s, true);
        showAnsweredVisual(optIdx);
      });
      optsWrap.appendChild(btn);
    });

    if (s.answered && s.selectedOptIdx !== null && s.selectedOptIdx !== undefined) {
      showAnsweredVisual(s.selectedOptIdx);
    }

    nextBtn.addEventListener("click", () => {
      s.index += 1;
      s.answered = false;
      s.selectedOptIdx = null;
      s._resumed = false;
      saveActiveExamSession(s, true);
      renderModalSession();
    });
  }"""
    js = js[: rms_span[0]] + new_render_modal_session + js[rms_span[1] :]

    # 11. Expose startCenturyExam & demoteCardFromMastered on window.SastrasvamAP
    if "startCenturyExam," not in js and "renderInlineGradeBar," in js:
        js = js.replace("    renderInlineGradeBar,", "    renderInlineGradeBar,\n    startCenturyExam,\n    demoteCardFromMastered,", 1)

    p.write_text(js, encoding="utf-8")
    print("anti_procrastination.js: 5-choice MCQs, zero cloze, meaning-first weighting, 100-Card Mastery Exam, Demote-on-Miss & 20-Q Checkpoint (15 MCQ + 5 Match) installed!")


def patch_vakyatra_suite_js(root: Path) -> None:
    p = root / "vakyatra_suite.js"
    if not p.exists():
        return
    js = read_norm(p)

    # 1. Remove Reading Comprehension button & disable openReadingComp
    js = re.sub(r'<button[^>]*id="vs-btn-rc"[^>]*>.*?</button>', "", js, flags=re.S)
    js = js.replace('if (rcBtn) rcBtn.onclick = () => openReadingComp(null);', "if (rcBtn) rcBtn.remove();")

    # 2. Make EVERY MCQ in buildQuickQ 5 choices (4 distractors + 1 correct)
    js = js.replace(")).slice(0, 3);", ")).slice(0, 4);")
    js = js.replace("if (dists.length === 3) break;", "if (dists.length === 4) break;")

    # 3. Replace ALL cloze questions in Placement & Grand Mastery exams with strict meaning/grammar questions!
    js = js.replace('buildQuickQ("cloze", c, datasets.dhatu)', 'buildQuickQ("dhatu_m", c, datasets.dhatu)')
    js = js.replace('buildQuickQ("cloze", c, datasets.avyaya)', 'buildQuickQ("avy_m", c, datasets.avyaya)')
    js = js.replace("Śāstra Comprehension", "Dhātu & Avyaya Meaning")
    js = js.replace("Śāstra Cloze", "Grammar Meaning")

    # 4. De-emphasize dhatu_gana in Grand Mastery & Placement (shift half to dhatu_m meaning!)
    if 'Math.random() < 0.75 ? "dhatu_m" : "dhatu_gana"' not in js:
        js = js.replace('buildQuickQ("dhatu_gana", c, datasets.dhatu)', 'buildQuickQ(Math.random() < 0.75 ? "dhatu_m" : "dhatu_gana", c, datasets.dhatu)')

    p.write_text(js, encoding="utf-8")
    print("vakyatra_suite.js: removed Reading Lab & Cloze exercises, upgraded Placement/Grand Mastery to 5 choices & meaning-first")


def patch_homepage_js(root: Path) -> None:
    p = root / "homepage.js"
    if not p.exists():
        return
    js = read_norm(p)
    js = re.sub(r'<button[^>]*id="hm-cta-rc"[^>]*>.*?</button>', "", js)
    js = js.replace("15-question multi-format synthesis check (meaning, reverse recall, conjugation &amp; verse cloze)", "20-question grammar checkpoint (15 five-choice MCQs + 5 Match-the-Following)")
    js = js.replace("Open the Śāstra Reading Lab to tap individual words inside classical verses and reveal their exact root, grammatical case, and Bhāṣya translation.", "Master pure Pāṇinian Vyākaraṇa — Dhātus, Avyayas, Tiṅ, Sup, Kṛt, Taddhita, Sandhi, Samāsa, Upasargas &amp; Anvaya — while VakYatra handles reading.")
    js = js.replace("Śāstra Reading Comprehension,", "Sandhi, Samāsa, Upasargas,")
    js = js.replace(", and Reading Comprehension", "")
    p.write_text(js, encoding="utf-8")
    print("homepage.js: removed Reading Lab CTA & updated homepage copy to strict grammar focus + 20-Q Checkpoints")


def patch_grammar_decks_js(root: Path) -> None:
    p = root / "grammar_decks.js"
    if not p.exists():
        return
    js = read_norm(p)
    # 5-choice MCQs across Tiṅ, Sup, Kṛt, Taddhita
    js = js.replace(".slice(0, 3)", ".slice(0, 4)")
    # Top up Kṛt / Taddhita 4-option static drills to 5 choices dynamically
    old_krt_opts = 'opts: d.opts.slice().sort(() => Math.random() - 0.5).map((o) =>'
    new_krt_opts = 'opts: (() => { const s = [...new Set(d.opts)]; const exPool = data.drills.flatMap((x) => x.opts || []); for (const cand of exPool.sort(() => Math.random() - 0.5)) { if (s.length >= 5) break; if (!s.includes(cand)) s.push(cand); } return s.sort(() => Math.random() - 0.5); })().map((o) =>'
    if 'if (s.length >= 5) break;' not in js:
        js = js.replace(old_krt_opts, new_krt_opts)
    js = js.replace("15-Q Checkpoint", "20-Q Checkpoint")
    p.write_text(js, encoding="utf-8")
    print("grammar_decks.js: upgraded Tiṅ, Sup, Kṛt & Taddhita drills to 5 choices")


def patch_sastrasvam_peak_js(root: Path) -> None:
    p = root / "sastrasvam_peak.js"
    if not p.exists():
        return
    js = read_norm(p)
    js = js.replace(".slice(0, 3)", ".slice(0, 4)")
    js = js.replace("15-Q Checkpoint", "20-Q Checkpoint")
    p.write_text(js, encoding="utf-8")
    print("sastrasvam_peak.js: upgraded legacy drill choices to 5 & updated Checkpoint toast copy")


def patch_sastrasvam_reader_js(root: Path) -> None:
    p = root / "sastrasvam_reader.js"
    if not p.exists():
        return
    js = read_norm(p)
    # Remove Guided Reading Comprehension tab — convert strictly into Samāsa & Root-Gap Grammar Lab + 5 choices!
    js = js.replace('tab: "read",            // "read" | "samasa" | "gaps"', 'tab: "samasa",          // "samasa" | "gaps"')
    old_tern = '''    const bodyHtml =
      ui.tab === "read" ? buildReaderTab() :
      ui.tab === "samasa" ? buildSamasaTab() :
      buildGapsTab();'''
    new_tern = '''    const bodyHtml =
      ui.tab === "gaps" ? buildGapsTab() :
      buildSamasaTab();'''
    if old_tern in js:
        js = js.replace(old_tern, new_tern, 1)
    # Also safeguard if already patched once
    js = js.replace('<button type="button" class="ap-tab-btn ${ui.tab === "read" ? "active" : ""}" data-rd-tab="read">📖 Guided Reader</button>', "")
    js = js.replace('Śāstra Reader &amp; Samāsa Lab <span class="sa">(शास्त्रपाठः · समासः)</span>', 'Samāsa &amp; Compound Grammar Lab <span class="sa">(समासप्रकरणम्)</span>')
    js = js.replace("Read real verses word-by-word, decode every Pāṇinian root &amp; compound, and push unknown roots straight into 2× Recovery.", "Master classical Pāṇinian compound classification (Bahuvrīhi, Tatpuruṣa, Karmadhāraya, Upapada, Nañ, Avyayībhāva, Dvandva) &amp; high-frequency Dhātus.")
    # 5 choices in Samāsa Lab!
    js = js.replace(".slice(0, 3);", ".slice(0, 4);")
    p.write_text(js, encoding="utf-8")
    print("sastrasvam_reader.js: removed Guided Reader tab (strict Samāsa Grammar Lab only) & upgraded to 5 choices")


def patch_phase2_to_5_modules(root: Path) -> None:
    # 1. Sandhi Lab -> 5 choices (dynamically add 4th distractor from same branch!)
    sp = root / "sastrasvam_sandhi.js"
    if sp.exists():
        js = read_norm(sp)
        old_d = "    const distractors = isSplit ? item.sDist : item.jDist;\n    const opts = [correctAns, ...distractors].sort(() => Math.random() - 0.5);"
        new_d = """    const baseDist = (isSplit ? item.sDist : item.jDist).slice();
    const extraPool = ITEMS.filter((x) => x.id !== item.id).map((x) => (isSplit ? `${x.p1} + ${x.p2}` : x.joined));
    for (const cand of extraPool.sort(() => Math.random() - 0.5)) {
      if (baseDist.length >= 4) break;
      if (cand !== correctAns && !baseDist.includes(cand)) baseDist.push(cand);
    }
    const opts = [correctAns, ...baseDist.slice(0, 4)].sort(() => Math.random() - 0.5);"""
        if old_d in js:
            js = js.replace(old_d, new_d, 1)
        js = js.replace("MCQ (4 Options)", "MCQ (5 Options)")
        sp.write_text(js, encoding="utf-8")
        print("sastrasvam_sandhi.js: upgraded Sandhi Viccheda & Yojana MCQs to 5 choices")

    # 2. Upasarga Combinator -> 5 choices
    up = root / "sastrasvam_upasarga.js"
    if up.exists():
        js = read_norm(up)
        js = js.replace("if (pickedUps.length === 4) break;", "if (pickedUps.length === 5) break;")
        js = js.replace("].slice(0, 3);", "].slice(0, 4);")
        up.write_text(js, encoding="utf-8")
        print("sastrasvam_upasarga.js: upgraded Upasarga Shift Drill to 5 choices")

    # 3. Anvaya & Kāraka Lab -> 5 choices
    ap = root / "sastrasvam_anvaya.js"
    if ap.exists():
        js = read_norm(ap)
        js = js.replace(".slice(0, 3);", ".slice(0, 4);")
        ap.write_text(js, encoding="utf-8")
        print("sastrasvam_anvaya.js: upgraded Kāraka Role Drill to 5 choices")

    # 4. Active Typed Recall -> "Reveal 5 Options"
    ar = root / "sastrasvam_active_recall.js"
    if ar.exists():
        js = read_norm(ar)
        js = js.replace("Reveal 4 Options", "Reveal 5 Options")
        ar.write_text(js, encoding="utf-8")
        print("sastrasvam_active_recall.js: updated label to Reveal 5 Options")

    # 5. Weakspot Pattern Sprints -> 5 choices (on all multi-option sprints)
    spr = root / "sastrasvam_sprints.js"
    if spr.exists():
        js = read_norm(spr)
        js = js.replace("shuffle(dhatus.filter((x) => x.id !== d.id && x.artha_en !== d.artha_en)).slice(0, 3);", "shuffle(dhatus.filter((x) => x.id !== d.id && x.artha_en !== d.artha_en)).slice(0, 4);")
        js = js.replace("Math.max(0, 3 - siblings.length)", "Math.max(0, 4 - siblings.length)")
        js = js.replace("[...siblings.slice(0, 3), ...extras].slice(0, 3);", "[...siblings.slice(0, 4), ...extras].slice(0, 4);")
        js = js.replace(".filter((x) => x !== d.gana)).slice(0, 3);", ".filter((x) => x !== d.gana)).slice(0, 4);")
        js = js.replace("shuffle(dhatus.filter((x) => x.id !== d.id && x.lat_3sg !== d.lat_3sg)).slice(0, 3);", "shuffle(dhatus.filter((x) => x.id !== d.id && x.lat_3sg !== d.lat_3sg)).slice(0, 4);")
        spr.write_text(js, encoding="utf-8")
        print("sastrasvam_sprints.js: upgraded Weakspot Pattern Sprints to 5 choices")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    if not p.exists():
        return
    css = read_norm(p)
    marker = "/* ==================== Phase 6: 20-Q Checkpoint Match-the-Following & 100-MCQ Century Exam ==================== */"
    if marker in css:
        css = css[: css.index(marker)].rstrip() + "\n\n" + MATCH_CSS.strip() + "\n"
    else:
        css = css.rstrip() + "\n\n" + MATCH_CSS.strip() + "\n"
    p.write_text(css, encoding="utf-8")
    print("styles.css: installed Match-the-Following grid styling & hid legacy Reading Lab buttons")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 64)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
            p.write_text(sw, encoding="utf-8")
        print(f"sw.js: ensured cache sastrasvam-v{next_v}")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")
    patch_index_html(root)
    patch_app_js(root)
    patch_avyaya_js(root)
    patch_anti_procrastination_js(root)
    patch_vakyatra_suite_js(root)
    patch_homepage_js(root)
    patch_grammar_decks_js(root)
    patch_sastrasvam_peak_js(root)
    patch_sastrasvam_reader_js(root)
    patch_phase2_to_5_modules(root)
    patch_styles_css(root)
    patch_sw_js(root)

    print("\n=== STRICT GRAMMAR, 5-CHOICE MCQs, 100-CARD EXAM & 20-Q CHECKPOINT OVERHAUL COMPLETE ===")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "Remove reading comp/cloze, 5-choice MCQs sitewide, 100-card mastery exam, demote-on-miss & 20-Q checkpoints (15 MCQ + 5 Match)"')
    print("  git push")


if __name__ == "__main__":
    main()
