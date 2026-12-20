#!/usr/bin/env python3
r"""
Śāstrasvam — Alphabetical Study Order & Akṣara Filter Installer
===============================================================
Adds persistent Study Order selection across BOTH /dhatu and /avyaya:
  - Sanskrit Alphabetical (अ → ह · exact Dhātu-Saṅgraha Varṇamālā order,
    ignoring leading it-markers [ṭu]/[ḍu]/[ñi]/[o]/[ī] just like your PDF)
  - Pāṇinian Gaṇa Order (1 → 10)
  - Scriptural Quotes First (अ → ह)
  - IAST Alphabetical (A → Z)
  - Reverse Sanskrit (ह → अ)
  - Per-Akṣara Dhātu Filter (अ through ह with live root counts)
  - Live Avyaya Study Order selector (अ→ह, ह→अ, By Category, Quotes First, A→Z)

Safe & idempotent — can be re-run cleanly.

Usage (inside C:\sastrasvam):
  py .\add_alphabetical_study_mode.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

SANSKRIT_ORDER = [
    "a", "ā", "i", "ī", "u", "ū", "ṛ", "ṝ", "ḷ", "ḹ", "e", "ai", "o", "au",
    "ṁ", "ṃ", "ḥ",
    "k", "kh", "g", "gh", "ṅ",
    "c", "ch", "j", "jh", "ñ",
    "ṭ", "ṭh", "ḍ", "ḍh", "ṇ",
    "t", "th", "d", "dh", "n",
    "p", "ph", "b", "bh", "m",
    "y", "r", "l", "v",
    "ś", "ṣ", "s", "h",
]
RANK_MAP = {tok: i + 1 for i, tok in enumerate(SANSKRIT_ORDER)}
TOKENS_BY_LEN = sorted(SANSKRIT_ORDER, key=len, reverse=True)
DEV_FIRST_AKSARA = {
    "a": "अ", "ā": "आ", "i": "इ", "ī": "ई", "u": "उ", "ū": "ऊ",
    "ṛ": "ऋ", "ṝ": "ॠ", "ḷ": "ऌ", "e": "ए", "ai": "ऐ", "o": "ओ", "au": "औ",
    "k": "क", "kh": "ख", "g": "ग", "gh": "घ", "ṅ": "ङ",
    "c": "च", "ch": "छ", "j": "ज", "jh": "झ", "ñ": "ञ",
    "ṭ": "ट", "ṭh": "ठ", "ḍ": "ड", "ḍh": "ढ", "ṇ": "ण",
    "t": "त", "th": "थ", "d": "द", "dh": "ध", "n": "न",
    "p": "प", "ph": "फ", "b": "ब", "bh": "भ", "m": "म",
    "y": "य", "r": "र", "l": "ल", "v": "व",
    "ś": "श", "ṣ": "ष", "s": "स", "h": "ह",
}

NEW_CACHE_JS = r"""/* Śāstrasvam — Shared Data Cache & Study Order Engine (Alphabetical अ→ह / Gaṇa / Scriptural) */
(function () {
  const ORDER_KEY = "sastrasvam_dhatu_order_v1";
  const AKSARA_KEY = "sastrasvam_dhatu_aksara_v1";
  const origFetch = window.fetch.bind(window);
  const c = { dhatu: null, avyaya: null, grammar: null };

  const SKT_ORDER = [
    "a","ā","i","ī","u","ū","ṛ","ṝ","ḷ","ḹ","e","ai","o","au","ṁ","ṃ","ḥ",
    "k","kh","g","gh","ṅ","c","ch","j","jh","ñ","ṭ","ṭh","ḍ","ḍh","ṇ",
    "t","th","d","dh","n","p","ph","b","bh","m","y","r","l","v","ś","ṣ","s","h"
  ];
  const SKT_RANK = Object.fromEntries(SKT_ORDER.map((t, i) => [t, i + 1]));
  const SKT_TOKS = SKT_ORDER.slice().sort((a, b) => b.length - a.length);

  function coreIast(item) {
    let s = (item.iast || item.dhatu || "").toLowerCase().trim();
    s = s.replace(/\s*\([^)]*\)/g, "").trim();
    s = s.replace(/^(?:\[[^\]]+\])+/, "").trim();
    return s.replace(/[\[\]+-]/g, "");
  }

  function sktKey(item) {
    if (typeof item.alpha_rank === "number") return [item.alpha_rank];
    const s = coreIast(item);
    const out = [];
    let i = 0;
    while (i < s.length) {
      if (/\s/.test(s[i])) { i++; continue; }
      let hit = false;
      for (const t of SKT_TOKS) {
        if (s.startsWith(t, i)) { out.push(SKT_RANK[t]); i += t.length; hit = true; break; }
      }
      if (!hit) { out.push(999 + s.charCodeAt(i)); i++; }
    }
    return out;
  }

  function cmpArr(a, b) {
    const n = Math.min(a.length, b.length);
    for (let i = 0; i < n; i++) {
      if (a[i] !== b[i]) return a[i] - b[i];
    }
    return a.length - b.length;
  }

  function sortDhatus(list, orderMode) {
    const arr = list.slice();
    if (orderMode === "alpha_sa") {
      arr.sort((a, b) => cmpArr(sktKey(a), sktKey(b)) || (a.gana - b.gana) || ((a.jg_num || 0) - (b.jg_num || 0)));
    } else if (orderMode === "alpha_rev") {
      arr.sort((a, b) => cmpArr(sktKey(b), sktKey(a)) || (a.gana - b.gana));
    } else if (orderMode === "alpha_az") {
      arr.sort((a, b) => coreIast(a).localeCompare(coreIast(b), "en") || (a.gana - b.gana));
    } else if (orderMode === "quoted_alpha") {
      arr.sort((a, b) => {
        const qa = (a.examples && a.examples.length) ? 0 : 1;
        const qb = (b.examples && b.examples.length) ? 0 : 1;
        if (qa !== qb) return qa - qb;
        return cmpArr(sktKey(a), sktKey(b)) || (a.gana - b.gana);
      });
    } else {
      // "gana" (canonical Pāṇinian Dhātupāṭha order 1 -> 10)
      arr.sort((a, b) => (a.jg_num || 99999) - (b.jg_num || 99999));
    }
    return arr;
  }

  window.SastrasvamCache = {
    getDhatus() {
      if (!c.dhatu) c.dhatu = origFetch("/data/dhatus.json").then((r) => (r.ok ? r.json() : [])).catch(() => []);
      return c.dhatu;
    },
    getAvyayas() {
      if (!c.avyaya) c.avyaya = origFetch("/data/avyayas.json").then((r) => (r.ok ? r.json() : [])).catch(() => []);
      return c.avyaya;
    },
    getGrammar() {
      if (!c.grammar) c.grammar = origFetch("/data/grammar_modules.json").then((r) => (r.ok ? r.json() : null)).catch(() => null);
      return c.grammar;
    },
    getDhatuOrder() {
      return localStorage.getItem(ORDER_KEY) || "gana";
    },
    setDhatuOrder(mode) {
      localStorage.setItem(ORDER_KEY, mode);
    },
    getDhatuAksara() {
      return localStorage.getItem(AKSARA_KEY) || "all";
    },
    setDhatuAksara(ak) {
      localStorage.setItem(AKSARA_KEY, ak);
    },
    sortDhatus
  };

  // Intercept app.js's fetch("/data/dhatus.json") so Flashcards, MCQ & Browse All
  // honor the user's chosen Study Order & Starting Akṣara with zero risk to app.js!
  window.fetch = function (input, init) {
    const url = typeof input === "string" ? input : (input && input.url ? input.url : "");
    if (/\/data\/dhatus\.json(?:$|\?)/.test(url)) {
      return window.SastrasvamCache.getDhatus().then((raw) => {
        const orderMode = window.SastrasvamCache.getDhatuOrder();
        const aksara = window.SastrasvamCache.getDhatuAksara();
        let out = sortDhatus(raw, orderMode);
        if (aksara && aksara !== "all") {
          const filteredByAk = out.filter((d) => d.alpha_aksara === aksara);
          if (filteredByAk.length) out = filteredByAk;
        }
        return new Response(JSON.stringify(out), {
          status: 200,
          headers: { "Content-Type": "application/json; charset=utf-8" }
        });
      });
    }
    return origFetch(input, init);
  };
})();"""
ORDER_BAR_SNIPPET = r"""
  /* -------------------- 7. Study Order & Starting Akṣara Bar (/dhatu) -------------------- */
  function injectDhatuOrderControls() {
    const utilBar = document.getElementById("vs-utility-bar");
    if (!utilBar) return;

    let bar = document.getElementById("pk-order-bar");
    const slug = window.location.pathname.replace(/^\/|\/$/g, "") || "dhatu";
    const isDhatu = slug === "dhatu";

    if (!isDhatu) {
      if (bar) bar.classList.add("hidden");
      return;
    }

    if (!bar) {
      bar = document.createElement("div");
      bar.id = "pk-order-bar";
      bar.className = "pk-order-bar";
      utilBar.insertAdjacentElement("afterend", bar);
    }
    bar.classList.remove("hidden");

    const curOrder = window.SastrasvamCache.getDhatuOrder();
    const curAk = window.SastrasvamCache.getDhatuAksara();

    // Build Sanskrit Varṇamālā akṣara counts in canonical order
    const akOrder = [
      "अ","आ","इ","ई","उ","ऊ","ऋ","ॠ","ऌ","ए","ऐ","ओ","औ",
      "क","ख","ग","घ","ङ","च","छ","ज","झ","ञ","ट","ठ","ड","ढ","ण",
      "त","थ","द","ध","न","प","फ","ब","भ","म","य","र","ल","व","श","ष","स","ह"
    ];
    const counts = {};
    for (const d of allDhatus) {
      if (d.alpha_aksara) counts[d.alpha_aksara] = (counts[d.alpha_aksara] || 0) + 1;
    }
    const akOpts = ['<option value="all">All Akṣaras (अ–ह)</option>']
      .concat(
        akOrder
          .filter((a) => counts[a])
          .map((a) => `<option value="${a}" ${curAk === a ? "selected" : ""}>${a} (${counts[a]})</option>`)
      )
      .join("");

    bar.innerHTML = `
      <div class="pk-order-left">
        <span class="pk-order-lbl">Study Order:</span>
        <select id="pk-dh-order-sel" class="avy-select" aria-label="Dhātu study order">
          <option value="alpha_sa" ${curOrder === "alpha_sa" ? "selected" : ""}>Sanskrit Alphabetical (अ → ह · Dhātu-Saṅgraha)</option>
          <option value="gana" ${curOrder === "gana" ? "selected" : ""}>Pāṇinian Gaṇa Order (1 → 10)</option>
          <option value="quoted_alpha" ${curOrder === "quoted_alpha" ? "selected" : ""}>Scriptural Quotes First (अ → ह)</option>
          <option value="alpha_az" ${curOrder === "alpha_az" ? "selected" : ""}>IAST Alphabetical (A → Z)</option>
          <option value="alpha_rev" ${curOrder === "alpha_rev" ? "selected" : ""}>Reverse Sanskrit (ह → अ)</option>
        </select>
        <select id="pk-dh-ak-sel" class="avy-select" aria-label="Filter Dhātus by starting Sanskrit letter">
          ${akOpts}
        </select>
        ${curAk !== "all" ? `<button type="button" class="vs-btn" id="pk-dh-ak-clear">✕ Clear ${esc(curAk)}</button>` : ""}
      </div>
      <div class="pk-order-hint">
        ${curOrder === "alpha_sa" ? "Sorted अ → ह by core root (ignoring leading [ṭu]/[ḍu]/[ñi]/[o])" : curOrder === "gana" ? "Canonical Bhvādi → Curādi sequence (#1–#1138)" : curOrder === "quoted_alpha" ? "300+ Scriptural roots first in अ → ह order" : curOrder === "alpha_az" ? "Sorted A → Z by core IAST" : "Reverse Varṇamālā order (ह → अ)"}
      </div>`;

    document.getElementById("pk-dh-order-sel").onchange = (e) => {
      window.SastrasvamCache.setDhatuOrder(e.target.value);
      showToast("Switching study order...", "ok");
      setTimeout(() => window.location.reload(), 90);
    };
    document.getElementById("pk-dh-ak-sel").onchange = (e) => {
      window.SastrasvamCache.setDhatuAksara(e.target.value);
      showToast(e.target.value === "all" ? "Showing all Akṣaras (अ–ह)" : `Filtering Dhātus starting with ${e.target.value}`, "ok");
      setTimeout(() => window.location.reload(), 90);
    };
    const clrBtn = document.getElementById("pk-dh-ak-clear");
    if (clrBtn) {
      clrBtn.onclick = () => {
        window.SastrasvamCache.setDhatuAksara("all");
        window.location.reload();
      };
    }
  }
