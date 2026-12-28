/* =========================================================================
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
})();
