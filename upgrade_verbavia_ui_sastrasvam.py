#!/usr/bin/env python3
r"""
Śāstrasvam — VerbaVia-Grade Clean UI, Instant Space Flip & Always-Outside 4-Button Bar
======================================================================================
Upgrades Śāstrasvam across ALL 6 modules (/dhatu, /avyaya, /tin, /sup, /krt, /taddhita)
to match VerbaVia's crisp, calm, ultra-smooth flashcard workbench:

  1. Fixes Root-Cause `Space` / Keyboard Bug Across ALL 6 Scripts:
     • Fixes the `!document.getElementById(...)?.classList.contains("hidden")` trap
       where any unmounted modal returned `!undefined === true` and silently blocked
       `Space`, `←`, `→`, and `1–4` shortcuts!
     • Blurs clicked/focused buttons before Spacebar fires so `Space` ALWAYS flips the
       active card cleanly with zero page scrolling or accidental button re-clicks.
     • Adds `A` Audio shortcut (matching VerbaVia) alongside existing `S` Audio.

  2. Always-Outside 4 Grading Buttons BEFORE & AFTER Flipping (All 6 Modules):
     • `1 · Again` (Crimson · 2× Recovery Queue)
     • `2 · Hard`  (Amber · Keep in Learning · 2× Rec)
     • `3 · Good`  (Indigo · 1/2 Good → 2/2 ★ Master (+1 CP) / Review only)
     • `4 · Best`  (Emerald · 1× Best → Checkpoint / Review only)
     • Keys `1–4` work immediately before OR after flipping (anti-repeat protected).
     • Preserves exact VakYatra/VerbaVia checkpoint rule: 1st Good = +0, 2nd Good /
       1st Best on unmastered card = +1/10 Checkpoint, Already-Mastered = +0.

  3. VerbaVia-Style Clean Interface & Silky Transitions (`sastrasvam_verbavia_ui.js`):
     • Spacious midnight-slate card shell (`border-radius: 20px`) with crisp in-card
       top metadata bar (`DHĀTU · 2× RECOVERY · 1P` on left, `Card 1/1142 · Cycle 0/10`
       on right) and Warm Ivory light-mode compatibility.
     • Centered hero Devanāgarī + IAST + clean `Pronounce (sa-IN)` pill + `Click card
       or press [Space] to flip`.
     • Single-row bottom action bar: `[← Prev] [Next →] [Shuffle]` (adds Fisher-Yates
       Shuffle to Dhātus too!) + `Shortcuts: Space Flip · 1–4 Grade · A Audio · ? Guide`.
     • Smooth `cubic-bezier(0.22, 1, 0.36, 1)` card reveal animation on every flip & advance.
     • Bumps `sw.js` cache cleanly to `sastrasvam-v54`.

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\upgrade_verbavia_ui_sastrasvam.py
"""

from __future__ import annotations

import re
from pathlib import Path

