/* =========================================================================
 * Śāstrasvam — World-Class Polish Engine (Soundscapes, Daily Goal, 14-Day
 * Luminous Heatmap, Golden Lotus Celebrations & `?` Shortcut Overlay)
 * ========================================================================= */
(function () {
  const WC_KEY = "sastrasvam_wc_v1";

  function loadWc() {
    try {
      const raw = JSON.parse(localStorage.getItem(WC_KEY) || "null");
      if (raw && typeof raw === "object") {
        return { soundEnabled: true, dailyGoal: 20, goalCelebratedDate: "", ...raw };
      }
    } catch (_) {}
    return { soundEnabled: true, dailyGoal: 20, goalCelebratedDate: "" };
  }

  let wc = loadWc();

  function saveWc() {
    try { localStorage.setItem(WC_KEY, JSON.stringify(wc)); } catch (_) {}
  }

  /* -------------------- 1. Synthesized Harmonic Sound Effects (Web Audio API) -------------------- */
  let audioCtx = null;

  function getCtx() {
    if (!wc.soundEnabled) return null;
    try {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) return null;
      if (!audioCtx) audioCtx = new Ctx();
      if (audioCtx.state === "suspended") audioCtx.resume().catch(() => {});
      return audioCtx;
    } catch (_) { return null; }
  }

  function playTone(freq, startOffset, dur, gainPeak = 0.06, type = "sine") {
    const ctx = getCtx();
    if (!ctx) return;
    const now = ctx.currentTime + startOffset;
    const osc = ctx.createOscillator();
    const g = ctx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, now);
    g.gain.setValueAtTime(0.0001, now);
    g.gain.exponentialRampToValueAtTime(gainPeak, now + 0.015);
    g.gain.exponentialRampToValueAtTime(0.0001, now + dur);
    osc.connect(g);
    g.connect(ctx.destination);
    osc.start(now);
    osc.stop(now + dur + 0.02);
  }

  const sfx = {
    flip() { playTone(520, 0, 0.07, 0.025, "triangle"); },
    good() { playTone(523.25, 0, 0.14, 0.045, "sine"); playTone(659.25, 0.06, 0.18, 0.045, "sine"); },
    mastered() {
      playTone(523.25, 0, 0.16, 0.05, "sine");
      playTone(659.25, 0.07, 0.18, 0.05, "sine");
      playTone(783.99, 0.14, 0.24, 0.055, "sine");
      playTone(1046.5, 0.21, 0.35, 0.045, "sine");
    },
    miss() { playTone(240, 0, 0.16, 0.04, "triangle"); playTone(196, 0.09, 0.2, 0.035, "triangle"); },
    celebrate() {
      [523.25, 659.25, 783.99, 1046.5, 1318.5].forEach((f, i) => playTone(f, i * 0.08, 0.34, 0.05, "sine"));
    },
  };

  /* -------------------- 2. Golden Lotus Confetti Celebration -------------------- */
  function celebrateLotus(message = "") {
    if (wc.soundEnabled) sfx.celebrate();
    if (message && window.SastrasvamToast) window.SastrasvamToast(message, "ok");
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

    const wrap = document.createElement("div");
    wrap.className = "wc-confetti-layer";
    const colors = ["#f6d38b", "#e0a952", "#6ee7b7", "#93c5fd", "#fde68a"];
    for (let i = 0; i < 34; i++) {
      const p = document.createElement("span");
      p.className = "wc-petal";
      p.style.left = `${10 + Math.random() * 80}%`;
      p.style.background = colors[i % colors.length];
      p.style.animationDelay = `${(Math.random() * 0.45).toFixed(2)}s`;
      p.style.animationDuration = `${(1.2 + Math.random() * 0.9).toFixed(2)}s`;
      p.style.setProperty("--drift", `${Math.round((Math.random() - 0.5) * 160)}px`);
      wrap.appendChild(p);
    }
    document.body.appendChild(wrap);
    setTimeout(() => wrap.remove(), 2500);
  }

  /* -------------------- 3. 14-Day Luminous Study Heatmap & Daily Goal -------------------- */
  function dateKeyOffset(offsetDays) {
    const d = new Date();
    d.setHours(12, 0, 0, 0);
    d.setDate(d.getDate() + offsetDays);
    return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  }

  function getTodayStats() {
    const st = window.SastrasvamAP?.getState?.();
    const t = dateKeyOffset(0);
    const todayTotal = st?.discipline?.dailyLog?.[t] || 0;
    const goal = wc.dailyGoal || 20;
    return { todayTotal, goal, pct: Math.min(100, Math.round((todayTotal / goal) * 100)), reached: todayTotal >= goal };
  }

  function buildHeatmapHtml() {
    const st = window.SastrasvamAP?.getState?.();
    const log = st?.discipline?.dailyLog || {};
    const cells = [];
    let total14 = 0;
    let activeDays = 0;
    for (let i = -13; i <= 0; i++) {
      const k = dateKeyOffset(i);
      const cnt = log[k] || 0;
      total14 += cnt;
      if (cnt > 0) activeDays++;
      const lvl = cnt === 0 ? 0 : cnt < 8 ? 1 : cnt < 20 ? 2 : cnt < 40 ? 3 : 4;
      const dayLbl = k.slice(5);
      cells.push(`<div class="wc-hm-cell lvl-${lvl}" title="${k}: ${cnt} review${cnt === 1 ? "" : "s"}"><span>${dayLbl.slice(3)}</span></div>`);
    }
    const ts = getTodayStats();
    return `
      <div class="wc-heat-box">
        <div class="wc-heat-head">
          <div>
            <strong>14-Day Study Rhythm</strong>
            <span style="color:var(--muted);font-size:0.78rem;margin-left:0.5rem">${total14} reviews · ${activeDays}/14 active days</span>
          </div>
          <div style="font-size:0.78rem;color:${ts.reached ? "#6ee7b7" : "var(--accent)"};font-weight:700">
            🎯 Today: ${ts.todayTotal} / ${ts.goal} ${ts.reached ? "✓ Goal Complete!" : ""}
          </div>
        </div>
        <div class="wc-hm-grid">${cells.join("")}</div>
      </div>`;
  }

  function checkDailyGoalCelebration() {
    const t = dateKeyOffset(0);
    const ts = getTodayStats();
    if (ts.reached && wc.goalCelebratedDate !== t) {
      wc.goalCelebratedDate = t;
      saveWc();
      celebrateLotus(`🪷 Daily Study Goal Reached (${ts.todayTotal}/${ts.goal} reviews today)!`);
    }
  }

  /* -------------------- 4. Keyboard Shortcut & Mastery Rule Cheat-Sheet (`?`) -------------------- */
  function openShortcutOverlay() {
    const bd = document.getElementById("vs-backdrop");
    const tEl = document.getElementById("vs-modal-title");
    const bEl = document.getElementById("vs-modal-body");
    if (!bd || !tEl || !bEl) return;
    tEl.textContent = "⌨ Keyboard Shortcuts & Mastery Criteria";
    bEl.innerHTML = `
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:0.75rem;margin-bottom:1rem">
        <div style="background:var(--surface-2);border:1px solid var(--border);border-radius:12px;padding:0.9rem">
          <div style="font-size:0.76rem;font-weight:700;color:var(--accent);text-transform:uppercase;margin-bottom:0.5rem">Flashcard Controls</div>
          <div class="wc-sc-row"><kbd>Space</kbd><span>Flip / reveal card</span></div>
          <div class="wc-sc-row"><kbd>1</kbd><span>Again (0/2 · 2× Recovery)</span></div>
          <div class="wc-sc-row"><kbd>2</kbd><span>Hard (0/2 · 2× Recovery)</span></div>
          <div class="wc-sc-row"><kbd>3</kbd><span>Good (1/2 → 2/2 Mastered)</span></div>
          <div class="wc-sc-row"><kbd>4</kbd><span>Easy (1× Instant Mastery)</span></div>
          <div class="wc-sc-row"><kbd>←</kbd> / <kbd>→</kbd><span>Previous / Next card</span></div>
        </div>
        <div style="background:var(--surface-2);border:1px solid var(--border);border-radius:12px;padding:0.9rem">
          <div style="font-size:0.76rem;font-weight:700;color:var(--accent);text-transform:uppercase;margin-bottom:0.5rem">Navigation &amp; Audio</div>
          <div class="wc-sc-row"><kbd>Ctrl+K</kbd><span>Global Search (1,800+ entries)</span></div>
          <div class="wc-sc-row"><kbd>S</kbd><span>Pronounce Sanskrit word</span></div>
          <div class="wc-sc-row"><kbd>T</kbd><span>Midnight Gold / Warm Ivory</span></div>
          <div class="wc-sc-row"><kbd>?</kbd><span>Open this guide</span></div>
          <div class="wc-sc-row"><kbd>Esc</kbd><span>Pause / close modal</span></div>
        </div>
      </div>
      <div style="background:rgba(224,169,82,0.08);border:1px solid rgba(224,169,82,0.3);border-radius:12px;padding:0.85rem 1rem;font-size:0.84rem;line-height:1.6;color:var(--text)">
        <strong style="color:var(--accent)">Unified Card Mastery Criteria (All 6 Modules):</strong><br>
        • A card becomes <strong>✓ Mastered</strong> after <strong>1× Easy</strong> or <strong>2× Good</strong>.<br>
        • Rating <strong>Again</strong> or <strong>Hard</strong> resets mastery to <strong>0/2</strong> and queues 2× Recovery + Day+1 Error Log.<br>
        • <strong>Only newly mastered cards</strong> (2nd Good or 1st Easy) count +1/10 toward the 15-question Checkpoint Exam — a 1st Good (1/2) or reviewing an already-mastered card <strong>never</strong> increments it.<br>
        • Every active exam auto-saves after every tap and resumes right where you left off.
      </div>
      <div style="margin-top:0.95rem">${buildHeatmapHtml()}</div>`;
    bd.classList.remove("hidden");
  }

  /* -------------------- 5. Utility Bar Quick Sound Toggle + `?` Key Wiring -------------------- */
  function syncSoundButton() {
    const grp = document.querySelector(".vs-utility-bar .vs-util-group:last-child");
    if (!grp) return;
    let btn = document.getElementById("wc-btn-sfx");
    if (!btn) {
      btn = document.createElement("button");
      btn.type = "button";
      btn.id = "wc-btn-sfx";
      btn.className = "vs-btn";
      const setBtn = document.getElementById("vs-btn-settings");
      if (setBtn && setBtn.parentNode === grp) grp.insertBefore(btn, setBtn);
      else grp.appendChild(btn);
      btn.onclick = () => {
        wc.soundEnabled = !wc.soundEnabled;
        saveWc();
        syncSoundButton();
        if (wc.soundEnabled) sfx.good();
      };
    }
    btn.textContent = wc.soundEnabled ? "🔔 SFX" : "🔕 SFX";
    btn.title = wc.soundEnabled ? "Sound effects ON (click to mute)" : "Sound effects muted (click to enable)";
  }

  function injectHomeHeatmap() {
    const strip = document.querySelector("#section-home .hm-stats-strip");
    if (!strip || document.getElementById("wc-home-heat")) return;
    const el = document.createElement("section");
    el.id = "wc-home-heat";
    el.innerHTML = buildHeatmapHtml();
    strip.insertAdjacentElement("afterend", el);
  }

  window.SastrasvamWC = {
    sfx,
    celebrateLotus,
    buildHeatmapHtml,
    getTodayStats,
    checkDailyGoalCelebration,
    openShortcutOverlay,
    getPrefs: () => wc,
    setDailyGoal(n) { wc.dailyGoal = Number(n) || 20; saveWc(); window.SastrasvamAP?.renderHud?.(); window.SastrasvamHome?.syncHomeIfVisible?.(); },
    setSoundEnabled(flag) { wc.soundEnabled = !!flag; saveWc(); syncSoundButton(); },
  };

  function init() {
    syncSoundButton();
    setTimeout(syncSoundButton, 500);
    setTimeout(injectHomeHeatmap, 450);

    // Observe homepage re-renders to attach 14-day heatmap cleanly
    const homeSec = document.getElementById("section-home");
    if (homeSec) {
      const obs = new MutationObserver(() => injectHomeHeatmap());
      obs.observe(homeSec, { childList: true });
    }

    // Play subtle flip sound on flashcard click
    document.addEventListener("click", (e) => {
      if (e.target.closest("#flashcard, #avy-card, .gd-flashcard, #hm-demo-card")) {
        if (!e.target.closest("button")) sfx.flip();
      }
    });

    // Global `?` shortcut for Cheat-Sheet
    document.addEventListener("keydown", (e) => {
      if (e.key !== "?" || e.ctrlKey || e.metaKey || e.altKey) return;
      if (document.activeElement && ["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName)) return;
      e.preventDefault();
      openShortcutOverlay();
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
