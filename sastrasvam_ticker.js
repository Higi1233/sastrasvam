/* =========================================================================
 * Śāstrasvam — Hovering Vyākaraṇa Sticky-Note Ticker (v1.0)
 * =========================================================================
 * Ambient, news-style auto-scrolling sticky-note bar at the bottom of the
 * screen with 32 beginner-friendly Pāṇinian distinction rules.
 * - Auto-pauses on hover · Click any note for full Rule Card + Examples
 * - Speed toggle (0.6× / 1× / 1.5×) · Pause/Play · Full Sticky-Note Wall
 * - Minimize to a compact bottom-left pill (persisted in localStorage)
 * ========================================================================= */
(function () {
  const PREF_KEY = "sastrasvam_ticker_pref_v1";
  const SPEEDS = [
    { label: "0.6×", dur: "260s" },
    { label: "1×", dur: "165s" },
    { label: "1.5×", dur: "105s" }
  ];

  function loadPref() {
    try {
      const p = JSON.parse(localStorage.getItem(PREF_KEY) || "null");
      if (p) return { minimized: false, paused: false, speedIdx: 1, ...p };
    } catch (_) {}
    return { minimized: false, paused: false, speedIdx: 1 };
  }

  let pref = loadPref();
  let rules = [];

  function savePref() {
    localStorage.setItem(PREF_KEY, JSON.stringify(pref));
  }

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function openRuleDetail(idx) {
    if (!rules.length) return;
    const i = ((idx % rules.length) + rules.length) % rules.length;
    const r = rules[i];
    const bd = document.getElementById("vs-backdrop");
    const titleEl = document.getElementById("vs-modal-title");
    const bodyEl = document.getElementById("vs-modal-body");
    if (!bd || !titleEl || !bodyEl) return;

    titleEl.innerHTML = `📌 Vyākaraṇa Sticky Note (${i + 1} / ${rules.length})`;
    bodyEl.innerHTML = `
      <div style="border-left:4px solid ${esc(r.color)};padding:1rem 1.15rem;background:var(--surface-2);border-radius:12px;margin-bottom:1rem">
        <div style="font-size:0.75rem;font-weight:800;text-transform:uppercase;color:${esc(r.color)};letter-spacing:0.04em;margin-bottom:0.35rem">${esc(r.cat)} Rule</div>
        <h3 style="margin:0 0 0.6rem;font-size:1.18rem;color:var(--text)">${esc(r.title)}</h3>
        <p style="margin:0 0 0.85rem;font-size:0.94rem;line-height:1.65;color:var(--text)">${esc(r.rule)}</p>
        <div style="padding:0.7rem 0.85rem;background:var(--surface);border:1px solid var(--border);border-radius:9px;margin-bottom:0.65rem">
          <div style="font-size:0.72rem;font-weight:700;color:var(--muted);text-transform:uppercase;margin-bottom:0.25rem">Examples</div>
          <div class="sa" style="font-size:1.05rem;color:var(--accent);font-weight:600;line-height:1.6">${esc(r.example)}</div>
        </div>
        <div style="font-size:0.8rem;color:var(--muted)"><strong>Authority:</strong> <span class="sa">${esc(r.sutra)}</span></div>
      </div>
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem">
        <button type="button" class="vs-btn" id="tk-det-wall">📌 View All 32 Sticky Notes</button>
        <div style="display:flex;gap:0.45rem">
          <button type="button" class="vs-btn" id="tk-det-prev">← Prev Rule</button>
          <button type="button" class="ap-cta-btn" id="tk-det-next">Next Rule →</button>
        </div>
      </div>`;
    bd.classList.remove("hidden");

    document.getElementById("tk-det-wall").onclick = () => openStickyWall("All");
    document.getElementById("tk-det-prev").onclick = () => openRuleDetail(i - 1);
    document.getElementById("tk-det-next").onclick = () => openRuleDetail(i + 1);
  }

  function openStickyWall(selectedCat = "All") {
    const bd = document.getElementById("vs-backdrop");
    const titleEl = document.getElementById("vs-modal-title");
    const bodyEl = document.getElementById("vs-modal-body");
    if (!bd || !titleEl || !bodyEl) return;

    const cats = ["All", ...Array.from(new Set(rules.map((r) => r.cat)))];
    const shown = selectedCat === "All" ? rules : rules.filter((r) => r.cat === selectedCat);

    titleEl.innerHTML = `📌 Vyākaraṇa Sticky-Note Wall (${shown.length} Rules)`;
    bodyEl.innerHTML = `
      <p style="margin:0 0 0.75rem;font-size:0.84rem;color:var(--muted)">Beginner-friendly Pāṇinian distinction rules — click any sticky note for full explanation &amp; sūtra reference.</p>
      <div class="ap-tabs">
        ${cats.map((c) => `<button type="button" class="ap-tab-btn ${c === selectedCat ? "active" : ""}" data-tkc="${esc(c)}">${esc(c)}</button>`).join("")}
      </div>
      <div class="tk-wall-grid">
        ${shown.map((r) => {
          const origIdx = rules.indexOf(r);
          return `<div class="tk-sticky-card" style="--chip-col:${esc(r.color)}" data-tki="${origIdx}">
            <div class="tk-chip-cat" style="--chip-col:${esc(r.color)}">${esc(r.cat)}</div>
            <div style="font-size:0.88rem;font-weight:700;color:var(--text);line-height:1.4">${esc(r.short)}</div>
            <div class="sa" style="font-size:0.78rem;color:var(--muted);margin-top:auto">${esc(r.example.split("·")[0].trim())}</div>
          </div>`;
        }).join("")}
      </div>`;
    bd.classList.remove("hidden");

    bodyEl.querySelectorAll("[data-tkc]").forEach((b) => { b.onclick = () => openStickyWall(b.dataset.tkc); });
    bodyEl.querySelectorAll("[data-tki]").forEach((el) => { el.onclick = () => openRuleDetail(Number(el.dataset.tki)); });
  }

  function ensureTickerStyles() {
    if (document.getElementById("tk-inline-styles")) return;
    const st = document.createElement("style");
    st.id = "tk-inline-styles";
    st.textContent = `
body.tk-active { padding-bottom: 62px !important; }
.tk-dock {
  position: fixed !important; left: 0 !important; right: 0 !important; bottom: 0 !important;
  z-index: 900 !important; height: 48px !important;
  background: rgba(18, 20, 28, 0.95) !important; backdrop-filter: blur(10px);
  border-top: 1px solid rgba(224, 169, 82, 0.42) !important;
  display: flex !important; align-items: center !important;
  box-shadow: 0 -8px 28px rgba(0, 0, 0, 0.45);
}
html[data-theme="light"] .tk-dock {
  background: rgba(255, 252, 245, 0.96) !important;
  border-top-color: rgba(49, 59, 114, 0.3) !important;
}
.tk-dock.hidden { display: none !important; }
.tk-badge-left {
  flex-shrink: 0; display: inline-flex; align-items: center; gap: 0.35rem;
  padding: 0 0.85rem; height: 100%; background: var(--accent, #e0a952);
  color: #121316; font-size: 0.76rem; font-weight: 800; letter-spacing: 0.04em;
  text-transform: uppercase; cursor: pointer; border: none;
}
html[data-theme="light"] .tk-badge-left { color: #ffffff; }
.tk-viewport {
  flex: 1; overflow: hidden !important; height: 100%; display: flex; align-items: center; position: relative;
  mask-image: linear-gradient(to right, transparent, #000 18px, #000 calc(100% - 18px), transparent);
  -webkit-mask-image: linear-gradient(to right, transparent, #000 18px, #000 calc(100% - 18px), transparent);
}
.tk-track {
  display: flex !important; flex-wrap: nowrap !important; align-items: center; gap: 0.75rem;
  width: max-content !important; padding-left: 0.5rem;
  animation: tkMarquee var(--tk-dur, 165s) linear infinite !important;
}
.tk-viewport:hover .tk-track, .tk-dock.paused .tk-track { animation-play-state: paused !important; }
@keyframes tkMarquee { 0% { transform: translateX(0); } 100% { transform: translateX(-50%); } }
.tk-chip {
  flex-shrink: 0; display: inline-flex; align-items: center; gap: 0.45rem;
  background: var(--surface-2, #1c1f29); color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38); border-left: 3px solid var(--chip-col, #e0a952);
  border-radius: 8px; padding: 0.28rem 0.72rem; font-size: 0.81rem; cursor: pointer; white-space: nowrap;
}
.tk-chip:hover { transform: translateY(-1px); border-color: var(--chip-col, #e0a952); }
.tk-chip-cat { font-size: 0.68rem; font-weight: 800; text-transform: uppercase; color: var(--chip-col, #e0a952); }
.tk-controls {
  flex-shrink: 0; display: flex; align-items: center; gap: 0.28rem;
  padding: 0 0.55rem; border-left: 1px solid var(--border, #2c2f38); height: 100%;
}
.tk-ctrl-btn {
  background: var(--surface-2, #1c1e24); color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38); border-radius: 7px;
  padding: 0.22rem 0.48rem; font-size: 0.74rem; font-weight: 700; cursor: pointer;
}
.tk-restore-pill {
  position: fixed; left: 0.85rem; bottom: 0.85rem; z-index: 900;
  background: var(--surface, #16181d); color: var(--accent, #e0a952);
  border: 1.5px solid var(--accent, #e0a952); border-radius: 999px;
  padding: 0.36rem 0.8rem; font-size: 0.78rem; font-weight: 700; cursor: pointer;
}
.tk-restore-pill.hidden { display: none !important; }
.tk-wall-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(235px, 1fr)); gap: 0.7rem; }
.tk-sticky-card {
  background: var(--surface-2, #1c1e24); border: 1px solid var(--border, #2c2f38);
  border-top: 3px solid var(--chip-col, #e0a952); border-radius: 11px;
  padding: 0.85rem 0.95rem; cursor: pointer; display: flex; flex-direction: column; gap: 0.35rem;
}
`;
    document.head.appendChild(st);
  }

  function renderDock() {
    ensureTickerStyles();
    if (document.getElementById("tk-dock") || !rules.length) return;

    const chipsHtml = rules
      .map(
        (r, i) =>
          `<button type="button" class="tk-chip" style="--chip-col:${esc(r.color)}" data-tki="${i}" title="Click to read full rule & examples">
            <span class="tk-chip-cat">${esc(r.cat)}</span>
            <span class="sa">${esc(r.short)}</span>
          </button>`
      )
      .join("");

    const dock = document.createElement("div");
    dock.id = "tk-dock";
    dock.className = "tk-dock" + (pref.paused ? " paused" : "") + (pref.minimized ? " hidden" : "");
    dock.style.setProperty("--tk-dur", SPEEDS[pref.speedIdx].dur);
    dock.innerHTML = `
      <button type="button" class="tk-badge-left" id="tk-open-wall" title="Open Sticky-Note Wall">📌 Rules</button>
      <div class="tk-viewport" aria-label="Auto-scrolling Sanskrit Vyākaraṇa rules">
        <div class="tk-track">${chipsHtml}${chipsHtml}</div>
      </div>
      <div class="tk-controls">
        <button type="button" class="tk-ctrl-btn" id="tk-btn-pause" title="Pause / Resume scroll">${pref.paused ? "▶" : "⏸"}</button>
        <button type="button" class="tk-ctrl-btn" id="tk-btn-speed" title="Change scroll speed">${SPEEDS[pref.speedIdx].label}</button>
        <button type="button" class="tk-ctrl-btn" id="tk-btn-min" title="Minimize ticker">▾</button>
      </div>`;
    document.body.appendChild(dock);

    const restore = document.createElement("button");
    restore.type = "button";
    restore.id = "tk-restore-pill";
    restore.className = "tk-restore-pill" + (pref.minimized ? "" : " hidden");
    restore.textContent = "📌 Vyākaraṇa Rules";
    document.body.appendChild(restore);

    document.body.classList.toggle("tk-active", !pref.minimized);

    dock.querySelectorAll("[data-tki]").forEach((btn) => {
      btn.onclick = () => openRuleDetail(Number(btn.dataset.tki));
    });
    document.getElementById("tk-open-wall").onclick = () => openStickyWall("All");

    document.getElementById("tk-btn-pause").onclick = (e) => {
      pref.paused = !pref.paused;
      savePref();
      dock.classList.toggle("paused", pref.paused);
      e.currentTarget.textContent = pref.paused ? "▶" : "⏸";
    };

    document.getElementById("tk-btn-speed").onclick = (e) => {
      pref.speedIdx = (pref.speedIdx + 1) % SPEEDS.length;
      savePref();
      dock.style.setProperty("--tk-dur", SPEEDS[pref.speedIdx].dur);
      e.currentTarget.textContent = SPEEDS[pref.speedIdx].label;
    };

    document.getElementById("tk-btn-min").onclick = () => {
      pref.minimized = true;
      savePref();
      dock.classList.add("hidden");
      restore.classList.remove("hidden");
      document.body.classList.remove("tk-active");
    };

    restore.onclick = () => {
      pref.minimized = false;
      savePref();
      dock.classList.remove("hidden");
      restore.classList.add("hidden");
      document.body.classList.add("tk-active");
    };
  }

  async function init() {
    try {
      const res = await fetch("/data/vyakarana_rules.json");
      if (!res.ok) return;
      rules = await res.json();
      renderDock();
    } catch (_) {}
  }

  window.SastrasvamTicker = { openStickyWall, openRuleDetail };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
