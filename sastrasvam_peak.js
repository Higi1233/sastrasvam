/* =========================================================================
 * Śāstrasvam — Peak Architecture Module (v1.0)
 * ========================================================================= */
(function () {
  if (!window.SastrasvamCache) {
    const c = { dhatu: null, avyaya: null, grammar: null };
    window.SastrasvamCache = {
      getDhatus() { if (!c.dhatu) c.dhatu = fetch("/data/dhatus.json").then((r) => (r.ok ? r.json() : [])).catch(() => []); return c.dhatu; },
      getAvyayas() { if (!c.avyaya) c.avyaya = fetch("/data/avyayas.json").then((r) => (r.ok ? r.json() : [])).catch(() => []); return c.avyaya; },
      getGrammar() { if (!c.grammar) c.grammar = fetch("/data/grammar_modules.json").then((r) => (r.ok ? r.json() : null)).catch(() => null); return c.grammar; }
    };
  }

  let allDhatus = [];
  let allAvyayas = [];
  let grammarData = null;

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
      .replace(/[\[\]]/g, "")
      .replace(/ṁ|ṃ/g, "m")
      .replace(/ḥ/g, "h")
      .replace(/ṛ|ṝ/g, "r")
      .replace(/ḷ/g, "l")
      .replace(/ś|ṣ/g, "s")
      .replace(/ṭ/g, "t")
      .replace(/ḍ/g, "d")
      .replace(/ṇ|ṅ|ñ/g, "n")
      .replace(/ष/g, "स")
      .replace(/ण/g, "न");
  }

  function speak(txt) {
    if (window.SastrasvamSuite && typeof window.SastrasvamSuite.speakSanskrit === "function") {
      window.SastrasvamSuite.speakSanskrit(txt);
    }
  }

  /* -------------------- 1. Toast System -------------------- */
  function showToast(msg, tone = "info") {
    let stack = document.getElementById("pk-toast-stack");
    if (!stack) {
      stack = document.createElement("div");
      stack.id = "pk-toast-stack";
      stack.className = "pk-toast-stack";
      document.body.appendChild(stack);
    }
    const el = document.createElement("div");
    el.className = `pk-toast ${tone}`;
    el.textContent = msg;
    stack.appendChild(el);
    setTimeout(() => {
      el.style.opacity = "0";
      el.style.transition = "opacity 0.25s ease";
      setTimeout(() => el.remove(), 260);
    }, 2400);
  }
  window.SastrasvamToast = showToast;

  /* -------------------- 2. Live Header Mastery Pill Sync -------------------- */
  function syncHeaderMasteryPill() {
    if (!window.SastrasvamAP) return;
    if (typeof window.SastrasvamAP.syncMasteryDisplays === "function") {
      window.SastrasvamAP.syncMasteryDisplays();
    }
  }

  /* -------------------- 3. Global Command Palette (Ctrl+K / /) -------------------- */
  let cmdIndex = [];
  let cmdActive = 0;

  function buildSearchIndex() {
    cmdIndex = [];
    for (const d of allDhatus) {
      cmdIndex.push({
        kind: "Dhātu",
        id: d.id,
        title: d.dhatu,
        iast: d.iast || "",
        sub: `${d.gana}${d.pada} · ${d.it_status} · ${d.lat_3sg} — ${d.artha_en}`,
        blob: norm(`${d.dhatu} ${d.iast || ""} ${d.lat_3sg} ${d.artha_sa} ${d.artha_en} gana ${d.gana}`),
        raw: d
      });
    }
    for (const a of allAvyayas) {
      cmdIndex.push({
        kind: "Avyaya",
        id: a.id,
        title: a.avyaya,
        iast: a.iast || "",
        sub: `${a.iast} · ${a.category_en} — ${a.artha_en}`,
        blob: norm(`${a.avyaya} ${a.iast} ${a.artha_sa} ${a.artha_en} ${a.category_en}`),
        raw: a
      });
    }
    if (grammarData) {
      for (const u of grammarData.krt.upasargas) {
        cmdIndex.push({
          kind: "Upasarga",
          id: "upa_" + u[0],
          title: u[0],
          iast: "",
          sub: `${u[1]} — ${u[2]}`,
          blob: norm(`upasarga ${u[0]} ${u[1]} ${u[2]}`),
          raw: u
        });
      }
      const modLabels = { tin: "Tiṅ", sup: "Sup", krt: "Kṛt", taddhita: "Taddhita" };
      for (const [mk, mlbl] of Object.entries(modLabels)) {
        for (const c of (grammarData[mk]?.cards || [])) {
          cmdIndex.push({
            kind: mlbl,
            id: c.id,
            title: c.head,
            iast: c.iast || "",
            sub: `${c.category} — ${c.artha_en}`,
            blob: norm(`${mk} ${c.head} ${c.iast} ${c.category} ${c.artha_sa} ${c.artha_en} ${c.panini_note}`),
            raw: c
          });
        }
      }
    }
  }

  function ensureCmdPalette() {
    if (document.getElementById("pk-cmd-backdrop")) return;
    const div = document.createElement("div");
    div.id = "pk-cmd-backdrop";
    div.className = "pk-cmd-backdrop hidden";
    div.innerHTML = `
      <div class="pk-cmd-box" role="dialog" aria-modal="true" aria-label="Śāstrasvam Instant Lookup">
        <div class="pk-cmd-input-row">
          <span style="font-size:1.1rem">🔍</span>
          <input type="search" id="pk-cmd-input" class="pk-cmd-input" placeholder="Search 1,800+ Dhātus, Avyayas, Tiṅ, Sup, Kṛt & Taddhita, Avyayas, Laṭ forms (e.g. भवति, gam, atha, nañ)..." />
          <span class="pk-cmd-kbd">Esc</span>
        </div>
        <div class="pk-cmd-results" id="pk-cmd-results"></div>
      </div>`;
    document.body.appendChild(div);

    div.addEventListener("click", (e) => {
      if (e.target === div) closeCmdPalette();
    });
    const inp = document.getElementById("pk-cmd-input");
    inp.addEventListener("input", () => { cmdActive = 0; renderCmdResults(inp.value); });
    inp.addEventListener("keydown", (e) => {
      const items = document.querySelectorAll(".pk-cmd-item");
      if (e.key === "ArrowDown") {
        e.preventDefault();
        cmdActive = Math.min(items.length - 1, cmdActive + 1);
        items.forEach((el, i) => el.classList.toggle("active", i === cmdActive));
      } else if (e.key === "ArrowUp") {
        e.preventDefault();
        cmdActive = Math.max(0, cmdActive - 1);
        items.forEach((el, i) => el.classList.toggle("active", i === cmdActive));
      } else if (e.key === "Enter" && items[cmdActive]) {
        e.preventDefault();
        items[cmdActive].click();
      }
    });
  }

  function openCmdPalette(prefill = "") {
    ensureCmdPalette();
    if (!cmdIndex.length && (allDhatus.length || allAvyayas.length)) buildSearchIndex();
    const bd = document.getElementById("pk-cmd-backdrop");
    const inp = document.getElementById("pk-cmd-input");
    bd.classList.remove("hidden");
    inp.value = prefill;
    cmdActive = 0;
    renderCmdResults(prefill);
    setTimeout(() => { inp.focus(); inp.select(); }, 20);
  }

  function closeCmdPalette() {
    const bd = document.getElementById("pk-cmd-backdrop");
    if (bd) bd.classList.add("hidden");
  }

  function renderCmdDetail(hit) {
    const res = document.getElementById("pk-cmd-results");
    if (hit.kind === "Upasarga") {
      const u = hit.raw;
      res.innerHTML = `
        <div class="pk-cmd-detail">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.65rem">
            <strong class="sa" style="font-size:1.35rem;color:var(--accent)">${esc(u[0])}</strong>
            <button type="button" class="vs-btn" id="pk-cmd-back">← Back to Search</button>
          </div>
          <div style="font-size:0.95rem;margin-bottom:0.4rem"><strong>Core Sense:</strong> ${esc(u[1])}</div>
          <div class="sa" style="font-size:0.95rem;color:var(--muted)">${esc(u[2])}</div>
        </div>`;
      document.getElementById("pk-cmd-back").onclick = () => renderCmdResults(document.getElementById("pk-cmd-input").value);
      return;
    }

    const r = hit.raw;
    const isDh = hit.kind === "Dhātu";
    const head = isDh ? r.dhatu : (r.avyaya || r.head);
    const subMeta = isDh ? `${r.iast || ""} · ${r.gana}${r.pada} · ${r.it_status} · ${r.karma}` : `${r.iast || ""} · ${r.category_en || r.category || ""} (${r.category_sa || ""})`;
    const coreLine = isDh ? `${r.artha_sa} — ${r.artha_en} — ${r.lat_3sg}` : `${r.artha_sa} — ${r.artha_en}`;
    const quotesHtml = (r.examples || []).map((ex) => `
      <div class="example-item" style="margin-top:0.55rem">
        <div class="example-quote sa">${ex.quote_html}</div>
        <div class="example-source">${esc(ex.source)}</div>
        <div class="example-translation">${esc(ex.translation)}</div>
      </div>`).join("");
    const wordsHtml = (r.derived_words || []).length
      ? `<div style="margin-top:0.75rem;font-size:0.83rem"><strong>Derived Words:</strong> ${(r.derived_words || []).map((w) => `<span class="sa" style="color:var(--accent)">${esc(w.word)}</span> (${esc(w.meaning)})`).join(" · ")}</div>`
      : "";

    res.innerHTML = `
      <div class="pk-cmd-detail">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem;margin-bottom:0.6rem">
          <div>
            <span class="sa" style="font-size:1.55rem;font-weight:700;color:var(--accent)">${esc(head)}</span>
            <span style="font-size:0.85rem;color:var(--muted);margin-left:0.5rem">${esc(subMeta)}</span>
          </div>
          <div style="display:flex;gap:0.4rem">
            <button type="button" class="vs-btn" id="pk-cmd-say">🔊 Listen</button>
            <button type="button" class="vs-btn" id="pk-cmd-copy">📋 Copy</button>
            <button type="button" class="vs-btn" id="pk-cmd-back">← Back</button>
          </div>
        </div>
        <div class="sa" style="font-size:1.05rem;font-weight:600;margin-bottom:0.5rem">${esc(coreLine)}</div>
        ${r.panini_note ? `<div class="panini-note" style="margin:0.45rem 0;max-width:none;text-align:left">${esc(r.panini_note)}</div>` : ""}
        ${quotesHtml || `<div style="font-size:0.82rem;color:var(--muted);margin-top:0.4rem">No scriptural citations yet for this entry.</div>`}
        ${wordsHtml}
      </div>`;

    document.getElementById("pk-cmd-say").onclick = () => speak(head);
    document.getElementById("pk-cmd-copy").onclick = () => {
      const plain = `${head} (${subMeta}): ${coreLine}`;
      navigator.clipboard?.writeText(plain).then(() => showToast("Copied to clipboard!", "ok")).catch(() => {});
    };
    document.getElementById("pk-cmd-back").onclick = () => renderCmdResults(document.getElementById("pk-cmd-input").value);
  }

  function renderCmdResults(query) {
    const res = document.getElementById("pk-cmd-results");
    const q = norm(query).trim();
    let list;
    if (!q) {
      list = cmdIndex.filter((x) => x.raw.examples && x.raw.examples.length).slice(0, 12);
    } else {
      const exact = [], starts = [], contains = [];
      for (const item of cmdIndex) {
        const tNorm = norm(item.title);
        const iNorm = norm(item.iast);
        if (tNorm === q || iNorm === q) exact.push(item);
        else if (tNorm.startsWith(q) || iNorm.startsWith(q)) starts.push(item);
        else if (item.blob.includes(q)) contains.push(item);
      }
      list = exact.concat(starts, contains).slice(0, 28);
    }

    if (!list.length) {
      res.innerHTML = `<div style="text-align:center;color:var(--muted);padding:1.5rem">No matches for "${esc(query)}". Try Devanāgarī, IAST, Laṭ form (e.g. gacchati), or English.</div>`;
      return;
    }

    res.innerHTML = list.map((item, i) => `
      <div class="pk-cmd-item ${i === cmdActive ? "active" : ""}" data-ci="${i}">
        <div>
          <div class="pk-cmd-main sa">${esc(item.title)} <span style="font-size:0.82rem;font-weight:400;color:var(--muted)">${esc(item.iast)}</span></div>
          <div class="pk-cmd-sub">${esc(item.sub.slice(0, 95))}</div>
        </div>
        <span class="pk-cmd-tag">${item.kind}</span>
      </div>`).join("");

    res.querySelectorAll(".pk-cmd-item").forEach((el, i) => {
      el.onclick = () => renderCmdDetail(list[i]);
    });
  }

  /* -------------------- 4. Full Interactive Grammar Modules (/tin, /sup, /krt, /taddhita) -------------------- */
  function renderGrammarPlaceholderIfActive() {
    if (window.SastrasvamGrammarDecks && window.SastrasvamGrammarDecks.renderActiveModule()) return;
    const ph = document.getElementById("section-placeholder");
    if (!ph || ph.classList.contains("hidden")) return;
    const slug = window.location.pathname.replace(/^\/|\/$/g, "");
    if (!["tin", "sup", "krt", "taddhita"].includes(slug)) return;

    // Keep #placeholder-title & #placeholder-desc intact in DOM so app.js navigateSection() never throws!
    const pTitle = document.getElementById("placeholder-title");
    const pDesc = document.getElementById("placeholder-desc");
    if (pTitle) pTitle.style.display = "none";
    if (pDesc) pDesc.style.display = "none";
    const pBack = document.getElementById("btn-back-dhatu");
    if (pBack) pBack.style.display = "none";

    let mount = document.getElementById("pk-gram-mount");
    if (!mount) {
      mount = document.createElement("div");
      mount.id = "pk-gram-mount";
      ph.appendChild(mount);
    }
    ph.classList.add("pk-gram-host");

    if (!grammarData) {
      mount.innerHTML = `<div class="pk-gram-panel"><p style="color:var(--muted)">Loading Pāṇinian ${slug} engine...</p></div>`;
      return;
    }
    if (slug === "tin") renderTinModule(mount);
    else if (slug === "sup") renderSupModule(mount);
    else if (slug === "krt") renderKrtModule(mount);
    else if (slug === "taddhita") renderTaddhitaModule(mount);
  }

  function renderTinModule(host) {
    const T = grammarData.tin;
    let tab = "conj", verbIdx = 0, lakara = "Laṭ", drillScore = 0, drillTot = 0, drillStreak = 0;

    function draw() {
      const tabs = `
        <div class="ap-tabs">
          <button type="button" class="ap-tab-btn ${tab === "conj" ? "active" : ""}" data-tt="conj">Conjugation Tables (10 Gaṇas)</button>
          <button type="button" class="ap-tab-btn ${tab === "drill" ? "active" : ""}" data-tt="drill">Interactive Tiṅ Drill</button>
          <button type="button" class="ap-tab-btn ${tab === "ref" ? "active" : ""}" data-tt="ref">18 Tiṅ Pratyayas &amp; 10 Lakāras</button>
        </div>`;

      let body = "";
      if (tab === "conj") {
        const v = T.verbs[verbIdx];
        const f = v.forms[lakara];
        const verbOpts = T.verbs.map((x, i) => `<option value="${i}" ${i === verbIdx ? "selected" : ""}>Gaṇa ${x.gana}${x.pada} · ${x.dhatu} (${x.iast}) — ${x.meaning}</option>`).join("");
        const lakOpts = Object.keys(v.forms).map((l) => `<button type="button" class="ap-pill ${l === lakara ? "alert-warn" : ""}" data-lk="${l}">${l}</button>`).join("");
        const rows = [["प्रथमपुरुषः (3rd)", f[0], f[1], f[2]], ["मध्यमपुरुषः (2nd)", f[3], f[4], f[5]], ["उत्तमपुरुषः (1st)", f[6], f[7], f[8]]];
        body = `
          <div class="pk-selector-row">
            <select id="pk-tin-verb" class="avy-select" style="flex:1;min-width:240px">${verbOpts}</select>
            <div class="ap-pills">${lakOpts}</div>
          </div>
          <p style="font-size:0.8rem;color:var(--muted);margin:0 0 0.65rem">Click any conjugated form to hear its Sanskrit pronunciation.</p>
          <table class="vs-table">
            <thead><tr><th>Puruṣa (पुरुषः)</th><th>एकवचनम् (Sg.)</th><th>द्विवचनम् (Du.)</th><th>बहुवचनम् (Pl.)</th></tr></thead>
            <tbody>
              ${rows.map(([p, s, d, pl]) => `<tr>
                <td><strong>${p}</strong></td>
                <td class="sa pk-form-cell" data-say="${esc(s)}" style="font-size:1.12rem">${esc(s)}</td>
                <td class="sa pk-form-cell" data-say="${esc(d)}" style="font-size:1.12rem">${esc(d)}</td>
                <td class="sa pk-form-cell" data-say="${esc(pl)}" style="font-size:1.12rem">${esc(pl)}</td>
              </tr>`).join("")}
            </tbody>
          </table>`;
      } else if (tab === "ref") {
        body = `
          <div style="font-size:0.84rem;font-weight:700;color:var(--accent);margin-bottom:0.45rem">PARASMAIPADA (परस्मैपदम् · 9 Tiṅ Endings)</div>
          <table class="vs-table" style="margin-bottom:1rem">
            <thead><tr><th>Puruṣa</th><th>एकवचनम्</th><th>द्विवचनम्</th><th>बहुवचनम्</th></tr></thead>
            <tbody>${T.pratyayas.parasmaipada.map((r) => `<tr>${r.map((c) => `<td class="sa">${esc(c)}</td>`).join("")}</tr>`).join("")}</tbody>
          </table>
          <div style="font-size:0.84rem;font-weight:700;color:var(--accent);margin-bottom:0.45rem">ĀTMANEPADA (आत्मनेपदम् · 9 Tiṅ Endings)</div>
          <table class="vs-table" style="margin-bottom:1.1rem">
            <thead><tr><th>Puruṣa</th><th>एकवचनम्</th><th>द्विवचनम्</th><th>बहुवचनम्</th></tr></thead>
            <tbody>${T.pratyayas.atmanepada.map((r) => `<tr>${r.map((c) => `<td class="sa">${esc(c)}</td>`).join("")}</tr>`).join("")}</tbody>
          </table>
          <div style="font-size:0.84rem;font-weight:700;color:var(--accent);margin-bottom:0.45rem">10 PĀṆINIAN LAKĀRAS (दश लकाराः)</div>
          <table class="vs-table">
            <thead><tr><th>Lakāra</th><th>Pāṇinian Semantics</th><th>Example (भू)</th><th>Gloss</th></tr></thead>
            <tbody>${T.lakaras.map((r) => `<tr><td class="sa"><strong>${esc(r[0])}</strong></td><td>${esc(r[1])}</td><td class="sa pk-form-cell" data-say="${esc(r[2])}">${esc(r[2])}</td><td>${esc(r[3])}</td></tr>`).join("")}</tbody>
          </table>`;
      } else {
        const persons = ["3rd Sg.","3rd Du.","3rd Pl.","2nd Sg.","2nd Du.","2nd Pl.","1st Sg.","1st Du.","1st Pl."];
        const v = T.verbs[Math.floor(Math.random() * T.verbs.length)];
        const lakList = Object.keys(v.forms);
        const lk = lakList[Math.floor(Math.random() * lakList.length)];
        const slot = Math.floor(Math.random() * 9);
        const ans = v.forms[lk][slot];
        const pool = [...new Set(v.forms[lk].filter((x) => x !== ans))];
        const opts = [ans, ...pool.sort(() => Math.random() - 0.5).slice(0, 3)].sort(() => Math.random() - 0.5);

        body = `
          <div class="ap-exam-meta"><span>Tiṅ Conjugation Drill</span><span>Score: <strong>${drillScore} / ${drillTot}</strong> · Streak: <strong>${drillStreak}</strong></span></div>
          <div class="ap-q-box">
            <div class="ap-q-badge">Gaṇa ${v.gana}${v.pada} · ${lk} · ${persons[slot]}</div>
            <div class="ap-q-main sa">${esc(v.dhatu)} <span style="font-size:1rem;opacity:.75">(${esc(v.iast)})</span></div>
            <div class="ap-q-sub">Select the <strong>${lk} · ${persons[slot]}</strong> form for "${esc(v.meaning)}":</div>
          </div>
          <div class="ap-opts" id="pk-td-opts">
            ${opts.map((o) => `<button type="button" class="ap-opt-btn sa" data-o="${esc(o)}" style="font-size:1.1rem">${esc(o)}</button>`).join("")}
          </div>
          <div class="ap-feedback hidden" id="pk-td-fb"></div>
          <div class="ap-modal-footer"><button type="button" class="ap-cta-btn hidden" id="pk-td-next">Next Drill →</button></div>`;
        setTimeout(() => {
          let done = false;
          document.querySelectorAll("#pk-td-opts button").forEach((b) => {
            b.onclick = () => {
              if (done) return; done = true; drillTot++;
              const ok = b.dataset.o === ans;
              if (ok) { drillScore++; drillStreak++; b.classList.add("correct"); }
              else { drillStreak = 0; b.classList.add("wrong"); document.querySelectorAll("#pk-td-opts button").forEach((x) => { if (x.dataset.o === ans) x.classList.add("correct"); }); }
              document.querySelectorAll("#pk-td-opts button").forEach((x) => (x.disabled = true));
              const fb = document.getElementById("pk-td-fb");
              fb.className = `ap-feedback ${ok ? "ok" : "bad"}`;
              fb.innerHTML = `<strong>${ok ? "✓ Correct!" : "✗ Incorrect."}</strong> ${esc(v.dhatu)} (${lk}, ${persons[slot]}) = <strong class="sa">${esc(ans)}</strong>`;
              fb.classList.remove("hidden");
              document.getElementById("pk-td-next").classList.remove("hidden");
              speak(ans);
            };
          });
          const nx = document.getElementById("pk-td-next");
          if (nx) nx.onclick = draw;
        }, 0);
      }

      host.innerHTML = `
        <div class="pk-gram-panel">
          <div class="pk-gram-head">
            <div><h2 class="pk-gram-title">Tiṅ Pratyayas (तिङ्प्रत्ययाः · Verbal Conjugation)</h2><p class="pk-gram-sub">Full 10-Gaṇa Pāṇinian paradigms across Laṭ, Loṭ, Laṅ, Vidhiliṅ &amp; Lṛṭ with audio and active drill.</p></div>
            <button type="button" class="vs-btn" id="pk-back-dh">← Dhātus</button>
          </div>
          ${tabs}
          ${body}
        </div>`;

      host.querySelectorAll("[data-tt]").forEach((b) => { b.onclick = () => { tab = b.dataset.tt; draw(); }; });
      host.querySelectorAll("[data-lk]").forEach((b) => { b.onclick = () => { lakara = b.dataset.lk; draw(); }; });
      const sel = document.getElementById("pk-tin-verb");
      if (sel) sel.onchange = (e) => { verbIdx = Number(e.target.value); draw(); };
      host.querySelectorAll("[data-say]").forEach((c) => { c.onclick = () => speak(c.dataset.say); });
      document.getElementById("pk-back-dh").onclick = () => document.querySelector('.nav-tab[data-section="dhatu"]')?.click();
    }
    draw();
  }

  function renderSupModule(host) {
    const S = grammarData.sup;
    let tab = "decl", stemIdx = 0, dScore = 0, dTot = 0;

    function draw() {
      const tabs = `
        <div class="ap-tabs">
          <button type="button" class="ap-tab-btn ${tab === "decl" ? "active" : ""}" data-st="decl">Declension Tables (10 Key Stems)</button>
          <button type="button" class="ap-tab-btn ${tab === "drill" ? "active" : ""}" data-st="drill">Vibhakti Drill</button>
          <button type="button" class="ap-tab-btn ${tab === "ref" ? "active" : ""}" data-st="ref">21 Sup Pratyayas &amp; Upapada Vibhakti</button>
        </div>`;

      let body = "";
      if (tab === "decl") {
        const st = S.stems[stemIdx];
        const opts = S.stems.map((x, i) => `<option value="${i}" ${i === stemIdx ? "selected" : ""}>${esc(x.label)}</option>`).join("");
        body = `
          <div class="pk-selector-row">
            <select id="pk-sup-stem" class="avy-select" style="flex:1;min-width:240px">${opts}</select>
          </div>
          <p style="font-size:0.8rem;color:var(--muted);margin:0 0 0.65rem">Click any declined form to hear its pronunciation.</p>
          <table class="vs-table">
            <thead><tr><th>विभक्तिः (Case)</th><th>एकवचनम् (Sg.)</th><th>द्विवचनम् (Du.)</th><th>बहुवचनम् (Pl.)</th></tr></thead>
            <tbody>
              ${st.rows.map(([v, sg, du, pl]) => `<tr>
                <td class="sa"><strong>${esc(v)}</strong></td>
                <td class="sa pk-form-cell" data-say="${esc(sg)}" style="font-size:1.1rem">${esc(sg)}</td>
                <td class="sa pk-form-cell" data-say="${esc(du)}" style="font-size:1.1rem">${esc(du)}</td>
                <td class="sa pk-form-cell" data-say="${esc(pl)}" style="font-size:1.1rem">${esc(pl)}</td>
              </tr>`).join("")}
            </tbody>
          </table>`;
      } else if (tab === "ref") {
        body = `
          <table class="vs-table">
            <thead><tr><th>Vibhakti</th><th>Sg.</th><th>Du.</th><th>Pl.</th><th>Kāraka &amp; Upapada Avyaya Triggers</th></tr></thead>
            <tbody>${S.pratyayas.map((r) => `<tr><td class="sa"><strong>${esc(r[0])}</strong></td><td class="sa">${esc(r[1])}</td><td class="sa">${esc(r[2])}</td><td class="sa">${esc(r[3])}</td><td>${esc(r[4])}</td></tr>`).join("")}</tbody>
          </table>`;
      } else {
        const st = S.stems[Math.floor(Math.random() * (S.stems.length - 1))];
        const rIdx = Math.floor(Math.random() * 7);
        const cIdx = 1 + Math.floor(Math.random() * 3);
        const numLbl = ["", "एकवचनम् (Sg.)", "द्विवचनम् (Du.)", "बहुवचनम् (Pl.)"][cIdx];
        const ans = st.rows[rIdx][cIdx];
        const allForms = [...new Set(st.rows.slice(0, 7).flatMap((r) => r.slice(1)).filter((x) => x !== ans))];
        const opts = [ans, ...allForms.sort(() => Math.random() - 0.5).slice(0, 3)].sort(() => Math.random() - 0.5);
        body = `
          <div class="ap-exam-meta"><span>Subanta Vibhakti Drill</span><span>Score: <strong>${dScore} / ${dTot}</strong></span></div>
          <div class="ap-q-box">
            <div class="ap-q-badge">${esc(st.rows[rIdx][0])} · ${numLbl}</div>
            <div class="ap-q-main sa">${esc(st.stem)}</div>
            <div class="ap-q-sub">${esc(st.label)}</div>
          </div>
          <div class="ap-opts" id="pk-sd-opts">${opts.map((o) => `<button type="button" class="ap-opt-btn sa" data-o="${esc(o)}" style="font-size:1.1rem">${esc(o)}</button>`).join("")}</div>
          <div class="ap-feedback hidden" id="pk-sd-fb"></div>
          <div class="ap-modal-footer"><button type="button" class="ap-cta-btn hidden" id="pk-sd-next">Next Question →</button></div>`;
        setTimeout(() => {
          let done = false;
          document.querySelectorAll("#pk-sd-opts button").forEach((b) => {
            b.onclick = () => {
              if (done) return; done = true; dTot++;
              const ok = b.dataset.o === ans;
              if (ok) { dScore++; b.classList.add("correct"); }
              else { b.classList.add("wrong"); document.querySelectorAll("#pk-sd-opts button").forEach((x) => { if (x.dataset.o === ans) x.classList.add("correct"); }); }
              document.querySelectorAll("#pk-sd-opts button").forEach((x) => (x.disabled = true));
              const fb = document.getElementById("pk-sd-fb");
              fb.className = `ap-feedback ${ok ? "ok" : "bad"}`;
              fb.innerHTML = `<strong>${ok ? "✓ Correct!" : "✗ Incorrect."}</strong> ${esc(st.stem)} (${esc(st.rows[rIdx][0])}, ${numLbl}) = <strong class="sa">${esc(ans)}</strong>`;
              fb.classList.remove("hidden");
              document.getElementById("pk-sd-next").classList.remove("hidden");
              speak(ans);
            };
          });
          const nx = document.getElementById("pk-sd-next");
          if (nx) nx.onclick = draw;
        }, 0);
      }

      host.innerHTML = `
        <div class="pk-gram-panel">
          <div class="pk-gram-head">
            <div><h2 class="pk-gram-title">Sup Pratyayas (सुप्प्रत्ययाः · Nominal Declension)</h2><p class="pk-gram-sub">21 Pāṇinian case endings, Upapada Vibhakti triggers, and 10 essential nominal/pronominal paradigms.</p></div>
            <button type="button" class="vs-btn" id="pk-back-dh">← Dhātus</button>
          </div>
          ${tabs}
          ${body}
        </div>`;
      host.querySelectorAll("[data-st]").forEach((b) => { b.onclick = () => { tab = b.dataset.st; draw(); }; });
      const sel = document.getElementById("pk-sup-stem");
      if (sel) sel.onchange = (e) => { stemIdx = Number(e.target.value); draw(); };
      host.querySelectorAll("[data-say]").forEach((c) => { c.onclick = () => speak(c.dataset.say); });
      document.getElementById("pk-back-dh").onclick = () => document.querySelector('.nav-tab[data-section="dhatu"]')?.click();
    }
    draw();
  }

  function renderKrtModule(host) {
    const K = grammarData.krt;
    let tab = "matrix";

    function draw() {
      const tabs = `
        <div class="ap-tabs">
          <button type="button" class="ap-tab-btn ${tab === "matrix" ? "active" : ""}" data-kt="matrix">Kṛdanta Root Matrix</button>
          <button type="button" class="ap-tab-btn ${tab === "upa" ? "active" : ""}" data-kt="upa">22 Upasargas (प्रादयः)</button>
          <button type="button" class="ap-tab-btn ${tab === "ref" ? "active" : ""}" data-kt="ref">10 Core Kṛt Pratyayas</button>
        </div>`;

      let body = "";
      if (tab === "matrix") {
        body = `
          <p style="font-size:0.8rem;color:var(--muted);margin:0 0 0.65rem">Compare how core Pāṇinian roots transform across Ktvā/Lyap, Tumun, Kta, Śatṛ/Śānac, Tavyat, and Noun derivatives. Click any form to hear it.</p>
          <div style="overflow-x:auto">
          <table class="vs-table">
            <thead><tr><th>Dhātu</th><th>क्त्वा / ल्यप्</th><th>तुमुन्</th><th>क्त</th><th>शतृ / शानच्</th><th>तव्यत् / यत्</th><th>Noun (भावः)</th></tr></thead>
            <tbody>
              ${K.matrix.map((row) => `<tr>${row.map((c, i) => i === 0 ? `<td class="sa"><strong>${esc(c)}</strong></td>` : `<td class="sa pk-form-cell" data-say="${esc(c)}">${esc(c)}</td>`).join("")}</tr>`).join("")}
            </tbody>
          </table></div>`;
      } else if (tab === "upa") {
        body = `
          <p style="font-size:0.82rem;color:var(--muted);margin:0 0 0.7rem"><strong>उपसर्गेण धात्वर्थो बलादन्यत्र नीयते। प्रहाराहारसंहारविहारपरिहारवत्॥</strong> — All 22 Pāṇinian Upasargas (प्रादयः):</p>
          <table class="vs-table">
            <thead><tr><th>Upasarga</th><th>Core Semantic Force</th><th>Scriptural Dhātu Transformations</th></tr></thead>
            <tbody>${K.upasargas.map((u) => `<tr><td class="sa pk-form-cell" data-say="${esc(u[0])}"><strong>${esc(u[0])}</strong></td><td>${esc(u[1])}</td><td class="sa">${esc(u[2])}</td></tr>`).join("")}</tbody>
          </table>`;
      } else {
        body = `
          <table class="vs-table">
            <thead><tr><th>Kṛt Pratyaya</th><th>Function</th><th>Pāṇini Sūtra</th><th>Canonical Examples</th></tr></thead>
            <tbody>${K.pratyayas.map((r) => `<tr><td class="sa"><strong>${esc(r[0])}</strong></td><td>${esc(r[1])}</td><td>${esc(r[2])}</td><td class="sa">${esc(r[3])}</td></tr>`).join("")}</tbody>
          </table>`;
      }

      host.innerHTML = `
        <div class="pk-gram-panel">
          <div class="pk-gram-head">
            <div><h2 class="pk-gram-title">Kṛt Pratyayas &amp; 22 Upasargas (कृत्प्रत्ययाः उपसर्गाश्च)</h2><p class="pk-gram-sub">Primary verbal derivatives and Upasarga semantic transformations across scriptural Sanskrit.</p></div>
            <button type="button" class="vs-btn" id="pk-back-dh">← Dhātus</button>
          </div>
          ${tabs}
          ${body}
        </div>`;
      host.querySelectorAll("[data-kt]").forEach((b) => { b.onclick = () => { tab = b.dataset.kt; draw(); }; });
      host.querySelectorAll("[data-say]").forEach((c) => { c.onclick = () => speak(c.dataset.say); });
      document.getElementById("pk-back-dh").onclick = () => document.querySelector('.nav-tab[data-section="dhatu"]')?.click();
    }
    draw();
  }

  function renderTaddhitaModule(host) {
    const TD = grammarData.taddhita;
    let tab = "ref", qIdx = 0, score = 0, tot = 0;

    function draw() {
      const tabs = `
        <div class="ap-tabs">
          <button type="button" class="ap-tab-btn ${tab === "ref" ? "active" : ""}" data-tdt="ref">10 Core Taddhita Pratyayas</button>
          <button type="button" class="ap-tab-btn ${tab === "drill" ? "active" : ""}" data-tdt="drill">Taddhita Derivation Drill</button>
        </div>`;

      let body = "";
      if (tab === "ref") {
        body = `
          <table class="vs-table">
            <thead><tr><th>Pratyaya</th><th>Meaning &amp; Pāṇini Rule</th><th>Scriptural Examples</th></tr></thead>
            <tbody>${TD.pratyayas.map((r) => `<tr><td class="sa"><strong>${esc(r[0])}</strong></td><td>${esc(r[1])}</td><td class="sa">${esc(r[2])}</td></tr>`).join("")}</tbody>
          </table>`;
      } else {
        const q = TD.drills[qIdx % TD.drills.length];
        body = `
          <div class="ap-exam-meta"><span>Taddhita Derivation Drill</span><span>Score: <strong>${score} / ${tot}</strong></span></div>
          <div class="ap-q-box">
            <div class="ap-q-badge">Pāṇinian Nominal Derivation</div>
            <div class="ap-q-main sa">${esc(q.prompt)}</div>
            <div class="ap-q-sub">Select the derived Taddhita form:</div>
          </div>
          <div class="ap-opts" id="pk-tdd-opts">${q.opts.map((o) => `<button type="button" class="ap-opt-btn sa" data-o="${esc(o)}" style="font-size:1.1rem">${esc(o)}</button>`).join("")}</div>
          <div class="ap-feedback hidden" id="pk-tdd-fb"></div>
          <div class="ap-modal-footer"><button type="button" class="ap-cta-btn hidden" id="pk-tdd-next">Next Derivation →</button></div>`;
        setTimeout(() => {
          let done = false;
          document.querySelectorAll("#pk-tdd-opts button").forEach((b) => {
            b.onclick = () => {
              if (done) return; done = true; tot++;
              const ok = b.dataset.o === q.ans;
              if (ok) { score++; b.classList.add("correct"); }
              else { b.classList.add("wrong"); document.querySelectorAll("#pk-tdd-opts button").forEach((x) => { if (x.dataset.o === q.ans) x.classList.add("correct"); }); }
              document.querySelectorAll("#pk-tdd-opts button").forEach((x) => (x.disabled = true));
              const fb = document.getElementById("pk-tdd-fb");
              fb.className = `ap-feedback ${ok ? "ok" : "bad"}`;
              fb.innerHTML = `<strong>${ok ? "✓ Correct!" : "✗ Incorrect."}</strong> ${esc(q.exp)}`;
              fb.classList.remove("hidden");
              document.getElementById("pk-tdd-next").classList.remove("hidden");
              speak(q.ans);
            };
          });
          const nx = document.getElementById("pk-tdd-next");
          if (nx) nx.onclick = () => { qIdx++; draw(); };
        }, 0);
      }

      host.innerHTML = `
        <div class="pk-gram-panel">
          <div class="pk-gram-head">
            <div><h2 class="pk-gram-title">Taddhita Pratyayas (तद्धितप्रत्ययाः · Secondary Derivatives)</h2><p class="pk-gram-sub">Patronymics (अण्), abstract nouns (त्व/तल्), possessives (मतुप्/इन्), comparatives &amp; adverbial suffixes.</p></div>
            <button type="button" class="vs-btn" id="pk-back-dh">← Dhātus</button>
          </div>
          ${tabs}
          ${body}
        </div>`;
      host.querySelectorAll("[data-tdt]").forEach((b) => { b.onclick = () => { tab = b.dataset.tdt; draw(); }; });
      document.getElementById("pk-back-dh").onclick = () => document.querySelector('.nav-tab[data-section="dhatu"]')?.click();
    }
    draw();
  }

  /* -------------------- 5. 12-Week Study Heatmap & Anki TSV Export -------------------- */
  function buildHeatmapHtml() {
    const ap = window.SastrasvamAP ? window.SastrasvamAP.getState() : null;
    const daily = ap?.discipline?.dailyLog || {};
    const cols = [];
    const today = new Date();
    today.setHours(12, 0, 0, 0);
    for (let w = 11; w >= 0; w--) {
      const cells = [];
      for (let d = 6; d >= 0; d--) {
        const dt = new Date(today);
        dt.setDate(dt.getDate() - (w * 7 + d));
        const key = `${dt.getFullYear()}-${String(dt.getMonth() + 1).padStart(2, "0")}-${String(dt.getDate()).padStart(2, "0")}`;
        const c = daily[key] || 0;
        const lvl = c >= 25 ? "pk-hm-l4" : c >= 12 ? "pk-hm-l3" : c >= 5 ? "pk-hm-l2" : c >= 1 ? "pk-hm-l1" : "";
        cells.push(`<div class="pk-hm-cell ${lvl}" title="${key}: ${c} review${c === 1 ? "" : "s"}"></div>`);
      }
      cols.push(`<div class="pk-hm-col">${cells.join("")}</div>`);
    }
    return `
      <div class="pk-heatmap-wrap">
        <div style="display:flex;justify-content:space-between;align-items:center;font-size:0.78rem">
          <strong style="color:var(--accent)">12-WEEK CONSISTENCY HEATMAP (84 DAYS)</strong>
          <span style="color:var(--muted)">Total Reviews: ${ap?.discipline?.totalReviews || 0}</span>
        </div>
        <div class="pk-heatmap-grid">${cols.join("")}</div>
      </div>`;
  }

  function exportAnkiTsv(mode) {
    let rows = [];
    if (mode === "dhatu_quoted") {
      rows = allDhatus.filter((d) => d.examples && d.examples.length).map((d) => [
        `${d.dhatu} (${d.iast || ""})`,
        `${d.gana}${d.pada} · ${d.it_status} · ${d.lat_3sg} — ${d.artha_sa} — ${d.artha_en}`,
        ((d.examples.find((ex) => ex && ex.quote_html && ex.quote_html.includes("<u>")) || d.examples[0])?.quote_html || "").replace(/<\/?u>/g, "") + " (" + ((d.examples.find((ex) => ex && ex.quote_html && ex.quote_html.includes("<u>")) || d.examples[0])?.source || "") + ")"
      ]);
    } else if (mode === "avyaya") {
      rows = allAvyayas.map((a) => [
        `${a.avyaya} (${a.iast})`,
        `${a.artha_sa} — ${a.artha_en}`,
        `${a.category_en}`
      ]);
    } else if (mode === "leeches") {
      const ap = window.SastrasvamAP?.getState();
      rows = [
        ...Object.values(ap?.decks?.dhatu?.errorLog || {}).filter((e) => e.stage < 2).map((e) => allDhatus.find((x) => x.id === e.id)).filter(Boolean).map((d) => [`${d.dhatu} (${d.iast || ""})`, `${d.gana}${d.pada} · ${d.lat_3sg} — ${d.artha_sa} — ${d.artha_en}`, "ErrorLog_Dhatu"]),
        ...Object.values(ap?.decks?.avyaya?.errorLog || {}).filter((e) => e.stage < 2).map((e) => allAvyayas.find((x) => x.id === e.id)).filter(Boolean).map((a) => [`${a.avyaya} (${a.iast})`, `${a.artha_sa} — ${a.artha_en}`, "ErrorLog_Avyaya"])
      ];
    }
    if (!rows.length) {
      showToast("No cards available for this Anki export.", "warn");
      return;
    }
    const tsv = rows.map((r) => r.map((c) => String(c || "").replace(/\t|\n/g, " ")).join("\t")).join("\n");
    const blob = new Blob(["\uFEFF" + tsv], { type: "text/tab-separated-values;charset=utf-8" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `sastrasvam_anki_${mode}.tsv`;
    a.click();
    showToast(`Exported ${rows.length} cards to Anki TSV!`, "ok");
  }

  /* -------------------- 6. Wiring Enhancements -------------------- */
  function wireEnhancements() {
    const utilGroup = document.querySelector("#vs-utility-bar .vs-util-group");
    if (utilGroup && !document.getElementById("pk-btn-cmd")) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.id = "pk-btn-cmd";
      btn.className = "vs-btn";
      btn.innerHTML = '🔍 Search <span class="pk-cmd-kbd">Ctrl+K</span>';
      btn.onclick = () => openCmdPalette("");
      utilGroup.appendChild(btn);
    }

    const vsBd = document.getElementById("vs-backdrop");
    if (vsBd && !vsBd.dataset.pkBound) {
      vsBd.dataset.pkBound = "1";
      vsBd.addEventListener("click", (e) => {
        if (e.target === vsBd) document.getElementById("vs-modal-close")?.click();
      });
    }
    const apBd = document.getElementById("ap-modal-backdrop");
    if (apBd && !apBd.dataset.pkBound) {
      apBd.dataset.pkBound = "1";
      apBd.addEventListener("click", (e) => {
        if (e.target === apBd) {
          const title = (document.getElementById("ap-modal-title")?.textContent || "");
          if (/Forensics|SM-2 Due/i.test(title)) {
            document.getElementById("ap-modal-close")?.click();
          }
        }
      });
    }

    document.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        openCmdPalette("");
        return;
      }
      if (e.key === "Escape") {
        closeCmdPalette();
        return;
      }
      const inInput = document.activeElement && ["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName);
      if (!inInput && e.key === "/" && !e.ctrlKey && !e.metaKey) {
        e.preventDefault();
        openCmdPalette("");
        return;
      }
      const anyModalOpen =
        (document.getElementById("pk-cmd-backdrop") && !document.getElementById("pk-cmd-backdrop").classList.contains("hidden")) ||
        (document.getElementById("vs-backdrop") && !document.getElementById("vs-backdrop").classList.contains("hidden")) ||
        (document.getElementById("ap-modal-backdrop") && !document.getElementById("ap-modal-backdrop").classList.contains("hidden"));
      if (anyModalOpen && !inInput && ["Space", "ArrowLeft", "ArrowRight"].includes(e.code)) {
        e.stopImmediatePropagation();
      }
    }, true);

    [
      { elId: "view-flashcard", prevSel: "#btn-prev, #prev-btn", nextSel: "#btn-next, #next-btn" },
      { elId: "avy-card", prevSel: "#avy-btn-prev", nextSel: "#avy-btn-next" }
    ].forEach(({ elId, prevSel, nextSel }) => {
      const host = document.getElementById(elId);
      if (!host || host.dataset.pkSwipe) return;
      host.dataset.pkSwipe = "1";
      let sx = 0, sy = 0;
      host.addEventListener("touchstart", (e) => {
        if (e.touches.length === 1) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }
      }, { passive: true });
      host.addEventListener("touchend", (e) => {
        if (!e.changedTouches.length) return;
        const dx = e.changedTouches[0].clientX - sx;
        const dy = e.changedTouches[0].clientY - sy;
        if (Math.abs(dx) > 58 && Math.abs(dx) > Math.abs(dy) * 1.4) {
          const targetBtn = document.querySelector(dx < 0 ? nextSel : prevSel);
          if (targetBtn) targetBtn.click();
        }
      }, { passive: true });
    });

    const apBody = document.getElementById("ap-modal-body");
    if (apBody && !apBody.dataset.pkObs) {
      apBody.dataset.pkObs = "1";
      let busy = false;
      new MutationObserver(() => {
        if (busy) return;
        busy = true;
        try {
          if (apBody.querySelector(".ap-kpi-grid") && !apBody.querySelector(".pk-heatmap-wrap")) {
            apBody.insertAdjacentHTML("beforeend", buildHeatmapHtml());
          }
          if (apBody.querySelector("#ap-export-json") && !apBody.querySelector("#pk-anki-row")) {
            const box = document.createElement("div");
            box.id = "pk-anki-row";
            box.style.marginTop = "0.9rem";
            box.innerHTML = `
              <div style="font-size:0.78rem;font-weight:700;color:var(--accent);margin-bottom:0.45rem">ANKI EXPORT (UTF-8 TSV)</div>
              <div style="display:flex;gap:0.5rem;flex-wrap:wrap">
                <button type="button" class="vs-btn" id="pk-anki-dh">⬇ Scriptural Dhātus (300+)</button>
                <button type="button" class="vs-btn" id="pk-anki-av">⬇ All Avyayas (358)</button>
                <button type="button" class="vs-btn" id="pk-anki-err">⬇ Active Error Log</button>
              </div>`;
            apBody.appendChild(box);
            document.getElementById("pk-anki-dh").onclick = () => exportAnkiTsv("dhatu_quoted");
            document.getElementById("pk-anki-av").onclick = () => exportAnkiTsv("avyaya");
            document.getElementById("pk-anki-err").onclick = () => exportAnkiTsv("leeches");
          }
        } finally {
          busy = false;
        }
      }).observe(apBody, { childList: true });
    }

    const vsBody = document.getElementById("vs-modal-body");
    if (vsBody && !vsBody.dataset.pkObs) {
      vsBody.dataset.pkObs = "1";
      let busy = false;
      new MutationObserver(() => {
        if (busy) return;
        busy = true;
        try {
          const dec = vsBody.querySelector(".vs-decoder-card");
          const spk = dec?.querySelector("#vs-rc-speak-word");
          if (dec && spk && !dec.querySelector("#pk-rc-lookup")) {
            const rawRoot = (dec.textContent.match(/Root \/ Base:\s*([^·(]+)/) || [])[1] || "";
            const rootParts = rawRoot.split("+").map((x) => x.trim()).filter(Boolean);
            const rootText = rootParts.length ? rootParts[rootParts.length - 1] : rawRoot.trim();
            const btn = document.createElement("button");
            btn.type = "button";
            btn.id = "pk-rc-lookup";
            btn.className = "vs-btn";
            btn.style.marginLeft = "0.4rem";
            btn.textContent = "🔍 Lookup";
            btn.onclick = () => openCmdPalette(rootText);
            spk.insertAdjacentElement("afterend", btn);
          }
        } finally {
          busy = false;
        }
      }).observe(vsBody, { childList: true });
    }

    document.querySelectorAll(".nav-tab").forEach((tab) => {
      tab.addEventListener("click", () => {
        setTimeout(() => {
          injectDhatuOrderControls();
          renderGrammarPlaceholderIfActive();
          syncHeaderMasteryPill();
        }, 45);
      });
    });
    window.addEventListener("popstate", () => {
      setTimeout(() => {
        injectDhatuOrderControls();
        renderGrammarPlaceholderIfActive();
        syncHeaderMasteryPill();
      }, 45);
    });
  }


  /* -------------------- 7. Study Order & Starting Akṣara Bar (/dhatu) -------------------- */
  function injectDhatuOrderControls() {
    const utilBar = document.getElementById("vs-utility-bar");
    if (!utilBar) return;

    let bar = document.getElementById("pk-order-bar");
    const slug = window.location.pathname.replace(/^\/|\/$/g, "") || "dhatu";
    const isDhatu = slug === "dhatu";

    if (!isDhatu) {
      if (bar) bar.classList.add("hidden");
      return;
    }

    if (!bar) {
      bar = document.createElement("div");
      bar.id = "pk-order-bar";
      bar.className = "pk-order-bar";
      utilBar.insertAdjacentElement("afterend", bar);
    }
    bar.classList.remove("hidden");

    const curOrder = window.SastrasvamCache.getDhatuOrder();
    const curAk = window.SastrasvamCache.getDhatuAksara();

    // Build Sanskrit Varṇamālā akṣara counts in canonical order
    const akOrder = [
      "अ","आ","इ","ई","उ","ऊ","ऋ","ॠ","ऌ","ए","ऐ","ओ","औ",
      "क","ख","ग","घ","ङ","च","छ","ज","झ","ञ","ट","ठ","ड","ढ","ण",
      "त","थ","द","ध","न","प","फ","ब","भ","म","य","र","ल","व","श","ष","स","ह"
    ];
    const counts = {};
    for (const d of allDhatus) {
      if (d.alpha_aksara) counts[d.alpha_aksara] = (counts[d.alpha_aksara] || 0) + 1;
    }
    const akOpts = ['<option value="all">All Akṣaras (अ–ह)</option>']
      .concat(
        akOrder
          .filter((a) => counts[a])
          .map((a) => `<option value="${a}" ${curAk === a ? "selected" : ""}>${a} (${counts[a]})</option>`)
      )
      .join("");

    bar.innerHTML = `
      <div class="pk-order-left">
        <span class="pk-order-lbl">Study Order:</span>
        <select id="pk-dh-order-sel" class="avy-select" aria-label="Dhātu study order">
          <option value="alpha_sa" ${curOrder === "alpha_sa" ? "selected" : ""}>Sanskrit Alphabetical (अ → ह · Dhātu-Saṅgraha)</option>
          <option value="gana" ${curOrder === "gana" ? "selected" : ""}>Pāṇinian Gaṇa Order (1 → 10)</option>
          <option value="quoted_alpha" ${curOrder === "quoted_alpha" ? "selected" : ""}>Scriptural Quotes First (अ → ह)</option>
          <option value="alpha_az" ${curOrder === "alpha_az" ? "selected" : ""}>IAST Alphabetical (A → Z)</option>
          <option value="alpha_rev" ${curOrder === "alpha_rev" ? "selected" : ""}>Reverse Sanskrit (ह → अ)</option>
        </select>
        <select id="pk-dh-ak-sel" class="avy-select" aria-label="Filter Dhātus by starting Sanskrit letter">
          ${akOpts}
        </select>
        ${curAk !== "all" ? `<button type="button" class="vs-btn" id="pk-dh-ak-clear">✕ Clear ${esc(curAk)}</button>` : ""}
      </div>
      <div class="pk-order-hint">
        ${curOrder === "alpha_sa" ? "Sorted अ → ह by core root (ignoring leading [ṭu]/[ḍu]/[ñi]/[o])" : curOrder === "gana" ? "Canonical Bhvādi → Curādi sequence (#1–#1142)" : curOrder === "quoted_alpha" ? "300+ Scriptural roots first in अ → ह order" : curOrder === "alpha_az" ? "Sorted A → Z by core IAST" : "Reverse Varṇamālā order (ह → अ)"}
      </div>`;

    document.getElementById("pk-dh-order-sel").onchange = (e) => {
      window.SastrasvamCache.setDhatuOrder(e.target.value);
      showToast("Switching study order...", "ok");
      setTimeout(() => window.location.reload(), 90);
    };
    document.getElementById("pk-dh-ak-sel").onchange = (e) => {
      window.SastrasvamCache.setDhatuAksara(e.target.value);
      showToast(e.target.value === "all" ? "Showing all Akṣaras (अ–ह)" : `Filtering Dhātus starting with ${e.target.value}`, "ok");
      setTimeout(() => window.location.reload(), 90);
    };
    const clrBtn = document.getElementById("pk-dh-ak-clear");
    if (clrBtn) {
      clrBtn.onclick = () => {
        window.SastrasvamCache.setDhatuAksara("all");
        window.location.reload();
      };
    }
  }

  async function init() {
    const [dh, av, gr] = await Promise.all([
      window.SastrasvamCache.getDhatus(),
      window.SastrasvamCache.getAvyayas(),
      window.SastrasvamCache.getGrammar()
    ]);
    allDhatus = Array.isArray(dh) ? dh : [];
    allAvyayas = Array.isArray(av) ? av : [];
    grammarData = gr;

    buildSearchIndex();
    wireEnhancements();
    injectDhatuOrderControls();
    renderGrammarPlaceholderIfActive();
    syncHeaderMasteryPill();

    document.addEventListener("click", (e) => {
      const btn = e.target.closest && e.target.closest("[data-ap-g]");
      if (!btn) return;
      const g = btn.dataset.apG;
      const bar = btn.closest(".ap-grade-wrap");
      const cardId = bar?.dataset?.cardId;
      const deck = bar?.id === "ap-grade-avyaya" ? "avyaya" : "dhatu";
      setTimeout(() => {
        const ap = window.SastrasvamAP;
        const rec = cardId && ap ? ap.getState()?.decks?.[deck]?.srs?.[cardId] : null;
        const meta = ap && ap.getLastGradeMeta ? ap.getLastGradeMeta() : null;
        const sameAction = meta && meta.cardId === cardId && meta.deck === deck && (Date.now() - meta.ts < 1500);
        if (sameAction && meta.wasAlreadyMastered && (g === "easy" || g === "good")) {
          showToast("Reviewed mastered card · Not counted toward 15-Q Checkpoint", "ok");
        } else if (g === "easy") {
          const cpTxt = sameAction && meta.countedForCheckpoint ? "+1/10 Checkpoint" : "Mastered";
          showToast(`Graded EASY · Mastered! (${cpTxt})`, "ok");
        } else if (g === "good") {
          const isM = ap && ap.isCardMastered(rec);
          if (isM) {
            const cpTxt = sameAction && meta.countedForCheckpoint ? "+1/10 Checkpoint" : "Already counted";
            showToast(`Graded GOOD · 2/2 Mastered! (${cpTxt})`, "ok");
          } else {
            showToast("Graded GOOD · 1/2 toward Mastery (1 more Good or Easy to count)", "ok");
          }
        } else {
          showToast(`Graded ${g.toUpperCase()} · Mastery reset to 0/2 · Queued for 2× Recovery`, "warn");
        }
        syncHeaderMasteryPill();
      }, 60);
    });
  }

  window.SastrasvamPeak = {
    openCmdPalette,
    exportAnkiTsv,
    showToast,
    syncHeaderMasteryPill
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
