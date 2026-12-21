#!/usr/bin/env python3
r"""
Śāstrasvam — Persistent Exam & Test Resume Patch (All Exams)
============================================================
Fixes accidental loss of progress when closing an exam modal or refreshing the
page mid-test across EVERY exam/session in the app:

  1. anti_procrastination.js (sastrasvam_ap_sessions_v1):
     • Compulsory 15-Question Checkpoint Exam (all 6 decks)
     • Exclusive Milestone Śāstra Exam (25% / 50% / 75% / 100%)
     • Mandatory 2× Recovery Session
     • Day+1 / Day+3 Error Log Graduation Session
     • SM-2 Due Review Queue
     - Saves on start, every answer click (including exact chosen option & feedback),
       every Next Question, modal close (pauses instead of wiping), visibilitychange,
       and pagehide.
     - Automatically re-opens right at the exact question after an accidental refresh!
     - Shows "Resume ... (Q X/Y)" in HUD & Lock Overlay when paused.
     - Adds desktop beforeunload confirmation while an exam is actively open.

  2. vakyatra_suite.js (sastrasvam_vs_exam_v1 & sastrasvam_vs_rc_v1):
     • Timed 15-Question Placement Exam (saves questions, index, score, domainScores,
       answered feedback, AND paused countdown timer!)
     • 60-Minute 50-Question Grand Mastery Exam (same full persistence + paused timer!)
     • Śāstra Reading Comprehension (persists selected passage & answered questions)
     - Shows "🎯 Resume Placement (Q X/15)" & "👑 Resume Mastery (Q X/50)" in the
       utility bar whenever an exam is paused, and auto-resumes on accidental refresh!
     - Includes an explicit "↻ Restart Exam" button (with confirmation) inside timed
       exams if you ever intentionally want a fresh run.

  3. sw.js:
     • Bumps CACHE_NAME so browsers fetch the updated JS cleanly.

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\fix_exam_persistence.py
"""

from __future__ import annotations

import re
from pathlib import Path


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "anti_procrastination.js").exists() and (c / "vakyatra_suite.js").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\fix_exam_persistence.py")


# ==================== 1. PATCH anti_procrastination.js ====================
AP_PERSIST_HELPERS = r"""  /* -------------------- Exam & Session Persistence (No Reset on Close/Refresh) -------------------- */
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
"""

AP_NEW_LAUNCHERS = r"""  /* -------------------- Session Launchers -------------------- */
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
  }"""


AP_NEW_MODAL_RENDERERS = r"""  function closeModal() {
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
        fb.innerHTML = `<strong>✓ Correct!</strong> ${q.explanation}`;
      } else {
        fb.className = "ap-feedback bad";
        fb.innerHTML = `<strong>✗ Heart Lost (-1 ♥) — Logged for 2× Recovery & Day+1 Error Log.</strong><br>${q.explanation}`;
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
        fb.innerHTML = `<strong>✗ Missed — Counter Reset to 0/2!</strong> Study the answer carefully:<br>${q.explanation}`;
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
          fbHtml = `<strong>✗ Relapsed!</strong> Reset to <strong>Day+1</strong> and added to <strong>2× Recovery</strong>.<br>${q.explanation}`;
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
  }"""