VERBAVIA_UI_JS = r"""/* =========================================================================
 * Śāstrasvam — VerbaVia-Grade Clean UI & Ergonomic Polish Engine
 * =========================================================================
 * Brings VerbaVia's calm, spacious, razor-sharp flashcard workbench to ALL
 * 6 Śāstrasvam modules (/dhatu, /avyaya, /tin, /sup, /krt, /taddhita):
 *   • Sleek in-card top bar (Module · Live Status · Grammar Tag | Card X/Y · Cycle Z/10)
 *   • Centered hero Devanāgarī + IAST + clean Pronounce (sa-IN) pill
 *   • Smooth Spacebar flip (never hijacked by focused buttons or missing modals!)
 *   • 4 tactile color-coded grading cards ALWAYS visible right outside below
 *     the card BEFORE & AFTER flipping (1·Again, 2·Hard, 3·Good, 4·Best)
 *   • Single-row footer: [← Prev] [Next →] [Shuffle]  +  Shortcuts hint
 *   • Keyboard `A` or `S` triggers Sanskrit pronunciation instantly
 * ========================================================================= */
(function () {
  function isModalVisible(id) {
    const el = document.getElementById(id);
    return !!(el && !el.classList.contains("hidden"));
  }

  function anyModalOpen() {
    return (
      isModalVisible("ap-modal-backdrop") ||
      isModalVisible("vs-backdrop") ||
      isModalVisible("pk-cmd-backdrop")
    );
  }

  function activeDeckSlug() {
    const p = (window.location.pathname || "/").replace(/\/+$/, "") || "/";
    if (p === "/dhatu") return "dhatu";
    if (p === "/avyaya") return "avyaya";
    if (["/tin", "/sup", "/krt", "/taddhita"].includes(p)) return p.slice(1);
    const avy = document.getElementById("section-avyaya");
    if (avy && !avy.classList.contains("hidden")) return "avyaya";
    const fc = document.getElementById("view-flashcard");
    if (fc && !fc.classList.contains("hidden")) return "dhatu";
    return null;
  }

  function speakCurrentCard() {
    const deck = activeDeckSlug();
    if (!deck) return;
    let text = "";
    if (deck === "dhatu") {
      text = document.getElementById("front-dhatu")?.textContent || document.getElementById("back-dhatu")?.textContent || "";
    } else if (deck === "avyaya") {
      text = document.getElementById("avy-front-word")?.textContent || document.getElementById("avy-back-word")?.textContent || "";
    } else {
      text = document.querySelector(`#gd-card-${deck} .gd-card-head, #gd-card-${deck} .gd-back-head`)?.textContent || "";
    }
    text = text.trim();
    if (!text || text === "—") return;
    if (window.SastrasvamSuite?.speakSanskrit) window.SastrasvamSuite.speakSanskrit(text);
    else if ("speechSynthesis" in window) {
      try {
        window.speechSynthesis.cancel();
        const u = new SpeechSynthesisUtterance(text);
        u.lang = "sa-IN";
        u.rate = 0.88;
        window.speechSynthesis.speak(u);
      } catch (_) {}
    }
  }

  function getCardPills(deck, cardId) {
    const ap = window.SastrasvamAP;
    const st = ap?.getState?.();
    const ds = st?.decks?.[deck];
    const rec = cardId ? ds?.srs?.[cardId] : null;
    const recQ = cardId ? ds?.recoveryQueue?.[cardId] : null;
    const cpCount = ds ? (ds.checkpointCount || 0) : 0;

    let statusPill = { text: "NEW", cls: "vv-pill-new" };
    if (recQ && recQ.remaining > 0) {
      statusPill = { text: `2× RECOVERY (${recQ.remaining} left)`, cls: "vv-pill-rec" };
    } else if (ap?.isCardMastered?.(rec)) {
      statusPill = { text: "✓ MASTERED", cls: "vv-pill-master" };
    } else if (ap?.getGoodStreak?.(rec) === 1) {
      statusPill = { text: "GOOD 1/2", cls: "vv-pill-good1" };
    } else if (rec) {
      statusPill = { text: "LEARNING · 0/2", cls: "vv-pill-learn" };
    }
    return { statusPill, cpCount };
  }

  function buildTopBarHtml(modLabel, statusPill, tagText, rightText) {
    return `
      <div class="vv-card-top-left">
        <span class="vv-pill vv-pill-mod">${modLabel}</span>
        <span class="vv-pill ${statusPill.cls}">${statusPill.text}</span>
        ${tagText ? `<span class="vv-pill vv-pill-tag">${tagText}</span>` : ""}
      </div>
      <div class="vv-card-top-right">${rightText}</div>`;
  }

  function decorateDhatuCard() {
    const cardEl = document.getElementById("flashcard");
    const front = document.getElementById("card-front");
    const back = document.getElementById("card-back");
    if (!cardEl || !front) return;

    const cardId = cardEl.dataset.cardId || "";
    const counter = (document.getElementById("card-counter")?.textContent || "0 / 0").replace(/\s*\/\s*/, "/");
    const metaText = document.getElementById("back-meta")?.textContent?.trim() || "";
    const showTags = !!document.getElementById("toggle-meta")?.checked;
    const shortTag = showTags && metaText ? metaText.split("·").slice(0, 2).join("·").trim() : "";
    const { statusPill, cpCount } = getCardPills("dhatu", cardId);

    // 1. Sleek VerbaVia top bar inside card (visible on front & back!)
    let topBar = document.getElementById("vv-dhatu-topbar");
    if (!topBar) {
      topBar = document.createElement("div");
      topBar.id = "vv-dhatu-topbar";
      topBar.className = "vv-card-topbar";
      cardEl.insertBefore(topBar, cardEl.firstChild);
    }
    topBar.innerHTML = buildTopBarHtml("DHĀTU", statusPill, shortTag, `Card ${counter} · Cycle ${cpCount}/10`);

    // 2. Clean Pronounce (sa-IN) pill inside front
    let sayBtn = document.getElementById("vv-dhatu-say");
    const hint = front.querySelector(".flip-hint");
    if (!sayBtn) {
      sayBtn = document.createElement("button");
      sayBtn.type = "button";
      sayBtn.id = "vv-dhatu-say";
      sayBtn.className = "vv-say-btn";
      sayBtn.innerHTML = "Pronounce (sa-IN)";
      sayBtn.addEventListener("click", (e) => {
        e.stopPropagation();
        speakCurrentCard();
      });
      if (hint) front.insertBefore(sayBtn, hint);
      else front.appendChild(sayBtn);
    }
    if (hint && !hint.dataset.vvHint) {
      hint.dataset.vvHint = "1";
      hint.innerHTML = 'Click card or press <kbd class="vv-kbd">Space</kbd> to flip';
    }

    // 3. Upgrade bottom action bar to VerbaVia single-row layout: [← Prev] [Next →] [Shuffle] + Shortcuts
    const actionBar = document.querySelector("#view-flashcard .action-bar");
    if (actionBar && !actionBar.dataset.vvBar) {
      actionBar.dataset.vvBar = "1";
      actionBar.classList.add("vv-footer-bar");
      const prevBtn = document.getElementById("btn-prev");
      const nextBtn = document.getElementById("btn-next");
      let shufBtn = document.getElementById("btn-dhatu-shuffle");
      if (!shufBtn) {
        shufBtn = document.createElement("button");
        shufBtn.type = "button";
        shufBtn.id = "btn-dhatu-shuffle";
        shufBtn.className = "nav-btn";
        shufBtn.textContent = "Shuffle";
        shufBtn.addEventListener("click", () => {
          if (typeof window.SastrasvamShuffleDhatus === "function") window.SastrasvamShuffleDhatus();
          shufBtn.blur();
        });
      }
      const leftWrap = document.createElement("div");
      leftWrap.className = "vv-footer-left";
      if (prevBtn) leftWrap.appendChild(prevBtn);
      if (nextBtn) leftWrap.appendChild(nextBtn);
      leftWrap.appendChild(shufBtn);

      const rightHint = document.createElement("div");
      rightHint.className = "vv-footer-shortcuts";
      rightHint.textContent = "Shortcuts: Space Flip · 1–4 Grade · A Audio · ? Guide";

      // Remove legacy empty rate-group wrapper if present
      actionBar.querySelector(".rate-group")?.remove();
      actionBar.innerHTML = "";
      actionBar.appendChild(leftWrap);
      actionBar.appendChild(rightHint);
    }

    // Keep card flip state class synced for smooth animation
    const isFlipped = !!(back && !back.classList.contains("hidden"));
    cardEl.classList.toggle("vv-is-flipped", isFlipped);
  }

  function decorateAvyayaCard() {
    const cardEl = document.getElementById("avy-card");
    const front = document.getElementById("avy-card-front");
    const back = document.getElementById("avy-card-back");
    if (!cardEl || !front) return;

    const cardId = cardEl.dataset.cardId || document.getElementById("ap-grade-avyaya")?.dataset.cardId || "";
    const rawCnt = document.getElementById("avy-counter")?.textContent || "Card 0 of 0";
    const m = rawCnt.match(/(\d+)\s+of\s+(\d+)/i);
    const cntStr = m ? `${m[1]}/${m[2]}` : rawCnt;
    const showTags = !!document.getElementById("avy-toggle-tags")?.checked;
    const catTag = showTags ? (document.getElementById("avy-back-meta")?.textContent?.split("·")[1]?.trim() || "") : "";
    const { statusPill, cpCount } = getCardPills("avyaya", cardId);

    let topBar = document.getElementById("vv-avyaya-topbar");
    if (!topBar) {
      topBar = document.createElement("div");
      topBar.id = "vv-avyaya-topbar";
      topBar.className = "vv-card-topbar";
      cardEl.insertBefore(topBar, cardEl.firstChild);
    }
    topBar.innerHTML = buildTopBarHtml("AVYAYA", statusPill, catTag, `Card ${cntStr} · Cycle ${cpCount}/10`);

    let sayBtn = document.getElementById("vv-avyaya-say");
    const hint = front.querySelector(".avy-flip-hint");
    if (!sayBtn) {
      sayBtn = document.createElement("button");
      sayBtn.type = "button";
      sayBtn.id = "vv-avyaya-say";
      sayBtn.className = "vv-say-btn";
      sayBtn.innerHTML = "Pronounce (sa-IN)";
      sayBtn.addEventListener("click", (e) => {
        e.stopPropagation();
        speakCurrentCard();
      });
      if (hint) front.insertBefore(sayBtn, hint);
      else front.appendChild(sayBtn);
    }
    if (hint && !hint.dataset.vvHint) {
      hint.dataset.vvHint = "1";
      hint.innerHTML = 'Click card or press <kbd class="vv-kbd">Space</kbd> to flip';
    }

    const ctrlBar = document.querySelector("#avy-view-flashcards .avy-controls");
    if (ctrlBar && !ctrlBar.dataset.vvBar) {
      ctrlBar.dataset.vvBar = "1";
      ctrlBar.classList.add("vv-footer-bar");
      const prevBtn = document.getElementById("avy-btn-prev");
      const nextBtn = document.getElementById("avy-btn-next");
      const shufBtn = document.getElementById("avy-btn-shuffle");
      const leftWrap = document.createElement("div");
      leftWrap.className = "vv-footer-left";
      if (prevBtn) leftWrap.appendChild(prevBtn);
      if (nextBtn) leftWrap.appendChild(nextBtn);
      if (shufBtn) leftWrap.appendChild(shufBtn);

      const rightHint = document.createElement("div");
      rightHint.className = "vv-footer-shortcuts";
      rightHint.textContent = "Shortcuts: Space Flip · 1–4 Grade · A Audio · ? Guide";

      const hiddenMaster = document.getElementById("avy-btn-master");
      ctrlBar.innerHTML = "";
      ctrlBar.appendChild(leftWrap);
      if (hiddenMaster) ctrlBar.appendChild(hiddenMaster);
      ctrlBar.appendChild(rightHint);
    }

    const isFlipped = !!(back && !back.classList.contains("hidden"));
    cardEl.classList.toggle("vv-is-flipped", isFlipped);
  }

  function triggerSmoothPulse(el) {
    if (!el) return;
    el.classList.remove("vv-anim-flip");
    void el.offsetWidth;
    el.classList.add("vv-anim-flip");
  }

  function syncAllDecorations() {
    decorateDhatuCard();
    decorateAvyayaCard();
  }

  /* ---- Bulletproof Global Spacebar & `A` Audio Handler ---- */
  function bindErgonomicKeys() {
    document.addEventListener("keydown", (e) => {
      if (anyModalOpen()) return;
      const ae = document.activeElement;
      if (ae && ["INPUT", "SELECT", "TEXTAREA"].includes(ae.tagName)) return;

      const deck = activeDeckSlug();
      if (!deck) return;

      // `A` triggers Sanskrit audio (VerbaVia parity alongside Śāstrasvam `S`)
      if (e.key.toLowerCase() === "a" && !e.ctrlKey && !e.metaKey && !e.altKey) {
        const isFc =
          (deck === "dhatu" && isModalVisible("view-flashcard")) ||
          (deck === "avyaya" && isModalVisible("avy-view-flashcards")) ||
          !!document.getElementById(`gd-card-${deck}`);
        if (isFc) {
          e.preventDefault();
          speakCurrentCard();
        }
        return;
      }

      // Blur buttons before Space executes so focused Prev/Next/Grade buttons NEVER hijack Spacebar!
      if (e.code === "Space" && ae && ae.tagName === "BUTTON") {
        ae.blur();
      }
    }, true);

    // Blur nav/grade buttons after click so Space immediately flips the next card cleanly
    document.addEventListener("click", (e) => {
      const btn = e.target.closest(".ap-grade-btn, .nav-btn, .avy-ctrl-btn, .vv-say-btn");
      if (btn) setTimeout(() => btn.blur(), 10);
    });
  }

  function init() {
    bindErgonomicKeys();
    syncAllDecorations();
    setTimeout(syncAllDecorations, 250);
    setTimeout(syncAllDecorations, 800);

    // Observe card changes & flips to keep topbar pills and silky animations in sync
    [
      ["flashcard", "card-back", "front-dhatu", decorateDhatuCard],
      ["avy-card", "avy-card-back", "avy-front-word", decorateAvyayaCard],
    ].forEach(([cardId, backId, wordId, fn]) => {
      const cardEl = document.getElementById(cardId);
      const backEl = document.getElementById(backId);
      const wordEl = document.getElementById(wordId);
      if (backEl) {
        new MutationObserver(() => {
          fn();
          triggerSmoothPulse(cardEl);
        }).observe(backEl, { attributes: true, attributeFilter: ["class"] });
      }
      if (wordEl) {
        new MutationObserver(() => {
          fn();
          triggerSmoothPulse(cardEl);
        }).observe(wordEl, { childList: true, characterData: true, subtree: true });
      }
    });

    const tMeta = document.getElementById("toggle-meta");
    if (tMeta) tMeta.addEventListener("change", decorateDhatuCard);
    const aTags = document.getElementById("avy-toggle-tags");
    if (aTags) aTags.addEventListener("change", decorateAvyayaCard);
  }

  window.SastrasvamVV = {
    syncAllDecorations,
    speakCurrentCard,
    isModalVisible,
    anyModalOpen,
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();"""
VERBAVIA_UI_CSS = r"""/* ==================== VerbaVia-Grade Clean UI Overhaul ==================== */
:root {
  --vv-bg: #080d18;
  --vv-card-bg: linear-gradient(180deg, #101726 0%, #0c1220 100%);
  --vv-card-border: rgba(148, 163, 184, 0.2);
  --vv-card-hover-border: rgba(224, 169, 82, 0.42);
  --vv-muted: #8b9ab2;
  --vv-pill-bg: rgba(148, 163, 184, 0.08);
  --vv-pill-border: rgba(148, 163, 184, 0.22);
}

html[data-theme="light"] {
  --vv-bg: #f8f5ef;
  --vv-card-bg: linear-gradient(180deg, #ffffff 0%, #fcfaf5 100%);
  --vv-card-border: rgba(120, 113, 108, 0.24);
  --vv-card-hover-border: rgba(180, 120, 30, 0.48);
  --vv-muted: #57534e;
  --vv-pill-bg: rgba(120, 113, 108, 0.08);
  --vv-pill-border: rgba(120, 113, 108, 0.24);
}

body {
  background: var(--vv-bg, #080d18);
  -webkit-font-smoothing: antialiased;
}

/* Hide redundant progress rows above Dhātu & Avyaya cards (merged into clean in-card header!) */
#view-flashcard > .progress-row,
#avy-view-flashcards > .avy-progress-row,
.gd-fc-host > .progress-row {
  display: none !important;
}

/* Hide older scattered audio icons inside front headings since centered Pronounce pill handles audio cleanly */
#flashcard .vs-speak-btn,
#avy-card .vs-speak-btn {
  display: none !important;
}

/* Sleek, Calm, VerbaVia-Style Flashcard Surface (All 6 Modules) */
#flashcard,
#avy-card,
.gd-flashcard {
  position: relative;
  background: var(--vv-card-bg) !important;
  border: 1px solid var(--vv-card-border) !important;
  border-radius: 20px !important;
  min-height: 365px !important;
  padding: 1.5rem 2rem 1.75rem !important;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.04) !important;
  display: flex !important;
  flex-direction: column !important;
  justify-content: space-between !important;
  transition: border-color 0.22s ease, transform 0.22s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.22s ease !important;
  cursor: pointer;
}

#flashcard:hover,
#avy-card:hover,
.gd-flashcard:hover {
  border-color: var(--vv-card-hover-border) !important;
  box-shadow: 0 24px 56px rgba(0, 0, 0, 0.38), 0 0 0 1px rgba(224, 169, 82, 0.14) !important;
}

/* Silky smooth flip / card change animation */
@keyframes vvCardReveal {
  0% { opacity: 0.72; transform: translateY(4px) scale(0.992); }
  100% { opacity: 1; transform: translateY(0) scale(1); }
}
.vv-anim-flip {
  animation: vvCardReveal 0.22s cubic-bezier(0.22, 1, 0.36, 1);
}

/* In-Card VerbaVia Top Metadata Bar */
.vv-card-topbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.6rem;
  width: 100%;
  margin-bottom: 1.15rem;
}
.vv-card-top-left {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.5rem;
}
.vv-card-top-right {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.84rem;
  color: var(--vv-muted);
  letter-spacing: 0.02em;
}

.vv-pill {
  display: inline-flex;
  align-items: center;
  padding: 0.24rem 0.68rem;
  border-radius: 999px;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  border: 1px solid var(--vv-pill-border);
  background: var(--vv-pill-bg);
  color: var(--vv-muted);
}
.vv-pill-mod {
  background: rgba(224, 169, 82, 0.12);
  border-color: rgba(224, 169, 82, 0.38);
  color: #f4c66c;
}
.vv-pill-rec {
  background: rgba(244, 63, 94, 0.14);
  border-color: rgba(244, 63, 94, 0.42);
  color: #fda4af;
}
.vv-pill-master {
  background: rgba(16, 185, 129, 0.14);
  border-color: rgba(52, 211, 153, 0.42);
  color: #6ee7b7;
}
.vv-pill-good1 {
  background: rgba(99, 102, 241, 0.16);
  border-color: rgba(129, 140, 248, 0.45);
  color: #a5b4fc;
}
.vv-pill-learn {
  background: rgba(245, 158, 11, 0.14);
  border-color: rgba(251, 191, 36, 0.4);
  color: #fcd34d;
}
.vv-pill-tag {
  background: rgba(224, 169, 82, 0.08);
  border-color: rgba(224, 169, 82, 0.34);
  color: #e6be73;
}
html[data-theme="light"] .vv-pill-mod { color: #9a5b0c; }
html[data-theme="light"] .vv-pill-rec { color: #be123c; }
html[data-theme="light"] .vv-pill-master { color: #047857; }
html[data-theme="light"] .vv-pill-good1 { color: #3730a3; }
html[data-theme="light"] .vv-pill-learn { color: #b45309; }
html[data-theme="light"] .vv-pill-tag { color: #9a5b0c; }

/* Centered Front Face Layout */
#card-front,
#avy-card-front,
.gd-card-front {
  flex: 1;
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: center !important;
  text-align: center !important;
  padding: 1.4rem 0 0.6rem !important;
  gap: 0.6rem;
}
#card-front.hidden,
#avy-card-front.hidden,
#card-back.hidden,
#avy-card-back.hidden {
  display: none !important;
}

#front-dhatu,
#avy-front-word,
.gd-card-head {
  font-size: clamp(2.4rem, 5vw, 3.35rem) !important;
  font-weight: 700 !important;
  letter-spacing: 0.01em;
  line-height: 1.2 !important;
  margin: 0 !important;
}

#avy-front-iast,
.gd-card-iast {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 1.02rem !important;
  color: #93b4f5 !important;
  margin: 0 !important;
}
html[data-theme="light"] #avy-front-iast,
html[data-theme="light"] .gd-card-iast {
  color: #2563eb !important;
}

/* Centered VerbaVia Pronounce Pill */
.vv-say-btn {
  margin-top: 0.55rem;
  padding: 0.5rem 1.25rem;
  border-radius: 999px;
  border: 1px solid rgba(148, 163, 184, 0.34);
  background: rgba(255, 255, 255, 0.03);
  color: var(--text, #f1f5f9);
  font-size: 0.86rem;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.16s, border-color 0.16s, transform 0.14s;
}
.vv-say-btn:hover {
  background: rgba(224, 169, 82, 0.14);
  border-color: rgba(224, 169, 82, 0.55);
  transform: translateY(-1px);
}

/* Bottom Flip Hint with Styled Space Keycap */
#card-front .flip-hint,
#avy-card-front .avy-flip-hint,
.gd-card-front .flip-hint {
  margin-top: 1.6rem !important;
  font-size: 0.85rem !important;
  color: var(--vv-muted) !important;
}
.vv-kbd {
  display: inline-block;
  padding: 0.12rem 0.5rem;
  margin: 0 0.18rem;
  border-radius: 6px;
  border: 1px solid rgba(148, 163, 184, 0.28);
  background: rgba(148, 163, 184, 0.1);
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.78rem;
  color: var(--text, #e2e8f0);
}

/* Clean Back Face Rhythm */
#card-back,
#avy-card-back,
.gd-card-back {
  flex: 1;
  width: 100%;
  text-align: left;
  padding-top: 0.2rem;
}

/* ==================== 4 VerbaVia Grading Cards OUTSIDE Below Flashcard ==================== */
.ap-grade-wrap.ap-grade-outside {
  background: transparent !important;
  border: none !important;
  padding: 0 !important;
  margin: 1rem 0 0.85rem !important;
  box-shadow: none !important;
}
/* Hide verbose top status bar inside grade-wrap since the in-card header already displays live status cleanly */
.ap-grade-wrap.ap-grade-outside .ap-grade-status {
  display: none !important;
}

.ap-grade-wrap.ap-grade-outside .ap-grade-grid {
  display: grid !important;
  grid-template-columns: repeat(4, minmax(0, 1fr)) !important;
  gap: 0.75rem !important;
}

.ap-grade-wrap.ap-grade-outside .ap-grade-btn {
  border-radius: 14px !important;
  padding: 1.02rem 0.8rem !important;
  min-height: 76px !important;
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 0.28rem !important;
  cursor: pointer !important;
  transition: transform 0.16s cubic-bezier(0.22, 1, 0.36, 1), background 0.16s, border-color 0.16s, box-shadow 0.16s !important;
}
.ap-grade-wrap.ap-grade-outside .ap-grade-btn:hover {
  transform: translateY(-2px) !important;
}
.ap-grade-wrap.ap-grade-outside .ap-grade-btn:active {
  transform: translateY(0) scale(0.985) !important;
}
.ap-grade-wrap.ap-grade-outside .ap-g-title {
  font-size: 0.96rem !important;
  font-weight: 700 !important;
  letter-spacing: 0.01em;
}
.ap-grade-wrap.ap-grade-outside .ap-g-sub {
  font-size: 0.76rem !important;
  opacity: 0.88 !important;
  font-weight: 500;
}

/* Exact VerbaVia 4-Button Palette (Crimson / Amber / Indigo / Emerald) */
.ap-grade-wrap.ap-grade-outside .ap-grade-btn.g-again {
  background: rgba(159, 18, 57, 0.18) !important;
  border: 1px solid rgba(244, 63, 94, 0.48) !important;
  color: #fda4af !important;
}
.ap-grade-wrap.ap-grade-outside .ap-grade-btn.g-again:hover {
  background: rgba(159, 18, 57, 0.28) !important;
  border-color: rgba(251, 113, 133, 0.75) !important;
  box-shadow: 0 8px 22px rgba(244, 63, 94, 0.16) !important;
}

.ap-grade-wrap.ap-grade-outside .ap-grade-btn.g-hard {
  background: rgba(146, 64, 14, 0.2) !important;
  border: 1px solid rgba(245, 158, 11, 0.48) !important;
  color: #fcd34d !important;
}
.ap-grade-wrap.ap-grade-outside .ap-grade-btn.g-hard:hover {
  background: rgba(146, 64, 14, 0.32) !important;
  border-color: rgba(251, 191, 36, 0.75) !important;
  box-shadow: 0 8px 22px rgba(245, 158, 11, 0.16) !important;
}

.ap-grade-wrap.ap-grade-outside .ap-grade-btn.g-good {
  background: rgba(55, 48, 163, 0.22) !important;
  border: 1px solid rgba(129, 140, 248, 0.5) !important;
  color: #a5b4fc !important;
}
.ap-grade-wrap.ap-grade-outside .ap-grade-btn.g-good:hover {
  background: rgba(55, 48, 163, 0.34) !important;
  border-color: rgba(165, 180, 252, 0.78) !important;
  box-shadow: 0 8px 22px rgba(99, 102, 241, 0.18) !important;
}

.ap-grade-wrap.ap-grade-outside .ap-grade-btn.g-easy {
  background: rgba(6, 78, 59, 0.28) !important;
  border: 1px solid rgba(52, 211, 153, 0.48) !important;
  color: #6ee7b7 !important;
}
.ap-grade-wrap.ap-grade-outside .ap-grade-btn.g-easy:hover {
  background: rgba(6, 78, 59, 0.42) !important;
  border-color: rgba(110, 231, 183, 0.78) !important;
  box-shadow: 0 8px 22px rgba(16, 185, 129, 0.18) !important;
}

/* Light-Mode Legibility for the 4 VerbaVia Buttons */
html[data-theme="light"] .ap-grade-wrap.ap-grade-outside .ap-grade-btn.g-again {
  background: #fff1f2 !important; border-color: #fda4af !important; color: #be123c !important;
}
html[data-theme="light"] .ap-grade-wrap.ap-grade-outside .ap-grade-btn.g-hard {
  background: #fffbeb !important; border-color: #fcd34d !important; color: #b45309 !important;
}
html[data-theme="light"] .ap-grade-wrap.ap-grade-outside .ap-grade-btn.g-good {
  background: #eef2ff !important; border-color: #a5b4fc !important; color: #3730a3 !important;
}
html[data-theme="light"] .ap-grade-wrap.ap-grade-outside .ap-grade-btn.g-easy {
  background: #ecfdf5 !important; border-color: #6ee7b7 !important; color: #047857 !important;
}

/* ==================== VerbaVia Single-Row Footer Bar ([Prev] [Next] [Shuffle] ... Shortcuts) ==================== */
.vv-footer-bar {
  display: flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  flex-wrap: wrap !important;
  gap: 0.75rem !important;
  margin-top: 0.65rem !important;
}
.vv-footer-left {
  display: flex;
  align-items: center;
  gap: 0.55rem;
}
.vv-footer-left button {
  background: rgba(255, 255, 255, 0.03) !important;
  border: 1px solid rgba(148, 163, 184, 0.25) !important;
  border-radius: 10px !important;
  padding: 0.46rem 0.92rem !important;
  font-size: 0.84rem !important;
  font-weight: 600 !important;
  color: var(--text, #e2e8f0) !important;
  cursor: pointer;
  transition: background 0.16s, border-color 0.16s, transform 0.14s !important;
}
.vv-footer-left button:hover {
  background: rgba(255, 255, 255, 0.08) !important;
  border-color: rgba(224, 169, 82, 0.45) !important;
  transform: translateY(-1px);
}
html[data-theme="light"] .vv-footer-left button {
  background: #ffffff !important;
  border-color: rgba(120, 113, 108, 0.28) !important;
  color: #1c1917 !important;
}
.vv-footer-shortcuts {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.78rem;
  color: var(--vv-muted);
}

/* Declutter top utility & HUD strips into sleek calm bars */
.vs-utility-bar,
.ap-hud {
  border-radius: 14px !important;
  border-color: rgba(148, 163, 184, 0.16) !important;
  backdrop-filter: blur(8px);
}

@media (max-width: 720px) {
  .ap-grade-wrap.ap-grade-outside .ap-grade-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
  }
  #flashcard,
  #avy-card,
  .gd-flashcard {
    padding: 1.15rem 1.15rem 1.35rem !important;
    min-height: 310px !important;
  }
  .vv-footer-shortcuts {
    width: 100%;
    text-align: center;
  }
}"""


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "anti_procrastination.js").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\upgrade_verbavia_ui_sastrasvam.py")


