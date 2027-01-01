const STORAGE_KEY = "sastrasvam_mastery_v1";

let allDhatus = [];
let filteredDhatus = [];
let currentIndex = 0;
let isFlipped = false;
let currentMode = "flashcard";
let mastery = (() => { try { return JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}"); } catch (_) { return {}; } })();
function escHtml(s) {
  return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}
let currentMcqItem = null;

const el = (id) => document.getElementById(id);

function shuffle(arr) {
  const copy = [...arr];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

async function init() {
  try {
    const res = await fetch("/data/dhatus.json", { cache: "no-store" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    allDhatus = await res.json();
  } catch (err) {
    console.error("Failed to load data/dhatus.json:", err);
    el("front-dhatu").textContent = "Run via local server";
    return;
  }

  populateBatchFilter();
  bindEvents();
  applyFilters();
  updateMasterySummary();
}

function populateBatchFilter() {
  const batches = [...new Set(allDhatus.map((d) => d.batch))].sort((a, b) => a - b);
  const select = el("filter-batch");
  batches.forEach((b) => {
    const opt = document.createElement("option");
    opt.value = b;
    opt.textContent = `Batch ${b}`;
    select.appendChild(opt);
  });
}

function applyFilters() {
  const batch = el("filter-batch").value;
  const gana = el("filter-gana").value;
  const pada = el("filter-pada").value;

  filteredDhatus = allDhatus.filter((d) => {
    if (batch !== "all" && String(d.batch) !== batch) return false;
    if (gana !== "all" && String(d.gana) !== gana) return false;
    if (pada !== "all" && d.pada !== pada) return false;
    const qOnly = el("toggle-quoted");
    if (qOnly && qOnly.checked && !(d.examples && d.examples.length)) return false;
    return true;
  });

  currentIndex = 0;
  isFlipped = false;
  renderCurrentView();
}

function renderCurrentView() {
  if (currentMode === "flashcard") renderFlashcard();
  if (currentMode === "mcq") renderMcq();
  if (currentMode === "browse") renderBrowse();
}

function formatMeta(d) {
  const parts = [`${d.gana}${d.pada}`, d.it_status, d.karma];
  if (d.subgroup) parts.push(d.subgroup);
  return parts.join(" · ");
}

function resetRevealSections() {
  el("sec-examples").classList.add("hidden");
  el("sec-words").classList.add("hidden");
  el("btn-toggle-examples").classList.remove("open");
  el("btn-toggle-words").classList.remove("open");
  el("btn-toggle-examples").textContent = "Show Scriptural Usage";
  el("btn-toggle-words").textContent = "Show Derived Words";
}

function renderFlashcard() {
  resetRevealSections();
  const badge = el("card-status-badge");

  if (!filteredDhatus.length) {
    el("flashcard").dataset.cardId = "";
    el("card-counter").textContent = "0 / 0";
    badge.textContent = "—";
    badge.className = "status-badge";
    el("front-dhatu").textContent = "No matching dhātus";
    el("front-meta").textContent = "";
    el("front-meta").classList.add("hidden");
    el("card-front").classList.remove("hidden");
    el("card-back").classList.add("hidden");
    return;
  }

  const d = filteredDhatus[currentIndex];
  el("card-counter").textContent = `${currentIndex + 1} / ${filteredDhatus.length}`;
  if (window.SastrasvamAP && typeof window.SastrasvamAP.isCardMastered === "function") {
    const rec = window.SastrasvamAP.getState()?.decks?.dhatu?.srs?.[d.id];
    if (window.SastrasvamAP.isCardMastered(rec)) {
      badge.textContent = "Mastered";
      badge.className = "status-badge mastered";
    } else if (window.SastrasvamAP.getGoodStreak(rec) === 1) {
      badge.textContent = "Good 1/2";
      badge.className = "status-badge good1";
    } else if (rec) {
      badge.textContent = "Learning · 0/2";
      badge.className = "status-badge learning";
    } else {
      badge.textContent = "New";
      badge.className = "status-badge new";
    }
  } else {
    const apRec = window.SastrasvamAP?.getState?.()?.decks?.dhatu?.srs?.[d.id];
    const state = window.SastrasvamAP
      ? (window.SastrasvamAP.isCardMastered(apRec) ? "mastered" : (window.SastrasvamAP.getGoodStreak(apRec) === 1 ? "good1" : (apRec ? "learning" : "new")))
      : (mastery[d.id] || "new");
    badge.textContent = state === "mastered" ? "Mastered" : state === "learning" ? "Learning" : "New";
    badge.className = `status-badge ${state}`;
  }

  el("flashcard").dataset.cardId = d.id;
  el("front-dhatu").textContent = d.dhatu;
  el("front-meta").textContent = formatMeta(d);
  el("front-meta").classList.toggle("hidden", !el("toggle-meta").checked);

  el("back-dhatu").textContent = d.dhatu;
  el("back-meta").textContent = formatMeta(d);
  el("back-core").innerHTML = `<span class="sa">${escHtml(d.artha_sa)}</span> — ${escHtml(d.artha_en)} — <span class="sa">${escHtml(d.lat_3sg)}</span>`;
  const pNote = el("back-panini-note");
  if (pNote) {
    pNote.textContent = d.panini_note || "";
    pNote.classList.toggle("hidden", !d.panini_note);
  }
  el("btn-toggle-examples").classList.toggle("hidden", !(d.examples && d.examples.length));
  el("btn-toggle-words").classList.toggle("hidden", !(d.derived_words && d.derived_words.length));

  el("back-examples").innerHTML = (d.examples || [])
    .map(
      (ex) => `
      <div class="example-item">
        <div class="example-quote">${ex.quote_html}</div>
        <div class="example-source">${escHtml(ex.source)}</div>
        <div class="example-trans">${escHtml(ex.translation)}</div>
      </div>`
    )
    .join("");

  el("back-words").innerHTML = (d.derived_words || [])
    .map((w) => `<div class="word-pill"><strong>${escHtml(w.word)}</strong> <span>(${escHtml(w.meaning)})</span></div>`)
    .join("");

  el("card-front").classList.toggle("hidden", isFlipped);
  el("card-back").classList.toggle("hidden", !isFlipped);
}

function flipCard() {
  if (!filteredDhatus.length) return;
  if (window.getSelection && window.getSelection().toString().trim().length > 0) return;
  isFlipped = !isFlipped;
  el("card-front").classList.toggle("hidden", isFlipped);
  el("card-back").classList.toggle("hidden", !isFlipped);
}

function rateCard(status) {
  if (window.SastrasvamAP && typeof window.SastrasvamAP.gradeCard === "function") return;
  if (!filteredDhatus.length) return;
  const d = filteredDhatus[currentIndex];
  mastery[d.id] = status;
  localStorage.setItem(STORAGE_KEY, JSON.stringify(mastery));
  updateMasterySummary();
  nextCard();
}

window.SastrasvamShuffleDhatus = function () {
  if (!filteredDhatus.length) return;
  for (let i = filteredDhatus.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [filteredDhatus[i], filteredDhatus[j]] = [filteredDhatus[j], filteredDhatus[i]];
  }
  currentIndex = 0;
  isFlipped = false;
  renderFlashcard();
  window.SastrasvamAP?.renderInlineGradeBar?.("dhatu");
  window.SastrasvamVV?.syncAllDecorations?.();
};

function nextCard() {
  if (!filteredDhatus.length) return;
  currentIndex = (currentIndex + 1) % filteredDhatus.length;
  isFlipped = false;
  renderFlashcard();
}

function prevCard() {
  if (!filteredDhatus.length) return;
  currentIndex = (currentIndex - 1 + filteredDhatus.length) % filteredDhatus.length;
  isFlipped = false;
  renderFlashcard();
}

function updateMasterySummary() {
  if (window.SastrasvamAP && typeof window.SastrasvamAP.syncMasteryDisplays === "function") {
    window.SastrasvamAP.syncMasteryDisplays();
    return;
  }
  const count = allDhatus.filter((d) => mastery[d.id] === "mastered").length;
  const pill = el("mastery-summary");
  if (pill) {
    pill.classList.add("ap-mastery-pill");
    pill.innerHTML = `<span class="ap-mastery-count">${count} / ${allDhatus.length} Mastered</span><span class="ap-mastery-rule">1× Easy · 2× Good</span>`;
  }
}

/* MCQ Mode with Fixed Homophone / Same-Gaṇa Distractor Prioritization */
function renderMcq() {
  if (filteredDhatus.length < 2) {
    el("mcq-dhatu").textContent = "Need ≥ 2 dhātus";
    el("mcq-meta").textContent = "";
    el("mcq-options").innerHTML = "";
    el("mcq-feedback").textContent = "";
    el("btn-mcq-next").classList.add("hidden");
    return;
  }

  currentMcqItem = filteredDhatus[Math.floor(Math.random() * filteredDhatus.length)];
  el("mcq-dhatu").textContent = currentMcqItem.dhatu;
  el("mcq-meta").textContent = formatMeta(currentMcqItem);
  el("mcq-feedback").textContent = "";
  el("btn-mcq-next").classList.add("hidden");

  const others = allDhatus.filter((d) => d.id !== currentMcqItem.id);
  const traps = shuffle(others.filter((d) => d.dhatu === currentMcqItem.dhatu || d.gana === currentMcqItem.gana));
  const trapIds = new Set(traps.map((d) => d.id));
  const nonTraps = shuffle(others.filter((d) => !trapIds.has(d.id)));
  const distractors = window.SastrasvamDistinct
    ? window.SastrasvamDistinct.pickDistinct(others, currentMcqItem, 4, "dhatu_mcq", traps)
    : [...traps, ...nonTraps].slice(0, 4);
  const options = shuffle([currentMcqItem, ...distractors]);

  el("mcq-options").innerHTML = options
    .map(
      (opt) => `
      <button class="mcq-opt" data-id="${opt.id}">
        <span class="sa">${opt.lat_3sg}</span> — ${opt.artha_en} (<span class="sa">${opt.artha_sa}</span>)
      </button>`
    )
    .join("");

  document.querySelectorAll(".mcq-opt").forEach((btn) => {
    btn.addEventListener("click", () => handleMcqAnswer(btn));
  });
}

function handleMcqAnswer(selectedBtn) {
  const chosenId = selectedBtn.dataset.id;
  const isCorrect = chosenId === currentMcqItem.id;

  document.querySelectorAll(".mcq-opt").forEach((btn) => {
    btn.disabled = true;
    if (btn.dataset.id === currentMcqItem.id) btn.classList.add("correct");
    else if (btn === selectedBtn && !isCorrect) btn.classList.add("wrong");
  });

  const chosenObj = allDhatus.find((x) => x.id === chosenId) || null;
  if (window.SastrasvamExplain) {
    el("mcq-feedback").innerHTML = isCorrect
      ? `<strong>✓ Correct!</strong> ` + window.SastrasvamExplain.renderDiagnosticBox("", `${window.SastrasvamExplain.explainGanaRule(currentMcqItem)}. ${window.SastrasvamExplain.explainPadaRule(currentMcqItem)} ${window.SastrasvamExplain.explainItRule(currentMcqItem)}`)
      : window.SastrasvamExplain.explainDhatuWrong("meaning", currentMcqItem, chosenObj, selectedBtn.textContent);
  } else {
    el("mcq-feedback").textContent = isCorrect
      ? "Correct!"
      : `Correct answer: ${currentMcqItem.lat_3sg} — ${currentMcqItem.artha_en}`;
  }
  el("btn-mcq-next").classList.remove("hidden");
}

/* Browse Mode */
function normalizeSaSearch(str) {
  return str.toLowerCase().replace(/ष/g, "स").replace(/ण/g, "न").replace(/ष्ठ/g, "स्थ");
}

function renderBrowse() {
  const q = normalizeSaSearch(el("browse-search").value.trim());
  const list = filteredDhatus.filter((d) => {
    if (!q) return true;
    const blob = `${d.id} ${d.dhatu} ${d.artha_sa} ${d.artha_en} ${d.lat_3sg} ${d.subgroup || ""} ${(d.derived_words || []).map((w) => w.word).join(" ")}`.toLowerCase();
    return normalizeSaSearch(blob).includes(q);
  });

  el("browse-list").innerHTML = list
    .map(
      (d) => `
      <div class="browse-row">
        <div class="browse-left">
          <span class="browse-dhatu">${escHtml(d.dhatu)}</span>
          <span class="browse-lat">${escHtml(d.lat_3sg)}</span>
          <span>— ${escHtml(d.artha_en)}</span>
        </div>
        <div class="browse-right">${escHtml(formatMeta(d))}</div>
      </div>`
    )
    .join("");
}

function bindEvents() {
  el("flashcard").addEventListener("click", flipCard);
  el("btn-toggle-examples").addEventListener("click", (e) => {
    e.stopPropagation();
    const sec = el("sec-examples");
    const isOpen = !sec.classList.toggle("hidden");
    e.currentTarget.classList.toggle("open", isOpen);
    e.currentTarget.textContent = isOpen ? "Hide Scriptural Usage" : "Show Scriptural Usage";
  });
  el("btn-toggle-words").addEventListener("click", (e) => {
    e.stopPropagation();
    const sec = el("sec-words");
    const isOpen = !sec.classList.toggle("hidden");
    e.currentTarget.classList.toggle("open", isOpen);
    e.currentTarget.textContent = isOpen ? "Hide Derived Words" : "Show Derived Words";
  });
  el("btn-prev").addEventListener("click", prevCard);
  el("btn-next").addEventListener("click", nextCard);
  el("btn-mcq-next").addEventListener("click", renderMcq);
  el("browse-search").addEventListener("input", renderBrowse);

  ["filter-batch", "filter-gana", "filter-pada"].forEach((id) =>
    el(id).addEventListener("change", applyFilters)
  );
  el("toggle-meta").addEventListener("change", renderFlashcard);
  if (el("toggle-quoted")) el("toggle-quoted").addEventListener("change", applyFilters);

  document.querySelectorAll(".rate-btn").forEach((btn) =>
    btn.addEventListener("click", () => rateCard(btn.dataset.rate))
  );

  document.querySelectorAll(".mode-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      if (!btn.dataset.mode) return;
      document.querySelectorAll(".mode-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      currentMode = btn.dataset.mode;
      document.querySelectorAll(".view").forEach((v) => v.classList.add("hidden"));
      el(`view-${currentMode}`).classList.remove("hidden");
      renderCurrentView();
    });
  });

  document.addEventListener("keydown", (e) => {
    const tag = e.target.tagName;
    const fcView = el("view-flashcard");
    if (!fcView || fcView.classList.contains("hidden")) return;
    const anyModal = (el("ap-modal-backdrop") && !el("ap-modal-backdrop").classList.contains("hidden")) || (el("vs-backdrop") && !el("vs-backdrop").classList.contains("hidden")) || (el("pk-cmd-backdrop") && !el("pk-cmd-backdrop").classList.contains("hidden"));
    if (anyModal) return;
    if (currentMode !== "flashcard" || tag === "INPUT" || tag === "SELECT" || tag === "TEXTAREA") return;
    if (e.code === "Space" && document.activeElement && document.activeElement.tagName === "BUTTON") document.activeElement.blur();
    if (e.code === "Space") { e.preventDefault(); flipCard(); }
    if (e.code === "ArrowRight") nextCard();
    if (e.code === "ArrowLeft") prevCard();
    if (!window.SastrasvamAP) {
      if (e.key === "1") rateCard("learning");
      if (e.key === "2") rateCard("mastered");
    }
  });
}


/* Clean Path Routing (/dhatu, /tin, /sup, /krt, /taddhita) */
const SECTION_INFO = {
  home: { title: "Śāstrasvam — शास्त्रस्वम्", desc: "" },
  dhatu: { title: "Dhātus (धातवः)", desc: "" },
  tin: { title: "Tiṅ Pratyayas (तिङ्प्रत्ययाः)", desc: "All 10 Pāṇinian Lakāras, 18 Tiṅ Pratyayas, 10-Gaṇa paradigms, 65 flashcards & active conjugation drills." },
  sup: { title: "Sup Pratyayas (सुप्प्रत्ययाः)", desc: "20 complete nominal & pronominal declension tables, 21 Sup Pratyayas, Kāraka/Upapada rules & 65 flashcards." },
  krt: { title: "Kṛt Pratyayas (कृत्प्रत्ययाः)", desc: "4-way Present/Past/Future/General + 4 SK Prakaraṇas, 20×8 Matrix, 35 Kṛt Pratyayas, 22 Upasargas & 85 flashcards." },
  avyaya: { title: "Avyayas (अव्ययानि)", desc: "" },
  reader: { title: "Samāsa & Compound Lab (समासप्रकरणम्)", desc: "Interactive word-by-word verse decoder, Samāsa Lab & Root-Gap Finder." },
  sandhi: { title: "Pāṇinian Sandhi Workbench (सन्धिप्रकरणम्)", desc: "Interactive Sandhi-Viccheda, Sandhi-Yojana, live IAST typed recall & 22-Rule Matrix." },
  upasarga: { title: "22 Upasarga Combinator (उपसर्ग-धातुयोगः)", desc: "Interactive 22-Prādi × Dhātu semantic shift matrix & drill." },
  anvaya: { title: "Anvaya & Kāraka Syntax Lab (अन्वय-कारकम्)", desc: "Interactive prose-order builder, Kāraka role drill & 6-Kāraka Pāṇinian matrix." },
  sprints: { title: "Weakspot Pattern Sprints (दोषनिवारणाभ्यासः)", desc: "5-minute targeted micro-drills from your Error Log, homonym traps, Pada/Iṭ rules & listening recall." },
  taddhita: { title: "Taddhita Pratyayas (तद्धितप्रत्ययाः)", desc: "All 12 Siddhānta Kaumudī Prakaraṇas (Apatya to Samāsānta), 36 Taddhita Pratyayas, 40 derivation drills & 85 flashcards." }
};

function navigateSection(slug, push = true) {
  const cleanSlug = (slug || "").replace(/^\/|\/$/g, "");
  const key = SECTION_INFO[cleanSlug] ? cleanSlug : "home";
  const targetPath = key === "home" ? "/" : `/${key}`;
  if (push && window.location.pathname !== targetPath) {
    window.history.pushState({}, "", targetPath);
  }
  document.querySelectorAll(".nav-tab").forEach((t) =>
    t.classList.toggle("active", t.dataset.section === key)
  );
  const isHome = key === "home";
  const isDhatu = key === "dhatu";
  const isAvyaya = key === "avyaya";
  document.body.classList.toggle("is-home", isHome);

  const homeSec = el("section-home");
  const placeholder = el("section-placeholder");
  const avyayaSec = el("section-avyaya");
  document.querySelectorAll("main > *:not(#section-home):not(#section-placeholder):not(#section-avyaya):not(#ap-hud-root):not(#vs-utility-root)").forEach((node) => {
    if (isDhatu) {
      if (node.classList.contains("view")) {
        node.classList.toggle("hidden", node.id !== `view-${currentMode}`);
      } else {
        node.classList.remove("hidden");
      }
    } else {
      node.classList.add("hidden");
    }
  });
  if (homeSec) {
    homeSec.classList.toggle("hidden", !isHome);
    if (isHome && window.SastrasvamHome && typeof window.SastrasvamHome.renderHome === "function") {
      window.SastrasvamHome.renderHome();
    }
  }
  if (avyayaSec) {
    avyayaSec.classList.toggle("hidden", !isAvyaya);
    if (isAvyaya && typeof window.initAvyayaView === "function") {
      window.initAvyayaView();
    }
  }
  if (placeholder) {
    placeholder.classList.toggle("hidden", isHome || isDhatu || isAvyaya);
    if (!isHome && !isDhatu && !isAvyaya) {
      el("placeholder-title").textContent = SECTION_INFO[key].title;
      el("placeholder-desc").textContent = SECTION_INFO[key].desc;
    }
  }
  if (window.SastrasvamAP) {
    window.SastrasvamAP.renderHud?.();
    window.SastrasvamAP.syncMasteryDisplays?.();
    window.SastrasvamAP.renderLockOverlays?.();
  }
  if (window.SastrasvamGrammarDecks && !isHome && !isDhatu && !isAvyaya) {
    window.SastrasvamGrammarDecks.renderActiveModule?.();
  }
}
window.navigateSection = navigateSection;

function initRouter() {
  document.querySelectorAll(".nav-tab").forEach((tab) => {
    tab.addEventListener("click", () => navigateSection(tab.dataset.section, true));
  });
  const backBtn = el("btn-back-dhatu");
  if (backBtn) backBtn.addEventListener("click", () => navigateSection("dhatu", true));
  window.addEventListener("popstate", () => {
    const slug = window.location.pathname.replace(/^\/|\/$/g, "") || "home";
    navigateSection(slug, false);
  });
  const initialSlug = window.location.pathname.replace(/^\/|\/$/g, "") || "home";
  navigateSection(initialSlug, false);
}

init().then(initRouter);

window.SastrasvamJumpToDhatu = function (cardId) {
  if (!cardId || !allDhatus.length) return;
  const tab = document.querySelector('.nav-tab[data-section="dhatu"]');
  if (tab) tab.click();
  // Ensure flashcard mode is active
  const fcBtn = document.querySelector('.mode-btn[data-mode="flashcard"]');
  if (fcBtn) fcBtn.click();
  // Reset filters if card is filtered out
  let idx = filteredDhatus.findIndex((d) => d.id === cardId);
  if (idx === -1) {
    ["filter-batch", "filter-gana", "filter-pada"].forEach((fid) => {
      const s = el(fid);
      if (s) s.value = "all";
    });
    if (el("toggle-quoted")) el("toggle-quoted").checked = false;
    applyFilters();
    idx = filteredDhatus.findIndex((d) => d.id === cardId);
  }
  if (idx >= 0) {
    currentIndex = idx;
    isFlipped = false;
    renderFlashcard();
    window.SastrasvamAP?.renderInlineGradeBar?.("dhatu");
    window.SastrasvamVV?.syncAllDecorations?.();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }
};
