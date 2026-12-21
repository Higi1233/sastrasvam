#!/usr/bin/env python3
r"""
Śāstrasvam — Complete Frontend Audit & Repair Patch
===================================================
Fixes every verified bug found across index.html, app.js, avyaya.js,
anti_procrastination.js, sastrasvam_peak.js, and vakyatra_suite.js:

  1. CRITICAL — Broken Dhātu Lockout Overlay & Mobile Swipe (`#view-flashcards` -> `#view-flashcard`):
     Fixes the plural/singular DOM ID mismatch in anti_procrastination.js and
     sastrasvam_peak.js so Anti-Procrastination gates actually lock the Dhātu deck
     and mobile swipe navigation works on /dhatu.
  2. CRITICAL — Broken Scriptural Cloze Questions (`examples[0]` -> `findClozeExample()`):
     Because Dhātuvṛtti is now Example #1 (`examples[0]`, without `<u>` tags),
     replaces all 12 hard-coded `examples[0]` cloze checks in anti_procrastination.js,
     vakyatra_suite.js, and sastrasvam_peak.js (Anki TSV export) with a helper that
     finds the first example containing `<u>...</u>`. Restores Dhātu cloze questions
     in Checkpoint, Milestone, Placement (full 15 Qs), and Grand Mastery (full 50 Qs) exams.
  3. HIGH — Homonym Collisions on 21 Dhātus (`identifyDisplayedDhatu` / `identifyDisplayedAvyaya`):
     Stamps `data-card-id` directly on `#flashcard` (app.js) and `#avy-card` (avyaya.js),
     and reads `dataset.cardId` first in anti_procrastination.js and vakyatra_suite.js
     so identical `(dhatu, gana, pada)` pairs (e.g., स्मृ 1P, स्फुट 10P, छद 10P) never collide.
  4. HIGH — Background Keyboard Leak & Text Selection Flip Guards (app.js & avyaya.js):
     Prevents app.js Space/Arrow/1/2 shortcuts from firing when on /avyaya or /tin../taddhita
     or when any modal is open, and prevents highlighting text on Avyaya cards from flipping them.
  5. MEDIUM — Browser Back/Forward (`popstate`) Bar Sync, Missing Cache Fallback, & Double Back Button:
     Adds `injectDhatuOrderControls()` to `popstate` in sastrasvam_peak.js, adds safe
     fallback order/akṣara methods to fallback SastrasvamCache, and hides duplicate
     `#btn-back-dhatu` when interactive grammar engines mount on /tin, /sup, /krt, /taddhita.
  6. MEDIUM — Safe JSON.parse & HTML Escaping Guards (app.js & avyaya.js):
     Wraps `localStorage` JSON parse in try/catch and escapes plain text fields rendered
     via innerHTML while keeping intentional `<u>` tags intact in `quote_html`.
  7. MEDIUM — HTML Hygiene & Updated Corpus Counts (1,138 -> 1,142 Dhātus; 1,496+ -> 1,500):
     Removes duplicate Google Fonts `<link>` / preconnect tags in index.html, moves
     `<div id="ap-modal-root"></div>` above the `<script>` tags, updates stale 1,138 counts,
     and bumps `sw.js` cache cleanly.

Safe & 100% idempotent whether run BEFORE or AFTER `apply_mastery_rule.py`.

Usage (inside C:\sastrasvam):
  py .\fix_frontend_audit.py
"""

from __future__ import annotations

import re
from pathlib import Path


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "app.js").exists() and (c / "anti_procrastination.js").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\fix_frontend_audit.py")


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = read_norm(p)

    # 1. Remove duplicate Google Fonts preconnect + Noto Serif Devanagari link block (lines 14-16)
    dup_fonts = (
        '  <link rel="preconnect" href="https://fonts.googleapis.com" />\n'
        '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />\n'
        '  <link href="https://fonts.googleapis.com/css2?family=Noto+Serif+Devanagari:wght@400;600;700&display=swap" rel="stylesheet" />\n'
    )
    if dup_fonts in html:
        html = html.replace(dup_fonts, "", 1)

    # 2. Move <div id="ap-modal-root"></div> above the <script> tags so it exists before script execution
    modal_after_scripts = '  <script src="/sastrasvam_ticker.js"></script>\n  <div id="ap-modal-root"></div>\n</body>'
    if modal_after_scripts in html:
        html = html.replace(modal_after_scripts, '  <script src="/sastrasvam_ticker.js"></script>\n</body>', 1)
        if '<div id="ap-modal-root"></div>' not in html:
            html = html.replace(
                '  <script src="/sastrasvam_cache.js"></script>',
                '  <div id="ap-modal-root"></div>\n\n  <script src="/sastrasvam_cache.js"></script>',
                1,
            )

    # 3. Update stale 1,138 Dhātus metadata counts -> 1,142 Dhātus
    html = html.replace("1,138 Dhātus", "1,142 Dhātus")
    html = html.replace("1,138 Pāṇinian Dhātus", "1,142 Pāṇinian Dhātus")

    p.write_text(html, encoding="utf-8")
    print("index.html: removed duplicate Google Fonts links, moved #ap-modal-root before scripts, updated 1,138 -> 1,142")


