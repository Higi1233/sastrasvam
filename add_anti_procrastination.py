#!/usr/bin/env python3
"""
Śāstrasvam — Anti-Procrastination Architecture Installer
========================================================
Installs the complete Anti-Procrastination System across BOTH /dhatu and /avyaya:
  1. SM-2 Active Recall Grading (Again / Hard / Good / Easy + Keys 1–4)
  2. 10-Card Good/Easy Checkpoint Gate -> Compulsory 15-Q, 4-Heart Multi-Format Exam
  3. Mandatory 2× Recovery Queue (2 consecutive active-recall passes; resets on miss)
  4. Intricate Day+1 & Day+3 Error Log Graduation System + Leech Detection & Forensics
  5. Exclusive Milestone Gates at 25% / 50% / 75% / 100% (Śāstra Comprehension Exam;
     skips standard checkpoint to prevent double-testing)
  6. Live Discipline HUD, Lockout Overlays, Weakspot Analytics & JSON Backup/Restore

Safe & idempotent — can be re-run without duplicating code.

Usage (inside C:\sastrasvam):
  py .\add_anti_procrastination.py
"""

from __future__ import annotations

import re
from pathlib import Path

AP_CSS = r"""/* ==================== Anti-Procrastination Engine ==================== */
.ap-hud {
  max-width: 920px;
  margin: 0.75rem auto 1rem;
  padding: 0.85rem 1.1rem;
  background: var(--surface, #16181d);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 14px;
  display: flex;
  flex-direction: column;
  gap: 0.7rem;
}

.ap-hud-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.65rem;
}

.ap-hud-brand {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.82rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
  letter-spacing: 0.03em;
  text-transform: uppercase;
}

.ap-hud-deck-tag {
  background: var(--accent-soft, rgba(224, 169, 82, 0.14));
  border: 1px solid rgba(224, 169, 82, 0.35);
  padding: 0.16rem 0.55rem;
  border-radius: 999px;
  font-size: 0.74rem;
}

.ap-checkpoint-wrap {
  display: flex;
  align-items: center;
  gap: 0.65rem;
  flex: 1;
  min-width: 240px;
}

.ap-cp-label {
  font-size: 0.8rem;
  color: var(--muted, #9aa0ad);
  white-space: nowrap;
}
.ap-cp-label strong { color: var(--text, #e8e6e1); }

.ap-cp-segments {
  display: grid;
  grid-template-columns: repeat(10, 1fr);
  gap: 4px;
  flex: 1;
  max-width: 260px;
}

.ap-cp-seg {
  height: 8px;
  border-radius: 999px;
  background: var(--surface-2, #23262f);
  border: 1px solid var(--border, #2c2f38);
  transition: background 0.2s ease, transform 0.2s ease;
}
.ap-cp-seg.filled {
  background: var(--accent, #e0a952);
  border-color: var(--accent, #e0a952);
}
.ap-cp-seg.ready {
  background: #ef4444;
  border-color: #ef4444;
}

.ap-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
  align-items: center;
}

.ap-pill {
  background: var(--surface-2, #1c1e24);
  color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 999px;
  padding: 0.3rem 0.72rem;
  font-size: 0.78rem;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  transition: border-color 0.15s ease, background 0.15s ease;
}
.ap-pill:hover { border-color: var(--accent, #e0a952); }

.ap-pill.alert-danger {
  background: rgba(239, 68, 68, 0.16);
  border-color: #ef4444;
  color: #fca5a5;
  animation: apPulse 1.8s infinite;
}
.ap-pill.alert-warn {
  background: rgba(245, 158, 11, 0.16);
  border-color: #f59e0b;
  color: #fcd34d;
}
.ap-pill.alert-info {
  background: rgba(59, 130, 246, 0.14);
  border-color: #60a5fa;
  color: #93c5fd;
}
.ap-pill.alert-ok {
  background: rgba(66, 185, 131, 0.14);
  border-color: #42b983;
  color: #6ee7b7;
}

@keyframes apPulse {
  0%, 100% { box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.35); }
  50% { box-shadow: 0 0 0 5px rgba(239, 68, 68, 0); }
}

.ap-gate-banner {
  background: rgba(239, 68, 68, 0.12);
  border: 1px solid rgba(239, 68, 68, 0.5);
  border-radius: 10px;
  padding: 0.65rem 0.9rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.6rem;
}
.ap-gate-banner-text {
  font-size: 0.84rem;
  color: #fecaca;
}
.ap-gate-banner-text strong { color: #ffffff; }

.ap-cta-btn {
  background: var(--accent, #e0a952);
  color: #121316;
  border: none;
  border-radius: 8px;
  padding: 0.48rem 0.95rem;
  font-size: 0.83rem;
  font-weight: 700;
  cursor: pointer;
}
.ap-cta-btn:hover { filter: brightness(1.08); }
.ap-cta-btn.danger { background: #ef4444; color: #fff; }
.ap-cta-btn.secondary {
  background: var(--surface-2, #1c1e24);
  color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38);
}

/* Inline SM-2 Grading Bar inside Flashcards */
.ap-grade-wrap {
  margin: 0.5rem auto 1rem;
  padding: 0.85rem;
  background: var(--surface-2, #1c1e24);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 12px;
  max-width: 620px;
}

.ap-grade-status {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.4rem;
  font-size: 0.76rem;
  color: var(--muted, #9aa0ad);
  margin-bottom: 0.6rem;
}

.ap-status-badges {
  display: inline-flex;
  gap: 0.35rem;
  flex-wrap: wrap;
}
.ap-badge-mini {
  font-size: 0.71rem;
  padding: 0.14rem 0.48rem;
  border-radius: 6px;
  font-weight: 600;
  background: rgba(255, 255, 255, 0.06);
  color: var(--text, #e8e6e1);
}
.ap-badge-mini.leech { background: rgba(239, 68, 68, 0.2); color: #fca5a5; }
.ap-badge-mini.err { background: rgba(245, 158, 11, 0.2); color: #fcd34d; }
.ap-badge-mini.grad { background: rgba(66, 185, 131, 0.2); color: #6ee7b7; }

.ap-grade-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 0.5rem;
}

.ap-grade-btn {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 0.55rem 0.4rem;
  border-radius: 9px;
  border: 1px solid var(--border, #2c2f38);
  background: var(--surface, #16181d);
  color: var(--text, #e8e6e1);
  cursor: pointer;
  transition: transform 0.1s ease, border-color 0.15s ease, background 0.15s ease;
}
.ap-grade-btn:hover { transform: translateY(-1px); }
.ap-grade-btn .ap-g-title { font-size: 0.86rem; font-weight: 700; }
.ap-grade-btn .ap-g-sub { font-size: 0.7rem; opacity: 0.82; margin-top: 0.15rem; }

.ap-grade-btn.g-again { border-color: rgba(239, 68, 68, 0.55); color: #fca5a5; }
.ap-grade-btn.g-again:hover { background: rgba(239, 68, 68, 0.18); }

.ap-grade-btn.g-hard { border-color: rgba(245, 158, 11, 0.55); color: #fcd34d; }
.ap-grade-btn.g-hard:hover { background: rgba(245, 158, 11, 0.18); }

.ap-grade-btn.g-good { border-color: rgba(66, 185, 131, 0.55); color: #6ee7b7; }
.ap-grade-btn.g-good:hover { background: rgba(66, 185, 131, 0.18); }

.ap-grade-btn.g-easy { border-color: rgba(96, 165, 250, 0.55); color: #93c5fd; }
.ap-grade-btn.g-easy:hover { background: rgba(96, 165, 250, 0.18); }

/* Lockout Overlay over Flashcards View */
.ap-lock-host { position: relative !important; }
.ap-lock-overlay {
  position: absolute;
  inset: 0;
  z-index: 30;
  background: rgba(14, 15, 19, 0.9);
  backdrop-filter: blur(6px);
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1.5rem;
}
.ap-lock-box {
  max-width: 480px;
  width: 100%;
  background: var(--surface, #16181d);
  border: 1px solid rgba(239, 68, 68, 0.55);
  border-radius: 16px;
  padding: 1.75rem 1.5rem;
  text-align: center;
  box-shadow: 0 18px 48px rgba(0, 0, 0, 0.55);
}
.ap-lock-icon { font-size: 2rem; margin-bottom: 0.45rem; }
.ap-lock-box h3 { color: var(--accent, #e0a952); margin: 0 0 0.5rem; font-size: 1.25rem; }
.ap-lock-box p { color: var(--muted, #9aa0ad); font-size: 0.88rem; line-height: 1.55; margin: 0 0 1.25rem; }
.ap-lock-actions { display: flex; justify-content: center; gap: 0.6rem; flex-wrap: wrap; }

/* Full Modal System (Exam / Recovery / Error Log / Analytics) */
.ap-modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 999;
  background: rgba(8, 9, 12, 0.84);
  backdrop-filter: blur(5px);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1rem;
}
.ap-modal-backdrop.hidden { display: none !important; }

.ap-modal {
  background: var(--surface, #16181d);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 18px;
  width: 100%;
  max-width: 760px;
  max-height: 90vh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  box-shadow: 0 24px 64px rgba(0, 0, 0, 0.65);
}

.ap-modal-head {
  padding: 1rem 1.35rem;
  border-bottom: 1px solid var(--border, #2c2f38);
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.75rem;
}
.ap-modal-title { font-size: 1.05rem; font-weight: 700; color: var(--accent, #e0a952); }
.ap-modal-close {
  background: transparent;
  border: 1px solid var(--border, #2c2f38);
  color: var(--muted, #9aa0ad);
  border-radius: 8px;
  padding: 0.25rem 0.6rem;
  cursor: pointer;
  font-size: 0.85rem;
}
.ap-modal-close:hover { color: var(--text, #e8e6e1); border-color: var(--accent, #e0a952); }

.ap-modal-body {
  padding: 1.25rem 1.35rem;
  overflow-y: auto;
  flex: 1;
}

/* Exam & Drill UI inside Modal */
.ap-exam-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-bottom: 1rem;
  font-size: 0.85rem;
  color: var(--muted, #9aa0ad);
}
.ap-hearts { font-size: 1.15rem; letter-spacing: 3px; }
.ap-heart-alive { color: #ef4444; }
.ap-heart-dead { color: #3f4350; }

.ap-q-badge {
  display: inline-block;
  font-size: 0.74rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--accent, #e0a952);
  background: var(--accent-soft, rgba(224, 169, 82, 0.14));
  border: 1px solid rgba(224, 169, 82, 0.35);
  border-radius: 999px;
  padding: 0.2rem 0.65rem;
  margin-bottom: 0.7rem;
}

.ap-q-box {
  background: var(--surface-2, #1c1e24);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 14px;
  padding: 1.35rem 1.15rem;
  text-align: center;
  margin-bottom: 1rem;
}
.ap-q-main {
  font-size: 1.75rem;
  font-weight: 700;
  color: var(--text, #e8e6e1);
  line-height: 1.45;
}
.ap-q-sub {
  font-size: 0.92rem;
  color: var(--muted, #9aa0ad);
  margin-top: 0.45rem;
  line-height: 1.5;
}

.ap-opts {
  display: grid;
  grid-template-columns: 1fr;
  gap: 0.55rem;
}
.ap-opt-btn {
  text-align: left;
  background: var(--surface-2, #1c1e24);
  color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 10px;
  padding: 0.78rem 1rem;
  font-size: 0.92rem;
  line-height: 1.45;
  cursor: pointer;
}
.ap-opt-btn:hover:not(:disabled) { border-color: var(--accent, #e0a952); }
.ap-opt-btn.correct { background: rgba(66, 185, 131, 0.18); border-color: #42b983; color: #d1fae5; }
.ap-opt-btn.wrong { background: rgba(239, 68, 68, 0.18); border-color: #ef4444; color: #fee2e2; }

.ap-feedback {
  margin-top: 0.95rem;
  padding: 0.85rem 1rem;
  border-radius: 10px;
  background: var(--surface-2, #1c1e24);
  border-left: 3px solid var(--accent, #e0a952);
  font-size: 0.88rem;
  line-height: 1.55;
}
.ap-feedback.ok { border-left-color: #42b983; }
.ap-feedback.bad { border-left-color: #ef4444; }

.ap-modal-footer {
  margin-top: 1.1rem;
  display: flex;
  justify-content: flex-end;
  gap: 0.6rem;
}

/* Error Log Inspector & Analytics Tabs */
.ap-tabs {
  display: flex;
  gap: 0.45rem;
  flex-wrap: wrap;
  margin-bottom: 1rem;
}
.ap-tab-btn {
  background: var(--surface-2, #1c1e24);
  color: var(--muted, #9aa0ad);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 8px;
  padding: 0.4rem 0.8rem;
  font-size: 0.82rem;
  font-weight: 600;
  cursor: pointer;
}
.ap-tab-btn.active {
  background: var(--accent, #e0a952);
  color: #121316;
  border-color: var(--accent, #e0a952);
}

.ap-kpi-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(135px, 1fr));
  gap: 0.65rem;
  margin-bottom: 1.15rem;
}
.ap-kpi {
  background: var(--surface-2, #1c1e24);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 11px;
  padding: 0.8rem;
  text-align: center;
}
.ap-kpi-val { font-size: 1.45rem; font-weight: 700; color: var(--accent, #e0a952); }
.ap-kpi-lbl { font-size: 0.74rem; color: var(--muted, #9aa0ad); margin-top: 0.2rem; }

.ap-err-list { display: flex; flex-direction: column; gap: 0.6rem; }
.ap-err-card {
  background: var(--surface-2, #1c1e24);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 11px;
  padding: 0.85rem 1rem;
}
.ap-err-card.due { border-left: 3px solid #ef4444; }
.ap-err-card.stage1 { border-left: 3px solid #f59e0b; }
.ap-err-card.grad { border-left: 3px solid #42b983; }

.ap-err-top {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  flex-wrap: wrap;
  gap: 0.4rem;
  margin-bottom: 0.35rem;
}
.ap-err-word { font-size: 1.15rem; font-weight: 700; color: var(--accent, #e0a952); }
.ap-err-meta { font-size: 0.78rem; color: var(--muted, #9aa0ad); }
.ap-err-detail { font-size: 0.82rem; color: var(--text, #e8e6e1); line-height: 1.5; }
.ap-err-forensics {
  margin-top: 0.4rem;
  font-size: 0.76rem;
  color: var(--muted, #9aa0ad);
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.ap-bar-row {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  margin-bottom: 0.45rem;
  font-size: 0.8rem;
}
.ap-bar-lbl { width: 145px; color: var(--text, #e8e6e1); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.ap-bar-track { flex: 1; height: 9px; background: var(--surface-2, #23262f); border-radius: 999px; overflow: hidden; }
.ap-bar-fill { height: 100%; background: var(--accent, #e0a952); border-radius: 999px; }
.ap-bar-val { width: 42px; text-align: right; color: var(--muted, #9aa0ad); }

@media (max-width: 600px) {
  .ap-grade-grid { grid-template-columns: repeat(2, 1fr); }
  .ap-q-main { font-size: 1.35rem; }
}"""

