#!/usr/bin/env python3
r"""
Śāstrasvam — Standardized Fixed Card Size, Full-Width Spread Conjugations & Mobile Optimization
===============================================================================================
Fixes both visual & ergonomic flaws across ALL 6 modules (/dhatu, /avyaya, /tin, /sup, /krt,
/taddhita) and heavily optimizes the entire workbench for mobile devices:

  1. Standardized Fixed-Height Flashcards (Zero Page Jumping or Scrolling to Grade):
     • Locks `#flashcard`, `#avy-card`, and `.gd-flashcard` to a uniform standardized height
       (416px desktop · 348–404px compact laptops · 305–368px / 44svh mobile) so Front and Back
       are ALWAYS the exact same size!
     • Keeps `.vv-card-topbar` pinned at the top while `#card-back`, `#avy-card-back`, and
       `.gd-card-back` scroll smoothly inside the card when Scriptural Usage or Derived Words
       are expanded — the 4 grading buttons (`1·Again`, `2·Hard`, `3·Good`, `4·Best`) and
       `[← Prev] [Next →] [Shuffle]` footer NEVER shift or drop below the fold.
     • Prevents clicking/scrolling inside expanded Scriptural Usage or Derived Words panels
       from accidentally flipping the card back to the front.

  2. Full-Width, Evenly Spread Scrolling Conjugations (`sastrasvam_conjugation_scroll.js`):
     • Eliminates the empty right-side gap by spreading each row across 100% width in a clean
       4-column balanced layout on desktop:
         [Lakāra + Person pill] | [Gold Devanāgarī Form] | [IAST + Voice] | [Right-aligned Meaning 🔊]
     • Adds built-in accurate Devanāgarī → IAST transliteration for every conjugated form.
     • On mobile (≤ 768px), switches to a crisp full-width 3-column layout (Lakāra pill |
       Devanāgarī + IAST stacked | Right-aligned English gloss) with zero right-side void.

  3. Heavy Mobile Optimization (≤ 768px):
     • Horizontal-scroll single-row top module nav, utility bar, HUD pills, and filter strips
       (no multi-row clutter stealing half the phone screen).
     • Standardized mobile card + thumb-friendly 2×2 grading grid + equal-width 3-button
       `[← Prev] [Next →] [Shuffle]` footer fit inside a single phone viewport (`100svh`).
     • Touch-friendly 46px+ exam options and `16px` search inputs to prevent iOS Safari zoom.

  4. Bumps `sw.js` cache cleanly to `sastrasvam-v57`.

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\fix_card_size_conjugations_mobile.py
"""

from __future__ import annotations

import re
from pathlib import Path

