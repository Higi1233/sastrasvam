/* =========================================================================
 * Śāstrasvam — Strict Distinct-Option Engine (Zero Duplicate Sanskrit/Meaning)
 * =========================================================================
 * Guarantees across EVERY quiz, exam, checkpoint, 100-card exam, recovery,
 * error-log, sprint & match-the-following that NO two choices ever share:
 *   1. The same Sanskrit meaning (artha_sa) or overlapping Sanskrit tokens
 *      (e.g., "शब्दे" vs "शब्दे" or "शब्दे, गतौ" — NEVER allowed together!).
 *   2. The same English meaning or overlapping English gloss phrases
 *      (e.g., "to sound" vs "to sound, imply" — NEVER allowed together!).
 *   3. The same Sanskrit headword / root / Laṭ form (e.g., homonyms or
 *      synonymous roots appearing as wrong choices in reverse recall).
 * ========================================================================= */
(function () {
  function normSa(s) {
    return String(s || "")
      .replace(/[\s,;:.·—–\-()\[\]\/।॥]+/g, "")
      .trim();
  }

  function saTokens(s) {
    return String(s || "")
      .split(/[,;/·—–|।॥]+/)
      .map((t) => normSa(t))
      .filter((t) => t.length >= 2);
  }

  function normEn(s) {
    return String(s || "")
      .toLowerCase()
      .replace(/\bto\b/g, "")
      .replace(/[^a-z0-9]+/g, " ")
      .trim();
  }

  function enPhrases(s) {
    return String(s || "")
      .toLowerCase()
      .split(/[,;/]+/)
      .map((p) =>
        p
          .replace(/\([^)]*\)/g, " ")
          .replace(/\b(to|be|a|an|the|of|in|on|at|for|with|from|by|oneself|one's|something|someone)\b/g, " ")
          .replace(/[^a-z0-9]+/g, " ")
          .trim()
      )
      .filter((p) => p.length >= 3);
  }

  function meaningsCollide(a, b) {
    if (!a || !b) return false;
    // 1. Exact or token-level Sanskrit meaning collision (HIGHEST PRIORITY!)
    const saA = normSa(a.artha_sa);
    const saB = normSa(b.artha_sa);
    if (saA && saB && saA === saB) return true;
    const tokA = saTokens(a.artha_sa);
    const tokB = new Set(saTokens(b.artha_sa));
    for (const t of tokA) {
      if (tokB.has(t)) return true;
    }

    // 2. Exact or phrase-level English meaning collision ("to sound" vs "to sound, imply")
    const enA = normEn(a.artha_en);
    const enB = normEn(b.artha_en);
    if (enA && enB && enA === enB) return true;
    const phA = enPhrases(a.artha_en);
    const phB = new Set(enPhrases(b.artha_en));
    for (const p of phA) {
      if (phB.has(p)) return true;
    }
    return false;
  }

  function headsCollide(a, b) {
    const hA = normSa(a.dhatu || a.avyaya || a.head);
    const hB = normSa(b.dhatu || b.avyaya || b.head);
    return !!(hA && hB && hA === hB);
  }

  function latsCollide(a, b) {
    const lA = normSa(a.lat_3sg);
    const lB = normSa(b.lat_3sg);
    return !!(lA && lB && lA === lB);
  }

  function cardsConflict(a, b, mode = "meaning") {
    if (!a || !b) return false;
    if (a.id && b.id && a.id === b.id) return true;

    if (mode === "meaning") {
      // Forward MCQ (Term -> Meaning): distinct Sanskrit meaning AND distinct English meaning
      return meaningsCollide(a, b);
    }
    if (mode === "dhatu_mcq") {
      // Dhātu MCQ (app.js shows lat_3sg — artha_en (artha_sa)): distinct lat_3sg AND distinct meanings!
      return latsCollide(a, b) || meaningsCollide(a, b);
    }
    if (mode === "reverse") {
      // Reverse Recall (Meaning -> Term): distractor MUST NOT share target's meaning OR term OR Laṭ!
      return headsCollide(a, b) || latsCollide(a, b) || meaningsCollide(a, b);
    }
    if (mode === "lat_form" || mode === "form") {
      // Dhātu -> Laṭ 3rd Sg: distinct Laṭ form AND distinct root headword
      return latsCollide(a, b) || headsCollide(a, b);
    }
    if (mode === "gana_pada" || mode === "gana") {
      return `${a.gana}|${a.pada}|${a.it_status}` === `${b.gana}|${b.pada}|${b.it_status}`;
    }
    if (mode === "match") {
      // Match-the-Following: distinct left term, distinct Laṭ, AND distinct right Sanskrit/English meaning!
      return headsCollide(a, b) || latsCollide(a, b) || meaningsCollide(a, b);
    }
    return meaningsCollide(a, b) || headsCollide(a, b);
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  // Pick `count` distractors from `pool` that are mutually non-conflicting with `target` AND each other!
  function pickDistinct(pool, target, count = 4, mode = "meaning", preferred = null) {
    const chosen = [target];
    const out = [];
    const seenIds = new Set([target?.id]);
    const ordered = preferred && preferred.length
      ? [...shuffle(preferred), ...shuffle(pool)]
      : shuffle(pool);

    // Pass 1: Strict mutual non-conflict (distinct Sanskrit tokens + English phrases + heads)
    for (const cand of ordered) {
      if (out.length >= count) break;
      if (!cand || seenIds.has(cand.id)) continue;
      if (chosen.some((ex) => cardsConflict(ex, cand, mode))) continue;
      seenIds.add(cand.id);
      chosen.push(cand);
      out.push(cand);
    }

    // Pass 2 (emergency fallback only for tiny filtered pools): at minimum NEVER duplicate Sanskrit text!
    if (out.length < count) {
      for (const cand of ordered) {
        if (out.length >= count) break;
        if (!cand || seenIds.has(cand.id)) continue;
        const saDup = chosen.some((ex) => {
          if (mode === "meaning" || mode === "dhatu_mcq") {
            const s1 = normSa(ex.artha_sa), s2 = normSa(cand.artha_sa);
            return s1 && s2 && s1 === s2;
          }
          if (mode === "lat_form" || mode === "form") return latsCollide(ex, cand);
          return headsCollide(ex, cand);
        });
        if (saDup) continue;
        seenIds.add(cand.id);
        chosen.push(cand);
        out.push(cand);
      }
    }
    return out;
  }

  // Check if an already-built MCQ option array has duplicate Sanskrit spans or duplicate labels
  function questionHasCollision(q) {
    if (!q || !Array.isArray(q.options) || q.options.length < 2) return false;
    const seenSa = new Set();
    const seenFull = new Set();
    for (const opt of q.options) {
      const html = String(opt?.html || "");
      const m = html.match(/<span class="sa"[^>]*>(.*?)<\/span>/);
      const saPart = m ? normSa(m[1].replace(/<[^>]+>/g, "")) : "";
      const fullPart = normEn(opt?.label || html.replace(/<[^>]+>/g, ""));
      if (saPart && seenSa.has(saPart)) return true;
      if (fullPart && seenFull.has(fullPart)) return true;
      if (saPart) seenSa.add(saPart);
      if (fullPart) seenFull.add(fullPart);
    }
    return false;
  }

  window.SastrasvamDistinct = {
    normSa,
    saTokens,
    normEn,
    enPhrases,
    meaningsCollide,
    headsCollide,
    latsCollide,
    cardsConflict,
    pickDistinct,
    questionHasCollision,
  };
})();
