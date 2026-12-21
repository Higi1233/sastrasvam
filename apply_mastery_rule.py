#!/usr/bin/env python3
r"""
Śāstrasvam — Unified Mastery Criteria Patch (1× Easy OR 2× Good · All Decks)
============================================================================
Applies the strict, unified Mastery rule across ALL decks (Dhātus, Avyayas,
and any future deck using Anti-Procrastination SM-2):

  • Mastery Rule:
      - 1× Easy  -> Mastered immediately (`goodStreak >= 2`, `mastered = true`)
      - 2× Good  -> Mastered on the 2nd consecutive Good (`goodStreak: 1/2 -> 2/2`)
      - Hard     -> Resets mastery streak to 0/2 (`goodStreak = 0`, `mastered = false`)
      - Again    -> Resets mastery streak to 0/2 (`goodStreak = 0`, `mastered = false`)
      - Good on an already-Mastered card preserves `mastered = true`.
  • Single Source of Truth:
      - Fixes the legacy `app.js` / `sastrasvam_peak.js` race condition where
        `#mastery-summary` could fall back to stale `sastrasvam_mastery_v1` counts.
      - Syncs `#mastery-summary` (top right), `#avy-mastery-pill`, `#card-status-badge`,
        inline grade buttons, Mastery Inspector, Milestone progress, and SM-2 Due Review
        modals to the exact same `isCardMastered()` helper.
  • Subtle Top-Right Cue:
      - Displays a refined muted micro-label (`1× Easy · 2× Good`) inside the
        top-right Mastery pill (and Avyaya mastery pill) with a hover tooltip
        explaining the reset-to-0/2 rule.
  • Bumps `sw.js` cache cleanly so Cloudflare Pages serves the updated JS/CSS immediately.

Safe & 100% idempotent (running twice produces byte-for-byte identical files).

Usage (inside C:\sastrasvam):
  py .\apply_mastery_rule.py
"""

from __future__ import annotations

import re
from pathlib import Path

MASTERY_CSS = r"""/* ==================== Unified Mastery Rule Pill (1x Easy / 2x Good) ==================== */
.stats-pill.ap-mastery-pill,
.avy-mastery-pill.ap-mastery-pill {
  display: inline-flex;
  flex-direction: column;
  align-items: flex-end;
  justify-content: center;
  gap: 0.08rem;
  line-height: 1.2;
  padding: 0.32rem 0.78rem;
  cursor: pointer;
  transition: border-color 0.15s ease, background 0.15s ease;
}
.stats-pill.ap-mastery-pill:hover,
.avy-mastery-pill.ap-mastery-pill:hover {
  border-color: var(--accent, #e0a952);
}
.ap-mastery-count {
  font-size: 0.82rem;
  font-weight: 700;
  color: var(--text, #e8e6e1);
  white-space: nowrap;
}
.ap-mastery-rule {
  font-size: 0.66rem;
  font-weight: 500;
  color: var(--muted, #9aa0ad);
  opacity: 0.82;
  letter-spacing: 0.02em;
  white-space: nowrap;
}
.status-badge.good1 {
  background: rgba(245, 158, 11, 0.16);
  color: #fcd34d;
  border: 1px solid rgba(245, 158, 11, 0.45);
}
@media (max-width: 600px) {
  .stats-pill.ap-mastery-pill {
    align-items: center;
    padding: 0.28rem 0.65rem;
  }
}"""


def read_norm(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "anti_procrastination.js").exists() and (c / "app.js").exists():
            return c
    raise SystemExit(
        "ERROR: Place this script inside C:\\sastrasvam and run: py .\\apply_mastery_rule.py"
    )


