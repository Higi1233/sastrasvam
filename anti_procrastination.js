/* =========================================================================
 * Śāstrasvam — Anti-Procrastination Architecture (v1.0)
 * =========================================================================
 * - 10-Card Good/Easy Checkpoint Gate -> Compulsory 15-Q, 4-Heart Multi-Format Exam
 * - Mandatory 2x Recovery Queue for Again / Hard / Exam Misses (2 consecutive passes)
 * - Intricate Day+1 & Day+3 Error Log Graduation System + Leech Detection & Forensics
 * - Exclusive Milestone Gates at 25% / 50% / 75% / 100% (Śāstra Comprehension Exam;
 *   skips standard checkpoint on milestone cycles to prevent double-testing)
 * - Full SM-2 Spaced Repetition Scheduler (Again / Hard / Good / Easy)
 * - Works seamlessly on both /dhatu (1,142 Dhātus) and /avyaya (358 Avyayas)
 * ========================================================================= */
(function () {
  const STORAGE_KEY = "sastrasvam_ap_v1";
  const CHECKPOINT_TARGET = 10;
  const EXAM_Q_COUNT = 15;
  const EXAM_HEARTS = 4;
  const MILESTONE_Q_COUNT = 10;
  const MILESTONE_PCTS = [25, 50, 75, 100];

  const ALL_DECKS = ["dhatu", "avyaya", "tin", "sup", "krt", "taddhita"];
  const DECK_LABELS = { dhatu: "Dhātus", avyaya: "Avyayas", tin: "Tiṅ", sup: "Sup", krt: "Kṛt", taddhita: "Taddhita" };
  const datasets = { dhatu: [], avyaya: [], tin: [], sup: [], krt: [], taddhita: [] };
  const maps = {
    dhatuById: new Map(),
    dhatuByKey: new Map(),
    avyayaById: new Map(),
    avyayaByIast: new Map(),
    avyayaByWord: new Map(),
    grammarById: new Map(),
  };

  let activeDeck = "dhatu";
  let lastFlipTs = 0;
  let modalSession = null; // holds active exam / recovery / error / srs session

  /* -------------------- Date & Storage Utilities -------------------- */
  function todayKey(offsetDays = 0) {
    const d = new Date();
    d.setHours(12, 0, 0, 0);
    d.setDate(d.getDate() + offsetDays);
    const y = d.getFullYear();
    const m = String(d.getMonth() + 1).padStart(2, "0");
    const day = String(d.getDate()).padStart(2, "0");
    return `${y}-${m}-${day}`;
  }

  function daysBetween(dateA, dateB) {
    const a = new Date(dateA + "T12:00:00");
    const b = new Date(dateB + "T12:00:00");
    return Math.round((b - a) / 86400000);
  }

  function defaultDeckState() {
    return {
      checkpointCount: 0,
      checkpointCards: [],
      pendingCheckpoint: false,
      pendingMilestone: null,
      milestonesCleared: [],
      recoveryQueue: {},
      errorLog: {},
      srs: {},
      examsPassed: 0,
      examsFailed: 0,
      totalGraduated: 0,
    };
  }

  function loadState() {
    try {
      const raw = JSON.parse(localStorage.getItem(STORAGE_KEY) || "null");
      if (raw && raw.decks && raw.decks.dhatu && raw.decks.avyaya) {
        for (const dk of ALL_DECKS) {
          if (!raw.decks[dk]) raw.decks[dk] = defaultDeckState();
        }
        return raw;
      }
    } catch (_) {}
    return {
      version: 1,
      discipline: {
        streak: 0,
        lastStudyDate: null,
        todayDate: todayKey(),
        todayGoodEasy: 0,
        totalReviews: 0,
      },
      decks: {
        dhatu: defaultDeckState(),
        avyaya: defaultDeckState(),
        tin: defaultDeckState(),
        sup: defaultDeckState(),
        krt: defaultDeckState(),
        taddhita: defaultDeckState(),
      },
    };
  }

  function sanitizeAllDecks(st) {
    if (!st || !st.decks) return st;
    for (const dk of ALL_DECKS) {
      if (!st.decks[dk]) st.decks[dk] = defaultDeckState();
      const ds = st.decks[dk];
      ds.srs = ds.srs || {};
      ds.checkpointCards = Array.isArray(ds.checkpointCards) ? ds.checkpointCards : [];
      // One-time clean migration of legacy native mastered cards into SM-2 single source of truth
      if ((dk === "dhatu" || dk === "avyaya") && !ds._legacyMigrated) {
        try {
          if (dk === "dhatu") {
            const raw = JSON.parse(localStorage.getItem("sastrasvam_mastery_v1") || "{}");
            for (const [cid, val] of Object.entries(raw || {})) {
              if (val === "mastered" && !ds.srs[cid]) {
                ds.srs[cid] = { reps: 2, interval: 6, ef: 2.5, dueDate: todayKey(6), lastGrade: "good", lapses: 0, totalReviews: 2, goodStreak: 2, mastered: true };
              }
            }
          } else if (dk === "avyaya") {
            const raw = JSON.parse(localStorage.getItem("sastrasvam_avyaya_mastered_v1") || "[]");
            if (Array.isArray(raw)) {
              for (const cid of raw) {
                if (!ds.srs[cid]) {
                  ds.srs[cid] = { reps: 2, interval: 6, ef: 2.5, dueDate: todayKey(6), lastGrade: "good", lapses: 0, totalReviews: 2, goodStreak: 2, mastered: true };
                }
              }
            }
          }
        } catch (_) {}
        ds._legacyMigrated = true;
      }
      // Deduplicate checkpointCards and remove any unmastered (e.g. 1/2-Good) cards from active cycle
      const seen = new Set();
      const cleaned = [];
      for (const cid of ds.checkpointCards) {
        if (!cid || seen.has(cid)) continue;
        seen.add(cid);
        if (!ds.pendingCheckpoint && !isCardMastered(ds.srs[cid])) continue;
        cleaned.push(cid);
      }
      ds.checkpointCards = cleaned;
      if (!ds.pendingCheckpoint) {
        ds.checkpointCount = cleaned.length;
      }
    }
    return st;
  }

  let state = sanitizeAllDecks(loadState());

  function saveState() {
    const t = todayKey();
    if (state.discipline.todayDate !== t) {
      state.discipline.todayDate = t;
      state.discipline.todayGoodEasy = 0;
    }
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (_) {}
    try { window.SastrasvamWC?.checkDailyGoalCelebration?.(); } catch (_) {}
    try { window.SastrasvamCloud?.scheduleAutoSync?.(); } catch (_) {}
  }

  function recordDailyActivity(isGoodOrEasy) {
    const t = todayKey();
    const d = state.discipline;
    if (d.todayDate !== t) {
      d.todayDate = t;
      d.todayGoodEasy = 0;
    }
    if (d.lastStudyDate !== t) {
      if (d.lastStudyDate === todayKey(-1)) d.streak += 1;
      else d.streak = 1;
      d.lastStudyDate = t;
    }
    d.totalReviews += 1;
    d.dailyLog = d.dailyLog || {};
    d.dailyLog[t] = (d.dailyLog[t] || 0) + 1;
    if (isGoodOrEasy) d.todayGoodEasy += 1;
  }

  function escapeHtml(s) {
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

  function getDeckCard(deck, id) {
    if (deck === "dhatu") return maps.dhatuById.get(id);
    if (deck === "avyaya") return maps.avyayaById.get(id);
    return maps.grammarById.get(id);
  }

  function cardDisplayHead(deck, card) {
    if (!card) return { main: "—", sub: "", meaning: "" };
    if (deck === "dhatu") {
      return {
        main: card.dhatu,
        sub: `${card.iast ? card.iast + " · " : ""}${card.gana}${card.pada} · ${card.it_status} · ${card.lat_3sg}`,
        meaning: `${card.artha_sa} — ${card.artha_en}`,
      };
    }
    return {
      main: card.avyaya,
      sub: `${card.iast} · ${card.category_en}`,
      meaning: `${card.artha_sa} — ${card.artha_en}`,
    };
  }

  /* -------------------- Unified Mastery Rule (1x Easy or 2x Good; Hard/Again -> 0/2) -------------------- */
  function isCardMastered(rec) {
    if (!rec) return false;
    if (typeof rec.mastered === "boolean") return rec.mastered;
    // Backward-compatible migration for pre-patch SM-2 records
    if (rec.lastGrade === "again" || rec.lastGrade === "hard") return false;
    if (rec.lastGrade === "easy" && rec.reps >= 1) return true;
    if (rec.lastGrade === "good" && rec.reps >= 2) return true;
    return false;
  }

  function getGoodStreak(rec) {
    if (!rec) return 0;
    if (typeof rec.goodStreak === "number") return rec.goodStreak;
    if (rec.lastGrade === "again" || rec.lastGrade === "hard") return 0;
    if (rec.lastGrade === "easy" && rec.reps >= 1) return 2;
    if (rec.lastGrade === "good") return Math.min(2, rec.reps || 0);
    return 0;
  }

  function getMasteredCount(deck) {
    const srs = state.decks[deck]?.srs || {};
    return Object.values(srs).filter((rec) => isCardMastered(rec)).length;
  }

  function syncNativeMastery(deck) {
    const srs = state.decks[deck]?.srs || {};
    if (deck === "dhatu") {
      try {
        const out = {};
        for (const [id, rec] of Object.entries(srs)) {
          out[id] = isCardMastered(rec) ? "mastered" : "learning";
        }
        localStorage.setItem("sastrasvam_mastery_v1", JSON.stringify(out));
      } catch (_) {}
    } else if (deck === "avyaya") {
      try {
        const masteredIds = Object.entries(srs)
          .filter(([_, rec]) => isCardMastered(rec))
          .map(([id]) => id);
        localStorage.setItem("sastrasvam_avyaya_mastered_v1", JSON.stringify(masteredIds));
      } catch (_) {}
    }
  }

  function syncMasteryDisplays() {
    const rawSlug = window.location.pathname.replace(/^\/|\/$/g, "");
    const isHomeRoute = !rawSlug || rawSlug === "home";
    const deck = ALL_DECKS.includes(rawSlug) ? rawSlug : "dhatu";
    const dhMastered = getMasteredCount("dhatu");
    const dhTotal = datasets.dhatu.length || 1142;
    const avMastered = getMasteredCount("avyaya");
    const avTotal = datasets.avyaya.length || 358;

    const topPill = document.getElementById("mastery-summary");
    if (topPill) {
      const defaults = { dhatu: 1142, avyaya: 358, tin: 65, sup: 65, krt: 85, taddhita: 85 };
      topPill.classList.add("ap-mastery-pill");
      if (isHomeRoute) {
        const totalM = ALL_DECKS.reduce((acc, dk) => acc + getMasteredCount(dk), 0);
        const totalCards = ALL_DECKS.reduce((acc, dk) => acc + (datasets[dk]?.length || defaults[dk] || 0), 0);
        topPill.innerHTML = `<span class="ap-mastery-count">${totalM} / ${totalCards.toLocaleString()} Mastered</span><span class="ap-mastery-rule">All 6 Modules</span>`;
      } else {
        const m = getMasteredCount(deck);
        const tot = datasets[deck]?.length || defaults[deck] || 65;
        topPill.innerHTML = `<span class="ap-mastery-count">${m} / ${tot} Mastered</span><span class="ap-mastery-rule">1× Easy · 2× Good</span>`;
      }
      topPill.title = "Mastery rule (all decks): 1× Easy or 2× Good (Hard/Again resets to 0/2) · Click to inspect";
      topPill.onclick = () => {
        if (window.SastrasvamSuite) window.SastrasvamSuite.openMasteryInspector(deck);
      };
    }

    const avyPill = document.getElementById("avy-mastery-pill");
    if (avyPill) {
      avyPill.classList.add("ap-mastery-pill");
      avyPill.innerHTML = `<span class="ap-mastery-count">${avMastered} / ${avTotal} Mastered</span><span class="ap-mastery-rule">1× Easy · 2× Good</span>`;
      avyPill.title = "Mastery rule (all decks): 1× Easy or 2× Good (Hard/Again resets to 0/2) · Click to inspect";
      avyPill.onclick = () => {
        if (window.SastrasvamSuite) window.SastrasvamSuite.openMasteryInspector("avyaya");
      };
    }

    // Update Dhātu flashcard status badge (top right of card)
    const dhBadge = document.getElementById("card-status-badge");
    const dhCard = identifyDisplayedDhatu();
    if (dhBadge && dhCard) {
      const rec = state.decks.dhatu?.srs?.[dhCard.id];
      if (isCardMastered(rec)) {
        dhBadge.textContent = "Mastered";
        dhBadge.className = "status-badge mastered";
      } else if (getGoodStreak(rec) === 1) {
        dhBadge.textContent = "Good 1/2";
        dhBadge.className = "status-badge good1";
      } else if (rec) {
        dhBadge.textContent = "Learning · 0/2";
        dhBadge.className = "status-badge learning";
      } else {
        dhBadge.textContent = "New";
        dhBadge.className = "status-badge new";
      }
    }
  }

  /* -------------------- SM-2 Algorithm & Intervals -------------------- */
  function computeNextSrs(prev, grade) {
    const prevGoodStreak = getGoodStreak(prev);
    const prevMastered = isCardMastered(prev);
    const rec = prev
      ? { ...prev }
      : { reps: 0, interval: 0, ef: 2.5, dueDate: todayKey(), lastGrade: null, lapses: 0, totalReviews: 0, goodStreak: 0, mastered: false };
    rec.totalReviews += 1;
    rec.lastGrade = grade;

    if (grade === "again") {
      rec.reps = 0;
      rec.interval = 0;
      rec.lapses += 1;
      rec.ef = Math.max(1.3, Number((rec.ef - 0.2).toFixed(2)));
      rec.dueDate = todayKey(0);
      rec.goodStreak = 0;
      rec.mastered = false;
    } else if (grade === "hard") {
      rec.reps = Math.max(1, rec.reps);
      rec.interval = rec.reps <= 1 ? 1 : Math.max(1, Math.round(rec.interval * 1.2));
      rec.ef = Math.max(1.3, Number((rec.ef - 0.14).toFixed(2)));
      rec.dueDate = todayKey(rec.interval);
      rec.goodStreak = 0;
      rec.mastered = false;
    } else if (grade === "good") {
      rec.reps += 1;
      if (rec.reps === 1) rec.interval = 1;
      else if (rec.reps === 2) rec.interval = 6;
      else rec.interval = Math.max(2, Math.round(rec.interval * rec.ef));
      rec.dueDate = todayKey(rec.interval);
      rec.goodStreak = prevGoodStreak + 1;
      rec.mastered = prevMastered || rec.goodStreak >= 2;
    } else if (grade === "easy") {
      rec.reps += 1;
      if (rec.reps === 1) rec.interval = 4;
      else if (rec.reps === 2) rec.interval = 10;
      else rec.interval = Math.max(4, Math.round(rec.interval * rec.ef * 1.3));
      rec.ef = Math.min(3.0, Number((rec.ef + 0.1).toFixed(2)));
      rec.dueDate = todayKey(rec.interval);
      rec.goodStreak = Math.max(2, prevGoodStreak + 1);
      rec.mastered = true;
    }
    return rec;
  }

  function previewIntervalLabel(prev, grade) {
    if (grade === "again") return "2× Rec + Day+1";
    const next = computeNextSrs(prev, grade);
    if (grade === "hard") return `${next.interval}d + 2× Rec`;
    return `${next.interval}d`;
  }

  /* -------------------- Error Log & Recovery Operations -------------------- */
  function logError(deck, cardId, reason, mistakeType, confusedWithLabel) {
    const ds = state.decks[deck];
    const nowIso = new Date().toISOString();
    const existing = ds.errorLog[cardId];
    if (!existing) {
      ds.errorLog[cardId] = {
        id: cardId,
        stage: 0, // 0 = awaits Day+1, 1 = awaits Day+3, 2 = graduated
        dueDate: todayKey(1),
        errorCount: 1,
        relapseCount: 0,
        leech: false,
        mistakeTypes: { [mistakeType || reason]: 1 },
        confusedWith: confusedWithLabel ? [confusedWithLabel] : [],
        lastErrorAt: nowIso,
        history: [{ date: todayKey(), event: reason, detail: confusedWithLabel || mistakeType || "" }],
      };
    } else {
      if (existing.stage === 2) existing.relapseCount += 1;
      existing.stage = 0;
      existing.dueDate = todayKey(1);
      existing.errorCount += 1;
      existing.leech = existing.errorCount >= 4 || existing.relapseCount >= 2;
      const mKey = mistakeType || reason;
      existing.mistakeTypes[mKey] = (existing.mistakeTypes[mKey] || 0) + 1;
      if (confusedWithLabel && !existing.confusedWith.includes(confusedWithLabel)) {
        existing.confusedWith.push(confusedWithLabel);
        if (existing.confusedWith.length > 5) existing.confusedWith.shift();
      }
      existing.lastErrorAt = nowIso;
      existing.history.push({ date: todayKey(), event: reason, detail: confusedWithLabel || mKey });
      if (existing.history.length > 20) existing.history.shift();
    }
  }

  function enqueueRecovery(deck, cardId, reason) {
    const ds = state.decks[deck];
    ds.recoveryQueue[cardId] = {
      id: cardId,
      remaining: 2,
      attempts: (ds.recoveryQueue[cardId]?.attempts || 0),
      lastFormat: null,
      reason: reason || "miss",
    };
  }

  function getDueErrorIds(deck) {
    const ds = state.decks[deck];
    const t = todayKey();
    return Object.values(ds.errorLog)
      .filter((e) => e.stage < 2 && e.dueDate <= t)
      .sort((a, b) => (a.dueDate < b.dueDate ? -1 : b.errorCount - a.errorCount))
      .map((e) => e.id);
  }

  function getPendingErrorIds(deck) {
    const ds = state.decks[deck];
    const t = todayKey();
    return Object.values(ds.errorLog)
      .filter((e) => e.stage < 2 && e.dueDate > t)
      .map((e) => e.id);
  }

  function getRecoveryIds(deck) {
    const ds = state.decks[deck];
    return Object.values(ds.recoveryQueue)
      .filter((r) => r.remaining > 0)
      .map((r) => r.id);
  }

  function getSrsDueIds(deck) {
    const ds = state.decks[deck];
    const t = todayKey();
    return Object.entries(ds.srs)
      .filter(([_, rec]) => rec.reps > 0 && rec.dueDate <= t)
      .map(([id]) => id);
  }

  /* -------------------- Milestone Calculation -------------------- */
  function getMilestoneInfo(deck) {
    const ds = state.decks[deck];
    const masteredIds = Object.entries(ds.srs)
      .filter(([_, rec]) => isCardMastered(rec))
      .map(([id]) => id);

    const count = masteredIds.length;
    if (deck === "dhatu") {
      // Phase 1: Scriptural & Epic Mastery Tier (300); Phase 2: Full Pāṇinian Core (1,142)
      const total = count < 300 ? 300 : Math.max(datasets.dhatu.length, 1142);
      const tierPrefix = total === 300 ? "tier300" : "full";
      const pct = Math.min(100, Math.floor((count / total) * 100));
      let nextMilestone = null;
      for (const m of MILESTONE_PCTS) {
        if (!ds.milestonesCleared.includes(`${tierPrefix}_${m}`)) {
          nextMilestone = m;
          break;
        }
      }
      return { count, total, pct, tierPrefix, nextMilestone, tierLabel: total === 300 ? "300 Scriptural Core" : `${total} Full Core` };
    } else if (deck === "avyaya") {
      const total = Math.max(datasets.avyaya.length, 358);
      const tierPrefix = "avy358";
      const pct = Math.min(100, Math.floor((count / total) * 100));
      let nextMilestone = null;
      for (const m of MILESTONE_PCTS) {
        if (!ds.milestonesCleared.includes(`${tierPrefix}_${m}`)) {
          nextMilestone = m;
          break;
        }
      }
      return { count, total, pct, tierPrefix, nextMilestone, tierLabel: `${total} Avyayas` };
    } else {
      const total = Math.max(datasets[deck]?.length || 0, (deck === "krt" || deck === "taddhita") ? 85 : 65);
      const tierPrefix = `${deck}_${total}`;
      const pct = Math.min(100, Math.floor((count / total) * 100));
      let nextMilestone = null;
      for (const m of MILESTONE_PCTS) {
        if (!ds.milestonesCleared.includes(`${tierPrefix}_${m}`)) {
          nextMilestone = m;
          break;
        }
      }
      return { count, total, pct, tierPrefix, nextMilestone, tierLabel: `${total} ${DECK_LABELS[deck] || deck}` };
    }
  }

  function checkMilestoneTrigger(deck) {
    const ds = state.decks[deck];
    const mi = getMilestoneInfo(deck);
    if (mi.nextMilestone !== null && mi.pct >= mi.nextMilestone) {
      return { pct: mi.nextMilestone, key: `${mi.tierPrefix}_${mi.nextMilestone}`, label: mi.tierLabel };
    }
    return null;
  }

  /* -------------------- Priority Gate Evaluator -------------------- */
  function getActiveGate(deck) {
    const ds = state.decks[deck];
    const dueErr = getDueErrorIds(deck);
    if (dueErr.length > 0) {
      return {
        type: "error_due",
        title: `Due Error Log Gate (${dueErr.length} Card${dueErr.length > 1 ? "s" : ""})`,
        desc: `You have ${dueErr.length} Error Log card(s) due today for Day+1 / Day+3 graduation. Clear them to unlock new flashcards.`,
        cta: `Clear Error Log (${dueErr.length} Due)`,
        count: dueErr.length,
      };
    }
    const recIds = getRecoveryIds(deck);
    if (recIds.length > 0 && (ds.pendingCheckpoint === false || ds.checkpointCount === 0 || recIds.length >= 3)) {
      // Note: right after a checkpoint exam OR if >=3 unrecovered misses pile up OR after clearing checkpoint, enforce 2x Recovery!
      // Actually: if pendingCheckpoint is NOT active yet, let user finish the 10-card batch OR clear recovery immediately after checkpoint.
      // Wait: if they just finished a checkpoint exam and missed cards, pendingCheckpoint is false so recovery fires immediately!
      if (!ds.pendingCheckpoint && !ds.pendingMilestone) {
        // Trigger mandatory 2x recovery immediately if triggered after an exam or error miss, or when >= 3 cards pile up
        const hasExamOrErrMiss = Object.values(ds.recoveryQueue).some(
          (r) => r.remaining > 0 && (r.reason === "exam_miss" || r.reason === "error_miss" || r.reason === "milestone_miss")
        );
        if (hasExamOrErrMiss || recIds.length >= 3) {
          return {
            type: "recovery",
            title: `Mandatory 2× Recovery Gate (${recIds.length} Card${recIds.length > 1 ? "s" : ""})`,
            desc: `Every Again, Hard, or missed card must achieve 2 consecutive correct recall passes before resuming new cards.`,
            cta: `Start 2× Recovery (${recIds.length})`,
            count: recIds.length,
          };
        }
      }
    }
    if (ds.pendingMilestone) {
      const savedMs = getSavedExamSession(deck, "milestone");
      const msCta = savedMs
        ? `Resume ${ds.pendingMilestone.pct}% Milestone Exam (Q${savedMs.index + 1}/${savedMs.questions.length} · ${savedMs.hearts}♥)`
        : `Take ${ds.pendingMilestone.pct}% Milestone Exam`;
      return {
        type: "milestone",
        title: `Exclusive ${ds.pendingMilestone.pct}% Milestone Śāstra Exam`,
        desc: savedMs
          ? `Milestone exam paused at Question ${savedMs.index + 1} of ${savedMs.questions.length} (${savedMs.correct} correct, ${savedMs.hearts}♥ left). Resume right where you left off!`
          : `You reached ${ds.pendingMilestone.pct}% of ${ds.pendingMilestone.label}! To prevent double-testing, the standard 10-card checkpoint is skipped in favor of this Compulsory 4-Heart Śāstra Comprehension Exam.`,
        cta: msCta,
      };
    }
    if (ds.pendingCheckpoint) {
      const savedCp = getSavedExamSession(deck, "checkpoint");
      const cpCta = savedCp
        ? `Resume 4-Heart Exam (Q${savedCp.index + 1}/${savedCp.questions.length} · ${savedCp.hearts}♥)`
        : `Start 4-Heart Exam (${EXAM_Q_COUNT} Qs)`;
      return {
        type: "checkpoint",
        title: `Compulsory 10-Card Checkpoint Exam`,
        desc: savedCp
          ? `Exam paused at Question ${savedCp.index + 1} of ${savedCp.questions.length} (${savedCp.correct} correct, ${savedCp.hearts}♥ left). Resume right where you left off!`
          : `You mastered ${CHECKPOINT_TARGET} new cards! Pass this ${EXAM_Q_COUNT}-question, ${EXAM_HEARTS}-heart multi-format exam to unlock your next 10 cards.`,
        cta: cpCta,
      };
    }
    return null;
  }

  /* -------------------- Core Grading Handler -------------------- */
  let lastGradeMeta = null;

  function isLegacyNativeMastered(deck, cardId) {
    try {
      if (deck === "dhatu") {
        const raw = JSON.parse(localStorage.getItem("sastrasvam_mastery_v1") || "{}");
        return raw && raw[cardId] === "mastered";
      }
      if (deck === "avyaya") {
        const raw = JSON.parse(localStorage.getItem("sastrasvam_avyaya_mastered_v1") || "[]");
        return Array.isArray(raw) && raw.includes(cardId);
      }
    } catch (_) {}
    return false;
  }

  function wasCardMasteredBeforeGrade(deck, cardId, prev) {
    if (prev) return isCardMastered(prev);
    return isLegacyNativeMastered(deck, cardId);
  }

  function gradeCard(deck, cardId, grade) {
    if (!cardId) return;
    const gate = getActiveGate(deck);
    if (gate) {
      renderHud();
      renderLockOverlays();
      return false;
    }

    const ds = state.decks[deck];
    const prev = ds.srs[cardId];
    const wasAlreadyMastered = wasCardMasteredBeforeGrade(deck, cardId, prev);
    ds.srs[cardId] = computeNextSrs(prev, grade);
    const isNowMastered = isCardMastered(ds.srs[cardId]);
    const newlyMastered = !wasAlreadyMastered && isNowMastered;

    const isGoodEasy = grade === "good" || grade === "easy";
    recordDailyActivity(isGoodEasy);

    let countedForCheckpoint = false;
    if (grade === "again" || grade === "hard") {
      // If card was counted earlier in this same uncompleted cycle, remove it so checkpointCount stays exact
      const cpIdx = ds.checkpointCards.indexOf(cardId);
      if (cpIdx >= 0 && !ds.pendingCheckpoint) {
        ds.checkpointCards.splice(cpIdx, 1);
        ds.checkpointCount = ds.checkpointCards.length;
      }
      enqueueRecovery(deck, cardId, `flashcard_${grade}`);
      logError(deck, cardId, `flashcard_${grade}`, grade === "again" ? "blackout" : "hesitation", null);
      window.SastrasvamWC?.sfx?.miss?.();
    } else if (newlyMastered) {
      // STRICT RULE (VakYatra / VerbaVia parity): ONLY cards newly crossing into Mastered
      // (2nd Good or 1st Easy) count +1/10 toward the 15-Q Checkpoint Exam!
      if (!ds.checkpointCards.includes(cardId)) {
        ds.checkpointCards.push(cardId);
        ds.checkpointCount = ds.checkpointCards.length;
        countedForCheckpoint = true;
      }

      if (ds.checkpointCount >= CHECKPOINT_TARGET) {
        // Check Exclusive Milestone Gate first (skips standard checkpoint to avoid double-testing!)
        const ms = checkMilestoneTrigger(deck);
        if (ms) {
          ds.pendingMilestone = ms;
          ds.pendingCheckpoint = false;
        } else {
          ds.pendingCheckpoint = true;
        }
      }
      window.SastrasvamWC?.sfx?.mastered?.();
    } else {
      // Either 1st Good (1/2 toward Mastery, not yet mastered) OR reviewing an already-mastered card:
      // NEVER increments the 15-Q Checkpoint counter!
      window.SastrasvamWC?.sfx?.good?.();
    }

    lastGradeMeta = {
      deck,
      cardId,
      grade,
      wasAlreadyMastered,
      isNowMastered,
      newlyMastered,
      countedForCheckpoint,
      ts: Date.now(),
    };

    syncNativeMastery(deck);
    saveState();
    hideLegacyRatingButtons();
    renderHud();
    renderLockOverlays();
    syncMasteryDisplays();
    renderInlineGradeBar("dhatu");
    renderInlineGradeBar("avyaya");

    // Advance card if no gate just locked the deck (grammar decks advance themselves)
    const locked = !!getActiveGate(deck);
    if (!locked && (deck === "dhatu" || deck === "avyaya")) {
      advanceFlashcard(deck);
    }
    return !locked;
  }

  function advanceFlashcard(deck) {
    if (deck === "avyaya") {
      const btn = document.getElementById("avy-btn-next");
      if (btn) btn.click();
      return;
    }
    const nextBtn =
      document.getElementById("btn-next") ||
      document.getElementById("next-btn") ||
      Array.from(document.querySelectorAll("#view-flashcard button")).find((b) => /next/i.test(b.textContent || ""));
    if (nextBtn) nextBtn.click();
  }

  /* -------------------- Multi-Format Question Generator -------------------- */
  function pickDistractors(deck, target, count, keyFn) {
    const pool = datasets[deck];
    const targetKey = keyFn(target);
    const sameBucket = [];
    const otherBucket = [];
    for (const c of pool) {
      if (c.id === target.id) continue;
      if (keyFn(c) === targetKey) continue;
      const sameGroup =
        deck === "dhatu"
          ? c.gana === target.gana || (c.dhatu[0] === target.dhatu[0])
          : c.category === target.category || ((c.iast || "")[0] === (target.iast || "")[0]);
      if (sameGroup) sameBucket.push(c);
      else otherBucket.push(c);
    }
    const combined = shuffle(sameBucket).concat(shuffle(otherBucket));
    const chosen = [];
    const used = new Set([targetKey]);
    for (const c of combined) {
      const k = keyFn(c);
      if (!used.has(k)) {
        used.add(k);
        chosen.push(c);
        if (chosen.length === count) break;
      }
    }
    return chosen;
  }

  function findClozeExample(card) {
    if (!card || !Array.isArray(card.examples)) return null;
    return card.examples.find((ex) => ex && typeof ex.quote_html === "string" && ex.quote_html.includes("<u>")) || null;
  }

  function buildClozeFromQuote(quoteHtml) {
    if (!quoteHtml || !quoteHtml.includes("<u>")) return null;
    const cloze = quoteHtml.replace(/<u>.*?<\/u>/g, '<span style="color:#e0a952;font-weight:700">[ ____ ]</span>');
    return cloze;
  }

  function buildQuestion(deck, card, forcedFormat = null) {
    const hasQuote = !!findClozeExample(card);
    let formats;
    if (deck === "dhatu") {
      formats = ["meaning", "reverse", "lat_form", "gana_pada"];
      if (hasQuote) formats.push("cloze");
    } else if (deck === "avyaya") {
      formats = ["meaning", "reverse", "category"];
      if (hasQuote) formats.push("cloze");
    } else {
      formats = ["meaning", "reverse"];
      if (hasQuote) formats.push("cloze");
    }
    const fmt = forcedFormat && formats.includes(forcedFormat) ? forcedFormat : formats[Math.floor(Math.random() * formats.length)];

    if (deck === "dhatu") {
      if (fmt === "meaning") {
        const dists = pickDistractors("dhatu", card, 3, (c) => `${c.artha_sa}|${c.artha_en}`);
        const opts = shuffle([card, ...dists]).map((c) => ({
          id: c.id,
          isCorrect: c.id === card.id,
          label: `${c.artha_sa} — ${c.artha_en}`,
          html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(c.artha_en)}`,
        }));
        return {
          cardId: card.id,
          format: "meaning",
          badge: "Dhātu → Meaning",
          promptMain: `<span class="sa">${escapeHtml(card.dhatu)}</span>`,
          promptSub: `${card.iast ? card.iast + " · " : ""}${card.gana}${card.pada} · ${card.it_status} · ${card.lat_3sg}`,
          options: opts,
          explanation: `<span class="sa">${escapeHtml(card.dhatu)}</span> (${card.gana}${card.pada}): <span class="sa">${escapeHtml(card.artha_sa)}</span> — ${escapeHtml(card.artha_en)} (<span class="sa">${escapeHtml(card.lat_3sg)}</span>)`,
        };
      }
      if (fmt === "reverse") {
        const dists = pickDistractors("dhatu", card, 3, (c) => `${c.dhatu}|${c.gana}${c.pada}`);
        const opts = shuffle([card, ...dists]).map((c) => ({
          id: c.id,
          isCorrect: c.id === card.id,
          label: `${c.dhatu} (${c.gana}${c.pada})`,
          html: `<span class="sa">${escapeHtml(c.dhatu)}</span> <span style="opacity:.75">(${c.gana}${c.pada} · ${escapeHtml(c.lat_3sg)})</span>`,
        }));
        return {
          cardId: card.id,
          format: "reverse",
          badge: "Meaning → Dhātu (Reverse Recall)",
          promptMain: `<span class="sa">${escapeHtml(card.artha_sa)}</span>`,
          promptSub: escapeHtml(card.artha_en),
          options: opts,
          explanation: `Root: <span class="sa">${escapeHtml(card.dhatu)}</span> (${card.gana}${card.pada}, ${card.it_status}) → <span class="sa">${escapeHtml(card.lat_3sg)}</span>`,
        };
      }
      if (fmt === "lat_form") {
        const dists = pickDistractors("dhatu", card, 3, (c) => c.lat_3sg);
        const opts = shuffle([card, ...dists]).map((c) => ({
          id: c.id,
          isCorrect: c.id === card.id,
          label: c.lat_3sg,
          html: `<span class="sa">${escapeHtml(c.lat_3sg)}</span>`,
        }));
        return {
          cardId: card.id,
          format: "form",
          badge: "Laṭ 3rd Singular (तिङन्त)",
          promptMain: `<span class="sa">${escapeHtml(card.dhatu)}</span> <span style="font-size:1rem;opacity:.7">(${card.gana}${card.pada})</span>`,
          promptSub: `Meaning: ${escapeHtml(card.artha_en)} — Select the Pāṇinian Laṭ 3rd Sg. form:`,
          options: opts,
          explanation: `<span class="sa">${escapeHtml(card.dhatu)}</span> (${card.gana}${card.pada}) conjugates as <span class="sa">${escapeHtml(card.lat_3sg)}</span>.`,
        };
      }
      if (fmt === "gana_pada") {
        const correctTag = `Gaṇa ${card.gana} · ${card.pada === "P" ? "Parasmaipada (P)" : card.pada === "A" ? "Ātmanepada (A)" : "Ubhayapada (U)"} · ${card.it_status}`;
        const dists = pickDistractors("dhatu", card, 3, (c) => `${c.gana}|${c.pada}|${c.it_status}`);
        const opts = shuffle([card, ...dists]).map((c) => {
          const lbl = `Gaṇa ${c.gana} · ${c.pada === "P" ? "Parasmaipada (P)" : c.pada === "A" ? "Ātmanepada (A)" : "Ubhayapada (U)"} · ${c.it_status}`;
          return { id: c.id, isCorrect: c.id === card.id, label: lbl, html: escapeHtml(lbl) };
        });
        return {
          cardId: card.id,
          format: "gana",
          badge: "Gaṇa, Pada & Iṭ Classification",
          promptMain: `<span class="sa">${escapeHtml(card.dhatu)}</span> — <span class="sa">${escapeHtml(card.lat_3sg)}</span>`,
          promptSub: `(${escapeHtml(card.artha_en)}) — Identify its Pāṇinian classification:`,
          options: opts,
          explanation: `<span class="sa">${escapeHtml(card.dhatu)}</span> is ${escapeHtml(correctTag)}.`,
        };
      }
      // cloze
      const ex = findClozeExample(card) || card.examples[0];
      const clozeHtml = buildClozeFromQuote(ex.quote_html);
      const dists = pickDistractors("dhatu", card, 3, (c) => c.dhatu);
      const opts = shuffle([card, ...dists]).map((c) => ({
        id: c.id,
        isCorrect: c.id === card.id,
        label: `${c.dhatu} (${c.artha_en})`,
        html: `<span class="sa">${escapeHtml(c.dhatu)}</span> (${c.gana}${c.pada}) — ${escapeHtml(c.artha_en)}`,
      }));
      return {
        cardId: card.id,
        format: "cloze",
        badge: "Scriptural Context Cloze",
        promptMain: `<span class="sa" style="font-size:1.25rem">${clozeHtml}</span>`,
        promptSub: `${escapeHtml(ex.source)}<br><em>${escapeHtml(ex.translation)}</em>`,
        options: opts,
        explanation: `Full verse: <span class="sa">${ex.quote_html}</span> — Root: <span class="sa">${escapeHtml(card.dhatu)}</span> (${card.gana}${card.pada}).`,
      };
    } else if (deck !== "avyaya") {
      // Grammar deck formats (tin, sup, krt, taddhita)
      const lbl = DECK_LABELS[deck] || deck;
      if (fmt === "meaning") {
        const dists = pickDistractors(deck, card, 3, (c) => c.artha_en);
        const opts = shuffle([card, ...dists]).map((c) => {
          const shortEn = c.artha_en.length > 95 ? c.artha_en.slice(0, 92) + "…" : c.artha_en;
          return { id: c.id, isCorrect: c.id === card.id, label: `${c.artha_sa} — ${shortEn}`, html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(shortEn)}` };
        });
        return {
          cardId: card.id, format: "meaning", badge: `${lbl} → Rule & Meaning`,
          promptMain: `<span class="sa">${escapeHtml(card.head)}</span>`,
          promptSub: `${escapeHtml(card.iast)} · ${escapeHtml(card.category)}`,
          options: opts,
          explanation: `<span class="sa">${escapeHtml(card.head)}</span>: <span class="sa">${escapeHtml(card.artha_sa)}</span> — ${escapeHtml(card.artha_en)} (${escapeHtml(card.panini_note)})`,
        };
      }
      if (fmt === "reverse") {
        const dists = pickDistractors(deck, card, 3, (c) => c.head);
        const opts = shuffle([card, ...dists]).map((c) => ({
          id: c.id, isCorrect: c.id === card.id, label: `${c.head} (${c.iast})`,
          html: `<span class="sa">${escapeHtml(c.head)}</span> <span style="opacity:.75">(${escapeHtml(c.iast)})</span>`,
        }));
        return {
          cardId: card.id, format: "reverse", badge: `Rule → ${lbl} (Reverse Recall)`,
          promptMain: `<span class="sa">${escapeHtml(card.artha_sa)}</span>`,
          promptSub: escapeHtml(card.artha_en.slice(0, 130)),
          options: opts,
          explanation: `<span class="sa">${escapeHtml(card.head)}</span> (${escapeHtml(card.panini_note)})`,
        };
      }
      const ex = findClozeExample(card) || card.examples[0];
      const clozeHtml = buildClozeFromQuote(ex.quote_html);
      const dists = pickDistractors(deck, card, 3, (c) => c.head);
      const opts = shuffle([card, ...dists]).map((c) => ({
        id: c.id, isCorrect: c.id === card.id, label: `${c.head} (${c.iast})`,
        html: `<span class="sa">${escapeHtml(c.head)}</span> — ${escapeHtml(c.artha_en.slice(0, 55))}`,
      }));
      return {
        cardId: card.id, format: "cloze", badge: `${lbl} Scriptural Cloze`,
        promptMain: `<span class="sa" style="font-size:1.25rem">${clozeHtml}</span>`,
        promptSub: `${escapeHtml(ex.source)}<br><em>${escapeHtml(ex.translation)}</em>`,
        options: opts,
        explanation: `Full verse: <span class="sa">${ex.quote_html}</span> — <span class="sa">${escapeHtml(card.head)}</span> (${escapeHtml(card.panini_note)})`,
      };
    } else {
      // Avyaya formats
      if (fmt === "meaning") {
        const dists = pickDistractors("avyaya", card, 3, (c) => c.artha_en);
        const opts = shuffle([card, ...dists]).map((c) => {
          const shortEn = c.artha_en.length > 90 ? c.artha_en.slice(0, 87) + "…" : c.artha_en;
          return {
            id: c.id,
            isCorrect: c.id === card.id,
            label: `${c.artha_sa} — ${shortEn}`,
            html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(shortEn)}`,
          };
        });
        return {
          cardId: card.id,
          format: "meaning",
          badge: "Avyaya → Meaning",
          promptMain: `<span class="sa">${escapeHtml(card.avyaya)}</span>`,
          promptSub: `${escapeHtml(card.iast)} · ${escapeHtml(card.category_en)}`,
          options: opts,
          explanation: `<span class="sa">${escapeHtml(card.avyaya)}</span> (${escapeHtml(card.iast)}): <span class="sa">${escapeHtml(card.artha_sa)}</span> — ${escapeHtml(card.artha_en)}`,
        };
      }
      if (fmt === "reverse") {
        const dists = pickDistractors("avyaya", card, 3, (c) => c.iast);
        const opts = shuffle([card, ...dists]).map((c) => ({
          id: c.id,
          isCorrect: c.id === card.id,
          label: `${c.avyaya} (${c.iast})`,
          html: `<span class="sa">${escapeHtml(c.avyaya)}</span> <span style="opacity:.75">(${escapeHtml(c.iast)})</span>`,
        }));
        const shortEn = card.artha_en.length > 130 ? card.artha_en.slice(0, 127) + "…" : card.artha_en;
        return {
          cardId: card.id,
          format: "reverse",
          badge: "Meaning → Avyaya (Reverse Recall)",
          promptMain: `<span class="sa">${escapeHtml(card.artha_sa)}</span>`,
          promptSub: escapeHtml(shortEn),
          options: opts,
          explanation: `Avyaya: <span class="sa">${escapeHtml(card.avyaya)}</span> (${escapeHtml(card.iast)}).`,
        };
      }
      if (fmt === "category") {
        const allCats = [
          { k: "time", l: "Time · कालवाचकाः" },
          { k: "place", l: "Place & Direction · स्थानदिग्वाचकाः" },
          { k: "manner", l: "Manner, Degree & Measure · रीतिपरिमाणवाचकाः" },
          { k: "conj", l: "Conjunctions & Prepositions · संयोजकोपपदाः" },
          { k: "neg_q", l: "Negation, Emphasis & Question · निषेधावधारणप्रश्नाः" },
          { k: "voc_rit", l: "Vocatives, Interjections & Ritual · सम्बोधनविस्मयमन्त्राः" },
        ];
        const correctCat = allCats.find((x) => x.k === card.category) || allCats[0];
        const others = shuffle(allCats.filter((x) => x.k !== correctCat.k)).slice(0, 3);
        const opts = shuffle([correctCat, ...others]).map((c) => ({
          id: c.k,
          isCorrect: c.k === correctCat.k,
          label: c.l,
          html: escapeHtml(c.l),
        }));
        return {
          cardId: card.id,
          format: "category",
          badge: "Semantic Category Classification",
          promptMain: `<span class="sa">${escapeHtml(card.avyaya)}</span> <span style="font-size:1rem;opacity:.7">(${escapeHtml(card.iast)})</span>`,
          promptSub: `Meaning: ${escapeHtml(card.artha_en.slice(0, 95))} — Select its Avyaya category:`,
          options: opts,
          explanation: `<span class="sa">${escapeHtml(card.avyaya)}</span> belongs to ${escapeHtml(correctCat.l)}.`,
        };
      }
      // cloze
      const ex = findClozeExample(card) || card.examples[0];
      const clozeHtml = buildClozeFromQuote(ex.quote_html);
      const dists = pickDistractors("avyaya", card, 3, (c) => c.iast);
      const opts = shuffle([card, ...dists]).map((c) => ({
        id: c.id,
        isCorrect: c.id === card.id,
        label: `${c.avyaya} (${c.iast})`,
        html: `<span class="sa">${escapeHtml(c.avyaya)}</span> (${escapeHtml(c.iast)}) — ${escapeHtml(c.artha_en.slice(0, 50))}`,
      }));
      return {
        cardId: card.id,
        format: "cloze",
        badge: "Scriptural Context Cloze",
        promptMain: `<span class="sa" style="font-size:1.25rem">${clozeHtml}</span>`,
        promptSub: `${escapeHtml(ex.source)}<br><em>${escapeHtml(ex.translation)}</em>`,
        options: opts,
        explanation: `Full verse: <span class="sa">${ex.quote_html}</span> — Avyaya: <span class="sa">${escapeHtml(card.avyaya)}</span> (${escapeHtml(card.iast)}).`,
      };
    }
  }

  /* -------------------- Exam & Session Persistence (No Reset on Close/Refresh) -------------------- */
  const SESSION_STORE_KEY = "sastrasvam_ap_sessions_v1";
  const PERSISTED_KINDS = new Set(["checkpoint", "milestone", "recovery", "error_due", "srs_due"]);

  function readSessionStore() {
    try {
      const raw = JSON.parse(localStorage.getItem(SESSION_STORE_KEY) || "{}");
      if (raw && typeof raw === "object" && raw.sessions && typeof raw.sessions === "object") {
        return raw;
      }
    } catch (_) {}
    return { sessions: {}, activeOpen: null };
  }

  function writeSessionStore(store) {
    try {
      localStorage.setItem(SESSION_STORE_KEY, JSON.stringify(store));
    } catch (_) {}
  }

  function sessionKey(deck, kind) {
    return `${deck}::${kind}`;
  }

  function isSessionInProgress(s) {
    if (!s || !PERSISTED_KINDS.has(s.kind)) return false;
    if (s.kind === "checkpoint" || s.kind === "milestone") {
      if (!Array.isArray(s.questions) || !s.questions.length) return false;
      if (s.hearts <= 0) return false;
      if (s.index >= s.questions.length) return false;
      return true;
    }
    if (s.kind === "recovery") {
      return getRecoveryIds(s.deck).length > 0;
    }
    if (s.kind === "error_due" || s.kind === "srs_due") {
      return Array.isArray(s.queue) && s.index < s.queue.length;
    }
    return false;
  }

  function saveActiveExamSession(s, markOpen = true) {
    if (!s || !PERSISTED_KINDS.has(s.kind)) return;
    const store = readSessionStore();
    const k = sessionKey(s.deck, s.kind);
    if (!isSessionInProgress(s)) {
      delete store.sessions[k];
      if (store.activeOpen && store.activeOpen.key === k) store.activeOpen = null;
      writeSessionStore(store);
      return;
    }
    store.sessions[k] = { ...s, savedAt: Date.now() };
    if (markOpen) {
      store.activeOpen = { key: k, deck: s.deck, kind: s.kind, updatedAt: Date.now() };
    }
    writeSessionStore(store);
  }

  function clearSavedExamSession(deck, kind) {
    const store = readSessionStore();
    const k = sessionKey(deck, kind);
    delete store.sessions[k];
    if (store.activeOpen && store.activeOpen.key === k) store.activeOpen = null;
    writeSessionStore(store);
  }

  function clearAllSavedSessionsForDeck(deck) {
    const store = readSessionStore();
    Object.keys(store.sessions).forEach((k) => {
      if (k.startsWith(`${deck}::`)) delete store.sessions[k];
    });
    if (store.activeOpen && store.activeOpen.deck === deck) store.activeOpen = null;
    writeSessionStore(store);
  }

  function markActiveOpenClosed() {
    const store = readSessionStore();
    if (store.activeOpen) {
      store.activeOpen = null;
      writeSessionStore(store);
    }
  }

  function getSavedExamSession(deck, kind) {
    const store = readSessionStore();
    const s = store.sessions[sessionKey(deck, kind)];
    if (!s || !isSessionInProgress(s)) return null;
    const ds = state.decks[deck];
    if (!ds) return null;
    if (kind === "checkpoint" && !ds.pendingCheckpoint) return null;
    if (kind === "milestone" && !ds.pendingMilestone) return null;
    if (kind === "error_due") {
      const rem = (s.queue || []).slice(s.index).filter((id) => {
        const e = ds.errorLog[id];
        return e && e.stage < 2 && e.dueDate && e.dueDate <= todayKey();
      });
      if (!rem.length) return null;
    }
    return s;
  }

  function resumeBannerHtml(s) {
    if (!s || !s._resumed) return "";
    const pos =
      s.kind === "checkpoint" || s.kind === "milestone"
        ? `Question ${s.index + 1} / ${s.questions.length}`
        : s.kind === "recovery"
          ? `${getRecoveryIds(s.deck).length} card(s) left`
          : `Item ${s.index + 1} / ${s.queue.length}`;
    return `<div style="margin-bottom:0.75rem;padding:0.5rem 0.75rem;border-radius:9px;background:rgba(16,185,129,0.12);border:1px solid rgba(16,185,129,0.35);color:#6ee7b7;font-size:0.8rem;display:flex;justify-content:space-between;align-items:center;gap:0.5rem;flex-wrap:wrap">
      <span>↩ Resumed from <strong>${pos}</strong> — progress auto-saves after every answer.</span>
    </div>`;
  }

  function tryAutoRestoreOpenSession() {
    const store = readSessionStore();
    const open = store.activeOpen;
    if (!open || !open.deck || !open.kind) return false;
    const saved = getSavedExamSession(open.deck, open.kind);
    if (!saved) {
      markActiveOpenClosed();
      return false;
    }
    if (open.kind === "checkpoint") startCheckpointExam(open.deck);
    else if (open.kind === "milestone") startMilestoneExam(open.deck);
    else if (open.kind === "recovery") startRecoverySession(open.deck);
    else if (open.kind === "error_due") startErrorLogSession(open.deck);
    else if (open.kind === "srs_due") startSrsDueSession(open.deck);
    else return false;
    if (window.SastrasvamToast) {
      const lbl =
        saved.kind === "checkpoint" || saved.kind === "milestone"
          ? `Question ${saved.index + 1} of ${saved.questions.length}`
          : "where you left off";
      window.SastrasvamToast(`Exam auto-resumed at ${lbl}`, "ok");
    }
    return true;
  }

  function isApExamActivelyOpen() {
    const bd = document.getElementById("ap-modal-backdrop");
    return !!(bd && !bd.classList.contains("hidden") && modalSession && isSessionInProgress(modalSession));
  }

  window.addEventListener("beforeunload", (e) => {
    if (isApExamActivelyOpen()) {
      saveActiveExamSession(modalSession, true);
      e.preventDefault();
      e.returnValue = "";
    }
  });
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "hidden" && isApExamActivelyOpen()) {
      saveActiveExamSession(modalSession, true);
    }
  });
  window.addEventListener("pagehide", () => {
    if (isApExamActivelyOpen()) {
      saveActiveExamSession(modalSession, true);
    }
  });

  /* -------------------- Session Launchers -------------------- */
  function startCheckpointExam(deck, forceNew = false) {
    if (!forceNew) {
      const saved = getSavedExamSession(deck, "checkpoint");
      if (saved) {
        modalSession = { ...saved, _resumed: true };
        saveActiveExamSession(modalSession, true);
        openModal();
        renderModalSession();
        return;
      }
    }
    const ds = state.decks[deck];
    const recent = ds.checkpointCards.map((id) => getDeckCard(deck, id)).filter(Boolean);
    const srsStudied = Object.keys(ds.srs)
      .filter((id) => !ds.checkpointCards.includes(id))
      .map((id) => getDeckCard(deck, id))
      .filter(Boolean);
    const errCards = Object.keys(ds.errorLog)
      .map((id) => getDeckCard(deck, id))
      .filter(Boolean);

    const questions = [];
    // 1. All 10 cards from this cycle (primary test)
    const fmtCycle = deck === "dhatu" ? ["meaning", "reverse", "lat_form", "gana_pada", "cloze"] : ["meaning", "reverse", "category", "cloze"];
    recent.forEach((c, i) => {
      questions.push(buildQuestion(deck, c, fmtCycle[i % fmtCycle.length]));
    });
    // 2. Remaining 5 questions from Error Log / prior SRS / second-format test on recent cards
    const extraPool = shuffle([...errCards, ...srsStudied, ...recent]);
    let idx = 0;
    while (questions.length < EXAM_Q_COUNT && extraPool.length > 0) {
      const card = extraPool[idx % extraPool.length];
      const altFmt = idx % 2 === 0 ? "reverse" : (deck === "dhatu" ? "lat_form" : "meaning");
      questions.push(buildQuestion(deck, card, altFmt));
      idx++;
    }

    modalSession = {
      kind: "checkpoint",
      deck,
      title: `Compulsory 10-Card Checkpoint Exam (${DECK_LABELS[deck] || deck})`,
      hearts: EXAM_HEARTS,
      maxHearts: EXAM_HEARTS,
      questions: shuffle(questions),
      index: 0,
      correct: 0,
      missed: [],
      answered: false,
      selectedOptIdx: null,
      _resumed: false,
    };
    saveActiveExamSession(modalSession, true);
    openModal();
    renderModalSession();
  }

  function startMilestoneExam(deck, forceNew = false) {
    const ds = state.decks[deck];
    const ms = ds.pendingMilestone;
    if (!ms) return;

    if (!forceNew) {
      const saved = getSavedExamSession(deck, "milestone");
      if (saved && saved.milestone && saved.milestone.key === ms.key) {
        modalSession = { ...saved, _resumed: true };
        saveActiveExamSession(modalSession, true);
        openModal();
        renderModalSession();
        return;
      }
    }

    const studied = Object.keys(ds.srs).map((id) => getDeckCard(deck, id)).filter(Boolean);
    const quotedStudied = studied.filter((c) => !!findClozeExample(c));
    const quotedAll = datasets[deck].filter((c) => !!findClozeExample(c));

    const pool = shuffle(quotedStudied).concat(shuffle(studied.filter((c) => !quotedStudied.includes(c)))).concat(shuffle(quotedAll));
    const uniqueCards = [];
    const seen = new Set();
    for (const c of pool) {
      if (!seen.has(c.id)) {
        seen.add(c.id);
        uniqueCards.push(c);
        if (uniqueCards.length === MILESTONE_Q_COUNT) break;
      }
    }

    const questions = uniqueCards.map((c, i) => {
      const hasQ = !!findClozeExample(c);
      return buildQuestion(deck, c, hasQ ? "cloze" : (i % 2 === 0 ? "reverse" : "meaning"));
    });

    modalSession = {
      kind: "milestone",
      deck,
      milestone: ms,
      title: `Exclusive ${ms.pct}% Milestone Śāstra Exam (${ms.label})`,
      hearts: EXAM_HEARTS,
      maxHearts: EXAM_HEARTS,
      questions,
      index: 0,
      correct: 0,
      missed: [],
      answered: false,
      selectedOptIdx: null,
      _resumed: false,
    };
    saveActiveExamSession(modalSession, true);
    openModal();
    renderModalSession();
  }

  function startRecoverySession(deck, forceNew = false) {
    const recIds = getRecoveryIds(deck);
    if (!recIds.length) {
      clearSavedExamSession(deck, "recovery");
      return;
    }
    if (!forceNew) {
      const saved = getSavedExamSession(deck, "recovery");
      if (saved) {
        modalSession = { ...saved, _resumed: true };
        saveActiveExamSession(modalSession, true);
        openModal();
        if (modalSession.currentCardId && modalSession.currentQ && state.decks[deck].recoveryQueue[modalSession.currentCardId]) {
          renderRecoveryQuestion();
        } else {
          nextRecoveryQuestion();
        }
        return;
      }
    }
    modalSession = {
      kind: "recovery",
      deck,
      title: `Mandatory 2× Recovery Session (${recIds.length} Card${recIds.length > 1 ? "s" : ""})`,
      queue: shuffle(recIds),
      currentCardId: null,
      currentQ: null,
      answered: false,
      selectedOptIdx: null,
      clearedCount: 0,
      initialTotal: recIds.length,
      _resumed: false,
    };
    openModal();
    nextRecoveryQuestion();
  }

  function nextRecoveryQuestion() {
    const s = modalSession;
    const ds = state.decks[s.deck];
    const remainingIds = getRecoveryIds(s.deck);
    if (!remainingIds.length) {
      clearSavedExamSession(s.deck, "recovery");
      renderSessionComplete(
        "2× Recovery Complete!",
        `All ${s.initialTotal} recovery card(s) achieved 2 consecutive active-recall passes. Your deck is unlocked!`
      );
      return;
    }
    // Avoid showing the exact same card twice in a row if >1 card remains
    let nextId = remainingIds.find((id) => id !== s.currentCardId) || remainingIds[0];
    s.currentCardId = nextId;
    const rec = ds.recoveryQueue[nextId];
    const card = getDeckCard(s.deck, nextId);
    const fmt = rec.remaining === 2 ? "meaning" : "reverse";
    s.currentQ = buildQuestion(s.deck, card, fmt);
    s.answered = false;
    s.selectedOptIdx = null;
    saveActiveExamSession(s, true);
    renderRecoveryQuestion();
  }

  function startErrorLogSession(deck, forceNew = false) {
    const dueIds = getDueErrorIds(deck);
    if (!dueIds.length) {
      clearSavedExamSession(deck, "error_due");
      openErrorInspector(deck);
      return;
    }
    if (!forceNew) {
      const saved = getSavedExamSession(deck, "error_due");
      if (saved) {
        modalSession = { ...saved, _resumed: true };
        saveActiveExamSession(modalSession, true);
        openModal();
        const cid = modalSession.queue[modalSession.index];
        if (cid && modalSession.currentQ && state.decks[deck].errorLog[cid]) {
          renderErrorLogQuestion();
        } else {
          nextErrorLogQuestion();
        }
        return;
      }
    }
    modalSession = {
      kind: "error_due",
      deck,
      title: `Day+1 / Day+3 Error Log Verification (${dueIds.length} Due)`,
      queue: shuffle(dueIds),
      index: 0,
      graduated: 0,
      advancedToDay3: 0,
      failed: 0,
      currentQ: null,
      answered: false,
      selectedOptIdx: null,
      _resumed: false,
    };
    openModal();
    nextErrorLogQuestion();
  }

  function nextErrorLogQuestion() {
    const s = modalSession;
    while (s.index < s.queue.length) {
      const cid = s.queue[s.index];
      const e = state.decks[s.deck].errorLog[cid];
      if (e && e.stage < 2) break;
      s.index += 1;
    }
    if (s.index >= s.queue.length) {
      clearSavedExamSession(s.deck, "error_due");
      const msg =
        `Graduated (Day+3 Cleared): <strong>${s.graduated}</strong> · ` +
        `Advanced to Day+3: <strong>${s.advancedToDay3}</strong> · ` +
        `Reset to Day+1 + 2× Recovery: <strong>${s.failed}</strong>`;
      renderSessionComplete("Due Error Log Session Finished", msg);
      return;
    }
    const cardId = s.queue[s.index];
    const card = getDeckCard(s.deck, cardId);
    const errEntry = state.decks[s.deck].errorLog[cardId];
    const fmt = errEntry && errEntry.stage === 1 ? "reverse" : "meaning";
    s.currentQ = buildQuestion(s.deck, card, fmt);
    s.answered = false;
    s.selectedOptIdx = null;
    saveActiveExamSession(s, true);
    renderErrorLogQuestion();
  }

  function startSrsDueSession(deck, forceNew = false) {
    const dueIds = getSrsDueIds(deck);
    if (!dueIds.length) {
      clearSavedExamSession(deck, "srs_due");
      return;
    }
    if (!forceNew) {
      const saved = getSavedExamSession(deck, "srs_due");
      if (saved) {
        modalSession = { ...saved, _resumed: true };
        saveActiveExamSession(modalSession, true);
        openModal();
        renderSrsDueCard();
        return;
      }
    }
    modalSession = {
      kind: "srs_due",
      deck,
      title: `SM-2 Due Review Queue (${dueIds.length} Due)`,
      queue: shuffle(dueIds),
      index: 0,
      flipped: false,
      _resumed: false,
    };
    saveActiveExamSession(modalSession, true);
    openModal();
    renderSrsDueCard();
  }

  /* -------------------- Modal Rendering -------------------- */
  function openModal() {
    const bd = document.getElementById("ap-modal-backdrop");
    if (bd) bd.classList.remove("hidden");
  }

  function closeModal() {
    if (modalSession && PERSISTED_KINDS.has(modalSession.kind)) {
      if (isSessionInProgress(modalSession)) {
        saveActiveExamSession(modalSession, false);
      } else {
        clearSavedExamSession(modalSession.deck, modalSession.kind);
      }
    }
    markActiveOpenClosed();
    const bd = document.getElementById("ap-modal-backdrop");
    if (bd) bd.classList.add("hidden");
    modalSession = null;
    hideLegacyRatingButtons();
    renderHud();
    renderLockOverlays();
    renderInlineGradeBar("dhatu");
    renderInlineGradeBar("avyaya");
    window.SastrasvamGrammarDecks?.renderActiveModule?.();
  }

  function heartsHtml(alive, max) {
    let out = "";
    for (let i = 0; i < max; i++) {
      out += `<span class="${i < alive ? "ap-heart-alive" : "ap-heart-dead"}">♥</span>`;
    }
    return `<span class="ap-hearts" aria-label="${alive} of ${max} hearts remaining">${out}</span>`;
  }

  function renderModalSession() {
    const s = modalSession;
    if (!s) return;
    const titleEl = document.getElementById("ap-modal-title");
    const bodyEl = document.getElementById("ap-modal-body");
    titleEl.textContent = s.title;

    if (s.hearts <= 0) {
      clearSavedExamSession(s.deck, s.kind);
      state.decks[s.deck].examsFailed += 1;
      saveState();
      bodyEl.innerHTML = `
        <div style="text-align:center;padding:1.25rem 0">
          <div style="font-size:2.4rem;margin-bottom:0.5rem">💔</div>
          <h3 style="color:#fca5a5;margin:0 0 0.5rem">All 4 Hearts Lost — Gate Remains Locked</h3>
          <p style="color:var(--muted);font-size:0.9rem;line-height:1.6;margin-bottom:1.25rem">
            You answered <strong>${s.correct}</strong> of <strong>${s.index}</strong> correctly.
            The <strong>${s.missed.length}</strong> missed card(s) have been logged in your <strong>Day+1 Error Log</strong>
            and queued for <strong>2× Recovery</strong>. Clear Recovery first or retake this exam to unlock new cards.
          </p>
          <div style="display:flex;justify-content:center;gap:0.65rem;flex-wrap:wrap">
            ${getRecoveryIds(s.deck).length ? `<button type="button" class="ap-cta-btn danger" id="ap-go-recovery">Start 2× Recovery (${getRecoveryIds(s.deck).length})</button>` : ""}
            <button type="button" class="ap-cta-btn" id="ap-retake-exam">Retake Exam</button>
            <button type="button" class="ap-cta-btn secondary" id="ap-close-fail">Close</button>
          </div>
        </div>`;
      const recBtn = document.getElementById("ap-go-recovery");
      if (recBtn) recBtn.onclick = () => startRecoverySession(s.deck);
      document.getElementById("ap-retake-exam").onclick = () =>
        s.kind === "milestone" ? startMilestoneExam(s.deck, true) : startCheckpointExam(s.deck, true);
      document.getElementById("ap-close-fail").onclick = closeModal;
      return;
    }

    if (s.index >= s.questions.length) {
      clearSavedExamSession(s.deck, s.kind);
      const ds = state.decks[s.deck];
      ds.examsPassed += 1;
      ds.checkpointCount = 0;
      ds.checkpointCards = [];
      ds.pendingCheckpoint = false;
      if (s.kind === "milestone" && s.milestone) {
        if (!ds.milestonesCleared.includes(s.milestone.key)) {
          ds.milestonesCleared.push(s.milestone.key);
        }
        ds.pendingMilestone = null;
      }
      saveState();

      const recLeft = getRecoveryIds(s.deck).length;
      const summary =
        `Score: <strong>${s.correct} / ${s.questions.length}</strong> · Hearts Left: ${heartsHtml(s.hearts, s.maxHearts)}<br>` +
        (recLeft > 0
          ? `<span style="color:#fcd34d">Next Step: Clear <strong>${recLeft}</strong> card(s) in Mandatory 2× Recovery to unlock new cards.</span>`
          : `<span style="color:#6ee7b7">Zero unrecovered misses! Your next 10-card cycle is unlocked.</span>`);

      window.SastrasvamWC?.celebrateLotus?.();
      renderSessionComplete(
        s.kind === "milestone" ? `${s.milestone.pct}% Milestone Cleared!` : "10-Card Checkpoint Passed!",
        summary,
        recLeft > 0 ? { label: `Start Mandatory 2× Recovery (${recLeft})`, fn: () => startRecoverySession(s.deck) } : null
      );
      return;
    }

    const q = s.questions[s.index];
    bodyEl.innerHTML = `
      ${resumeBannerHtml(s)}
      <div class="ap-exam-meta">
        <span>Question <strong>${s.index + 1}</strong> of <strong>${s.questions.length}</strong> · Correct: ${s.correct}</span>
        ${heartsHtml(s.hearts, s.maxHearts)}
      </div>
      <div class="ap-q-box">
        <div class="ap-q-badge">${escapeHtml(q.badge)}</div>
        <div class="ap-q-main">${q.promptMain}</div>
        <div class="ap-q-sub">${q.promptSub}</div>
      </div>
      <div class="ap-opts" id="ap-opts"></div>
      <div class="ap-feedback hidden" id="ap-fb"></div>
      <div class="ap-modal-footer">
        <button type="button" class="ap-cta-btn hidden" id="ap-next-q">Next Question →</button>
      </div>`;

    const optsWrap = document.getElementById("ap-opts");
    const fb = document.getElementById("ap-fb");
    const nextBtn = document.getElementById("ap-next-q");

    function showAnsweredVisual(chosenIdx) {
      const chosen = q.options[chosenIdx];
      optsWrap.querySelectorAll("button").forEach((b, i) => {
        b.disabled = true;
        if (q.options[i].isCorrect) b.classList.add("correct");
        if (i === chosenIdx && !q.options[i].isCorrect) b.classList.add("wrong");
      });
      if (chosen && chosen.isCorrect) {
        fb.className = "ap-feedback ok";
        fb.innerHTML = `<strong>✓ Correct!</strong> ${q.explanation}` + (s.deck === "dhatu" && q.format === "gana" && window.SastrasvamExplain && getDeckCard("dhatu", q.cardId) ? `<div style="margin-top:0.35rem;font-size:0.82rem;opacity:.92">${window.SastrasvamExplain.explainPadaRule(getDeckCard("dhatu", q.cardId))}</div>` : "");
      } else {
        fb.className = "ap-feedback bad";
        fb.innerHTML = `<strong>✗ Heart Lost (-1 ♥) — Logged for 2× Recovery & Day+1 Error Log.</strong>${buildContrastiveWrongHtml(s.deck, q, chosen)}`;
      }
      fb.classList.remove("hidden");
      nextBtn.textContent = s.hearts <= 0 ? "View Exam Result →" : (s.index + 1 >= s.questions.length ? "Finish Exam →" : "Next Question →");
      nextBtn.classList.remove("hidden");
    }

    q.options.forEach((opt, optIdx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "ap-opt-btn";
      btn.innerHTML = opt.html;
      btn.addEventListener("click", () => {
        if (s.answered) return;
        s.answered = true;
        s.selectedOptIdx = optIdx;
        s._resumed = false;
        if (opt.isCorrect) {
          s.correct += 1;
        } else {
          s.hearts -= 1;
          s.missed.push(q.cardId);
          const missReason = s.kind === "milestone" ? "milestone_miss" : "exam_miss";
          enqueueRecovery(s.deck, q.cardId, missReason);
          logError(s.deck, q.cardId, missReason, q.format, opt.label);
          saveState();
        }
        saveActiveExamSession(s, true);
        showAnsweredVisual(optIdx);
      });
      optsWrap.appendChild(btn);
    });

    if (s.answered && s.selectedOptIdx !== null && s.selectedOptIdx !== undefined) {
      showAnsweredVisual(s.selectedOptIdx);
    }

    nextBtn.addEventListener("click", () => {
      s.index += 1;
      s.answered = false;
      s.selectedOptIdx = null;
      s._resumed = false;
      saveActiveExamSession(s, true);
      renderModalSession();
    });
  }

  function buildContrastiveWrongHtml(deck, q, chosenOpt) {
    try {
      const exp = window.SastrasvamExplain;
      if (!exp) return q.explanation || "";
      const targetCard = getDeckCard(deck, q.cardId);
      const chosenCard = chosenOpt && chosenOpt.id ? getDeckCard(deck, chosenOpt.id) : null;
      if (deck === "dhatu" && targetCard) {
        return exp.explainDhatuWrong(q.format, targetCard, chosenCard, chosenOpt?.label || "");
      }
      if (deck === "avyaya" && targetCard) {
        return exp.explainAvyayaWrong(q.format, targetCard, chosenCard, chosenOpt?.label || "");
      }
      if (targetCard) {
        return exp.explainGrammarWrong(deck, targetCard, chosenCard, chosenOpt?.label || "", q.explanation);
      }
      return q.explanation || "";
    } catch (err) {
      console.error("[SastrasvamAP] Contrastive explainer fallback:", err);
      return q.explanation || "";
    }
  }

  function renderRecoveryQuestion() {
    const s = modalSession;
    const ds = state.decks[s.deck];
    const rec = ds.recoveryQueue[s.currentCardId];
    if (!rec) { nextRecoveryQuestion(); return; }
    const q = s.currentQ;
    const remainingTotal = getRecoveryIds(s.deck).length;

    document.getElementById("ap-modal-title").textContent = `Mandatory 2× Recovery (${remainingTotal} Left)`;
    const bodyEl = document.getElementById("ap-modal-body");
    const passesDone = 2 - rec.remaining;

    bodyEl.innerHTML = `
      ${resumeBannerHtml(s)}
      <div class="ap-exam-meta">
        <span>Cards Remaining: <strong>${remainingTotal}</strong></span>
        <span>This Card Progress: <strong>${passesDone} / 2 Consecutive Passes</strong></span>
      </div>
      <div class="ap-q-box">
        <div class="ap-q-badge">Recovery Pass ${Math.min(passesDone + 1, 2)} of 2 · ${escapeHtml(q.badge)}</div>
        <div class="ap-q-main">${q.promptMain}</div>
        <div class="ap-q-sub">${q.promptSub}</div>
      </div>
      <div class="ap-opts" id="ap-opts"></div>
      <div class="ap-feedback hidden" id="ap-fb"></div>
      <div class="ap-modal-footer">
        <button type="button" class="ap-cta-btn hidden" id="ap-next-q">Continue Recovery →</button>
      </div>`;

    const optsWrap = document.getElementById("ap-opts");
    const fb = document.getElementById("ap-fb");
    const nextBtn = document.getElementById("ap-next-q");

    function showRecFeedback(chosenIdx, clearedNow) {
      const chosen = q.options[chosenIdx];
      optsWrap.querySelectorAll("button").forEach((b, i) => {
        b.disabled = true;
        if (q.options[i].isCorrect) b.classList.add("correct");
        if (i === chosenIdx && !q.options[i].isCorrect) b.classList.add("wrong");
      });
      if (chosen && chosen.isCorrect) {
        fb.className = "ap-feedback ok";
        fb.innerHTML = clearedNow
          ? `<strong>✓ 2/2 Cleared from Recovery!</strong> (Still scheduled in Day+1 Error Log for long-term retention.)<br>${q.explanation}`
          : `<strong>✓ Pass 1/2 Complete!</strong> You'll see this card once more in reverse format to finish 2× recovery.<br>${q.explanation}`;
      } else {
        fb.className = "ap-feedback bad";
        fb.innerHTML = `<strong>✗ Missed — Counter Reset to 0/2!</strong>${buildContrastiveWrongHtml(s.deck, q, chosen)}`;
      }
      fb.classList.remove("hidden");
      nextBtn.classList.remove("hidden");
    }

    q.options.forEach((opt, optIdx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "ap-opt-btn";
      btn.innerHTML = opt.html;
      btn.addEventListener("click", () => {
        if (s.answered) return;
        s.answered = true;
        s.selectedOptIdx = optIdx;
        s._resumed = false;
        rec.attempts += 1;
        let clearedNow = false;
        if (opt.isCorrect) {
          rec.remaining -= 1;
          if (rec.remaining <= 0) {
            delete ds.recoveryQueue[s.currentCardId];
            s.clearedCount += 1;
            clearedNow = true;
          }
        } else {
          rec.remaining = 2; // strict reset to 0/2
          logError(s.deck, s.currentCardId, "recovery_miss", q.format, opt.label);
        }
        s._clearedNow = clearedNow;
        saveState();
        saveActiveExamSession(s, true);
        showRecFeedback(optIdx, clearedNow);
      });
      optsWrap.appendChild(btn);
    });

    if (s.answered && s.selectedOptIdx !== null && s.selectedOptIdx !== undefined) {
      showRecFeedback(s.selectedOptIdx, !!s._clearedNow);
    }

    nextBtn.addEventListener("click", () => {
      s._resumed = false;
      nextRecoveryQuestion();
    });
  }

  function renderErrorLogQuestion() {
    const s = modalSession;
    const ds = state.decks[s.deck];
    const cardId = s.queue[s.index];
    const entry = ds.errorLog[cardId];
    if (!entry) { s.index += 1; nextErrorLogQuestion(); return; }
    const q = s.currentQ;
    const stageLbl = entry.stage === 0 ? "Day+1 Check" : "Day+3 Final Graduation";

    document.getElementById("ap-modal-title").textContent = `Error Log Graduation (${s.index + 1} / ${s.queue.length})`;
    const bodyEl = document.getElementById("ap-modal-body");

    bodyEl.innerHTML = `
      ${resumeBannerHtml(s)}
      <div class="ap-exam-meta">
        <span>Stage: <strong>${stageLbl}</strong> ${entry.leech ? '· <span style="color:#fca5a5">⚠ Leech</span>' : ""}</span>
        <span>Past Misses: <strong>${entry.errorCount}</strong> · Relapses: <strong>${entry.relapseCount}</strong></span>
      </div>
      <div class="ap-q-box">
        <div class="ap-q-badge">${stageLbl} · ${escapeHtml(q.badge)}</div>
        <div class="ap-q-main">${q.promptMain}</div>
        <div class="ap-q-sub">${q.promptSub}</div>
      </div>
      <div class="ap-opts" id="ap-opts"></div>
      <div class="ap-feedback hidden" id="ap-fb"></div>
      <div class="ap-modal-footer">
        <button type="button" class="ap-cta-btn hidden" id="ap-next-q">Next Due Error →</button>
      </div>`;

    const optsWrap = document.getElementById("ap-opts");
    const fb = document.getElementById("ap-fb");
    const nextBtn = document.getElementById("ap-next-q");

    function showErrFeedback(chosenIdx, fbHtml, ok) {
      optsWrap.querySelectorAll("button").forEach((b, i) => {
        b.disabled = true;
        if (q.options[i].isCorrect) b.classList.add("correct");
        if (i === chosenIdx && !q.options[i].isCorrect) b.classList.add("wrong");
      });
      fb.className = `ap-feedback ${ok ? "ok" : "bad"}`;
      fb.innerHTML = fbHtml;
      fb.classList.remove("hidden");
      nextBtn.classList.remove("hidden");
    }

    q.options.forEach((opt, optIdx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "ap-opt-btn";
      btn.innerHTML = opt.html;
      btn.addEventListener("click", () => {
        if (s.answered) return;
        s.answered = true;
        s.selectedOptIdx = optIdx;
        s._resumed = false;
        let fbHtml = "";
        if (opt.isCorrect) {
          if (entry.stage === 0) {
            entry.stage = 1;
            entry.dueDate = todayKey(3);
            entry.history.push({ date: todayKey(), event: "day1_pass", detail: "Scheduled for Day+3" });
            s.advancedToDay3 += 1;
            fbHtml = `<strong>✓ Day+1 Passed!</strong> Advanced to <strong>Day+3 Check</strong> (due ${entry.dueDate}).<br>${q.explanation}`;
          } else {
            entry.stage = 2;
            entry.dueDate = "";
            entry.history.push({ date: todayKey(), event: "day3_graduated", detail: "Graduated from Error Log" });
            ds.totalGraduated += 1;
            s.graduated += 1;
            fbHtml = `<strong>🎓 Day+3 Passed — Graduated from Error Log!</strong><br>${q.explanation}`;
          }
        } else {
          s.failed += 1;
          logError(s.deck, cardId, "error_miss", q.format, opt.label);
          enqueueRecovery(s.deck, cardId, "error_miss");
          fbHtml = `<strong>✗ Relapsed!</strong> Reset to <strong>Day+1</strong> and added to <strong>2× Recovery</strong>.${buildContrastiveWrongHtml(s.deck, q, opt)}`;
        }
        s._fbHtml = fbHtml;
        s._fbOk = !!opt.isCorrect;
        saveState();
        saveActiveExamSession(s, true);
        showErrFeedback(optIdx, fbHtml, !!opt.isCorrect);
      });
      optsWrap.appendChild(btn);
    });

    if (s.answered && s.selectedOptIdx !== null && s.selectedOptIdx !== undefined) {
      showErrFeedback(s.selectedOptIdx, s._fbHtml || q.explanation, !!s._fbOk);
    }

    nextBtn.addEventListener("click", () => {
      s.index += 1;
      s._resumed = false;
      nextErrorLogQuestion();
    });
  }

  function renderSrsDueCard() {
    const s = modalSession;
    const bodyEl = document.getElementById("ap-modal-body");
    if (s.index >= s.queue.length) {
      clearSavedExamSession(s.deck, "srs_due");
      renderSessionComplete("SM-2 Due Queue Cleared!", `You reviewed all <strong>${s.queue.length}</strong> due SM-2 cards.`);
      return;
    }
    const cardId = s.queue[s.index];
    const card = getDeckCard(s.deck, cardId);
    if (!card) { s.index += 1; renderSrsDueCard(); return; }
    const info = cardDisplayHead(s.deck, card);
    const prev = state.decks[s.deck].srs[cardId];

    document.getElementById("ap-modal-title").textContent = `SM-2 Due Review (${s.index + 1} / ${s.queue.length})`;
    bodyEl.innerHTML = `
      ${resumeBannerHtml(s)}
      <div class="ap-q-box" id="ap-srs-box" style="cursor:pointer">
        <div class="ap-q-badge">${s.flipped ? "Rate Your Recall" : "Tap to Flip"}</div>
        <div class="ap-q-main sa">${escapeHtml(info.main)}</div>
        <div class="ap-q-sub">${s.flipped ? `${escapeHtml(info.sub)}<br><strong style="color:var(--text);font-size:1.05rem">${escapeHtml(info.meaning)}</strong>` : "Try to recall the Sanskrit & English meaning before flipping"}</div>
      </div>
      ${s.flipped ? `
        <div class="ap-grade-grid">
          <button type="button" class="ap-grade-btn g-again" data-srs-g="again"><span class="ap-g-title">Again</span><span class="ap-g-sub">${previewIntervalLabel(prev, "again")}</span></button>
          <button type="button" class="ap-grade-btn g-hard" data-srs-g="hard"><span class="ap-g-title">Hard</span><span class="ap-g-sub">${previewIntervalLabel(prev, "hard")}</span></button>
          <button type="button" class="ap-grade-btn g-good" data-srs-g="good"><span class="ap-g-title">Good</span><span class="ap-g-sub">${previewIntervalLabel(prev, "good")}</span></button>
          <button type="button" class="ap-grade-btn g-easy" data-srs-g="easy"><span class="ap-g-title">Easy</span><span class="ap-g-sub">${previewIntervalLabel(prev, "easy")}</span></button>
        </div>` : `<div style="text-align:center"><button type="button" class="ap-cta-btn" id="ap-srs-flip">Reveal Answer</button></div>`}`;

    if (!s.flipped) {
      const doFlip = () => { s.flipped = true; saveActiveExamSession(s, true); renderSrsDueCard(); };
      document.getElementById("ap-srs-box").onclick = doFlip;
      document.getElementById("ap-srs-flip").onclick = doFlip;
    } else {
      bodyEl.querySelectorAll("[data-srs-g]").forEach((b) => {
        b.onclick = () => {
          const g = b.dataset.srsG;
          const ds = state.decks[s.deck];
          ds.srs[cardId] = computeNextSrs(prev, g);
          recordDailyActivity(g === "good" || g === "easy");
          if (g === "again" || g === "hard") {
            enqueueRecovery(s.deck, cardId, `srs_${g}`);
            logError(s.deck, cardId, `srs_${g}`, g === "again" ? "srs_lapse" : "srs_hard", null);
          }
          syncNativeMastery(s.deck);
          saveState();
          syncMasteryDisplays();
          s.index += 1;
          s.flipped = false;
          s._resumed = false;
          saveActiveExamSession(s, true);
          renderSrsDueCard();
        };
      });
    }
  }

  function renderSessionComplete(heading, htmlMsg, nextAction = null) {
    const bodyEl = document.getElementById("ap-modal-body");
    bodyEl.innerHTML = `
      <div style="text-align:center;padding:1.25rem 0">
        <div style="font-size:2.4rem;margin-bottom:0.4rem">🎯</div>
        <h3 style="color:var(--accent);margin:0 0 0.6rem">${heading}</h3>
        <p style="color:var(--text);font-size:0.92rem;line-height:1.65;margin-bottom:1.35rem">${htmlMsg}</p>
        <div style="display:flex;justify-content:center;gap:0.65rem;flex-wrap:wrap">
          ${nextAction ? `<button type="button" class="ap-cta-btn" id="ap-done-next">${escapeHtml(nextAction.label)}</button>` : ""}
          <button type="button" class="ap-cta-btn ${nextAction ? "secondary" : ""}" id="ap-done-close">Return to Study</button>
        </div>
      </div>`;
    if (nextAction) document.getElementById("ap-done-next").onclick = nextAction.fn;
    document.getElementById("ap-done-close").onclick = closeModal;
    hideLegacyRatingButtons();
    renderHud();
    renderLockOverlays();
    renderInlineGradeBar("dhatu");
    renderInlineGradeBar("avyaya");
  }

  /* -------------------- Error Log Inspector & Analytics Modal -------------------- */
  function openErrorInspector(deck, initialTab = "errors") {
    modalSession = { kind: "inspector", deck, tab: initialTab, filter: "all" };
    openModal();
    renderInspector();
  }

  function renderInspector() {
    const s = modalSession;
    const ds = state.decks[s.deck];
    const deckTitle = DECK_LABELS[s.deck] || s.deck;
    document.getElementById("ap-modal-title").textContent = `Error Log & Anti-Procrastination Forensics — ${deckTitle}`;
    const bodyEl = document.getElementById("ap-modal-body");

    const allErrs = Object.values(ds.errorLog);
    const t = todayKey();
    const dueErrs = allErrs.filter((e) => e.stage < 2 && e.dueDate <= t);
    const day1Pending = allErrs.filter((e) => e.stage === 0 && e.dueDate > t);
    const day3Pending = allErrs.filter((e) => e.stage === 1 && e.dueDate > t);
    const leeches = allErrs.filter((e) => e.leech);
    const graduated = allErrs.filter((e) => e.stage === 2);

    const tabsHtml = `
      <div class="ap-tabs">
        <button type="button" class="ap-tab-btn ${s.tab === "errors" ? "active" : ""}" data-it="errors">Error Log (${allErrs.filter((e) => e.stage < 2).length} Active)</button>
        <button type="button" class="ap-tab-btn ${s.tab === "analytics" ? "active" : ""}" data-it="analytics">Discipline & Weakspots</button>
        <button type="button" class="ap-tab-btn ${s.tab === "backup" ? "active" : ""}" data-it="backup">Backup / Sync JSON</button>
      </div>`;

    let contentHtml = "";
    if (s.tab === "errors") {
      const filters = [
        ["all", `Active (${allErrs.filter((e) => e.stage < 2).length})`],
        ["due", `Due Today (${dueErrs.length})`],
        ["day1", `Day+1 (${day1Pending.length})`],
        ["day3", `Day+3 (${day3Pending.length})`],
        ["leech", `⚠ Leeches (${leeches.length})`],
        ["grad", `🎓 Graduated (${graduated.length})`],
      ];

      let list = [];
      if (s.filter === "all") list = allErrs.filter((e) => e.stage < 2);
      else if (s.filter === "due") list = dueErrs;
      else if (s.filter === "day1") list = day1Pending;
      else if (s.filter === "day3") list = day3Pending;
      else if (s.filter === "leech") list = leeches;
      else list = graduated;

      list = list.slice().sort((a, b) => b.errorCount - a.errorCount);

      const filterBar = `
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem;margin-bottom:0.85rem">
          <div class="ap-pills">
            ${filters.map(([k, lbl]) => `<button type="button" class="ap-pill ${s.filter === k ? "alert-warn" : ""}" data-ef="${k}">${lbl}</button>`).join("")}
          </div>
          ${dueErrs.length ? `<button type="button" class="ap-cta-btn danger" id="ap-ins-clear-due">Clear ${dueErrs.length} Due Now</button>` : ""}
        </div>`;

      const rowsHtml = list.length
        ? list
            .map((e) => {
              const card = getDeckCard(s.deck, e.id);
              const info = cardDisplayHead(s.deck, card);
              const isDue = e.stage < 2 && e.dueDate <= t;
              const stageStr =
                e.stage === 2
                  ? "🎓 Graduated"
                  : isDue
                  ? e.stage === 0
                    ? "🔴 Day+1 DUE TODAY"
                    : "🔴 Day+3 DUE TODAY"
                  : e.stage === 0
                  ? `🟡 Day+1 Due ${e.dueDate} (in ${daysBetween(t, e.dueDate)}d)`
                  : `🟠 Day+3 Due ${e.dueDate} (in ${daysBetween(t, e.dueDate)}d)`;
              const cls = e.stage === 2 ? "grad" : isDue ? "due" : "stage1";
              const mBreakdown = Object.entries(e.mistakeTypes || {})
                .map(([k, v]) => `${k} ×${v}`)
                .join(", ");
              const confused = e.confusedWith && e.confusedWith.length
                ? `<div><strong>Confused with:</strong> ${e.confusedWith.map(escapeHtml).join(" · ")}</div>`
                : "";

              return `
                <div class="ap-err-card ${cls}">
                  <div class="ap-err-top">
                    <span class="ap-err-word sa">${escapeHtml(info.main)} <span style="font-size:0.8rem;font-weight:400;color:var(--muted)">(${escapeHtml(info.sub)})</span></span>
                    <span class="ap-err-meta">${stageStr} ${e.leech ? '· <strong style="color:#fca5a5">⚠ LEECH</strong>' : ""}</span>
                  </div>
                  <div class="ap-err-detail">${escapeHtml(info.meaning)}</div>
                  <div class="ap-err-forensics">
                    <span><strong>Misses:</strong> ${e.errorCount}</span>
                    <span><strong>Relapses:</strong> ${e.relapseCount}</span>
                    ${mBreakdown ? `<span><strong>Causes:</strong> ${escapeHtml(mBreakdown)}</span>` : ""}
                  </div>
                  ${confused ? `<div class="ap-err-forensics" style="color:#fca5a5">${confused}</div>` : ""}
                </div>`;
            })
            .join("")
        : `<p style="color:var(--muted);text-align:center;padding:1.5rem 0">No cards in this Error Log view.</p>`;

      contentHtml = filterBar + `<div class="ap-err-list">${rowsHtml}</div>`;
    } else if (s.tab === "analytics") {
      const mi = getMilestoneInfo(s.deck);
      const totalExams = ds.examsPassed + ds.examsFailed;
      const passRate = totalExams ? Math.round((ds.examsPassed / totalExams) * 100) : 100;

      // Weakspot aggregation by Gaṇa (dhatu) or Category (avyaya)
      const bucketErr = {};
      for (const e of allErrs) {
        const c = getDeckCard(s.deck, e.id);
        if (!c) continue;
        const bKey = s.deck === "dhatu" ? `Gaṇa ${c.gana}` : (c.category_en || c.category || "General");
        bucketErr[bKey] = (bucketErr[bKey] || 0) + e.errorCount;
      }
      const sortedBuckets = Object.entries(bucketErr).sort((a, b) => b[1] - a[1]).slice(0, 6);
      const maxErr = sortedBuckets.length ? sortedBuckets[0][1] : 1;

      const barsHtml = sortedBuckets.length
        ? sortedBuckets
            .map(
              ([lbl, val]) => `
              <div class="ap-bar-row">
                <span class="ap-bar-lbl">${escapeHtml(lbl)}</span>
                <div class="ap-bar-track"><div class="ap-bar-fill" style="width:${Math.round((val / maxErr) * 100)}%"></div></div>
                <span class="ap-bar-val">${val} err</span>
              </div>`
            )
            .join("")
        : `<p style="color:var(--muted);font-size:0.84rem">No error data recorded yet — study flashcards to build weakness telemetry.</p>`;

      const msPills = MILESTONE_PCTS.map((m) => {
        const cleared = ds.milestonesCleared.includes(`${mi.tierPrefix}_${m}`);
        return `<span class="ap-pill ${cleared ? "alert-ok" : ""}">${cleared ? "✓" : "○"} ${m}% Milestone</span>`;
      }).join(" ");

      contentHtml = `
        <div class="ap-kpi-grid">
          <div class="ap-kpi"><div class="ap-kpi-val">${state.discipline.streak}d</div><div class="ap-kpi-lbl">Daily Streak</div></div>
          <div class="ap-kpi"><div class="ap-kpi-val">${state.discipline.todayGoodEasy}</div><div class="ap-kpi-lbl">Good/Easy Today</div></div>
          <div class="ap-kpi"><div class="ap-kpi-val">${Object.keys(ds.srs).length}</div><div class="ap-kpi-lbl">Cards in SM-2</div></div>
          <div class="ap-kpi"><div class="ap-kpi-val">${passRate}%</div><div class="ap-kpi-lbl">4-Heart Exam Pass (${ds.examsPassed}/${totalExams})</div></div>
          <div class="ap-kpi"><div class="ap-kpi-val">${ds.totalGraduated}</div><div class="ap-kpi-lbl">Graduated Errors</div></div>
          <div class="ap-kpi"><div class="ap-kpi-val">${leeches.length}</div><div class="ap-kpi-lbl">Active Leeches</div></div>
        </div>
        <div style="margin-bottom:1.1rem">${window.SastrasvamWC ? window.SastrasvamWC.buildHeatmapHtml() : ""}</div>
        <div style="margin-bottom:1.1rem">
          <div style="font-size:0.82rem;font-weight:700;color:var(--accent);margin-bottom:0.45rem">EXCLUSIVE MILESTONE GATES (${mi.count} / ${mi.total} · ${mi.pct}%)</div>
          <div class="ap-pills">${msPills}</div>
        </div>
        <div>
          <div style="font-size:0.82rem;font-weight:700;color:var(--accent);margin-bottom:0.55rem">WEAKSPOT TELEMETRY (ERRORS BY ${s.deck === "dhatu" ? "GAṆA" : "CATEGORY"})</div>
          ${barsHtml}
        </div>`;
    } else {
      contentHtml = `
        <p style="color:var(--muted);font-size:0.86rem;line-height:1.55;margin-top:0">
          Your SM-2 schedule, 10-card checkpoints, 2× recovery queue, and Day+1/Day+3 Error Log are saved locally in your browser.
          Export a JSON snapshot anytime to transfer between devices.
        </p>
        <div style="display:flex;gap:0.6rem;flex-wrap:wrap;margin-bottom:1rem">
          <button type="button" class="ap-cta-btn" id="ap-export-json">Download JSON Backup</button>
          <label class="ap-cta-btn secondary" style="display:inline-flex;align-items:center;cursor:pointer">
            Import JSON Backup <input type="file" id="ap-import-json" accept=".json" style="display:none" />
          </label>
          <button type="button" class="ap-cta-btn danger" id="ap-reset-deck">Reset ${deckTitle} Progress</button>
        </div>
        <div id="ap-backup-msg" style="font-size:0.83rem;color:#6ee7b7"></div>`;
    }

    bodyEl.innerHTML = tabsHtml + contentHtml;

    bodyEl.querySelectorAll("[data-it]").forEach((b) => {
      b.onclick = () => { s.tab = b.dataset.it; renderInspector(); };
    });
    bodyEl.querySelectorAll("[data-ef]").forEach((b) => {
      b.onclick = () => { s.filter = b.dataset.ef; renderInspector(); };
    });
    const clearDueBtn = document.getElementById("ap-ins-clear-due");
    if (clearDueBtn) clearDueBtn.onclick = () => startErrorLogSession(s.deck);

    const expBtn = document.getElementById("ap-export-json");
    if (expBtn) {
      expBtn.onclick = () => {
        const blob = new Blob([JSON.stringify(state, null, 2)], { type: "application/json" });
        const a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = `sastrasvam_anti_procrastination_${todayKey()}.json`;
        a.click();
        document.getElementById("ap-backup-msg").textContent = "Backup downloaded!";
      };
    }
    const impInput = document.getElementById("ap-import-json");
    if (impInput) {
      impInput.onchange = async (e) => {
        const file = e.target.files[0];
        if (!file) return;
        try {
          const parsed = JSON.parse(await file.text());
          if (!parsed.decks || !parsed.decks.dhatu || !parsed.decks.avyaya) throw new Error("Invalid schema");
          state = parsed;
          saveState();
          syncNativeMastery("dhatu");
          syncNativeMastery("avyaya");
          renderHud();
          renderLockOverlays();
          syncMasteryDisplays();
          document.getElementById("ap-backup-msg").textContent = "Backup restored successfully!";
        } catch (err) {
          document.getElementById("ap-backup-msg").style.color = "#fca5a5";
          document.getElementById("ap-backup-msg").textContent = "Import failed: " + err.message;
        }
      };
    }
    const resetBtn = document.getElementById("ap-reset-deck");
    if (resetBtn) {
      resetBtn.onclick = () => {
        if (confirm(`Reset ALL SM-2, Checkpoint, Recovery, and Error Log data for ${deckTitle}?`)) {
          state.decks[s.deck] = defaultDeckState();
          clearAllSavedSessionsForDeck(s.deck);
          syncNativeMastery(s.deck);
          saveState();
          renderHud();
          renderLockOverlays();
          syncMasteryDisplays();
          renderInspector();
        }
      };
    }
  }

  /* -------------------- HUD & Lockout Rendering -------------------- */
  function detectCurrentRouteDeck() {
    const slug = window.location.pathname.replace(/^\/|\/$/g, "");
    if (!slug || slug === "home") return null;
    if (ALL_DECKS.includes(slug)) return slug;
    const homeSec = document.getElementById("section-home");
    if (homeSec && !homeSec.classList.contains("hidden")) return null;
    const avySec = document.getElementById("section-avyaya");
    if (avySec && !avySec.classList.contains("hidden")) return "avyaya";
    return "dhatu";
  }

  function launchGate(deck, gate) {
    if (!gate) return;
    if (gate.type === "error_due") startErrorLogSession(deck);
    else if (gate.type === "recovery") startRecoverySession(deck);
    else if (gate.type === "milestone") startMilestoneExam(deck);
    else if (gate.type === "checkpoint") startCheckpointExam(deck);
  }

  function renderHud() {
    const root = document.getElementById("ap-hud-root");
    if (!root) return;
    const deck = detectCurrentRouteDeck();
    if (!deck) {
      root.innerHTML = "";
      return;
    }
    activeDeck = deck;
    const ds = state.decks[deck];
    const dueErr = getDueErrorIds(deck).length;
    const pendErr = getPendingErrorIds(deck).length;
    const recCount = getRecoveryIds(deck).length;
    const srsDue = getSrsDueIds(deck).length;
    const mi = getMilestoneInfo(deck);
    const gate = getActiveGate(deck);

    let segs = "";
    for (let i = 0; i < CHECKPOINT_TARGET; i++) {
      const filled = i < ds.checkpointCount;
      const ready = ds.checkpointCount >= CHECKPOINT_TARGET;
      segs += `<span class="ap-cp-seg ${filled ? (ready ? "ready" : "filled") : ""}"></span>`;
    }

    const gateBannerHtml = gate
      ? `<div class="ap-gate-banner">
           <div class="ap-gate-banner-text"><strong>🔒 GATE ACTIVE — ${escapeHtml(gate.title)}:</strong> ${escapeHtml(gate.desc)}</div>
           <button type="button" class="ap-cta-btn danger" id="ap-hud-launch-gate">${escapeHtml(gate.cta)}</button>
         </div>`
      : "";

    root.innerHTML = `
      <div class="ap-hud">
        <div class="ap-hud-row">
          <div class="ap-hud-brand">
            <span>Anti-Procrastination</span>
            <span class="ap-hud-deck-tag">${DECK_LABELS[deck] || deck}</span>
          </div>
          <div class="ap-checkpoint-wrap">
            <span class="ap-cp-label">Checkpoint: <strong>${Math.min(ds.checkpointCount, CHECKPOINT_TARGET)} / ${CHECKPOINT_TARGET}</strong></span>
            <div class="ap-cp-segments">${segs}</div>
          </div>
          <div class="ap-pills">
            <button type="button" class="ap-pill ${dueErr > 0 ? "alert-danger" : (pendErr > 0 ? "alert-warn" : "")}" id="ap-pill-err">
              Error Log: ${dueErr} Due${pendErr ? ` · ${pendErr} Pending` : ""}
            </button>
            <button type="button" class="ap-pill ${recCount > 0 ? "alert-danger" : ""}" id="ap-pill-rec">
              Recovery 2×: ${recCount}
            </button>
            ${srsDue > 0 ? `<button type="button" class="ap-pill alert-info" id="ap-pill-srs">SM-2 Due: ${srsDue}</button>` : ""}
            <button type="button" class="ap-pill" id="ap-pill-ms">
              Milestone: ${mi.pct}%${mi.nextMilestone ? ` → ${mi.nextMilestone}%` : " ✓"}
            </button>
            <button type="button" class="ap-pill ${window.SastrasvamWC?.getTodayStats?.().reached ? "alert-ok" : "alert-info"}" id="ap-pill-goal" title="Daily study goal — click to view 14-day heatmap">🎯 ${window.SastrasvamWC?.getTodayStats?.().todayTotal || 0}/${window.SastrasvamWC?.getTodayStats?.().goal || 20}</button>
            <button type="button" class="ap-pill alert-ok" id="ap-pill-streak">🔥 ${state.discipline.streak}d</button>
          </div>
        </div>
        ${gateBannerHtml}
      </div>`;

    document.getElementById("ap-pill-err").onclick = () =>
      dueErr > 0 ? startErrorLogSession(deck) : openErrorInspector(deck, "errors");
    document.getElementById("ap-pill-rec").onclick = () =>
      recCount > 0 ? startRecoverySession(deck) : openErrorInspector(deck, "errors");
    const srsBtn = document.getElementById("ap-pill-srs");
    if (srsBtn) srsBtn.onclick = () => startSrsDueSession(deck);
    document.getElementById("ap-pill-ms").onclick = () => openErrorInspector(deck, "analytics");
    const goalPill = document.getElementById("ap-pill-goal");
    if (goalPill) goalPill.onclick = () => openErrorInspector(deck, "analytics");
    document.getElementById("ap-pill-streak").onclick = () => openErrorInspector(deck, "analytics");
    const launchBtn = document.getElementById("ap-hud-launch-gate");
    if (launchBtn) launchBtn.onclick = () => launchGate(deck, gate);
  }

  function renderLockOverlays() {
    [
      { deck: "dhatu", hostId: "view-flashcard", overlayId: "ap-lock-dhatu" },
      { deck: "avyaya", hostId: "avy-view-flashcards", overlayId: "ap-lock-avyaya" },
      { deck: "tin", hostId: "gd-fc-host-tin", overlayId: "ap-lock-tin" },
      { deck: "sup", hostId: "gd-fc-host-sup", overlayId: "ap-lock-sup" },
      { deck: "krt", hostId: "gd-fc-host-krt", overlayId: "ap-lock-krt" },
      { deck: "taddhita", hostId: "gd-fc-host-taddhita", overlayId: "ap-lock-taddhita" },
    ].forEach(({ deck, hostId, overlayId }) => {
      const host = document.getElementById(hostId);
      if (!host) return;
      host.classList.add("ap-lock-host");
      let ov = document.getElementById(overlayId);
      const gate = getActiveGate(deck);

      if (!gate) {
        if (ov) ov.remove();
        return;
      }
      if (!ov) {
        ov = document.createElement("div");
        ov.id = overlayId;
        ov.className = "ap-lock-overlay";
        host.appendChild(ov);
      }
      ov.innerHTML = `
        <div class="ap-lock-box">
          <div class="ap-lock-icon">${gate.type === "error_due" ? "📋" : gate.type === "recovery" ? "🔁" : gate.type === "milestone" ? "🏆" : "🛡️"}</div>
          <h3>${escapeHtml(gate.title)}</h3>
          <p>${escapeHtml(gate.desc)}</p>
          <div class="ap-lock-actions">
            <button type="button" class="ap-cta-btn danger" id="${overlayId}-go">${escapeHtml(gate.cta)}</button>
            <button type="button" class="ap-cta-btn secondary" id="${overlayId}-ins">Inspect Error Log</button>
          </div>
        </div>`;
      document.getElementById(`${overlayId}-go`).onclick = () => launchGate(deck, gate);
      document.getElementById(`${overlayId}-ins`).onclick = () => openErrorInspector(deck, "errors");
    });
  }

  /* -------------------- Inline SM-2 Grading Injection -------------------- */
  function identifyDisplayedDhatu() {
    const exactId = document.getElementById("flashcard")?.dataset?.cardId;
    if (exactId && maps.dhatuById.has(exactId)) return maps.dhatuById.get(exactId);
    const dhatuTxt = (document.getElementById("back-dhatu")?.textContent || "").trim();
    const metaTxt = (document.getElementById("back-meta")?.textContent || "").trim();
    if (!dhatuTxt) return null;
    const m = metaTxt.match(/(\d+)\s*([PAU])/i);
    if (m) {
      const k = `${dhatuTxt}|${m[1]}|${m[2].toUpperCase()}`;
      if (maps.dhatuByKey.has(k)) return maps.dhatuByKey.get(k);
    }
    return datasets.dhatu.find((c) => c.dhatu === dhatuTxt) || null;
  }

  function identifyDisplayedAvyaya() {
    const exactId = document.getElementById("avy-card")?.dataset?.cardId;
    if (exactId && maps.avyayaById.has(exactId)) return maps.avyayaById.get(exactId);
    const iastTxt = (document.getElementById("avy-back-iast")?.textContent || "").trim();
    if (iastTxt && maps.avyayaByIast.has(iastTxt)) return maps.avyayaByIast.get(iastTxt);
    const wordTxt = (document.getElementById("avy-back-word")?.textContent || "").trim();
    if (wordTxt && maps.avyayaByWord.has(wordTxt)) return maps.avyayaByWord.get(wordTxt);
    return null;
  }

  function hideLegacyRatingButtons() {
    const main = document.querySelector("main") || document.body;
    if (!main) return;
    main.querySelectorAll("button").forEach((b) => {
      if (
        b.closest(".ap-grade-wrap") ||
        b.closest(".ap-hud") ||
        b.closest(".vs-utility-bar") ||
        b.closest(".ap-modal") ||
        b.closest(".vs-modal") ||
        b.closest("#card-back") ||
        b.closest("#card-front") ||
        b.closest("#avy-card-back") ||
        b.closest("#avy-card-front")
      ) {
        return;
      }
      const txt = (b.textContent || "").trim();
      const id = (b.id || "").toLowerCase();
      const isLegacy =
        /still\s*learning|mark\s*mastered/i.test(txt) ||
        /^mastered(?:\s*\(\d+\))?$/i.test(txt) ||
        ["btn-learning", "btn-still-learning", "btn-mastered", "btn-mark-mastered", "avy-btn-master"].includes(id);
      if (isLegacy) {
        b.classList.add("ap-legacy-hidden");
        b.setAttribute("data-ap-killed", "1");
        b.setAttribute("hidden", "");
        b.setAttribute("aria-hidden", "true");
        b.tabIndex = -1;
        b.style.setProperty("display", "none", "important");
      }
    });
  }

  function getCardHostElement(deck) {
    if (deck === "avyaya") return document.getElementById("avy-card");
    const backEl = document.getElementById("card-back");
    if (!backEl) return null;
    return backEl.closest(".card, .flashcard, #flashcard") || backEl.parentElement;
  }

  function renderInlineGradeBar(deck) {
    hideLegacyRatingButtons();
    const barId = deck === "dhatu" ? "ap-grade-dhatu" : "ap-grade-avyaya";
    const backEl = document.getElementById(deck === "dhatu" ? "card-back" : "avy-card-back");
    const cardHost = getCardHostElement(deck);
    if (!cardHost) return;

    // Remove any previously injected inner bar if it lived inside backEl
    let bar = document.getElementById(barId);
    if (bar && backEl && backEl.contains(bar)) {
      bar.remove();
      bar = null;
    }

    if (!bar) {
      bar = document.createElement("div");
      bar.id = barId;
      bar.className = "ap-grade-wrap ap-grade-outside";
      cardHost.insertAdjacentElement("afterend", bar);
    }

    // VerbaVia parity: keep the 4 grading cards ALWAYS visible right outside below the card (before & after flipping!)

    const card = deck === "dhatu" ? identifyDisplayedDhatu() : identifyDisplayedAvyaya();
    if (!card) {
      bar.classList.add("hidden");
      return;
    }

    bar.classList.remove("hidden");
    const ds = state.decks[deck];
    const prev = ds.srs[card.id];
    const err = ds.errorLog[card.id];
    const rec = ds.recoveryQueue[card.id];

    const curMastered = isCardMastered(prev);
    const curStreak = getGoodStreak(prev);
    const badges = [];
    if (!prev) badges.push(`<span class="ap-badge-mini">New Card</span>`);
    else badges.push(`<span class="ap-badge-mini">SM-2: ${prev.interval}d · EF ${prev.ef.toFixed(2)}</span>`);
    if (curMastered) badges.push(`<span class="ap-badge-mini grad">✓ Mastered</span>`);
    else if (curStreak === 1) badges.push(`<span class="ap-badge-mini err">Good 1/2</span>`);
    else if (prev) badges.push(`<span class="ap-badge-mini">Mastery 0/2</span>`);
    if (rec && rec.remaining > 0) badges.push(`<span class="ap-badge-mini leech">2× Rec (${2 - rec.remaining}/2)</span>`);
    if (err && err.stage < 2) badges.push(`<span class="ap-badge-mini err">${err.stage === 0 ? "Day+1" : "Day+3"} Error Log</span>`);
    if (err && err.stage === 2) badges.push(`<span class="ap-badge-mini grad">🎓 Graduated</span>`);
    if (err && err.leech) badges.push(`<span class="ap-badge-mini leech">⚠ Leech (${err.errorCount}×)</span>`);

    const goodMasteryHint = curMastered ? "Review only" : (curStreak >= 1 ? "2/2 ★ Master (+1 CP)" : "2× Good → Checkpoint (1/2)");
    const easyMasteryHint = curMastered ? "Review only" : "1× Best → Checkpoint";

    bar.dataset.cardId = card.id;
    bar.innerHTML = `
      <div class="ap-grade-status">
        <span>Grade Active Recall <span style="opacity:.7">(Keys 1–4 · Mastery: 1× Easy or 2× Good)</span></span>
        <span class="ap-status-badges">${badges.join("")}</span>
      </div>
      <div class="ap-grade-grid">
        <button type="button" class="ap-grade-btn g-again" data-ap-g="again">
          <span class="ap-g-title">1 · Again</span>
          <span class="ap-g-sub">2× Recovery Queue</span>
        </button>
        <button type="button" class="ap-grade-btn g-hard" data-ap-g="hard">
          <span class="ap-g-title">2 · Hard</span>
          <span class="ap-g-sub">Keep in Learning · 2× Rec</span>
        </button>
        <button type="button" class="ap-grade-btn g-good" data-ap-g="good">
          <span class="ap-g-title">3 · Good</span>
          <span class="ap-g-sub">${goodMasteryHint}</span>
        </button>
        <button type="button" class="ap-grade-btn g-easy" data-ap-g="easy">
          <span class="ap-g-title">4 · Best</span>
          <span class="ap-g-sub">${easyMasteryHint}</span>
        </button>
      </div>`;

    bar.onclick = (e) => e.stopPropagation();
    bar.querySelectorAll("[data-ap-g]").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        gradeCard(deck, card.id, btn.dataset.apG);
      });
    });
  }

  /* -------------------- Bootstrap & Observers -------------------- */
  function ensureModalShell() {
    const root = document.getElementById("ap-modal-root");
    if (!root || document.getElementById("ap-modal-backdrop")) return;
    root.innerHTML = `
      <div class="ap-modal-backdrop hidden" id="ap-modal-backdrop" role="dialog" aria-modal="true">
        <div class="ap-modal">
          <div class="ap-modal-head">
            <span class="ap-modal-title" id="ap-modal-title">Anti-Procrastination Engine</span>
            <button type="button" class="ap-modal-close" id="ap-modal-close">✕ Close</button>
          </div>
          <div class="ap-modal-body" id="ap-modal-body"></div>
        </div>
      </div>`;
    document.getElementById("ap-modal-close").onclick = closeModal;
  }

  function attachObservers() {
    // Watch card backs for flip & card change
    [
      { deck: "dhatu", backId: "card-back", coreId: "back-dhatu" },
      { deck: "avyaya", backId: "avy-card-back", coreId: "avy-back-word" },
    ].forEach(({ deck, backId, coreId }) => {
      const backEl = document.getElementById(backId);
      if (backEl) {
        const obs = new MutationObserver(() => {
          if (!backEl.classList.contains("hidden")) {
            lastFlipTs = Date.now();
          }
          renderInlineGradeBar(deck);
        });
        obs.observe(backEl, { attributes: true, attributeFilter: ["class"] });
      }
      const coreEl = document.getElementById(coreId);
      if (coreEl) {
        const obs2 = new MutationObserver(() => {
          renderInlineGradeBar(deck);
          syncMasteryDisplays();
          window.SastrasvamVV?.syncAllDecorations?.();
        });
        obs2.observe(coreEl, { childList: true, characterData: true, subtree: true });
      }
      const frontWordEl = document.getElementById(deck === "dhatu" ? "front-dhatu" : "avy-front-word");
      if (frontWordEl) {
        const obs3 = new MutationObserver(() => {
          renderInlineGradeBar(deck);
          window.SastrasvamVV?.syncAllDecorations?.();
        });
        obs3.observe(frontWordEl, { childList: true, characterData: true, subtree: true });
      }
    });

    // Watch route / nav-tab transitions
    document.querySelectorAll(".nav-tab").forEach((tab) => {
      tab.addEventListener("click", () => {
        setTimeout(() => {
          renderHud();
          renderLockOverlays();
          syncMasteryDisplays();
          renderInlineGradeBar("dhatu");
          renderInlineGradeBar("avyaya");
          window.SastrasvamVV?.syncAllDecorations?.();
        }, 40);
      });
    });
    window.addEventListener("popstate", () => {
      setTimeout(() => {
        renderHud();
        renderLockOverlays();
      }, 40);
    });

    // Keyboard shortcuts 1-4 when card back is open and modal is closed
    document.addEventListener("keydown", (e) => {
      const modalOpen = (document.getElementById("ap-modal-backdrop") && !document.getElementById("ap-modal-backdrop").classList.contains("hidden"));
      if (modalOpen) return;
      if (document.activeElement && ["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName)) return;
      const keyMap = { "1": "again", "2": "hard", "3": "good", "4": "easy" };
      const grade = keyMap[e.key];
      if (!grade) return;

      const deck = detectCurrentRouteDeck();
      if (!deck) return;
      if (e.repeat) return;
      const isFcOpen = deck === "dhatu"
        ? (document.getElementById("view-flashcard") && !document.getElementById("view-flashcard").classList.contains("hidden"))
        : (document.getElementById("avy-view-flashcards") && !document.getElementById("avy-view-flashcards").classList.contains("hidden"));
      if (!isFcOpen) return;
      if (!document.getElementById(deck === "dhatu" ? "ap-grade-dhatu" : "ap-grade-avyaya")?.dataset.cardId) {
        renderInlineGradeBar(deck);
      }

      const bar = document.getElementById(deck === "dhatu" ? "ap-grade-dhatu" : "ap-grade-avyaya");
      const cardId = bar?.dataset.cardId;
      if (cardId) {
        e.preventDefault();
        e.stopImmediatePropagation();
        gradeCard(deck, cardId, grade);
      }
    }, true);
  }

  function registerGrammarDatasets(gData) {
    if (!gData) return;
    for (const mod of ["tin", "sup", "krt", "taddhita"]) {
      const arr = Array.isArray(gData[mod]?.cards) ? gData[mod].cards : [];
      datasets[mod] = arr;
      for (const c of arr) maps.grammarById.set(c.id, c);
    }
    syncMasteryDisplays();
    renderHud();
  }

  async function init() {
    ensureModalShell();
    try {
      const [dRes, aRes, gRes] = await Promise.all([
        window.SastrasvamCache ? window.SastrasvamCache.getDhatus() : fetch("/data/dhatus.json").then((r) => (r.ok ? r.json() : [])),
        window.SastrasvamCache ? window.SastrasvamCache.getAvyayas() : fetch("/data/avyayas.json").then((r) => (r.ok ? r.json() : [])),
        window.SastrasvamCache ? window.SastrasvamCache.getGrammar() : fetch("/data/grammar_modules.json").then((r) => (r.ok ? r.json() : null)),
      ]);
      datasets.dhatu = Array.isArray(dRes) ? dRes : [];
      datasets.avyaya = Array.isArray(aRes) ? aRes : [];
      if (gRes) registerGrammarDatasets(gRes);

      for (const c of datasets.dhatu) {
        maps.dhatuById.set(c.id, c);
        maps.dhatuByKey.set(`${c.dhatu}|${c.gana}|${c.pada}`, c);
      }
      for (const c of datasets.avyaya) {
        maps.avyayaById.set(c.id, c);
        maps.avyayaByIast.set(c.iast, c);
        maps.avyayaByWord.set(c.avyaya, c);
      }
    } catch (err) {
      console.error("[SastrasvamAP] Failed loading datasets:", err);
    }

    attachObservers();
    hideLegacyRatingButtons();
    renderHud();
    renderLockOverlays();
    syncMasteryDisplays();
    renderInlineGradeBar("dhatu");
    renderInlineGradeBar("avyaya");

    // Delayed second pass in case app.js / avyaya.js finishes async init slightly after
    window.SastrasvamHome?.syncHomeIfVisible?.();
    tryAutoRestoreOpenSession();
    setTimeout(() => {
      renderHud();
      renderLockOverlays();
      syncMasteryDisplays();
    }, 350);
  }

  function reloadFromStorage() {
    state = sanitizeAllDecks(loadState());
    syncNativeMastery("dhatu");
    syncNativeMastery("avyaya");
    renderHud();
    renderLockOverlays();
    syncMasteryDisplays();
    renderInlineGradeBar("dhatu");
    renderInlineGradeBar("avyaya");
    window.SastrasvamGrammarDecks?.renderActiveModule?.();
    window.SastrasvamHome?.syncHomeIfVisible?.();
  }

  window.addEventListener("storage", (e) => {
    if (e.key === STORAGE_KEY) reloadFromStorage();
  });

  window.SastrasvamAP = {
    getState: () => state,
    getLastGradeMeta: () => lastGradeMeta,
    reloadFromStorage,
    isCardMastered,
    getGoodStreak,
    getMasteredCount,
    syncMasteryDisplays,
    gradeCard,
    previewIntervalLabel,
    registerGrammarDatasets,
    openErrorInspector,
    renderHud,
    renderLockOverlays,
    renderInlineGradeBar,
    enqueueToRecovery: (deck, cardId, reason = "reader_gap") => {
      if (!state.decks[deck] || !cardId) return false;
      enqueueRecovery(deck, cardId, reason);
      saveState();
      renderHud();
      renderLockOverlays();
      return true;
    },
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