def fix_modal_negation_bug(text: str) -> str:
    """Replace broken `!el("x")?.classList.contains("hidden")` with safe existence-checked form."""
    text = re.sub(
        r'!document\.getElementById\("([^"]+)"\)\?\.classList\.contains\("hidden"\)',
        r'(document.getElementById("\1") && !document.getElementById("\1").classList.contains("hidden"))',
        text,
    )
    text = re.sub(
        r'!el\("([^"]+)"\)\?\.classList\.contains\("hidden"\)',
        r'(el("\1") && !el("\1").classList.contains("hidden"))',
        text,
    )
    text = re.sub(
        r'!\$\("([^"]+)"\)\?\.classList\.contains\("hidden"\)',
        r'($("\1") && !$("\1").classList.contains("hidden"))',
        text,
    )
    return text


def patch_app_js(root: Path) -> None:
    p = root / "app.js"
    js = read_norm(p)
    js = fix_modal_negation_bug(js)

    # Fix Spacebar when a button had focus & expose SastrasvamShuffleDhatus()
    old_kd = '    if (currentMode !== "flashcard" || tag === "INPUT" || tag === "SELECT" || tag === "TEXTAREA") return;'
    new_kd = '    if (currentMode !== "flashcard" || tag === "INPUT" || tag === "SELECT" || tag === "TEXTAREA") return;\n    if (e.code === "Space" && document.activeElement && document.activeElement.tagName === "BUTTON") document.activeElement.blur();'
    if 'document.activeElement.tagName === "BUTTON") document.activeElement.blur();' not in js and old_kd in js:
        js = js.replace(old_kd, new_kd, 1)

    if "window.SastrasvamShuffleDhatus" not in js:
        old_next = "function nextCard() {"
        shuffle_fn = """window.SastrasvamShuffleDhatus = function () {
  if (!filteredDhatus.length) return;
  for (let i = filteredDhatus.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [filteredDhatus[i], filteredDhatus[j]] = [filteredDhatus[j], filteredDhatus[i]];
  }
  currentIndex = 0;
  isFlipped = false;
  renderFlashcard();
  window.SastrasvamAP?.renderInlineGradeBar?.("dhatu");
  window.SastrasvamVV?.syncAllDecorations?.();
};

function nextCard() {"""
        if old_next in js:
            js = js.replace(old_next, shuffle_fn, 1)

    p.write_text(js, encoding="utf-8")
    print("app.js: fixed Space/modal bug, added Dhātu Shuffle & button-blur ergonomics")


