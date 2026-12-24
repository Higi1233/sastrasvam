/* =========================================================================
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
})();