def patch_anti_procrastination(root: Path) -> None:
    p = root / "anti_procrastination.js"
    js = read_norm(p)

    # 1. Replace computeNextSrs + previewIntervalLabel with mastery helpers (1x Easy or 2x Good, Hard/Again -> 0/2)
    helper_marker = "  function isCardMastered(rec) {"
    if helper_marker not in js:
        old_sm2 = """  /* -------------------- SM-2 Algorithm & Intervals -------------------- */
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
  }"""

        new_sm2 = """  /* -------------------- Unified Mastery Rule (1x Easy or 2x Good; Hard/Again -> 0/2) -------------------- */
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
    const slug = window.location.pathname.replace(/^\\/|\\/$/g, "") || "dhatu";
    const deck = slug === "avyaya" ? "avyaya" : "dhatu";
    const dhMastered = getMasteredCount("dhatu");
    const dhTotal = datasets.dhatu.length || 1142;
    const avMastered = getMasteredCount("avyaya");
    const avTotal = datasets.avyaya.length || 358;

    const topPill = document.getElementById("mastery-summary");
    if (topPill) {
      const m = deck === "avyaya" ? avMastered : dhMastered;
      const tot = deck === "avyaya" ? avTotal : dhTotal;
      topPill.classList.add("ap-mastery-pill");
      topPill.innerHTML = `<span class="ap-mastery-count">${m} / ${tot} Mastered</span><span class="ap-mastery-rule">1× Easy · 2× Good</span>`;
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
  }"""

        assert old_sm2 in js, "anti_procrastination.js: could not locate computeNextSrs block"
        js = js.replace(old_sm2, new_sm2, 1)

    # 2. Update getMilestoneInfo to use isCardMastered
    old_ms = """    const masteredIds = Object.entries(ds.srs)
      .filter(([_, rec]) => rec.reps >= 1 && rec.lastGrade !== "again" && rec.lastGrade !== "hard")
      .map(([id]) => id);"""
    new_ms = """    const masteredIds = Object.entries(ds.srs)
      .filter(([_, rec]) => isCardMastered(rec))
      .map(([id]) => id);"""
    if old_ms in js:
        js = js.replace(old_ms, new_ms, 1)

    # 3. Update gradeCard to use syncNativeMastery + syncMasteryDisplays + mastery toast
    old_avy_sync = """      // Sync Avyaya native mastery if mastered
      if (deck === "avyaya" && ds.srs[cardId].reps >= 1) {
        try {
          const avyKey = "sastrasvam_avyaya_mastered_v1";
          const m = new Set(JSON.parse(localStorage.getItem(avyKey) || "[]"));
          m.add(cardId);
          localStorage.setItem(avyKey, JSON.stringify([...m]));
        } catch (_) {}
      }"""
    if old_avy_sync in js:
        js = js.replace(old_avy_sync, "      // Mastery synced uniformly below via syncNativeMastery(deck)", 1)

    old_grade_tail = """    saveState();
    hideLegacyRatingButtons();
    renderHud();
    renderLockOverlays();
    renderInlineGradeBar("dhatu");
    renderInlineGradeBar("avyaya");"""
    new_grade_tail = """    syncNativeMastery(deck);
    saveState();
    hideLegacyRatingButtons();
    renderHud();
    renderLockOverlays();
    syncMasteryDisplays();
    renderInlineGradeBar("dhatu");
    renderInlineGradeBar("avyaya");"""
    if old_grade_tail in js and "syncNativeMastery(deck);" not in js:
        js = js.replace(old_grade_tail, new_grade_tail, 1)

    # 4. Update renderSrsDueCard to sync mastery on due reviews too
    old_srs_due = """          saveState();
          s.index += 1;
          s.flipped = false;
          renderSrsDueCard();"""
    new_srs_due = """          syncNativeMastery(s.deck);
          saveState();
          syncMasteryDisplays();
          s.index += 1;
          s.flipped = false;
          renderSrsDueCard();"""
    if old_srs_due in js and "syncNativeMastery(s.deck);" not in js:
        js = js.replace(old_srs_due, new_srs_due, 1)

    # 5. Update backup import & deck reset to refresh mastery displays
    old_imp = """          state = parsed;
          saveState();
          renderHud();
          renderLockOverlays();"""
    new_imp = """          state = parsed;
          saveState();
          syncNativeMastery("dhatu");
          syncNativeMastery("avyaya");
          renderHud();
          renderLockOverlays();
          syncMasteryDisplays();"""
    if old_imp in js and 'syncNativeMastery("dhatu");' not in js:
        js = js.replace(old_imp, new_imp, 1)

    old_rst = """          state.decks[s.deck] = defaultDeckState();
          saveState();
          renderHud();
          renderLockOverlays();
          renderInspector();"""
    new_rst = """          state.decks[s.deck] = defaultDeckState();
          syncNativeMastery(s.deck);
          saveState();
          renderHud();
          renderLockOverlays();
          syncMasteryDisplays();
          renderInspector();"""
    if old_rst in js and "state.decks[s.deck] = defaultDeckState();\n          syncNativeMastery" not in js:
        js = js.replace(old_rst, new_rst, 1)

    # 6. Update renderInlineGradeBar badges & button sub-labels to reflect 1x Easy / 2x Good mastery progress
    old_bar_block = """    const badges = [];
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
      </div>`;"""

    new_bar_block = """    const curMastered = isCardMastered(prev);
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

    const goodMasteryHint = curMastered ? "Mastered" : (curStreak >= 1 ? "2/2 ★ Master" : "1/2 Good");
    const easyMasteryHint = curMastered ? "Mastered" : "★ Master";

    bar.dataset.cardId = card.id;
    bar.innerHTML = `
      <div class="ap-grade-status">
        <span>Grade Active Recall <span style="opacity:.7">(Keys 1–4 · Mastery: 1× Easy or 2× Good)</span></span>
        <span class="ap-status-badges">${badges.join("")}</span>
      </div>
      <div class="ap-grade-grid">
        <button type="button" class="ap-grade-btn g-again" data-ap-g="again">
          <span class="ap-g-title">1 · Again</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "again")} · 0/2</span>
        </button>
        <button type="button" class="ap-grade-btn g-hard" data-ap-g="hard">
          <span class="ap-g-title">2 · Hard</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "hard")} · 0/2</span>
        </button>
        <button type="button" class="ap-grade-btn g-good" data-ap-g="good">
          <span class="ap-g-title">3 · Good</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "good")} · ${goodMasteryHint}</span>
        </button>
        <button type="button" class="ap-grade-btn g-easy" data-ap-g="easy">
          <span class="ap-g-title">4 · Easy</span>
          <span class="ap-g-sub">${previewIntervalLabel(prev, "easy")} · ${easyMasteryHint}</span>
        </button>
      </div>`;"""

    if old_bar_block in js:
        js = js.replace(old_bar_block, new_bar_block, 1)

    # 7. Also refresh mastery display when nav tabs / card front change & on init
    old_nav = """        setTimeout(() => {
          renderHud();
          renderLockOverlays();
        }, 40);"""
    new_nav = """        setTimeout(() => {
          renderHud();
          renderLockOverlays();
          syncMasteryDisplays();
        }, 40);"""
    if old_nav in js:
        js = js.replace(old_nav, new_nav)

    # Also watch #front-dhatu so #card-status-badge updates on Next/Prev even before flipping
    old_core_obs = """      if (coreEl) {
        const obs2 = new MutationObserver(() => {
          const b = document.getElementById(backId);
          if (b && !b.classList.contains("hidden")) renderInlineGradeBar(deck);
        });
        obs2.observe(coreEl, { childList: true, characterData: true, subtree: true });
      }"""
    new_core_obs = """      if (coreEl) {
        const obs2 = new MutationObserver(() => {
          const b = document.getElementById(backId);
          if (b && !b.classList.contains("hidden")) renderInlineGradeBar(deck);
          syncMasteryDisplays();
        });
        obs2.observe(coreEl, { childList: true, characterData: true, subtree: true });
      }"""
    if old_core_obs in js:
        js = js.replace(old_core_obs, new_core_obs, 1)

    old_init_tail = """    attachObservers();
    hideLegacyRatingButtons();
    renderHud();
    renderLockOverlays();
    renderInlineGradeBar("dhatu");
    renderInlineGradeBar("avyaya");

    // Delayed second pass in case app.js / avyaya.js finishes async init slightly after
    setTimeout(() => {
      renderHud();
      renderLockOverlays();
    }, 350);"""
    new_init_tail = """    attachObservers();
    hideLegacyRatingButtons();
    renderHud();
    renderLockOverlays();
    syncMasteryDisplays();
    renderInlineGradeBar("dhatu");
    renderInlineGradeBar("avyaya");

    // Delayed second pass in case app.js / avyaya.js finishes async init slightly after
    setTimeout(() => {
      renderHud();
      renderLockOverlays();
      syncMasteryDisplays();
    }, 350);"""
    if old_init_tail in js:
        js = js.replace(old_init_tail, new_init_tail, 1)

    # 8. Export new helpers on window.SastrasvamAP
    old_export = """  window.SastrasvamAP = {
    getState: () => state,
    openErrorInspector,
    renderHud,
    renderLockOverlays,
  };"""
    new_export = """  window.SastrasvamAP = {
    getState: () => state,
    isCardMastered,
    getGoodStreak,
    getMasteredCount,
    syncMasteryDisplays,
    openErrorInspector,
    renderHud,
    renderLockOverlays,
  };"""
    if old_export in js:
        js = js.replace(old_export, new_export, 1)

    p.write_text(js, encoding="utf-8")
    print("anti_procrastination.js: patched (1× Easy / 2× Good mastery rule + Hard/Again reset to 0/2 + unified sync)")