def patch_avyaya_js(root: Path) -> None:
    p = root / "avyaya.js"
    if not p.exists():
        return
    js = read_norm(p)
    js = fix_modal_negation_bug(js)

    # Store item.id directly on #avy-card so outside grade bar & topbar pills always know the current Avyaya immediately
    old_word = '    $("avy-front-word").textContent = item.avyaya;'
    new_word = '    $("avy-card").dataset.cardId = item.id;\n    $("avy-front-word").textContent = item.avyaya;'
    if '$("avy-card").dataset.cardId = item.id;' not in js and old_word in js:
        js = js.replace(old_word, new_word, 1)

    p.write_text(js, encoding="utf-8")
    print("avyaya.js: fixed Space/modal bug & synced live cardId on #avy-card")


def patch_sastrasvam_peak_js(root: Path) -> None:
    p = root / "sastrasvam_peak.js"
    if not p.exists():
        return
    js = read_norm(p)
    js = fix_modal_negation_bug(js)
    p.write_text(js, encoding="utf-8")
    print("sastrasvam_peak.js: fixed unmounted-modal Space/Arrow blocker")


def patch_vakyatra_suite_js(root: Path) -> None:
    p = root / "vakyatra_suite.js"
    if not p.exists():
        return
    js = read_norm(p)
    js = fix_modal_negation_bug(js)
    p.write_text(js, encoding="utf-8")
    print("vakyatra_suite.js: fixed safe section visibility check on audio shortcut")