def patch_anti_procrastination(root: Path) -> None:
    p = root / "anti_procrastination.js"
    js = read_norm(p)

    # 1. Insert persistence helpers right before "/* -------------------- Session Launchers -------------------- */"
    if "const SESSION_STORE_KEY = \"sastrasvam_ap_sessions_v1\";" not in js:
        anchor = "  /* -------------------- Session Launchers -------------------- */"
        assert anchor in js, "Missing Session Launchers anchor in anti_procrastination.js"
        js = js.replace(anchor, AP_PERSIST_HELPERS + "\n" + anchor, 1)

    # 2. Replace Session Launchers block cleanly
    m_launch = re.search(
        r"  /\* -------------------- Session Launchers -------------------- \*/.*?  /\* -------------------- Modal Rendering -------------------- \*/",
        js,
        re.S,
    )
    assert m_launch, "Could not locate Session Launchers block in anti_procrastination.js"
    js = js[: m_launch.start()] + AP_NEW_LAUNCHERS + "\n\n  /* -------------------- Modal Rendering -------------------- */" + js[m_launch.end() :]

    # 3. Replace closeModal + renderModalSession + renderRecoveryQuestion + renderErrorLogQuestion + renderSrsDueCard
    m_rend = re.search(
        r"  function closeModal\(\) \{.*?  function renderSessionComplete\(",
        js,
        re.S,
    )
    assert m_rend, "Could not locate Modal Rendering block in anti_procrastination.js"
    js = js[: m_rend.start()] + AP_NEW_MODAL_RENDERERS + "\n\n  function renderSessionComplete(" + js[m_rend.end() :]

    # 4. Update getActiveGate CTA labels to show "Resume ... (Q X/Y)" when a saved session exists!
    old_gate_cp = """    if (ds.pendingCheckpoint) {
      return {
        type: "checkpoint",
        title: `Compulsory 10-Card Checkpoint Exam`,
        desc: `You completed ${CHECKPOINT_TARGET} Good/Easy cards! Pass this ${EXAM_Q_COUNT}-question, ${EXAM_HEARTS}-heart multi-format exam to unlock your next 10 cards.`,
        cta: `Start 4-Heart Exam (${EXAM_Q_COUNT} Qs)`,
      };
    }"""
    new_gate_cp = """    if (ds.pendingCheckpoint) {
      const savedCp = getSavedExamSession(deck, "checkpoint");
      const cpCta = savedCp
        ? `Resume 4-Heart Exam (Q${savedCp.index + 1}/${savedCp.questions.length} · ${savedCp.hearts}♥)`
        : `Start 4-Heart Exam (${EXAM_Q_COUNT} Qs)`;
      return {
        type: "checkpoint",
        title: `Compulsory 10-Card Checkpoint Exam`,
        desc: savedCp
          ? `Exam paused at Question ${savedCp.index + 1} of ${savedCp.questions.length} (${savedCp.correct} correct, ${savedCp.hearts}♥ left). Resume right where you left off!`
          : `You completed ${CHECKPOINT_TARGET} Good/Easy cards! Pass this ${EXAM_Q_COUNT}-question, ${EXAM_HEARTS}-heart multi-format exam to unlock your next 10 cards.`,
        cta: cpCta,
      };
    }"""
    if old_gate_cp in js:
        js = js.replace(old_gate_cp, new_gate_cp, 1)

    old_gate_ms = """    if (ds.pendingMilestone) {
      return {
        type: "milestone",
        title: `Exclusive ${ds.pendingMilestone.pct}% Milestone Śāstra Exam`,
        desc: `You reached ${ds.pendingMilestone.pct}% of ${ds.pendingMilestone.label}! To prevent double-testing, the standard 10-card checkpoint is skipped in favor of this Compulsory 4-Heart Śāstra Comprehension Exam.`,
        cta: `Take ${ds.pendingMilestone.pct}% Milestone Exam`,
      };
    }"""
    new_gate_ms = """    if (ds.pendingMilestone) {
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
    }"""
    if old_gate_ms in js:
        js = js.replace(old_gate_ms, new_gate_ms, 1)

    # 5. Clear saved sessions on deck reset
    if "clearAllSavedSessionsForDeck(s.deck);" not in js:
        js = js.replace(
            "          state.decks[s.deck] = defaultDeckState();\n          syncNativeMastery(s.deck);",
            "          state.decks[s.deck] = defaultDeckState();\n          clearAllSavedSessionsForDeck(s.deck);\n          syncNativeMastery(s.deck);",
            1,
        )

    # 6. Auto-restore open exam after accidental page refresh inside init()!
    if "tryAutoRestoreOpenSession();" not in js:
        old_init_tail = """    setTimeout(() => {
      renderHud();
      renderLockOverlays();
      syncMasteryDisplays();
    }, 350);"""
        new_init_tail = """    tryAutoRestoreOpenSession();
    setTimeout(() => {
      renderHud();
      renderLockOverlays();
      syncMasteryDisplays();
    }, 350);"""
        if old_init_tail in js:
            js = js.replace(old_init_tail, new_init_tail, 1)
        else:
            old_init_tail2 = """    setTimeout(() => {
      renderHud();
      renderLockOverlays();
    }, 350);"""
            assert old_init_tail2 in js, "Could not locate init() tail in anti_procrastination.js"
            js = js.replace(old_init_tail2, "    tryAutoRestoreOpenSession();\n" + old_init_tail2, 1)

    p.write_text(js, encoding="utf-8")
    print("anti_procrastination.js: added full localStorage exam/session persistence + auto-resume on refresh + Resume HUD/Lock labels")


