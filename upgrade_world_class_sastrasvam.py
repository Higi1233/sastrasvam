#!/usr/bin/env python3
r"""
Śāstrasvam — World-Class Upgrade (VakYatra + VerbaVia Parity & Airtight Mastery)
================================================================================
Elevates Śāstrasvam to a world-class Sanskrit Vyākaraṇa platform by combining
every positive feature of VakYatra & VerbaVia with airtight card mastery criteria:

  1. Airtight Card Mastery Criteria (`1× Easy · 2× Good` Single Source of Truth):
     • Disables legacy `app.js` 1/2 key bypass & `rateCard()` drift when SM-2 is active.
     • Updates `app.js` & `avyaya.js` Browse views to display live SM-2 mastery badges
       (`✓ Mastered`, `Good 1/2`, `Learning 0/2`, `New`).
     • Migrates any pre-existing legacy mastered IDs cleanly into `state.decks[dk].srs`
       once on load, deduplicates & sanitizes `checkpointCards` so `checkpointCount`
       ALWAYS matches unique unmastered cards in the active cycle (and strips a card
       from `checkpointCards` if missed mid-cycle!).
     • Strictly enforces: ALREADY-MASTERED cards rated Good or Easy update SM-2 &
       daily goals quietly and NEVER count toward the 15-Q Checkpoint Exam.
     • Syncs across open browser tabs via `storage` event listener.

  2. Cross-Device Cloud Sync (`sastrasvam_cloud.js` + Topbar `☁ Sign In` button):
     • Passwordless Supabase Email OTP (6-digit code) using native `fetch()` (zero CDN
       dependency, offline-safe) + non-destructive smart merge across all 6 decks.
     • Includes one-time Cloud Setup drawer & one-click SQL Table + RLS copier.

  3. Tactile Web Audio Soundscapes, Daily Study Goal, 14-Day Heatmap & Lotus Confetti
     (`sastrasvam_worldclass.js`):
     • Synthesized harmonic chimes on card flip, Good, Mastered, Miss, and Exam Pass
       (toggleable in Settings & utility bar `🔔 SFX`).
     • Configurable Daily Study Goal (`10/20/30/50`) with live HUD pill (`🎯 X/20 Today`)
       + 14-Day Golden Activity Heatmap on both Homepage and Mastery Inspector.
     • Press `?` anywhere for the Keyboard Shortcuts & Mastery Criteria cheat-sheet.

  4. All-6-Deck Canon Exams, 1,800-Card Inspector & 8-Passage Reading Lab
     (`vakyatra_suite.js`):
     • Upgrades Placement (15 Qs) & 60-Min Grand Mastery Exam (60 Qs) to cover ALL 6
       modules (Dhātus, Avyayas, Tiṅ, Sup, Kṛt, Taddhita + Śāstra Cloze) with auto-save!
     • Upgrades Card-Level Status Inspector to search & filter all 1,800 cards across
       all 6 decks with status pills (`All`, `Mastered`, `Good 1/2`, `Learning`, `Errors`, `New`).
     • Expands Śāstra Reading Lab from 5 → 8 tiered passages (adding Taittirīya 2.1.1,
       Bṛhadāraṇyaka 1.3.28 & Śvetāśvatara 6.23) + cleaner Sanskrit TTS pronunciation.
     • Updates `sw.js` precache to **`sastrasvam-v45`**.

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\upgrade_world_class_sastrasvam.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

CLOUD_JS = r"""/* =========================================================================
 * Śāstrasvam — Cross-Device Cloud Sync (Supabase Passwordless Email OTP)
 * =========================================================================
 * Zero external CDN dependencies — uses native fetch() against Supabase
 * GoTrue (/auth/v1) & PostgREST (/rest/v1/sastrasvam_progress).
 *
 * Configure once either via:
 *   1. /sastrasvam_cloud_config.js setting:
 *        window.SASTRASVAM_CLOUD_CONFIG = { url: "https://xxx.supabase.co", anonKey: "eyJ..." };
 *   2. Or directly inside the "☁ Sign In" modal ("Cloud Setup" accordion).
 *
 * Non-destructive smart merge preserves the union of all mastered cards,
 * highest SM-2 intervals/streaks, daily study heatmap logs, and exam stats.
 * ========================================================================= */