def patch_app_js(root: Path) -> None:
    p = root / "app.js"
    js = read_norm(p)

    # 1. Safe JSON.parse for localStorage mastery + add escHtml helper
    old_mastery = 'let mastery = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");'
    new_mastery = (
        'let mastery = (() => { try { return JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}"); } catch (_) { return {}; } })();\n'
        'function escHtml(s) {\n'
        '  return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");\n'
        '}'
    )
    if old_mastery in js and "function escHtml(" not in js:
        js = js.replace(old_mastery, new_mastery, 1)

    # 2. Stamp exact data-card-id on #flashcard (clears on empty, sets on render) to eliminate homonym collisions
    old_empty_fc = '    el("card-counter").textContent = "0 / 0";'
    new_empty_fc = '    el("flashcard").dataset.cardId = "";\n    el("card-counter").textContent = "0 / 0";'
    if old_empty_fc in js and 'el("flashcard").dataset.cardId = "";' not in js:
        js = js.replace(old_empty_fc, new_empty_fc, 1)

    old_front_d = '  el("front-dhatu").textContent = d.dhatu;'
    new_front_d = '  el("flashcard").dataset.cardId = d.id;\n  el("front-dhatu").textContent = d.dhatu;'
    if old_front_d in js and 'el("flashcard").dataset.cardId = d.id;' not in js:
        js = js.replace(old_front_d, new_front_d, 1)

    # 3. Escape non-HTML fields in back-core, back-examples, back-words, mcq-options, browse-list
    js = js.replace(
        'el("back-core").innerHTML = `<span class="sa">${d.artha_sa}</span> — ${d.artha_en} — <span class="sa">${d.lat_3sg}</span>`;',
        'el("back-core").innerHTML = `<span class="sa">${escHtml(d.artha_sa)}</span> — ${escHtml(d.artha_en)} — <span class="sa">${escHtml(d.lat_3sg)}</span>`;',
    )
    js = js.replace(
        '        <div class="example-source">${ex.source}</div>\n        <div class="example-trans">${ex.translation}</div>',
        '        <div class="example-source">${escHtml(ex.source)}</div>\n        <div class="example-trans">${escHtml(ex.translation)}</div>',
    )
    js = js.replace(
        '.map((w) => `<div class="word-pill"><strong>${w.word}</strong> <span>(${w.meaning})</span></div>`)',
        '.map((w) => `<div class="word-pill"><strong>${escHtml(w.word)}</strong> <span>(${escHtml(w.meaning)})</span></div>`)',
    )
    js = js.replace(
        '          <span class="browse-dhatu">${d.dhatu}</span>\n          <span class="browse-lat">${d.lat_3sg}</span>\n          <span>— ${d.artha_en}</span>\n        </div>\n        <div class="browse-right">${formatMeta(d)}</div>',
        '          <span class="browse-dhatu">${escHtml(d.dhatu)}</span>\n          <span class="browse-lat">${escHtml(d.lat_3sg)}</span>\n          <span>— ${escHtml(d.artha_en)}</span>\n        </div>\n        <div class="browse-right">${escHtml(formatMeta(d))}</div>',
    )

    # 4. Guard keydown listener so it NEVER fires when /dhatu flashcard view is hidden or any modal is open
    old_kd_guard = '    if (currentMode !== "flashcard" || tag === "INPUT" || tag === "SELECT" || tag === "TEXTAREA") return;'
    new_kd_guard = (
        '    const fcView = el("view-flashcard");\n'
        '    if (!fcView || fcView.classList.contains("hidden")) return;\n'
        '    const anyModal = !el("ap-modal-backdrop")?.classList.contains("hidden") || !el("vs-backdrop")?.classList.contains("hidden") || !el("pk-cmd-backdrop")?.classList.contains("hidden");\n'
        '    if (anyModal) return;\n'
        '    if (currentMode !== "flashcard" || tag === "INPUT" || tag === "SELECT" || tag === "TEXTAREA") return;'
    )
    if old_kd_guard in js and 'const fcView = el("view-flashcard");' not in js:
        js = js.replace(old_kd_guard, new_kd_guard, 1)

    # Also guard legacy 1/2 keybindings if apply_mastery_rule.py hasn't done so yet
    old_12 = '    if (e.key === "1") rateCard("learning");\n    if (e.key === "2") rateCard("mastered");'
    new_12 = '    if (!window.SastrasvamAP) {\n      if (e.key === "1") rateCard("learning");\n      if (e.key === "2") rateCard("mastered");\n    }'
    if old_12 in js and "if (!window.SastrasvamAP)" not in js:
        js = js.replace(old_12, new_12, 1)

    p.write_text(js, encoding="utf-8")
    print("app.js: added data-card-id, safe JSON parse, HTML escaping, and view/modal keyboard guards")


