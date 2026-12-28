/* Śāstrasvam — Avyayas Module (/avyaya) */
(function () {
  const STORAGE_KEY = "sastrasvam_avyaya_mastered_v1";
  let allAvyayas = [];
  let filtered = [];
  let currentIdx = 0;
  let isFlipped = false;
  let currentMode = "flashcards";
  let loaded = false;
  let bound = false;

  let mcqCorrect = 0;
  let mcqTotal = 0;
  let mcqStreak = 0;
  let mcqAnswered = false;

  const $ = (id) => document.getElementById(id);
  const escHtml = (s) => String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

  function loadMastered() {
    try {
      return new Set(JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]"));
    } catch {
      return new Set();
    }
  }

  let masteredSet = loadMastered();

  function saveMastered() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify([...masteredSet]));
    updateMasteryPill();
  }

  function updateMasteryPill() {
    if (window.SastrasvamAP && typeof window.SastrasvamAP.syncMasteryDisplays === "function") {
      masteredSet = loadMastered();
      window.SastrasvamAP.syncMasteryDisplays();
      return;
    }
    const pill = $("avy-mastery-pill");
    if (pill) {
      pill.classList.add("ap-mastery-pill");
      pill.innerHTML = `<span class="ap-mastery-count">${masteredSet.size} / ${allAvyayas.length || 358} Mastered</span><span class="ap-mastery-rule">1× Easy · 2× Good</span>`;
    }
  }

  function normSearch(str) {
    return (str || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/ṁ|ṃ/g, "m")
      .replace(/ḥ/g, "h")
      .replace(/ṛ|ṝ/g, "r")
      .replace(/ś|ṣ/g, "s")
      .replace(/ṭ/g, "t")
      .replace(/ḍ/g, "d")
      .replace(/ṇ|ṅ|ñ/g, "n");
  }

  function getAksaraGroup(iast) {
    const s = normSearch(iast).trim();
    if (!s) return "vowels";
    const c = s[0];
    if ("aeiou".includes(c) || iast.startsWith("ṛ") || iast.startsWith("ā") || iast.startsWith("ī") || iast.startsWith("ū")) return "vowels";
    if ("kg".includes(c)) return "ka";
    if ("cj".includes(c)) return "ca";
    if ("tdn".includes(c)) return "ta";
    if ("pbm".includes(c)) return "pa";
    if ("yrlv".includes(c)) return "ya";
    return "sa";
  }

  function applyFilters() {
    const cat = $("avy-cat-filter").value;
    const grp = $("avy-group-filter").value;
    const qOnly = $("avy-toggle-quoted").checked;
    const uOnly = $("avy-toggle-unmastered").checked;

    filtered = allAvyayas.filter((item) => {
      if (cat !== "all" && item.category !== cat) return false;
      if (grp !== "all" && getAksaraGroup(item.iast) !== grp) return false;
      if (qOnly && !(item.examples && item.examples.length)) return false;
      if (uOnly && (window.SastrasvamAP ? window.SastrasvamAP.isCardMastered(window.SastrasvamAP.getState()?.decks?.avyaya?.srs?.[item.id]) : masteredSet.has(item.id))) return false;
      return true;
    });

    const ordEl = $("avy-order-filter");
    const ord = ordEl ? ordEl.value : (localStorage.getItem("sastrasvam_avyaya_order_v1") || "alpha_sa");
    if (ord === "alpha_sa") {
      filtered.sort((a, b) => (a.alpha_rank || a.num || 0) - (b.alpha_rank || b.num || 0));
    } else if (ord === "alpha_rev") {
      filtered.sort((a, b) => (b.alpha_rank || b.num || 0) - (a.alpha_rank || a.num || 0));
    } else if (ord === "category") {
      filtered.sort((a, b) => (a.category || "").localeCompare(b.category || "") || ((a.alpha_rank || a.num || 0) - (b.alpha_rank || b.num || 0)));
    } else if (ord === "quoted_alpha") {
      filtered.sort((a, b) => ((b.examples?.length ? 1 : 0) - (a.examples?.length ? 1 : 0)) || ((a.alpha_rank || a.num || 0) - (b.alpha_rank || b.num || 0)));
    } else if (ord === "alpha_az") {
      filtered.sort((a, b) => normSearch(a.iast).localeCompare(normSearch(b.iast), "en"));
    }

    currentIdx = 0;
    isFlipped = false;
    if (currentMode === "flashcards") renderFlashcard();
    else if (currentMode === "mcq") renderMcq();
    else renderBrowse();
  }

  function resetReveal() {
    const sec = $("avy-sec-examples");
    const btn = $("avy-btn-toggle-examples");
    if (sec) sec.classList.add("hidden");
    if (btn) {
      btn.classList.remove("open");
      btn.textContent = "Show Scriptural Usage";
    }
  }

  function renderFlashcard() {
    resetReveal();
    const front = $("avy-card-front");
    const back = $("avy-card-back");
    const counter = $("avy-counter");

    if (!filtered.length) {
      $("avy-card").dataset.cardId = "";
      counter.textContent = "0 matching Avyayas";
      front.classList.remove("hidden");
      back.classList.add("hidden");
      $("avy-front-tags").classList.add("hidden");
      $("avy-front-word").textContent = "—";
      $("avy-front-iast").textContent = "No Avyayas match your current filters.";
      return;
    }

    if (currentIdx >= filtered.length) currentIdx = 0;
    if (currentIdx < 0) currentIdx = filtered.length - 1;
    const item = filtered[currentIdx];
    $("avy-card").dataset.cardId = item.id;

    counter.textContent = `Card ${currentIdx + 1} of ${filtered.length} (#${item.num})`;

    const showTags = $("avy-toggle-tags").checked;
    const tagsEl = $("avy-front-tags");
    tagsEl.textContent = `${item.category_en} · ${item.category_sa}`;
    tagsEl.classList.toggle("hidden", !showTags);
    $("avy-front-word").textContent = item.avyaya;
    $("avy-front-iast").textContent = item.iast;

    $("avy-back-word").textContent = item.avyaya;
    $("avy-back-iast").textContent = item.iast;
    $("avy-back-meta").textContent = `#${item.num} · ${item.category_en} (${item.category_sa})`;
    $("avy-back-core").innerHTML =
      `<span class="sa">${item.artha_sa}</span> — ${item.artha_en}` +
      `<span class="avy-core-sa-iast">(${item.artha_sa_iast})</span>`;

    const pNote = $("avy-panini-note");
    if (item.panini_note) {
      pNote.textContent = item.panini_note;
      pNote.classList.remove("hidden");
    } else {
      pNote.textContent = "";
      pNote.classList.add("hidden");
    }

    const exBtn = $("avy-btn-toggle-examples");
    const exList = $("avy-back-examples");
    if (item.examples && item.examples.length) {
      exBtn.classList.remove("hidden");
      exList.innerHTML = item.examples
        .map(
          (ex) => `
          <div class="example-item">
            <div class="example-quote sa">${ex.quote_html}</div>
            <div class="example-source">${escHtml(ex.source)}</div>
            <div class="example-translation">${escHtml(ex.translation)}</div>
          </div>`
        )
        .join("");
    } else {
      exBtn.classList.add("hidden");
      exList.innerHTML = "";
    }

    const masterBtn = $("avy-btn-master");
    const isMastered = masteredSet.has(item.id);
    masterBtn.classList.toggle("mastered", isMastered);
    masterBtn.textContent = isMastered ? "✓ Mastered" : "Mark Mastered";

    front.classList.toggle("hidden", isFlipped);
    back.classList.toggle("hidden", !isFlipped);
  }

  function flipCard() {
    if (!filtered.length) return;
    if (window.getSelection && window.getSelection().toString().trim().length > 0) return;
    isFlipped = !isFlipped;
    $("avy-card-front").classList.toggle("hidden", isFlipped);
    $("avy-card-back").classList.toggle("hidden", !isFlipped);
  }

  function shortMeaning(item) {
    const en = item.artha_en.length > 95 ? item.artha_en.slice(0, 92) + "…" : item.artha_en;
    return `${item.artha_sa} — ${en}`;
  }

  function renderMcq() {
    mcqAnswered = false;
    const fb = $("avy-mcq-feedback");
    fb.classList.add("hidden");
    const optsWrap = $("avy-mcq-options");

    if (filtered.length < 4) {
      $("avy-mcq-word").textContent = "—";
      $("avy-mcq-iast").textContent = "Need at least 4 Avyayas in the current filter for MCQ Drill.";
      optsWrap.innerHTML = "";
      return;
    }

    const target = filtered[Math.floor(Math.random() * filtered.length)];
    $("avy-mcq-meta").textContent = `${target.category_en} · #${target.num}`;
    $("avy-mcq-word").textContent = target.avyaya;
    $("avy-mcq-iast").textContent = target.iast;

    const pool = allAvyayas.filter((x) => x.id !== target.id && x.artha_en !== target.artha_en);
    const distractors = [];
    const usedEn = new Set([target.artha_en]);
    while (distractors.length < 3 && pool.length) {
      const pick = pool.splice(Math.floor(Math.random() * pool.length), 1)[0];
      if (!usedEn.has(pick.artha_en)) {
        usedEn.add(pick.artha_en);
        distractors.push(pick);
      }
    }

    const choices = [target, ...distractors].sort(() => Math.random() - 0.5);
    optsWrap.innerHTML = "";
    choices.forEach((choice) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "avy-mcq-opt";
      btn.innerHTML = shortMeaning(choice);
      btn.addEventListener("click", () => {
        if (mcqAnswered) return;
        mcqAnswered = true;
        mcqTotal++;
        const isRight = choice.id === target.id;
        if (isRight) {
          mcqCorrect++;
          mcqStreak++;
          btn.classList.add("correct");
        } else {
          mcqStreak = 0;
          btn.classList.add("wrong");
          optsWrap.querySelectorAll(".avy-mcq-opt").forEach((b, i) => {
            if (choices[i].id === target.id) b.classList.add("correct");
          });
        }
        optsWrap.querySelectorAll(".avy-mcq-opt").forEach((b) => (b.disabled = true));
        $("avy-mcq-score").textContent = `Score: ${mcqCorrect} / ${mcqTotal} · Streak: ${mcqStreak}`;
        if (!isRight && window.SastrasvamExplain) {
          fb.innerHTML = window.SastrasvamExplain.explainAvyayaWrong("meaning", target, choice, shortMeaning(choice));
        } else {
          fb.innerHTML = `<strong>${isRight ? "✓ Correct!" : "✗ Incorrect."}</strong> ` +
            `<span class="sa">${target.avyaya}</span> (${target.iast}): <span class="sa">${target.artha_sa}</span> — ${target.artha_en}` +
            (target.panini_note ? `<br><em>${target.panini_note}</em>` : "");
        }
        fb.classList.remove("hidden");
      });
      optsWrap.appendChild(btn);
    });
  }

  function renderBrowse() {
    const qRaw = ($("avy-browse-search").value || "").trim();
    const q = normSearch(qRaw);
    const list = filtered.filter((item) => {
      if (!q) return true;
      const blob = `${item.avyaya} ${item.iast} ${item.artha_sa} ${item.artha_sa_iast} ${item.artha_en} ${item.category_en} ${item.category_sa}`;
      return normSearch(blob).includes(q) || blob.includes(qRaw);
    });

    $("avy-browse-count").textContent = `${list.length} Avyayas`;
    const grid = $("avy-browse-grid");
    grid.innerHTML = "";

    const frag = document.createDocumentFragment();
    list.forEach((item) => {
      const card = document.createElement("div");
      const _apM = window.SastrasvamAP ? window.SastrasvamAP.isCardMastered(window.SastrasvamAP.getState()?.decks?.avyaya?.srs?.[item.id]) : masteredSet.has(item.id); card.className = "avy-browse-item" + (_apM ? " mastered" : "");
      card.innerHTML = `
        <div class="avy-browse-head">
          <span class="avy-browse-word sa">${item.avyaya}</span>
          <span class="avy-browse-iast">${item.iast} · #${item.num}</span>
        </div>
        <div class="avy-browse-sa sa">${item.artha_sa}</div>
        <div class="avy-browse-en">${item.artha_en}</div>
        <div class="avy-badge-row">
          <span class="avy-mini-badge">${item.category_en}</span>
          ${item.examples && item.examples.length ? `<span class="avy-mini-badge">${item.examples.length} quote${item.examples.length > 1 ? "s" : ""}</span>` : ""}
        </div>`;
      card.addEventListener("click", () => {
        const idxInFiltered = filtered.findIndex((x) => x.id === item.id);
        if (idxInFiltered >= 0) {
          currentIdx = idxInFiltered;
          isFlipped = false;
          switchMode("flashcards");
        }
      });
      frag.appendChild(card);
    });
    grid.appendChild(frag);
  }

  function switchMode(mode) {
    currentMode = mode;
    document.querySelectorAll(".avy-mode-btn").forEach((b) =>
      b.classList.toggle("active", b.dataset.avyMode === mode)
    );
    $("avy-view-flashcards").classList.toggle("hidden", mode !== "flashcards");
    $("avy-view-mcq").classList.toggle("hidden", mode !== "mcq");
    $("avy-view-browse").classList.toggle("hidden", mode !== "browse");

    if (mode === "flashcards") renderFlashcard();
    else if (mode === "mcq") renderMcq();
    else renderBrowse();
  }

  function bindEvents() {
    if (bound) return;
    bound = true;

    document.querySelectorAll(".avy-mode-btn").forEach((btn) => {
      btn.addEventListener("click", () => switchMode(btn.dataset.avyMode));
    });

    const ordSel = $("avy-order-filter");
    if (ordSel) {
      ordSel.value = localStorage.getItem("sastrasvam_avyaya_order_v1") || "alpha_sa";
      ordSel.addEventListener("change", () => {
        localStorage.setItem("sastrasvam_avyaya_order_v1", ordSel.value);
        applyFilters();
      });
    }
    $("avy-cat-filter").addEventListener("change", applyFilters);
    $("avy-group-filter").addEventListener("change", applyFilters);
    $("avy-toggle-tags").addEventListener("change", renderFlashcard);
    $("avy-toggle-quoted").addEventListener("change", applyFilters);
    $("avy-toggle-unmastered").addEventListener("change", applyFilters);

    $("avy-card").addEventListener("click", flipCard);
    $("avy-btn-toggle-examples").addEventListener("click", (e) => {
      e.stopPropagation();
      const sec = $("avy-sec-examples");
      const isOpen = !sec.classList.toggle("hidden");
      e.currentTarget.classList.toggle("open", isOpen);
      e.currentTarget.textContent = isOpen ? "Hide Scriptural Usage" : "Show Scriptural Usage";
    });

    $("avy-btn-prev").addEventListener("click", () => {
      if (!filtered.length) return;
      currentIdx = (currentIdx - 1 + filtered.length) % filtered.length;
      isFlipped = false;
      renderFlashcard();
    });

    $("avy-btn-next").addEventListener("click", () => {
      if (!filtered.length) return;
      currentIdx = (currentIdx + 1) % filtered.length;
      isFlipped = false;
      renderFlashcard();
    });

    $("avy-btn-shuffle").addEventListener("click", () => {
      for (let i = filtered.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [filtered[i], filtered[j]] = [filtered[j], filtered[i]];
      }
      currentIdx = 0;
      isFlipped = false;
      renderFlashcard();
    });

    $("avy-btn-master").addEventListener("click", () => {
      if (window.SastrasvamAP) return;
      if (!filtered.length) return;
      const item = filtered[currentIdx];
      if (masteredSet.has(item.id)) masteredSet.delete(item.id);
      else masteredSet.add(item.id);
      saveMastered();
      if ($("avy-toggle-unmastered").checked) applyFilters();
      else renderFlashcard();
    });

    $("avy-mcq-next").addEventListener("click", renderMcq);
    $("avy-browse-search").addEventListener("input", renderBrowse);

    document.addEventListener("keydown", (e) => {
      const sec = $("section-avyaya");
      if (!sec || sec.classList.contains("hidden")) return;
      if (document.activeElement && ["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName)) return;
      const anyModal = ($("ap-modal-backdrop") && !$("ap-modal-backdrop").classList.contains("hidden")) || ($("vs-backdrop") && !$("vs-backdrop").classList.contains("hidden")) || ($("pk-cmd-backdrop") && !$("pk-cmd-backdrop").classList.contains("hidden"));
      if (anyModal) return;
      if (currentMode !== "flashcards") return;
      if (e.code === "Space") {
        e.preventDefault();
        flipCard();
      } else if (e.code === "ArrowRight") {
        $("avy-btn-next").click();
      } else if (e.code === "ArrowLeft") {
        $("avy-btn-prev").click();
      }
    });
  }

  window.initAvyayaView = async function initAvyayaView() {
    bindEvents();
    if (!loaded) {
      try {
        if (window.SastrasvamCache) {
          allAvyayas = await window.SastrasvamCache.getAvyayas();
        } else {
          const res = await fetch("/data/avyayas.json");
          if (!res.ok) throw new Error(`HTTP ${res.status}`);
          allAvyayas = await res.json();
        }
        loaded = true;
        updateMasteryPill();
        applyFilters();
      } catch (err) {
        $("avy-front-word").textContent = "Error";
        $("avy-front-iast").textContent = `Could not load /data/avyayas.json (${err.message})`;
      }
    } else {
      updateMasteryPill();
    }
  };

  if (window.location.pathname.replace(/^\/|\/$/g, "") === "avyaya") {
    window.initAvyayaView();
  }
})();
