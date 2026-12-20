/* Śāstrasvam — Shared Data Cache & Study Order Engine (Alphabetical अ→ह / Gaṇa / Scriptural) */
(function () {
  const ORDER_KEY = "sastrasvam_dhatu_order_v1";
  const AKSARA_KEY = "sastrasvam_dhatu_aksara_v1";
  const origFetch = window.fetch.bind(window);
  const c = { dhatu: null, avyaya: null, grammar: null };

  const SKT_ORDER = [
    "a","ā","i","ī","u","ū","ṛ","ṝ","ḷ","ḹ","e","ai","o","au","ṁ","ṃ","ḥ",
    "k","kh","g","gh","ṅ","c","ch","j","jh","ñ","ṭ","ṭh","ḍ","ḍh","ṇ",
    "t","th","d","dh","n","p","ph","b","bh","m","y","r","l","v","ś","ṣ","s","h"
  ];
  const SKT_RANK = Object.fromEntries(SKT_ORDER.map((t, i) => [t, i + 1]));
  const SKT_TOKS = SKT_ORDER.slice().sort((a, b) => b.length - a.length);

  function coreIast(item) {
    let s = (item.iast || item.dhatu || "").toLowerCase().trim();
    s = s.replace(/\s*\([^)]*\)/g, "").trim();
    s = s.replace(/^(?:\[[^\]]+\])+/, "").trim();
    return s.replace(/[\[\]+-]/g, "");
  }

  function sktKey(item) {
    if (typeof item.alpha_rank === "number") return [item.alpha_rank];
    const s = coreIast(item);
    const out = [];
    let i = 0;
    while (i < s.length) {
      if (/\s/.test(s[i])) { i++; continue; }
      let hit = false;
      for (const t of SKT_TOKS) {
        if (s.startsWith(t, i)) { out.push(SKT_RANK[t]); i += t.length; hit = true; break; }
      }
      if (!hit) { out.push(999 + s.charCodeAt(i)); i++; }
    }
    return out;
  }

  function cmpArr(a, b) {
    const n = Math.min(a.length, b.length);
    for (let i = 0; i < n; i++) {
      if (a[i] !== b[i]) return a[i] - b[i];
    }
    return a.length - b.length;
  }

  function sortDhatus(list, orderMode) {
    const arr = list.slice();
    if (orderMode === "alpha_sa") {
      arr.sort((a, b) => cmpArr(sktKey(a), sktKey(b)) || (a.gana - b.gana) || ((a.jg_num || 0) - (b.jg_num || 0)));
    } else if (orderMode === "alpha_rev") {
      arr.sort((a, b) => cmpArr(sktKey(b), sktKey(a)) || (a.gana - b.gana));
    } else if (orderMode === "alpha_az") {
      arr.sort((a, b) => coreIast(a).localeCompare(coreIast(b), "en") || (a.gana - b.gana));
    } else if (orderMode === "quoted_alpha") {
      arr.sort((a, b) => {
        const qa = (a.examples && a.examples.length) ? 0 : 1;
        const qb = (b.examples && b.examples.length) ? 0 : 1;
        if (qa !== qb) return qa - qb;
        return cmpArr(sktKey(a), sktKey(b)) || (a.gana - b.gana);
      });
    } else {
      // "gana" (canonical Pāṇinian Dhātupāṭha order 1 -> 10)
      arr.sort((a, b) => (a.jg_num || 99999) - (b.jg_num || 99999));
    }
    return arr;
  }

  window.SastrasvamCache = {
    getDhatus() {
      if (!c.dhatu) c.dhatu = origFetch("/data/dhatus.json").then((r) => (r.ok ? r.json() : [])).catch(() => []);
      return c.dhatu;
    },
    getAvyayas() {
      if (!c.avyaya) c.avyaya = origFetch("/data/avyayas.json").then((r) => (r.ok ? r.json() : [])).catch(() => []);
      return c.avyaya;
    },
    getGrammar() {
      if (!c.grammar) c.grammar = origFetch("/data/grammar_modules.json").then((r) => (r.ok ? r.json() : null)).catch(() => null);
      return c.grammar;
    },
    getDhatuOrder() {
      return localStorage.getItem(ORDER_KEY) || "gana";
    },
    setDhatuOrder(mode) {
      localStorage.setItem(ORDER_KEY, mode);
    },
    getDhatuAksara() {
      return localStorage.getItem(AKSARA_KEY) || "all";
    },
    setDhatuAksara(ak) {
      localStorage.setItem(AKSARA_KEY, ak);
    },
    sortDhatus
  };

  // Intercept app.js's fetch("/data/dhatus.json") so Flashcards, MCQ & Browse All
  // honor the user's chosen Study Order & Starting Akṣara with zero risk to app.js!
  window.fetch = function (input, init) {
    const url = typeof input === "string" ? input : (input && input.url ? input.url : "");
    if (/\/data\/dhatus\.json(?:$|\?)/.test(url)) {
      return window.SastrasvamCache.getDhatus().then((raw) => {
        const orderMode = window.SastrasvamCache.getDhatuOrder();
        const aksara = window.SastrasvamCache.getDhatuAksara();
        let out = sortDhatus(raw, orderMode);
        if (aksara && aksara !== "all") {
          const filteredByAk = out.filter((d) => d.alpha_aksara === aksara);
          if (filteredByAk.length) out = filteredByAk;
        }
        return new Response(JSON.stringify(out), {
          status: 200,
          headers: { "Content-Type": "application/json; charset=utf-8" }
        });
      });
    }
    return origFetch(input, init);
  };
})();
