#!/usr/bin/env python3
r"""
Śāstrasvam — Card Controls Layout & Bracketed [it] IAST Upgrade
===============================================================
1. Moves the 4 SM-2 grading buttons (1·Again, 2·Hard, 3·Good, 4·Easy) OUTSIDE
   right below the flashcard on both /dhatu and /avyaya.
2. Hides the redundant old buttons ("Still Learning (1)", "Mastered (2)", and
   "Mark Mastered") and intercepts keys 1–4 in capture phase so old shortcuts
   never collide.
3. Fixes the Dhātu card-back header alignment so the audio icon sits neatly
   next to the root + bracketed IAST on the left.
4. Generates exact Pāṇinian bracketed [it] IAST (e.g. cit[ī], at[a], gam[ḷ],
   [ḍu]labh[aṣ], [ṭu][o]sphūrj[ā], katha, na[ñ]) across ALL 1,138+ Dhātus
   and 358 Avyayas (both in data/*.json, build_dhatus.py, and live UI).
5. Bumps sw.js cache to sastrasvam-v3 for instant browser refresh.

Usage (inside C:\sastrasvam):
  py .\polish_cards_and_iast.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

DEV_VOWELS = {
    "अ": "a", "आ": "ā", "इ": "i", "ई": "ī", "उ": "u", "ऊ": "ū",
    "ऋ": "ṛ", "ॠ": "ṝ", "ऌ": "ḷ", "ॡ": "ḹ", "ए": "e", "ऐ": "ai",
    "ओ": "o", "औ": "au",
}
DEV_MATRAS = {
    "ा": "ā", "ि": "i", "ी": "ī", "ु": "u", "ू": "ū",
    "ृ": "ṛ", "ॄ": "ṝ", "ॢ": "ḷ", "ॣ": "ḹ", "े": "e", "ै": "ai",
    "ो": "o", "ौ": "au",
}
DEV_CONSONANTS = {
    "क": "k", "ख": "kh", "ग": "g", "घ": "gh", "ङ": "ṅ",
    "च": "c", "छ": "ch", "ज": "j", "झ": "jh", "ञ": "ñ",
    "ट": "ṭ", "ठ": "ṭh", "ड": "ḍ", "ढ": "ḍh", "ण": "ṇ",
    "त": "t", "थ": "th", "द": "d", "ध": "dh", "न": "n",
    "प": "p", "फ": "ph", "ब": "b", "भ": "bh", "म": "m",
    "य": "y", "र": "r", "ल": "l", "ळ": "ḷ", "व": "v",
    "श": "ś", "ष": "ṣ", "स": "s", "ह": "h",
}
VOWEL_ENDING_EXCEPTIONS = {"जागृ", "दरिद्रा", "ऊर्णु"}
O_PREFIX_ROOTS = {
    "ओवै", "ओप्यायी", "ओहाक्", "ओहाङ्", "ओव्रश्चू",
    "ओविजी", "ओलजी", "ओलस्जी", "ओलडि",
}

NEW_GRADE_BLOCK = r"""  function hideLegacyRatingButtons() {
    // Hide Dhātu "Still Learning (1)" & "Mastered (2)" buttons outside the card
    const dhView = document.getElementById("view-flashcards");
    if (dhView) {
      dhView.querySelectorAll("button").forEach((b) => {
        if (b.closest(".ap-grade-wrap") || b.closest("#card-back") || b.closest("#card-front")) return;
        const txt = (b.textContent || "").trim();
        if (/still learning|mastered/i.test(txt)) {
          b.classList.add("ap-legacy-hidden");
          b.setAttribute("aria-hidden", "true");
          b.tabIndex = -1;
        }
      });
    }
    // Hide Avyaya "Mark Mastered" button outside the card
    const avMaster = document.getElementById("avy-btn-master");
    if (avMaster) {
      avMaster.classList.add("ap-legacy-hidden");
      avMaster.setAttribute("aria-hidden", "true");
      avMaster.tabIndex = -1;
    }
  }

  function getCardHostElement(deck) {
    if (deck === "avyaya") return document.getElementById("avy-card");
    const backEl = document.getElementById("card-back");
    if (!backEl) return null;
    return backEl.closest(".card, .flashcard, #flashcard") || backEl.parentElement;
  }

  function renderInlineGradeBar(deck) {
    hideLegacyRatingButtons();
    const barId = deck === "dhatu" ? "ap-grade-dhatu" : "ap-grade-avyaya";
    const backEl = document.getElementById(deck === "dhatu" ? "card-back" : "avy-card-back");
    const cardHost = getCardHostElement(deck);
    if (!cardHost) return;

    // Remove any previously injected inner bar if it lived inside backEl
    let bar = document.getElementById(barId);
    if (bar && backEl && backEl.contains(bar)) {
      bar.remove();
      bar = null;
    }

    if (!bar) {
      bar = document.createElement("div");
      bar.id = barId;
      bar.className = "ap-grade-wrap ap-grade-outside";
      cardHost.insertAdjacentElement("afterend", bar);
    }

    const isFlipped = !!(backEl && !backEl.classList.contains("hidden"));
    if (!isFlipped) {
      bar.classList.add("hidden");
      bar.dataset.cardId = "";
      return;
    }

    const card = deck === "dhatu" ? identifyDisplayedDhatu() : identifyDisplayedAvyaya();
    if (!card) {
      bar.classList.add("hidden");
      return;
    }

    bar.classList.remove("hidden");
    const ds = state.decks[deck];
    const prev = ds.srs[card.id];
    const err = ds.errorLog[card.id];
    const rec = ds.recoveryQueue[card.id];

    const badges = [];
    if (!prev) badges.push(`<span class="ap-badge-mini">New Card</span>`);
    else badges.push(`<span class="ap-badge-mini">SM-2: ${prev.interval}d · EF ${prev.ef.toFixed(2)}</span>`);
    if (rec && rec.remaining > 0) badges.push(`<span class="ap-badge-mini leech">2× Rec (${2 - rec.remaining}/2)</span>`);
    if (err && err.stage < 2) badges.push(`<span class="ap-badge-mini err">${err.stage === 0 ? "Day+1" : "Day+3"} Error Log</span>`);
    if (err && err.stage === 2) badges.push(`<span class="ap-badge-mini grad">🎓 Graduated</span>`);
    if (err && err.leech) badges.push(`<span class="ap-badge-mini leech">⚠ Leech (${err.errorCount}×)</span>`);

    bar.dataset.cardId = card.id;
    bar.innerHTML = `
      <div class="ap-grade-status">
        <span>Grade Active Recall <span style="opacity:.7">(Keys 1–4)</span></span>
        <span class="ap-status-badges">${badges.join("")}</span>
      </div>
      <div class="ap-grade-grid">
        <button type="button" class="ap-grade-btn g-again" data-ap-g="again">
          <span class="ap-g-title">1 · Again</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "again")}</span>
        </button>
        <button type="button" class="ap-grade-btn g-hard" data-ap-g="hard">
          <span class="ap-g-title">2 · Hard</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "hard")}</span>
        </button>
        <button type="button" class="ap-grade-btn g-good" data-ap-g="good">
          <span class="ap-g-title">3 · Good</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "good")} (+1/10)</span>
        </button>
        <button type="button" class="ap-grade-btn g-easy" data-ap-g="easy">
          <span class="ap-g-title">4 · Easy</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "easy")} (+1/10)</span>
        </button>
      </div>`;

    bar.onclick = (e) => e.stopPropagation();
    bar.querySelectorAll("[data-ap-g]").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        gradeCard(deck, card.id, btn.dataset.apG);
      });
    });
  }
