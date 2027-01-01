/* =========================================================================
 * Śāstrasvam — Complete Grammar Modules Engine (/tin, /sup, /krt, /taddhita)
 * =========================================================================
 * Full 4-tab mastery workbenches integrated with SM-2 Anti-Procrastination:
 *   1. Flashcards (Flip + Audio + 1x Easy / 2x Good SM-2 Grading + Keys 1–4)
 *   2. Interactive Tables / Matrix (All 10 Lakāras, 20 Sup Stems, 20×7 Kṛt Matrix
 *      + 22 Upasargas, 24 Taddhita Pratyayas — click any cell for audio)
 *   3. Multi-Format MCQ Drill (Flashcard Recall + Paradigm / Derivation Drills)
 *   4. Browse All (Instant Devanāgarī/IAST/English Search -> Jump to Flashcard)
 * ========================================================================= */
(function () {
  const MOD_META = {
    tin: {
      title: "Tiṅ Pratyayas (तिङ्प्रत्ययाः · Verbal Conjugation)",
      sub: "65 mastery flashcards, all 10 Pāṇinian Lakāras across 18 verbs (10 Gaṇas + P/A/U), 18 Tiṅ endings & active drills.",
      tableLabel: "10-Lakāra Tables & Pratyayas",
      short: "Tiṅ",
    },
    sup: {
      title: "Sup Pratyayas (सुप्प्रत्ययाः · Nominal Declension)",
      sub: "65 mastery flashcards, 20 complete vowel/consonant/pronoun declension tables, 21 Sup endings & Kāraka/Upapada drills.",
      tableLabel: "20 Declension Tables & Kārakas",
      short: "Sup",
    },
    krt: {
      title: "Kṛt Pratyayas & 22 Upasargas (कृत्प्रत्ययाः उपसर्गाश्च)",
      sub: "85 flashcards across Present/Past/Future/General + 4 Siddhānta Kaumudī Prakaraṇas, 20×8 Matrix (w/ Future), 35 Pratyayas & 22 Upasargas.",
      tableLabel: "Taxonomy, Matrix & Upasargas",
      short: "Kṛt",
    },
    taddhita: {
      title: "Taddhita Pratyayas (तद्धितप्रत्ययाः · Secondary Derivatives)",
      sub: "85 flashcards across all 12 Siddhānta Kaumudī Prakaraṇas (Apatya, Samūha, Cāturarthika, Svārthika, Samāsānta), 36 Pratyayas & 40 drills.",
      tableLabel: "12 Prakaraṇas & 36 Pratyayas",
      short: "Taddhita",
    },
  };

  let grammarData = null;
  const uiState = {};

  function getModState(mod) {
    if (!uiState[mod]) {
      uiState[mod] = {
        tab: "flashcards",
        cat: "all",
        unmasteredOnly: false,
        idx: 0,
        flipped: false,
        showEx: false,
        search: "",
        // Table sub-states
        tableSub: "main",
        verbIdx: 0,
        lakara: "Laṭ",
        stemIdx: 0,
        // Drill stats
        drillMode: "cards",
        score: 0,
        total: 0,
        streak: 0,
        krtDrillIdx: 0,
        taddhitaIdx: 0,
      };
    }
    return uiState[mod];
  }

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function norm(s) {
    return (s || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/ṁ|ṃ/g, "m")
      .replace(/ḥ/g, "h")
      .replace(/ṛ|ṝ/g, "r")
      .replace(/ḷ/g, "l")
      .replace(/ś|ṣ/g, "s")
      .replace(/ṭ/g, "t")
      .replace(/ḍ/g, "d")
      .replace(/ṇ|ṅ|ñ/g, "n");
  }

  function speak(txt) {
    if (window.SastrasvamSuite && typeof window.SastrasvamSuite.speakSanskrit === "function") {
      window.SastrasvamSuite.speakSanskrit(txt);
    }
  }

  function getFilteredCards(mod) {
    const cards = grammarData?.[mod]?.cards || [];
    const st = getModState(mod);
    return cards.filter((c) => {
      if (st.cat !== "all" && c.category !== st.cat) return false;
      if (st.unmasteredOnly && window.SastrasvamAP?.isCardMastered) {
        const rec = window.SastrasvamAP.getState()?.decks?.[mod]?.srs?.[c.id];
        if (window.SastrasvamAP.isCardMastered(rec)) return false;
      }
      return true;
    });
  }

  function getStatusInfo(mod, cardId) {
    const ap = window.SastrasvamAP;
    if (!ap || !ap.isCardMastered) return { text: "New", cls: "new", mastered: false, streak: 0, prev: null };
    const prev = ap.getState()?.decks?.[mod]?.srs?.[cardId] || null;
    const mastered = ap.isCardMastered(prev);
    const streak = ap.getGoodStreak ? ap.getGoodStreak(prev) : 0;
    if (mastered) return { text: "Mastered", cls: "mastered", mastered: true, streak, prev };
    if (streak === 1) return { text: "Good 1/2", cls: "good1", mastered: false, streak: 1, prev };
    if (prev) return { text: "Learning · 0/2", cls: "learning", mastered: false, streak: 0, prev };
    return { text: "New", cls: "new", mastered: false, streak: 0, prev: null };
  }

  function renderGradeBarHtml(mod, card) {
    const ap = window.SastrasvamAP;
    const info = getStatusInfo(mod, card.id);
    const prev = info.prev;
    const ds = ap?.getState?.()?.decks?.[mod];
    const err = ds?.errorLog?.[card.id];
    const rec = ds?.recoveryQueue?.[card.id];

    const badges = [];
    if (!prev) badges.push(`<span class="ap-badge-mini">New Card</span>`);
    else badges.push(`<span class="ap-badge-mini">SM-2: ${prev.interval}d · EF ${prev.ef.toFixed(2)}</span>`);
    if (info.mastered) badges.push(`<span class="ap-badge-mini grad">✓ Mastered</span>`);
    else if (info.streak === 1) badges.push(`<span class="ap-badge-mini err">Good 1/2</span>`);
    else if (prev) badges.push(`<span class="ap-badge-mini">Mastery 0/2</span>`);
    if (rec && rec.remaining > 0) badges.push(`<span class="ap-badge-mini leech">2× Rec (${2 - rec.remaining}/2)</span>`);
    if (err && err.stage < 2) badges.push(`<span class="ap-badge-mini err">${err.stage === 0 ? "Day+1" : "Day+3"} Error Log</span>`);
    if (err && err.stage === 2) badges.push(`<span class="ap-badge-mini grad">🎓 Graduated</span>`);

    const pLbl = (g) => (ap && ap.previewIntervalLabel ? ap.previewIntervalLabel(prev, g) : (g === "again" ? "2× Rec" : g === "hard" ? "1d" : g === "good" ? "1d" : "4d"));
    const goodHint = info.mastered ? "Review only" : (info.streak >= 1 ? "2/2 ★ Master (+1 CP)" : "2× Good → Checkpoint (1/2)");
    const easyHint = info.mastered ? "Review only" : "1× Best → Checkpoint";

    return `
      <div class="ap-grade-wrap ap-grade-outside" id="gd-grade-${mod}" data-deck="${mod}" data-card-id="${esc(card.id)}">
        <div class="ap-grade-status">
          <span>Grade Active Recall <span style="opacity:.7">(Keys 1–4 · Mastery: 1× Easy or 2× Good)</span></span>
          <span class="ap-status-badges">${badges.join("")}</span>
        </div>
        <div class="ap-grade-grid">
          <button type="button" class="ap-grade-btn g-again" data-gd-g="again">
            <span class="ap-g-title">1 · Again</span>
            <span class="ap-g-sub">2× Recovery Queue</span>
          </button>
          <button type="button" class="ap-grade-btn g-hard" data-gd-g="hard">
            <span class="ap-g-title">2 · Hard</span>
            <span class="ap-g-sub">Keep in Learning · 2× Rec</span>
          </button>
          <button type="button" class="ap-grade-btn g-good" data-gd-g="good">
            <span class="ap-g-title">3 · Good</span>
            <span class="ap-g-sub">${goodHint}</span>
          </button>
          <button type="button" class="ap-grade-btn g-easy" data-gd-g="easy">
            <span class="ap-g-title">4 · Best</span>
            <span class="ap-g-sub">${easyHint}</span>
          </button>
        </div>
      </div>`;
  }

  function gradeGrammarCard(mod, cardId, grade) {
    const ap = window.SastrasvamAP;
    if (ap && typeof ap.gradeCard === "function") {
      const ok = ap.gradeCard(mod, cardId, grade);
      if (window.SastrasvamToast) {
        const rec = ap.getState()?.decks?.[mod]?.srs?.[cardId];
        const meta = ap.getLastGradeMeta ? ap.getLastGradeMeta() : null;
        const sameAction = meta && meta.cardId === cardId && meta.deck === mod;
        if (sameAction && meta.wasAlreadyMastered && (grade === "easy" || grade === "good")) {
          window.SastrasvamToast("Reviewed mastered card · Not counted toward 20-Q Checkpoint", "ok");
        } else if (grade === "easy") {
          const cpTxt = sameAction && meta.countedForCheckpoint ? "+1/10 Checkpoint" : "Mastered";
          window.SastrasvamToast(`Graded EASY · Mastered! (${cpTxt})`, "ok");
        } else if (grade === "good") {
          const isM = ap.isCardMastered && ap.isCardMastered(rec);
          if (isM) {
            const cpTxt = sameAction && meta.countedForCheckpoint ? "+1/10 Checkpoint" : "Already counted";
            window.SastrasvamToast(`Graded GOOD · 2/2 Mastered! (${cpTxt})`, "ok");
          } else {
            window.SastrasvamToast("Graded GOOD · 1/2 toward Mastery (1 more Good or Easy to count)", "ok");
          }
        } else {
          window.SastrasvamToast(`Graded ${grade.toUpperCase()} · Mastery reset to 0/2 · Queued for 2× Recovery`, "warn");
        }
      }
      if (ok !== false) advanceCard(mod, 1);
      else renderActiveModule();
    } else {
      advanceCard(mod, 1);
    }
  }

  function advanceCard(mod, delta = 1) {
    const list = getFilteredCards(mod);
    const st = getModState(mod);
    if (!list.length) { st.idx = 0; st.flipped = false; st.showEx = false; renderActiveModule(); return; }
    st.idx = (st.idx + delta + list.length) % list.length;
    st.flipped = false;
    st.showEx = false;
    renderActiveModule();
  }

  /* -------------------- Tab 1: Flashcards -------------------- */
  function buildFlashcardsTab(mod) {
    const st = getModState(mod);
    const allCards = grammarData?.[mod]?.cards || [];
    const cats = [...new Set(allCards.map((c) => c.category))];
    const list = getFilteredCards(mod);
    if (st.idx >= list.length) st.idx = 0;

    const filterRow = `
      <div class="gd-filter-row">
        <select id="gd-cat-sel" class="avy-select" aria-label="Filter by topic">
          <option value="all" ${st.cat === "all" ? "selected" : ""}>All Topics (${allCards.length} Cards)</option>
          ${cats.map((ct) => `<option value="${esc(ct)}" ${st.cat === ct ? "selected" : ""}>${esc(ct)} (${allCards.filter((x) => x.category === ct).length})</option>`).join("")}
        </select>
        <label class="avy-check"><input type="checkbox" id="gd-unm-chk" ${st.unmasteredOnly ? "checked" : ""} /> Unmastered only</label>
        <button type="button" class="vs-btn" id="gd-shuffle-btn">Shuffle</button>
      </div>`;

    if (!list.length) {
      return `${filterRow}<div class="gd-empty">All cards in this filter are mastered! Uncheck "Unmastered only" or choose another topic.</div>`;
    }

    const card = list[st.idx];
    const status = getStatusInfo(mod, card.id);
    const ex = card.examples?.[0];

    const modTag = mod.toUpperCase();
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
      </div>`;

    const backHtml = `${topBarHtml}
      <div class="gd-card-back">
        <div class="gd-back-top">
          <div>
            <span class="gd-back-head sa">${esc(card.head)}</span>
            <span class="gd-back-iast">${esc(card.iast)}</span>
            <button type="button" class="vs-speak-btn" id="gd-say-back" style="margin:0 0 0 0.4rem">🔊</button>
          </div>
          <span class="gd-back-meta">${esc(card.category)}</span>
        </div>
        <div class="core-line"><span class="sa">${esc(card.artha_sa)}</span> — ${esc(card.artha_en)}</div>
        ${card.panini_note ? `<div class="panini-note">${esc(card.panini_note)}</div>` : ""}
        ${ex ? `
          <div class="reveal-bar" style="margin-top:0.75rem">
            <button type="button" class="reveal-btn ${st.showEx ? "open" : ""}" id="gd-toggle-ex">${st.showEx ? "Hide Scriptural Usage" : "Show Scriptural Usage"}</button>
          </div>
          <div class="section-block ${st.showEx ? "" : "hidden"}" id="gd-sec-ex">
            <div class="section-label">Scriptural Usage</div>
            <div class="example-item">
              <div class="example-quote sa">${ex.quote_html}</div>
              <div class="example-source">${esc(ex.source)}</div>
              <div class="example-trans">${esc(ex.translation)}</div>
            </div>
          </div>` : ""}
      </div>`;

    return `
      ${filterRow}
      <div id="gd-fc-host-${mod}" class="gd-fc-host">
        <div class="progress-row">
          <span>${st.idx + 1} / ${list.length}</span>
          <span class="status-badge ${status.cls}">${status.text}</span>
        </div>
        <div class="flashcard gd-flashcard" id="gd-card-${mod}" data-card-id="${esc(card.id)}" tabindex="0" role="button" aria-label="Flip ${mod} flashcard">
          ${st.flipped ? backHtml : frontHtml}
        </div>
        ${renderGradeBarHtml(mod, card)}
        <div class="action-bar vv-footer-bar">
          <div class="vv-footer-left">
            <button type="button" class="nav-btn" id="gd-prev-btn">← Prev</button>
            <button type="button" class="nav-btn" id="gd-next-btn">Next →</button>
            <button type="button" class="nav-btn" id="gd-shuffle-btn-2">Shuffle</button>
          </div>
          <div class="vv-footer-shortcuts">Shortcuts: Space Flip · 1–4 Grade · A Audio · ? Guide</div>
        </div>
      </div>`;
  }

  /* -------------------- Tab 2: Interactive Tables / Matrix -------------------- */
  function buildTablesTab(mod) {
    const st = getModState(mod);
    const data = grammarData[mod];

    if (mod === "tin") {
      const subTabs = `
        <div class="ap-tabs" style="margin-bottom:0.85rem">
          <button type="button" class="ap-tab-btn ${st.tableSub === "main" ? "active" : ""}" data-tsub="main">10-Lakāra Conjugator (${data.verbs.length} Verbs)</button>
          <button type="button" class="ap-tab-btn ${st.tableSub === "ref" ? "active" : ""}" data-tsub="ref">18 Tiṅ Pratyayas &amp; 10 Lakāras</button>
        </div>`;
      if (st.tableSub === "ref") {
        return subTabs + `
          <div style="font-size:0.84rem;font-weight:700;color:var(--accent);margin-bottom:0.45rem">PARASMAIPADA (परस्मैपदम् · 9 Tiṅ Endings)</div>
          <table class="vs-table" style="margin-bottom:1rem">
            <thead><tr><th>Puruṣa</th><th>एकवचनम्</th><th>द्विवचनम्</th><th>बहुवचनम्</th></tr></thead>
            <tbody>${data.pratyayas.parasmaipada.map((r) => `<tr>${r.map((c) => `<td class="sa">${esc(c)}</td>`).join("")}</tr>`).join("")}</tbody>
          </table>
          <div style="font-size:0.84rem;font-weight:700;color:var(--accent);margin-bottom:0.45rem">ĀTMANEPADA (आत्मनेपदम् · 9 Tiṅ Endings)</div>
          <table class="vs-table" style="margin-bottom:1.1rem">
            <thead><tr><th>Puruṣa</th><th>एकवचनम्</th><th>द्विवचनम्</th><th>बहुवचनम्</th></tr></thead>
            <tbody>${data.pratyayas.atmanepada.map((r) => `<tr>${r.map((c) => `<td class="sa">${esc(c)}</td>`).join("")}</tr>`).join("")}</tbody>
          </table>
          <div style="font-size:0.84rem;font-weight:700;color:var(--accent);margin-bottom:0.45rem">ALL 10 PĀṆINIAN LAKĀRAS (दश लकाराः)</div>
          <table class="vs-table">
            <thead><tr><th>Lakāra</th><th>Pāṇinian Semantics</th><th>Example (भू)</th><th>Gloss</th></tr></thead>
            <tbody>${data.lakaras.map((r) => `<tr><td class="sa"><strong>${esc(r[0])}</strong></td><td>${esc(r[1])}</td><td class="sa pk-form-cell" data-say="${esc(r[2])}">${esc(r[2])}</td><td>${esc(r[3])}</td></tr>`).join("")}</tbody>
          </table>`;
      }
      const v = data.verbs[st.verbIdx] || data.verbs[0];
      const lakKeys = Object.keys(v.forms);
      if (!v.forms[st.lakara]) st.lakara = lakKeys[0];
      const f = v.forms[st.lakara];
      const rows = [["प्रथमपुरुषः (3rd)", f[0], f[1], f[2]], ["मध्यमपुरुषः (2nd)", f[3], f[4], f[5]], ["उत्तमपुरुषः (1st)", f[6], f[7], f[8]]];
      return subTabs + `
        <div class="pk-selector-row">
          <select id="gd-tin-verb" class="avy-select" style="flex:1;min-width:240px">
            ${data.verbs.map((x, i) => `<option value="${i}" ${i === st.verbIdx ? "selected" : ""}>Gaṇa ${x.gana}${x.pada} · ${esc(x.dhatu)} (${esc(x.iast)}) — ${esc(x.meaning)}</option>`).join("")}
          </select>
        </div>
        <div class="ap-pills" style="margin-bottom:0.85rem">
          ${lakKeys.map((l) => `<button type="button" class="ap-pill ${l === st.lakara ? "alert-warn" : ""}" data-lk="${esc(l)}">${esc(l)}</button>`).join("")}
        </div>
        <p style="font-size:0.8rem;color:var(--muted);margin:0 0 0.65rem">Click any conjugated form to hear its Sanskrit pronunciation.</p>
        <table class="vs-table">
          <thead><tr><th>Puruṣa (पुरुषः)</th><th>एकवचनम् (Sg.)</th><th>द्विवचनम् (Du.)</th><th>बहुवचनम् (Pl.)</th></tr></thead>
          <tbody>
            ${rows.map(([p, s, d, pl]) => `<tr>
              <td><strong>${p}</strong></td>
              <td class="sa pk-form-cell" data-say="${esc(s)}" style="font-size:1.1rem">${esc(s)}</td>
              <td class="sa pk-form-cell" data-say="${esc(d)}" style="font-size:1.1rem">${esc(d)}</td>
              <td class="sa pk-form-cell" data-say="${esc(pl)}" style="font-size:1.1rem">${esc(pl)}</td>
            </tr>`).join("")}
          </tbody>
        </table>`;
    }

    if (mod === "sup") {
      const subTabs = `
        <div class="ap-tabs" style="margin-bottom:0.85rem">
          <button type="button" class="ap-tab-btn ${st.tableSub === "main" ? "active" : ""}" data-tsub="main">Declension Tables (${data.stems.length} Stems)</button>
          <button type="button" class="ap-tab-btn ${st.tableSub === "ref" ? "active" : ""}" data-tsub="ref">21 Sup Pratyayas &amp; Kāraka / Upapada Guide</button>
        </div>`;
      if (st.tableSub === "ref") {
        return subTabs + `
          <table class="vs-table">
            <thead><tr><th>Vibhakti</th><th>Sg.</th><th>Du.</th><th>Pl.</th><th>Kāraka &amp; Upapada Avyaya Triggers</th></tr></thead>
            <tbody>${data.pratyayas.map((r) => `<tr><td class="sa"><strong>${esc(r[0])}</strong></td><td class="sa">${esc(r[1])}</td><td class="sa">${esc(r[2])}</td><td class="sa">${esc(r[3])}</td><td>${esc(r[4])}</td></tr>`).join("")}</tbody>
          </table>`;
      }
      const stem = data.stems[st.stemIdx] || data.stems[0];
      return subTabs + `
        <div class="pk-selector-row">
          <select id="gd-sup-stem" class="avy-select" style="flex:1;min-width:260px">
            ${data.stems.map((x, i) => `<option value="${i}" ${i === st.stemIdx ? "selected" : ""}>${esc(x.label)}</option>`).join("")}
          </select>
        </div>
        <p style="font-size:0.8rem;color:var(--muted);margin:0 0 0.65rem">Click any declined form to hear its Sanskrit pronunciation.</p>
        <table class="vs-table">
          <thead><tr><th>विभक्तिः (Case)</th><th>एकवचनम् (Sg.)</th><th>द्विवचनम् (Du.)</th><th>बहुवचनम् (Pl.)</th></tr></thead>
          <tbody>
            ${stem.rows.map(([v, sg, du, pl]) => `<tr>
              <td class="sa"><strong>${esc(v)}</strong></td>
              <td class="sa pk-form-cell" data-say="${esc(sg)}" style="font-size:1.08rem">${esc(sg)}</td>
              <td class="sa pk-form-cell" data-say="${esc(du)}" style="font-size:1.08rem">${esc(du)}</td>
              <td class="sa pk-form-cell" data-say="${esc(pl)}" style="font-size:1.08rem">${esc(pl)}</td>
            </tr>`).join("")}
          </tbody>
        </table>`;
    }

    if (mod === "krt") {
      const subTabs = `
        <div class="ap-tabs" style="margin-bottom:0.85rem">
          <button type="button" class="ap-tab-btn ${st.tableSub === "main" ? "active" : ""}" data-tsub="main">4-Way &amp; SK Taxonomy</button>
          <button type="button" class="ap-tab-btn ${st.tableSub === "matrix" ? "active" : ""}" data-tsub="matrix">20×8 Matrix (w/ Future)</button>
          <button type="button" class="ap-tab-btn ${st.tableSub === "ref" ? "active" : ""}" data-tsub="ref">35 Kṛt Pratyayas</button>
          <button type="button" class="ap-tab-btn ${st.tableSub === "upa" ? "active" : ""}" data-tsub="upa">22 Upasargas</button>
        </div>`;
      if (st.tableSub === "main") {
        return subTabs + `
          <p style="font-size:0.82rem;color:var(--muted);margin:0 0 0.7rem"><strong>Complete Kṛdanta Architecture (Pāṇini 3.1.91–3.4.117):</strong> Organized both by the <strong>4 Temporal/Functional Types</strong> (Present, Past, Future, General) and the <strong>4 Siddhānta Kaumudī Prakaraṇas</strong> (Kṛtya, Pūrva-kṛdanta, Uṇādi, Uttara-kṛdanta).</p>
          <div style="overflow-x:auto"><table class="vs-table">
            <thead><tr><th>Axis</th><th>Class / Prakaraṇa</th><th>Key Suffixes</th><th>Aṣṭādhyāyī</th><th>Scope &amp; Examples</th></tr></thead>
            <tbody>${(data.taxonomy || []).map((r) => `<tr><td><span class="avy-mini-badge">${esc(r[0])}</span></td><td class="sa"><strong>${esc(r[1])}</strong></td><td class="sa">${esc(r[2])}</td><td>${esc(r[3])}</td><td class="sa">${esc(r[4])}</td></tr>`).join("")}</tbody>
          </table></div>`;
      }
      if (st.tableSub === "upa") {
        return subTabs + `
          <p style="font-size:0.82rem;color:var(--muted);margin:0 0 0.7rem"><strong>उपसर्गेण धात्वर्थो बलादन्यत्र नीयते। प्रहाराहारसंहारविहारपरिहारवत्॥</strong></p>
          <table class="vs-table">
            <thead><tr><th>Upasarga</th><th>Core Semantic Force</th><th>Scriptural Dhātu Transformations</th></tr></thead>
            <tbody>${data.upasargas.map((u) => `<tr><td class="sa pk-form-cell" data-say="${esc(u[0])}"><strong>${esc(u[0])}</strong></td><td>${esc(u[1])}</td><td class="sa">${esc(u[2])}</td></tr>`).join("")}</tbody>
          </table>`;
      }
      if (st.tableSub === "ref") {
        return subTabs + `
          <table class="vs-table">
            <thead><tr><th>Kṛt Pratyaya</th><th>Class &amp; Function</th><th>Pāṇini Sūtra</th><th>Canonical Examples</th></tr></thead>
            <tbody>${data.pratyayas.map((r) => `<tr><td class="sa"><strong>${esc(r[0])}</strong></td><td>${esc(r[1])}</td><td>${esc(r[2])}</td><td class="sa">${esc(r[3])}</td></tr>`).join("")}</tbody>
          </table>`;
      }
      return subTabs + `
        <p style="font-size:0.8rem;color:var(--muted);margin:0 0 0.65rem">Full 20×8 Kṛdanta Matrix covering Past (क्त/क्तवतु), Present (शतृ/शानच्), Future (स्य+शतृ/शानच् · लृटः सद् वा), Kṛtya, and Bhāva/Kartṛ forms. Click any cell to hear it.</p>
        <div style="overflow-x:auto"><table class="vs-table">
          <thead><tr><th>Dhātu</th><th>क्त्वा / ल्यप्</th><th>तुमुन्</th><th>भूत (क्त/क्तवतु)</th><th>वर्तमान (शतृ/शानच्)</th><th>भविष्यत् (-स्यन्)</th><th>कृत्याः</th><th>सामान्य (भाव/कर्तृ)</th></tr></thead>
          <tbody>${data.matrix.map((row) => `<tr>${row.map((c, i) => i === 0 ? `<td class="sa"><strong>${esc(c)}</strong></td>` : `<td class="sa pk-form-cell" data-say="${esc(c)}">${esc(c)}</td>`).join("")}</tr>`).join("")}</tbody>
        </table></div>`;
    }

    // taddhita: 2 sub-tabs (12 Siddhānta Kaumudī Prakaraṇas + 36 Core Pratyayas)
    const tadSubTabs = `
      <div class="ap-tabs" style="margin-bottom:0.85rem">
        <button type="button" class="ap-tab-btn ${st.tableSub === "main" ? "active" : ""}" data-tsub="main">12 Siddhānta Kaumudī Prakaraṇas</button>
        <button type="button" class="ap-tab-btn ${st.tableSub === "ref" ? "active" : ""}" data-tsub="ref">36 Core Taddhita Pratyayas</button>
      </div>`;
    if (st.tableSub === "main") {
      return tadSubTabs + `
        <p style="font-size:0.82rem;color:var(--muted);margin:0 0 0.7rem"><strong>Complete Taddhita Architecture (Pāṇini Adhyāyas 4.1.76–5.4.160):</strong> All 12 canonical Siddhānta Kaumudī divisions — from Apatya &amp; Gotra through Samūha, Cāturarthika, Svārthika, and Samāsānta compound-endings.</p>
        <div style="overflow-x:auto"><table class="vs-table">
          <thead><tr><th>#</th><th>Prakaraṇa</th><th>Key Suffixes</th><th>Aṣṭādhyāyī</th><th>Semantic Scope &amp; Examples</th></tr></thead>
          <tbody>${(data.taxonomy || []).map((r) => `<tr><td><span class="avy-mini-badge">${esc(r[0])}</span></td><td class="sa"><strong>${esc(r[1])}</strong></td><td class="sa">${esc(r[2])}</td><td>${esc(r[3])}</td><td class="sa">${esc(r[4])}</td></tr>`).join("")}</tbody>
        </table></div>`;
    }
    return tadSubTabs + `
      <p style="font-size:0.82rem;color:var(--muted);margin:0 0 0.7rem"><strong>Ādi-Vṛddhi Rule (Pāṇini 7.2.117):</strong> Before ञित्/णित्/कित् Taddhita suffixes (अण्, इञ्, ढक्, ठक्, ष्यञ्, यञ्, फक्), the first vowel takes vṛddhi: अ→आ, इ/ई/ए→ऐ, उ/ऊ/ओ→औ, ऋ→आर्.</p>
      <table class="vs-table">
        <thead><tr><th>Taddhita Pratyaya</th><th>Prakaraṇa, Meaning &amp; Rule</th><th>Scriptural Examples</th></tr></thead>
        <tbody>${data.pratyayas.map((r) => `<tr><td class="sa"><strong>${esc(r[0])}</strong></td><td>${esc(r[1])}</td><td class="sa">${esc(r[2])}</td></tr>`).join("")}</tbody>
      </table>`;
  }

  /* -------------------- Tab 3: Multi-Format MCQ Drill -------------------- */
  function buildDrillTab(mod) {
    const st = getModState(mod);
    const data = grammarData[mod];

    const cardCnt = data.cards?.length || 65;
    const pDrillLbl = mod === "tin" ? "10-Lakāra Conjugation Drill" : mod === "sup" ? "20-Stem Vibhakti Drill" : mod === "krt" ? `Tense & Class Drill (${(data.drills || []).length} Items)` : `Derivation Drill (${(data.drills || []).length} Items)`;
    const modePills = `
      <div class="ap-pills" style="margin-bottom:0.85rem">
        <button type="button" class="ap-pill ${st.drillMode === "cards" ? "alert-warn" : ""}" data-dmode="cards">Card Mastery Drill (${cardCnt} Cards)</button>
        <button type="button" class="ap-pill ${st.drillMode === "paradigm" ? "alert-warn" : ""}" data-dmode="paradigm">${pDrillLbl}</button>
      </div>`;

    let qObj;
    if (st.drillMode === "paradigm" && mod === "tin") {
      const persons = ["3rd Sg.","3rd Du.","3rd Pl.","2nd Sg.","2nd Du.","2nd Pl.","1st Sg.","1st Du.","1st Pl."];
      const v = data.verbs[Math.floor(Math.random() * data.verbs.length)];
      const lakList = Object.keys(v.forms);
      const lk = lakList[Math.floor(Math.random() * lakList.length)];
      const slot = Math.floor(Math.random() * 9);
      const ans = v.forms[lk][slot];
      const pool = [...new Set(v.forms[lk].filter((x) => x !== ans))];
      const opts = [ans, ...pool.sort(() => Math.random() - 0.5).slice(0, 4)].sort(() => Math.random() - 0.5);
      qObj = {
        badge: `Gaṇa ${v.gana}${v.pada} · ${lk} · ${persons[slot]}`,
        main: `${esc(v.dhatu)} <span style="font-size:1rem;opacity:.75">(${esc(v.iast)})</span>`,
        sub: `Select the <strong>${lk} · ${persons[slot]}</strong> form for "${esc(v.meaning)}":`,
        opts: opts.map((o) => { const fIdx = v.forms[lk].indexOf(o); return { ok: o === ans, wrongHint: `You chose <strong class="sa">${esc(o)}</strong>, which is <strong>${lk} · ${persons[fIdx] || "another slot"}</strong> rather than <strong>${lk} · ${persons[slot]}</strong>.`, html: `<span class="sa" style="font-size:1.1rem">${esc(o)}</span>`, say: o }; }),
        exp: `${esc(v.dhatu)} (${lk}, ${persons[slot]}) = <strong class="sa">${esc(ans)}</strong>`,
        sayAns: ans,
      };
    } else if (st.drillMode === "paradigm" && mod === "sup") {
      const stem = data.stems[Math.floor(Math.random() * data.stems.length)];
      const rIdx = Math.floor(Math.random() * 7);
      const cIdx = 1 + Math.floor(Math.random() * 3);
      const numLbl = ["", "एकवचनम् (Sg.)", "द्विवचनम् (Du.)", "बहुवचनम् (Pl.)"][cIdx];
      const ans = stem.rows[rIdx][cIdx];
      const pool = [...new Set(stem.rows.slice(0, 7).flatMap((r) => r.slice(1)).filter((x) => x !== ans && x !== "—"))];
      const opts = [ans, ...pool.sort(() => Math.random() - 0.5).slice(0, 4)].sort(() => Math.random() - 0.5);
      qObj = {
        badge: `${stem.rows[rIdx][0]} · ${numLbl}`,
        main: esc(stem.stem),
        sub: esc(stem.label),
        opts: opts.map((o) => { let slotDesc = "another Vibhakti/Vacana"; for (let ri = 0; ri < 7; ri++) { for (let ci = 1; ci <= 3; ci++) { if (stem.rows[ri][ci] === o) slotDesc = `${stem.rows[ri][0]} · ${["","Sg.","Du.","Pl."][ci]}`; } } return { ok: o === ans, wrongHint: `You chose <strong class="sa">${esc(o)}</strong>, which is <strong>${esc(slotDesc)}</strong> of <span class="sa">${esc(stem.stem)}</span>, not <strong>${esc(stem.rows[rIdx][0])} · ${numLbl}</strong>.`, html: `<span class="sa" style="font-size:1.1rem">${esc(o)}</span>`, say: o }; }),
        exp: `${esc(stem.stem)} (${esc(stem.rows[rIdx][0])}, ${numLbl}) = <strong class="sa">${esc(ans)}</strong>`,
        sayAns: ans,
      };
    } else if (st.drillMode === "paradigm" && mod === "krt") {
      const d = data.drills[st.krtDrillIdx % data.drills.length];
      st.krtDrillIdx += 1;
      qObj = {
        badge: "Kṛdanta Tense & Prakaraṇa Classification",
        main: esc(d.prompt),
        sub: "Identify the exact Pāṇinian Kṛdanta tense/classification:",
        opts: (() => { const s = [...new Set(d.opts)]; const exPool = data.drills.flatMap((x) => x.opts || []); for (const cand of exPool.sort(() => Math.random() - 0.5)) { if (s.length >= 5) break; if (!s.includes(cand)) s.push(cand); } return s.sort(() => Math.random() - 0.5); })().map((o) => ({ ok: o === d.ans, wrongHint: `You chose <strong>${esc(o)}</strong>, which does not match this Kṛdanta suffix/tense.`, html: `<span class="sa">${esc(o)}</span>` })),
        exp: esc(d.exp),
        sayAns: d.prompt.split(" ")[0].trim(),
      };
    } else if (st.drillMode === "paradigm" && mod === "taddhita") {
      const d = data.drills[st.taddhitaIdx % data.drills.length];
      st.taddhitaIdx += 1;
      qObj = {
        badge: "Pāṇinian Taddhita Derivation",
        main: esc(d.prompt),
        sub: "Select the correctly derived Taddhita form:",
        opts: (() => { const s = [...new Set(d.opts)]; const exPool = data.drills.flatMap((x) => x.opts || []); for (const cand of exPool.sort(() => Math.random() - 0.5)) { if (s.length >= 5) break; if (!s.includes(cand)) s.push(cand); } return s.sort(() => Math.random() - 0.5); })().map((o) => ({ ok: o === d.ans, wrongHint: `You chose <strong class="sa">${esc(o)}</strong>, which does not apply the exact Taddhita Vṛddhi/suffix rule here.`, html: `<span class="sa" style="font-size:1.1rem">${esc(o)}</span>`, say: o })),
        exp: esc(d.exp),
        sayAns: d.ans,
      };
    } else {
      const cards = data.cards;
      const target = cards[Math.floor(Math.random() * cards.length)];
      const reverse = Math.random() < 0.45;
      const dists = window.SastrasvamDistinct ? window.SastrasvamDistinct.pickDistinct(cards, target, 4, reverse ? "reverse" : "meaning") : cards.filter((c) => c.id !== target.id && c.artha_sa !== target.artha_sa && c.artha_en !== target.artha_en).sort(() => Math.random() - 0.5).slice(0, 4);
      const choices = [target, ...dists].sort(() => Math.random() - 0.5);
      if (reverse) {
        qObj = {
          badge: `${MOD_META[mod].short} Reverse Recall · ${target.category}`,
          main: `<span style="font-size:1.2rem">${esc(target.artha_sa)}</span>`,
          sub: esc(target.artha_en),
          opts: choices.map((c) => ({ ok: c.id === target.id, wrongHint: `You chose <strong class="sa">${esc(c.head)}</strong> (${esc(c.iast)}), which means <em>"${esc(c.artha_en)}"</em> (${esc(c.panini_note)}).`, html: `<span class="sa" style="font-weight:700">${esc(c.head)}</span> <span style="opacity:.75">(${esc(c.iast)})</span>` })),
          exp: `<strong class="sa">${esc(target.head)}</strong> — ${esc(target.panini_note)}`,
          sayAns: target.head,
        };
      } else {
        qObj = {
          badge: `${MOD_META[mod].short} Rule & Meaning · ${target.category}`,
          main: esc(target.head),
          sub: `${esc(target.iast)} · ${esc(target.panini_note)}`,
          opts: choices.map((c) => ({ ok: c.id === target.id, wrongHint: `That rule belongs to <strong class="sa">${esc(c.head)}</strong> (${esc(c.iast)} · ${esc(c.category)}), not <span class="sa">${esc(target.head)}</span>.`, html: `<span class="sa">${esc(c.artha_sa)}</span> — ${esc(c.artha_en.slice(0, 105))}` })),
          exp: `<strong class="sa">${esc(target.head)}</strong>: ${esc(target.artha_en)} (${esc(target.panini_note)})`,
          sayAns: target.head,
        };
      }
    }

    uiState[mod]._activeQ = qObj;
    return `
      ${modePills}
      <div class="ap-exam-meta">
        <span>${MOD_META[mod].short} Active Drill</span>
        <span>Score: <strong>${st.score} / ${st.total}</strong> · Streak: <strong>${st.streak}</strong></span>
      </div>
      <div class="ap-q-box">
        <div class="ap-q-badge">${esc(qObj.badge)}</div>
        <div class="ap-q-main sa">${qObj.main}</div>
        <div class="ap-q-sub">${qObj.sub}</div>
      </div>
      <div class="ap-opts" id="gd-drill-opts">
        ${qObj.opts.map((o, i) => `<button type="button" class="ap-opt-btn" data-dopt="${i}">${o.html}</button>`).join("")}
      </div>
      <div class="ap-feedback hidden" id="gd-drill-fb"></div>
      <div class="ap-modal-footer">
        <button type="button" class="ap-cta-btn hidden" id="gd-drill-next">Next Question →</button>
      </div>`;
  }

  /* -------------------- Tab 4: Browse All -------------------- */
  function buildBrowseTab(mod) {
    const st = getModState(mod);
    const cards = grammarData?.[mod]?.cards || [];
    const q = norm(st.search).trim();
    const list = cards.filter((c) => {
      if (!q) return true;
      const blob = `${c.head} ${c.iast} ${c.category} ${c.artha_sa} ${c.artha_en} ${c.panini_note}`;
      return norm(blob).includes(q) || blob.includes(st.search.trim());
    });

    return `
      <div class="avy-browse-bar" style="margin-bottom:0.85rem">
        <input type="search" id="gd-browse-search" class="avy-search" value="${esc(st.search)}" placeholder="Search ${MOD_META[mod].short} by Devanāgarī, IAST, Pāṇini sūtra, or English..." />
        <span class="avy-browse-count">${list.length} / ${cards.length} Cards</span>
      </div>
      <div class="avy-browse-grid">
        ${list.map((c) => {
          const info = getStatusInfo(mod, c.id);
          return `
            <div class="avy-browse-item ${info.mastered ? "mastered" : ""}" data-jump-id="${esc(c.id)}">
              <div class="avy-browse-head">
                <span class="avy-browse-word sa">${esc(c.head)}</span>
                <span class="status-badge ${info.cls}" style="font-size:0.68rem">${info.text}</span>
              </div>
              <div class="avy-browse-sa sa">${esc(c.artha_sa)}</div>
              <div class="avy-browse-en">${esc(c.artha_en)}</div>
              <div class="avy-badge-row">
                <span class="avy-mini-badge">${esc(c.category)}</span>
                <span class="avy-mini-badge">${esc(c.panini_note.slice(0, 34))}</span>
              </div>
            </div>`;
        }).join("")}
      </div>`;
  }

  /* -------------------- Master Renderer & Event Wiring -------------------- */
  function renderModule(mod, host) {
    if (!grammarData || !grammarData[mod]) {
      host.innerHTML = `<div class="pk-gram-panel"><p style="color:var(--muted)">Loading ${mod} mastery engine...</p></div>`;
      return;
    }
    const meta = MOD_META[mod];
    const st = getModState(mod);
    const totalCards = grammarData[mod].cards?.length || 0;
    const masteredCnt = window.SastrasvamAP?.getMasteredCount ? window.SastrasvamAP.getMasteredCount(mod) : 0;

    const tabsHtml = `
      <div class="ap-tabs" style="margin-bottom:1rem">
        <button type="button" class="ap-tab-btn ${st.tab === "flashcards" ? "active" : ""}" data-gtab="flashcards">Flashcards (${totalCards})</button>
        <button type="button" class="ap-tab-btn ${st.tab === "tables" ? "active" : ""}" data-gtab="tables">${meta.tableLabel}</button>
        <button type="button" class="ap-tab-btn ${st.tab === "drill" ? "active" : ""}" data-gtab="drill">MCQ Drill</button>
        <button type="button" class="ap-tab-btn ${st.tab === "browse" ? "active" : ""}" data-gtab="browse">Browse All</button>
      </div>`;

    let bodyHtml = "";
    if (st.tab === "flashcards") bodyHtml = buildFlashcardsTab(mod);
    else if (st.tab === "tables") bodyHtml = buildTablesTab(mod);
    else if (st.tab === "drill") bodyHtml = buildDrillTab(mod);
    else bodyHtml = buildBrowseTab(mod);

    host.innerHTML = `
      <div class="pk-gram-panel gd-panel" data-gd-mod="${mod}">
        <div class="pk-gram-head">
          <div>
            <h2 class="pk-gram-title">${meta.title}</h2>
            <p class="pk-gram-sub">${meta.sub}</p>
          </div>
          <div style="display:flex;align-items:center;gap:0.5rem;flex-wrap:wrap">
            <div class="avy-mastery-pill ap-mastery-pill" id="gd-mod-pill" title="Mastery rule (all decks): 1× Easy or 2× Good (Hard/Again resets to 0/2)">
              <span class="ap-mastery-count">${masteredCnt} / ${totalCards} Mastered</span>
              <span class="ap-mastery-rule">1× Easy · 2× Good</span>
            </div>
            <button type="button" class="vs-btn" id="gd-back-dh">← Dhātus</button>
          </div>
        </div>
        ${tabsHtml}
        ${bodyHtml}
      </div>`;

    // Wire common header & tab events
    host.querySelectorAll("[data-gtab]").forEach((b) => {
      b.onclick = () => { st.tab = b.dataset.gtab; renderModule(mod, host); };
    });
    const backBtn = host.querySelector("#gd-back-dh");
    if (backBtn) backBtn.onclick = () => document.querySelector('.nav-tab[data-section="dhatu"]')?.click();
    const modPill = host.querySelector("#gd-mod-pill");
    if (modPill) modPill.onclick = () => window.SastrasvamSuite?.openMasteryInspector?.(mod);

    // Wire Flashcard events
    if (st.tab === "flashcards") {
      const catSel = host.querySelector("#gd-cat-sel");
      if (catSel) catSel.onchange = (e) => { st.cat = e.target.value; st.idx = 0; st.flipped = false; st.showEx = false; renderModule(mod, host); };
      const unmChk = host.querySelector("#gd-unm-chk");
      if (unmChk) unmChk.onchange = (e) => { st.unmasteredOnly = e.target.checked; st.idx = 0; st.flipped = false; st.showEx = false; renderModule(mod, host); };
      const shufBtn = host.querySelector("#gd-shuffle-btn");
      if (shufBtn) shufBtn.onclick = () => {
        const arr = grammarData[mod].cards;
        for (let i = arr.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [arr[i], arr[j]] = [arr[j], arr[i]]; }
        st.idx = 0; st.flipped = false; st.showEx = false;
        renderModule(mod, host);
      };

      const fcEl = host.querySelector(`#gd-card-${mod}`);
      const list = getFilteredCards(mod);
      const curCard = list[st.idx];
      if (fcEl && curCard) {
        fcEl.onclick = () => {
          if (window.getSelection && window.getSelection().toString().trim().length > 0) return;
          st.flipped = !st.flipped;
          renderModule(mod, host);
        };
        const sayF = host.querySelector("#gd-say-front");
        if (sayF) sayF.onclick = (e) => { e.stopPropagation(); speak(curCard.head); };
        const sayB = host.querySelector("#gd-say-back");
        if (sayB) sayB.onclick = (e) => { e.stopPropagation(); speak(curCard.head); };
        const togEx = host.querySelector("#gd-toggle-ex");
        if (togEx) togEx.onclick = (e) => { e.stopPropagation(); st.showEx = !st.showEx; renderModule(mod, host); };

        host.querySelectorAll("[data-gd-g]").forEach((btn) => {
          btn.onclick = (e) => {
            e.stopPropagation();
            gradeGrammarCard(mod, curCard.id, btn.dataset.gdG);
          };
        });
      }
      const prevBtn = host.querySelector("#gd-prev-btn");
      if (prevBtn) prevBtn.onclick = () => advanceCard(mod, -1);
      const nextBtn = host.querySelector("#gd-next-btn");
      if (nextBtn) nextBtn.onclick = () => advanceCard(mod, 1);
      const flipBtn = host.querySelector("#gd-flip-btn");
      if (flipBtn) flipBtn.onclick = () => { st.flipped = !st.flipped; renderModule(mod, host); };

      // Trigger AP lock overlay on this flashcard host if a gate is active!
      if (window.SastrasvamAP?.renderLockOverlays) window.SastrasvamAP.renderLockOverlays();
    }

    // Wire Tables events
    if (st.tab === "tables") {
      host.querySelectorAll("[data-tsub]").forEach((b) => { b.onclick = () => { st.tableSub = b.dataset.tsub; renderModule(mod, host); }; });
      host.querySelectorAll("[data-lk]").forEach((b) => { b.onclick = () => { st.lakara = b.dataset.lk; renderModule(mod, host); }; });
      const vSel = host.querySelector("#gd-tin-verb");
      if (vSel) vSel.onchange = (e) => { st.verbIdx = Number(e.target.value); renderModule(mod, host); };
      const sSel = host.querySelector("#gd-sup-stem");
      if (sSel) sSel.onchange = (e) => { st.stemIdx = Number(e.target.value); renderModule(mod, host); };
      host.querySelectorAll("[data-say]").forEach((c) => { c.onclick = () => speak(c.dataset.say); });
    }

    // Wire MCQ Drill events
    if (st.tab === "drill") {
      host.querySelectorAll("[data-dmode]").forEach((b) => { b.onclick = () => { st.drillMode = b.dataset.dmode; renderModule(mod, host); }; });
      const qObj = st._activeQ;
      let done = false;
      host.querySelectorAll("[data-dopt]").forEach((b) => {
        b.onclick = () => {
          if (done || !qObj) return;
          done = true;
          st.total += 1;
          const idx = Number(b.dataset.dopt);
          const ok = qObj.opts[idx].ok;
          host.querySelectorAll("[data-dopt]").forEach((x, i) => {
            x.disabled = true;
            if (qObj.opts[i].ok) x.classList.add("correct");
          });
          if (ok) { st.score += 1; st.streak += 1; b.classList.add("correct"); }
          else { st.streak = 0; b.classList.add("wrong"); }
          const fb = host.querySelector("#gd-drill-fb");
          if (fb) {
            fb.className = `ap-feedback ${ok ? "ok" : "bad"}`;
            const chosenOpt = qObj.opts[idx];
            if (!ok && window.SastrasvamExplain) {
              fb.innerHTML = window.SastrasvamExplain.explainParadigmWrong(
                chosenOpt?.wrongHint || "That option does not satisfy the Pāṇinian rule requested.",
                qObj.exp
              );
            } else {
              fb.innerHTML = `<strong>${ok ? "✓ Correct!" : "✗ Incorrect."}</strong> ${qObj.exp}`;
            }
            fb.classList.remove("hidden");
          }
          const nx = host.querySelector("#gd-drill-next");
          if (nx) nx.classList.remove("hidden");
          if (qObj.sayAns) speak(qObj.sayAns);
        };
      });
      const nxBtn = host.querySelector("#gd-drill-next");
      if (nxBtn) nxBtn.onclick = () => renderModule(mod, host);
    }

    // Wire Browse events
    if (st.tab === "browse") {
      const inp = host.querySelector("#gd-browse-search");
      if (inp) {
        inp.focus();
        inp.setSelectionRange(inp.value.length, inp.value.length);
        inp.oninput = (e) => { st.search = e.target.value; renderModule(mod, host); };
      }
      host.querySelectorAll("[data-jump-id]").forEach((cardEl) => {
        cardEl.onclick = () => {
          st.cat = "all";
          st.unmasteredOnly = false;
          const list = getFilteredCards(mod);
          const pos = list.findIndex((x) => x.id === cardEl.dataset.jumpId);
          st.idx = pos >= 0 ? pos : 0;
          st.flipped = false;
          st.showEx = false;
          st.tab = "flashcards";
          renderModule(mod, host);
        };
      });
    }

    // Keep top-right mastery pill & HUD synced
    if (window.SastrasvamAP?.syncMasteryDisplays) window.SastrasvamAP.syncMasteryDisplays();
    if (window.SastrasvamAP?.renderHud) window.SastrasvamAP.renderHud();
  }

  function activeGrammarSlug() {
    const slug = window.location.pathname.replace(/^\/|\/$/g, "");
    return MOD_META[slug] ? slug : null;
  }

  function renderActiveModule() {
    const slug = activeGrammarSlug();
    if (!slug) return false;
    const ph = document.getElementById("section-placeholder");
    if (!ph || ph.classList.contains("hidden")) return false;
    const pTitle = document.getElementById("placeholder-title");
    const pDesc = document.getElementById("placeholder-desc");
    const pBack = document.getElementById("btn-back-dhatu");
    if (pTitle) pTitle.style.display = "none";
    if (pDesc) pDesc.style.display = "none";
    if (pBack) pBack.style.display = "none";
    ph.classList.add("pk-gram-host");
    let mount = document.getElementById("pk-gram-mount");
    if (!mount) {
      mount = document.createElement("div");
      mount.id = "pk-gram-mount";
      ph.appendChild(mount);
    }
    renderModule(slug, mount);
    return true;
  }

  function bindGlobalKeys() {
    document.addEventListener("keydown", (e) => {
      const mod = activeGrammarSlug();
      if (!mod) return;
      const st = getModState(mod);
      if (st.tab !== "flashcards") return;
      if (document.activeElement && ["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName)) return;
      const anyModal =
        (document.getElementById("ap-modal-backdrop") && !document.getElementById("ap-modal-backdrop").classList.contains("hidden")) ||
        (document.getElementById("vs-backdrop") && !document.getElementById("vs-backdrop").classList.contains("hidden")) ||
        (document.getElementById("pk-cmd-backdrop") && !document.getElementById("pk-cmd-backdrop").classList.contains("hidden"));
      if (anyModal) return;

      if (e.code === "Space") {
        e.preventDefault();
        st.flipped = !st.flipped;
        renderActiveModule();
      } else if (e.code === "ArrowRight") {
        e.preventDefault();
        advanceCard(mod, 1);
      } else if (e.code === "ArrowLeft") {
        e.preventDefault();
        advanceCard(mod, -1);
      } else if (!e.repeat && ["1", "2", "3", "4"].includes(e.key)) {
        const map = { "1": "again", "2": "hard", "3": "good", "4": "easy" };
        const cardId = document.getElementById(`gd-card-${mod}`)?.dataset?.cardId;
        if (cardId) {
          e.preventDefault();
          e.stopImmediatePropagation();
          gradeGrammarCard(mod, cardId, map[e.key]);
        }
      } else if (e.key.toLowerCase() === "s" && !e.ctrlKey && !e.metaKey) {
        const list = getFilteredCards(mod);
        if (list[st.idx]) speak(list[st.idx].head);
      }
    }, true);
  }

  async function init() {
    bindGlobalKeys();
    try {
      grammarData = window.SastrasvamCache
        ? await window.SastrasvamCache.getGrammar()
        : await fetch("/data/grammar_modules.json").then((r) => (r.ok ? r.json() : null));
    } catch (_) {}

    if (window.SastrasvamAP?.registerGrammarDatasets && grammarData) {
      window.SastrasvamAP.registerGrammarDatasets(grammarData);
    }

    renderActiveModule();
    setTimeout(renderActiveModule, 180);

    document.querySelectorAll(".nav-tab").forEach((tab) => {
      tab.addEventListener("click", () => setTimeout(renderActiveModule, 50));
    });
    window.addEventListener("popstate", () => setTimeout(renderActiveModule, 50));
  }

  window.SastrasvamGrammarDecks = {
    renderActiveModule,
    renderModule,
    getData: () => grammarData,
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