(function () {
  const CFG_KEY = "sastrasvam_cloud_cfg_v1";
  const AUTH_KEY = "sastrasvam_cloud_auth_v1";
  const TABLE = "sastrasvam_progress";

  const SQL_SCHEMA = `-- Run once in Supabase -> SQL Editor:
create table if not exists public.sastrasvam_progress (
  user_id uuid primary key references auth.users(id) on delete cascade,
  email text,
  payload jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);

alter table public.sastrasvam_progress enable row level security;

create policy "Users manage own sastrasvam progress"
  on public.sastrasvam_progress
  for all
  using (auth.uid() = user_id)
  with check (auth.uid() = user_id);`;

  let syncTimer = null;
  let syncing = false;
  let lastSyncAt = null;
  let pendingEmail = "";
  let otpStep = false;

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function getConfig() {
    if (window.SASTRASVAM_CLOUD_CONFIG && window.SASTRASVAM_CLOUD_CONFIG.url && window.SASTRASVAM_CLOUD_CONFIG.anonKey) {
      return {
        url: String(window.SASTRASVAM_CLOUD_CONFIG.url).replace(/\/+$/, ""),
        anonKey: String(window.SASTRASVAM_CLOUD_CONFIG.anonKey).trim(),
      };
    }
    try {
      const raw = JSON.parse(localStorage.getItem(CFG_KEY) || "null");
      if (raw && raw.url && raw.anonKey) {
        return { url: String(raw.url).replace(/\/+$/, ""), anonKey: String(raw.anonKey).trim() };
      }
    } catch (_) {}
    return null;
  }

  function saveConfig(url, anonKey) {
    const clean = { url: String(url || "").trim().replace(/\/+$/, ""), anonKey: String(anonKey || "").trim() };
    localStorage.setItem(CFG_KEY, JSON.stringify(clean));
    updateTopbarBtn();
  }

  function getAuth() {
    try {
      const raw = JSON.parse(localStorage.getItem(AUTH_KEY) || "null");
      if (raw && raw.access_token && raw.user?.id) return raw;
    } catch (_) {}
    return null;
  }

  function saveAuth(auth) {
    if (!auth) localStorage.removeItem(AUTH_KEY);
    else localStorage.setItem(AUTH_KEY, JSON.stringify(auth));
    updateTopbarBtn();
  }

  function toast(msg, tone = "ok") {
    if (window.SastrasvamToast) window.SastrasvamToast(msg, tone);
  }

  async function supaFetch(path, opts = {}) {
    const cfg = getConfig();
    if (!cfg) throw new Error("Supabase project URL & Anon Key not configured yet.");
    const headers = {
      apikey: cfg.anonKey,
      "Content-Type": "application/json",
      ...(opts.headers || {}),
    };
    const res = await fetch(`${cfg.url}${path}`, { ...opts, headers });
    const text = await res.text();
    let json = null;
    try { json = text ? JSON.parse(text) : null; } catch (_) {}
    if (!res.ok) {
      const msg = json?.msg || json?.error_description || json?.message || `HTTP ${res.status}`;
      throw new Error(msg);
    }
    return json;
  }

  async function refreshTokenIfNeeded() {
    const auth = getAuth();
    if (!auth) return null;
    if (auth.expires_at && Date.now() < auth.expires_at - 60000) return auth;
    if (!auth.refresh_token) return auth;
    try {
      const data = await supaFetch("/auth/v1/token?grant_type=refresh_token", {
        method: "POST",
        body: JSON.stringify({ refresh_token: auth.refresh_token }),
      });
      if (data && data.access_token) {
        const next = {
          access_token: data.access_token,
          refresh_token: data.refresh_token || auth.refresh_token,
          expires_at: Date.now() + (data.expires_in || 3600) * 1000,
          user: data.user || auth.user,
        };
        saveAuth(next);
        return next;
      }
    } catch (_) {}
    return auth;
  }

  async function sendOtp(email) {
    const cleanEmail = String(email || "").trim().toLowerCase();
    if (!cleanEmail || !cleanEmail.includes("@")) throw new Error("Please enter a valid email address.");
    await supaFetch("/auth/v1/otp", {
      method: "POST",
      body: JSON.stringify({ email: cleanEmail, create_user: true }),
    });
    pendingEmail = cleanEmail;
    otpStep = true;
  }

  async function verifyOtp(email, token) {
    const cleanEmail = String(email || pendingEmail || "").trim().toLowerCase();
    const cleanCode = String(token || "").replace(/\s+/g, "");
    if (!cleanCode) throw new Error("Enter the 6-digit code from your email.");
    const data = await supaFetch("/auth/v1/verify", {
      method: "POST",
      body: JSON.stringify({ email: cleanEmail, token: cleanCode, type: "email" }),
    });
    if (!data || !data.access_token || !data.user) {
      throw new Error("Verification failed. Please check the code and try again.");
    }
    saveAuth({
      access_token: data.access_token,
      refresh_token: data.refresh_token,
      expires_at: Date.now() + (data.expires_in || 3600) * 1000,
      user: { id: data.user.id, email: data.user.email || cleanEmail },
    });
    otpStep = false;
    await syncNow(true);
  }

  function collectLocalPayload() {
    return {
      ap: (() => { try { return JSON.parse(localStorage.getItem("sastrasvam_ap_v1") || "null"); } catch (_) { return null; } })(),
      exams: (() => { try { return JSON.parse(localStorage.getItem("sastrasvam_suite_exams_v1") || "null"); } catch (_) { return null; } })(),
      prefs: (() => { try { return JSON.parse(localStorage.getItem("sastrasvam_suite_prefs_v1") || "null"); } catch (_) { return null; } })(),
      wc: (() => { try { return JSON.parse(localStorage.getItem("sastrasvam_wc_v1") || "null"); } catch (_) { return null; } })(),
      savedAt: Date.now(),
    };
  }

  function mergeSrsRecord(a, b) {
    if (!a) return b;
    if (!b) return a;
    const isM = (r) => (typeof r.mastered === "boolean" ? r.mastered : (r.lastGrade === "easy" || (r.lastGrade === "good" && r.reps >= 2)));
    const revA = a.totalReviews || a.reps || 0;
    const revB = b.totalReviews || b.reps || 0;
    if (revB > revA) return { ...b, mastered: isM(b) || (isM(a) && b.lastGrade !== "again" && b.lastGrade !== "hard") };
    if (revA > revB) return { ...a, mastered: isM(a) || (isM(b) && a.lastGrade !== "again" && a.lastGrade !== "hard") };
    return isM(b) && !isM(a) ? b : a;
  }

  function mergeApStates(localAp, remoteAp) {
    if (!localAp) return remoteAp;
    if (!remoteAp) return localAp;
    const out = JSON.parse(JSON.stringify(localAp));
    out.discipline = out.discipline || {};
    const rd = remoteAp.discipline || {};
    out.discipline.streak = Math.max(out.discipline.streak || 0, rd.streak || 0);
    out.discipline.totalReviews = Math.max(out.discipline.totalReviews || 0, rd.totalReviews || 0);
    if ((rd.lastStudyDate || "") > (out.discipline.lastStudyDate || "")) {
      out.discipline.lastStudyDate = rd.lastStudyDate;
    }
    const mergedLog = { ...(out.discipline.dailyLog || {}) };
    for (const [day, cnt] of Object.entries(rd.dailyLog || {})) {
      mergedLog[day] = Math.max(mergedLog[day] || 0, cnt || 0);
    }
    out.discipline.dailyLog = mergedLog;

    const allDecks = ["dhatu", "avyaya", "tin", "sup", "krt", "taddhita"];
    out.decks = out.decks || {};
    for (const dk of allDecks) {
      const ld = out.decks[dk];
      const rdk = remoteAp.decks?.[dk];
      if (!ld && rdk) { out.decks[dk] = rdk; continue; }
      if (!ld || !rdk) continue;
      const srs = { ...(ld.srs || {}) };
      for (const [cid, rRec] of Object.entries(rdk.srs || {})) {
        srs[cid] = mergeSrsRecord(srs[cid], rRec);
      }
      ld.srs = srs;
      ld.examsPassed = Math.max(ld.examsPassed || 0, rdk.examsPassed || 0);
      ld.totalGraduated = Math.max(ld.totalGraduated || 0, rdk.totalGraduated || 0);
      ld.milestonesCleared = [...new Set([...(ld.milestonesCleared || []), ...(rdk.milestonesCleared || [])])];
      // Merge errorLog conservatively
      ld.errorLog = { ...(rdk.errorLog || {}), ...(ld.errorLog || {}) };
    }
    return out;
  }

  async function syncNow(announce = false) {
    const auth = await refreshTokenIfNeeded();
    if (!auth || syncing) return;
    syncing = true;
    updateTopbarBtn();
    try {
      const local = collectLocalPayload();
      const rows = await supaFetch(
        `/rest/v1/${TABLE}?user_id=eq.${encodeURIComponent(auth.user.id)}&select=payload,updated_at`,
        { headers: { Authorization: `Bearer ${auth.access_token}` } }
      );
      const remote = Array.isArray(rows) && rows[0] ? rows[0].payload : null;
      const mergedAp = mergeApStates(local.ap, remote?.ap || null);
      if (mergedAp) {
        localStorage.setItem("sastrasvam_ap_v1", JSON.stringify(mergedAp));
        if (window.SastrasvamAP?.reloadFromStorage) window.SastrasvamAP.reloadFromStorage();
      }
      if (remote?.exams && (!local.exams || (remote.exams.masteryBestPct || 0) > (local.exams.masteryBestPct || 0))) {
        const mergedEx = {
          ...(local.exams || {}),
          ...(remote.exams || {}),
          rcCleared: [...new Set([...(local.exams?.rcCleared || []), ...(remote.exams?.rcCleared || [])])],
          masteryBestPct: Math.max(local.exams?.masteryBestPct || 0, remote.exams?.masteryBestPct || 0),
        };
        localStorage.setItem("sastrasvam_suite_exams_v1", JSON.stringify(mergedEx));
      }
      const nextPayload = {
        ...collectLocalPayload(),
        ap: mergedAp || local.ap,
      };
      await supaFetch(`/rest/v1/${TABLE}?on_conflict=user_id`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${auth.access_token}`,
          Prefer: "resolution=merge-duplicates,return=minimal",
        },
        body: JSON.stringify({
          user_id: auth.user.id,
          email: auth.user.email,
          payload: nextPayload,
          updated_at: new Date().toISOString(),
        }),
      });
      lastSyncAt = new Date();
      if (window.SastrasvamHome?.syncHomeIfVisible) window.SastrasvamHome.syncHomeIfVisible();
      if (announce) toast("☁ Cloud progress synced across all 6 modules!", "ok");
    } catch (err) {
      if (announce) toast(`Cloud sync notice: ${err.message}`, "warn");
    } finally {
      syncing = false;
      updateTopbarBtn();
    }
  }

  function scheduleAutoSync() {
    if (!getAuth() || !getConfig()) return;
    if (syncTimer) clearTimeout(syncTimer);
    syncTimer = setTimeout(() => syncNow(false), 2600);
  }

  function openCloudModal() {
    if (!window.SastrasvamSuite) return;
    const auth = getAuth();
    const cfg = getConfig();

    const setupBlock = `
      <details style="margin-top:0.9rem;background:var(--surface-2);border:1px solid var(--border);border-radius:11px;padding:0.75rem 0.9rem" ${!cfg ? "open" : ""}>
        <summary style="cursor:pointer;font-size:0.84rem;font-weight:700;color:var(--accent)">⚙ Supabase Cloud Setup ${cfg ? "(Configured ✓)" : "(One-Time Setup)"}</summary>
        <p style="font-size:0.8rem;color:var(--muted);line-height:1.55;margin:0.55rem 0">
          Connect your free Supabase project (same setup as VakYatra / VerbaVia) to sync all 1,800 cards across phone &amp; desktop via passwordless Email OTP.
        </p>
        <div style="display:flex;flex-direction:column;gap:0.5rem;margin-bottom:0.65rem">
          <input type="url" id="sc-cfg-url" class="avy-search" style="width:100%" placeholder="https://your-project.supabase.co" value="${esc(cfg?.url || "")}" />
          <input type="text" id="sc-cfg-key" class="avy-search" style="width:100%" placeholder="Supabase Anon Public Key (eyJ...)" value="${esc(cfg?.anonKey || "")}" />
          <div style="display:flex;gap:0.5rem;flex-wrap:wrap">
            <button type="button" class="ap-cta-btn" id="sc-cfg-save" style="padding:0.45rem 0.9rem;font-size:0.8rem">Save Cloud Keys</button>
            <button type="button" class="vs-btn" id="sc-copy-sql" style="font-size:0.78rem">📋 Copy SQL Table Setup</button>
          </div>
        </div>
      </details>`;

    let mainHtml = "";
    if (auth) {
      mainHtml = `
        <div style="padding:0.4rem 0">
          <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:0.6rem;padding:0.9rem 1rem;border-radius:12px;background:rgba(16,185,129,0.1);border:1px solid rgba(16,185,129,0.35);margin-bottom:0.9rem">
            <div>
              <div style="font-size:0.76rem;color:#6ee7b7;font-weight:700;text-transform:uppercase;letter-spacing:0.05em">☁ Connected &amp; Auto-Syncing</div>
              <div style="font-size:0.95rem;font-weight:700;color:var(--text);margin-top:0.2rem">${esc(auth.user.email)}</div>
              <div style="font-size:0.78rem;color:var(--muted);margin-top:0.15rem">${lastSyncAt ? `Last synced: ${lastSyncAt.toLocaleTimeString()}` : "Ready to sync all 6 decks, SM-2 intervals & heatmap"}</div>
            </div>
            <div style="display:flex;gap:0.5rem;flex-wrap:wrap">
              <button type="button" class="ap-cta-btn" id="sc-sync-now">${syncing ? "Syncing..." : "↻ Sync Now"}</button>
              <button type="button" class="vs-btn" id="sc-signout">Sign Out</button>
            </div>
          </div>
          ${setupBlock}
        </div>`;
    } else {
      mainHtml = `
        <div style="padding:0.25rem 0">
          <p style="font-size:0.88rem;color:var(--muted);line-height:1.6;margin:0 0 0.9rem">
            Sign in with a <strong>passwordless 6-digit email code</strong> to sync your 1,800-card SM-2 mastery, daily streak, and 14-day heatmap seamlessly across devices. Local offline study always works with zero account required.
          </p>
          <div style="display:flex;gap:0.55rem;flex-wrap:wrap;margin-bottom:0.65rem">
            <input type="email" id="sc-email" class="avy-search" style="flex:1;min-width:220px" placeholder="you@example.com" value="${esc(pendingEmail)}" />
            <button type="button" class="ap-cta-btn" id="sc-send-otp" ${!cfg ? "disabled" : ""}>Send 6-Digit Code</button>
          </div>
          <div id="sc-otp-wrap" class="${otpStep ? "" : "hidden"}" style="display:${otpStep ? "flex" : "none"};gap:0.55rem;flex-wrap:wrap;margin-bottom:0.65rem">
            <input type="text" id="sc-otp-code" class="avy-search" style="flex:1;min-width:180px;letter-spacing:0.2em;font-weight:700" placeholder="Enter 6-digit code" maxlength="8" />
            <button type="button" class="ap-cta-btn" id="sc-verify-otp">Verify &amp; Sync</button>
          </div>
          <div id="sc-msg" style="font-size:0.82rem;color:#6ee7b7;min-height:1.2rem"></div>
          ${setupBlock}
        </div>`;
    }

    // Use existing Suite modal shell cleanly
    const bd = document.getElementById("vs-backdrop");
    const tEl = document.getElementById("vs-modal-title");
    const bEl = document.getElementById("vs-modal-body");
    if (!bd || !tEl || !bEl) return;
    tEl.textContent = "☁ Śāstrasvam Cloud Sync (Cross-Device)";
    bEl.innerHTML = mainHtml;
    bd.classList.remove("hidden");

    const setMsg = (txt, err = false) => {
      const m = document.getElementById("sc-msg");
      if (m) { m.style.color = err ? "#fca5a5" : "#6ee7b7"; m.textContent = txt; }
    };

    const saveBtn = document.getElementById("sc-cfg-save");
    if (saveBtn) {
      saveBtn.onclick = () => {
        const u = document.getElementById("sc-cfg-url").value.trim();
        const k = document.getElementById("sc-cfg-key").value.trim();
        if (!u || !k) { toast("Enter both Supabase URL and Anon Key", "warn"); return; }
        saveConfig(u, k);
        toast("Cloud config saved! You can now sign in with Email OTP.", "ok");
        openCloudModal();
      };
    }
    const copySqlBtn = document.getElementById("sc-copy-sql");
    if (copySqlBtn) {
      copySqlBtn.onclick = () => {
        navigator.clipboard?.writeText(SQL_SCHEMA).then(
          () => toast("Copied SQL table & RLS policy to clipboard!", "ok"),
          () => toast("Could not access clipboard", "warn")
        );
      };
    }

    const sendBtn = document.getElementById("sc-send-otp");
    if (sendBtn) {
      sendBtn.onclick = async () => {
        const em = document.getElementById("sc-email").value.trim();
        sendBtn.disabled = true;
        setMsg("Sending 6-digit login code...");
        try {
          await sendOtp(em);
          const wrap = document.getElementById("sc-otp-wrap");
          if (wrap) { wrap.classList.remove("hidden"); wrap.style.display = "flex"; }
          setMsg(`Code sent to ${em}! Check your inbox and enter the 6-digit code.`);
        } catch (err) {
          setMsg(err.message, true);
        } finally {
          sendBtn.disabled = false;
        }
      };
    }

    const verBtn = document.getElementById("sc-verify-otp");
    if (verBtn) {
      verBtn.onclick = async () => {
        const em = document.getElementById("sc-email").value.trim();
        const cd = document.getElementById("sc-otp-code").value.trim();
        verBtn.disabled = true;
        setMsg("Verifying code & merging progress...");
        try {
          await verifyOtp(em, cd);
          openCloudModal();
        } catch (err) {
          setMsg(err.message, true);
          verBtn.disabled = false;
        }
      };
    }

    const syncBtn = document.getElementById("sc-sync-now");
    if (syncBtn) syncBtn.onclick = async () => { await syncNow(true); openCloudModal(); };

    const outBtn = document.getElementById("sc-signout");
    if (outBtn) {
      outBtn.onclick = () => {
        saveAuth(null);
        toast("Signed out (local progress remains safely stored in browser)", "info");
        openCloudModal();
      };
    }
  }

  function updateTopbarBtn() {
    const topbar = document.querySelector(".topbar");
    if (!topbar) return;
    let btn = document.getElementById("sc-cloud-btn");
    if (!btn) {
      btn = document.createElement("button");
      btn.type = "button";
      btn.id = "sc-cloud-btn";
      btn.className = "sc-cloud-btn";
      const pill = document.getElementById("mastery-summary");
      if (pill && pill.parentNode === topbar) topbar.insertBefore(btn, pill);
      else topbar.appendChild(btn);
      btn.onclick = openCloudModal;
    }
    const auth = getAuth();
    if (syncing) {
      btn.textContent = "☁ Syncing…";
      btn.classList.add("is-signed-in");
    } else if (auth) {
      btn.textContent = "☁ Synced";
      btn.title = `Signed in as ${auth.user.email} — Click to sync or manage Cloud`;
      btn.classList.add("is-signed-in");
    } else {
      btn.textContent = "☁ Sign In";
      btn.title = "Sign in with Email OTP to sync progress across devices";
      btn.classList.remove("is-signed-in");
    }
  }

  window.SastrasvamCloud = {
    openCloudModal,
    syncNow,
    scheduleAutoSync,
    isSignedIn: () => !!getAuth(),
  };

  function init() {
    updateTopbarBtn();
    setTimeout(updateTopbarBtn, 400);
    if (getAuth() && getConfig()) {
      setTimeout(() => syncNow(false), 1200);
    }
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();"""
WORLDCLASS_JS = r"""/* =========================================================================
 * Śāstrasvam — World-Class Polish Engine (Soundscapes, Daily Goal, 14-Day
 * Luminous Heatmap, Golden Lotus Celebrations & `?` Shortcut Overlay)
 * ========================================================================= */
(function () {
  const WC_KEY = "sastrasvam_wc_v1";

  function loadWc() {
    try {
      const raw = JSON.parse(localStorage.getItem(WC_KEY) || "null");
      if (raw && typeof raw === "object") {
        return { soundEnabled: true, dailyGoal: 20, goalCelebratedDate: "", ...raw };
      }
    } catch (_) {}
    return { soundEnabled: true, dailyGoal: 20, goalCelebratedDate: "" };
  }

  let wc = loadWc();

  function saveWc() {
    try { localStorage.setItem(WC_KEY, JSON.stringify(wc)); } catch (_) {}
  }

  /* -------------------- 1. Synthesized Harmonic Sound Effects (Web Audio API) -------------------- */
  let audioCtx = null;

  function getCtx() {
    if (!wc.soundEnabled) return null;
    try {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) return null;
      if (!audioCtx) audioCtx = new Ctx();
      if (audioCtx.state === "suspended") audioCtx.resume().catch(() => {});
      return audioCtx;
    } catch (_) { return null; }
  }

  function playTone(freq, startOffset, dur, gainPeak = 0.06, type = "sine") {
    const ctx = getCtx();
    if (!ctx) return;
    const now = ctx.currentTime + startOffset;
    const osc = ctx.createOscillator();
    const g = ctx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, now);
    g.gain.setValueAtTime(0.0001, now);
    g.gain.exponentialRampToValueAtTime(gainPeak, now + 0.015);
    g.gain.exponentialRampToValueAtTime(0.0001, now + dur);
    osc.connect(g);
    g.connect(ctx.destination);
    osc.start(now);
    osc.stop(now + dur + 0.02);
  }

  const sfx = {
    flip() { playTone(520, 0, 0.07, 0.025, "triangle"); },
    good() { playTone(523.25, 0, 0.14, 0.045, "sine"); playTone(659.25, 0.06, 0.18, 0.045, "sine"); },
    mastered() {
      playTone(523.25, 0, 0.16, 0.05, "sine");
      playTone(659.25, 0.07, 0.18, 0.05, "sine");
      playTone(783.99, 0.14, 0.24, 0.055, "sine");
      playTone(1046.5, 0.21, 0.35, 0.045, "sine");
    },
    miss() { playTone(240, 0, 0.16, 0.04, "triangle"); playTone(196, 0.09, 0.2, 0.035, "triangle"); },
    celebrate() {
      [523.25, 659.25, 783.99, 1046.5, 1318.5].forEach((f, i) => playTone(f, i * 0.08, 0.34, 0.05, "sine"));
    },
  };

  /* -------------------- 2. Golden Lotus Confetti Celebration -------------------- */
  function celebrateLotus(message = "") {
    if (wc.soundEnabled) sfx.celebrate();
    if (message && window.SastrasvamToast) window.SastrasvamToast(message, "ok");
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

    const wrap = document.createElement("div");
    wrap.className = "wc-confetti-layer";
    const colors = ["#f6d38b", "#e0a952", "#6ee7b7", "#93c5fd", "#fde68a"];
    for (let i = 0; i < 34; i++) {
      const p = document.createElement("span");
      p.className = "wc-petal";
      p.style.left = `${10 + Math.random() * 80}%`;
      p.style.background = colors[i % colors.length];
      p.style.animationDelay = `${(Math.random() * 0.45).toFixed(2)}s`;
      p.style.animationDuration = `${(1.2 + Math.random() * 0.9).toFixed(2)}s`;
      p.style.setProperty("--drift", `${Math.round((Math.random() - 0.5) * 160)}px`);
      wrap.appendChild(p);
    }
    document.body.appendChild(wrap);
    setTimeout(() => wrap.remove(), 2500);
  }

  /* -------------------- 3. 14-Day Luminous Study Heatmap & Daily Goal -------------------- */
  function dateKeyOffset(offsetDays) {
    const d = new Date();
    d.setHours(12, 0, 0, 0);
    d.setDate(d.getDate() + offsetDays);
    return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  }

  function getTodayStats() {
    const st = window.SastrasvamAP?.getState?.();
    const t = dateKeyOffset(0);
    const todayTotal = st?.discipline?.dailyLog?.[t] || 0;
    const goal = wc.dailyGoal || 20;
    return { todayTotal, goal, pct: Math.min(100, Math.round((todayTotal / goal) * 100)), reached: todayTotal >= goal };
  }

  function buildHeatmapHtml() {
    const st = window.SastrasvamAP?.getState?.();
    const log = st?.discipline?.dailyLog || {};
    const cells = [];
    let total14 = 0;
    let activeDays = 0;
    for (let i = -13; i <= 0; i++) {
      const k = dateKeyOffset(i);
      const cnt = log[k] || 0;
      total14 += cnt;
      if (cnt > 0) activeDays++;
      const lvl = cnt === 0 ? 0 : cnt < 8 ? 1 : cnt < 20 ? 2 : cnt < 40 ? 3 : 4;
      const dayLbl = k.slice(5);
      cells.push(`<div class="wc-hm-cell lvl-${lvl}" title="${k}: ${cnt} review${cnt === 1 ? "" : "s"}"><span>${dayLbl.slice(3)}</span></div>`);
    }
    const ts = getTodayStats();
    return `
      <div class="wc-heat-box">
        <div class="wc-heat-head">
          <div>
            <strong>14-Day Study Rhythm</strong>
            <span style="color:var(--muted);font-size:0.78rem;margin-left:0.5rem">${total14} reviews · ${activeDays}/14 active days</span>
          </div>
          <div style="font-size:0.78rem;color:${ts.reached ? "#6ee7b7" : "var(--accent)"};font-weight:700">
            🎯 Today: ${ts.todayTotal} / ${ts.goal} ${ts.reached ? "✓ Goal Complete!" : ""}
          </div>
        </div>
        <div class="wc-hm-grid">${cells.join("")}</div>
      </div>`;
  }

  function checkDailyGoalCelebration() {
    const t = dateKeyOffset(0);
    const ts = getTodayStats();
    if (ts.reached && wc.goalCelebratedDate !== t) {
      wc.goalCelebratedDate = t;
      saveWc();
      celebrateLotus(`🪷 Daily Study Goal Reached (${ts.todayTotal}/${ts.goal} reviews today)!`);
    }
  }

  /* -------------------- 4. Keyboard Shortcut & Mastery Rule Cheat-Sheet (`?`) -------------------- */
  function openShortcutOverlay() {
    const bd = document.getElementById("vs-backdrop");
    const tEl = document.getElementById("vs-modal-title");
    const bEl = document.getElementById("vs-modal-body");
    if (!bd || !tEl || !bEl) return;
    tEl.textContent = "⌨ Keyboard Shortcuts & Mastery Criteria";
    bEl.innerHTML = `
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:0.75rem;margin-bottom:1rem">
        <div style="background:var(--surface-2);border:1px solid var(--border);border-radius:12px;padding:0.9rem">
          <div style="font-size:0.76rem;font-weight:700;color:var(--accent);text-transform:uppercase;margin-bottom:0.5rem">Flashcard Controls</div>
          <div class="wc-sc-row"><kbd>Space</kbd><span>Flip / reveal card</span></div>
          <div class="wc-sc-row"><kbd>1</kbd><span>Again (0/2 · 2× Recovery)</span></div>
          <div class="wc-sc-row"><kbd>2</kbd><span>Hard (0/2 · 2× Recovery)</span></div>
          <div class="wc-sc-row"><kbd>3</kbd><span>Good (1/2 → 2/2 Mastered)</span></div>
          <div class="wc-sc-row"><kbd>4</kbd><span>Easy (1× Instant Mastery)</span></div>
          <div class="wc-sc-row"><kbd>←</kbd> / <kbd>→</kbd><span>Previous / Next card</span></div>
        </div>
        <div style="background:var(--surface-2);border:1px solid var(--border);border-radius:12px;padding:0.9rem">
          <div style="font-size:0.76rem;font-weight:700;color:var(--accent);text-transform:uppercase;margin-bottom:0.5rem">Navigation &amp; Audio</div>
          <div class="wc-sc-row"><kbd>Ctrl+K</kbd><span>Global Search (1,800+ entries)</span></div>
          <div class="wc-sc-row"><kbd>S</kbd><span>Pronounce Sanskrit word</span></div>
          <div class="wc-sc-row"><kbd>T</kbd><span>Midnight Gold / Warm Ivory</span></div>
          <div class="wc-sc-row"><kbd>?</kbd><span>Open this guide</span></div>
          <div class="wc-sc-row"><kbd>Esc</kbd><span>Pause / close modal</span></div>
        </div>
      </div>
      <div style="background:rgba(224,169,82,0.08);border:1px solid rgba(224,169,82,0.3);border-radius:12px;padding:0.85rem 1rem;font-size:0.84rem;line-height:1.6;color:var(--text)">
        <strong style="color:var(--accent)">Unified Card Mastery Criteria (All 6 Modules):</strong><br>
        • A card becomes <strong>✓ Mastered</strong> after <strong>1× Easy</strong> or <strong>2× Good</strong>.<br>
        • Rating <strong>Again</strong> or <strong>Hard</strong> resets mastery to <strong>0/2</strong> and queues 2× Recovery + Day+1 Error Log.<br>
        • <strong>Already-mastered cards</strong> rated Good/Easy update SM-2 intervals quietly and are <strong>never counted</strong> toward the 15-question Checkpoint Exam.<br>
        • Every active exam auto-saves after every tap and resumes right where you left off.
      </div>
      <div style="margin-top:0.95rem">${buildHeatmapHtml()}</div>`;
    bd.classList.remove("hidden");
  }

  /* -------------------- 5. Utility Bar Quick Sound Toggle + `?` Key Wiring -------------------- */
  function syncSoundButton() {
    const grp = document.querySelector(".vs-utility-bar .vs-util-group:last-child");
    if (!grp) return;
    let btn = document.getElementById("wc-btn-sfx");
    if (!btn) {
      btn = document.createElement("button");
      btn.type = "button";
      btn.id = "wc-btn-sfx";
      btn.className = "vs-btn";
      const setBtn = document.getElementById("vs-btn-settings");
      if (setBtn && setBtn.parentNode === grp) grp.insertBefore(btn, setBtn);
      else grp.appendChild(btn);
      btn.onclick = () => {
        wc.soundEnabled = !wc.soundEnabled;
        saveWc();
        syncSoundButton();
        if (wc.soundEnabled) sfx.good();
      };
    }
    btn.textContent = wc.soundEnabled ? "🔔 SFX" : "🔕 SFX";
    btn.title = wc.soundEnabled ? "Sound effects ON (click to mute)" : "Sound effects muted (click to enable)";
  }

  function injectHomeHeatmap() {
    const strip = document.querySelector("#section-home .hm-stats-strip");
    if (!strip || document.getElementById("wc-home-heat")) return;
    const el = document.createElement("section");
    el.id = "wc-home-heat";
    el.innerHTML = buildHeatmapHtml();
    strip.insertAdjacentElement("afterend", el);
  }

  window.SastrasvamWC = {
    sfx,
    celebrateLotus,
    buildHeatmapHtml,
    getTodayStats,
    checkDailyGoalCelebration,
    openShortcutOverlay,
    getPrefs: () => wc,
    setDailyGoal(n) { wc.dailyGoal = Number(n) || 20; saveWc(); window.SastrasvamAP?.renderHud?.(); window.SastrasvamHome?.syncHomeIfVisible?.(); },
    setSoundEnabled(flag) { wc.soundEnabled = !!flag; saveWc(); syncSoundButton(); },
  };

  function init() {
    syncSoundButton();
    setTimeout(syncSoundButton, 500);
    setTimeout(injectHomeHeatmap, 450);

    // Observe homepage re-renders to attach 14-day heatmap cleanly
    const homeSec = document.getElementById("section-home");
    if (homeSec) {
      const obs = new MutationObserver(() => injectHomeHeatmap());
      obs.observe(homeSec, { childList: true });
    }

    // Play subtle flip sound on flashcard click
    document.addEventListener("click", (e) => {
      if (e.target.closest("#flashcard, #avy-card, .gd-flashcard, #hm-demo-card")) {
        if (!e.target.closest("button")) sfx.flip();
      }
    });

    // Global `?` shortcut for Cheat-Sheet
    document.addEventListener("keydown", (e) => {
      if (e.key !== "?" || e.ctrlKey || e.metaKey || e.altKey) return;
      if (document.activeElement && ["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName)) return;
      e.preventDefault();
      openShortcutOverlay();
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();"""
WORLDCLASS_CSS = r"""/* ==================== World-Class Polish (Cloud Sync, Heatmap, Lotus Confetti) ==================== */
.sc-cloud-btn {
  background: rgba(224, 169, 82, 0.12);
  color: var(--accent, #e0a952);
  border: 1px solid rgba(224, 169, 82, 0.36);
  border-radius: 999px;
  padding: 0.36rem 0.78rem;
  font-size: 0.78rem;
  font-weight: 700;
  cursor: pointer;
  white-space: nowrap;
  transition: background 0.16s, border-color 0.16s, transform 0.14s;
}
.sc-cloud-btn:hover {
  background: rgba(224, 169, 82, 0.22);
  border-color: var(--accent, #e0a952);
  transform: translateY(-1px);
}
.sc-cloud-btn.is-signed-in {
  background: rgba(16, 185, 129, 0.14);
  color: #6ee7b7;
  border-color: rgba(16, 185, 129, 0.42);
}

.wc-heat-box {
  background: var(--surface, #15171c);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 14px;
  padding: 0.95rem 1.1rem;
}
.wc-heat-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-bottom: 0.7rem;
  font-size: 0.86rem;
}
.wc-hm-grid {
  display: grid;
  grid-template-columns: repeat(14, minmax(0, 1fr));
  gap: 0.35rem;
}
.wc-hm-cell {
  aspect-ratio: 1 / 1;
  min-height: 26px;
  border-radius: 7px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.68rem;
  font-weight: 600;
  color: var(--muted, #8b92a1);
  border: 1px solid var(--border, #262933);
  background: var(--surface-2, #1b1e25);
}
.wc-hm-cell.lvl-1 { background: rgba(224, 169, 82, 0.22); border-color: rgba(224, 169, 82, 0.4); color: var(--text, #f2efe9); }
.wc-hm-cell.lvl-2 { background: rgba(224, 169, 82, 0.44); border-color: rgba(224, 169, 82, 0.65); color: #16130e; }
.wc-hm-cell.lvl-3 { background: rgba(224, 169, 82, 0.72); border-color: #e0a952; color: #14120e; }
.wc-hm-cell.lvl-4 { background: linear-gradient(135deg, #f6d38b, #d8962e); border-color: #f6d38b; color: #14120e; font-weight: 700; }

.wc-sc-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.6rem;
  padding: 0.3rem 0;
  font-size: 0.82rem;
  color: var(--muted, #a7adb8);
  border-bottom: 1px dashed rgba(255,255,255,0.06);
}
.wc-sc-row:last-child { border-bottom: none; }
.wc-sc-row kbd {
  background: var(--surface, #13151a);
  border: 1px solid rgba(224, 169, 82, 0.38);
  border-radius: 6px;
  padding: 0.14rem 0.48rem;
  font-family: ui-monospace, monospace;
  font-size: 0.75rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
}

.wc-confetti-layer {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 99999;
  overflow: hidden;
}
.wc-petal {
  position: absolute;
  top: -14px;
  width: 10px;
  height: 14px;
  border-radius: 60% 0 60% 0;
  opacity: 0.92;
  animation: wcFall 1.6s ease-out forwards;
}
@keyframes wcFall {
  0% { transform: translate3d(0, 0, 0) rotate(0deg); opacity: 0.95; }
  100% { transform: translate3d(var(--drift, 40px), 88vh, 0) rotate(520deg); opacity: 0; }
}

@media (max-width: 640px) {
  .wc-hm-grid { grid-template-columns: repeat(7, minmax(0, 1fr)); }
}"""
EXTRA_RC = json.loads(r"""[
  {
    "id": "rc_06",
    "level": "Madhyama · Taittirīya Upaniṣad 2.1.1",
    "title": "Brahmavallī — The Definition of Infinite Brahman",
    "verse_dev": "सत्यं ज्ञानमनन्तं ब्रह्म । यो वेद निहितं गुहायां परमे व्योमन् । सोऽश्नुते सर्वान् कामान् सह ब्रह्मणा विपश्चिता ।",
    "verse_iast": "satyaṁ jñānamanantaṁ brahma | yo veda nihitaṁ guhāyāṁ parame vyoman | so'śnute sarvān kāmān saha brahmaṇā vipaścitā |",
    "source": "Śruti · Taittirīya Upaniṣad 2.1.1",
    "translation": "Brahman is Truth, Consciousness, and Infinite. One who realizes It enshrined in the cave of the heart, in the supreme ether, attains all noble aspirations in union with the omniscient Brahman.",
    "words": [
      {
        "w": "सत्यम्",
        "iast": "satyam",
        "root": "अस + शतृ + यत्",
        "type": "Neuter Nom. Sg.",
        "gloss": "unchanging Reality, Truth"
      },
      {
        "w": "ज्ञानम्",
        "iast": "jñānam",
        "root": "ज्ञा (9P) + ल्युट्",
        "type": "Kṛdanta Neuter Noun",
        "gloss": "pure Awareness, Consciousness"
      },
      {
        "w": "अनन्तम्",
        "iast": "anantam",
        "root": "नञ् + अन्त",
        "type": "Bahuvrīhi / Nañ-Tatpuruṣa",
        "gloss": "boundless, infinite"
      },
      {
        "w": "वेद",
        "iast": "veda",
        "root": "विद (2P) · 3.4.83",
        "type": "Present-sense Perfect 3sg",
        "gloss": "realizes, directly knows"
      },
      {
        "w": "निहितम्",
        "iast": "nihitam",
        "root": "नि + डुधाञ् (3U) + क्त",
        "type": "Past Participle (7.4.42)",
        "gloss": "enshrined, placed deeply"
      },
      {
        "w": "अश्नुते",
        "iast": "aśnute",
        "root": "अशू (5A)",
        "type": "Laṭ 3sg Ātmanepada",
        "gloss": "attains, pervades, enjoys"
      }
    ],
    "questions": [
      {
        "q": "Which Pāṇinian Kṛt suffix forms ज्ञानम् from the root ज्ञा?",
        "opts": [
          "क्तिन् (ktin)",
          "ल्युट् (lyuṭ → -अनम्)",
          "तृच् (tṛc)",
          "क्त (kta)"
        ],
        "ans": 1,
        "exp": "ज्ञा + ल्युट् (यु→अन, Pāṇini 3.3.115 & 7.1.1) yields neuter action noun ज्ञानम्."
      },
      {
        "q": "Why does नि + धा + क्त become निहितम् instead of *निधातम्?",
        "opts": [
          "By Pāṇini 7.4.42 (दधातेर्हिः)",
          "By Samprasāraṇa (6.1.15)",
          "By Ādi-Vṛddhi (7.2.117)",
          "By Upasarga deletion"
        ],
        "ans": 0,
        "exp": "Pāṇini 7.4.42 (दधातेर्हिः) substitutes हि for धा before क्त/क्त्वा → हितः, निहितम्, विहितम्."
      }
    ]
  },
  {
    "id": "rc_07",
    "level": "Praveśa · Bṛhadāraṇyaka Upaniṣad 1.3.28",
    "title": "Pavamāna Mantra — Prayer From Darkness to Light",
    "verse_dev": "असतो मा सद्गमय । तमसो मा ज्योतिर्गमय । मृत्योर्मामृतं गमय ।",
    "verse_iast": "asato mā sadgamaya | tamaso mā jyotirgamaya | mṛtyormāmṛtaṁ gamaya |",
    "source": "Śruti · Bṛhadāraṇyaka Upaniṣad 1.3.28",
    "translation": "Lead me from the unreal to the Real; lead me from darkness to Light; lead me from mortality to Immortality.",
    "words": [
      {
        "w": "असतः",
        "iast": "asataḥ",
        "root": "असत् (Consonant Stem)",
        "type": "Ablative Sg. (5th)",
        "gloss": "from the impermanent / unreal"
      },
      {
        "w": "मा",
        "iast": "mā",
        "root": "अस्मद् (Enclitic)",
        "type": "Accusative Sg. (2nd)",
        "gloss": "me (short enclitic of माम्)"
      },
      {
        "w": "गमय",
        "iast": "gamaya",
        "root": "गमॢ (1P) + णिच् + लोट्",
        "type": "Causative Imperative 2sg",
        "gloss": "cause to go, lead!"
      },
      {
        "w": "तमसः",
        "iast": "tamasaḥ",
        "root": "तमस् (s-stem Neut.)",
        "type": "Ablative Sg. (5th)",
        "gloss": "from darkness / ignorance"
      },
      {
        "w": "ज्योतिः",
        "iast": "jyotiḥ",
        "root": "ज्योतिस् (is-stem Neut.)",
        "type": "Accusative Sg. (2nd)",
        "gloss": "unto radiant Light"
      },
      {
        "w": "अमृतम्",
        "iast": "amṛtam",
        "root": "नञ् + मृङ् + क्त",
        "type": "Neuter Acc. Sg.",
        "gloss": "Immortality, nectar"
      }
    ],
    "questions": [
      {
        "q": "What grammatical formation is गमय ('lead!')?",
        "opts": [
          "Simple Laṭ of गम्",
          "Causative (णिजन्त) Loṭ 2nd Sg. of गम्",
          "Passive (कर्मणि) of गम्",
          "Desiderative (सन्नन्त) of गम्"
        ],
        "ans": 1,
        "exp": "गमॢ + णिच् (Pāṇini 3.1.26 हेतुमति च) gives causative गमयति; 2sg Loṭ is गमय ('lead!')."
      },
      {
        "q": "Which Vibhakti is shared by असतः, तमसः, and मृत्योः?",
        "opts": [
          "Nominative (1st)",
          "Dative (4th)",
          "Ablative (5th — separation/origin)",
          "Locative (7th)"
        ],
        "ans": 2,
        "exp": "All three are Ablative singular (पञ्चमी विभक्तिः — 'from X' toward Y)."
      }
    ]
  },
  {
    "id": "rc_08",
    "level": "Pravīṇa · Śvetāśvatara Upaniṣad 6.23",
    "title": "Parā Bhakti — Devotion to the Supreme and Guru",
    "verse_dev": "यस्य देवे परा भक्तिर्यथा देवे तथा गुरौ । तस्यैते कथिता ह्यर्थाः प्रकाशन्ते महात्मनः ॥",
    "verse_iast": "yasya deve parā bhaktiryathā deve tathā gurau | tasyaite kathitā hyarthāḥ prakāśante mahātmanaḥ ||",
    "source": "Śruti · Śvetāśvatara Upaniṣad 6.23",
    "translation": "Unto that noble soul who holds supreme devotion to the Lord, and equally to the Guru as to the Lord, all these sacred truths shine forth spontaneously.",
    "words": [
      {
        "w": "यस्य",
        "iast": "yasya",
        "root": "यद् (Relative Pronoun)",
        "type": "Genitive Sg. Masc.",
        "gloss": "of whom / whose"
      },
      {
        "w": "भक्तिः",
        "iast": "bhaktiḥ",
        "root": "भज (1U) + क्तिन्",
        "type": "Fem. Kṛdanta Nom. Sg.",
        "gloss": "devotion, loving participation"
      },
      {
        "w": "यथा... तथा",
        "iast": "yathā... tathā",
        "root": "यद्/तद् + थाल् (5.3.23)",
        "type": "Correlative Taddhita Avyayas",
        "gloss": "just as... so too"
      },
      {
        "w": "गुरौ",
        "iast": "gurau",
        "root": "गुरु (u-Masc.)",
        "type": "Locative Sg. (7th)",
        "gloss": "toward / in the Guru"
      },
      {
        "w": "कथिताः",
        "iast": "kathitāḥ",
        "root": "कथ (10P) + क्त",
        "type": "Past Passive Participle Pl.",
        "gloss": "taught, declared"
      },
      {
        "w": "प्रकाशन्ते",
        "iast": "prakāśante",
        "root": "प्र + काशृ (1A)",
        "type": "Laṭ 3pl Ātmanepada",
        "gloss": "shine forth, become illuminated"
      }
    ],
    "questions": [
      {
        "q": "Which Taddhita suffix forms the correlative Avyayas यथा and तथा?",
        "opts": [
          "तसिल् (5.3.7)",
          "त्रल् (5.3.10)",
          "थाल् (5.3.23)",
          "दा (5.3.15)"
        ],
        "ans": 2,
        "exp": "Pāṇini 5.3.23 (प्रकारवचने थाल्) forms manner avyayas यथा ('just as') and तथा ('so too')."
      },
      {
        "q": "What Vibhakti and stem-type is गुरौ?",
        "opts": [
          "u-stem Masc. Locative Sg. (सप्तमी)",
          "a-stem Masc. Nominative Dual",
          "i-stem Fem. Genitive Sg.",
          "Consonant stem Accusative Pl."
        ],
        "ans": 0,
        "exp": "गुरु (उकारान्त पुंल्लिङ्ग) forms Locative Singular गुरौ (like हरौ from हरि)."
      }
    ]
  }
]""")


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "anti_procrastination.js").exists() and (c / "vakyatra_suite.js").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\upgrade_world_class_sastrasvam.py")


def patch_app_js(root: Path) -> None:
    p = root / "app.js"
    js = read_norm(p)

    # 1. Prevent legacy rateCard() from bypassing SastrasvamAP mastery criteria!
    old_rate = """function rateCard(status) {
  if (!filteredDhatus.length) return;
  const d = filteredDhatus[currentIndex];
  mastery[d.id] = status;"""
    new_rate = """function rateCard(status) {
  if (window.SastrasvamAP && typeof window.SastrasvamAP.gradeCard === "function") return;
  if (!filteredDhatus.length) return;
  const d = filteredDhatus[currentIndex];
  mastery[d.id] = status;"""
    if old_rate in js:
        js = js.replace(old_rate, new_rate, 1)

    # 2. Prevent legacy 1/2 keydown handler from firing when SastrasvamAP is active
    old_keys = """    if (e.key === "1") rateCard("learning");
    if (e.key === "2") rateCard("mastered");"""
    new_keys = """    if (!window.SastrasvamAP) {
      if (e.key === "1") rateCard("learning");
      if (e.key === "2") rateCard("mastered");
    }"""
    if old_keys in js and "if (!window.SastrasvamAP)" not in js:
        js = js.replace(old_keys, new_keys, 1)

    # 3. Make Dhātu Browse items read live SM-2 mastery status instead of stale localStorage snapshot
    old_browse_st = 'const state = mastery[d.id] || "new";'
    new_browse_st = """const apRec = window.SastrasvamAP?.getState?.()?.decks?.dhatu?.srs?.[d.id];
    const state = window.SastrasvamAP
      ? (window.SastrasvamAP.isCardMastered(apRec) ? "mastered" : (window.SastrasvamAP.getGoodStreak(apRec) === 1 ? "good1" : (apRec ? "learning" : "new")))
      : (mastery[d.id] || "new");"""
    if old_browse_st in js and "window.SastrasvamAP.getGoodStreak(apRec)" not in js:
        js = js.replace(old_browse_st, new_browse_st)

    p.write_text(js, encoding="utf-8")
    print("app.js: neutralized legacy 1-click mastery bypass & synced Browse badges with SM-2")


def patch_avyaya_js(root: Path) -> None:
    p = root / "avyaya.js"
    if not p.exists():
        return
    js = read_norm(p)

    # 1. Disable legacy avy-btn-master toggle when SastrasvamAP is active
    old_click = """    $("avy-btn-master").addEventListener("click", () => {
      if (!filtered.length) return;"""
    new_click = """    $("avy-btn-master").addEventListener("click", () => {
      if (window.SastrasvamAP) return;
      if (!filtered.length) return;"""
    if old_click in js:
        js = js.replace(old_click, new_click, 1)

    # 2. Live SM-2 status on Avyaya Browse cards
    old_b_cls = 'card.className = "avy-browse-item" + (masteredSet.has(item.id) ? " mastered" : "");'
    new_b_cls = 'const _apM = window.SastrasvamAP ? window.SastrasvamAP.isCardMastered(window.SastrasvamAP.getState()?.decks?.avyaya?.srs?.[item.id]) : masteredSet.has(item.id); card.className = "avy-browse-item" + (_apM ? " mastered" : "");'
    if old_b_cls in js:
        js = js.replace(old_b_cls, new_b_cls, 1)

    p.write_text(js, encoding="utf-8")
    print("avyaya.js: neutralized legacy toggle bypass & synced Browse cards with live SM-2 mastery")


def patch_anti_procrastination(root: Path) -> None:
    p = root / "anti_procrastination.js"
    js = read_norm(p)

    # 1. Sanitize state & migrate legacy native mastered IDs once into SM-2 on loadState()
    sanitize_fn = """  function sanitizeAllDecks(st) {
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
      // Deduplicate checkpointCards and strip any already-mastered cards unless checkpoint is already triggered
      const seen = new Set();
      const cleaned = [];
      for (const cid of ds.checkpointCards) {
        if (!cid || seen.has(cid)) continue;
        seen.add(cid);
        if (!ds.pendingCheckpoint && ds.srs[cid] && isCardMastered(ds.srs[cid])) continue;
        cleaned.push(cid);
      }
      ds.checkpointCards = cleaned;
      if (!ds.pendingCheckpoint) {
        ds.checkpointCount = cleaned.length;
      }
    }
    return st;
  }

  let state = sanitizeAllDecks(loadState());"""

    if "function sanitizeAllDecks(" not in js:
        assert "  let state = loadState();" in js, "Missing `let state = loadState();` in anti_procrastination.js"
        # Ensure isCardMastered is hoisted cleanly (function declarations are hoisted in JS!)
        js = js.replace("  let state = loadState();", sanitize_fn, 1)

    # 2. Tighten gradeCard(): remove from checkpointCards if missed mid-cycle + trigger SFX, Daily Goal celebration & Cloud auto-sync!
    old_miss_branch = """    if (grade === "again" || grade === "hard") {
      enqueueRecovery(deck, cardId, `flashcard_${grade}`);
      logError(deck, cardId, `flashcard_${grade}`, grade === "again" ? "blackout" : "hesitation", null);
    } else if (!wasAlreadyMastered) {
      // Only NEW / UNMASTERED cards count toward the 10-card Checkpoint (15-Q quiz)
      if (!ds.checkpointCards.includes(cardId)) {
        ds.checkpointCards.push(cardId);
        ds.checkpointCount += 1;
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
    }"""

    new_miss_branch = """    if (grade === "again" || grade === "hard") {
      // If card was counted earlier in this same uncompleted cycle, remove it so checkpointCount stays exact
      const cpIdx = ds.checkpointCards.indexOf(cardId);
      if (cpIdx >= 0 && !ds.pendingCheckpoint) {
        ds.checkpointCards.splice(cpIdx, 1);
        ds.checkpointCount = ds.checkpointCards.length;
      }
      enqueueRecovery(deck, cardId, `flashcard_${grade}`);
      logError(deck, cardId, `flashcard_${grade}`, grade === "again" ? "blackout" : "hesitation", null);
      window.SastrasvamWC?.sfx?.miss?.();
    } else if (!wasAlreadyMastered) {
      // Only NEW / UNMASTERED cards count toward the 10-card Checkpoint (15-Q quiz)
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
      if (isCardMastered(ds.srs[cardId])) window.SastrasvamWC?.sfx?.mastered?.();
      else window.SastrasvamWC?.sfx?.good?.();
    } else {
      // Reviewing already-mastered card: gentle chime, never counted toward checkpoint
      window.SastrasvamWC?.sfx?.good?.();
    }"""

    if "if (cpIdx >= 0 && !ds.pendingCheckpoint)" not in js and old_miss_branch in js:
        js = js.replace(old_miss_branch, new_miss_branch, 1)

    # 3. Trigger daily goal check & cloud auto-sync inside saveState()
    old_save = '    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));\n  }'
    new_save = '    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));\n    window.SastrasvamWC?.checkDailyGoalCelebration?.();\n    window.SastrasvamCloud?.scheduleAutoSync?.();\n  }'
    if "window.SastrasvamCloud?.scheduleAutoSync?.();" not in js and old_save in js:
        js = js.replace(old_save, new_save, 1)

    # 4. Trigger lotus celebration on Checkpoint / Milestone exam pass!
    old_pass = '      renderSessionComplete(\n        s.kind === "milestone" ? `${s.milestone.pct}% Milestone Cleared!` : "10-Card Checkpoint Passed!",'
    new_pass = '      window.SastrasvamWC?.celebrateLotus?.();\n      renderSessionComplete(\n        s.kind === "milestone" ? `${s.milestone.pct}% Milestone Cleared!` : "10-Card Checkpoint Passed!",'
    if "window.SastrasvamWC?.celebrateLotus?.();" not in js and old_pass in js:
        js = js.replace(old_pass, new_pass, 1)

    # 5. Add Daily Goal pill inside Anti-Procrastination HUD
    old_streak_pill = '<button type="button" class="ap-pill alert-ok" id="ap-pill-streak">🔥 ${state.discipline.streak}d</button>'
    new_streak_pill = (
        '<button type="button" class="ap-pill ${window.SastrasvamWC?.getTodayStats?.().reached ? "alert-ok" : "alert-info"}" id="ap-pill-goal" title="Daily study goal — click to view 14-day heatmap">'
        '🎯 ${window.SastrasvamWC?.getTodayStats?.().todayTotal || 0}/${window.SastrasvamWC?.getTodayStats?.().goal || 20}</button>\n'
        '            <button type="button" class="ap-pill alert-ok" id="ap-pill-streak">🔥 ${state.discipline.streak}d</button>'
    )
    if 'id="ap-pill-goal"' not in js and old_streak_pill in js:
        js = js.replace(old_streak_pill, new_streak_pill, 1)

    old_hud_click = '    document.getElementById("ap-pill-streak").onclick = () => openErrorInspector(deck, "analytics");'
    new_hud_click = (
        '    const goalPill = document.getElementById("ap-pill-goal");\n'
        '    if (goalPill) goalPill.onclick = () => openErrorInspector(deck, "analytics");\n'
        '    document.getElementById("ap-pill-streak").onclick = () => openErrorInspector(deck, "analytics");'
    )
    if "const goalPill =" not in js and old_hud_click in js:
        js = js.replace(old_hud_click, new_hud_click, 1)

    # 6. Add 14-Day Heatmap inside Error Inspector Analytics tab
    old_kpi_end = '        <div style="margin-bottom:1.1rem">\n          <div style="font-size:0.82rem;font-weight:700;color:var(--accent);margin-bottom:0.45rem">EXCLUSIVE MILESTONE GATES'
    new_kpi_end = '        <div style="margin-bottom:1.1rem">${window.SastrasvamWC ? window.SastrasvamWC.buildHeatmapHtml() : ""}</div>\n' + old_kpi_end
    if "buildHeatmapHtml()" not in js and old_kpi_end in js:
        js = js.replace(old_kpi_end, new_kpi_end, 1)

    # 7. Expose reloadFromStorage() + add cross-tab storage sync listener!
    reload_fn = """  function reloadFromStorage() {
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

  window.SastrasvamAP = {"""
    if "function reloadFromStorage()" not in js:
        assert "  window.SastrasvamAP = {" in js
        js = js.replace("  window.SastrasvamAP = {", reload_fn, 1)
        js = js.replace(
            "    getLastGradeMeta: () => lastGradeMeta,",
            "    getLastGradeMeta: () => lastGradeMeta,\n    reloadFromStorage,",
            1,
        )

    p.write_text(js, encoding="utf-8")
    print("anti_procrastination.js: hardened mastery single-source-of-truth, checkpoint sanitizer, cross-tab sync, SFX, Daily Goal pill & 14-day heatmap")


def patch_vakyatra_suite(root: Path) -> None:
    p = root / "vakyatra_suite.js"
    js = read_norm(p)

    # 1. Expand RC_PASSAGES from 5 -> 8 iconic Śāstra passages
    if '"id": "rc_06"' not in js:
        anchor_rc = '        "exp": "ज्ञा + सन् (desiderative \'desire to know\') + अ + टाप् → जिज्ञासा."\n      }\n    ]\n  }\n];'
        assert anchor_rc in js, "Could not locate end of RC_PASSAGES in vakyatra_suite.js"
        extra_str = ",\n".join(json.dumps(x, ensure_ascii=False, indent=2) for x in EXTRA_RC)
        replacement_rc = '        "exp": "ज्ञा + सन् (desiderative \'desire to know\') + अ + टाप् → जिज्ञासा."\n      }\n    ]\n  },\n' + extra_str + "\n];"
        js = js.replace(anchor_rc, replacement_rc, 1)

    # 2. Clean Sanskrit TTS normalization (strip Pāṇinian [it] markers & parenthetical glosses cleanly)
    old_clean = 'const clean = text.replace(/<[^>]+>/g, "").replace(/\\([^)]*\\)/g, "").trim();'
    new_clean = 'const clean = text.replace(/<[^>]+>/g, "").replace(/\\[[^\\]]*\\]/g, "").replace(/\\([^)]*\\)/g, "").replace(/\\s*\\/\\s*.*/, "").trim();'
    if old_clean in js:
        js = js.replace(old_clean, new_clean, 1)

    # 3. Upgrade buildQuickQ to also support Tiṅ/Sup/Kṛt/Taddhita cards, & upgrade Placement + Grand Mastery Exam to cover ALL 6 decks!
    grammar_q_helper = """    if (kind === "grammar_card") {
      const dists = shuffle(pool.filter((x) => x.id !== item.id && x.artha_en !== item.artha_en)).slice(0, 3);
      return {
        prompt: `<span class="sa">${escapeHtml(item.head)}</span>`,
        sub: `${escapeHtml(item.iast || "")} · ${escapeHtml(item.category || "")}`,
        opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(c.artha_en.slice(0, 95))}` })),
        exp: `<span class="sa">${escapeHtml(item.head)}</span>: ${escapeHtml(item.artha_en)} (${escapeHtml(item.panini_note || "")})`
      };
    }
    if (kind === "dhatu_m") {"""
    if 'if (kind === "grammar_card")' not in js:
        js = js.replace('    if (kind === "dhatu_m") {', grammar_q_helper, 1)

    # Include Tiṅ/Sup/Kṛt/Taddhita in Grand Mastery Exam (60 Qs · All 6 Limbs!)
    old_grand_qs = """    // 10 Śāstra Context Cloze
    dhQuoted.slice(0, 6).forEach((c) => qs.push({ tier: 5, tierName: "Śāstra Comprehension", ...buildQuickQ("cloze", c, datasets.dhatu) }));
    avyQuoted.slice(0, 4).forEach((c) => qs.push({ tier: 5, tierName: "Śāstra Comprehension", ...buildQuickQ("cloze", c, datasets.avyaya) }));"""

    new_grand_qs = """    // 10 Grammar Limbs (Tiṅ, Sup, Kṛt, Taddhita)
    const gMod = window.SastrasvamGrammarDecks?.getData?.() || (window.SastrasvamCache ? await window.SastrasvamCache.getGrammar() : null);
    if (gMod) {
      const gSpecs = [["tin", "Tiṅ Conjugation", 3], ["sup", "Sup Declension", 3], ["krt", "Kṛt & Upasargas", 2], ["taddhita", "Taddhita", 2]];
      for (const [gk, glbl, cnt] of gSpecs) {
        const gPool = gMod[gk]?.cards || [];
        shuffle(gPool).slice(0, cnt).forEach((c) => qs.push({ tier: 5, tierName: glbl, ...buildQuickQ("grammar_card", c, gPool) }));
      }
    }
    // 10 Śāstra Context Cloze
    dhQuoted.slice(0, 6).forEach((c) => qs.push({ tier: 6, tierName: "Śāstra Comprehension", ...buildQuickQ("cloze", c, datasets.dhatu) }));
    avyQuoted.slice(0, 4).forEach((c) => qs.push({ tier: 6, tierName: "Śāstra Comprehension", ...buildQuickQ("cloze", c, datasets.avyaya) }));"""

    if "const gSpecs =" not in js and old_grand_qs in js:
        js = js.replace(old_grand_qs, new_grand_qs, 1)
        js = js.replace(
            "<strong>50 Questions · 60 Minutes · 5 Domains</strong><br>\n           Dhātupāṭha Meaning (10) · Laṭ Conjugation (10) · Gaṇa/Pada/Iṭ (10) · Avyaya Nuances (10) · Prasthānatrayī &amp; Purāṇa Cloze (10).",
            "<strong>60 Questions · 60 Minutes · All 6 Limbs of Śāstrasvam</strong><br>\n           Dhātupāṭha Meaning (10) · Laṭ Conjugation (10) · Gaṇa/Pada/Iṭ (10) · Avyayas (10) · Tiṅ/Sup/Kṛt/Taddhita (10) · Śāstra Cloze (10).",
        )
        js = js.replace(
            'title: "👑 Grand Mastery Exam (50 Questions)",',
            'title: "👑 Grand Mastery Exam (60 Questions · All 6 Limbs)",',
        )

    # 4. Upgrade Card-Level Status Inspector to include ALL 6 decks (1,800 cards) + Status Filter Pills + 14-day Heatmap!
    old_card_insp = """      } else {
        const allItems = [
          ...datasets.dhatu.map((c) => ({ deck: "Dhātu", id: c.id, word: c.dhatu, sub: `${c.gana}${c.pada} · ${c.lat_3sg}`, en: c.artha_en, srs: dhSrs[c.id], err: dhErr[c.id] })),
          ...datasets.avyaya.map((c) => ({ deck: "Avyaya", id: c.id, word: c.avyaya, sub: c.iast, en: c.artha_en, srs: avSrs[c.id], err: avErr[c.id] }))
        ];
        const q = search.trim().toLowerCase();
        const filtered = allItems
          .filter((x) => !q || `${x.word} ${x.sub} ${x.en} ${x.deck}`.toLowerCase().includes(q) || devToIast(x.word).includes(q))
          .slice(0, 60);
        const rows = filtered.map((x) => {
          const isM = window.SastrasvamAP?.isCardMastered ? window.SastrasvamAP.isCardMastered(x.srs) : false; const gs = window.SastrasvamAP?.getGoodStreak ? window.SastrasvamAP.getGoodStreak(x.srs) : 0; const status = x.err && x.err.leech ? "⚠ Leech" : x.err && x.err.stage < 2 ? "🔴 Error Log" : isM ? `✓ Mastered (${x.srs.interval}d)` : gs === 1 ? `Good 1/2 (${x.srs.interval}d)` : x.srs ? `Learning 0/2` : "New";
          return `<tr>
            <td>${x.deck}</td>
            <td class="sa" style="font-weight:700;color:var(--accent)">${escapeHtml(x.word)}</td>
            <td>${escapeHtml(x.sub)}</td>
            <td>${escapeHtml(x.en.slice(0, 55))}</td>
            <td>${status}</td>
          </tr>`;
        }).join("");

        html = `
          <input type="search" id="vs-mi-search" class="avy-search" style="width:100%;margin-bottom:0.85rem" value="${escapeHtml(search)}" placeholder="Search any Dhātu or Avyaya (Devanāgarī, IAST, or English)..." />
          <table class="vs-table">
            <thead><tr><th>Deck</th><th>Entry</th><th>Info</th><th>Meaning</th><th>Status</th></tr></thead>
            <tbody>${rows}</tbody>
          </table>`;
      }"""

    new_card_insp = """      } else {
        const gData = window.SastrasvamGrammarDecks?.getData?.() || {};
        const gmItems = [];
        for (const [mk, mlbl] of [["tin", "Tiṅ"], ["sup", "Sup"], ["krt", "Kṛt"], ["taddhita", "Taddhita"]]) {
          const sMap = apState?.decks?.[mk]?.srs || {};
          const eMap = apState?.decks?.[mk]?.errorLog || {};
          for (const c of (gData[mk]?.cards || [])) {
            gmItems.push({ deck: mlbl, id: c.id, word: c.head, sub: c.category || c.iast, en: c.artha_en, srs: sMap[c.id], err: eMap[c.id] });
          }
        }
        const allItems = [
          ...datasets.dhatu.map((c) => ({ deck: "Dhātu", id: c.id, word: c.dhatu, sub: `${c.gana}${c.pada} · ${c.lat_3sg}`, en: c.artha_en, srs: dhSrs[c.id], err: dhErr[c.id] })),
          ...datasets.avyaya.map((c) => ({ deck: "Avyaya", id: c.id, word: c.avyaya, sub: c.iast, en: c.artha_en, srs: avSrs[c.id], err: avErr[c.id] })),
          ...gmItems,
        ];
        const statusFilter = window._vsMiStatus || "all";
        const q = search.trim().toLowerCase();
        const filtered = allItems.filter((x) => {
          const isM = window.SastrasvamAP?.isCardMastered ? window.SastrasvamAP.isCardMastered(x.srs) : false;
          const gs = window.SastrasvamAP?.getGoodStreak ? window.SastrasvamAP.getGoodStreak(x.srs) : 0;
          if (statusFilter === "mastered" && !isM) return false;
          if (statusFilter === "good1" && (isM || gs !== 1)) return false;
          if (statusFilter === "learning" && (isM || gs === 1 || !x.srs)) return false;
          if (statusFilter === "error" && !(x.err && x.err.stage < 2)) return false;
          if (statusFilter === "new" && x.srs) return false;
          return !q || `${x.word} ${x.sub} ${x.en} ${x.deck}`.toLowerCase().includes(q) || devToIast(x.word).includes(q);
        });
        const rows = filtered.slice(0, 80).map((x) => {
          const isM = window.SastrasvamAP?.isCardMastered ? window.SastrasvamAP.isCardMastered(x.srs) : false;
          const gs = window.SastrasvamAP?.getGoodStreak ? window.SastrasvamAP.getGoodStreak(x.srs) : 0;
          const status = x.err && x.err.leech ? "⚠ Leech" : x.err && x.err.stage < 2 ? "🔴 Error Log" : isM ? `✓ Mastered (${x.srs.interval}d)` : gs === 1 ? `Good 1/2 (${x.srs.interval}d)` : x.srs ? `Learning 0/2` : "New";
          return `<tr>
            <td>${x.deck}</td>
            <td class="sa" style="font-weight:700;color:var(--accent)">${escapeHtml(x.word)}</td>
            <td>${escapeHtml(x.sub)}</td>
            <td>${escapeHtml(x.en.slice(0, 55))}</td>
            <td>${status}</td>
          </tr>`;
        }).join("");

        const stPills = [
          ["all", "All (1,800)"], ["mastered", "✓ Mastered"], ["good1", "Good 1/2"], ["learning", "Learning 0/2"], ["error", "🔴 Error Log"], ["new", "New"]
        ].map(([k, lbl]) => `<button type="button" class="ap-pill ${statusFilter === k ? "alert-warn" : ""}" data-mist="${k}">${lbl}</button>`).join("");

        html = `
          ${window.SastrasvamWC ? `<div style="margin-bottom:0.85rem">${window.SastrasvamWC.buildHeatmapHtml()}</div>` : ""}
          <div class="ap-pills" style="margin-bottom:0.75rem">${stPills}</div>
          <input type="search" id="vs-mi-search" class="avy-search" style="width:100%;margin-bottom:0.7rem" value="${escapeHtml(search)}" placeholder="Search all 1,800 cards across Dhātu, Avyaya, Tiṅ, Sup, Kṛt & Taddhita..." />
          <div style="font-size:0.78rem;color:var(--muted);margin-bottom:0.5rem">Showing ${Math.min(filtered.length, 80)} of ${filtered.length} matching cards</div>
          <table class="vs-table">
            <thead><tr><th>Deck</th><th>Entry</th><th>Info</th><th>Meaning</th><th>Status</th></tr></thead>
            <tbody>${rows || '<tr><td colspan="5" style="text-align:center;color:var(--muted)">No cards match this filter.</td></tr>'}</tbody>
          </table>`;
      }"""

    if "window._vsMiStatus" not in js and old_card_insp in js:
        js = js.replace(old_card_insp, new_card_insp, 1)
        js = js.replace(
            '      document.querySelectorAll("[data-mit]").forEach((b) => {\n        b.onclick = () => { tab = b.dataset.mit; render(); };\n      });',
            '      document.querySelectorAll("[data-mit]").forEach((b) => {\n        b.onclick = () => { tab = b.dataset.mit; render(); };\n      });\n      document.querySelectorAll("[data-mist]").forEach((b) => {\n        b.onclick = () => { window._vsMiStatus = b.dataset.mist; render(); };\n      });',
            1,
        )

    # 5. Add Sound Effects & Daily Goal controls inside openSettingsModal()!
    old_set_sw = '       <div class="vs-setting-row">\n         <div><div class="vs-setting-label">Offline PWA Cache</div>'
    new_set_sw = (
        '       <div class="vs-setting-row">\n'
        '         <div><div class="vs-setting-label">Harmonic Sound Effects</div><div class="vs-setting-desc">Gentle Web Audio chimes for card flips, mastery, and exam completion.</div></div>\n'
        '         <label class="avy-check"><input type="checkbox" id="vs-set-sfx" ${window.SastrasvamWC?.getPrefs?.().soundEnabled !== false ? "checked" : ""} /> Enabled</label>\n'
        '       </div>\n'
        '       <div class="vs-setting-row">\n'
        '         <div><div class="vs-setting-label">Daily Study Goal</div><div class="vs-setting-desc">Reviews per day target shown in your HUD &amp; 14-day heatmap.</div></div>\n'
        '         <select id="vs-set-goal" class="avy-select">\n'
        '           ${[10, 20, 30, 50].map((g) => `<option value="${g}" ${(window.SastrasvamWC?.getPrefs?.().dailyGoal || 20) === g ? "selected" : ""}>${g} reviews / day</option>`).join("")}\n'
        '         </select>\n'
        '       </div>\n'
        '       <div class="vs-setting-row">\n'
        '         <div><div class="vs-setting-label">Cross-Device Cloud Sync</div><div class="vs-setting-desc">Sync all 6 decks via passwordless Email OTP (Supabase).</div></div>\n'
        '         <button type="button" class="vs-btn" id="vs-set-cloud">${window.SastrasvamCloud?.isSignedIn?.() ? "☁ Manage Sync" : "☁ Sign In"}</button>\n'
        '       </div>\n'
        + old_set_sw
    )
    if 'id="vs-set-sfx"' not in js and old_set_sw in js:
        js = js.replace(old_set_sw, new_set_sw, 1)
        old_set_bind = '    document.getElementById("vs-set-theme").onclick = () => {'
        new_set_bind = (
            '    const sfxEl = document.getElementById("vs-set-sfx");\n'
            '    if (sfxEl) sfxEl.onchange = (e) => window.SastrasvamWC?.setSoundEnabled?.(e.target.checked);\n'
            '    const goalEl = document.getElementById("vs-set-goal");\n'
            '    if (goalEl) goalEl.onchange = (e) => window.SastrasvamWC?.setDailyGoal?.(Number(e.target.value));\n'
            '    const clBtn = document.getElementById("vs-set-cloud");\n'
            '    if (clBtn) clBtn.onclick = () => window.SastrasvamCloud?.openCloudModal?.();\n'
            + old_set_bind
        )
        js = js.replace(old_set_bind, new_set_bind, 1)

    p.write_text(js, encoding="utf-8")
    print("vakyatra_suite.js: expanded Reading Lab to 8 passages, upgraded Grand Mastery Exam to 60 Qs (all 6 decks), upgraded 1,800-card Inspector & Settings")


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = read_norm(p)
    scripts = ['<script src="/sastrasvam_cloud.js"></script>', '<script src="/sastrasvam_worldclass.js"></script>']
    changed = False
    for sc in scripts:
        if sc not in html:
            if '<script src="/homepage.js"></script>' in html:
                html = html.replace('<script src="/homepage.js"></script>', f'<script src="/homepage.js"></script>\n  {sc}', 1)
            else:
                html = html.replace("</body>", f"  {sc}\n</body>", 1)
            changed = True
    if changed:
        p.write_text(html, encoding="utf-8")
        print("index.html: wired /sastrasvam_cloud.js and /sastrasvam_worldclass.js")
    else:
        print("index.html: world-class scripts already wired")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    if not p.exists():
        return
    css = read_norm(p)
    marker = "/* ==================== World-Class Polish (Cloud Sync, Heatmap, Lotus Confetti) ==================== */"
    if marker in css:
        css = css[: css.index(marker)].rstrip() + "\n\n" + WORLDCLASS_CSS.strip() + "\n"
    else:
        css = css.rstrip() + "\n\n" + WORLDCLASS_CSS.strip() + "\n"
    p.write_text(css, encoding="utf-8")
    print("styles.css: added Cloud Sync, 14-Day Heatmap, Shortcut Overlay & Lotus Confetti styling")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    for asset in ['"/sastrasvam_cloud.js"', '"/sastrasvam_worldclass.js"']:
        if asset not in sw:
            if '"/homepage.js"' in sw:
                sw = sw.replace('"/homepage.js"', f'"/homepage.js",\n  {asset}', 1)
            elif '"/sastrasvam_peak.js"' in sw:
                sw = sw.replace('"/sastrasvam_peak.js"', f'"/sastrasvam_peak.js",\n  {asset}', 1)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 45)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        print(f"sw.js: precached world-class modules & ensured cache sastrasvam-v{next_v}")
    p.write_text(sw, encoding="utf-8")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")

    c_js = root / "sastrasvam_cloud.js"
    c_js.write_text(CLOUD_JS.strip() + "\n", encoding="utf-8")
    print(f"sastrasvam_cloud.js: wrote {c_js.stat().st_size:,} bytes")

    w_js = root / "sastrasvam_worldclass.js"
    w_js.write_text(WORLDCLASS_JS.strip() + "\n", encoding="utf-8")
    print(f"sastrasvam_worldclass.js: wrote {w_js.stat().st_size:,} bytes")

    patch_app_js(root)
    patch_avyaya_js(root)
    patch_anti_procrastination(root)
    patch_vakyatra_suite(root)
    patch_index_html(root)
    patch_styles_css(root)
    patch_sw_js(root)

    print("\n=== ŚĀSTRASVAM WORLD-CLASS UPGRADE COMPLETE ===")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "World-class upgrade: airtight 1xEasy/2xGood mastery, Cloud OTP sync, SFX, 14-day heatmap, 60-Q all-limbs exam & 8 RC passages"')
    print("  git push")


if __name__ == "__main__":
    main()