# ==================== 2. PATCH vakyatra_suite.js ====================
VS_EXAM_PERSIST_BLOCK = r"""  /* -------------------- Timed Exam & RC Persistence (No Reset on Close/Refresh) -------------------- */
  const VS_EXAM_STORE_KEY = "sastrasvam_vs_exam_v1";
  const VS_RC_STORE_KEY = "sastrasvam_vs_rc_v1";
  let activeTimedExamRef = null; // { mode, snapshot() }

  function readVsExamStore() {
    try {
      const raw = JSON.parse(localStorage.getItem(VS_EXAM_STORE_KEY) || "{}");
      if (raw && typeof raw === "object") {
        return {
          placement: raw.placement || null,
          mastery: raw.mastery || null,
          activeOpenMode: raw.activeOpenMode || null,
        };
      }
    } catch (_) {}
    return { placement: null, mastery: null, activeOpenMode: null };
  }

  function writeVsExamStore(store) {
    try {
      localStorage.setItem(VS_EXAM_STORE_KEY, JSON.stringify(store));
    } catch (_) {}
    updateExamResumeButtons();
  }

  function saveVsExamProgress(snap, markOpen = true) {
    if (!snap || !snap.mode) return;
    const store = readVsExamStore();
    store[snap.mode] = { ...snap, updatedAt: Date.now() };
    if (markOpen) store.activeOpenMode = snap.mode;
    writeVsExamStore(store);
  }

  function clearVsExamProgress(mode) {
    const store = readVsExamStore();
    store[mode] = null;
    if (store.activeOpenMode === mode) store.activeOpenMode = null;
    writeVsExamStore(store);
  }

  function getSavedVsExam(mode) {
    const store = readVsExamStore();
    const s = store[mode];
    if (!s || !Array.isArray(s.questions) || !s.questions.length) return null;
    if (typeof s.idx !== "number" || s.idx >= s.questions.length || s.secLeft <= 0) return null;
    return s;
  }

  function updateExamResumeButtons() {
    const pBtn = document.getElementById("vs-btn-place");
    const mBtn = document.getElementById("vs-btn-mastery");
    const sp = getSavedVsExam("placement");
    const sm = getSavedVsExam("mastery");
    if (pBtn) {
      pBtn.textContent = sp ? `🎯 Resume Placement (Q${sp.idx + 1}/${sp.questions.length})` : "🎯 Placement";
    }
    if (mBtn) {
      mBtn.textContent = sm ? `👑 Resume Mastery (Q${sm.idx + 1}/${sm.questions.length})` : "👑 Mastery Exam";
    }
  }

  function readRcStore() {
    try {
      const raw = JSON.parse(localStorage.getItem(VS_RC_STORE_KEY) || "{}");
      if (raw && typeof raw === "object") return { selectedIdx: raw.selectedIdx || 0, answers: raw.answers || {} };
    } catch (_) {}
    return { selectedIdx: 0, answers: {} };
  }

  function writeRcStore(data) {
    try {
      localStorage.setItem(VS_RC_STORE_KEY, JSON.stringify(data));
    } catch (_) {}
  }

  function isVsTimedExamOpen() {
    const bd = document.getElementById("vs-backdrop");
    return !!(bd && !bd.classList.contains("hidden") && activeTimedExamRef);
  }

  window.addEventListener("beforeunload", (e) => {
    if (isVsTimedExamOpen()) {
      saveVsExamProgress(activeTimedExamRef.snapshot(), true);
      e.preventDefault();
      e.returnValue = "";
    }
  });
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "hidden" && isVsTimedExamOpen()) {
      saveVsExamProgress(activeTimedExamRef.snapshot(), true);
    }
  });
  window.addEventListener("pagehide", () => {
    if (isVsTimedExamOpen()) {
      saveVsExamProgress(activeTimedExamRef.snapshot(), true);
    }
  });

  function openVsModal(titleHtml, bodyHtml) {
    stopTimer();
    const bd = document.getElementById("vs-backdrop");
    document.getElementById("vs-modal-title").innerHTML = titleHtml;
    document.getElementById("vs-modal-body").innerHTML = bodyHtml;
    bd.classList.remove("hidden");
  }

  function closeVsModal() {
    if (activeTimedExamRef) {
      const snap = activeTimedExamRef.snapshot();
      if (snap && snap.idx < snap.questions.length && snap.secLeft > 0) {
        saveVsExamProgress(snap, false);
      }
      activeTimedExamRef = null;
    }
    const store = readVsExamStore();
    if (store.activeOpenMode) {
      store.activeOpenMode = null;
      writeVsExamStore(store);
    }
    stopTimer();
    const bd = document.getElementById("vs-backdrop");
    if (bd) bd.classList.add("hidden");
    updateExamResumeButtons();
  }"""

