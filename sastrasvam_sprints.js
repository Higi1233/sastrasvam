/* =========================================================================
 * Śāstrasvam — Phase 5B: Weakspot Pattern Sprints (/sprints)
 * =========================================================================
 * Turns your live Error Log, Leeches, and 1,142+ Dhātus into surgical
 * 5-minute, 10-question micro-drills targeting your exact recurring traps:
 *   1. 🔥 My Error-Log & Leech Blitz (directly from SastrasvamAP state)
 *   2. 🪞 Homonym Root Traps (same spelling, different Gaṇa/Pada!)
 *   3. ⚖ Pada Sūtra Sprint (Parasmaipada 1.3.78 vs Ātmanepada 1.3.12 vs U 1.3.72)
 *   4. ⚡ Seṭ vs. Aniṭ vs. Veṭ Sprint (7.2.35 vs 7.2.10)
 *   5. 🏛 10-Gaṇa Vikaraṇa Sprint (Bhvādi → Curādi rapid recognition)
 *   6. 🎧 Audio-First Listening Sprint (hear form → identify root & meaning)
 * ========================================================================= */
(function () {
  const SPRINT_STORAGE = "sastrasvam_sprints_stats_v1";
  const GANA_NAMES = {
    1: "1 · Bhvādi (शप्)", 2: "2 · Adādi (लुक्)", 3: "3 · Juhotyādi (श्लु)",
    4: "4 · Divādi (श्यन्)", 5: "5 · Svādi (श्नु)", 6: "6 · Tudādi (श)",
    7: "7 · Rudhādi (श्नम्)", 8: "8 · Tanādi (उ)", 9: "9 · Kryādi (श्ना)", 10: "10 · Curādi (णिच्)",
  };

  let dhatus = [];
  let avyayas = [];
  let homonymClusters = [];
  let loaded = false;
  let timerHandle = null;

  const ui = {
    mode: "hub",            // "hub" | "run" | "done"
    sprintId: null,
    sprintTitle: "",
    questions: [],
    idx: 0,
    score: 0,
    streak: 0,
    bestStreak: 0,
    answered: false,
    chosenIdx: null,
    missedIds: [],
    secLeft: 300,
    untimed: false,
  };

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function stripAnubandha(s) {
    return String(s || "")
      .trim()
      .replace(/^(डु|टु|ञि|ओ)/, "")
      .replace(/(ञ्|ङ्|ण्|क्|प्|त्|च्|ष्|इर्|ॢ|ृ|ू|ी|ु|ि|ओ|ए|आ|्)$/, "");
  }

  function speakSa(txt) {
    const clean = String(txt || "").replace(/<[^>]+>/g, "").replace(/[+→·()]/g, " ").trim();
    if (!clean) return;
    if (window.SastrasvamSuite?.speakSanskrit) window.SastrasvamSuite.speakSanskrit(clean);
    else if ("speechSynthesis" in window) {
      try {
        window.speechSynthesis.cancel();
        const u = new SpeechSynthesisUtterance(clean);
        u.lang = "sa-IN";
        u.rate = 0.84;
        window.speechSynthesis.speak(u);
      } catch (_) {}
    }
  }

  function loadStats() {
    try {
      const raw = JSON.parse(localStorage.getItem(SPRINT_STORAGE) || "{}");
      return { completed: raw.completed || 0, bestPct: raw.bestPct || 0, totalCorrect: raw.totalCorrect || 0 };
    } catch (_) {
      return { completed: 0, bestPct: 0, totalCorrect: 0 };
    }
  }

  function saveStats(st) {
    try { localStorage.setItem(SPRINT_STORAGE, JSON.stringify(st)); } catch (_) {}
  }

  async function ensureData() {
    if (loaded) return;
    loaded = true;
    try {
      const [dArr, aArr] = await Promise.all([
        window.SastrasvamCache ? window.SastrasvamCache.getDhatus() : fetch("/data/dhatus.json").then((r) => (r.ok ? r.json() : [])),
        window.SastrasvamCache ? window.SastrasvamCache.getAvyayas() : fetch("/data/avyayas.json").then((r) => (r.ok ? r.json() : [])),
      ]);
      dhatus = Array.isArray(dArr) ? dArr : [];
      avyayas = Array.isArray(aArr) ? aArr : [];

      // Discover real homonym clusters (same bare root across multiple Gaṇas/Padas!)
      const byBare = new Map();
      for (const d of dhatus) {
        const b = stripAnubandha(d.dhatu);
        if (!b || b.length < 1) continue;
        if (!byBare.has(b)) byBare.set(b, []);
        byBare.get(b).push(d);
      }
      homonymClusters = [...byBare.values()].filter((grp) => grp.length >= 2);
    } catch (_) {}
  }

  function getWeakspotRadar() {
    const st = window.SastrasvamAP?.getState?.();
    const dhErrs = Object.values(st?.decks?.dhatu?.errorLog || {}).filter((e) => e.stage < 2);
    const avErrs = Object.values(st?.decks?.avyaya?.errorLog || {}).filter((e) => e.stage < 2);
    const dhRec = Object.keys(st?.decks?.dhatu?.recoveryQueue || {});
    const leeches = [...dhErrs, ...avErrs].filter((e) => e.leech || e.errorCount >= 3);

    const dhWeakIds = [...new Set([...dhErrs.map((e) => e.id), ...dhRec])];
    const dhWeakCards = dhWeakIds.map((id) => dhatus.find((x) => x.id === id)).filter(Boolean);
    const avWeakCards = avErrs.map((e) => avyayas.find((x) => x.id === e.id)).filter(Boolean);

    return {
      activeErrors: dhErrs.length + avErrs.length,
      leechCount: leeches.length,
      recoveryCount: dhRec.length,
      dhWeakCards,
      avWeakCards,
    };
  }

  /* -------------------- 6 Surgical Sprint Question Builders -------------------- */
  function buildSprintQuestions(sprintId) {
    const radar = getWeakspotRadar();
    const qs = [];

    if (sprintId === "errors") {
      // Prioritize actual Error-Log & Leech cards; top up with high-frequency quoted Dhātus if <10
      const quotedPool = dhatus.filter((d) => d.examples && d.examples.length > 0);
      const sourceDh = [...shuffle(radar.dhWeakCards), ...shuffle(quotedPool.filter((d) => !radar.dhWeakCards.includes(d)))].slice(0, 10);
      for (const d of sourceDh) {
        const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(dhatus, d, 4, "dhatu_mcq") : shuffle(dhatus.filter((x) => x.id !== d.id && x.artha_sa !== d.artha_sa && x.artha_en !== d.artha_en)).slice(0, 4);
        const opts = shuffle([d, ...dists]).map((c) => ({
          ok: c.id === d.id,
          card: c,
          html: `<span class="sa">${esc(c.lat_3sg)}</span> — ${esc(c.artha_en)} <span style="opacity:.7">(${c.gana}${c.pada})</span>`,
        }));
        qs.push({
          cardId: d.id,
          kind: "meaning",
          target: d,
          badge: radar.dhWeakCards.includes(d) ? "🔥 Active Error-Log Weakspot" : "🔥 High-Yield Diagnostic",
          main: `<span class="sa">${esc(d.dhatu)}</span>`,
          sub: `Gaṇa ${d.gana}${d.pada} · ${esc(d.it_status)} — Recall its Laṭ 3rd Sg. & meaning:`,
          opts,
          say: d.lat_3sg,
        });
      }
      return qs;
    }

    if (sprintId === "homonyms") {
      const clusters = shuffle(homonymClusters).slice(0, 10);
      for (const grp of clusters) {
        const target = grp[Math.floor(Math.random() * grp.length)];
        const siblings = grp.filter((x) => x.id !== target.id);
        const extras = shuffle(dhatus.filter((x) => x.id !== target.id && !siblings.includes(x))).slice(0, Math.max(0, 4 - siblings.length));
        const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(dhatus, target, 4, "dhatu_mcq", siblings) : [...siblings.slice(0, 4), ...extras].slice(0, 4);
        const opts = shuffle([target, ...dists]).map((c) => ({
          ok: c.id === target.id,
          card: c,
          html: `<span class="sa" style="font-weight:700">${esc(c.lat_3sg)}</span> — ${esc(c.artha_en)} <span style="opacity:.72">(Gaṇa ${c.gana}${c.pada})</span>`,
        }));
        qs.push({
          cardId: target.id,
          kind: "meaning",
          target,
          badge: `🪞 Homonym Trap · ${grp.length} Roots Share This Spelling`,
          main: `<span class="sa">${esc(target.dhatu)}</span> <span style="font-size:1rem;opacity:.75">(Gaṇa ${target.gana}${target.pada})</span>`,
          sub: `Don't confuse it with its homonym sibling(s)! Pick the exact Laṭ & meaning for <strong>Gaṇa ${target.gana}${target.pada}</strong>:`,
          opts,
          say: target.lat_3sg,
        });
      }
      return qs;
    }

    if (sprintId === "pada") {
      const pPool = shuffle(dhatus.filter((d) => d.pada === "P")).slice(0, 4);
      const aPool = shuffle(dhatus.filter((d) => d.pada === "A")).slice(0, 3);
      const uPool = shuffle(dhatus.filter((d) => d.pada === "U")).slice(0, 3);
      const picks = shuffle([...pPool, ...aPool, ...uPool]);
      const pOptsMeta = [
        { k: "P", lbl: "Parasmaipada (P)", sub: "शेषात् कर्तरि परस्मैपदम् · Pāṇ. 1.3.78 (-ति)" },
        { k: "A", lbl: "Ātmanepada (A)", sub: "अनुदात्तङित आत्मनेपदम् · Pāṇ. 1.3.12 (-ते)" },
        { k: "U", lbl: "Ubhayapada (U)", sub: "स्वरितञितः कर्त्रभिप्राये · Pāṇ. 1.3.72 (-ति / -ते)" },
      ];
      for (const d of picks) {
        qs.push({
          cardId: d.id,
          kind: "pada",
          target: d,
          badge: "⚖ Pada & Voice Sūtra Sprint",
          main: `<span class="sa">${esc(d.dhatu)}</span>`,
          sub: `Gaṇa ${d.gana} · Meaning: <span class="sa">${esc(d.artha_sa)}</span> (${esc(d.artha_en)}) — Identify its Pāṇinian Pada:`,
          opts: pOptsMeta.map((o) => ({
            ok: o.k === d.pada,
            padaVal: o.k,
            html: `<strong>${o.lbl}</strong><span style="display:block;font-size:0.74rem;opacity:.76;margin-top:0.1rem">${o.sub}</span>`,
          })),
          say: d.lat_3sg,
        });
      }
      return qs;
    }

    if (sprintId === "it") {
      const setP = shuffle(dhatus.filter((d) => String(d.it_status || "").toLowerCase().startsWith("se"))).slice(0, 4);
      const anitP = shuffle(dhatus.filter((d) => String(d.it_status || "").toLowerCase().startsWith("ani"))).slice(0, 4);
      const vetP = shuffle(dhatus.filter((d) => String(d.it_status || "").toLowerCase().startsWith("ve"))).slice(0, 2);
      const picks = shuffle([...setP, ...anitP, ...vetP]);
      const itMeta = [
        { k: "seṭ", lbl: "Seṭ (सेट्)", sub: "आर्धधातुकस्येड् वलादेः (7.2.35) · inserts -इ-" },
        { k: "aniṭ", lbl: "Aniṭ (अनिट्)", sub: "एकाच उपदेशेऽनुदात्तात् (7.2.10) · blocks -इ-" },
        { k: "veṭ", lbl: "Veṭ (वेट्)", sub: "Optional -इ- before valādi suffixes" },
      ];
      for (const d of picks) {
        const normIt = String(d.it_status || "").toLowerCase().startsWith("ani") ? "aniṭ" : String(d.it_status || "").toLowerCase().startsWith("ve") ? "veṭ" : "seṭ";
        qs.push({
          cardId: d.id,
          kind: "it",
          target: d,
          badge: "⚡ Seṭ / Aniṭ / Veṭ Sprint",
          main: `<span class="sa">${esc(d.dhatu)}</span> — <span class="sa">${esc(d.lat_3sg)}</span>`,
          sub: `Gaṇa ${d.gana}${d.pada} ("${esc(d.artha_en)}") — Predict its Ārdhadhātuka Iṭ status:`,
          opts: itMeta.map((o) => ({
            ok: o.k === normIt,
            itVal: o.k,
            html: `<strong>${o.lbl}</strong><span style="display:block;font-size:0.74rem;opacity:.76;margin-top:0.1rem">${o.sub}</span>`,
          })),
          say: d.lat_3sg,
        });
      }
      return qs;
    }

    if (sprintId === "gana") {
      const picks = [];
      for (let g = 1; g <= 10; g++) {
        const pool = dhatus.filter((d) => d.gana === g);
        if (pool.length) picks.push(pool[Math.floor(Math.random() * pool.length)]);
      }
      for (const d of shuffle(picks).slice(0, 10)) {
        const otherGanas = shuffle([1, 2, 3, 4, 5, 6, 7, 8, 9, 10].filter((x) => x !== d.gana)).slice(0, 4);
        const opts = shuffle([d.gana, ...otherGanas]).map((g) => ({
          ok: g === d.gana,
          ganaVal: g,
          html: `<strong>${GANA_NAMES[g]}</strong>`,
        }));
        qs.push({
          cardId: d.id,
          kind: "gana_only",
          target: d,
          badge: "🏛 10-Gaṇa Vikaraṇa Sprint",
          main: `<span class="sa">${esc(d.dhatu)}</span> → <span class="sa">${esc(d.lat_3sg)}</span>`,
          sub: `Meaning: "${esc(d.artha_en)}" — Identify which of Pāṇini's 10 Gaṇas produces this Vikaraṇa:`,
          opts,
          say: d.lat_3sg,
        });
      }
      return qs;
    }

    // Audio-First Listening Sprint
    const quoted = shuffle(dhatus.filter((d) => d.examples && d.examples.length > 0)).slice(0, 10);
    for (const d of quoted) {
      const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(dhatus, d, 4, "dhatu_mcq") : shuffle(dhatus.filter((x) => x.id !== d.id && x.lat_3sg !== d.lat_3sg && x.artha_sa !== d.artha_sa)).slice(0, 4);
      const opts = shuffle([d, ...dists]).map((c) => ({
        ok: c.id === d.id,
        card: c,
        html: `<span class="sa" style="font-weight:700">${esc(c.dhatu)}</span> (<span class="sa">${esc(c.lat_3sg)}</span>) — ${esc(c.artha_en)}`,
      }));
      qs.push({
        cardId: d.id,
        kind: "audio",
        target: d,
        badge: "🎧 Audio-First Listening Recall",
        main: `<button type="button" class="sp-big-audio" id="sp-audio-play">🔊 Play Conjugated Form</button>`,
        sub: `Listen carefully (text hidden until answered) and pick the exact Dhātu & meaning you heard:`,
        opts,
        say: d.lat_3sg,
        autoPlay: true,
      });
    }
    return qs;
  }

  function stopTimer() {
    if (timerHandle) {
      clearInterval(timerHandle);
      timerHandle = null;
    }
  }

  function startTimer() {
    stopTimer();
    if (ui.untimed) return;
    timerHandle = setInterval(() => {
      if (ui.mode !== "run") { stopTimer(); return; }
      ui.secLeft = Math.max(0, ui.secLeft - 1);
      const el = document.getElementById("sp-clock");
      if (el) el.textContent = formatSec(ui.secLeft);
      if (ui.secLeft <= 0) {
        stopTimer();
        finishSprint();
      }
    }, 1000);
  }

  function formatSec(s) {
    const m = Math.floor(s / 60);
    const r = s % 60;
    return `${m}:${String(r).padStart(2, "0")}`;
  }

  function startSprint(sprintId, title) {
    ui.sprintId = sprintId;
    ui.sprintTitle = title;
    ui.questions = buildSprintQuestions(sprintId);
    ui.idx = 0;
    ui.score = 0;
    ui.streak = 0;
    ui.bestStreak = 0;
    ui.answered = false;
    ui.chosenIdx = null;
    ui.missedIds = [];
    ui.secLeft = 300;
    ui.mode = "run";
    renderSprintsIfActive();
    startTimer();
    if (ui.questions[0]?.autoPlay) setTimeout(() => speakSa(ui.questions[0].say), 180);
  }

  function finishSprint() {
    stopTimer();
    ui.mode = "done";
    const pct = ui.questions.length ? Math.round((ui.score / ui.questions.length) * 100) : 0;
    const st = loadStats();
    st.completed += 1;
    st.totalCorrect += ui.score;
    if (pct > st.bestPct) st.bestPct = pct;
    saveStats(st);
    if (pct >= 80) window.SastrasvamWC?.celebrateLotus?.();
    renderSprintsIfActive();
  }

  function buildWrongFeedback(q, chosenOpt) {
    const exp = window.SastrasvamExplain;
    const d = q.target;
    if (q.kind === "pada" && exp) {
      return exp.renderDiagnosticBox(
        `You picked <strong>${esc(chosenOpt.padaVal === "P" ? "Parasmaipada (P)" : chosenOpt.padaVal === "A" ? "Ātmanepada (A)" : "Ubhayapada (U)")}</strong>, which does not match <span class="sa">${esc(d.dhatu)}</span>'s Dhātupāṭha voice marker.`,
        `${exp.explainPadaRule(d)} (Laṭ: <strong class="sa">${esc(d.lat_3sg)}</strong>)`
      );
    }
    if (q.kind === "it" && exp) {
      return exp.renderDiagnosticBox(
        `You picked <strong>${esc(chosenOpt.itVal)}</strong>, whereas <span class="sa">${esc(d.dhatu)}</span> is classified as <strong>${esc(d.it_status)}</strong>.`,
        `${exp.explainItRule(d)} ${exp.explainGanaRule(d)}.`
      );
    }
    if (q.kind === "gana_only" && exp) {
      return exp.renderDiagnosticBox(
        `You picked <strong>${esc(GANA_NAMES[chosenOpt.ganaVal])}</strong>, which uses a different Vikaraṇa infix than <span class="sa">${esc(d.lat_3sg)}</span>.`,
        `<strong class="sa">${esc(d.dhatu)}</strong> → <strong class="sa">${esc(d.lat_3sg)}</strong> belongs to ${exp.explainGanaRule(d)}.`
      );
    }
    if (exp) {
      return exp.explainDhatuWrong("meaning", d, chosenOpt?.card || null, "");
    }
    return `Correct: <span class="sa">${esc(d.dhatu)}</span> → <span class="sa">${esc(d.lat_3sg)}</span> — ${esc(d.artha_en)}`;
  }

  function buildHubHtml() {
    const radar = getWeakspotRadar();
    const st = loadStats();

    const cards = [
      { id: "errors", icon: "🔥", title: "My Error-Log & Leech Blitz", badge: `${radar.activeErrors} Active Weakspots`, desc: "Directly drills your active Error-Log entries, Leeches, and 2× Recovery queue (tops up with high-yield roots to 10 Qs)." },
      { id: "homonyms", icon: "🪞", title: "Homonym Root Traps", badge: `${homonymClusters.length} Clusters`, desc: "Same Devanāgarī root, different Gaṇa/Pada (e.g. अस् 2P vs 4P, विद् 2P vs 4A vs 6U, वस् 1P vs 2A). Eliminates cross-root confusion." },
      { id: "pada", icon: "⚖", title: "Pada Sūtra Sprint (P / A / U)", badge: "1.3.12 · 1.3.72 · 1.3.78", desc: "Rapidly identify Parasmaipada, Ātmanepada, or Ubhayapada from Dhātupāṭha markers & meaning." },
      { id: "it", icon: "⚡", title: "Seṭ vs. Aniṭ vs. Veṭ Sprint", badge: "7.2.35 vs 7.2.10", desc: "Master which roots insert connecting -इ- before Future (-इष्यति) & Kṛt suffixes versus Aniṭ roots (-स्यति)." },
      { id: "gana", icon: "🏛", title: "10-Gaṇa Vikaraṇa Sprint", badge: "All 10 Classes", desc: "1 root from every single Pāṇinian Gaṇa (Bhvādi through Curādi) — train instant Vikaraṇa recognition." },
      { id: "audio", icon: "🎧", title: "Audio-First Listening Sprint", badge: "Ear-First Recall", desc: "Hear the Sanskrit conjugated form with text hidden, then identify the root & meaning purely by ear." },
    ];

    return `
      <div class="sp-radar-bar">
        <div class="sp-kpi"><span>Active Errors</span><strong>${radar.activeErrors}</strong></div>
        <div class="sp-kpi"><span>Leeches (≥3×)</span><strong style="color:${radar.leechCount ? "#fda4af" : "#6ee7b7"}">${radar.leechCount}</strong></div>
        <div class="sp-kpi"><span>Homonym Clusters</span><strong>${homonymClusters.length}</strong></div>
        <div class="sp-kpi"><span>Sprints Completed</span><strong>${st.completed}</strong></div>
        <div class="sp-kpi"><span>Personal Best</span><strong style="color:#6ee7b7">${st.bestPct}%</strong></div>
      </div>
      <div class="sp-opts-row">
        <label class="avy-check"><input type="checkbox" id="sp-untimed-chk" ${ui.untimed ? "checked" : ""} /> Untimed practice mode (disable 5:00 countdown)</label>
      </div>
      <div class="sp-grid">
        ${cards.map((c) => `
          <div class="sp-card">
            <div class="sp-card-top">
              <span class="sp-icon">${c.icon}</span>
              <span class="vv-pill vv-pill-mod">${esc(c.badge)}</span>
            </div>
            <h3 class="sp-card-title">${esc(c.title)}</h3>
            <p class="sp-card-desc">${esc(c.desc)}</p>
            <button type="button" class="ap-cta-btn sp-launch" data-sp-start="${esc(c.id)}" data-sp-title="${esc(c.title)}">Start 10-Q Sprint →</button>
          </div>`).join("")}
      </div>`;
  }

  function buildRunHtml() {
    const q = ui.questions[ui.idx];
    if (!q) { finishSprint(); return ""; }
    const pct = Math.round(((ui.idx + (ui.answered ? 1 : 0)) / ui.questions.length) * 100);

    let fbHtml = "";
    if (ui.answered) {
      const chosen = q.opts[ui.chosenIdx];
      if (chosen && chosen.ok) {
        const extra = window.SastrasvamExplain
          ? `${window.SastrasvamExplain.explainGanaRule(q.target)}. ${window.SastrasvamExplain.explainPadaRule(q.target)}`
          : "";
        fbHtml = `<div class="ap-feedback ok"><strong>✓ Exact!</strong> <span class="sa">${esc(q.target.dhatu)}</span> → <strong class="sa">${esc(q.target.lat_3sg)}</strong> (${esc(q.target.artha_en)})<div style="margin-top:0.3rem;font-size:0.8rem;opacity:.9">${extra}</div></div>`;
      } else {
        fbHtml = `<div class="ap-feedback bad">${buildWrongFeedback(q, chosen)}</div>`;
      }
    }

    return `
      <div class="sp-run-head">
        <button type="button" class="rd-sm-btn" id="sp-abort">← All Sprints</button>
        <div class="sp-run-meta">
          <span><strong>${esc(ui.sprintTitle)}</strong></span>
          <span>Q <strong>${ui.idx + 1}/${ui.questions.length}</strong> · Score <strong>${ui.score}</strong> · Streak <strong>${ui.streak}</strong></span>
          ${ui.untimed ? `<span class="vv-pill vv-pill-new">Untimed</span>` : `<span class="vv-pill vv-pill-tag" id="sp-clock">⏱ ${formatSec(ui.secLeft)}</span>`}
        </div>
      </div>
      <div class="rd-cov-track" style="margin-bottom:0.85rem"><div class="rd-cov-fill" style="width:${pct}%"></div></div>
      <div class="ap-q-box">
        <div class="ap-q-badge">${esc(q.badge)}</div>
        <div class="ap-q-main" style="font-size:1.95rem">${q.main}</div>
        <div class="ap-q-sub">${q.sub}</div>
      </div>
      <div class="ap-opts">
        ${q.opts.map((o, i) => {
          let cls = "ap-opt-btn";
          if (ui.answered) {
            if (o.ok) cls += " correct";
            else if (i === ui.chosenIdx) cls += " wrong";
          }
          return `<button type="button" class="${cls}" data-sp-opt="${i}" ${ui.answered ? "disabled" : ""}>${o.html}</button>`;
        }).join("")}
      </div>
      ${fbHtml}
      <div class="ap-modal-footer" style="margin-top:0.75rem">
        ${ui.answered ? `<button type="button" class="ap-cta-btn" id="sp-next">${ui.idx + 1 >= ui.questions.length ? "Finish Sprint →" : "Next Question →"}</button>` : ""}
      </div>`;
  }

  function buildDoneHtml() {
    const tot = ui.questions.length || 1;
    const pct = Math.round((ui.score / tot) * 100);
    const missedCards = [...new Set(ui.missedIds)].map((id) => dhatus.find((x) => x.id === id)).filter(Boolean);

    return `
      <div class="rd-verse-card" style="text-align:center;padding:1.6rem 1.3rem">
        <div style="font-size:2.3rem;margin-bottom:0.4rem">${pct >= 80 ? "🏆" : pct >= 60 ? "🎯" : "💪"}</div>
        <h3 style="margin:0 0 0.35rem;font-size:1.35rem;color:var(--accent,#f6d38b)">${esc(ui.sprintTitle)} Complete!</h3>
        <div style="font-size:1.05rem;margin-bottom:0.85rem">
          Score: <strong>${ui.score} / ${tot} (${pct}%)</strong> · Best Streak: <strong>${ui.bestStreak}</strong>
        </div>
        ${missedCards.length ? `
          <div style="margin:0.9rem auto;max-width:560px;text-align:left">
            <div class="rd-dec-lbl" style="margin-bottom:0.45rem">Missed Roots in This Sprint (${missedCards.length})</div>
            ${missedCards.map((d) => `
              <div class="rd-root-card">
                <div class="rd-root-main">
                  <span class="rd-root-sa sa">${esc(d.dhatu)}</span>
                  <span class="rd-root-meta">${d.gana}${d.pada} · ${esc(d.it_status)} · <span class="sa">${esc(d.lat_3sg)}</span></span>
                  <div class="rd-root-gloss">${esc(d.artha_en)}</div>
                </div>
                <button type="button" class="rd-act-btn" data-sp-jump="${esc(d.id)}">Open Card →</button>
              </div>`).join("")}
          </div>
          <div style="margin:0.85rem 0">
            <button type="button" class="ap-cta-btn danger" id="sp-queue-missed">+ Send All ${missedCards.length} Missed to 2× Recovery</button>
          </div>` : `<div style="color:#6ee7b7;font-weight:700;margin-bottom:1rem">Flawless 100% Sprint — Zero Weakspots!</div>`}
        <div style="display:flex;justify-content:center;gap:0.6rem;flex-wrap:wrap;margin-top:0.6rem">
          <button type="button" class="ap-cta-btn" id="sp-retry">↻ Run Same Sprint Again</button>
          <button type="button" class="rd-sm-btn" id="sp-back-hub">← Back to Sprint Hub</button>
        </div>
      </div>`;
  }

  function isSprintsRoute() {
    const p = (window.location.pathname || "/").replace(/\/+$/, "") || "/";
    return p === "/sprints";
  }

  async function renderSprintsIfActive() {
    if (!isSprintsRoute()) { stopTimer(); return false; }
    const ph = document.getElementById("section-placeholder");
    if (!ph) return false;
    ph.classList.remove("hidden");

    await ensureData();

    const bodyHtml =
      ui.mode === "run" ? buildRunHtml() :
      ui.mode === "done" ? buildDoneHtml() :
      buildHubHtml();

    ph.innerHTML = `
      <div class="rd-shell">
        <div class="rd-header">
          <div>
            <h2 class="rd-title">Weakspot Pattern Sprints <span class="sa">(दोषनिवारणाभ्यासः)</span></h2>
            <p class="rd-sub">Targeted 5-minute micro-drills built live from your Error Log, homonym traps, Pada/Iṭ rules, and ear-first listening.</p>
          </div>
        </div>
        <div class="rd-body">${bodyHtml}</div>
      </div>`;

    wireEvents(ph);
    return true;
  }

  function wireEvents(ph) {
    const untChk = ph.querySelector("#sp-untimed-chk");
    if (untChk) untChk.onchange = () => { ui.untimed = !!untChk.checked; };

    ph.querySelectorAll("[data-sp-start]").forEach((b) => {
      b.onclick = () => startSprint(b.dataset.spStart, b.dataset.spTitle);
    });

    const abort = ph.querySelector("#sp-abort");
    if (abort) abort.onclick = () => { stopTimer(); ui.mode = "hub"; renderSprintsIfActive(); };

    const audioPlay = ph.querySelector("#sp-audio-play");
    if (audioPlay && ui.questions[ui.idx]) {
      audioPlay.onclick = () => speakSa(ui.questions[ui.idx].say);
    }

    ph.querySelectorAll("[data-sp-opt]").forEach((btn) => {
      btn.onclick = () => {
        if (ui.answered) return;
        const idx = Number(btn.dataset.spOpt);
        const q = ui.questions[ui.idx];
        ui.answered = true;
        ui.chosenIdx = idx;
        if (q.opts[idx]?.ok) {
          ui.score += 1;
          ui.streak += 1;
          if (ui.streak > ui.bestStreak) ui.bestStreak = ui.streak;
        } else {
          ui.streak = 0;
          ui.missedIds.push(q.cardId);
        }
        speakSa(q.say);
        renderSprintsIfActive();
      };
    });

    const nxt = ph.querySelector("#sp-next");
    if (nxt) {
      nxt.onclick = () => {
        ui.idx += 1;
        ui.answered = false;
        ui.chosenIdx = null;
        if (ui.idx >= ui.questions.length) {
          finishSprint();
        } else {
          renderSprintsIfActive();
          if (ui.questions[ui.idx]?.autoPlay) setTimeout(() => speakSa(ui.questions[ui.idx].say), 180);
        }
      };
    }

    const qMissed = ph.querySelector("#sp-queue-missed");
    if (qMissed) {
      qMissed.onclick = () => {
        const ids = [...new Set(ui.missedIds)];
        let cnt = 0;
        for (const id of ids) {
          if (window.SastrasvamAP?.enqueueToRecovery?.("dhatu", id, "sprint_miss")) cnt++;
        }
        qMissed.textContent = `✓ Sent ${cnt} Root(s) to 2× Recovery`;
        qMissed.disabled = true;
        if (window.SastrasvamToast) window.SastrasvamToast(`Queued ${cnt} weakspot root(s) into Mandatory 2× Recovery!`, "ok");
      };
    }

    ph.querySelectorAll("[data-sp-jump]").forEach((b) => {
      b.onclick = () => {
        if (typeof window.SastrasvamJumpToDhatu === "function") window.SastrasvamJumpToDhatu(b.dataset.spJump);
        else document.querySelector('.nav-tab[data-section="dhatu"]')?.click();
      };
    });

    const retry = ph.querySelector("#sp-retry");
    if (retry) retry.onclick = () => startSprint(ui.sprintId, ui.sprintTitle);

    const backHub = ph.querySelector("#sp-back-hub");
    if (backHub) backHub.onclick = () => { ui.mode = "hub"; renderSprintsIfActive(); };
  }

  function bindNavHooks() {
    document.querySelectorAll(".nav-tab").forEach((tab) => {
      tab.addEventListener("click", () => setTimeout(renderSprintsIfActive, 55));
    });
    window.addEventListener("popstate", () => setTimeout(renderSprintsIfActive, 55));
    document.addEventListener("keydown", (e) => {
      if (!isSprintsRoute() || ui.mode !== "run") return;
      if (e.key === "Enter" && ui.answered) {
        const nb = document.getElementById("sp-next");
        if (nb) { e.preventDefault(); nb.click(); }
      }
    });
  }

  function init() {
    bindNavHooks();
    renderSprintsIfActive();
    setTimeout(renderSprintsIfActive, 220);
  }

  window.SastrasvamSprints = {
    renderSprintsIfActive,
    startSprint,
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