AP_JS = r"""/* =========================================================================
 * Śāstrasvam — Anti-Procrastination Architecture (v1.0)
 * =========================================================================
 * - 10-Card Good/Easy Checkpoint Gate -> Compulsory 15-Q, 4-Heart Multi-Format Exam
 * - Mandatory 2x Recovery Queue for Again / Hard / Exam Misses (2 consecutive passes)
 * - Intricate Day+1 & Day+3 Error Log Graduation System + Leech Detection & Forensics
 * - Exclusive Milestone Gates at 25% / 50% / 75% / 100% (Śāstra Comprehension Exam;
 *   skips standard checkpoint on milestone cycles to prevent double-testing)
 * - Full SM-2 Spaced Repetition Scheduler (Again / Hard / Good / Easy)
 * - Works seamlessly on both /dhatu (1,138 Dhātus) and /avyaya (358 Avyayas)
 * ========================================================================= */
(function () {
  const STORAGE_KEY = "sastrasvam_ap_v1";
  const CHECKPOINT_TARGET = 10;
  const EXAM_Q_COUNT = 15;
  const EXAM_HEARTS = 4;
  const MILESTONE_Q_COUNT = 10;
  const MILESTONE_PCTS = [25, 50, 75, 100];

  const datasets = { dhatu: [], avyaya: [] };
  const maps = {
    dhatuById: new Map(),
    dhatuByKey: new Map(),
    avyayaById: new Map(),
    avyayaByIast: new Map(),
    avyayaByWord: new Map(),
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
      },
    };
  }

  let state = loadState();

  function saveState() {
    const t = todayKey();
    if (state.discipline.todayDate !== t) {
      state.discipline.todayDate = t;
      state.discipline.todayGoodEasy = 0;
    }
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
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
    return deck === "dhatu" ? maps.dhatuById.get(id) : maps.avyayaById.get(id);
  }

  function cardDisplayHead(deck, card) {
    if (!card) return { main: "—", sub: "", meaning: "" };
    if (deck === "dhatu") {
      return {
        main: card.dhatu,
        sub: `${card.gana}${card.pada} · ${card.it_status} · ${card.lat_3sg}`,
        meaning: `${card.artha_sa} — ${card.artha_en}`,
      };
    }
    return {
      main: card.avyaya,
      sub: `${card.iast} · ${card.category_en}`,
      meaning: `${card.artha_sa} — ${card.artha_en}`,
    };
  }

  /* -------------------- SM-2 Algorithm & Intervals -------------------- */
  function computeNextSrs(prev, grade) {
    const rec = prev
      ? { ...prev }
      : { reps: 0, interval: 0, ef: 2.5, dueDate: todayKey(), lastGrade: null, lapses: 0, totalReviews: 0 };
    rec.totalReviews += 1;
    rec.lastGrade = grade;

    if (grade === "again") {
      rec.reps = 0;
      rec.interval = 0;
      rec.lapses += 1;
      rec.ef = Math.max(1.3, Number((rec.ef - 0.2).toFixed(2)));
      rec.dueDate = todayKey(0);
    } else if (grade === "hard") {
      rec.reps = Math.max(1, rec.reps);
      rec.interval = rec.reps <= 1 ? 1 : Math.max(1, Math.round(rec.interval * 1.2));
      rec.ef = Math.max(1.3, Number((rec.ef - 0.14).toFixed(2)));
      rec.dueDate = todayKey(rec.interval);
    } else if (grade === "good") {
      rec.reps += 1;
      if (rec.reps === 1) rec.interval = 1;
      else if (rec.reps === 2) rec.interval = 6;
      else rec.interval = Math.max(2, Math.round(rec.interval * rec.ef));
      rec.dueDate = todayKey(rec.interval);
    } else if (grade === "easy") {
      rec.reps += 1;
      if (rec.reps === 1) rec.interval = 4;
      else if (rec.reps === 2) rec.interval = 10;
      else rec.interval = Math.max(4, Math.round(rec.interval * rec.ef * 1.3));
      rec.ef = Math.min(3.0, Number((rec.ef + 0.1).toFixed(2)));
      rec.dueDate = todayKey(rec.interval);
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
      .filter(([_, rec]) => rec.reps >= 1 && rec.lastGrade !== "again" && rec.lastGrade !== "hard")
      .map(([id]) => id);

    const count = masteredIds.length;
    if (deck === "dhatu") {
      // Phase 1: Scriptural & Epic Mastery Tier (300); Phase 2: Full Pāṇinian Core (1,138)
      const total = count < 300 ? 300 : Math.max(datasets.dhatu.length, 1138);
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
    } else {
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
      return {
        type: "milestone",
        title: `Exclusive ${ds.pendingMilestone.pct}% Milestone Śāstra Exam`,
        desc: `You reached ${ds.pendingMilestone.pct}% of ${ds.pendingMilestone.label}! To prevent double-testing, the standard 10-card checkpoint is skipped in favor of this Compulsory 4-Heart Śāstra Comprehension Exam.`,
        cta: `Take ${ds.pendingMilestone.pct}% Milestone Exam`,
      };
    }
    if (ds.pendingCheckpoint) {
      return {
        type: "checkpoint",
        title: `Compulsory 10-Card Checkpoint Exam`,
        desc: `You completed ${CHECKPOINT_TARGET} Good/Easy cards! Pass this ${EXAM_Q_COUNT}-question, ${EXAM_HEARTS}-heart multi-format exam to unlock your next 10 cards.`,
        cta: `Start 4-Heart Exam (${EXAM_Q_COUNT} Qs)`,
      };
    }
    return null;
  }

  /* -------------------- Core Grading Handler -------------------- */
  function gradeCard(deck, cardId, grade) {
    if (!cardId) return;
    const gate = getActiveGate(deck);
    if (gate) {
      renderHud();
      renderLockOverlays();
      return;
    }

    const ds = state.decks[deck];
    const prev = ds.srs[cardId];
    ds.srs[cardId] = computeNextSrs(prev, grade);

    const isGoodEasy = grade === "good" || grade === "easy";
    recordDailyActivity(isGoodEasy);

    if (grade === "again" || grade === "hard") {
      enqueueRecovery(deck, cardId, `flashcard_${grade}`);
      logError(deck, cardId, `flashcard_${grade}`, grade === "again" ? "blackout" : "hesitation", null);
    } else {
      // Good or Easy
      if (!ds.checkpointCards.includes(cardId)) {
        ds.checkpointCards.push(cardId);
      }
      ds.checkpointCount += 1;

      // Sync Avyaya native mastery if mastered
      if (deck === "avyaya" && ds.srs[cardId].reps >= 1) {
        try {
          const avyKey = "sastrasvam_avyaya_mastered_v1";
          const m = new Set(JSON.parse(localStorage.getItem(avyKey) || "[]"));
          m.add(cardId);
          localStorage.setItem(avyKey, JSON.stringify([...m]));
        } catch (_) {}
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
    }

    saveState();
    renderHud();
    renderLockOverlays();

    // Advance card if no gate just locked the deck
    if (!getActiveGate(deck)) {
      advanceFlashcard(deck);
    }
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
      Array.from(document.querySelectorAll("#view-flashcards button")).find((b) => /next/i.test(b.textContent || ""));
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
          : c.category === target.category || (c.iast[0] === target.iast[0]);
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

  function buildClozeFromQuote(quoteHtml) {
    if (!quoteHtml || !quoteHtml.includes("<u>")) return null;
    const cloze = quoteHtml.replace(/<u>.*?<\/u>/g, '<span style="color:#e0a952;font-weight:700">[ ____ ]</span>');
    return cloze;
  }

  function buildQuestion(deck, card, forcedFormat = null) {
    const hasQuote = card.examples && card.examples.length > 0 && card.examples[0].quote_html.includes("<u>");
    let formats;
    if (deck === "dhatu") {
      formats = ["meaning", "reverse", "lat_form", "gana_pada"];
      if (hasQuote) formats.push("cloze");
    } else {
      formats = ["meaning", "reverse", "category"];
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
          promptSub: `${card.gana}${card.pada} · ${card.it_status} · ${card.lat_3sg}`,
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
      const ex = card.examples[0];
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
      const ex = card.examples[0];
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

  /* -------------------- Session Launchers -------------------- */
  function startCheckpointExam(deck) {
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
      title: `Compulsory 10-Card Checkpoint Exam (${deck === "dhatu" ? "Dhātus" : "Avyayas"})`,
      hearts: EXAM_HEARTS,
      maxHearts: EXAM_HEARTS,
      questions: shuffle(questions),
      index: 0,
      correct: 0,
      missed: [],
      answered: false,
    };
    openModal();
    renderModalSession();
  }

  function startMilestoneExam(deck) {
    const ds = state.decks[deck];
    const ms = ds.pendingMilestone;
    if (!ms) return;

    const studied = Object.keys(ds.srs).map((id) => getDeckCard(deck, id)).filter(Boolean);
    const quotedStudied = studied.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>"));
    const quotedAll = datasets[deck].filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>"));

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
      const hasQ = c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>");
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
    };
    openModal();
    renderModalSession();
  }

  function startRecoverySession(deck) {
    const recIds = getRecoveryIds(deck);
    if (!recIds.length) return;
    modalSession = {
      kind: "recovery",
      deck,
      title: `Mandatory 2× Recovery Session (${recIds.length} Card${recIds.length > 1 ? "s" : ""})`,
      queue: shuffle(recIds),
      currentCardId: null,
      currentQ: null,
      answered: false,
      clearedCount: 0,
      initialTotal: recIds.length,
    };
    openModal();
    nextRecoveryQuestion();
  }

  function nextRecoveryQuestion() {
    const s = modalSession;
    const ds = state.decks[s.deck];
    const remainingIds = getRecoveryIds(s.deck);
    if (!remainingIds.length) {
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
    renderRecoveryQuestion();
  }

  function startErrorLogSession(deck) {
    const dueIds = getDueErrorIds(deck);
    if (!dueIds.length) {
      openErrorInspector(deck);
      return;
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
    };
    openModal();
    nextErrorLogQuestion();
  }

  function nextErrorLogQuestion() {
    const s = modalSession;
    if (s.index >= s.queue.length) {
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
    renderErrorLogQuestion();
  }

  function startSrsDueSession(deck) {
    const dueIds = getSrsDueIds(deck);
    if (!dueIds.length) return;
    modalSession = {
      kind: "srs_due",
      deck,
      title: `SM-2 Due Review Queue (${dueIds.length} Due)`,
      queue: shuffle(dueIds),
      index: 0,
      flipped: false,
    };
    openModal();
    renderSrsDueCard();
  }

  /* -------------------- Modal Rendering -------------------- */
  function openModal() {
    const bd = document.getElementById("ap-modal-backdrop");
    if (bd) bd.classList.remove("hidden");
  }

  function closeModal() {
    const bd = document.getElementById("ap-modal-backdrop");
    if (bd) bd.classList.add("hidden");
    modalSession = null;
    renderHud();
    renderLockOverlays();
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
        s.kind === "milestone" ? startMilestoneExam(s.deck) : startCheckpointExam(s.deck);
      document.getElementById("ap-close-fail").onclick = closeModal;
      return;
    }

    if (s.index >= s.questions.length) {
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

    q.options.forEach((opt) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "ap-opt-btn";
      btn.innerHTML = opt.html;
      btn.addEventListener("click", () => {
        if (s.answered) return;
        s.answered = true;
        optsWrap.querySelectorAll("button").forEach((b, i) => {
          b.disabled = true;
          if (q.options[i].isCorrect) b.classList.add("correct");
        });
        if (opt.isCorrect) {
          s.correct += 1;
          btn.classList.add("correct");
          fb.className = "ap-feedback ok";
          fb.innerHTML = `<strong>✓ Correct!</strong> ${q.explanation}`;
        } else {
          s.hearts -= 1;
          btn.classList.add("wrong");
          s.missed.push(q.cardId);
          const missReason = s.kind === "milestone" ? "milestone_miss" : "exam_miss";
          enqueueRecovery(s.deck, q.cardId, missReason);
          logError(s.deck, q.cardId, missReason, q.format, opt.label);
          saveState();
          fb.className = "ap-feedback bad";
          fb.innerHTML = `<strong>✗ Heart Lost (-1 ♥) — Logged for 2× Recovery & Day+1 Error Log.</strong><br>${q.explanation}`;
        }
        fb.classList.remove("hidden");
        nextBtn.textContent = s.hearts <= 0 ? "View Exam Result →" : (s.index + 1 >= s.questions.length ? "Finish Exam →" : "Next Question →");
        nextBtn.classList.remove("hidden");
      });
      optsWrap.appendChild(btn);
    });

    nextBtn.addEventListener("click", () => {
      s.index += 1;
      s.answered = false;
      renderModalSession();
    });
  }

  function renderRecoveryQuestion() {
    const s = modalSession;
    const ds = state.decks[s.deck];
    const rec = ds.recoveryQueue[s.currentCardId];
    const q = s.currentQ;
    const remainingTotal = getRecoveryIds(s.deck).length;

    document.getElementById("ap-modal-title").textContent = `Mandatory 2× Recovery (${remainingTotal} Left)`;
    const bodyEl = document.getElementById("ap-modal-body");
    const passesDone = 2 - rec.remaining;

    bodyEl.innerHTML = `
      <div class="ap-exam-meta">
        <span>Cards Remaining: <strong>${remainingTotal}</strong></span>
        <span>This Card Progress: <strong>${passesDone} / 2 Consecutive Passes</strong></span>
      </div>
      <div class="ap-q-box">
        <div class="ap-q-badge">Recovery Pass ${passesDone + 1} of 2 · ${escapeHtml(q.badge)}</div>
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

    q.options.forEach((opt) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "ap-opt-btn";
      btn.innerHTML = opt.html;
      btn.addEventListener("click", () => {
        if (s.answered) return;
        s.answered = true;
        optsWrap.querySelectorAll("button").forEach((b, i) => {
          b.disabled = true;
          if (q.options[i].isCorrect) b.classList.add("correct");
        });
        rec.attempts += 1;
        if (opt.isCorrect) {
          rec.remaining -= 1;
          btn.classList.add("correct");
          if (rec.remaining <= 0) {
            delete ds.recoveryQueue[s.currentCardId];
            s.clearedCount += 1;
            fb.className = "ap-feedback ok";
            fb.innerHTML = `<strong>✓ 2/2 Cleared from Recovery!</strong> (Still scheduled in Day+1 Error Log for long-term retention.)<br>${q.explanation}`;
          } else {
            fb.className = "ap-feedback ok";
            fb.innerHTML = `<strong>✓ Pass 1/2 Complete!</strong> You'll see this card once more in reverse format to finish 2× recovery.<br>${q.explanation}`;
          }
        } else {
          rec.remaining = 2; // strict reset to 0/2
          btn.classList.add("wrong");
          logError(s.deck, s.currentCardId, "recovery_miss", q.format, opt.label);
          fb.className = "ap-feedback bad";
          fb.innerHTML = `<strong>✗ Missed — Counter Reset to 0/2!</strong> Study the answer carefully:<br>${q.explanation}`;
        }
        saveState();
        fb.classList.remove("hidden");
        nextBtn.classList.remove("hidden");
      });
      optsWrap.appendChild(btn);
    });

    nextBtn.addEventListener("click", nextRecoveryQuestion);
  }

  function renderErrorLogQuestion() {
    const s = modalSession;
    const ds = state.decks[s.deck];
    const cardId = s.queue[s.index];
    const entry = ds.errorLog[cardId];
    const q = s.currentQ;
    const stageLbl = entry.stage === 0 ? "Day+1 Check" : "Day+3 Final Graduation";

    document.getElementById("ap-modal-title").textContent = `Error Log Graduation (${s.index + 1} / ${s.queue.length})`;
    const bodyEl = document.getElementById("ap-modal-body");

    bodyEl.innerHTML = `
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

    q.options.forEach((opt) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "ap-opt-btn";
      btn.innerHTML = opt.html;
      btn.addEventListener("click", () => {
        if (s.answered) return;
        s.answered = true;
        optsWrap.querySelectorAll("button").forEach((b, i) => {
          b.disabled = true;
          if (q.options[i].isCorrect) b.classList.add("correct");
        });
        if (opt.isCorrect) {
          btn.classList.add("correct");
          if (entry.stage === 0) {
            entry.stage = 1;
            entry.dueDate = todayKey(3);
            entry.history.push({ date: todayKey(), event: "day1_pass", detail: "Scheduled for Day+3" });
            s.advancedToDay3 += 1;
            fb.className = "ap-feedback ok";
            fb.innerHTML = `<strong>✓ Day+1 Passed!</strong> Advanced to <strong>Day+3 Check</strong> (due ${entry.dueDate}).<br>${q.explanation}`;
          } else {
            entry.stage = 2;
            entry.dueDate = "";
            entry.history.push({ date: todayKey(), event: "day3_graduated", detail: "Graduated from Error Log" });
            ds.totalGraduated += 1;
            s.graduated += 1;
            fb.className = "ap-feedback ok";
            fb.innerHTML = `<strong>🎓 Day+3 Passed — Graduated from Error Log!</strong><br>${q.explanation}`;
          }
        } else {
          btn.classList.add("wrong");
          s.failed += 1;
          logError(s.deck, cardId, "error_miss", q.format, opt.label);
          enqueueRecovery(s.deck, cardId, "error_miss");
          fb.className = "ap-feedback bad";
          fb.innerHTML = `<strong>✗ Relapsed!</strong> Reset to <strong>Day+1</strong> and added to <strong>2× Recovery</strong>.<br>${q.explanation}`;
        }
        saveState();
        fb.classList.remove("hidden");
        nextBtn.classList.remove("hidden");
      });
      optsWrap.appendChild(btn);
    });

    nextBtn.addEventListener("click", () => {
      s.index += 1;
      nextErrorLogQuestion();
    });
  }

  function renderSrsDueCard() {
    const s = modalSession;
    const bodyEl = document.getElementById("ap-modal-body");
    if (s.index >= s.queue.length) {
      renderSessionComplete("SM-2 Due Queue Cleared!", `You reviewed all <strong>${s.queue.length}</strong> due SM-2 cards.`);
      return;
    }
    const cardId = s.queue[s.index];
    const card = getDeckCard(s.deck, cardId);
    const info = cardDisplayHead(s.deck, card);
    const prev = state.decks[s.deck].srs[cardId];

    document.getElementById("ap-modal-title").textContent = `SM-2 Due Review (${s.index + 1} / ${s.queue.length})`;
    bodyEl.innerHTML = `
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
      const doFlip = () => { s.flipped = true; renderSrsDueCard(); };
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
          saveState();
          s.index += 1;
          s.flipped = false;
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
    renderHud();
    renderLockOverlays();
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
    const deckTitle = s.deck === "dhatu" ? "Dhātus" : "Avyayas";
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
        const bKey = s.deck === "dhatu" ? `Gaṇa ${c.gana}` : c.category_en;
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
          renderHud();
          renderLockOverlays();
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
          saveState();
          renderHud();
          renderLockOverlays();
          renderInspector();
        }
      };
    }
  }

  /* -------------------- HUD & Lockout Rendering -------------------- */
  function detectCurrentRouteDeck() {
    const slug = window.location.pathname.replace(/^\/|\/$/g, "") || "dhatu";
    if (slug === "dhatu" || slug === "avyaya") return slug;
    const avySec = document.getElementById("section-avyaya");
    if (avySec && !avySec.classList.contains("hidden")) return "avyaya";
    const ph = document.getElementById("section-placeholder");
    if (ph && !ph.classList.contains("hidden")) return null;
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
            <span class="ap-hud-deck-tag">${deck === "dhatu" ? "Dhātus" : "Avyayas"}</span>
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
    document.getElementById("ap-pill-streak").onclick = () => openErrorInspector(deck, "analytics");
    const launchBtn = document.getElementById("ap-hud-launch-gate");
    if (launchBtn) launchBtn.onclick = () => launchGate(deck, gate);
  }

  function renderLockOverlays() {
    [
      { deck: "dhatu", hostId: "view-flashcards", overlayId: "ap-lock-dhatu" },
      { deck: "avyaya", hostId: "avy-view-flashcards", overlayId: "ap-lock-avyaya" },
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
    const iastTxt = (document.getElementById("avy-back-iast")?.textContent || "").trim();
    if (iastTxt && maps.avyayaByIast.has(iastTxt)) return maps.avyayaByIast.get(iastTxt);
    const wordTxt = (document.getElementById("avy-back-word")?.textContent || "").trim();
    if (wordTxt && maps.avyayaByWord.has(wordTxt)) return maps.avyayaByWord.get(wordTxt);
    return null;
  }

  function renderInlineGradeBar(deck) {
    const backEl = document.getElementById(deck === "dhatu" ? "card-back" : "avy-card-back");
    if (!backEl || backEl.classList.contains("hidden")) return;

    const card = deck === "dhatu" ? identifyDisplayedDhatu() : identifyDisplayedAvyaya();
    if (!card) return;

    const barId = deck === "dhatu" ? "ap-grade-dhatu" : "ap-grade-avyaya";
    let bar = document.getElementById(barId);
    if (!bar) {
      bar = document.createElement("div");
      bar.id = barId;
      bar.className = "ap-grade-wrap";
      const anchor = backEl.querySelector(".reveal-bar");
      if (anchor) backEl.insertBefore(bar, anchor);
      else backEl.appendChild(bar);
    }

    const ds = state.decks[deck];
    const prev = ds.srs[card.id];
    const err = ds.errorLog[card.id];
    const rec = ds.recoveryQueue[card.id];

    const badges = [];
    if (!prev) badges.push(`<span class="ap-badge-mini">New Card</span>`);
    else badges.push(`<span class="ap-badge-mini">SM-2: ${prev.interval}d · EF ${prev.ef.toFixed(2)}</span>`);
    if (rec && rec.remaining > 0) badges.push(`<span class="ap-badge-mini leech">2× Rec (${2 - rec.remaining}/2)</span>`);
    if (err && err.stage < 2) badges.push(`<span class="ap-badge-mini err">${err.stage === 0 ? "Day+1" : "Day+3"} Error Log</span>`);
    if (err && err.stage === 2) badges.push(`<span class="ap-badge-mini grad">🎓 Graduated</span>`);
    if (err && err.leech) badges.push(`<span class="ap-badge-mini leech">⚠ Leech (${err.errorCount}×)</span>`);

    bar.dataset.cardId = card.id;
    bar.innerHTML = `
      <div class="ap-grade-status">
        <span>Grade Active Recall <span style="opacity:.7">(Keys 1–4)</span></span>
        <span class="ap-status-badges">${badges.join("")}</span>
      </div>
      <div class="ap-grade-grid">
        <button type="button" class="ap-grade-btn g-again" data-ap-g="again">
          <span class="ap-g-title">1 · Again</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "again")}</span>
        </button>
        <button type="button" class="ap-grade-btn g-hard" data-ap-g="hard">
          <span class="ap-g-title">2 · Hard</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "hard")}</span>
        </button>
        <button type="button" class="ap-grade-btn g-good" data-ap-g="good">
          <span class="ap-g-title">3 · Good</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "good")} (+1/10)</span>
        </button>
        <button type="button" class="ap-grade-btn g-easy" data-ap-g="easy">
          <span class="ap-g-title">4 · Easy</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "easy")} (+1/10)</span>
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
            renderInlineGradeBar(deck);
          }
        });
        obs.observe(backEl, { attributes: true, attributeFilter: ["class"] });
      }
      const coreEl = document.getElementById(coreId);
      if (coreEl) {
        const obs2 = new MutationObserver(() => {
          const b = document.getElementById(backId);
          if (b && !b.classList.contains("hidden")) renderInlineGradeBar(deck);
        });
        obs2.observe(coreEl, { childList: true, characterData: true, subtree: true });
      }
    });

    // Watch route / nav-tab transitions
    document.querySelectorAll(".nav-tab").forEach((tab) => {
      tab.addEventListener("click", () => {
        setTimeout(() => {
          renderHud();
          renderLockOverlays();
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
      const modalOpen = !document.getElementById("ap-modal-backdrop")?.classList.contains("hidden");
      if (modalOpen) return;
      if (document.activeElement && ["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName)) return;
      const keyMap = { "1": "again", "2": "hard", "3": "good", "4": "easy" };
      const grade = keyMap[e.key];
      if (!grade) return;

      const deck = detectCurrentRouteDeck();
      if (!deck) return;
      const backEl = document.getElementById(deck === "dhatu" ? "card-back" : "avy-card-back");
      if (!backEl || backEl.classList.contains("hidden")) return;
      if (Date.now() - lastFlipTs < 250) return; // anti-spam guard

      const bar = document.getElementById(deck === "dhatu" ? "ap-grade-dhatu" : "ap-grade-avyaya");
      const cardId = bar?.dataset.cardId;
      if (cardId) {
        e.preventDefault();
        gradeCard(deck, cardId, grade);
      }
    });
  }

  async function init() {
    ensureModalShell();
    try {
      const [dRes, aRes] = await Promise.all([
        fetch("/data/dhatus.json").then((r) => (r.ok ? r.json() : [])),
        fetch("/data/avyayas.json").then((r) => (r.ok ? r.json() : [])),
      ]);
      datasets.dhatu = Array.isArray(dRes) ? dRes : [];
      datasets.avyaya = Array.isArray(aRes) ? aRes : [];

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
    renderHud();
    renderLockOverlays();

    // Delayed second pass in case app.js / avyaya.js finishes async init slightly after
    setTimeout(() => {
      renderHud();
      renderLockOverlays();
    }, 350);
  }

  window.SastrasvamAP = {
    getState: () => state,
    openErrorInspector,
    renderHud,
    renderLockOverlays,
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();"""