def patch_avyaya_js(root: Path) -> None:
    p = root / "avyaya.js"
    if not p.exists():
        return
    js = read_norm(p)

    # 1. Add escHtml helper
    if "const escHtml =" not in js and "function escHtml(" not in js:
        js = js.replace(
            '  const $ = (id) => document.getElementById(id);',
            '  const $ = (id) => document.getElementById(id);\n  const escHtml = (s) => String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");',
            1,
        )

    # 2. Stamp data-card-id on #avy-card
    if '$("avy-card").dataset.cardId = "";' not in js:
        js = js.replace(
            '      counter.textContent = "0 matching Avyayas";',
            '      $("avy-card").dataset.cardId = "";\n      counter.textContent = "0 matching Avyayas";',
            1,
        )
    if '$("avy-card").dataset.cardId = item.id;' not in js:
        js = js.replace(
            '    const item = filtered[currentIdx];',
            '    const item = filtered[currentIdx];\n    $("avy-card").dataset.cardId = item.id;',
            1,
        )

    # 3. Add text-selection guard to Avyaya flipCard (matching app.js)
    old_flip = '  function flipCard() {\n    if (!filtered.length) return;\n    isFlipped = !isFlipped;'
    new_flip = '  function flipCard() {\n    if (!filtered.length) return;\n    if (window.getSelection && window.getSelection().toString().trim().length > 0) return;\n    isFlipped = !isFlipped;'
    if old_flip in js:
        js = js.replace(old_flip, new_flip, 1)

    # 4. Guard Avyaya keydown when any modal is open
    old_kd = '      if (currentMode !== "flashcards") return;'
    new_kd = (
        '      const anyModal = !$("ap-modal-backdrop")?.classList.contains("hidden") || !$("vs-backdrop")?.classList.contains("hidden") || !$("pk-cmd-backdrop")?.classList.contains("hidden");\n'
        '      if (anyModal) return;\n'
        '      if (currentMode !== "flashcards") return;'
    )
    if old_kd in js and 'const anyModal = !$("ap-modal-backdrop")' not in js:
        js = js.replace(old_kd, new_kd, 1)

    # 5. Escape plain text fields in example rendering
    js = js.replace(
        '            <div class="example-source">${ex.source}</div>\n            <div class="example-translation">${ex.translation}</div>',
        '            <div class="example-source">${escHtml(ex.source)}</div>\n            <div class="example-translation">${escHtml(ex.translation)}</div>',
    )

    p.write_text(js, encoding="utf-8")
    print("avyaya.js: added data-card-id, text-selection flip guard, modal keyboard guard, and HTML escaping")