STANDARDIZED_MOBILE_CSS = r"""/* ==================== Standardized Fixed Cards, Full-Width Conjugations & Mobile Optimization ==================== */

/* 1. STANDARDIZED FIXED CARD HEIGHT ACROSS ALL 6 MODULES (Front == Back, Zero Page Jump!) */
#flashcard,
#avy-card,
.gd-flashcard {
  height: 416px !important;
  min-height: 416px !important;
  max-height: 416px !important;
  overflow: hidden !important;
  padding: 1.15rem 1.75rem 1.25rem !important;
  box-sizing: border-box !important;
}

@media (max-height: 820px) and (min-width: 769px) {
  #flashcard,
  #avy-card,
  .gd-flashcard {
    height: clamp(348px, 48vh, 404px) !important;
    min-height: clamp(348px, 48vh, 404px) !important;
    max-height: clamp(348px, 48vh, 404px) !important;
    padding: 1rem 1.5rem 1.1rem !important;
  }
}

.vv-card-topbar {
  flex-shrink: 0 !important;
  margin-bottom: 0.55rem !important;
}

/* Front face centered cleanly inside fixed box */
#card-front,
#avy-card-front,
.gd-card-front {
  flex: 1 1 auto !important;
  min-height: 0 !important;
  overflow: hidden !important;
  padding: 0.6rem 0 0.35rem !important;
}

/* Back face scrolls internally — grading buttons below NEVER shift or fall below the fold! */
#card-back,
#avy-card-back,
.gd-card-back {
  flex: 1 1 auto !important;
  min-height: 0 !important;
  overflow-y: auto !important;
  overflow-x: hidden !important;
  overscroll-behavior: contain;
  -webkit-overflow-scrolling: touch;
  padding: 0.1rem 0.35rem 0.25rem 0 !important;
  display: flex;
  flex-direction: column;
  gap: 0.48rem;
  scrollbar-width: thin;
  scrollbar-color: rgba(224, 169, 82, 0.35) transparent;
}
#card-back::-webkit-scrollbar,
#avy-card-back::-webkit-scrollbar,
.gd-card-back::-webkit-scrollbar {
  width: 5px;
}
#card-back::-webkit-scrollbar-thumb,
#avy-card-back::-webkit-scrollbar-thumb,
.gd-card-back::-webkit-scrollbar-thumb {
  background: rgba(224, 169, 82, 0.35);
  border-radius: 999px;
}

/* Compact, balanced vertical rhythm inside card-back (eliminates empty voids!) */
#card-back .back-header,
#avy-card-back .avy-back-header,
.gd-card-back .gd-back-top {
  margin: 0 !important;
  padding-bottom: 0.32rem !important;
  border-bottom: 1px solid rgba(148, 163, 184, 0.14);
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 0.5rem;
  flex-wrap: wrap;
}
#card-back .back-dhatu,
#avy-card-back .avy-back-word,
.gd-card-back .gd-back-head {
  font-size: 1.45rem !important;
  line-height: 1.2 !important;
}
#card-back .core-line,
#avy-card-back .avy-core-line,
.gd-card-back .core-line {
  margin: 0 !important;
  padding: 0.25rem 0 !important;
  font-size: 1.08rem !important;
  line-height: 1.45 !important;
  text-align: center;
}
#card-back .panini-note,
#avy-card-back .panini-note,
.gd-card-back .panini-note {
  margin: 0 !important;
  padding: 0.4rem 0.65rem !important;
  font-size: 0.8rem !important;
  line-height: 1.45 !important;
}
#card-back .reveal-bar,
#avy-card-back .reveal-bar,
.gd-card-back .reveal-bar {
  margin: 0.15rem 0 0 !important;
  padding: 0 !important;
  display: flex;
  justify-content: center;
  flex-wrap: wrap;
  gap: 0.5rem;
}
#card-back .reveal-btn,
#avy-card-back .reveal-btn,
.gd-card-back .reveal-btn {
  padding: 0.38rem 0.85rem !important;
  font-size: 0.8rem !important;
}
#card-back .section-block,
#avy-card-back .section-block,
.gd-card-back .section-block {
  margin-top: 0.45rem !important;
  padding-top: 0.45rem !important;
}

/* 2. FULL-WIDTH, EVENLY SPREAD CONJUGATION SCROLLER (ZERO RIGHT-SIDE DEAD SPACE!) */
.vv-conj-box {
  width: 100% !important;
  box-sizing: border-box !important;
  margin: 0.15rem 0 0.2rem !important;
  padding: 0.58rem 0.78rem 0.62rem !important;
  flex-shrink: 0;
}
.vv-conj-head {
  margin-bottom: 0.38rem !important;
}
.vv-conj-chips {
  display: flex !important;
  flex-wrap: nowrap !important;
  overflow-x: auto !important;
  scrollbar-width: none;
  gap: 0.35rem !important;
  margin-bottom: 0.42rem !important;
  padding-bottom: 2px;
}
.vv-conj-chips::-webkit-scrollbar { display: none; }
.vv-conj-chip {
  flex: 0 0 auto;
  white-space: nowrap;
}

.vv-conj-viewport {
  width: 100% !important;
  height: 132px !important;
  box-sizing: border-box !important;
}
.vv-conj-track,
.vv-conj-half {
  width: 100% !important;
}

/* Balanced 4-Column Full-Width Spread on Desktop */
.vv-conj-row {
  width: 100% !important;
  box-sizing: border-box !important;
  display: grid !important;
  grid-template-columns: minmax(118px, 0.95fr) minmax(115px, 1.15fr) minmax(115px, 1.1fr) minmax(145px, 1.5fr) !important;
  align-items: center !important;
  gap: 0.75rem !important;
  padding: 0.4rem 0.85rem !important;
  min-height: 36px;
}
.vv-conj-tag {
  display: inline-flex;
  align-items: center;
  gap: 0.38rem;
  font-size: 0.74rem !important;
  justify-self: start;
}
.vv-conj-lk {
  display: inline-block;
  padding: 0.1rem 0.42rem;
  border-radius: 6px;
  background: rgba(224, 169, 82, 0.13);
  border: 1px solid rgba(224, 169, 82, 0.32);
  color: var(--accent, #f6d38b);
  font-weight: 700;
  font-size: 0.7rem;
}
html[data-theme="light"] .vv-conj-lk { color: #92400e; }
.vv-conj-per {
  color: var(--vv-muted, #94a3b8);
  font-weight: 600;
}
.vv-conj-form-wrap {
  display: flex;
  align-items: baseline;
  gap: 0.4rem;
  justify-self: start;
  min-width: 0;
}
.vv-conj-form {
  font-size: 1.04rem !important;
  font-weight: 700 !important;
  color: var(--accent, #f6d38b) !important;
}
html[data-theme="light"] .vv-conj-form { color: #9a5b0c !important; }
.vv-conj-iast-col {
  display: flex;
  align-items: center;
  gap: 0.42rem;
  min-width: 0;
  justify-self: start;
}
.vv-conj-iast {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.82rem;
  color: #93b4f5;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
html[data-theme="light"] .vv-conj-iast { color: #2563eb; }
.vv-conj-meta {
  justify-self: end !important;
  text-align: right !important;
  font-size: 0.8rem !important;
  color: var(--text, #cbd5e1) !important;
  opacity: 0.85;
  display: inline-flex;
  align-items: center;
  justify-content: flex-end;
  gap: 0.4rem;
  max-width: 100%;
}
html[data-theme="light"] .vv-conj-meta { color: #44403c !important; }
.vv-conj-aud {
  font-size: 0.72rem;
  opacity: 0.45;
  transition: opacity 0.15s;
}
.vv-conj-row:hover .vv-conj-aud {
  opacity: 1;
}

/* Keep outside 4 grading cards sleek & tight so everything fits comfortably in 1 viewport */
.ap-grade-wrap.ap-grade-outside {
  margin: 0.75rem 0 0.65rem !important;
}
.ap-grade-wrap.ap-grade-outside .ap-grade-btn {
  min-height: 68px !important;
  padding: 0.82rem 0.65rem !important;
}

/* 3. HEAVY MOBILE OPTIMIZATION (<= 768px & <= 480px) */
@media (max-width: 768px) {
  html, body {
    overflow-x: hidden !important;
    max-width: 100vw !important;
  }

  .topbar {
    padding: 0.5rem 0.75rem !important;
    gap: 0.45rem !important;
    flex-wrap: wrap !important;
  }
  .brand-sa { font-size: 1.05rem !important; }
  .brand-en { font-size: 0.76rem !important; }
  .module-nav {
    order: 3;
    width: 100% !important;
    display: flex !important;
    flex-wrap: nowrap !important;
    overflow-x: auto !important;
    -webkit-overflow-scrolling: touch;
    scrollbar-width: none;
    gap: 0.35rem !important;
    padding-bottom: 2px;
  }
  .module-nav::-webkit-scrollbar { display: none; }
  .module-nav .nav-tab {
    flex: 0 0 auto !important;
    white-space: nowrap !important;
    padding: 0.34rem 0.7rem !important;
    font-size: 0.78rem !important;
  }
  .stats-pill,
  .sc-cloud-btn {
    padding: 0.28rem 0.6rem !important;
    font-size: 0.72rem !important;
  }

  .container {
    padding: 0.55rem 0.65rem 1.25rem !important;
  }

  /* Compact single-row horizontal-scroll strips for Utility Bar, HUD & Mode Tabs on Mobile */
  .vs-utility-bar {
    padding: 0.42rem 0.55rem !important;
    margin-bottom: 0.45rem !important;
    display: flex !important;
    flex-wrap: nowrap !important;
    overflow-x: auto !important;
    -webkit-overflow-scrolling: touch;
    scrollbar-width: none;
    gap: 0.4rem !important;
  }
  .vs-utility-bar::-webkit-scrollbar { display: none; }
  .vs-utility-bar .vs-util-group {
    display: flex !important;
    flex-wrap: nowrap !important;
    flex: 0 0 auto !important;
    gap: 0.35rem !important;
  }
  .vs-utility-bar .vs-btn {
    flex: 0 0 auto !important;
    white-space: nowrap !important;
    padding: 0.32rem 0.62rem !important;
    font-size: 0.74rem !important;
  }

  .ap-hud {
    padding: 0.48rem 0.6rem !important;
    margin-bottom: 0.5rem !important;
  }
  .ap-hud-top {
    gap: 0.4rem !important;
  }
  .ap-pills {
    flex-wrap: nowrap !important;
    overflow-x: auto !important;
    -webkit-overflow-scrolling: touch;
    scrollbar-width: none;
    padding-bottom: 2px;
  }
  .ap-pills::-webkit-scrollbar { display: none; }
  .ap-pill {
    flex: 0 0 auto !important;
    white-space: nowrap !important;
    font-size: 0.71rem !important;
    padding: 0.24rem 0.55rem !important;
  }

  .controls-bar {
    gap: 0.45rem !important;
    margin-bottom: 0.55rem !important;
  }
  .mode-tabs,
  .avy-mode-group,
  .gd-filter-row,
  .avy-filters,
  .filters {
    display: flex !important;
    flex-wrap: nowrap !important;
    overflow-x: auto !important;
    -webkit-overflow-scrolling: touch;
    scrollbar-width: none;
    gap: 0.38rem !important;
    padding-bottom: 2px;
    width: 100%;
  }
  .mode-tabs::-webkit-scrollbar,
  .avy-mode-group::-webkit-scrollbar,
  .gd-filter-row::-webkit-scrollbar,
  .avy-filters::-webkit-scrollbar,
  .filters::-webkit-scrollbar { display: none; }

  .mode-tabs > *,
  .avy-mode-group > *,
  .filters > *,
  .avy-filters > *,
  .gd-filter-row > * {
    flex: 0 0 auto !important;
    white-space: nowrap !important;
  }
  .filters select,
  .avy-select,
  .search-input,
  .avy-search {
    font-size: 16px !important; /* Prevents iOS Safari zoom on tap */
    min-height: 36px;
  }
  .filters select,
  .avy-select {
    font-size: 0.8rem !important;
    padding: 0.34rem 0.55rem !important;
  }

  /* Standardized Mobile Card Height — fits Card + 4 Buttons + Nav inside 1 Phone Screen! */
  #flashcard,
  #avy-card,
  .gd-flashcard {
    height: clamp(305px, 44svh, 368px) !important;
    min-height: clamp(305px, 44svh, 368px) !important;
    max-height: clamp(305px, 44svh, 368px) !important;
    padding: 0.85rem 0.95rem 0.95rem !important;
    border-radius: 16px !important;
  }

  .vv-card-topbar {
    margin-bottom: 0.4rem !important;
    gap: 0.35rem !important;
  }
  .vv-pill {
    padding: 0.18rem 0.5rem !important;
    font-size: 0.64rem !important;
  }
  .vv-card-top-right {
    font-size: 0.72rem !important;
  }

  #front-dhatu,
  #avy-front-word,
  .gd-card-head {
    font-size: clamp(2rem, 8.5vw, 2.75rem) !important;
  }
  .vv-say-btn {
    padding: 0.42rem 1rem !important;
    font-size: 0.8rem !important;
    margin-top: 0.35rem !important;
  }
  #card-front .flip-hint,
  #avy-card-front .avy-flip-hint,
  .gd-card-front .flip-hint {
    margin-top: 0.85rem !important;
    font-size: 0.76rem !important;
  }

  #card-back .back-dhatu,
  #avy-card-back .avy-back-word,
  .gd-card-back .gd-back-head {
    font-size: 1.2rem !important;
  }
  #card-back .core-line,
  #avy-card-back .avy-core-line,
  .gd-card-back .core-line {
    font-size: 0.94rem !important;
  }

  /* Mobile Full-Width 3-Column Conjugation Rows (Zero Right-Side Void!) */
  .vv-conj-box {
    padding: 0.48rem 0.58rem !important;
  }
  .vv-conj-viewport {
    height: 112px !important;
  }
  .vv-conj-row {
    grid-template-columns: auto minmax(0, 1fr) auto !important;
    gap: 0.45rem !important;
    padding: 0.34rem 0.5rem !important;
    min-height: 38px;
  }
  .vv-conj-tag {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.08rem;
    font-size: 0.64rem !important;
  }
  .vv-conj-lk {
    font-size: 0.64rem !important;
    padding: 0.06rem 0.32rem !important;
  }
  .vv-conj-form-wrap {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.02rem;
  }
  .vv-conj-form {
    font-size: 0.94rem !important;
  }
  /* On mobile, fold IAST cleanly right below Devanāgarī and hide separate 3rd column */
  .vv-conj-iast-col {
    display: none !important;
  }
  .vv-conj-iast-mob {
    display: block !important;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 0.68rem;
    color: #93b4f5;
    line-height: 1.15;
  }
  html[data-theme="light"] .vv-conj-iast-mob { color: #2563eb; }
  .vv-conj-meta {
    font-size: 0.72rem !important;
    max-width: 118px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .vv-conj-aud { display: none !important; }

  /* Thumb-Friendly 2x2 Grading Grid Right Below Standardized Card */
  .ap-grade-wrap.ap-grade-outside {
    margin: 0.55rem 0 0.5rem !important;
  }
  .ap-grade-wrap.ap-grade-outside .ap-grade-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
    gap: 0.48rem !important;
  }
  .ap-grade-wrap.ap-grade-outside .ap-grade-btn {
    min-height: 58px !important;
    padding: 0.58rem 0.45rem !important;
    border-radius: 12px !important;
    gap: 0.14rem !important;
  }
  .ap-grade-wrap.ap-grade-outside .ap-g-title {
    font-size: 0.88rem !important;
  }
  .ap-grade-wrap.ap-grade-outside .ap-g-sub {
    font-size: 0.68rem !important;
    text-align: center;
    line-height: 1.2;
  }

  /* Equal-Width 3-Button Mobile Nav Bar (Prev / Next / Shuffle) & Hide Desktop Shortcuts Hint */
  .vv-footer-bar {
    margin-top: 0.4rem !important;
  }
  .vv-footer-left {
    width: 100% !important;
    display: grid !important;
    grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
    gap: 0.45rem !important;
  }
  .vv-footer-left button {
    width: 100% !important;
    padding: 0.52rem 0.4rem !important;
    font-size: 0.82rem !important;
    text-align: center;
    min-height: 40px;
  }
  .vv-footer-shortcuts {
    display: none !important;
  }

  /* Mobile-friendly Modals (Exams, Error Log, Reading Lab) */
  .ap-modal,
  .vs-modal,
  .pk-cmd-modal {
    width: calc(100vw - 1rem) !important;
    max-width: calc(100vw - 1rem) !important;
    max-height: 92svh !important;
    border-radius: 16px !important;
  }
  .ap-opt-btn {
    min-height: 46px !important;
    padding: 0.7rem 0.8rem !important;
    font-size: 0.9rem !important;
  }
}

/* Desktop hides the mobile-inline IAST duplicate */
.vv-conj-iast-mob {
  display: none;
}"""


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "styles.css").exists() and (c / "index.html").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\fix_card_size_conjugations_mobile.py")


