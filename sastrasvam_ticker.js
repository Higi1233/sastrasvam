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

  function renderDock() {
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