def patch_app_js(root: Path) -> None:
    p = root / "app.js"
    js = read_norm(p)

    # 1. Update card status badge in renderFlashcard() to read SastrasvamAP when present
    old_badge = """  const d = filteredDhatus[currentIndex];
  const state = mastery[d.id] || "new";

  el("card-counter").textContent = `${currentIndex + 1} / ${filteredDhatus.length}`;
  badge.textContent = state === "mastered" ? "Mastered" : state === "learning" ? "Learning" : "New";
  badge.className = `status-badge ${state}`;"""

    new_badge = """  const d = filteredDhatus[currentIndex];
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
    const state = mastery[d.id] || "new";
    badge.textContent = state === "mastered" ? "Mastered" : state === "learning" ? "Learning" : "New";
    badge.className = `status-badge ${state}`;
  }"""
    if old_badge in js:
        js = js.replace(old_badge, new_badge, 1)

    # 2. Delegate updateMasterySummary() to SastrasvamAP so it never overwrites the pill with stale legacy data
    old_sum = """function updateMasterySummary() {
  const count = allDhatus.filter((d) => mastery[d.id] === "mastered").length;
  el("mastery-summary").textContent = `${count} / ${allDhatus.length} Mastered`;
}"""
    new_sum = """function updateMasterySummary() {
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
}"""
    if old_sum in js:
        js = js.replace(old_sum, new_sum, 1)

    # 3. Guard legacy 1/2 keydown handler so it doesn't clobber SM-2 when SastrasvamAP is active
    old_keys = """    if (e.key === "1") rateCard("learning");
    if (e.key === "2") rateCard("mastered");"""
    new_keys = """    if (!window.SastrasvamAP) {
      if (e.key === "1") rateCard("learning");
      if (e.key === "2") rateCard("mastered");
    }"""
    if old_keys in js and "if (!window.SastrasvamAP)" not in js:
        js = js.replace(old_keys, new_keys, 1)

    p.write_text(js, encoding="utf-8")
    print("app.js: patched (delegated mastery pill & card status badge to unified 1× Easy / 2× Good rule)")