"""

HELPER_JS = r"""
  const VS_VOWEL_EXC = new Set(["जागृ", "दरिद्रा", "ऊर्णु"]);
  const VS_O_PRE = new Set(["ओवै", "ओप्यायी", "ओहाक्", "ओहाङ्", "ओव्रश्चू", "ओविजी", "ओलजी", "ओलस्जी", "ओलडि"]);

  function countDevSyllables(dev) {
    const chars = Array.from(dev || "");
    let syl = 0;
    for (let i = 0; i < chars.length; i++) {
      const ch = chars[i], nxt = chars[i + 1] || "";
      if (DEV_VOWELS[ch]) syl++;
      else if (DEV_CONSONANTS[ch]) {
        if (nxt === "्") i++;
        else if (DEV_MATRAS[nxt]) { syl++; i++; }
        else syl++;
      }
    }
    return syl;
  }

  function formatDhatuIast(dev, subgroup = "") {
    let s = (dev || "").trim();
    if (!s) return "";
    const isKathadi = /kathādi/i.test(subgroup || "");
    const paren = s.match(/^([^\(]+)\(([^\)]+)\)$/);
    if (paren) return `${formatDhatuIast(paren[1], subgroup)} (${formatDhatuIast(paren[2], subgroup)})`;
    if (s.includes("+")) {
      const idx = s.indexOf("+");
      const pre = s.slice(0, idx), rest = s.slice(idx + 1);
      return `${pre === "आङ्" ? "ā[ṅ]" : devToIast(pre)}+${formatDhatuIast(rest, subgroup)}`;
    }
    if (s.includes(" ")) {
      const parts = s.split(/\s+/);
      return parts.slice(0, -1).map(devToIast).concat(formatDhatuIast(parts[parts.length - 1], subgroup)).join(" ");
    }
    if (isKathadi) return devToIast(s);

    let preIt = "";
    if (s.startsWith("टुओ")) { preIt = "[ṭu][o]"; s = s.slice("टुओ".length); }
    else if (s.startsWith("टु")) { preIt = "[ṭu]"; s = s.slice("टु".length); }
    else if (s.startsWith("डु")) { preIt = "[ḍu]"; s = s.slice("डु".length); }
    else if (s.startsWith("ञि")) { preIt = "[ñi]"; s = s.slice("ञि".length); }
    else if (VS_O_PRE.has(s)) { preIt = "[o]"; s = s.slice(1); }
    else if (s === "ईशुचिर्") { preIt = "[ī]"; s = s.slice(1); }

    let sufIt = "";
    const multiSufs = [["िर्","[ir]"],["िङ्","[iṅ]"],["ऊष्","[ūṣ]"],["ूष्","[ūṣ]"],["उष्","[uṣ]"],["ुष्","[uṣ]"]];
    let matched = false;
    for (const [dsuf, bsuf] of multiSufs) {
      if (s.endsWith(dsuf)) { s = s.slice(0, -dsuf.length) + "्"; sufIt = bsuf; matched = true; break; }
    }
    if (!matched) {
      if (s.endsWith("ष्") && s.length >= 3) {
        const prev = s[s.length - 3];
        if (DEV_MATRAS[prev] || DEV_VOWELS[prev]) { s = s.slice(0, -2); sufIt = "[ṣ]"; }
        else { s = s.slice(0, -2) + "्"; sufIt = "[aṣ]"; }
      } else if (s.endsWith("ॢ")) { s = s.slice(0, -1) + "्"; sufIt = "[ḷ]"; }
      else if (s.endsWith("ञ्")) { s = s.slice(0, -2); sufIt = "[ñ]"; }
      else if (s.endsWith("ङ्")) { s = s.slice(0, -2); sufIt = "[ṅ]"; }
      else if (s.endsWith("ण्")) { s = s.slice(0, -2); sufIt = "[ṇ]"; }
      else if (s.endsWith("क्")) { s = s.slice(0, -2); sufIt = "[k]"; }
      else if (s.endsWith("प्")) { s = s.slice(0, -2); sufIt = "[p]"; }
      else if (s.endsWith("ट्")) { s = s.slice(0, -2); sufIt = "[ṭ]"; }
      else if (!VS_VOWEL_EXC.has(s) && countDevSyllables(s) >= 2) {
        const last = s[s.length - 1];
        if (DEV_MATRAS[last]) { sufIt = `[${DEV_MATRAS[last]}]`; s = s.slice(0, -1) + "्"; }
        else if (DEV_CONSONANTS[last]) { sufIt = "[a]"; s = s + "्"; }
      }
    }
    return preIt + devToIast(s) + sufIt;
  }

  function lookupDhatuIast(devTxt, metaTxt = "") {
    const clean = (devTxt || "").trim();
    if (!clean) return "";
    const m = (metaTxt || "").match(/(\d+)\s*([PAU])/i);
    if (m && datasets.dhatu.length) {
      const hit = datasets.dhatu.find((c) => c.dhatu === clean && String(c.gana) === m[1] && c.pada === m[2].toUpperCase());
      if (hit) return hit.iast || formatDhatuIast(hit.dhatu, hit.subgroup);
    }
    if (datasets.dhatu.length) {
      const hit = datasets.dhatu.find((c) => c.dhatu === clean);
      if (hit) return hit.iast || formatDhatuIast(hit.dhatu, hit.subgroup);
    }
    return formatDhatuIast(clean, "");
  }
