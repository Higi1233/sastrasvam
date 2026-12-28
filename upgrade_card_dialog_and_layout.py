#!/usr/bin/env python3
r"""
Śāstrasvam — Top Usage/Derived Buttons (Below Larger Definition) & Strict In-Card Dialog
========================================================================================
Upgrades the back face of all flashcards across ALL 6 modules (/dhatu, /avyaya, /tin,
/sup, /krt, /taddhita):

  1. Larger, Crisper Definition / Answer Text:
     • Increases `#back-core` / `#avy-back-core` / `.gd-card-back .core-line` to
       `clamp(1.22rem, 2.1vw, 1.42rem)` (`1.06rem` on mobile) with bold clarity.

  2. Usage & Derived Words Buttons Moved to the Top (Right Below Definition):
     • Places `📖 Scriptural Usage (N)` and `✦ Derived Words (N)` right beneath the
       definition and ABOVE the full-width scrolling conjugations so everything fits
       inside the standardized card without scrolling!

  3. Aesthetic, Smoothly-Animated In-Card Modal Dialog (`sastrasvam_card_dialog.js`):
     • Clicking Usage or Derived Words opens a frosted-glass modal dialog covering
       almost the entire card (~96% footprint with smooth spring entrance/exit).
     • STRICT LOCK: ONLY the prominent `✕ Close` button closes the dialog. Clicking
       outside, reading definitions behind it, opening another box, or pressing
       `Space` / `Esc` / `1–4` / `←` / `→` is blocked until you tap `✕ Close`.
     • Includes smooth vertical scrolling inside the dialog, glowing `<u>` root
       highlights, per-verse `🔊` pronunciation, and responsive 2-col → 1-col
       mobile derived-words cards.

  4. Precaches `/sastrasvam_card_dialog.js` and bumps `sw.js` to `sastrasvam-v58`.

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\upgrade_card_dialog_and_layout.py
"""

from __future__ import annotations

import re
from pathlib import Path

