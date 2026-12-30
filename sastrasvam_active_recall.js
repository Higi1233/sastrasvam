/* =========================================================================
 * Śāstrasvam — Phase 4B: Active Production / Typed Recall Engine
 * =========================================================================
 * Upgrades recognition-only MCQ drills & Anti-Procrastination exams
 * (2× Recovery, Checkpoint, Day+1/Day+3 Error Log, Dhātu MCQ, Avyaya MCQ)
 * with an opt-in "⌨ Active Typed Recall" toggle:
 *   • Conceals the 4 choices until you type your answer in Devanāgarī,
 *     IAST, Harvard-Kyoto (with live Devanāgarī preview!), or English gloss.
 *   • Exact/valid match automatically fires the native correct option button,
 *     preserving 100% of SM-2, 2× Recovery, Error-Log & cloud-sync logic!
 *   • Mismatch lets you either Reveal 5 Options or Mark Missed cleanly.
 *   • Zero invasive patching of anti_procrastination.js — 100% crash-proof.
 * ========================================================================= */
(function () {
  const PREF_KEY = "sastrasvam_active_recall_v1";
  let enabled = false;
  try {
    enabled = localStorage.getItem(PREF_KEY) === "1";
  } catch (_) {}

  function setEnabled(val) {
    enabled = !!val;
    try { localStorage.setItem(PREF_KEY, enabled ? "1" : "0"); } catch (_) {}
    document.querySelectorAll(".ar-toggle-btn").forEach((b) => {
      b.classList.toggle("is-on", enabled);
      b.innerHTML = enabled ? "⌨ Active Typed Recall: <strong>ON</strong>" : "⌨ Active Typed Recall: <span>OFF</span>";
    });
    // Sync any currently visible option containers
    document.querySelectorAll(".ar-host-wrap").forEach((wrap) => {
      const optsEl = wrap.nextElementSibling;
      if (!optsEl) return;
      const alreadyAnswered = !![...optsEl.querySelectorAll("button")].find((b) => b.disabled);
      if (alreadyAnswered) {
        wrap.classList.add("hidden");
        optsEl.classList.remove("ar-masked");
        return;
      }
      if (enabled) {
        wrap.classList.remove("hidden");
        optsEl.classList.add("ar-masked");
        setTimeout(() => wrap.querySelector("input")?.focus(), 20);
      } else {
        wrap.classList.add("hidden");
        optsEl.classList.remove("ar-masked");
      }
    });
  }

  function romanToDev(input) {
    if (window.SastrasvamSandhi?.romanToDev) return window.SastrasvamSandhi.romanToDev(input);
    if (!input) return "";
    if (/[\u0900-\u097F]/.test(input)) return input;
    const s = input.trim();
    const CONS = [
      ["kh","ख"],["gh","घ"],["ch","छ"],["jh","झ"],["ṭh","ठ"],["Th","ठ"],["ḍh","ढ"],["Dh","ढ"],
      ["th","थ"],["dh","ध"],["ph","फ"],["bh","भ"],["sh","श"],["Sh","ष"],
      ["k","क"],["g","ग"],["ṅ","ङ"],["G","ङ"],["c","च"],["j","ज"],["ñ","ञ"],["J","ञ"],
      ["ṭ","ट"],["T","ट"],["ḍ","ड"],["D","ड"],["ṇ","ण"],["N","ण"],
      ["t","त"],["d","द"],["n","न"],["p","प"],["b","ब"],["m","म"],
      ["y","य"],["r","र"],["l","ल"],["v","व"],["w","व"],
      ["ś","श"],["z","श"],["ṣ","ष"],["S","ष"],["s","स"],["h","ह"],
    ];
    const VOW = [
      ["ai","ऐ"],["au","औ"],["aa","आ"],["ā","आ"],["A","आ"],["ii","ई"],["ī","ई"],["I","ई"],
      ["uu","ऊ"],["ū","ऊ"],["U","ऊ"],["ṝ","ॠ"],["RR","ॠ"],["ṛ","ऋ"],["R","ऋ"],["ḷ","ऌ"],["L","ऌ"],
      ["a","अ"],["i","इ"],["u","उ"],["e","ए"],["o","ओ"],
    ];
    const MAT = { "अ":"","आ":"ा","इ":"ि","ई":"ी","उ":"ु","ऊ":"ू","ऋ":"ृ","ॠ":"ॄ","ऌ":"ॢ","ए":"े","ऐ":"ै","ओ":"ो","औ":"ौ" };
    let out = "", i = 0;
    while (i < s.length) {
      const rest = s.slice(i);
      if (rest[0] === "ṁ" || rest[0] === "ṃ" || rest[0] === "M") { out += "ं"; i++; continue; }
      if (rest[0] === "ḥ" || rest[0] === "H") { out += "ः"; i++; continue; }
      let mc = null;
      for (const [r, d] of CONS) if (rest.startsWith(r)) { mc = [r, d]; break; }
      if (mc) {
        i += mc[0].length;
        const a = s.slice(i);
        let mv = null;
        for (const [vr, vd] of VOW) if (a.startsWith(vr)) { mv = [vr, vd]; break; }
        if (mv) { out += mc[1] + MAT[mv[1]]; i += mv[0].length; }
        else out += mc[1] + "्";
        continue;
      }
      let mv = null;
      for (const [vr, vd] of VOW) if (rest.startsWith(vr)) { mv = [vr, vd]; break; }
      if (mv) { out += mv[1]; i += mv[0].length; continue; }
      out += s[i]; i++;
    }
    return out;
  }

  function normDeva(s) {
    return String(s || "")
      .replace(/[^\u0900-\u097F]/g, "")
      .replace(/्$/, "")
      .trim();
  }

  function extractEnglishKeywords(s) {
    const STOP = new Set(["to", "the", "a", "an", "of", "in", "on", "for", "at", "by", "or", "and", "be", "is", "as", "becoming", "very", "with", "from"]);
    return String(s || "")
      .toLowerCase()
      .replace(/[\u0900-\u097F]+/g, " ")
      .replace(/[^a-z\s]/g, " ")
      .split(/\s+/)
      .filter((w) => w.length >= 3 && !STOP.has(w));
  }

  // Match typed text against the 4 option buttons to find which option the user recalled!
  function matchTypedToOption(rawInput, buttons) {
    const raw = String(rawInput || "").trim();
    if (!raw) return null;
    const typedDev = normDeva(romanToDev(raw));
    const typedEnWords = extractEnglishKeywords(raw);

    let bestBtn = null;
    let bestScore = 0;

    for (const btn of buttons) {
      const txt = btn.textContent || "";
      const saSpans = [...btn.querySelectorAll(".sa")].map((el) => normDeva(el.textContent));
      const allDevaTokens = (txt.match(/[\u0900-\u097F]+/g) || []).map((t) => normDeva(t)).filter(Boolean);
      const devaPool = new Set([...saSpans, ...allDevaTokens]);

      // 1. Exact Devanāgarī root / Laṭ / Avyaya match (highest confidence!)
      if (typedDev.length >= 2) {
        for (const tok of devaPool) {
          if (!tok) continue;
          if (tok === typedDev) return btn; // immediate exact hit!
          if (tok.length >= 3 && typedDev.length >= 3 && (tok.startsWith(typedDev) || typedDev.startsWith(tok))) {
            if (85 > bestScore) { bestScore = 85; bestBtn = btn; }
          }
        }
      }

      // 2. English gloss keyword match (for Meaning questions)
      if (typedEnWords.length >= 1) {
        const optWords = new Set(extractEnglishKeywords(txt));
        let hits = 0;
        for (const w of typedEnWords) {
          if (optWords.has(w) || [...optWords].some((ow) => ow.length >= 4 && w.length >= 4 && (ow.startsWith(w) || w.startsWith(ow)))) {
            hits += 1;
          }
        }
        const score = hits > 0 ? Math.round((hits / typedEnWords.length) * 80) + hits * 5 : 0;
        if (score >= 70 && score > bestScore) {
          bestScore = score;
          bestBtn = btn;
        }
      }
    }
    return bestScore >= 70 ? bestBtn : null;
  }

  function enhanceOptionsContainer(optsEl, modeHint) {
    if (!optsEl) return;
    const buttons = [...optsEl.querySelectorAll("button")];
    if (buttons.length < 2) return;
    const alreadyAnswered = buttons.some((b) => b.disabled);

    // Avoid duplicate injection for the exact same rendered question
    const sig = buttons.map((b) => (b.textContent || "").trim()).join("||");
    const prevWrap = optsEl.previousElementSibling;
    if (prevWrap && prevWrap.classList.contains("ar-host-wrap") && prevWrap.dataset.sig === sig) {
      if (alreadyAnswered) {
        prevWrap.classList.add("hidden");
        optsEl.classList.remove("ar-masked");
      }
      return;
    }
    if (prevWrap && prevWrap.classList.contains("ar-host-wrap")) prevWrap.remove();
    const prevBar = optsEl.parentNode?.querySelector(".ar-toggle-bar");
    if (!prevBar && optsEl.parentNode) {
      const bar = document.createElement("div");
      bar.className = "ar-toggle-bar";
      bar.innerHTML = `<button type="button" class="ar-toggle-btn ${enabled ? "is-on" : ""}">${enabled ? "⌨ Active Typed Recall: <strong>ON</strong>" : "⌨ Active Typed Recall: <span>OFF</span>"}</button>`;
      bar.querySelector("button").onclick = () => setEnabled(!enabled);
      optsEl.parentNode.insertBefore(bar, optsEl);
    }

    if (alreadyAnswered) {
      optsEl.classList.remove("ar-masked");
      return;
    }

    const wrap = document.createElement("form");
    wrap.className = `ar-host-wrap ${enabled ? "" : "hidden"}`;
    wrap.dataset.sig = sig;
    wrap.innerHTML = `
      <div class="ar-prompt-hint">
        <strong>⌨ Active Production:</strong> Type the Sanskrit form (IAST/HK → live <span class="sa">देवनागरी</span>) or English meaning before viewing choices:
      </div>
      <div class="ar-inp-row">
        <input type="text" class="avy-search ar-inp" placeholder="Type answer (e.g. bhavati / to be)..." autocomplete="off" />
        <button type="submit" class="ap-cta-btn ar-check-btn">Check</button>
        <button type="button" class="rd-sm-btn ar-peek-btn">Reveal 5 Options</button>
      </div>
      <div class="ar-live-row">
        <span>Live Devanāgarī: <strong class="sa ar-live-dev">—</strong></span>
        <span class="ar-msg"></span>
      </div>`;

    optsEl.parentNode.insertBefore(wrap, optsEl);
    if (enabled) {
      optsEl.classList.add("ar-masked");
      setTimeout(() => wrap.querySelector(".ar-inp")?.focus(), 25);
    } else {
      optsEl.classList.remove("ar-masked");
    }

    const inp = wrap.querySelector(".ar-inp");
    const liveDev = wrap.querySelector(".ar-live-dev");
    const msgEl = wrap.querySelector(".ar-msg");
    const peekBtn = wrap.querySelector(".ar-peek-btn");

    inp.addEventListener("input", () => {
      const val = inp.value.trim();
      liveDev.textContent = val ? romanToDev(val) : "—";
      msgEl.textContent = "";
    });

    peekBtn.addEventListener("click", () => {
      wrap.classList.add("hidden");
      optsEl.classList.remove("ar-masked");
    });

    wrap.addEventListener("submit", (e) => {
      e.preventDefault();
      const val = inp.value.trim();
      if (!val) return;
      const matchedBtn = matchTypedToOption(val, buttons);
      if (matchedBtn) {
        // Trigger the exact native button click!
        wrap.classList.add("hidden");
        optsEl.classList.remove("ar-masked");
        matchedBtn.click();
      } else {
        msgEl.innerHTML = `<span style="color:#fda4af">No direct match for "${val.replace(/</g, "&lt;")}" — refine or click <strong>Reveal 5 Options</strong>.</span>`;
        inp.select();
      }
    });

    // If user clicks any option manually after revealing, keep wrap hidden
    buttons.forEach((b) => {
      b.addEventListener("click", () => {
        wrap.classList.add("hidden");
        optsEl.classList.remove("ar-masked");
      });
    });
  }

  function scanAndEnhance() {
    // 1. Anti-Procrastination Modal (2× Recovery, Checkpoint, Milestone, Error-Log)
    const apOpts = document.getElementById("ap-opts");
    if (apOpts) {
      // Skip classification-only "Gaṇa, Pada & Iṭ" questions where typing is awkward
      const badge = document.querySelector("#ap-modal-body .ap-q-badge")?.textContent || "";
      if (!/Classification|Category/i.test(badge)) {
        enhanceOptionsContainer(apOpts, "ap");
      }
    }

    // 2. Dhātu MCQ Drill
    const dhOpts = document.getElementById("mcq-options");
    if (dhOpts && document.getElementById("view-mcq") && !document.getElementById("view-mcq").classList.contains("hidden")) {
      enhanceOptionsContainer(dhOpts, "dhatu");
    }

    // 3. Avyaya MCQ Drill
    const avOpts = document.getElementById("avy-mcq-options");
    if (avOpts && document.getElementById("avy-view-mcq") && !document.getElementById("avy-view-mcq").classList.contains("hidden")) {
      enhanceOptionsContainer(avOpts, "avyaya");
    }
  }

  function init() {
    scanAndEnhance();
    const watchIds = ["ap-modal-body", "mcq-options", "avy-mcq-options"];
    watchIds.forEach((id) => {
      const node = document.getElementById(id);
      if (!node) return;
      let timer = null;
      new MutationObserver(() => {
        clearTimeout(timer);
        timer = setTimeout(scanAndEnhance, 35);
      }).observe(node, { childList: true, subtree: id === "ap-modal-body" });
    });

    document.addEventListener("click", (e) => {
      if (e.target.closest(".mode-btn, .avy-mode-btn, #btn-mcq-next, #avy-mcq-next")) {
        setTimeout(scanAndEnhance, 50);
      }
    });
  }

  window.SastrasvamActiveRecall = {
    isEnabled: () => enabled,
    setEnabled,
    scanAndEnhance,
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
