/* Śāstrasvam — Public Launch UX Layer (Onboarding, Mobile Fold, Share & Footer) */
(function () {
  const WELCOME_KEY = "sastrasvam_welcome_seen_v1";

  function injectMobileToggleAndWelcome() {
    const main = document.querySelector("main");
    if (!main) return;

    if (!document.getElementById("pub-mobile-toggle")) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.id = "pub-mobile-toggle";
      btn.className = "pub-mobile-toggle";
      const startCollapsed = window.innerWidth <= 680;
      if (startCollapsed) document.documentElement.classList.add("pub-mobile-collapsed");
      const syncLabel = () => {
        const collapsed = document.documentElement.classList.contains("pub-mobile-collapsed");
        btn.innerHTML = `<span>☰ Study Tools, Search &amp; Order</span><span>${collapsed ? "Show ▾" : "Hide ▴"}</span>`;
        btn.setAttribute("aria-expanded", String(!collapsed));
      };
      syncLabel();
      btn.onclick = () => {
        document.documentElement.classList.toggle("pub-mobile-collapsed");
        syncLabel();
      };
      main.insertBefore(btn, main.firstChild);
    }

    if (!localStorage.getItem(WELCOME_KEY) && !document.getElementById("pub-welcome")) {
      const banner = document.createElement("div");
      banner.id = "pub-welcome";
      banner.className = "pub-welcome";
      banner.innerHTML = `
        <div class="pub-welcome-text">
          <strong>Welcome to Śāstrasvam (शास्त्रस्वम्)</strong> — Free Pāṇinian Sanskrit mastery with
          <strong>1,138 Dhātus</strong>, <strong>358 Avyayas</strong>, live <strong>Tiṅ / Sup / Kṛt / Taddhita</strong> engines,
          and an <strong>SM-2 Anti-Procrastination System</strong> (10-card 4-heart exams + Day+1/Day+3 Error Log).
          100% private &amp; offline-ready — your progress stays locally in your browser.
        </div>
        <div class="pub-welcome-actions">
          <button type="button" class="ap-cta-btn" id="pub-w-place">🎯 Placement Test</button>
          <button type="button" class="vs-btn" id="pub-w-dismiss">Got it</button>
        </div>`;
      const anchor = document.getElementById("vs-utility-root") || main.firstChild;
      if (anchor && anchor.parentNode === main) main.insertBefore(banner, anchor);
      else main.insertBefore(banner, main.firstChild);

      document.getElementById("pub-w-place").onclick = () => {
        localStorage.setItem(WELCOME_KEY, "1");
        banner.remove();
        if (window.SastrasvamSuite) window.SastrasvamSuite.openPlacementExam();
      };
      document.getElementById("pub-w-dismiss").onclick = () => {
        localStorage.setItem(WELCOME_KEY, "1");
        banner.remove();
      };
    }
  }

  function injectScholarlyFooter() {
    if (document.getElementById("pub-footer")) return;
    const footer = document.createElement("footer");
    footer.id = "pub-footer";
    footer.className = "pub-footer";
    footer.innerHTML = `
      <div class="pub-footer-top">
        <div class="pub-footer-brand">शास्त्रस्वम् · Śāstrasvam — Pāṇinian Sanskrit Mastery Workbench</div>
        <div class="pub-footer-badges">
          <span class="ap-badge-mini grad">100% Free &amp; Offline PWA</span>
          <span class="ap-badge-mini">Zero Tracking · Local Storage</span>
          <button type="button" class="vs-btn" id="pub-btn-share">🔗 Share</button>
          <button type="button" class="vs-btn" id="pub-btn-print">🖨 Print View</button>
        </div>
      </div>
      <div class="pub-footer-sources">
        <strong>Canonical Reference Authorities:</strong> Pāṇini's <em>Aṣṭādhyāyī</em> &amp; <em>Dhātupāṭha</em> ·
        <em>Siddhānta-kaumudī</em> · <em>Amara-kośa</em> · <em>Prasthānatrayī</em> (Upaniṣads, Brahma Sūtra, Bhagavad Gītā) ·
        <em>Itihāsa</em> &amp; <em>Purāṇa</em> traditions. Press <strong>Ctrl+K</strong> (or <strong>/</strong>) anywhere for instant lookup across 1,496+ roots &amp; indeclinables.
      </div>`;
    document.body.appendChild(footer);

    document.getElementById("pub-btn-share").onclick = async () => {
      const shareData = {
        title: "Śāstrasvam — Pāṇinian Sanskrit Mastery",
        text: "Free Pāṇinian Sanskrit workbench: 1,138 Dhātus, 358 Avyayas, Tiṅ/Sup/Kṛt/Taddhita, Śāstra RC & SM-2 Anti-Procrastination.",
        url: window.location.origin + window.location.pathname
      };
      if (navigator.share) {
        try { await navigator.share(shareData); return; } catch (_) {}
      }
      try {
        await navigator.clipboard.writeText(shareData.url);
        if (window.SastrasvamToast) window.SastrasvamToast("Link copied to clipboard!", "ok");
      } catch (_) {}
    };

    document.getElementById("pub-btn-print").onclick = () => window.print();
  }

  function init() {
    injectMobileToggleAndWelcome();
    injectScholarlyFooter();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