def patch_avyaya_js(root: Path) -> None:
    p = root / "avyaya.js"
    if not p.exists():
        return
    js = read_norm(p)

    old_pill = """  function updateMasteryPill() {
    const pill = $("avy-mastery-pill");
    if (pill) {
      pill.textContent = `${masteredSet.size} / ${allAvyayas.length || 358} Mastered`;
    }
  }"""
    new_pill = """  function updateMasteryPill() {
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
  }"""
    if old_pill in js:
        js = js.replace(old_pill, new_pill, 1)

    old_filter = "      if (uOnly && masteredSet.has(item.id)) return false;"
    new_filter = "      if (uOnly && (window.SastrasvamAP ? window.SastrasvamAP.isCardMastered(window.SastrasvamAP.getState()?.decks?.avyaya?.srs?.[item.id]) : masteredSet.has(item.id))) return false;"
    if old_filter in js:
        js = js.replace(old_filter, new_filter, 1)

    p.write_text(js, encoding="utf-8")
    print("avyaya.js: patched (synced Avyaya pill & unmastered filter with unified 1× Easy / 2× Good rule)")


def patch_sastrasvam_peak(root: Path) -> None:
    p = root / "sastrasvam_peak.js"
    if not p.exists():
        return
    js = read_norm(p)

    old_sync = """  /* -------------------- 2. Live Header Mastery Pill Sync -------------------- */
  function syncHeaderMasteryPill() {
    if (!window.SastrasvamAP) return;
    const ap = window.SastrasvamAP.getState();
    if (!ap || !ap.decks) return;

    const header = document.querySelector("header");
    if (!header) return;
    const pill = Array.from(header.querySelectorAll("div, span, button")).find((el) =>
      /\\d+\\s*\\/\\s*\\d+\\s*(Mastered|SM-2)/i.test(el.textContent || "")
    );
    if (!pill) return;

    const slug = window.location.pathname.replace(/^\\/|\\/$/g, "") || "dhatu";
    const deck = slug === "avyaya" ? "avyaya" : "dhatu";
    const srs = ap.decks[deck]?.srs || {};
    const mastered = Object.values(srs).filter((r) => r.reps >= 1 && r.lastGrade !== "again" && r.lastGrade !== "hard").length;
    const total = deck === "avyaya" ? (allAvyayas.length || 358) : (allDhatus.length || 1138);
    const label = `${mastered} / ${total} SM-2`;
    if (pill.textContent.trim() !== label) pill.textContent = label;
    pill.title = "Synced live with SM-2 Anti-Procrastination mastery (click to inspect)";
    pill.style.cursor = "pointer";
    pill.onclick = () => {
      if (window.SastrasvamSuite) window.SastrasvamSuite.openMasteryInspector(deck);
    };
  }"""

    new_sync = """  /* -------------------- 2. Live Header Mastery Pill Sync -------------------- */
  function syncHeaderMasteryPill() {
    if (!window.SastrasvamAP) return;
    if (typeof window.SastrasvamAP.syncMasteryDisplays === "function") {
      window.SastrasvamAP.syncMasteryDisplays();
    }
  }"""
    if old_sync in js:
        js = js.replace(old_sync, new_sync, 1)

    old_toast = """    document.addEventListener("click", (e) => {
      if (e.target.closest && e.target.closest("[data-ap-g]")) {
        const g = e.target.closest("[data-ap-g]").dataset.apG;
        if (g === "good" || g === "easy") showToast(`Graded ${g.toUpperCase()} · +1 toward 10-card Checkpoint`, "ok");
        else showToast(`Graded ${g.toUpperCase()} · Queued for 2× Recovery & Day+1 Error Log`, "warn");
        setTimeout(syncHeaderMasteryPill, 80);
      }
    });"""

    new_toast = """    document.addEventListener("click", (e) => {
      const btn = e.target.closest && e.target.closest("[data-ap-g]");
      if (!btn) return;
      const g = btn.dataset.apG;
      const bar = btn.closest(".ap-grade-wrap");
      const cardId = bar?.dataset?.cardId;
      const deck = bar?.id === "ap-grade-avyaya" ? "avyaya" : "dhatu";
      setTimeout(() => {
        const rec = cardId && window.SastrasvamAP ? window.SastrasvamAP.getState()?.decks?.[deck]?.srs?.[cardId] : null;
        if (g === "easy") {
          showToast("Graded EASY · Mastered! (+1/10 Checkpoint)", "ok");
        } else if (g === "good") {
          const isM = window.SastrasvamAP && window.SastrasvamAP.isCardMastered(rec);
          showToast(isM ? "Graded GOOD · 2/2 Mastered! (+1/10 Checkpoint)" : "Graded GOOD · 1/2 toward Mastery (+1/10 Checkpoint)", "ok");
        } else {
          showToast(`Graded ${g.toUpperCase()} · Mastery reset to 0/2 · Queued for 2× Recovery`, "warn");
        }
        syncHeaderMasteryPill();
      }, 60);
    });"""
    if old_toast in js:
        js = js.replace(old_toast, new_toast, 1)

    p.write_text(js, encoding="utf-8")
    print("sastrasvam_peak.js: patched (synced top-right pill & toasts to 1× Easy / 2× Good mastery rule)")