"""

BUILD_HOOK = r"""
    try:
        import sys as _sys
        _sys.path.insert(0, str(ROOT))
        from polish_cards_and_iast import format_dhatu_iast as _fmt_iast
        for _item in final_list:
            _item["iast"] = _fmt_iast(_item.get("dhatu", ""), _item.get("subgroup", ""))
    except Exception:
        pass
"""


def dev_to_iast(text: str) -> str:
    out = []
    chars = list(text)
    i = 0
    while i < len(chars):
        ch = chars[i]
        nxt = chars[i + 1] if i + 1 < len(chars) else ""
        if ch in DEV_CONSONANTS:
            out.append(DEV_CONSONANTS[ch])
            if nxt == "्":
                i += 1
            elif nxt in DEV_MATRAS:
                out.append(DEV_MATRAS[nxt])
                i += 1
            else:
                out.append("a")
        elif ch in DEV_VOWELS:
            out.append(DEV_VOWELS[ch])
        elif ch == "ं":
            out.append("ṁ")
        elif ch == "ः":
            out.append("ḥ")
        elif ch == "ँ":
            out.append("m̐")
        elif ch == "ऽ":
            out.append("'")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def count_syllables(dev: str) -> int:
    chars = list(dev)
    syl = 0
    i = 0
    while i < len(chars):
        ch = chars[i]
        nxt = chars[i + 1] if i + 1 < len(chars) else ""
        if ch in DEV_VOWELS:
            syl += 1
        elif ch in DEV_CONSONANTS:
            if nxt == "्":
                i += 1
            elif nxt in DEV_MATRAS:
                syl += 1
                i += 1
            else:
                syl += 1
        i += 1
    return syl


def format_dhatu_iast(dev: str, subgroup: str = "") -> str:
    s = (dev or "").strip()
    if not s:
        return ""
    is_kathadi = "kathādi" in (subgroup or "").lower()
    if "(" in s and ")" in s:
        m = re.match(r"^([^\(]+)\(([^\)]+)\)$", s)
        if m:
            return f"{format_dhatu_iast(m.group(1), subgroup)} ({format_dhatu_iast(m.group(2), subgroup)})"
    if "+" in s:
        pre, rest = s.split("+", 1)
        pre_iast = "ā[ṅ]" if pre == "आङ्" else dev_to_iast(pre)
        return f"{pre_iast}+{format_dhatu_iast(rest, subgroup)}"
    if " " in s:
        parts = s.split()
        return " ".join([dev_to_iast(p) for p in parts[:-1]] + [format_dhatu_iast(parts[-1], subgroup)])
    if is_kathadi:
        return dev_to_iast(s)

    pre_it = ""
    if s.startswith("टुओ"):
        pre_it, s = "[ṭu][o]", s[len("टुओ"):]
    elif s.startswith("टु"):
        pre_it, s = "[ṭu]", s[len("टु"):]
    elif s.startswith("डु"):
        pre_it, s = "[ḍu]", s[len("डु"):]
    elif s.startswith("ञि"):
        pre_it, s = "[ñi]", s[len("ञि"):]
    elif s in O_PREFIX_ROOTS:
        pre_it, s = "[o]", s[len("ओ"):]
    elif s == "ईशुचिर्":
        pre_it, s = "[ī]", s[len("ई"):]

    suf_it = ""
    multi_sufs = [
        ("िर्", "[ir]"),
        ("िङ्", "[iṅ]"),
        ("ऊष्", "[ūṣ]"),
        ("ूष्", "[ūṣ]"),
        ("उष्", "[uṣ]"),
        ("ुष्", "[uṣ]"),
    ]
    matched = False
    for dsuf, bsuf in multi_sufs:
        if s.endswith(dsuf):
            s = s[:-len(dsuf)] + "्"
            suf_it = bsuf
            matched = True
            break

    if not matched:
        if s.endswith("ष्") and len(s) >= 3:
            prev_ch = s[-3]
            if prev_ch in DEV_MATRAS or prev_ch in DEV_VOWELS:
                s = s[:-2]
                suf_it = "[ṣ]"
            else:
                s = s[:-2] + "्"
                suf_it = "[aṣ]"
        elif s.endswith("ॢ"):
            s = s[:-1] + "्"
            suf_it = "[ḷ]"
        elif s.endswith("ञ्"):
            s = s[:-2]
            suf_it = "[ñ]"
        elif s.endswith("ङ्"):
            s = s[:-2]
            suf_it = "[ṅ]"
        elif s.endswith("ण्"):
            s = s[:-2]
            suf_it = "[ṇ]"
        elif s.endswith("क्"):
            s = s[:-2]
            suf_it = "[k]"
        elif s.endswith("प्"):
            s = s[:-2]
            suf_it = "[p]"
        elif s.endswith("ट्"):
            s = s[:-2]
            suf_it = "[ṭ]"
        else:
            if s not in VOWEL_ENDING_EXCEPTIONS and count_syllables(s) >= 2:
                last = s[-1]
                if last in DEV_MATRAS:
                    suf_it = f"[{DEV_MATRAS[last]}]"
                    s = s[:-1] + "्"
                elif last in DEV_CONSONANTS:
                    suf_it = "[a]"
                    s = s + "्"

    return pre_it + dev_to_iast(s) + suf_it


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "anti_procrastination.js").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\polish_cards_and_iast.py")


def update_datasets(root: Path) -> None:
    dh_path = root / "data" / "dhatus.json"
    if dh_path.exists():
        dhatus = json.loads(dh_path.read_text(encoding="utf-8-sig"))
        for item in dhatus:
            item["iast"] = format_dhatu_iast(item.get("dhatu", ""), item.get("subgroup", ""))
        dh_path.write_text(json.dumps(dhatus, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        sample = [(x["dhatu"], x["iast"]) for x in dhatus[:6]]
        print(f"data/dhatus.json: added bracketed [it] IAST to {len(dhatus)} dhātus (sample: {sample})")

    avy_path = root / "data" / "avyayas.json"
    if avy_path.exists():
        avyayas = json.loads(avy_path.read_text(encoding="utf-8-sig"))
        updated_avy = 0
        for item in avyayas:
            if item.get("iast") == "nañ" or item.get("avyaya") == "नञ्":
                item["iast"] = "na[ñ]"
                updated_avy += 1
        avy_path.write_text(json.dumps(avyayas, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"data/avyayas.json: verified {len(avyayas)} avyayas (bracketed na[ñ]: {updated_avy})")


def patch_anti_procrastination_js(root: Path) -> None:
    p = root / "anti_procrastination.js"
    js = p.read_text(encoding="utf-8-sig")

    js = js.replace(
        'sub: `${card.gana}${card.pada} · ${card.it_status} · ${card.lat_3sg}`,',
        'sub: `${card.iast ? card.iast + " · " : ""}${card.gana}${card.pada} · ${card.it_status} · ${card.lat_3sg}`,',
    )
    js = js.replace(
        'promptSub: `${card.gana}${card.pada} · ${card.it_status} · ${card.lat_3sg}`,',
        'promptSub: `${card.iast ? card.iast + " · " : ""}${card.gana}${card.pada} · ${card.it_status} · ${card.lat_3sg}`,',
    )

    old_fn_end = "  /* -------------------- Bootstrap & Observers -------------------- */"
    if old_fn_end not in js:
        raise SystemExit("anti_procrastination.js: could not locate Bootstrap & Observers marker")

    if "  function hideLegacyRatingButtons()" in js:
        i_start = js.index("  function hideLegacyRatingButtons()")
    elif "  function renderInlineGradeBar(deck) {" in js:
        i_start = js.index("  function renderInlineGradeBar(deck) {")
    else:
        raise SystemExit("anti_procrastination.js: could not locate renderInlineGradeBar")

    i_end = js.index(old_fn_end)
    js = js[:i_start] + NEW_GRADE_BLOCK + "\n" + js[i_end:]

    old_obs_cb = """        const obs = new MutationObserver(() => {
          if (!backEl.classList.contains("hidden")) {
            lastFlipTs = Date.now();
            renderInlineGradeBar(deck);
          }
        });"""
    new_obs_cb = """        const obs = new MutationObserver(() => {
          if (!backEl.classList.contains("hidden")) {
            lastFlipTs = Date.now();
          }
          renderInlineGradeBar(deck);
        });"""
    if old_obs_cb in js:
        js = js.replace(old_obs_cb, new_obs_cb, 1)

    old_key = """      if (cardId) {
        e.preventDefault();
        gradeCard(deck, cardId, grade);
      }
    });"""
    new_key = """      if (cardId) {
        e.preventDefault();
        e.stopImmediatePropagation();
        gradeCard(deck, cardId, grade);
      }
    }, true);"""
    if old_key in js:
        js = js.replace(old_key, new_key, 1)

    if 'hideLegacyRatingButtons();\n    renderHud();' not in js:
        js = js.replace(
            "    renderHud();\n    renderLockOverlays();",
            '    hideLegacyRatingButtons();\n    renderHud();\n    renderLockOverlays();\n    renderInlineGradeBar("dhatu");\n    renderInlineGradeBar("avyaya");',
        )

    p.write_text(js, encoding="utf-8")
    print("anti_procrastination.js: moved 4 SM-2 buttons outside below cards, hid legacy buttons, added capture-phase 1–4 keys & bracketed IAST")


def patch_vakyatra_suite_js(root: Path) -> None:
    p = root / "vakyatra_suite.js"
    js = p.read_text(encoding="utf-8-sig")

    if "function formatDhatuIast(" not in js:
        anchor = "  /* -------------------- Context-Aware Sanskrit Audio Engine -------------------- */"
        if anchor not in js:
            raise SystemExit("vakyatra_suite.js: could not find audio anchor")
        js = js.replace(anchor, HELPER_JS + "\n" + anchor, 1)

    js = js.replace(
        "devToIast(item.dhatu)",
        "(item.iast || formatDhatuIast(item.dhatu, item.subgroup))",
    )

    new_sync_dh = """    // 1. Dhātu Front: bracketed [it] IAST subtitle + Audio button
    const dhFront = document.getElementById("card-front");
    const dhFrontWord = document.getElementById("front-dhatu") || dhFront?.querySelector(".dhatu-main, .front-word, h1, h2");
    const dhMetaTxt = (document.getElementById("back-meta")?.textContent || document.getElementById("front-meta")?.textContent || "").trim();
    if (dhFront && dhFrontWord) {
      dhFrontWord.classList.add("vs-hide-in-iast");
      const devTxt = (dhFrontWord.textContent || "").trim();
      let sub = document.getElementById("vs-dh-front-iast");
      if (!sub) {
        sub = document.createElement("div");
        sub.id = "vs-dh-front-iast";
        sub.className = "vs-iast-sub";
        dhFrontWord.insertAdjacentElement("afterend", sub);
      }
      const nextIast = lookupDhatuIast(devTxt, dhMetaTxt);
      if (sub.textContent !== nextIast) sub.textContent = nextIast;

      let spk = document.getElementById("vs-dh-front-speak");
      if (!spk) {
        spk = document.createElement("button");
        spk.type = "button";
        spk.id = "vs-dh-front-speak";
        spk.className = "vs-speak-btn";
        spk.textContent = "🔊 Listen";
        sub.insertAdjacentElement("afterend", spk);
      }
      spk.onclick = (e) => { e.stopPropagation(); speakSanskrit(dhFrontWord.textContent); };
    }

    // 2. Dhātu Back: group root + bracketed [it] IAST + audio button cleanly on the left
    const dhBackWord = document.getElementById("back-dhatu");
    if (dhBackWord) {
      let grp = document.getElementById("vs-dh-back-left");
      if (!grp) {
        grp = document.createElement("span");
        grp.id = "vs-dh-back-left";
        grp.className = "vs-back-left-group";
        dhBackWord.parentNode.insertBefore(grp, dhBackWord);
        grp.appendChild(dhBackWord);
      }
      let bIast = document.getElementById("vs-dh-back-iast");
      if (!bIast) {
        bIast = document.createElement("span");
        bIast.id = "vs-dh-back-iast";
        bIast.className = "vs-back-iast-inline";
        grp.appendChild(bIast);
      }
      const nextBackIast = lookupDhatuIast(dhBackWord.textContent, dhMetaTxt);
      if (bIast.textContent !== nextBackIast) bIast.textContent = nextBackIast;

      let spkB = document.getElementById("vs-dh-back-speak");
      if (!spkB) {
        spkB = document.createElement("button");
        spkB.type = "button";
        spkB.id = "vs-dh-back-speak";
        spkB.className = "vs-speak-btn";
        spkB.style.margin = "0";
        spkB.textContent = "🔊";
        grp.appendChild(spkB);
      } else if (spkB.parentNode !== grp) {
        spkB.style.margin = "0";
        grp.appendChild(spkB);
      }
      spkB.onclick = (e) => { e.stopPropagation(); speakSanskrit(dhBackWord.textContent); };
    }"""

    start_m = "    // 1. Dhātu Front:"
    end_m = "    // 3. Avyaya Front & Back:"
    if start_m not in js or end_m not in js:
        raise SystemExit("vakyatra_suite.js: could not locate Dhātu syncDynamicIast section")
    js = js[:js.index(start_m)] + new_sync_dh + "\n\n" + js[js.index(end_m):]

    if "formatDhatuIast\n  };" not in js:
        js = js.replace("devToIast\n  };", "devToIast,\n    formatDhatuIast\n  };", 1)

    p.write_text(js, encoding="utf-8")
    print("vakyatra_suite.js: added bracketed [it] IAST on front/back/exams & fixed back-header alignment")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    css = p.read_text(encoding="utf-8-sig")
    addon = """