def patch_conjugation_scroller(root: Path) -> None:
    p = root / "sastrasvam_conjugation_scroll.js"
    if not p.exists():
        print("sastrasvam_conjugation_scroll.js: not found (run upgrade_conjugations_and_explanations.py first)")
        return
    js = read_norm(p)

    # 1. Add accurate Devanāgarī -> IAST transliterator helper if not yet present
    iast_fn = """  function devToIast(str) {
    if (!str) return "";
    const V = { "अ":"a","आ":"ā","इ":"i","ई":"ī","उ":"u","ऊ":"ū","ऋ":"ṛ","ॠ":"ṝ","ऌ":"ḷ","ए":"e","ऐ":"ai","ओ":"o","औ":"au" };
    const M = { "ा":"ā","ि":"i","ी":"ī","ु":"u","ू":"ū","ृ":"ṛ","ॄ":"ṝ","ॢ":"ḷ","े":"e","ै":"ai","ो":"o","ौ":"au" };
    const C = {
      "क":"k","ख":"kh","ग":"g","घ":"gh","ङ":"ṅ",
      "च":"c","छ":"ch","ज":"j","झ":"jh","ञ":"ñ",
      "ट":"ṭ","ठ":"ṭh","ड":"ḍ","ढ":"ḍh","ण":"ṇ",
      "त":"t","थ":"th","द":"d","ध":"dh","न":"n",
      "प":"p","फ":"ph","ब":"b","भ":"bh","म":"m",
      "य":"y","र":"r","ल":"l","व":"v",
      "श":"ś","ष":"ṣ","स":"s","ह":"h",
    };
    const S = { "ं":"ṁ","ः":"ḥ","ँ":"m̐","ऽ":"'" };
    let out = "";
    for (let i = 0; i < str.length; i++) {
      const ch = str[i];
      if (C[ch]) {
        const nxt = str[i + 1];
        if (nxt === "्") { out += C[ch]; i++; }
        else if (M[nxt]) { out += C[ch] + M[nxt]; i++; }
        else { out += C[ch] + "a"; }
      } else if (V[ch]) {
        out += V[ch];
      } else if (S[ch]) {
        out += S[ch];
      } else if (ch !== "्") {
        out += ch;
      }
    }
    return out;
  }

  function esc(s) {"""

    if "function devToIast(" not in js:
        assert "  function esc(s) {" in js, "Could not locate esc() in sastrasvam_conjugation_scroll.js"
        js = js.replace("  function esc(s) {", iast_fn, 1)

    # 2. Replace 3-column cramped rowHtml with balanced full-width 4-column spread (with mobile-stacked IAST!)
    old_row = """    const rowHtml = (r) => `
      <div class="vv-conj-row" data-say="${esc(r.form)}" title="Click to pronounce ${esc(r.form)}">
        <span class="vv-conj-tag">${esc(r.lakaraSa)} · ${esc(r.person)}</span>
        <span class="vv-conj-form sa">${esc(r.form)}</span>
        <span class="vv-conj-meta">${d.pada === "U" ? `<em class="vv-conj-voice">${esc(r.voiceLbl)}</em> · ` : ""}${esc(r.gloss)}</span>
      </div>`;"""

    new_row = """    const rowHtml = (r) => {
      const iastTxt = devToIast(r.form);
      const voiceBadge = d.pada === "U" ? `<em class="vv-conj-voice">${esc(r.voiceLbl)}</em>` : "";
      return `
      <div class="vv-conj-row" data-say="${esc(r.form)}" title="Click to pronounce ${esc(r.form)} (${esc(iastTxt)})">
        <span class="vv-conj-tag"><span class="vv-conj-lk sa">${esc(r.lakaraSa)}</span><span class="vv-conj-per">${esc(r.person)}</span></span>
        <span class="vv-conj-form-wrap"><span class="vv-conj-form sa">${esc(r.form)}</span><span class="vv-conj-iast-mob">${esc(iastTxt)}</span></span>
        <span class="vv-conj-iast-col"><span class="vv-conj-iast">${esc(iastTxt)}</span>${voiceBadge}</span>
        <span class="vv-conj-meta"><span>${esc(r.gloss)}</span><span class="vv-conj-aud" aria-hidden="true">🔊</span></span>
      </div>`;
    };"""

    if "vv-conj-iast-col" not in js and old_row in js:
        js = js.replace(old_row, new_row, 1)

    p.write_text(js, encoding="utf-8")
    print("sastrasvam_conjugation_scroll.js: upgraded to full-width 4-column spread with IAST & mobile-optimized 3-column rows")