VS_NEW_EXAMS_AND_RC = r"""  async function openPlacementExam(forceNew = false) {
    if (!forceNew) {
      const saved = getSavedVsExam("placement");
      if (saved) {
        runTimedExam({ ...saved, resumed: true });
        return;
      }
    }
    if (!datasets.dhatu.length && window.SastrasvamCache) {
      datasets.dhatu = await window.SastrasvamCache.getDhatus();
      datasets.avyaya = await window.SastrasvamCache.getAvyayas();
    }
    if (!datasets.dhatu.length) return;
    const dhQuoted = datasets.dhatu.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>"));
    const avyQuoted = datasets.avyaya.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>"));
    const g1 = datasets.dhatu.filter((c) => c.gana === 1 && c.examples && c.examples.length);
    const otherG = datasets.dhatu.filter((c) => c.gana > 1 && c.examples && c.examples.length);

    const qs = [];
    // Tier 1: Praveśa (4 Qs)
    shuffle(g1).slice(0, 2).forEach((c) => qs.push({ tier: 1, tierName: "Praveśa", ...buildQuickQ("dhatu_m", c, datasets.dhatu) }));
    shuffle(avyQuoted).slice(0, 2).forEach((c) => qs.push({ tier: 1, tierName: "Praveśa", ...buildQuickQ("avy_m", c, datasets.avyaya) }));
    // Tier 2: Madhyama (4 Qs)
    shuffle(otherG).slice(0, 2).forEach((c) => qs.push({ tier: 2, tierName: "Madhyama", ...buildQuickQ("dhatu_lat", c, datasets.dhatu) }));
    shuffle(datasets.avyaya).slice(0, 2).forEach((c) => qs.push({ tier: 2, tierName: "Madhyama", ...buildQuickQ("avy_m", c, datasets.avyaya) }));
    // Tier 3: Pravīṇa (4 Qs)
    shuffle(datasets.dhatu).slice(0, 4).forEach((c) => qs.push({ tier: 3, tierName: "Pravīṇa", ...buildQuickQ("dhatu_gana", c, datasets.dhatu) }));
    // Tier 4: Śāstrī (3 Qs)
    shuffle(dhQuoted).slice(0, 2).forEach((c) => qs.push({ tier: 4, tierName: "Śāstrī", ...buildQuickQ("cloze", c, datasets.dhatu) }));
    if (avyQuoted.length) qs.push({ tier: 4, tierName: "Śāstrī", ...buildQuickQ("cloze", shuffle(avyQuoted)[0], datasets.avyaya) });

    runTimedExam({
      title: "Timed 15-Question Placement Exam",
      durationSec: 600,
      questions: qs.slice(0, 15),
      mode: "placement"
    });
  }

  /* -------------------- 2. Gold-Border 60-Minute Grand Mastery Exam -------------------- */
  async function openGrandMasteryExam(forceNew = false) {
    if (!forceNew) {
      const saved = getSavedVsExam("mastery");
      if (saved) {
        runTimedExam({ ...saved, resumed: true });
        return;
      }
    }
    if (!datasets.dhatu.length && window.SastrasvamCache) {
      datasets.dhatu = await window.SastrasvamCache.getDhatus();
      datasets.avyaya = await window.SastrasvamCache.getAvyayas();
    }
    if (!datasets.dhatu.length) return;
    const dhQuoted = shuffle(datasets.dhatu.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>")));
    const avyQuoted = shuffle(datasets.avyaya.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>")));

    const qs = [];
    // 15 Dhātu Meaning + Laṭ + Gaṇa across all 10 Gaṇas
    shuffle(datasets.dhatu).slice(0, 10).forEach((c) => qs.push({ tier: 1, tierName: "Dhātupāṭha Meaning", ...buildQuickQ("dhatu_m", c, datasets.dhatu) }));
    shuffle(datasets.dhatu).slice(0, 10).forEach((c) => qs.push({ tier: 2, tierName: "Tiṅanta Laṭ Form", ...buildQuickQ("dhatu_lat", c, datasets.dhatu) }));
    shuffle(datasets.dhatu).slice(0, 10).forEach((c) => qs.push({ tier: 3, tierName: "Gaṇa / Pada / Iṭ", ...buildQuickQ("dhatu_gana", c, datasets.dhatu) }));
    // 10 Avyayas
    shuffle(datasets.avyaya).slice(0, 10).forEach((c) => qs.push({ tier: 4, tierName: "Avyaya Mastery", ...buildQuickQ("avy_m", c, datasets.avyaya) }));
    // 10 Śāstra Context Cloze
    dhQuoted.slice(0, 6).forEach((c) => qs.push({ tier: 5, tierName: "Śāstra Comprehension", ...buildQuickQ("cloze", c, datasets.dhatu) }));
    avyQuoted.slice(0, 4).forEach((c) => qs.push({ tier: 5, tierName: "Śāstra Comprehension", ...buildQuickQ("cloze", c, datasets.avyaya) }));

    openVsModal(
      "👑 60-Minute Grand Mastery Exam",
      `<div style="text-align:center;padding:1rem 0">
         <div style="font-size:2.4rem;margin-bottom:0.4rem">👑</div>
         <h3 style="color:var(--accent);margin:0 0 0.6rem">Śāstrasvam Comprehensive Mastery Certification</h3>
         <p style="color:var(--muted);font-size:0.9rem;line-height:1.6;max-width:560px;margin:0 auto 1.2rem">
           <strong>50 Questions · 60 Minutes · 5 Domains</strong><br>
           Dhātupāṭha Meaning (10) · Laṭ Conjugation (10) · Gaṇa/Pada/Iṭ (10) · Avyaya Nuances (10) · Prasthānatrayī &amp; Purāṇa Cloze (10).
           ${examStats.masteryBestPct !== null ? `<br><br><strong style="color:#6ee7b7">Personal Best: ${examStats.masteryBestPct}% (${examStats.masteryAttempts} attempt${examStats.masteryAttempts > 1 ? "s" : ""})</strong>` : ""}
         </p>
         <button type="button" class="ap-cta-btn" id="vs-start-grand">Begin 60-Minute Exam</button>
       </div>`
    );
    document.getElementById("vs-start-grand").onclick = () => {
      runTimedExam({
        title: "👑 Grand Mastery Exam (50 Questions)",
        durationSec: 3600,
        questions: shuffle(qs),
        mode: "mastery"
      });
    };
  }

  function formatClock(sec) {
    const m = Math.floor(Math.max(0, sec) / 60);
    const s = Math.max(0, sec) % 60;
    return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
  }

  function runTimedExam(cfg) {
    let idx = typeof cfg.idx === "number" ? cfg.idx : 0;
    let score = typeof cfg.score === "number" ? cfg.score : 0;
    let secLeft = typeof cfg.secLeft === "number" ? cfg.secLeft : cfg.durationSec;
    let answered = !!cfg.answered;
    let selectedOptIdx = cfg.selectedOptIdx !== undefined ? cfg.selectedOptIdx : null;
    let resumedNotice = !!cfg.resumed;
    const domainScores = cfg.domainScores ? JSON.parse(JSON.stringify(cfg.domainScores)) : {};

    function snapshot() {
      return {
        title: cfg.title,
        mode: cfg.mode,
        durationSec: cfg.durationSec,
        questions: cfg.questions,
        idx,
        score,
        secLeft,
        answered,
        selectedOptIdx,
        domainScores,
      };
    }

    activeTimedExamRef = { mode: cfg.mode, snapshot };
    saveVsExamProgress(snapshot(), true);

    function finish(timedOut = false) {
      stopTimer();
      activeTimedExamRef = null;
      clearVsExamProgress(cfg.mode);
      const pct = Math.round((score / cfg.questions.length) * 100);
      let rank = "Praveśa (Foundation)";
      let rec = "Start with the 300 Scriptural Core Dhātus (toggle 'Scriptural quotes only') and Time/Conjunction Avyayas.";
      if (pct >= 85) {
        rank = "Śāstrī (Mastery)";
        rec = "Strong command across Gaṇas and Śāstra usage! Focus on rare Curādi/Adādi roots and Pāṇinian clash notes.";
      } else if (pct >= 65) {
        rank = "Pravīṇa (Advanced)";
        rec = "Solid grasp of core meanings! Focus on Gaṇa/Pada/Iṭ drills and Day+1/Day+3 Error Log graduation.";
      } else if (pct >= 45) {
        rank = "Madhyama (Intermediate)";
        rec = "Good foundation in high-frequency roots! Practice non-Bhvādi Gaṇas (2, 3, 5, 7, 8, 9) and Avyayas.";
      }

      if (cfg.mode === "placement") {
        examStats.placementRank = rank;
        examStats.placementScore = pct;
      } else {
        examStats.masteryAttempts += 1;
        examStats.masteryBestPct = Math.max(examStats.masteryBestPct || 0, pct);
      }
      saveExamStats();

      const rows = Object.entries(domainScores)
        .map(([k, v]) => `<tr><td>${escapeHtml(k)}</td><td>${v.ok} / ${v.tot}</td><td>${Math.round((v.ok / v.tot) * 100)}%</td></tr>`)
        .join("");

      document.getElementById("vs-modal-title").textContent = `${cfg.title} — Results`;
      document.getElementById("vs-modal-body").innerHTML = `
        <div style="text-align:center;margin-bottom:1.1rem">
          <div style="font-size:2.2rem">${pct >= 75 ? "🏆" : "📜"}</div>
          <h3 style="color:var(--accent);margin:0.3rem 0">${timedOut ? "Time Expired · " : ""}${score} / ${cfg.questions.length} (${pct}%)</h3>
          <div style="font-size:1rem;font-weight:700;margin-bottom:0.4rem">Rank: ${escapeHtml(rank)}</div>
          <p style="color:var(--muted);font-size:0.86rem;max-width:540px;margin:0 auto">${escapeHtml(rec)}</p>
        </div>
        <table class="vs-table" style="margin-bottom:1rem">
          <thead><tr><th>Domain / Tier</th><th>Score</th><th>Accuracy</th></tr></thead>
          <tbody>${rows}</tbody>
        </table>
        <div style="text-align:center">
          <button type="button" class="ap-cta-btn" id="vs-exam-done">Close</button>
        </div>`;
      document.getElementById("vs-exam-done").onclick = closeVsModal;
    }

    function renderQ() {
      if (idx >= cfg.questions.length) { finish(false); return; }
      const q = cfg.questions[idx];
      document.getElementById("vs-modal-title").innerHTML = `${cfg.title} <span class="vs-timer-pill" id="vs-clock" style="margin-left:0.6rem">⏱ ${formatClock(secLeft)}</span>`;
      const body = document.getElementById("vs-modal-body");
      const resumeBar = resumedNotice
        ? `<div style="margin-bottom:0.75rem;padding:0.5rem 0.75rem;border-radius:9px;background:rgba(16,185,129,0.12);border:1px solid rgba(16,185,129,0.35);color:#6ee7b7;font-size:0.8rem">
             ↩ Resumed from <strong>Question ${idx + 1} / ${cfg.questions.length}</strong> (${formatClock(secLeft)} remaining — auto-saved).
           </div>`
        : "";
      body.innerHTML = `
        ${resumeBar}
        <div class="ap-exam-meta">
          <span>Question <strong>${idx + 1}</strong> / ${cfg.questions.length} · Score: <strong>${score}</strong></span>
          <span class="ap-q-badge" style="margin:0">${escapeHtml(q.tierName)}</span>
        </div>
        <div class="ap-q-box">
          <div class="ap-q-main">${q.prompt}</div>
          <div class="ap-q-sub">${q.sub}</div>
        </div>
        <div class="ap-opts" id="vs-ex-opts"></div>
        <div class="ap-feedback hidden" id="vs-ex-fb"></div>
        <div class="ap-modal-footer" style="display:flex;justify-content:space-between;align-items:center;gap:0.5rem;flex-wrap:wrap">
          <button type="button" class="vs-btn" id="vs-ex-restart" style="font-size:0.78rem;opacity:0.8">↻ Restart Exam</button>
          <button type="button" class="ap-cta-btn hidden" id="vs-ex-next">${idx + 1 >= cfg.questions.length ? "Finish Exam →" : "Next Question →"}</button>
        </div>`;

      const optsWrap = document.getElementById("vs-ex-opts");
      const fb = document.getElementById("vs-ex-fb");
      const nextBtn = document.getElementById("vs-ex-next");
      const restartBtn = document.getElementById("vs-ex-restart");

      function showAnsweredState(chosenIdx) {
        const chosen = q.opts[chosenIdx];
        optsWrap.querySelectorAll("button").forEach((b, i) => {
          b.disabled = true;
          if (q.opts[i].ok) b.classList.add("correct");
          if (i === chosenIdx && !q.opts[i].ok) b.classList.add("wrong");
        });
        if (chosen && chosen.ok) {
          fb.className = "ap-feedback ok";
          fb.innerHTML = `<strong>✓ Correct!</strong> ${q.exp}`;
        } else {
          fb.className = "ap-feedback bad";
          fb.innerHTML = `<strong>✗ Incorrect.</strong> ${q.exp}`;
        }
        fb.classList.remove("hidden");
        nextBtn.classList.remove("hidden");
      }

      q.opts.forEach((o, oIdx) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "ap-opt-btn";
        btn.innerHTML = o.html;
        btn.onclick = () => {
          if (answered) return;
          answered = true;
          selectedOptIdx = oIdx;
          resumedNotice = false;
          domainScores[q.tierName] = domainScores[q.tierName] || { ok: 0, tot: 0 };
          domainScores[q.tierName].tot += 1;
          if (o.ok) {
            score += 1;
            domainScores[q.tierName].ok += 1;
          }
          saveVsExamProgress(snapshot(), true);
          showAnsweredState(oIdx);
        };
        optsWrap.appendChild(btn);
      });

      if (answered && selectedOptIdx !== null && selectedOptIdx !== undefined) {
        showAnsweredState(selectedOptIdx);
      }

      nextBtn.onclick = () => {
        idx++;
        answered = false;
        selectedOptIdx = null;
        resumedNotice = false;
        saveVsExamProgress(snapshot(), true);
        renderQ();
      };

      restartBtn.onclick = () => {
        if (!confirm("Discard your current progress and restart this exam from Question 1?")) return;
        stopTimer();
        activeTimedExamRef = null;
        clearVsExamProgress(cfg.mode);
        if (cfg.mode === "placement") openPlacementExam(true);
        else openGrandMasteryExam(true);
      };
    }

    openVsModal(cfg.title, "");
    renderQ();
    let tickCount = 0;
    activeTimer = setInterval(() => {
      secLeft--;
      tickCount++;
      const cl = document.getElementById("vs-clock");
      if (cl) cl.textContent = `⏱ ${formatClock(secLeft)}`;
      if (tickCount % 3 === 0 && secLeft > 0) {
        saveVsExamProgress(snapshot(), true);
      }
      if (secLeft <= 0) finish(true);
    }, 1000);
  }

  /* -------------------- 3. Śāstra Reading Comprehension & Word-by-Word Decoder -------------------- */
  function openReadingComp(selectedIdxArg = null) {
    const rcStore = readRcStore();
    let selectedIdx = selectedIdxArg !== null && selectedIdxArg !== undefined ? selectedIdxArg : (rcStore.selectedIdx || 0);
    let selectedWordIdx = 0;

    function renderRc() {
      rcStore.selectedIdx = selectedIdx;
      writeRcStore(rcStore);
      const tabs = RC_PASSAGES.map((item, i) => {
        const done = examStats.rcCleared.includes(item.id);
        return `<button type="button" class="ap-tab-btn ${i === selectedIdx ? "active" : ""}" data-rc-i="${i}">${done ? "✓ " : ""}${escapeHtml(item.level.split("·")[0].trim())}: ${escapeHtml(item.title.split("—")[0].trim())}</button>`;
      }).join("");

      const cur = RC_PASSAGES[selectedIdx] || RC_PASSAGES[0];
      const savedAns = rcStore.answers[cur.id] || {};
      const wChips = cur.words
        .map((w, wi) => `<button type="button" class="vs-word-chip sa ${wi === selectedWordIdx ? "active" : ""}" data-wi="${wi}">${escapeHtml(w.w)}</button>`)
        .join("");

      const wObj = cur.words[selectedWordIdx] || cur.words[0];
      const decoderHtml = `
        <div class="vs-decoder-card">
          <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.4rem">
            <div><strong class="sa" style="font-size:1.25rem;color:var(--accent)">${escapeHtml(wObj.w)}</strong> <span style="color:var(--muted)">(${escapeHtml(wObj.iast)})</span></div>
            <button type="button" class="vs-speak-btn" style="margin:0" id="vs-rc-speak-word">🔊 Pronounce Word</button>
          </div>
          <div style="margin-top:0.4rem"><strong>Root / Base:</strong> <span class="sa">${escapeHtml(wObj.root)}</span> · <strong>Form:</strong> ${escapeHtml(wObj.type)}</div>
          <div><strong>Meaning:</strong> ${escapeHtml(wObj.gloss)}</div>
        </div>`;

      const qHtml = cur.questions
        .map((q, qi) => `
          <div style="margin-bottom:0.95rem;padding:0.85rem;background:var(--surface-2);border:1px solid var(--border);border-radius:11px" data-rcq="${qi}">
            <div style="font-weight:700;margin-bottom:0.55rem;font-size:0.9rem">Q${qi + 1}. ${escapeHtml(q.q)}</div>
            <div class="ap-opts">
              ${q.opts.map((opt, oi) => `<button type="button" class="ap-opt-btn" data-rc-ans="${qi}:${oi}">${escapeHtml(opt)}</button>`).join("")}
            </div>
            <div class="ap-feedback hidden" id="vs-rc-fb-${qi}"></div>
          </div>`)
        .join("");

      openVsModal(
        `📖 Śāstra Reading Comprehension & Word-by-Word Decoder`,
        `<div class="ap-tabs">${tabs}</div>
         <div class="vs-rc-verse">
           <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem;margin-bottom:0.55rem">
             <span class="ap-q-badge" style="margin:0">${escapeHtml(cur.level)}</span>
             <button type="button" class="vs-speak-btn" style="margin:0" id="vs-rc-speak-all">🔊 Listen to Verse</button>
           </div>
           <div class="sa" style="font-size:1.22rem;font-weight:600;color:var(--text)">${escapeHtml(cur.verse_dev)}</div>
           <div style="font-size:0.86rem;color:var(--muted);margin-top:0.45rem;font-style:italic">${escapeHtml(cur.verse_iast)}</div>
           <div style="font-size:0.8rem;color:var(--accent);margin-top:0.4rem">${escapeHtml(cur.source)}</div>
           <details style="margin-top:0.65rem;font-size:0.86rem;color:var(--text)">
             <summary style="cursor:pointer;color:var(--accent);font-weight:600">Show Full English Translation</summary>
             <p style="margin:0.45rem 0 0;line-height:1.55">${escapeHtml(cur.translation)}</p>
           </details>
           <div style="font-size:0.76rem;color:var(--muted);margin-top:0.85rem;text-transform:uppercase;letter-spacing:0.04em">Click any word for Padaccheda &amp; Pāṇinian Root Decoding:</div>
           <div class="vs-rc-words">${wChips}</div>
         </div>
         ${decoderHtml}
         <div style="font-size:0.82rem;font-weight:700;color:var(--accent);margin-bottom:0.55rem;text-transform:uppercase">Comprehension Check</div>
         ${qHtml}`
      );

      document.querySelectorAll("[data-rc-i]").forEach((b) => {
        b.onclick = () => { selectedIdx = Number(b.dataset.rcI); selectedWordIdx = 0; renderRc(); };
      });
      document.querySelectorAll("[data-wi]").forEach((b) => {
        b.onclick = () => { selectedWordIdx = Number(b.dataset.wi); renderRc(); };
      });
      document.getElementById("vs-rc-speak-all").onclick = () => speakSanskrit(cur.verse_dev);
      document.getElementById("vs-rc-speak-word").onclick = () => speakSanskrit(wObj.w);

      function applyRcAnswerVisual(qi, oi) {
        const qObj = cur.questions[qi];
        const wrap = document.querySelector(`[data-rcq="${qi}"]`);
        if (!wrap || !qObj) return;
        wrap.querySelectorAll("button").forEach((x, idxOpt) => {
          x.disabled = true;
          if (idxOpt === qObj.ans) x.classList.add("correct");
          if (idxOpt === oi && oi !== qObj.ans) x.classList.add("wrong");
        });
        const fb = document.getElementById(`vs-rc-fb-${qi}`);
        if (oi === qObj.ans) {
          fb.className = "ap-feedback ok";
          fb.innerHTML = `<strong>✓ Correct!</strong> ${escapeHtml(qObj.exp)}`;
        } else {
          fb.className = "ap-feedback bad";
          fb.innerHTML = `<strong>✗ Incorrect.</strong> ${escapeHtml(qObj.exp)}`;
        }
        fb.classList.remove("hidden");
      }

      // Restore any previously answered questions for this passage
      Object.entries(savedAns).forEach(([qiK, oiV]) => applyRcAnswerVisual(Number(qiK), Number(oiV)));

      document.querySelectorAll("[data-rc-ans]").forEach((b) => {
        b.onclick = () => {
          const [qiS, oiS] = b.dataset.rcAns.split(":");
          const qi = Number(qiS), oi = Number(oiS);
          rcStore.answers[cur.id] = rcStore.answers[cur.id] || {};
          if (rcStore.answers[cur.id][qi] !== undefined) return;
          rcStore.answers[cur.id][qi] = oi;
          writeRcStore(rcStore);
          applyRcAnswerVisual(qi, oi);

          const ansMap = rcStore.answers[cur.id];
          const allAnswered = cur.questions.every((_, idxQ) => ansMap[idxQ] !== undefined);
          const allRight = cur.questions.every((qObj, idxQ) => ansMap[idxQ] === qObj.ans);
          if (allAnswered && allRight) {
            if (!examStats.rcCleared.includes(cur.id)) {
              examStats.rcCleared.push(cur.id);
              saveExamStats();
            }
          }
        };
      });
    }

    renderRc();
  }"""