"""
ORDER_CSS = r"""/* ==================== Alphabetical & Custom Study Order Bar ==================== */
.pk-order-bar {
  max-width: 920px;
  margin: 0.45rem auto 0.25rem;
  padding: 0.55rem 0.9rem;
  background: var(--surface, #16181d);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.55rem;
}
.pk-order-bar.hidden { display: none !important; }
.pk-order-left {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.5rem;
}
.pk-order-lbl {
  font-size: 0.78rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
  text-transform: uppercase;
  letter-spacing: 0.03em;
}
.pk-order-hint {
  font-size: 0.76rem;
  color: var(--muted, #9aa0ad);
}"""


def core_iast_for_sort(iast: str) -> str:
    s = (iast or "").strip().lower()
    s = re.sub(r"\s*\([^)]*\)", "", s).strip()
    s = re.sub(r"^(?:\[[^\]]+\])+", "", s).strip()
    return re.sub(r"[\[\]+-]", "", s)


def sanskrit_sort_key(iast: str) -> list[int]:
    core = core_iast_for_sort(iast)
    ranks: list[int] = []
    i, n = 0, len(core)
    while i < n:
        if core[i].isspace():
            i += 1
            continue
        matched = False
        for tok in TOKENS_BY_LEN:
            if core.startswith(tok, i):
                ranks.append(RANK_MAP[tok])
                i += len(tok)
                matched = True
                break
        if not matched:
            ranks.append(999 + ord(core[i]))
            i += 1
    return ranks


def first_sanskrit_aksara(iast: str) -> str:
    core = core_iast_for_sort(iast)
    for tok in TOKENS_BY_LEN:
        if core.startswith(tok):
            return DEV_FIRST_AKSARA.get(tok, "अ")
    return "अ"


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "data").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\add_alphabetical_study_mode.py")


def enrich_alpha_ranks(root: Path) -> None:
    dh_path = root / "data" / "dhatus.json"
    if dh_path.exists():
        dhatus = json.loads(dh_path.read_text(encoding="utf-8-sig"))
        ranked = sorted(
            range(len(dhatus)),
            key=lambda idx: (
                sanskrit_sort_key(dhatus[idx].get("iast") or dhatus[idx].get("dhatu", "")),
                dhatus[idx].get("gana", 99),
                dhatus[idx].get("jg_num", 99999),
            ),
        )
        for rank_num, idx in enumerate(ranked, start=1):
            item = dhatus[idx]
            iast_str = item.get("iast") or item.get("dhatu", "")
            item["alpha_rank"] = rank_num
            item["alpha_aksara"] = first_sanskrit_aksara(iast_str)
        dh_path.write_text(json.dumps(dhatus, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        first5 = [f"{dhatus[i]['dhatu']} ({dhatus[i].get('iast','')})" for i in ranked[:5]]
        print(f"data/dhatus.json: computed exact Sanskrit Varṇamālā alpha_rank & alpha_aksara for {len(dhatus)} dhātus")
        print(f"  First 5 in अ→ह order: {', '.join(first5)}")

    avy_path = root / "data" / "avyayas.json"
    if avy_path.exists():
        avy = json.loads(avy_path.read_text(encoding="utf-8-sig"))
        ranked_a = sorted(
            range(len(avy)),
            key=lambda idx: (sanskrit_sort_key(avy[idx].get("iast", "")), avy[idx].get("num", 9999)),
        )
        for rank_num, idx in enumerate(ranked_a, start=1):
            item = avy[idx]
            item["alpha_rank"] = rank_num
            item["alpha_aksara"] = first_sanskrit_aksara(item.get("iast", ""))
        avy_path.write_text(json.dumps(avy, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"data/avyayas.json: computed alpha_rank & alpha_aksara for {len(avy)} avyayas")


def patch_sastrasvam_cache_js(root: Path) -> None:
    p = root / "sastrasvam_cache.js"
    p.write_text(NEW_CACHE_JS.strip() + "\n", encoding="utf-8")
    print(f"sastrasvam_cache.js: installed Study Order & Akṣara engine ({p.stat().st_size:,} bytes)")


def patch_sastrasvam_peak_js(root: Path) -> None:
    p = root / "sastrasvam_peak.js"
    if not p.exists():
        return
    js = p.read_text(encoding="utf-8-sig")
    if "function injectDhatuOrderControls()" not in js:
        anchor = "  async function init() {"
        if anchor not in js:
            raise SystemExit("sastrasvam_peak.js: could not find init() anchor")
        js = js.replace(anchor, ORDER_BAR_SNIPPET + "\n" + anchor, 1)

    # Call injectDhatuOrderControls() in init() and on nav/popstate switches
    if "injectDhatuOrderControls();" not in js:
        js = js.replace(
            "    wireEnhancements();\n    renderGrammarPlaceholderIfActive();",
            "    wireEnhancements();\n    injectDhatuOrderControls();\n    renderGrammarPlaceholderIfActive();",
            1,
        )
        js = js.replace(
            "          renderGrammarPlaceholderIfActive();\n          syncHeaderMasteryPill();",
            "          injectDhatuOrderControls();\n          renderGrammarPlaceholderIfActive();\n          syncHeaderMasteryPill();",
        )
    p.write_text(js, encoding="utf-8")
    print("sastrasvam_peak.js: wired Study Order & Akṣara bar for /dhatu")


def patch_avyaya_order(root: Path) -> None:
    # 1. index.html: add #avy-order-filter dropdown inside .avy-filters
    html_p = root / "index.html"
    html = html_p.read_text(encoding="utf-8-sig")
    if 'id="avy-order-filter"' not in html and 'id="avy-cat-filter"' in html:
        order_sel = """        <select id="avy-order-filter" class="avy-select" aria-label="Avyaya study order">
          <option value="alpha_sa">Order: Sanskrit Alphabetical (अ → ह)</option>
          <option value="alpha_rev">Order: Reverse Sanskrit (ह → अ)</option>
          <option value="category">Order: By Category (6 Groups)</option>
          <option value="quoted_alpha">Order: Scriptural Quotes First (अ → ह)</option>
          <option value="alpha_az">Order: IAST (A → Z)</option>
        </select>

"""
        html = html.replace('        <select id="avy-cat-filter"', order_sel + '        <select id="avy-cat-filter"', 1)
        html_p.write_text(html, encoding="utf-8")
        print("index.html: added #avy-order-filter dropdown to Avyayas")
    else:
        print("index.html: #avy-order-filter already present (or Avyaya section not found)")

    # 2. avyaya.js: support persistent live sorting in applyFilters()
    avy_p = root / "avyaya.js"
    if not avy_p.exists():
        return
    js = avy_p.read_text(encoding="utf-8-sig")
    if "sastrasvam_avyaya_order_v1" in js:
        print("avyaya.js: already supports Study Order sorting")
        return

    old_apply_tail = """    currentIdx = 0;
    isFlipped = false;"""
    new_apply_tail = """    const ordEl = $("avy-order-filter");
    const ord = ordEl ? ordEl.value : (localStorage.getItem("sastrasvam_avyaya_order_v1") || "alpha_sa");
    if (ord === "alpha_sa") {
      filtered.sort((a, b) => (a.alpha_rank || a.num || 0) - (b.alpha_rank || b.num || 0));
    } else if (ord === "alpha_rev") {
      filtered.sort((a, b) => (b.alpha_rank || b.num || 0) - (a.alpha_rank || a.num || 0));
    } else if (ord === "category") {
      filtered.sort((a, b) => (a.category || "").localeCompare(b.category || "") || ((a.alpha_rank || a.num || 0) - (b.alpha_rank || b.num || 0)));
    } else if (ord === "quoted_alpha") {
      filtered.sort((a, b) => ((b.examples?.length ? 1 : 0) - (a.examples?.length ? 1 : 0)) || ((a.alpha_rank || a.num || 0) - (b.alpha_rank || b.num || 0)));
    } else if (ord === "alpha_az") {
      filtered.sort((a, b) => normSearch(a.iast).localeCompare(normSearch(b.iast), "en"));
    }

    currentIdx = 0;
    isFlipped = false;"""

    if old_apply_tail in js:
        js = js.replace(old_apply_tail, new_apply_tail, 1)

    old_bind = '    $("avy-cat-filter").addEventListener("change", applyFilters);'
    new_bind = (
        '    const ordSel = $("avy-order-filter");\n'
        '    if (ordSel) {\n'
        '      ordSel.value = localStorage.getItem("sastrasvam_avyaya_order_v1") || "alpha_sa";\n'
        '      ordSel.addEventListener("change", () => {\n'
        '        localStorage.setItem("sastrasvam_avyaya_order_v1", ordSel.value);\n'
        '        applyFilters();\n'
        '      });\n'
        '    }\n'
        '    $("avy-cat-filter").addEventListener("change", applyFilters);'
    )
    if old_bind in js:
        js = js.replace(old_bind, new_bind, 1)

    avy_p.write_text(js, encoding="utf-8")
    print("avyaya.js: added live persistent Study Order selector (अ→ह, ह→अ, Category, Quotes First, A→Z)")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    css = p.read_text(encoding="utf-8-sig")
    marker = "/* ==================== Alphabetical & Custom Study Order Bar ==================== */"
    if marker in css:
        css = css[:css.index(marker)].rstrip() + "\n\n" + ORDER_CSS.strip() + "\n"
    else:
        css = css.rstrip() + "\n\n" + ORDER_CSS.strip() + "\n"
    p.write_text(css, encoding="utf-8")
    print("styles.css: appended Study Order bar styles")


def patch_index_cache_tag(root: Path) -> None:
    p = root / "index.html"
    html = p.read_text(encoding="utf-8-sig")
    if "/sastrasvam_cache.js" not in html and '<script src="/app.js"></script>' in html:
        html = html.replace(
            '<script src="/app.js"></script>',
            '<script src="/sastrasvam_cache.js"></script>\n  <script src="/app.js"></script>',
            1,
        )
        p.write_text(html, encoding="utf-8")
        print("index.html: ensured /sastrasvam_cache.js loads before /app.js")


def bump_sw(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = p.read_text(encoding="utf-8-sig")
    sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v6";', sw)
    p.write_text(sw, encoding="utf-8")
    print("sw.js: bumped cache to sastrasvam-v6")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")
    enrich_alpha_ranks(root)
    patch_sastrasvam_cache_js(root)
    patch_index_cache_tag(root)
    patch_sastrasvam_peak_js(root)
    patch_avyaya_order(root)
    patch_styles_css(root)
    bump_sw(root)

    print("\n=== Alphabetical Study Order Installed ===")
    print("Dhātus (/dhatu) : Study Order dropdown (Sanskrit अ→ह, Gaṇa 1→10, Scriptural First, IAST A→Z, ह→अ) + Starting Akṣara filter")
    print("Avyayas (/avyaya): Live Order dropdown (Sanskrit अ→ह, ह→अ, By Category, Scriptural First, IAST A→Z)")
    print("\nRun next to deploy live:")
    print("  git add .")
    print('  git commit -m "Add Sanskrit alphabetical study order (a->ha) and aksara filter for Dhatus & Avyayas"')
    print("  git push")


if __name__ == "__main__":
    main()