CARD_DIALOG_JS = r"""/* =========================================================================
 * Śāstrasvam — Aesthetic In-Card Modal Dialog (Scriptural Usage & Derived Words)
 * =========================================================================
 * Opens Scriptural Usage and Derived Words as a smooth, strict modal dialog
 * covering almost the entire flashcard across ALL 6 modules (/dhatu, /avyaya,
 * /tin, /sup, /krt, /taddhita):
 *   • Covers ~96% of the active card with a frosted obsidian glass backdrop
 *     completely obscuring definitions, conjugations, and other buttons.
 *   • STRICT LOCK: Clicking the explicit "✕ Close" button is the ONLY way
 *     to dismiss it. Clicking outside, pressing Space / Esc / 1–4 / Arrows,
 *     or attempting to open another box is blocked until closed.
 *   • Smooth spring entrance & reverse exit animation, touch-friendly mobile
 *     scrolling, live item count badges, and per-verse Sanskrit pronunciation.
 * ========================================================================= */
(function () {
  let activeDialog = null; // { cardEl, overlay, shield, closing }

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function speakText(txt) {
    const clean = String(txt || "").replace(/<[^>]+>/g, "").trim();
    if (!clean) return;
    if (window.SastrasvamSuite?.speakSanskrit) {
      window.SastrasvamSuite.speakSanskrit(clean);
    } else if ("speechSynthesis" in window) {
      try {
        window.speechSynthesis.cancel();
        const u = new SpeechSynthesisUtterance(clean);
        u.lang = "sa-IN";
        u.rate = 0.86;
        window.speechSynthesis.speak(u);
      } catch (_) {}
    }
  }

  function nudgeCloseButton() {
    if (!activeDialog || !activeDialog.overlay) return;
    const btn = activeDialog.overlay.querySelector(".vv-cdlg-close");
    if (!btn) return;
    btn.classList.remove("vv-cdlg-nudge");
    void btn.offsetWidth;
    btn.classList.add("vv-cdlg-nudge");
  }

  function closeCardDialog() {
    if (!activeDialog || activeDialog.closing) return;
    activeDialog.closing = true;
    const { cardEl, overlay, shield } = activeDialog;
    overlay.classList.add("is-closing");
    if (shield) shield.classList.add("is-closing");
    setTimeout(() => {
      overlay.remove();
      if (shield) shield.remove();
      if (cardEl) cardEl.classList.remove("vv-has-cdlg");
      document.body.classList.remove("vv-cdlg-locked");
      activeDialog = null;
    }, 185);
  }

  function openCardDialog({ cardEl, kind, title, icon, word, count, bodyHtml }) {
    if (!cardEl || activeDialog) return;

    // 1. Full-viewport subtle focus-dimming shield so nothing outside the card can be clicked!
    const shield = document.createElement("div");
    shield.id = "vv-cdlg-page-shield";
    shield.className = "vv-cdlg-page-shield";
    shield.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      nudgeCloseButton();
    });
    document.body.appendChild(shield);

    // 2. Full-card frosted backdrop + aesthetic dialog sheet covering ~96% of the card
    const overlay = document.createElement("div");
    overlay.className = "vv-cdlg-overlay";
    overlay.setAttribute("role", "dialog");
    overlay.setAttribute("aria-modal", "true");
    overlay.setAttribute("aria-label", title);

    const countLabel =
      count > 0
        ? (kind === "examples" ? `${count} citation${count === 1 ? "" : "s"}` : `${count} word${count === 1 ? "" : "s"}`)
        : "";

    overlay.innerHTML = `
      <div class="vv-cdlg-sheet">
        <div class="vv-cdlg-head">
          <div class="vv-cdlg-head-left">
            <span class="vv-cdlg-icon" aria-hidden="true">${icon}</span>
            <span class="vv-cdlg-title">${esc(title)}</span>
            ${word ? `<span class="vv-cdlg-word sa">${esc(word)}</span>` : ""}
            ${countLabel ? `<span class="vv-cdlg-count">${esc(countLabel)}</span>` : ""}
          </div>
          <button type="button" class="vv-cdlg-close" id="vv-cdlg-close" aria-label="Close dialog">✕ Close</button>
        </div>
        <div class="vv-cdlg-body ${kind === "words" ? "is-words" : "is-examples"}">
          ${bodyHtml || `<div class="vv-cdlg-empty">No entries available for this card yet.</div>`}
        </div>
      </div>`;

    // Clicking backdrop frame inside the card does NOT close — only nudges the Close button!
    overlay.addEventListener("click", (e) => {
      e.stopPropagation();
      if (e.target === overlay) {
        nudgeCloseButton();
      }
    });

    const sheet = overlay.querySelector(".vv-cdlg-sheet");
    if (sheet) {
      sheet.addEventListener("click", (e) => e.stopPropagation());
    }

    const closeBtn = overlay.querySelector("#vv-cdlg-close");
    if (closeBtn) {
      closeBtn.addEventListener("click", (e) => {
        e.preventDefault();
        e.stopPropagation();
        closeCardDialog();
      });
    }

    // Wire subtle per-verse audio buttons inside Scriptural Usage dialogs
    if (kind === "examples") {
      overlay.querySelectorAll(".example-item").forEach((item) => {
        const quoteEl = item.querySelector(".example-quote");
        const srcEl = item.querySelector(".example-source");
        if (!quoteEl || item.querySelector(".vv-cdlg-say")) return;
        const sayBtn = document.createElement("button");
        sayBtn.type = "button";
        sayBtn.className = "vv-cdlg-say";
        sayBtn.title = "Pronounce quote";
        sayBtn.textContent = "🔊";
        sayBtn.addEventListener("click", (e) => {
          e.preventDefault();
          e.stopPropagation();
          speakText(quoteEl.textContent);
        });
        if (srcEl) {
          const row = document.createElement("div");
          row.className = "vv-cdlg-src-row";
          srcEl.parentNode.insertBefore(row, srcEl);
          row.appendChild(srcEl);
          row.appendChild(sayBtn);
        } else {
          item.appendChild(sayBtn);
        }
      });
    }

    cardEl.classList.add("vv-has-cdlg");
    document.body.classList.add("vv-cdlg-locked");
    cardEl.appendChild(overlay);
    activeDialog = { cardEl, overlay, shield, closing: false };

    // Focus the Close button cleanly for accessibility without triggering Space flip
    setTimeout(() => closeBtn?.focus({ preventScroll: true }), 40);
  }

  /* Update button labels cleanly with live counts & sleek icons */
  function syncButtonLabels() {
    const exBtn = document.getElementById("btn-toggle-examples");
    const exList = document.getElementById("back-examples");
    if (exBtn && exList) {
      const cnt = exList.querySelectorAll(".example-item").length;
      exBtn.innerHTML = cnt > 0
        ? `📖 Scriptural Usage <span class="vv-rev-cnt">${cnt}</span>`
        : "📖 Scriptural Usage";
      exBtn.classList.remove("open");
    }

    const wBtn = document.getElementById("btn-toggle-words");
    const wList = document.getElementById("back-words");
    if (wBtn && wList) {
      const cnt = wList.querySelectorAll(".word-pill").length;
      wBtn.innerHTML = cnt > 0
        ? `✦ Derived Words <span class="vv-rev-cnt">${cnt}</span>`
        : "✦ Derived Words";
      wBtn.classList.remove("open");
    }

    const avyBtn = document.getElementById("avy-btn-toggle-examples");
    const avyList = document.getElementById("avy-back-examples");
    if (avyBtn && avyList) {
      const cnt = avyList.querySelectorAll(".example-item").length;
      avyBtn.innerHTML = cnt > 0
        ? `📖 Scriptural Usage <span class="vv-rev-cnt">${cnt}</span>`
        : "📖 Scriptural Usage";
      avyBtn.classList.remove("open");
    }

    const gdBtn = document.getElementById("gd-toggle-ex");
    const gdSec = document.getElementById("gd-sec-ex");
    if (gdBtn && gdSec) {
      const cnt = gdSec.querySelectorAll(".example-item").length;
      gdBtn.innerHTML = cnt > 0
        ? `📖 Scriptural Usage <span class="vv-rev-cnt">${cnt}</span>`
        : "📖 Scriptural Usage";
      gdBtn.classList.remove("open");
    }
  }

  /* Ensure .reveal-bar always stays RIGHT ABOVE #vv-conj-box on #card-back */
  function enforceRevealBarAboveConjugations() {
    const backEl = document.getElementById("card-back");
    if (!backEl) return;
    const revBar = backEl.querySelector(".reveal-bar");
    const conjBox = document.getElementById("vv-conj-box");
    if (revBar && conjBox && conjBox.compareDocumentPosition(revBar) & Node.DOCUMENT_POSITION_FOLLOWING) {
      // conjBox is currently before revBar -> move conjBox right after revBar!
      revBar.insertAdjacentElement("afterend", conjBox);
    }
  }

  /* Capture-phase strict modal guard + button interception */
  function bindGlobalInterceptors() {
    // 1. Intercept clicks BEFORE any other script runs
    document.addEventListener("click", (e) => {
      // If a card dialog is currently open: allow ONLY clicks inside .vv-cdlg-sheet (and Close button)
      if (activeDialog) {
        if (e.target.closest(".vv-cdlg-sheet")) return;
        e.preventDefault();
        e.stopImmediatePropagation();
        nudgeCloseButton();
        return;
      }

      // Intercept Dhātu Usage button
      const dExBtn = e.target.closest("#btn-toggle-examples");
      if (dExBtn) {
        e.preventDefault();
        e.stopImmediatePropagation();
        const cardEl = document.getElementById("flashcard");
        const listEl = document.getElementById("back-examples");
        const word = document.getElementById("back-dhatu")?.textContent?.trim() || "";
        const cnt = listEl ? listEl.querySelectorAll(".example-item").length : 0;
        openCardDialog({
          cardEl,
          kind: "examples",
          title: "Scriptural Usage",
          icon: "📖",
          word,
          count: cnt,
          bodyHtml: listEl ? `<div class="examples-list">${listEl.innerHTML}</div>` : "",
        });
        return;
      }

      // Intercept Dhātu Derived Words button
      const dWBtn = e.target.closest("#btn-toggle-words");
      if (dWBtn) {
        e.preventDefault();
        e.stopImmediatePropagation();
        const cardEl = document.getElementById("flashcard");
        const listEl = document.getElementById("back-words");
        const word = document.getElementById("back-dhatu")?.textContent?.trim() || "";
        const cnt = listEl ? listEl.querySelectorAll(".word-pill").length : 0;
        openCardDialog({
          cardEl,
          kind: "words",
          title: "Derived Words",
          icon: "✦",
          word,
          count: cnt,
          bodyHtml: listEl ? `<div class="words-grid">${listEl.innerHTML}</div>` : "",
        });
        return;
      }

      // Intercept Avyaya Usage button
      const aExBtn = e.target.closest("#avy-btn-toggle-examples");
      if (aExBtn) {
        e.preventDefault();
        e.stopImmediatePropagation();
        const cardEl = document.getElementById("avy-card");
        const listEl = document.getElementById("avy-back-examples");
        const word = document.getElementById("avy-back-word")?.textContent?.trim() || "";
        const cnt = listEl ? listEl.querySelectorAll(".example-item").length : 0;
        openCardDialog({
          cardEl,
          kind: "examples",
          title: "Scriptural Usage",
          icon: "📖",
          word,
          count: cnt,
          bodyHtml: listEl ? `<div class="examples-list">${listEl.innerHTML}</div>` : "",
        });
        return;
      }

      // Intercept Grammar Decks (Tiṅ / Sup / Kṛt / Taddhita) Usage button
      const gExBtn = e.target.closest("#gd-toggle-ex");
      if (gExBtn) {
        e.preventDefault();
        e.stopImmediatePropagation();
        const cardEl = gExBtn.closest(".gd-flashcard");
        const secEl = document.getElementById("gd-sec-ex");
        const word = cardEl?.querySelector(".gd-back-head")?.textContent?.trim() || "";
        const items = secEl ? [...secEl.querySelectorAll(".example-item")] : [];
        const html = items.map((el) => el.outerHTML).join("");
        openCardDialog({
          cardEl,
          kind: "examples",
          title: "Scriptural Usage",
          icon: "📖",
          word,
          count: items.length,
          bodyHtml: html ? `<div class="examples-list">${html}</div>` : "",
        });
        return;
      }
    }, true);

    // 2. Strict keyboard lock while card dialog is open (ONLY explicit Close closes it!)
    document.addEventListener("keydown", (e) => {
      if (!activeDialog) return;
      // Allow vertical scrolling keys inside the dialog body
      if (["ArrowUp", "ArrowDown", "PageUp", "PageDown", "Home", "End"].includes(e.key)) {
        const body = activeDialog.overlay.querySelector(".vv-cdlg-body");
        if (body) {
          e.stopImmediatePropagation();
          if (e.key === "ArrowDown") { e.preventDefault(); body.scrollBy({ top: 64, behavior: "smooth" }); }
          else if (e.key === "ArrowUp") { e.preventDefault(); body.scrollBy({ top: -64, behavior: "smooth" }); }
        }
        return;
      }
      // Block EVERY other shortcut (Space, Esc, 1-4, Arrows, A, S, T, ?, /, Ctrl+K)
      e.preventDefault();
      e.stopImmediatePropagation();
      nudgeCloseButton();
    }, true);
  }

  function init() {
    bindGlobalInterceptors();
    syncButtonLabels();
    enforceRevealBarAboveConjugations();
    setTimeout(() => { syncButtonLabels(); enforceRevealBarAboveConjugations(); }, 300);
    setTimeout(() => { syncButtonLabels(); enforceRevealBarAboveConjugations(); }, 900);

    // Watch back-examples, back-words, avy-back-examples, and #card-back to keep counts & button placement synced
    const targets = ["back-examples", "back-words", "avy-back-examples", "card-back", "section-placeholder"];
    targets.forEach((id) => {
      const node = document.getElementById(id);
      if (!node) return;
      new MutationObserver(() => {
        syncButtonLabels();
        enforceRevealBarAboveConjugations();
      }).observe(node, { childList: true, subtree: id === "section-placeholder" });
    });
  }

  window.SastrasvamCardDialog = {
    isOpen: () => !!activeDialog,
    close: closeCardDialog,
    syncButtonLabels,
    enforceRevealBarAboveConjugations,
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();"""
DIALOG_AND_LAYOUT_CSS = r"""/* ==================== Larger Definition, Top Action Buttons & Aesthetic In-Card Modal Dialog ==================== */

/* 1. Make the definition / answer text slightly bigger, crisper & well-proportioned */
#card-back .core-line,
#avy-card-back .avy-core-line,
.gd-card-back .core-line {
  font-size: clamp(1.22rem, 2.1vw, 1.42rem) !important;
  font-weight: 600 !important;
  line-height: 1.42 !important;
  color: var(--text, #f8fafc) !important;
  padding: 0.18rem 0.25rem 0.2rem !important;
  margin: 0 !important;
  text-align: center !important;
}

/* Keep back-header sleek so Definition + Top Buttons + Conjugations fit cleanly inside 416px without scrolling! */
#card-back .back-header,
#avy-card-back .avy-back-header,
.gd-card-back .gd-back-top {
  padding-bottom: 0.22rem !important;
  margin-bottom: 0.08rem !important;
}
#card-back .back-dhatu,
#avy-card-back .avy-back-word,
.gd-card-back .gd-back-head {
  font-size: 1.24rem !important;
}
#card-back .back-meta,
#avy-card-back .avy-back-meta,
.gd-card-back .gd-back-meta {
  font-size: 0.78rem !important;
  opacity: 0.82;
}

/* 2. Usage & Derived Words buttons positioned right below the definition (above conjugations!) */
#card-back .reveal-bar,
#avy-card-back .reveal-bar,
.gd-card-back .reveal-bar {
  margin: 0.12rem 0 0.28rem !important;
  padding: 0 !important;
  display: flex !important;
  justify-content: center !important;
  align-items: center !important;
  flex-wrap: wrap !important;
  gap: 0.55rem !important;
  flex-shrink: 0 !important;
}

#card-back .reveal-btn,
#avy-card-back .reveal-btn,
.gd-card-back .reveal-btn {
  display: inline-flex !important;
  align-items: center !important;
  gap: 0.42rem !important;
  padding: 0.42rem 0.98rem !important;
  border-radius: 999px !important;
  font-size: 0.82rem !important;
  font-weight: 700 !important;
  letter-spacing: 0.01em;
  background: rgba(224, 169, 82, 0.11) !important;
  border: 1px solid rgba(224, 169, 82, 0.42) !important;
  color: #f4c66c !important;
  cursor: pointer !important;
  transition: background 0.16s ease, border-color 0.16s ease, transform 0.14s ease, box-shadow 0.16s ease !important;
}
#card-back .reveal-btn:hover,
#avy-card-back .reveal-btn:hover,
.gd-card-back .reveal-btn:hover {
  background: rgba(224, 169, 82, 0.22) !important;
  border-color: rgba(246, 211, 139, 0.78) !important;
  transform: translateY(-1px) !important;
  box-shadow: 0 6px 18px rgba(224, 169, 82, 0.16) !important;
}
html[data-theme="light"] #card-back .reveal-btn,
html[data-theme="light"] #avy-card-back .reveal-btn,
html[data-theme="light"] .gd-card-back .reveal-btn {
  background: #fef7e6 !important;
  border-color: rgba(180, 120, 30, 0.45) !important;
  color: #92400e !important;
}

.vv-rev-cnt {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 20px;
  height: 19px;
  padding: 0 0.36rem;
  border-radius: 999px;
  font-size: 0.7rem;
  font-weight: 700;
  background: rgba(224, 169, 82, 0.22);
  color: #fde68a;
}
html[data-theme="light"] .vv-rev-cnt {
  background: rgba(180, 120, 30, 0.16);
  color: #78350f;
}

/* Keep legacy inline section blocks permanently hidden (they now open in the sleek in-card dialog!) */
#sec-examples,
#sec-words,
#avy-sec-examples,
#gd-sec-ex {
  display: none !important;
}

/* Slightly compact conjugation viewport on desktop so Header + Bigger Definition + Top Buttons + Conjugations fit with ZERO card scroll! */
.vv-conj-box {
  margin: 0.05rem 0 0 !important;
  padding: 0.5rem 0.75rem 0.55rem !important;
}
.vv-conj-viewport {
  height: 122px !important;
}

/* 3. STRICT AESTHETIC IN-CARD MODAL DIALOG (COVERS ALMOST THE ENTIRE CARD!) */
#flashcard.vv-has-cdlg,
#avy-card.vv-has-cdlg,
.gd-flashcard.vv-has-cdlg {
  z-index: 50 !important;
  cursor: default !important;
}

.vv-cdlg-page-shield {
  position: fixed;
  inset: 0;
  z-index: 45;
  background: rgba(3, 7, 16, 0.48);
  backdrop-filter: blur(2.5px);
  -webkit-backdrop-filter: blur(2.5px);
  animation: vvCdlgFadeIn 0.22s ease-out forwards;
}
.vv-cdlg-page-shield.is-closing {
  animation: vvCdlgFadeOut 0.18s ease-in forwards;
}

.vv-cdlg-overlay {
  position: absolute;
  inset: 0;
  z-index: 60;
  border-radius: inherit;
  padding: 9px;
  box-sizing: border-box;
  background: rgba(5, 9, 18, 0.84);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  display: flex;
  align-items: stretch;
  justify-content: stretch;
  animation: vvCdlgFadeIn 0.22s ease-out forwards;
}
html[data-theme="light"] .vv-cdlg-overlay {
  background: rgba(248, 245, 239, 0.88);
}
.vv-cdlg-overlay.is-closing {
  animation: vvCdlgFadeOut 0.18s ease-in forwards;
}

.vv-cdlg-sheet {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  border-radius: 14px;
  background: linear-gradient(180deg, #141e35 0%, #0d1425 100%);
  border: 1px solid rgba(224, 169, 82, 0.45);
  box-shadow: 0 22px 48px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.08);
  animation: vvCdlgSpringIn 0.26s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  transform-origin: center 35%;
}
html[data-theme="light"] .vv-cdlg-sheet {
  background: linear-gradient(180deg, #ffffff 0%, #fbf7ee 100%);
  border-color: rgba(180, 120, 30, 0.45);
  box-shadow: 0 20px 44px rgba(0, 0, 0, 0.14);
}
.vv-cdlg-overlay.is-closing .vv-cdlg-sheet {
  animation: vvCdlgSpringOut 0.18s cubic-bezier(0.4, 0, 1, 1) forwards;
}

@keyframes vvCdlgFadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}
@keyframes vvCdlgFadeOut {
  from { opacity: 1; }
  to { opacity: 0; }
}
@keyframes vvCdlgSpringIn {
  0% { opacity: 0; transform: translateY(14px) scale(0.955); }
  100% { opacity: 1; transform: translateY(0) scale(1); }
}
@keyframes vvCdlgSpringOut {
  0% { opacity: 1; transform: translateY(0) scale(1); }
  100% { opacity: 0; transform: translateY(10px) scale(0.965); }
}
@keyframes vvCdlgNudge {
  0%, 100% { transform: scale(1); box-shadow: 0 0 0 0 rgba(251, 113, 133, 0); }
  35% { transform: scale(1.08); box-shadow: 0 0 0 6px rgba(251, 113, 133, 0.32); }
  70% { transform: scale(0.98); }
}
.vv-cdlg-nudge {
  animation: vvCdlgNudge 0.32s ease;
}

/* Dialog Sticky Header */
.vv-cdlg-head {
  flex: 0 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.65rem;
  padding: 0.72rem 1rem;
  border-bottom: 1px solid rgba(224, 169, 82, 0.22);
  background: rgba(224, 169, 82, 0.06);
}
.vv-cdlg-head-left {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.48rem;
  min-width: 0;
}
.vv-cdlg-icon {
  font-size: 1rem;
}
.vv-cdlg-title {
  font-size: 0.94rem;
  font-weight: 700;
  color: var(--accent, #f6d38b);
  letter-spacing: 0.01em;
}
html[data-theme="light"] .vv-cdlg-title { color: #92400e; }
.vv-cdlg-word {
  padding: 0.12rem 0.52rem;
  border-radius: 999px;
  font-size: 0.85rem;
  font-weight: 700;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(148, 163, 184, 0.28);
  color: var(--text, #f8fafc);
}
html[data-theme="light"] .vv-cdlg-word {
  background: rgba(120, 113, 108, 0.1);
  color: #1c1917;
}
.vv-cdlg-count {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.72rem;
  color: var(--vv-muted, #94a3b8);
}

/* Prominent Sole Close Button */
.vv-cdlg-close {
  flex: 0 0 auto;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.25rem;
  min-height: 36px;
  padding: 0.38rem 0.95rem;
  border-radius: 999px;
  font-size: 0.82rem;
  font-weight: 700;
  cursor: pointer;
  background: rgba(244, 63, 94, 0.16);
  border: 1px solid rgba(251, 113, 133, 0.55);
  color: #fda4af;
  transition: background 0.16s, border-color 0.16s, transform 0.14s, box-shadow 0.16s;
}
.vv-cdlg-close:hover {
  background: rgba(244, 63, 94, 0.28);
  border-color: rgba(251, 113, 133, 0.88);
  transform: translateY(-1px);
  box-shadow: 0 6px 16px rgba(244, 63, 94, 0.22);
}
html[data-theme="light"] .vv-cdlg-close {
  background: #fff1f2;
  border-color: #fb7185;
  color: #be123c;
}

/* Dialog Scrollable Content */
.vv-cdlg-body {
  flex: 1 1 auto;
  min-height: 0;
  overflow-y: auto;
  overflow-x: hidden;
  -webkit-overflow-scrolling: touch;
  overscroll-behavior: contain;
  padding: 0.85rem 1rem 1rem;
  text-align: left;
  scrollbar-width: thin;
  scrollbar-color: rgba(224, 169, 82, 0.42) transparent;
}
.vv-cdlg-body::-webkit-scrollbar { width: 6px; }
.vv-cdlg-body::-webkit-scrollbar-thumb {
  background: rgba(224, 169, 82, 0.42);
  border-radius: 999px;
}

/* Polished Quote Cards inside Dialog */
.vv-cdlg-body .examples-list {
  display: flex;
  flex-direction: column;
  gap: 0.72rem;
}
.vv-cdlg-body .example-item {
  background: rgba(255, 255, 255, 0.032);
  border: 1px solid rgba(148, 163, 184, 0.18);
  border-left: 3px solid var(--accent, #e0a952);
  border-radius: 12px;
  padding: 0.75rem 0.9rem;
}
html[data-theme="light"] .vv-cdlg-body .example-item {
  background: #ffffff;
  border-color: rgba(120, 113, 108, 0.2);
  border-left-color: #b45309;
}
.vv-cdlg-body .example-quote {
  font-family: "Noto Serif Devanagari", serif;
  font-size: 1.08rem;
  line-height: 1.65;
  color: var(--text, #f8fafc);
  margin-bottom: 0.4rem;
}
.vv-cdlg-body .example-quote u {
  color: #f6d38b;
  text-decoration-color: rgba(246, 211, 139, 0.65);
  text-underline-offset: 4px;
  font-weight: 700;
}
html[data-theme="light"] .vv-cdlg-body .example-quote u {
  color: #9a5b0c;
  text-decoration-color: rgba(154, 91, 12, 0.55);
}
.vv-cdlg-src-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
  margin-bottom: 0.3rem;
}
.vv-cdlg-body .example-source {
  font-size: 0.75rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
  letter-spacing: 0.01em;
}
html[data-theme="light"] .vv-cdlg-body .example-source { color: #9a5b0c; }
.vv-cdlg-say {
  flex: 0 0 auto;
  background: rgba(224, 169, 82, 0.12);
  border: 1px solid rgba(224, 169, 82, 0.34);
  border-radius: 999px;
  padding: 0.18rem 0.52rem;
  font-size: 0.74rem;
  cursor: pointer;
  color: var(--text, #f8fafc);
  transition: background 0.14s, transform 0.12s;
}
.vv-cdlg-say:hover {
  background: rgba(224, 169, 82, 0.25);
  transform: scale(1.06);
}
.vv-cdlg-body .example-trans,
.vv-cdlg-body .example-translation {
  font-size: 0.85rem;
  line-height: 1.55;
  color: var(--vv-muted, #cbd5e1);
}

/* Polished Derived Words Grid inside Dialog */
.vv-cdlg-body .words-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.6rem;
}
.vv-cdlg-body .word-pill {
  background: rgba(255, 255, 255, 0.032);
  border: 1px solid rgba(148, 163, 184, 0.18);
  border-radius: 12px;
  padding: 0.65rem 0.8rem;
  display: flex;
  flex-direction: column;
  gap: 0.24rem;
  line-height: 1.48;
}
html[data-theme="light"] .vv-cdlg-body .word-pill {
  background: #ffffff;
  border-color: rgba(120, 113, 108, 0.2);
}
.vv-cdlg-body .word-pill strong {
  font-family: "Noto Serif Devanagari", serif;
  font-size: 1.06rem;
  color: var(--accent, #f6d38b);
}
html[data-theme="light"] .vv-cdlg-body .word-pill strong { color: #9a5b0c; }
.vv-cdlg-body .word-pill span {
  font-size: 0.82rem;
  color: var(--vv-muted, #cbd5e1);
}
.vv-cdlg-empty {
  text-align: center;
  padding: 2rem 1rem;
  color: var(--vv-muted, #94a3b8);
  font-size: 0.88rem;
}

/* Mobile Refinements for Larger Definition, Top Buttons & In-Card Dialog */
@media (max-width: 768px) {
  #card-back .core-line,
  #avy-card-back .avy-core-line,
  .gd-card-back .core-line {
    font-size: 1.06rem !important;
    line-height: 1.38 !important;
  }
  #card-back .reveal-btn,
  #avy-card-back .reveal-btn,
  .gd-card-back .reveal-btn {
    padding: 0.36rem 0.72rem !important;
    font-size: 0.76rem !important;
  }
  .vv-conj-viewport {
    height: 102px !important;
  }
  .vv-cdlg-overlay {
    padding: 6px;
  }
  .vv-cdlg-sheet {
    border-radius: 12px;
  }
  .vv-cdlg-head {
    padding: 0.58rem 0.75rem;
  }
  .vv-cdlg-title {
    font-size: 0.84rem;
  }
  .vv-cdlg-close {
    min-height: 38px;
    padding: 0.36rem 0.82rem;
    font-size: 0.8rem;
  }
  .vv-cdlg-body {
    padding: 0.68rem 0.75rem 0.85rem;
  }
  .vv-cdlg-body .example-quote {
    font-size: 0.98rem;
  }
  .vv-cdlg-body .words-grid {
    grid-template-columns: 1fr;
    gap: 0.5rem;
  }
}"""


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "styles.css").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\upgrade_card_dialog_and_layout.py")