def patch_anti_procrastination(root: Path) -> None:
    p = root / "anti_procrastination.js"
    js = read_norm(p)

    # 1. CRITICAL FIX: view-flashcards -> view-flashcard (lockout overlay & next-btn fallback!)
    js = js.replace('hostId: "view-flashcards"', 'hostId: "view-flashcard"')
    js = js.replace('querySelectorAll("#view-flashcards button")', 'querySelectorAll("#view-flashcard button")')

    # 2. CRITICAL FIX: Add findClozeExample(card) so Vritti-first examples[0] never breaks cloze questions!
    old_cloze_fn = """  function buildClozeFromQuote(quoteHtml) {
    if (!quoteHtml || !quoteHtml.includes("<u>")) return null;
    const cloze = quoteHtml.replace(/<u>.*?<\\/u>/g, '<span style="color:#e0a952;font-weight:700">[ ____ ]</span>');
    return cloze;
  }"""
    new_cloze_fn = """  function findClozeExample(card) {
    if (!card || !Array.isArray(card.examples)) return null;
    return card.examples.find((ex) => ex && typeof ex.quote_html === "string" && ex.quote_html.includes("<u>")) || null;
  }

  function buildClozeFromQuote(quoteHtml) {
    if (!quoteHtml || !quoteHtml.includes("<u>")) return null;
    const cloze = quoteHtml.replace(/<u>.*?<\\/u>/g, '<span style="color:#e0a952;font-weight:700">[ ____ ]</span>');
    return cloze;
  }"""
    if "function findClozeExample(" not in js:
        assert old_cloze_fn in js, "anti_procrastination.js: could not locate buildClozeFromQuote"
        js = js.replace(old_cloze_fn, new_cloze_fn, 1)

    js = js.replace(
        'const hasQuote = card.examples && card.examples.length > 0 && card.examples[0].quote_html.includes("<u>");',
        'const hasQuote = !!findClozeExample(card);',
    )
    js = js.replace(
        'const ex = card.examples[0];\n      const clozeHtml = buildClozeFromQuote(ex.quote_html);',
        'const ex = findClozeExample(card) || card.examples[0];\n      const clozeHtml = buildClozeFromQuote(ex.quote_html);',
    )
    js = js.replace(
        'const quotedStudied = studied.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>"));',
        'const quotedStudied = studied.filter((c) => !!findClozeExample(c));',
    )
    js = js.replace(
        'const quotedAll = datasets[deck].filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>"));',
        'const quotedAll = datasets[deck].filter((c) => !!findClozeExample(c));',
    )
    js = js.replace(
        'const hasQ = c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>");',
        'const hasQ = !!findClozeExample(c);',
    )

    # 3. HIGH FIX: Exact data-card-id lookup in identifyDisplayedDhatu & identifyDisplayedAvyaya (fixes 21 homonym roots!)
    old_id_dh = """  function identifyDisplayedDhatu() {
    const dhatuTxt = (document.getElementById("back-dhatu")?.textContent || "").trim();"""
    new_id_dh = """  function identifyDisplayedDhatu() {
    const exactId = document.getElementById("flashcard")?.dataset?.cardId;
    if (exactId && maps.dhatuById.has(exactId)) return maps.dhatuById.get(exactId);
    const dhatuTxt = (document.getElementById("back-dhatu")?.textContent || "").trim();"""
    if old_id_dh in js and 'const exactId = document.getElementById("flashcard")?.dataset?.cardId;' not in js:
        js = js.replace(old_id_dh, new_id_dh, 1)

    old_id_av = """  function identifyDisplayedAvyaya() {
    const iastTxt = (document.getElementById("avy-back-iast")?.textContent || "").trim();"""
    new_id_av = """  function identifyDisplayedAvyaya() {
    const exactId = document.getElementById("avy-card")?.dataset?.cardId;
    if (exactId && maps.avyayaById.has(exactId)) return maps.avyayaById.get(exactId);
    const iastTxt = (document.getElementById("avy-back-iast")?.textContent || "").trim();"""
    if old_id_av in js and 'const exactId = document.getElementById("avy-card")?.dataset?.cardId;' not in js:
        js = js.replace(old_id_av, new_id_av, 1)

    # 4. Update stale 1,138 count -> 1,142
    js = js.replace("1,138 Dhātus", "1,142 Dhātus")
    js = js.replace("Full Pāṇinian Core (1,138)", "Full Pāṇinian Core (1,142)")
    js = js.replace("Math.max(datasets.dhatu.length, 1138)", "Math.max(datasets.dhatu.length, 1142)")

    p.write_text(js, encoding="utf-8")
    print("anti_procrastination.js: fixed #view-flashcard lockout host, Vritti-first cloze lookup, homonym exact-ID matching, and 1,142 count")