def patch_anti_procrastination_js(root: Path) -> None:
    p = root / "anti_procrastination.js"
    js = read_norm(p)
    js = fix_modal_negation_bug(js)

    # 1. Show the 4 grading buttons ALWAYS right outside below the card — BEFORE AND AFTER flipping!
    old_hide_unflipped = """    const isFlipped = !!(backEl && !backEl.classList.contains("hidden"));
    if (!isFlipped) {
      bar.classList.add("hidden");
      bar.dataset.cardId = "";
      return;
    }"""
    new_always_show = """    // VerbaVia parity: keep the 4 grading cards ALWAYS visible right outside below the card (before & after flipping!)"""
    if old_hide_unflipped in js:
        js = js.replace(old_hide_unflipped, new_always_show, 1)

    # 2. Update 4-button labels & hints to VerbaVia's super clean style (Again / Hard / Good / Best)
    old_hints = """    const goodMasteryHint = curMastered ? "Review only" : (curStreak >= 1 ? "2/2 ★ Master (+1 CP)" : "1/2 Good");
    const easyMasteryHint = curMastered ? "Review only" : "★ Master (+1 CP)";"""
    new_hints = """    const goodMasteryHint = curMastered ? "Review only" : (curStreak >= 1 ? "2/2 ★ Master (+1 CP)" : "2× Good → Checkpoint (1/2)");
    const easyMasteryHint = curMastered ? "Review only" : "1× Best → Checkpoint";"""
    if old_hints in js:
        js = js.replace(old_hints, new_hints, 1)

    old_grid = """      <div class="ap-grade-grid">
        <button type="button" class="ap-grade-btn g-again" data-ap-g="again">
          <span class="ap-g-title">1 · Again</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "again")} · 0/2</span>
        </button>
        <button type="button" class="ap-grade-btn g-hard" data-ap-g="hard">
          <span class="ap-g-title">2 · Hard</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "hard")} · 0/2</span>
        </button>
        <button type="button" class="ap-grade-btn g-good" data-ap-g="good">
          <span class="ap-g-title">3 · Good</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "good")} · ${goodMasteryHint}</span>
        </button>
        <button type="button" class="ap-grade-btn g-easy" data-ap-g="easy">
          <span class="ap-g-title">4 · Easy</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "easy")} · ${easyMasteryHint}</span>
        </button>
      </div>`;"""

    new_grid = """      <div class="ap-grade-grid">
        <button type="button" class="ap-grade-btn g-again" data-ap-g="again">
          <span class="ap-g-title">1 · Again</span>
          <span class="ap-g-sub">2× Recovery Queue</span>
        </button>
        <button type="button" class="ap-grade-btn g-hard" data-ap-g="hard">
          <span class="ap-g-title">2 · Hard</span>
          <span class="ap-g-sub">Keep in Learning · 2× Rec</span>
        </button>
        <button type="button" class="ap-grade-btn g-good" data-ap-g="good">
          <span class="ap-g-title">3 · Good</span>
          <span class="ap-g-sub">${goodMasteryHint}</span>
        </button>
        <button type="button" class="ap-grade-btn g-easy" data-ap-g="easy">
          <span class="ap-g-title">4 · Best</span>
          <span class="ap-g-sub">${easyMasteryHint}</span>
        </button>
      </div>`;"""
    if old_grid in js:
        js = js.replace(old_grid, new_grid, 1)

    # 3. Re-render outside grade bar whenever front word changes too (even when unflipped!)
    old_obs = """      const coreEl = document.getElementById(coreId);
      if (coreEl) {
        const obs2 = new MutationObserver(() => {
          const b = document.getElementById(backId);
          if (b && !b.classList.contains("hidden")) renderInlineGradeBar(deck);
          syncMasteryDisplays();
        });
        obs2.observe(coreEl, { childList: true, characterData: true, subtree: true });
      }"""
    new_obs = """      const coreEl = document.getElementById(coreId);
      if (coreEl) {
        const obs2 = new MutationObserver(() => {
          renderInlineGradeBar(deck);
          syncMasteryDisplays();
          window.SastrasvamVV?.syncAllDecorations?.();
        });
        obs2.observe(coreEl, { childList: true, characterData: true, subtree: true });
      }
      const frontWordEl = document.getElementById(deck === "dhatu" ? "front-dhatu" : "avy-front-word");
      if (frontWordEl) {
        const obs3 = new MutationObserver(() => {
          renderInlineGradeBar(deck);
          window.SastrasvamVV?.syncAllDecorations?.();
        });
        obs3.observe(frontWordEl, { childList: true, characterData: true, subtree: true });
      }"""
    if "const obs3 = new MutationObserver(" not in js and old_obs in js:
        js = js.replace(old_obs, new_obs, 1)

    # 4. Allow keys 1-4 to grade immediately BEFORE OR AFTER flipping (VerbaVia parity!)
    old_k14 = """      const backEl = document.getElementById(deck === "dhatu" ? "card-back" : "avy-card-back");
      if (!backEl || backEl.classList.contains("hidden")) return;
      if (Date.now() - lastFlipTs < 250) return; // anti-spam guard"""
    new_k14 = """      if (e.repeat) return;
      const isFcOpen = deck === "dhatu"
        ? (document.getElementById("view-flashcard") && !document.getElementById("view-flashcard").classList.contains("hidden"))
        : (document.getElementById("avy-view-flashcards") && !document.getElementById("avy-view-flashcards").classList.contains("hidden"));
      if (!isFcOpen) return;
      if (!document.getElementById(deck === "dhatu" ? "ap-grade-dhatu" : "ap-grade-avyaya")?.dataset.cardId) {
        renderInlineGradeBar(deck);
      }"""
    if old_k14 in js:
        js = js.replace(old_k14, new_k14, 1)

    # 5. Also call renderInlineGradeBar on route switches & expose it on window.SastrasvamAP
    old_nav = """          renderHud();
          renderLockOverlays();
          syncMasteryDisplays();
        }, 40);"""
    new_nav = """          renderHud();
          renderLockOverlays();
          syncMasteryDisplays();
          renderInlineGradeBar("dhatu");
          renderInlineGradeBar("avyaya");
          window.SastrasvamVV?.syncAllDecorations?.();
        }, 40);"""
    if 'renderInlineGradeBar("dhatu");\n          renderInlineGradeBar("avyaya");' not in js and old_nav in js:
        js = js.replace(old_nav, new_nav, 1)

    if "renderInlineGradeBar," not in js:
        js = js.replace("    renderLockOverlays,\n  };", "    renderLockOverlays,\n    renderInlineGradeBar,\n  };", 1)

    # Trigger initial renderInlineGradeBar after init finishes loading datasets
    old_init_end = "      renderLockOverlays();\n    }, 350);"
    new_init_end = '      renderLockOverlays();\n      renderInlineGradeBar("dhatu");\n      renderInlineGradeBar("avyaya");\n      window.SastrasvamVV?.syncAllDecorations?.();\n    }, 350);'
    if 'renderInlineGradeBar("dhatu");\n      renderInlineGradeBar("avyaya");\n      window.SastrasvamVV?.syncAllDecorations?.();\n    }, 350);' not in js and old_init_end in js:
        js = js.replace(old_init_end, new_init_end, 1)

    p.write_text(js, encoding="utf-8")
    print("anti_procrastination.js: 4 VerbaVia grading buttons ALWAYS visible outside before flipping + instant 1-4 keys")