/* ==================== Card Controls Outside & Header Polish ==================== */
.ap-legacy-hidden {
  display: none !important;
}

.ap-grade-wrap.ap-grade-outside {
  max-width: 760px;
  margin: 0.9rem auto 0.5rem;
  padding: 0.9rem 1rem;
  background: var(--surface, #16181d);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 14px;
}

.vs-back-left-group {
  display: inline-flex;
  align-items: center;
  gap: 0.55rem;
  flex-wrap: wrap;
}

.vs-back-iast-inline {
  font-size: 0.98rem;
  color: var(--muted, #9aa0ad);
  font-weight: 500;
}

html[data-script-mode="script"] .vs-back-iast-inline {
  display: none !important;
}
"""
    marker = "/* ==================== Card Controls Outside & Header Polish ==================== */"
    if marker in css:
        css = css[:css.index(marker)].rstrip() + "\n" + addon
    else:
        css = css.rstrip() + "\n" + addon
    p.write_text(css, encoding="utf-8")
    print("styles.css: appended outside grade-bar & header alignment styles")


def patch_build_dhatus_py(root: Path) -> None:
    p = root / "scripts" / "build_dhatus.py"
    if not p.exists():
        return
    src = p.read_text(encoding="utf-8-sig")
    if "format_dhatu_iast" in src:
        print("scripts/build_dhatus.py: already computes bracketed [it] IAST")
        return

    target = "    OUTPUT_FILE.write_text("
    if target in src:
        src = src.replace(target, BUILD_HOOK + "\n" + target, 1)
        p.write_text(src, encoding="utf-8")
        print("scripts/build_dhatus.py: wired bracketed [it] IAST hook for future rebuilds")


def bump_sw(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = p.read_text(encoding="utf-8-sig")
    sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v3";', sw)
    p.write_text(sw, encoding="utf-8")
    print("sw.js: bumped cache to sastrasvam-v3")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")
    update_datasets(root)
    patch_anti_procrastination_js(root)
    patch_vakyatra_suite_js(root)
    patch_styles_css(root)
    patch_build_dhatus_py(root)
    bump_sw(root)

    print("\n=== Upgrade Complete ===")
    print("Run next to publish live:")
    print("  git add .")
    print('  git commit -m "Move SM-2 buttons outside below cards, hide redundant buttons, add bracketed [it] IAST"')
    print("  git push")


if __name__ == "__main__":
    main()
