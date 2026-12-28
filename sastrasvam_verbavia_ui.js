/* =========================================================================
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

    // Prevent clicks/text-selection inside expanded Scriptural Usage & Derived Words from flipping fixed card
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
})();