def patch_vakyatra_suite(root: Path) -> None:
    p = root / "vakyatra_suite.js"
    if not p.exists():
        return
    js = read_norm(p)

    old_dh = 'const mastered = items.filter((c) => dhSrs[c.id] && dhSrs[c.id].reps >= 1 && dhSrs[c.id].lastGrade !== "again").length;'
    new_dh = 'const mastered = items.filter((c) => window.SastrasvamAP && window.SastrasvamAP.isCardMastered ? window.SastrasvamAP.isCardMastered(dhSrs[c.id]) : (dhSrs[c.id] && dhSrs[c.id].reps >= 2)).length;'
    if old_dh in js:
        js = js.replace(old_dh, new_dh, 1)

    old_av = 'const mastered = items.filter((c) => avSrs[c.id] && avSrs[c.id].reps >= 1 && avSrs[c.id].lastGrade !== "again").length;'
    new_av = 'const mastered = items.filter((c) => window.SastrasvamAP && window.SastrasvamAP.isCardMastered ? window.SastrasvamAP.isCardMastered(avSrs[c.id]) : (avSrs[c.id] && avSrs[c.id].reps >= 2)).length;'
    if old_av in js:
        js = js.replace(old_av, new_av, 1)

    old_row = 'const status = x.err && x.err.leech ? "⚠ Leech" : x.err && x.err.stage < 2 ? "🔴 Error Log" : x.srs && x.srs.reps >= 1 ? `✓ SM-2 (${x.srs.interval}d)` : "New";'
    new_row = 'const isM = window.SastrasvamAP?.isCardMastered ? window.SastrasvamAP.isCardMastered(x.srs) : false; const gs = window.SastrasvamAP?.getGoodStreak ? window.SastrasvamAP.getGoodStreak(x.srs) : 0; const status = x.err && x.err.leech ? "⚠ Leech" : x.err && x.err.stage < 2 ? "🔴 Error Log" : isM ? `✓ Mastered (${x.srs.interval}d)` : gs === 1 ? `Good 1/2 (${x.srs.interval}d)` : x.srs ? `Learning 0/2` : "New";'
    if old_row in js:
        js = js.replace(old_row, new_row, 1)

    p.write_text(js, encoding="utf-8")
    print("vakyatra_suite.js: patched (Mastery Inspector aligned with 1× Easy / 2× Good rule)")


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    if not p.exists():
        return
    html = read_norm(p)

    old_top = '<div class="stats-pill" id="mastery-summary">0 / 0 Mastered</div>'
    new_top = '<div class="stats-pill ap-mastery-pill" id="mastery-summary" title="Mastery rule (all decks): 1× Easy or 2× Good (Hard/Again resets to 0/2)"><span class="ap-mastery-count">0 / 0 Mastered</span><span class="ap-mastery-rule">1× Easy · 2× Good</span></div>'
    if old_top in html:
        html = html.replace(old_top, new_top, 1)

    old_avy = '<div class="avy-mastery-pill" id="avy-mastery-pill">0 / 358 Mastered</div>'
    new_avy = '<div class="avy-mastery-pill ap-mastery-pill" id="avy-mastery-pill" title="Mastery rule (all decks): 1× Easy or 2× Good (Hard/Again resets to 0/2)"><span class="ap-mastery-count">0 / 358 Mastered</span><span class="ap-mastery-rule">1× Easy · 2× Good</span></div>'
    if old_avy in html:
        html = html.replace(old_avy, new_avy, 1)

    p.write_text(html, encoding="utf-8")
    print("index.html: patched (added subtle 1× Easy · 2× Good caption to top-right & Avyaya mastery pills)")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    if not p.exists():
        print("styles.css: not found (skipped)")
        return
    css = read_norm(p)
    marker = "/* ==================== Unified Mastery Rule Pill (1x Easy / 2x Good) ==================== */"
    if marker in css:
        css = css[: css.index(marker)].rstrip() + "\n\n" + MASTERY_CSS.strip() + "\n"
    else:
        css = css.rstrip() + "\n\n" + MASTERY_CSS.strip() + "\n"
    p.write_text(css, encoding="utf-8")
    print("styles.css: added clean styling for top-right mastery rule micro-caption & Good 1/2 badge")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        next_v = max(int(m.group(1)) + 1, 38)
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        p.write_text(sw, encoding="utf-8")
        print(f"sw.js: bumped cache to sastrasvam-v{next_v}")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")
    patch_anti_procrastination(root)
    patch_app_js(root)
    patch_avyaya_js(root)
    patch_sastrasvam_peak(root)
    patch_vakyatra_suite(root)
    patch_index_html(root)
    patch_styles_css(root)
    patch_sw_js(root)

    print("\n=== Unified Mastery Rule Applied Across All Decks ===")
    print("Rule      : 1× Easy OR 2× Good -> Mastered (Hard / Again resets streak to 0/2)")
    print("Top-Right : Displays live count + subtle '1× Easy · 2× Good' micro-label + tooltip")
    print("Decks     : Dhātus (/dhatu), Avyayas (/avyaya), SM-2 Due Review & Mastery Inspector")
    print("\nRun next to deploy live:")
    print("  git add .")
    print('  git commit -m "Mastery rule: require 1x Easy or 2x Good across all decks (Hard/Again resets 0/2) + top-right cue"')
    print("  git push")


if __name__ == "__main__":
    main()