def patch_verbavia_ui(root: Path) -> None:
    p = root / "sastrasvam_verbavia_ui.js"
    if not p.exists():
        return
    js = read_norm(p)

    # Prevent clicks inside expanded Scriptural Usage / Derived Words blocks from accidentally flipping the card,
    # and gently scroll newly expanded sections into view inside the fixed-height card!
    anchor = "    const tMeta = document.getElementById(\"toggle-meta\");"
    hook = """    // Prevent clicks/text-selection inside expanded Scriptural Usage & Derived Words from flipping fixed card
    document.addEventListener("click", (e) => {
      if (e.target.closest("#sec-examples, #sec-words, #avy-sec-examples, #gd-sec-ex, .section-block")) {
        e.stopPropagation();
      }
      const revBtn = e.target.closest("#btn-toggle-examples, #btn-toggle-words, #avy-btn-toggle-examples, #gd-toggle-ex");
      if (revBtn) {
        setTimeout(() => {
          const cardBack = revBtn.closest("#card-back, #avy-card-back, .gd-card-back");
          const opened = cardBack?.querySelector(".section-block:not(.hidden)");
          if (opened) opened.scrollIntoView({ behavior: "smooth", block: "nearest" });
        }, 40);
      }
    }, true);

    const tMeta = document.getElementById("toggle-meta");"""

    if "Prevent clicks/text-selection inside expanded Scriptural Usage" not in js and anchor in js:
        js = js.replace(anchor, hook, 1)
        p.write_text(js, encoding="utf-8")
        print("sastrasvam_verbavia_ui.js: added smooth internal scroll-into-view & safe click handling inside fixed cards")
    else:
        print("sastrasvam_verbavia_ui.js: internal card scroll handling already wired")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    css = read_norm(p)
    marker = "/* ==================== Standardized Fixed Cards, Full-Width Conjugations & Mobile Optimization ==================== */"
    if marker in css:
        css = css[: css.index(marker)].rstrip() + "\n\n" + STANDARDIZED_MOBILE_CSS.strip() + "\n"
    else:
        css = css.rstrip() + "\n\n" + STANDARDIZED_MOBILE_CSS.strip() + "\n"
    p.write_text(css, encoding="utf-8")
    print("styles.css: standardized fixed card height across all 6 decks, spread conjugations 100% width & optimized mobile")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 57)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
            p.write_text(sw, encoding="utf-8")
        print(f"sw.js: ensured cache sastrasvam-v{next_v}")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")
    patch_conjugation_scroller(root)
    patch_verbavia_ui(root)
    patch_styles_css(root)
    patch_sw_js(root)
    print("\n=== STANDARDIZED CARDS, FULL-WIDTH CONJUGATIONS & MOBILE OPTIMIZATION COMPLETE ===")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "Standardize fixed card height across all decks, spread conjugations full-width with IAST, and heavily optimize mobile UX"')
    print("  git push")


if __name__ == "__main__":
    main()