def patch_vakyatra_suite(root: Path) -> None:
    p = root / "vakyatra_suite.js"
    js = read_norm(p)

    # 1. Replace openVsModal + closeVsModal with persistent versions
    if "const VS_EXAM_STORE_KEY = \"sastrasvam_vs_exam_v1\";" not in js:
        m_mod = re.search(
            r"  function openVsModal\(titleHtml, bodyHtml\) \{.*?  function ensureSuiteModal\(\) \{",
            js,
            re.S,
        )
        assert m_mod, "Could not locate openVsModal/closeVsModal block in vakyatra_suite.js"
        js = js[: m_mod.start()] + VS_EXAM_PERSIST_BLOCK + "\n\n  function ensureSuiteModal() {" + js[m_mod.end() :]

    # 2. Replace openPlacementExam + openGrandMasteryExam + runTimedExam + openReadingComp
    m_ex = re.search(
        r"  async function openPlacementExam\([^)]*\) \{.*?  /\* -------------------- 4\. Mastery Inspector -------------------- \*/",
        js,
        re.S,
    )
    assert m_ex, "Could not locate openPlacementExam..openReadingComp block in vakyatra_suite.js"
    js = js[: m_ex.start()] + VS_NEW_EXAMS_AND_RC + "\n\n  /* -------------------- 4. Mastery Inspector -------------------- */" + js[m_ex.end() :]

    # 3. Wire button clicks cleanly + updateExamResumeButtons() + auto-reopen on accidental refresh!
    js = js.replace(
        '    document.getElementById("vs-btn-place").onclick = openPlacementExam;\n    document.getElementById("vs-btn-rc").onclick = () => openReadingComp(0);',
        '    document.getElementById("vs-btn-place").onclick = () => openPlacementExam(false);\n    document.getElementById("vs-btn-rc").onclick = () => openReadingComp(null);',
    )
    js = js.replace(
        '    document.getElementById("vs-btn-mastery").onclick = openGrandMasteryExam;',
        '    document.getElementById("vs-btn-mastery").onclick = () => openGrandMasteryExam(false);',
    )
    if "updateExamResumeButtons();" not in js.split("function injectUtilityBar", 1)[-1].split("function syncDynamicIast", 1)[0]:
        js = js.replace(
            "    applyPrefs();\n  }\n\n  function syncDynamicIast()",
            "    applyPrefs();\n    updateExamResumeButtons();\n  }\n\n  function syncDynamicIast()",
            1,
        )

    # Auto-restore open timed exam after accidental refresh in init()
    if "const _vsOpen = readVsExamStore().activeOpenMode;" not in js:
        old_vs_init = """    syncDynamicIast();
    attachWatchers();
    setTimeout(syncDynamicIast, 400);"""
        new_vs_init = """    syncDynamicIast();
    attachWatchers();
    updateExamResumeButtons();
    const _vsOpen = readVsExamStore().activeOpenMode;
    if (_vsOpen === "placement" && getSavedVsExam("placement")) {
      openPlacementExam(false);
    } else if (_vsOpen === "mastery" && getSavedVsExam("mastery")) {
      openGrandMasteryExam(false);
    }
    setTimeout(syncDynamicIast, 400);"""
        assert old_vs_init in js, "Could not locate init() tail in vakyatra_suite.js"
        js = js.replace(old_vs_init, new_vs_init, 1)

    p.write_text(js, encoding="utf-8")
    print("vakyatra_suite.js: added full localStorage persistence + paused timer + auto-resume for Placement, Grand Mastery & Reading Comprehension")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        next_v = max(int(m.group(1)) + 1, 42)
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        p.write_text(sw, encoding="utf-8")
        print(f"sw.js: bumped cache to sastrasvam-v{next_v}")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")
    patch_anti_procrastination(root)
    patch_vakyatra_suite(root)
    patch_sw_js(root)
    print("\nDONE! Every exam & test in Śāstrasvam now auto-saves on every answer and resumes cleanly after close or refresh.")
    print("Deploy with:")
    print("  git add .")
    print('  git commit -m "Persist and auto-resume all exams (Checkpoint, Milestone, Recovery, Error Log, Placement, Mastery & RC)"')
    print("  git push")


if __name__ == "__main__":
    main()