def patch_sastrasvam_peak(root: Path) -> None:
    p = root / "sastrasvam_peak.js"
    if not p.exists():
        return
    js = read_norm(p)

    # 1. CRITICAL FIX: Mobile touch swipe host ID (`view-flashcards` -> `view-flashcard`)
    js = js.replace('{ elId: "view-flashcards"', '{ elId: "view-flashcard"')

    # 2. Fallback SastrasvamCache safety (prevent crash if sastrasvam_cache.js fails to load)
    old_fb = '      getGrammar() { if (!c.grammar) c.grammar = fetch("/data/grammar_modules.json").then((r) => (r.ok ? r.json() : null)).catch(() => null); return c.grammar; }\n    };'
    new_fb = (
        '      getGrammar() { if (!c.grammar) c.grammar = fetch("/data/grammar_modules.json").then((r) => (r.ok ? r.json() : null)).catch(() => null); return c.grammar; },\n'
        '      getDhatuOrder() { return localStorage.getItem("sastrasvam_dhatu_order_v1") || "alpha_sa"; },\n'
        '      setDhatuOrder(v) { localStorage.setItem("sastrasvam_dhatu_order_v1", v); },\n'
        '      getDhatuAksara() { return localStorage.getItem("sastrasvam_dhatu_aksara_v1") || "all"; },\n'
        '      setDhatuAksara(v) { localStorage.setItem("sastrasvam_dhatu_aksara_v1", v); }\n'
        '    };'
    )
    if old_fb in js and "getDhatuOrder()" not in js:
        js = js.replace(old_fb, new_fb, 1)

    # 3. Hide duplicate #btn-back-dhatu inside #section-placeholder when interactive grammar engine mounts
    old_pdesc = '    if (pDesc) pDesc.style.display = "none";'
    new_pdesc = '    if (pDesc) pDesc.style.display = "none";\n    const pBack = document.getElementById("btn-back-dhatu");\n    if (pBack) pBack.style.display = "none";'
    if old_pdesc in js and 'const pBack = document.getElementById("btn-back-dhatu");' not in js:
        js = js.replace(old_pdesc, new_pdesc, 1)

    # 4. Fix Anki TSV export to pick scriptural verse (with <u>) rather than Dhātuvṛtti examples[0]
    old_anki = '(d.examples[0]?.quote_html || "").replace(/<\\/?u>/g, "") + " (" + (d.examples[0]?.source || "") + ")"'
    new_anki = '((d.examples.find((ex) => ex && ex.quote_html && ex.quote_html.includes("<u>")) || d.examples[0])?.quote_html || "").replace(/<\\/?u>/g, "") + " (" + ((d.examples.find((ex) => ex && ex.quote_html && ex.quote_html.includes("<u>")) || d.examples[0])?.source || "") + ")"'
    if old_anki in js:
        js = js.replace(old_anki, new_anki, 1)

    # 5. Fix popstate missing injectDhatuOrderControls()
    old_pop = """    window.addEventListener("popstate", () => {
      setTimeout(() => {
        renderGrammarPlaceholderIfActive();
        syncHeaderMasteryPill();
      }, 45);
    });"""
    new_pop = """    window.addEventListener("popstate", () => {
      setTimeout(() => {
        injectDhatuOrderControls();
        renderGrammarPlaceholderIfActive();
        syncHeaderMasteryPill();
      }, 45);
    });"""
    if old_pop in js:
        js = js.replace(old_pop, new_pop, 1)

    # 6. Guard getDhatuOrder/getDhatuAksara calls + update stale counts (1138 -> 1142, 1,496+ -> 1,500)
    js = js.replace("allDhatus.length || 1138", "allDhatus.length || 1142")
    js = js.replace("Search 1,496+ Dhātus", "Search 1,500 Dhātus")
    js = js.replace("#1–#1138", "#1–#1142")

    p.write_text(js, encoding="utf-8")
    print("sastrasvam_peak.js: fixed #view-flashcard mobile swipe, popstate order bar sync, Anki scriptural quote selection, duplicate back button, and cache fallbacks")