def patch_conjugation_scroll_order(root: Path) -> None:
    p = root / "sastrasvam_conjugation_scroll.js"
    if not p.exists():
        return
    js = read_norm(p)

    # Insert #vv-conj-box AFTER .reveal-bar (so Usage & Derived Words sit right below Definition!)
    old_ins = """      const revBar = backEl.querySelector(".reveal-bar");
      if (revBar) backEl.insertBefore(box, revBar);
      else backEl.appendChild(box);"""
    new_ins = """      const revBar = backEl.querySelector(".reveal-bar");
      if (revBar) revBar.insertAdjacentElement("afterend", box);
      else backEl.appendChild(box);"""
    if old_ins in js:
        js = js.replace(old_ins, new_ins, 1)
        p.write_text(js, encoding="utf-8")
        print("sastrasvam_conjugation_scroll.js: positioned live conjugations below Usage & Derived Words buttons")
    else:
        print("sastrasvam_conjugation_scroll.js: conjugation placement already updated")


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = read_norm(p)
    sc = '<script src="/sastrasvam_card_dialog.js"></script>'
    if sc not in html:
        if '<script src="/sastrasvam_conjugation_scroll.js"></script>' in html:
            html = html.replace(
                '<script src="/sastrasvam_conjugation_scroll.js"></script>',
                f'<script src="/sastrasvam_conjugation_scroll.js"></script>\n  {sc}',
                1,
            )
        else:
            html = html.replace("</body>", f"  {sc}\n</body>", 1)
        p.write_text(html, encoding="utf-8")
        print("index.html: wired /sastrasvam_card_dialog.js")
    else:
        print("index.html: /sastrasvam_card_dialog.js already wired")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    css = read_norm(p)
    marker = "/* ==================== Larger Definition, Top Action Buttons & Aesthetic In-Card Modal Dialog ==================== */"
    if marker in css:
        css = css[: css.index(marker)].rstrip() + "\n\n" + DIALOG_AND_LAYOUT_CSS.strip() + "\n"
    else:
        css = css.rstrip() + "\n\n" + DIALOG_AND_LAYOUT_CSS.strip() + "\n"
    p.write_text(css, encoding="utf-8")
    print("styles.css: enlarged definition text, moved buttons right below definition & styled strict in-card modal dialog")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    asset = '"/sastrasvam_card_dialog.js"'
    if asset not in sw:
        if '"/sastrasvam_conjugation_scroll.js"' in sw:
            sw = sw.replace('"/sastrasvam_conjugation_scroll.js"', f'"/sastrasvam_conjugation_scroll.js",\n  {asset}', 1)
        elif '"/sastrasvam_peak.js"' in sw:
            sw = sw.replace('"/sastrasvam_peak.js"', f'"/sastrasvam_peak.js",\n  {asset}', 1)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 58)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        print(f"sw.js: precached /sastrasvam_card_dialog.js & ensured cache sastrasvam-v{next_v}")
    p.write_text(sw, encoding="utf-8")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")

    d_js = root / "sastrasvam_card_dialog.js"
    d_js.write_text(CARD_DIALOG_JS.strip() + "\n", encoding="utf-8")
    print(f"sastrasvam_card_dialog.js: wrote {d_js.stat().st_size:,} bytes")

    patch_conjugation_scroll_order(root)
    patch_index_html(root)
    patch_styles_css(root)
    patch_sw_js(root)

    print("\n=== TOP USAGE/DERIVED BUTTONS & STRICT IN-CARD DIALOG COMPLETE ===")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "Enlarge definition text, place Usage & Derived Words buttons right below it, and open as strict animated in-card modal dialog"')
    print("  git push")


if __name__ == "__main__":
    main()