def locate_repo_root() -> Path:
    candidates = [
        Path.cwd(),
        Path(__file__).resolve().parent,
        Path(r"C:\sastrasvam"),
    ]
    for c in candidates:
        if (c / "index.html").exists() and (c / "styles.css").exists() and (c / "app.js").exists():
            return c
    raise SystemExit(
        "ERROR: Could not find index.html, styles.css, and app.js.\n"
        "Place this file inside C:\\sastrasvam and run: py .\\add_anti_procrastination.py"
    )


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = p.read_text(encoding="utf-8-sig")
    changed = False

    # 1. Inject #ap-hud-root at top of <main>
    if 'id="ap-hud-root"' not in html:
        new_html, n = re.subn(r'(<main[^>]*>)', r'\1\n    <div id="ap-hud-root"></div>', html, count=1)
        if n == 0:
            raise SystemExit("index.html: could not locate <main>")
        html = new_html
        changed = True

    # 2. Inject #ap-modal-root before </body>
    if 'id="ap-modal-root"' not in html:
        if "</body>" not in html:
            raise SystemExit("index.html: could not locate </body>")
        html = html.replace("</body>", '  <div id="ap-modal-root"></div>\n</body>', 1)
        changed = True

    # 3. Load /anti_procrastination.js after /avyaya.js (or /app.js)
    if "/anti_procrastination.js" not in html:
        if '<script src="/avyaya.js"></script>' in html:
            html = html.replace(
                '<script src="/avyaya.js"></script>',
                '<script src="/avyaya.js"></script>\n  <script src="/anti_procrastination.js"></script>',
                1,
            )
        elif '<script src="/app.js"></script>' in html:
            html = html.replace(
                '<script src="/app.js"></script>',
                '<script src="/app.js"></script>\n  <script src="/anti_procrastination.js"></script>',
                1,
            )
        else:
            html = html.replace("</body>", '  <script src="/anti_procrastination.js"></script>\n</body>', 1)
        changed = True

    if changed:
        p.write_text(html, encoding="utf-8")
        print("index.html: patched (#ap-hud-root, #ap-modal-root, /anti_procrastination.js)")
    else:
        print("index.html: already patched")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    css = p.read_text(encoding="utf-8-sig")
    marker = "/* ==================== Anti-Procrastination Engine ==================== */"
    if marker in css:
        # Replace existing block cleanly so updates apply safely
        idx = css.index(marker)
        css = css[:idx].rstrip() + "\n\n" + AP_CSS.strip() + "\n"
        p.write_text(css, encoding="utf-8")
        print("styles.css: refreshed Anti-Procrastination styles")
    else:
        p.write_text(css.rstrip() + "\n\n" + AP_CSS.strip() + "\n", encoding="utf-8")
        print("styles.css: appended Anti-Procrastination styles")