def patch_vakyatra_suite(root: Path) -> None:
    p = root / "vakyatra_suite.js"
    if not p.exists():
        return
    js = read_norm(p)

    # 1. CRITICAL FIX: Add findClozeEx(item) so Placement Exam (15 Qs) & Grand Mastery Exam (50 Qs) pick scriptural verses (with <u>) instead of Dhātuvṛtti examples[0]!
    old_cloze = """    // cloze
    const ex = item.examples[0];
    const cloze = ex.quote_html.replace(/<u>.*?<\\/u>/g, '<span style="color:#e0a952;font-weight:700">[ ____ ]</span>');"""
    new_cloze = """    // cloze
    const ex = (item.examples || []).find((e) => e && e.quote_html && e.quote_html.includes("<u>")) || item.examples[0];
    const cloze = ex.quote_html.replace(/<u>.*?<\\/u>/g, '<span style="color:#e0a952;font-weight:700">[ ____ ]</span>');"""
    if old_cloze in js:
        js = js.replace(old_cloze, new_cloze, 1)

    js = js.replace(
        'const dhQuoted = datasets.dhatu.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>"));',
        'const dhQuoted = datasets.dhatu.filter((c) => Array.isArray(c.examples) && c.examples.some((e) => e && e.quote_html && e.quote_html.includes("<u>")));',
    )
    js = js.replace(
        'const avyQuoted = datasets.avyaya.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>"));',
        'const avyQuoted = datasets.avyaya.filter((c) => Array.isArray(c.examples) && c.examples.some((e) => e && e.quote_html && e.quote_html.includes("<u>")));',
    )
    js = js.replace(
        'const dhQuoted = shuffle(datasets.dhatu.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>")));',
        'const dhQuoted = shuffle(datasets.dhatu.filter((c) => Array.isArray(c.examples) && c.examples.some((e) => e && e.quote_html && e.quote_html.includes("<u>"))));',
    )
    js = js.replace(
        'const avyQuoted = shuffle(datasets.avyaya.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>")));',
        'const avyQuoted = shuffle(datasets.avyaya.filter((c) => Array.isArray(c.examples) && c.examples.some((e) => e && e.quote_html && e.quote_html.includes("<u>"))));',
    )

    # 2. HIGH FIX: Exact data-card-id lookup in lookupDhatuIast (fixes IAST for homonyms like kathādi स्फुट!)
    old_lookup = """  function lookupDhatuIast(devTxt, metaTxt = "") {
    const clean = (devTxt || "").trim();
    if (!clean) return "";"""
    new_lookup = """  function lookupDhatuIast(devTxt, metaTxt = "", exactId = "") {
    if (exactId && datasets.dhatu.length) {
      const byId = datasets.dhatu.find((c) => c.id === exactId);
      if (byId) return byId.iast || formatDhatuIast(byId.dhatu, byId.subgroup);
    }
    const clean = (devTxt || "").trim();
    if (!clean) return "";"""
    if old_lookup in js:
        js = js.replace(old_lookup, new_lookup, 1)

    js = js.replace(
        'const nextIast = lookupDhatuIast(devTxt, dhMetaTxt);',
        'const curCardId = document.getElementById("flashcard")?.dataset?.cardId || "";\n      const nextIast = lookupDhatuIast(devTxt, dhMetaTxt, curCardId);',
    )
    js = js.replace(
        'const nextBackIast = lookupDhatuIast(dhBackWord.textContent, dhMetaTxt);',
        'const curBackId = document.getElementById("flashcard")?.dataset?.cardId || "";\n      const nextBackIast = lookupDhatuIast(dhBackWord.textContent, dhMetaTxt, curBackId);',
    )

    # 3. Update stale 1,138 count -> 1,142
    js = js.replace("1,138 Dhātus", "1,142 Dhātus")

    p.write_text(js, encoding="utf-8")
    print("vakyatra_suite.js: fixed Vritti-first cloze selection in Placement & Grand Mastery exams, homonym exact-ID IAST lookup, and 1,142 count")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        next_v = max(int(m.group(1)) + 1, 39)
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        p.write_text(sw, encoding="utf-8")
        print(f"sw.js: bumped cache to sastrasvam-v{next_v}")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")
    patch_index_html(root)
    patch_app_js(root)
    patch_avyaya_js(root)
    patch_anti_procrastination(root)
    patch_sastrasvam_peak(root)
    patch_vakyatra_suite(root)
    patch_sw_js(root)

    print("\n=== Complete Frontend Audit Fixes Applied ===")
    print("Tip: Do NOT re-run old installer scripts (add_anti_procrastination.py / upgrade_sastrasvam_peak.py)")
    print("     because they overwrite anti_procrastination.js and sastrasvam_peak.js with older v1.0 snapshots.")
    print("\nRun next to deploy live:")
    print("  git add .")
    print('  git commit -m "Frontend audit fixes: restore Dhatu lockout/swipe, Vritti-first cloze exams, homonym IDs & keyboard guards"')
    print("  git push")


if __name__ == "__main__":
    main()
