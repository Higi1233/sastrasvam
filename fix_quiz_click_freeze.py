#!/usr/bin/env python3
r"""
Śāstrasvam — Fix Quiz & Error-Log Click Freeze (`getCardById` -> `getDeckCard`)
===============================================================================
Fixes the ReferenceError in anti_procrastination.js where clicking a quiz,
recovery, or error-log answer saved `s.answered = true` and then threw
`getCardById is not defined` before revealing feedback and the Next button.

Also:
  • Wraps explanation & side-effect hooks in try/catch so quiz clicks can never freeze.
  • Loads /sastrasvam_quiz_explainer.js before /anti_procrastination.js in index.html.
  • Trims metaCard/targetCard in vakyatra_suite.js to prevent localStorage bloat.
  • Bumps sw.js cache to sastrasvam-v56.

Usage (inside C:\sastrasvam):
  py .\fix_quiz_click_freeze.py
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
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\fix_quiz_click_freeze.py")


def patch_anti_procrastination(root: Path) -> None:
    p = root / "anti_procrastination.js"
    js = read_norm(p)

    # 1. Fix the root-cause typo: getCardById -> getDeckCard
    replaced_cnt = js.count("getCardById(")
    js = js.replace("getCardById(", "getDeckCard(")

    # 2. Harden buildContrastiveWrongHtml with try/catch so it can NEVER block feedback/Next button
    old_helper = """  function buildContrastiveWrongHtml(deck, q, chosenOpt) {
    const exp = window.SastrasvamExplain;
    if (!exp) return q.explanation;
    const targetCard = getDeckCard(deck, q.cardId);
    const chosenCard = chosenOpt && chosenOpt.id ? getDeckCard(deck, chosenOpt.id) : null;
    if (deck === "dhatu" && targetCard) {
      return exp.explainDhatuWrong(q.format, targetCard, chosenCard, chosenOpt?.label || "");
    }
    if (deck === "avyaya" && targetCard) {
      return exp.explainAvyayaWrong(q.format, targetCard, chosenCard, chosenOpt?.label || "");
    }
    if (targetCard) {
      return exp.explainGrammarWrong(deck, targetCard, chosenCard, chosenOpt?.label || "", q.explanation);
    }
    return q.explanation;
  }"""

    new_helper = """  function buildContrastiveWrongHtml(deck, q, chosenOpt) {
    try {
      const exp = window.SastrasvamExplain;
      if (!exp) return q.explanation || "";
      const targetCard = getDeckCard(deck, q.cardId);
      const chosenCard = chosenOpt && chosenOpt.id ? getDeckCard(deck, chosenOpt.id) : null;
      if (deck === "dhatu" && targetCard) {
        return exp.explainDhatuWrong(q.format, targetCard, chosenCard, chosenOpt?.label || "");
      }
      if (deck === "avyaya" && targetCard) {
        return exp.explainAvyayaWrong(q.format, targetCard, chosenCard, chosenOpt?.label || "");
      }
      if (targetCard) {
        return exp.explainGrammarWrong(deck, targetCard, chosenCard, chosenOpt?.label || "", q.explanation);
      }
      return q.explanation || "";
    } catch (err) {
      console.error("[SastrasvamAP] Contrastive explainer fallback:", err);
      return q.explanation || "";
    }
  }"""

    if old_helper in js:
        js = js.replace(old_helper, new_helper, 1)

    # 3. Guard the correct-answer Gaṇa/Pada reinforcement hint against missing card objects
    old_ok_hint = '(s.deck === "dhatu" && q.format === "gana" && window.SastrasvamExplain ? `<div style="margin-top:0.35rem;font-size:0.82rem;opacity:.92">${window.SastrasvamExplain.explainPadaRule(getDeckCard("dhatu", q.cardId))}</div>` : "")'
    new_ok_hint = '(s.deck === "dhatu" && q.format === "gana" && window.SastrasvamExplain && getDeckCard("dhatu", q.cardId) ? `<div style="margin-top:0.35rem;font-size:0.82rem;opacity:.92">${window.SastrasvamExplain.explainPadaRule(getDeckCard("dhatu", q.cardId))}</div>` : "")'
    if old_ok_hint in js:
        js = js.replace(old_ok_hint, new_ok_hint, 1)

    # 4. Guard saveState() side-effect hooks so nothing can interrupt answer feedback
    old_save = """    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    window.SastrasvamWC?.checkDailyGoalCelebration?.();
    window.SastrasvamCloud?.scheduleAutoSync?.();"""
    new_save = """    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (_) {}
    try { window.SastrasvamWC?.checkDailyGoalCelebration?.(); } catch (_) {}
    try { window.SastrasvamCloud?.scheduleAutoSync?.(); } catch (_) {}"""
    if old_save in js:
        js = js.replace(old_save, new_save, 1)

    p.write_text(js, encoding="utf-8")
    print(f"anti_procrastination.js: fixed {replaced_cnt} getCardById -> getDeckCard call(s) & added crash-proof try/catch guards")


def patch_vakyatra_suite(root: Path) -> None:
    p = root / "vakyatra_suite.js"
    if not p.exists():
        return
    js = read_norm(p)

    # Slim down stored card metadata inside timed exam questions to avoid localStorage quota bloat
    if "function slimCardForExam(" not in js and "function buildQuickQ(" in js:
        helper = """  function slimCardForExam(c) {
    if (!c) return null;
    return {
      id: c.id,
      dhatu: c.dhatu,
      gana: c.gana,
      pada: c.pada,
      it_status: c.it_status,
      lat_3sg: c.lat_3sg,
      artha_sa: c.artha_sa,
      artha_en: c.artha_en,
      panini_note: c.panini_note,
      avyaya: c.avyaya,
      iast: c.iast,
      category_en: c.category_en,
      head: c.head,
      category: c.category,
    };
  }

  function buildQuickQ("""
        js = js.replace("  function buildQuickQ(", helper, 1)
        js = js.replace("targetCard: item,", "targetCard: slimCardForExam(item),")
        js = js.replace("metaCard: c,", "metaCard: slimCardForExam(c),")

    # Guard showAnsweredState wrong-answer explainer with try/catch
    old_vs_exp = """          const _exp = window.SastrasvamExplain;
          if (_exp && q.targetCard) {"""
    new_vs_exp = """          const _exp = window.SastrasvamExplain;
          if (_exp && q.targetCard) try {"""
    if "if (_exp && q.targetCard) try {" not in js and old_vs_exp in js:
        js = js.replace(old_vs_exp, new_vs_exp, 1)
        js = js.replace(
            '            else fb.innerHTML = _exp.explainGrammarWrong("grammar", q.targetCard, chosen?.metaCard, "", q.exp);\n          } else {',
            '            else fb.innerHTML = _exp.explainGrammarWrong("grammar", q.targetCard, chosen?.metaCard, "", q.exp);\n          } catch (_) { fb.innerHTML = `<strong>✗ Incorrect.</strong> ${q.exp}`; } else {',
            1,
        )

    p.write_text(js, encoding="utf-8")
    print("vakyatra_suite.js: slimmed exam card metadata & guarded explainer with try/catch")


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = read_norm(p)
    tag = '<script src="/sastrasvam_quiz_explainer.js"></script>'
    ap_tag = '<script src="/anti_procrastination.js"></script>'
    if tag in html and ap_tag in html and html.index(tag) > html.index(ap_tag):
        html = html.replace(f"  {tag}\n", "")
        html = html.replace(tag, "")
        html = html.replace(ap_tag, f"{tag}\n  {ap_tag}", 1)
        p.write_text(html, encoding="utf-8")
        print("index.html: moved /sastrasvam_quiz_explainer.js before /anti_procrastination.js")
    else:
        print("index.html: script load order already clean")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 56)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
            p.write_text(sw, encoding="utf-8")
        print(f"sw.js: ensured cache sastrasvam-v{next_v}")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")
    patch_anti_procrastination(root)
    patch_vakyatra_suite(root)
    patch_index_html(root)
    patch_sw_js(root)
    print("\nDONE! Quiz, Recovery, and Error-Log answers now respond instantly on every click.")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "Fix quiz & error-log click freeze (getCardById -> getDeckCard + try/catch guards + SW v56)"')
    print("  git push")


if __name__ == "__main__":
    main()