def patch_app_js(root: Path) -> None:
    """Keep #ap-hud-root visible when navigateSection toggles main children."""
    p = root / "app.js"
    js = p.read_text(encoding="utf-8-sig")
    if ":not(#ap-hud-root)" in js:
        print("app.js: already excludes #ap-hud-root in router")
        return

    old_sel = 'main > *:not(#section-placeholder):not(#section-avyaya)'
    new_sel = 'main > *:not(#section-placeholder):not(#section-avyaya):not(#ap-hud-root)'
    if old_sel in js:
        js = js.replace(old_sel, new_sel, 1)
        p.write_text(js, encoding="utf-8")
        print("app.js: updated router selector to keep #ap-hud-root persistent")
    elif 'main > *:not(#section-placeholder)' in js:
        js = js.replace('main > *:not(#section-placeholder)', 'main > *:not(#section-placeholder):not(#ap-hud-root)', 1)
        p.write_text(js, encoding="utf-8")
        print("app.js: updated router selector to keep #ap-hud-root persistent")
    else:
        print("app.js: router selector not found (HUD still works via independent render)")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")

    js_file = root / "anti_procrastination.js"
    js_file.write_text(AP_JS.strip() + "\n", encoding="utf-8")
    print(f"anti_procrastination.js: wrote {js_file.stat().st_size:,} bytes")

    patch_index_html(root)
    patch_styles_css(root)
    patch_app_js(root)

    print("\n=== Anti-Procrastination Architecture Installed ===")
    print("Checkpoint Cycle     : Every 10 Good/Easy cards -> 15-Q, 4-Heart Multi-Format Exam")
    print("Mandatory Recovery   : 2x consecutive passes for all Again / Hard / Missed cards")
    print("Error Log Graduation : Day+1 Check -> Day+3 Final Graduation (+ Leech & Forensics)")
    print("Milestone Gates      : 25% / 50% / 75% / 100% Exclusive Śāstra Exams (no double-testing)")
    print("Active Decks         : /dhatu (Dhātus) & /avyaya (Avyayas)")
    print("\nRun next to deploy live:")
    print("  git add .")
    print('  git commit -m "Add Anti-Procrastination Architecture (10-card gate, 2x recovery, Day+1/3 Error Log)"')
    print("  git push")


if __name__ == "__main__":
    main()