def patch_grammar_decks_js(root: Path) -> None:
    p = root / "grammar_decks.js"
    if not p.exists():
        return
    js = read_norm(p)
    js = fix_modal_negation_bug(js)

    # 1. Always show 4 VerbaVia grading buttons outside below card BEFORE & AFTER flipping!
    js = js.replace('${st.flipped ? renderGradeBarHtml(mod, card) : ""}', '${renderGradeBarHtml(mod, card)}')

    # 2. Match VerbaVia 4-button wording & clean structure
    js = js.replace(
        'const goodHint = info.mastered ? "Review only" : (info.streak >= 1 ? "2/2 ★ Master (+1 CP)" : "1/2 Good");',
        'const goodHint = info.mastered ? "Review only" : (info.streak >= 1 ? "2/2 ★ Master (+1 CP)" : "2× Good → Checkpoint (1/2)");',
    )
    js = js.replace(
        'const easyHint = info.mastered ? "Review only" : "★ Master (+1 CP)";',
        'const easyHint = info.mastered ? "Review only" : "1× Best → Checkpoint";',
    )
    js = js.replace('<span class="ap-g-sub">${pLbl("again")} · 0/2</span>', '<span class="ap-g-sub">2× Recovery Queue</span>')
    js = js.replace('<span class="ap-g-sub">${pLbl("hard")} · 0/2</span>', '<span class="ap-g-sub">Keep in Learning · 2× Rec</span>')
    js = js.replace('<span class="ap-g-sub">${pLbl("good")} · ${goodHint}</span>', '<span class="ap-g-sub">${goodHint}</span>')
    js = js.replace('<span class="ap-g-title">4 · Easy</span>', '<span class="ap-g-title">4 · Best</span>')
    js = js.replace('<span class="ap-g-sub">${pLbl("easy")} · ${easyHint}</span>', '<span class="ap-g-sub">${easyHint}</span>')

    # 3. Clean VerbaVia in-card topbar, Pronounce (sa-IN) pill, Space hint & single-row footer on /tin, /sup, /krt, /taddhita!
    old_front = """    const frontHtml = `
      <div class="gd-card-front">
        <div class="gd-card-cat">${esc(card.category)} · <span class="sa">${esc(card.category_sa)}</span></div>
        <div class="gd-card-head sa">${esc(card.head)}</div>
        <div class="gd-card-iast">${esc(card.iast)}</div>
        <button type="button" class="vs-speak-btn" id="gd-say-front">🔊 Listen</button>
        <div class="flip-hint" style="margin-top:0.85rem">Click card or press Space to reveal</div>
      </div>`;"""

    new_front = """    const modTag = mod.toUpperCase();
    const apDs = window.SastrasvamAP?.getState?.()?.decks?.[mod];
    const cpCnt = apDs?.checkpointCount || 0;
    const recQ = apDs?.recoveryQueue?.[card.id];
    const stCls = recQ && recQ.remaining > 0 ? "vv-pill-rec" : status.cls === "mastered" ? "vv-pill-master" : status.cls === "good1" ? "vv-pill-good1" : status.cls === "learning" ? "vv-pill-learn" : "vv-pill-new";
    const stTxt = recQ && recQ.remaining > 0 ? `2× RECOVERY (${recQ.remaining} left)` : status.text.toUpperCase();
    const topBarHtml = `
      <div class="vv-card-topbar">
        <div class="vv-card-top-left">
          <span class="vv-pill vv-pill-mod">${modTag}</span>
          <span class="vv-pill ${stCls}">${stTxt}</span>
          <span class="vv-pill vv-pill-tag">${esc(card.category)}</span>
        </div>
        <div class="vv-card-top-right">Card ${st.idx + 1}/${list.length} · Cycle ${cpCnt}/10</div>
      </div>`;

    const frontHtml = `${topBarHtml}
      <div class="gd-card-front">
        <div class="gd-card-head sa">${esc(card.head)}</div>
        <div class="gd-card-iast">${esc(card.iast)}</div>
        <button type="button" class="vv-say-btn" id="gd-say-front">Pronounce (sa-IN)</button>
        <div class="flip-hint">Click card or press <kbd class="vv-kbd">Space</kbd> to flip</div>
      </div>`;"""

    if old_front in js:
        js = js.replace(old_front, new_front, 1)
        js = js.replace('    const backHtml = `\n      <div class="gd-card-back">', '    const backHtml = `${topBarHtml}\n      <div class="gd-card-back">', 1)

    old_action = """        <div class="action-bar" style="margin-top:0.75rem">
          <button type="button" class="nav-btn" id="gd-prev-btn">← Prev</button>
          <button type="button" class="nav-btn" id="gd-flip-btn">${st.flipped ? "Show Front" : "Reveal Answer (Space)"}</button>
          <button type="button" class="nav-btn" id="gd-next-btn">Next →</button>
        </div>"""

    new_action = """        <div class="action-bar vv-footer-bar">
          <div class="vv-footer-left">
            <button type="button" class="nav-btn" id="gd-prev-btn">← Prev</button>
            <button type="button" class="nav-btn" id="gd-next-btn">Next →</button>
            <button type="button" class="nav-btn" id="gd-shuffle-btn-2">Shuffle</button>
          </div>
          <div class="vv-footer-shortcuts">Shortcuts: Space Flip · 1–4 Grade · A Audio · ? Guide</div>
        </div>"""

    if old_action in js:
        js = js.replace(old_action, new_action, 1)
        js = js.replace(
            'const shuf = document.getElementById("gd-shuffle-btn");',
            'const shuf2 = document.getElementById("gd-shuffle-btn-2");\n    if (shuf2) shuf2.onclick = () => document.getElementById("gd-shuffle-btn")?.click();\n    const shuf = document.getElementById("gd-shuffle-btn");',
            1,
        )

    # 4. Allow keys 1-4 BEFORE flipping on grammar decks too!
    js = js.replace('} else if (st.flipped && ["1", "2", "3", "4"].includes(e.key)) {', '} else if (!e.repeat && ["1", "2", "3", "4"].includes(e.key)) {')

    p.write_text(js, encoding="utf-8")
    print("grammar_decks.js: upgraded Tiṅ/Sup/Kṛt/Taddhita to VerbaVia clean card, always-outside 4 buttons & instant Space/1-4 keys")


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = read_norm(p)
    sc = '<script src="/sastrasvam_verbavia_ui.js"></script>'
    if sc not in html:
        if '<script src="/sastrasvam_worldclass.js"></script>' in html:
            html = html.replace('<script src="/sastrasvam_worldclass.js"></script>', f'<script src="/sastrasvam_worldclass.js"></script>\n  {sc}', 1)
        else:
            html = html.replace("</body>", f"  {sc}\n</body>", 1)
        p.write_text(html, encoding="utf-8")
        print("index.html: wired /sastrasvam_verbavia_ui.js")
    else:
        print("index.html: /sastrasvam_verbavia_ui.js already wired")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    if not p.exists():
        return
    css = read_norm(p)
    marker = "/* ==================== VerbaVia-Grade Clean UI Overhaul ==================== */"
    if marker in css:
        css = css[: css.index(marker)].rstrip() + "\n\n" + VERBAVIA_UI_CSS.strip() + "\n"
    else:
        css = css.rstrip() + "\n\n" + VERBAVIA_UI_CSS.strip() + "\n"
    p.write_text(css, encoding="utf-8")
    print("styles.css: installed VerbaVia-grade midnight-slate cards, 4 outside color-coded buttons & silky flip transitions")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    asset = '"/sastrasvam_verbavia_ui.js"'
    if asset not in sw:
        if '"/sastrasvam_worldclass.js"' in sw:
            sw = sw.replace('"/sastrasvam_worldclass.js"', f'"/sastrasvam_worldclass.js",\n  {asset}', 1)
        elif '"/sastrasvam_peak.js"' in sw:
            sw = sw.replace('"/sastrasvam_peak.js"', f'"/sastrasvam_peak.js",\n  {asset}', 1)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 54)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        print(f"sw.js: precached /sastrasvam_verbavia_ui.js & ensured cache sastrasvam-v{next_v}")
    p.write_text(sw, encoding="utf-8")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")

    vv_js = root / "sastrasvam_verbavia_ui.js"
    vv_js.write_text(VERBAVIA_UI_JS.strip() + "\n", encoding="utf-8")
    print(f"sastrasvam_verbavia_ui.js: wrote {vv_js.stat().st_size:,} bytes")

    patch_app_js(root)
    patch_avyaya_js(root)
    patch_sastrasvam_peak_js(root)
    patch_vakyatra_suite_js(root)
    patch_anti_procrastination_js(root)
    patch_grammar_decks_js(root)
    patch_index_html(root)
    patch_styles_css(root)
    patch_sw_js(root)

    print("\n=== ŚĀSTRASVAM VERBAVIA-GRADE UI UPGRADE COMPLETE ===")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "VerbaVia-grade clean UI: always-outside 4 grade buttons before flipping, instant Space flip fix, silky transitions & Shuffle"')
    print("  git push")


if __name__ == "__main__":
    main()
