/* =========================================================================
 * Śāstrasvam — Pāṇinian Contrastive Quiz Explanation Engine
 * =========================================================================
 * For EVERY wrong (or right) answer across ALL Śāstrasvam quizzes & exams:
 *   1. Explains WHY the chosen wrong option is incorrect (identifying the
 *      exact distractor root, mismatched Gaṇa/Pada/Iṭ, or wrong paradigm slot).
 *   2. Explains WHY the correct answer is right — including exact Pāṇinian
 *      sūtras for WHY a Dhātu is Parasmaipada (1.3.78), Ātmanepada (1.3.12),
 *      or Ubhayapada (1.3.72), Gaṇa Vikaraṇa, and Iṭ status (7.2.35 / 7.2.10).
 * ========================================================================= */
(function () {
  const GANA_INFO = {
    1:  { name: "Bhvādi (भ्वादिः)", vik: "शप् (-अ-) with Guṇa of root vowel" },
    2:  { name: "Adādi (अदादिः)", vik: "शप्-लुक् (no infix; endings join root directly)" },
    3:  { name: "Juhotyādi (जुहोत्यादिः)", vik: "श्लु (root reduplication / द्वित्वम्, e.g. ददाति, जुहोति)" },
    4:  { name: "Divādi (दिवादिः)", vik: "श्यन् (-य- inserted before endings)" },
    5:  { name: "Svādi (स्वादिः)", vik: "श्नु (-नो- / -नु- inserted before endings)" },
    6:  { name: "Tudādi (तुदादिः)", vik: "श (-अ- without Guṇa of root vowel)" },
    7:  { name: "Rudhādi (रुधादिः)", vik: "श्नम् (nasal infix -न-/-न्- inside the root)" },
    8:  { name: "Tanādi (तनादिः)", vik: "उ (-ओ- / -उ- inserted before endings)" },
    9:  { name: "Kryādi (क्र्यादिः)", vik: "श्ना (-ना- / -नी- / -न्- inserted before endings)" },
    10: { name: "Curādi (चुरादिः)", vik: "णिच् + शप् (-अय- with Vṛddhi/Guṇa)" },
  };

  function esc(s) {
    return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function padaLabel(p) {
    return p === "P" ? "Parasmaipada (परस्मैपदम्)" : p === "A" ? "Ātmanepada (आत्मनेपदम्)" : "Ubhayapada (उभयपदम्)";
  }

  // Explains EXACTLY WHY a Dhātu is Parasmaipada, Ātmanepada, or Ubhayapada per Pāṇini's Aṣṭādhyāyī!
  function explainPadaRule(card) {
    const dh = String(card?.dhatu || "").trim();
    const p = card?.pada;
    const hasNgaIt = dh.endsWith("ङ्");
    const hasNyaIt = dh.endsWith("ञ्");
    const lat = card?.lat_3sg || "";

    if (p === "A") {
      const markerNote = hasNgaIt
        ? `its Dhātupāṭha root <span class="sa">${esc(dh)}</span> explicitly carries the <strong>ङ्-it marker</strong>`
        : `its Dhātupāṭha root <span class="sa">${esc(dh)}</span> is marked with an <strong>अनुदात्त (low-pitched) it-vowel</strong>`;
      return `<strong>Ātmanepada (A)</strong> by <strong>Pāṇini 1.3.12 (अनुदात्तङित आत्मनेपदम्)</strong>: ${markerNote}, so it takes Ātmanepada endings (<span class="sa">-ते/-आते/-अन्ते</span> → <span class="sa">${esc(lat)}</span>), expressing an action whose fruit naturally abides in the agent.`;
    }
    if (p === "U") {
      const markerNote = hasNyaIt
        ? `its Dhātupāṭha root <span class="sa">${esc(dh)}</span> explicitly carries the <strong>ञ्-it marker</strong>`
        : `its Dhātupāṭha root <span class="sa">${esc(dh)}</span> carries a <strong>स्वरित (falling-pitch) it-accent</strong> in Pāṇini's Dhātupāṭha`;
      return `<strong>Ubhayapada (U)</strong> by <strong>Pāṇini 1.3.72 (स्वरितञितः कर्त्रभिप्राये क्रियाफले)</strong>: ${markerNote}, so it takes <strong>Ātmanepada (<span class="sa">-ते</span>)</strong> when the fruit of action is for oneself and <strong>Parasmaipada (<span class="sa">-ति</span>)</strong> when for another (<span class="sa">${esc(lat)}</span>).`;
    }
    return `<strong>Parasmaipada (P)</strong> by <strong>Pāṇini 1.3.78 (शेषात् कर्तरि परस्मैपदम्)</strong>: <span class="sa">${esc(dh)}</span> has neither an <em>anudātta/ङ्-it</em> (Ātmanepada) nor a <em>svarita/ञ्-it</em> (Ubhayapada) marker in the Dhātupāṭha, so by default it takes Parasmaipada endings (<span class="sa">-ति/-तः/-न्ति</span> → <span class="sa">${esc(lat)}</span>).`;
  }

  function explainGanaRule(card) {
    const g = GANA_INFO[card?.gana];
    if (!g) return `Gaṇa ${card?.gana || "?"}`;
    return `<strong>Gaṇa ${card.gana} · ${g.name}</strong> (vikaraṇa: ${g.vik})`;
  }

  function explainItRule(card) {
    const it = String(card?.it_status || "").toLowerCase();
    if (it.includes("ani")) {
      return `<strong>Aniṭ (अनिट् · Pāṇ. 7.2.10)</strong>: blocks the connecting vowel <span class="sa">-इ-</span> before valādi ārdhadhātuka suffixes (direct <span class="sa">-स्यति/-त/-तुम्</span>).`;
    }
    if (it.includes("ve")) {
      return `<strong>Veṭ (वेट्)</strong>: optionally inserts or omits connecting <span class="sa">-इ-</span> before valādi ārdhadhātuka suffixes.`;
    }
    return `<strong>Seṭ (सेट् · Pāṇ. 7.2.35 आर्धधातुकस्येड् वलादेः)</strong>: inserts the connecting vowel <span class="sa">-इ-</span> before valādi ārdhadhātuka suffixes (e.g. <span class="sa">-इष्यति, -इत, -इतुम्</span>).`;
  }

  function renderDiagnosticBox(whyWrongHtml, whyRightHtml) {
    return `
      <div class="qe-box">
        ${whyWrongHtml ? `<div class="qe-wrong"><span class="qe-lbl">✗ Why your choice is wrong:</span> ${whyWrongHtml}</div>` : ""}
        <div class="qe-right"><span class="qe-lbl">✓ Why the correct answer is right:</span> ${whyRightHtml}</div>
      </div>`;
  }

  function explainDhatuWrong(format, target, chosen, chosenLabel) {
    if (!target) return "";
    let whyWrong = "";
    let whyRight = "";

    if (format === "gana" || format === "gana_pada") {
      // Compare Gaṇa, Pada, and Iṭ specifically!
      const diffs = [];
      if (chosen) {
        if (chosen.gana !== target.gana) {
          const cg = GANA_INFO[chosen.gana]?.name || `Gaṇa ${chosen.gana}`;
          diffs.push(`you picked <strong>Gaṇa ${chosen.gana} (${cg})</strong>, which belongs to roots like <span class="sa">${esc(chosen.dhatu)}</span> (<span class="sa">${esc(chosen.lat_3sg)}</span>) rather than <span class="sa">${esc(target.dhatu)}</span>`);
        }
        if (chosen.pada !== target.pada) {
          diffs.push(`you picked <strong>${padaLabel(chosen.pada)}</strong>, whereas <span class="sa">${esc(target.dhatu)}</span> (<span class="sa">${esc(target.lat_3sg)}</span>) does not take that voice`);
        }
        if (chosen.it_status !== target.it_status) {
          diffs.push(`you picked <strong>${esc(chosen.it_status)}</strong> instead of <strong>${esc(target.it_status)}</strong>`);
        }
      }
      whyWrong = diffs.length
        ? diffs.join("; ") + "."
        : `Your selection (${esc(chosenLabel || "")}) does not match <span class="sa">${esc(target.dhatu)}</span>'s Pāṇinian classification.`;

      whyRight = `<span class="sa">${esc(target.dhatu)}</span> (<span class="sa">${esc(target.lat_3sg)}</span>) is ${explainGanaRule(target)}. ${explainPadaRule(target)} ${explainItRule(target)}`
        + (target.panini_note ? ` <br><em>Note: ${esc(target.panini_note)}</em>` : "");
      return renderDiagnosticBox(whyWrong, whyRight);
    }

    if (format === "lat_form" || format === "form") {
      whyWrong = chosen
        ? `<span class="sa">${esc(chosen.lat_3sg)}</span> is the Laṭ 3rd Sg. of a different root — <span class="sa">${esc(chosen.dhatu)}</span> (${chosen.gana}${chosen.pada}, "${esc(chosen.artha_en)}"), not <span class="sa">${esc(target.dhatu)}</span>.`
        : `Your choice (${esc(chosenLabel || "")}) is not the Laṭ 3rd Sg. of <span class="sa">${esc(target.dhatu)}</span>.`;
      whyRight = `<span class="sa">${esc(target.dhatu)}</span> (${explainGanaRule(target)}) forms <strong class="sa">${esc(target.lat_3sg)}</strong> ("${esc(target.artha_en)}"). ${explainPadaRule(target)}`
        + (target.panini_note ? ` <br><em>Note: ${esc(target.panini_note)}</em>` : "");
      return renderDiagnosticBox(whyWrong, whyRight);
    }

    if (format === "reverse" || format === "cloze") {
      whyWrong = chosen
        ? `<span class="sa">${esc(chosen.dhatu)}</span> (${chosen.gana}${chosen.pada} · <span class="sa">${esc(chosen.lat_3sg)}</span>) actually means <em>"${esc(chosen.artha_en)}"</em> (<span class="sa">${esc(chosen.artha_sa)}</span>), not <em>"${esc(target.artha_en)}"</em>.`
        : `Your choice does not match the meaning/root required here.`;
      whyRight = `<strong class="sa">${esc(target.dhatu)}</strong> (${explainGanaRule(target)} · <span class="sa">${esc(target.lat_3sg)}</span>) means <span class="sa">${esc(target.artha_sa)}</span> — <strong>${esc(target.artha_en)}</strong>. ${explainPadaRule(target)}`;
      return renderDiagnosticBox(whyWrong, whyRight);
    }

    // Default: Dhātu → Meaning (and app.js MCQ Drill)
    whyWrong = chosen
      ? `You chose <strong><span class="sa">${esc(chosen.lat_3sg)}</span> — ${esc(chosen.artha_en)}</strong>, which belongs to <span class="sa">${esc(chosen.dhatu)}</span> (Gaṇa ${chosen.gana}${chosen.pada}, ${esc(chosen.it_status)})`
        + (chosen.dhatu === target.dhatu ? ` — a <strong>homonym root</strong> in a different Gaṇa/Pada!` : `.`)
      : `That meaning belongs to a different Dhātu.`;

    whyRight = `<strong class="sa">${esc(target.dhatu)}</strong> → <strong class="sa">${esc(target.lat_3sg)}</strong> (<span class="sa">${esc(target.artha_sa)}</span> — <strong>${esc(target.artha_en)}</strong>). ${explainGanaRule(target)}. ${explainPadaRule(target)} ${explainItRule(target)}`
      + (target.panini_note ? ` <br><em>Pāṇini note: ${esc(target.panini_note)}</em>` : "");
    return renderDiagnosticBox(whyWrong, whyRight);
  }

  function explainAvyayaWrong(format, target, chosen, chosenLabel) {
    if (!target) return "";
    let whyWrong = "";
    if (format === "category") {
      whyWrong = `You chose <strong>${esc(chosenLabel || "")}</strong>, whereas <span class="sa">${esc(target.avyaya)}</span> (${esc(target.iast)}) functions grammatically under <strong>${esc(target.category_en)}</strong>.`;
    } else if (chosen) {
      whyWrong = `You chose the meaning/entry for <strong class="sa">${esc(chosen.avyaya)}</strong> (${esc(chosen.iast)} · ${esc(chosen.category_en)}): <em>"${esc(chosen.artha_en)}"</em>, not <span class="sa">${esc(target.avyaya)}</span>.`;
    } else {
      whyWrong = `Your choice (${esc(chosenLabel || "")}) belongs to a different Avyaya.`;
    }
    const whyRight = `<strong class="sa">${esc(target.avyaya)}</strong> (${esc(target.iast)}, ${esc(target.category_en)}) is an indeclinable (अव्ययम् · Pāṇ. 1.1.37) meaning <span class="sa">${esc(target.artha_sa)}</span> — <strong>${esc(target.artha_en)}</strong>.`
      + (target.panini_note ? ` <br><em>Pāṇini note: ${esc(target.panini_note)}</em>` : "");
    return renderDiagnosticBox(whyWrong, whyRight);
  }

  function explainGrammarWrong(mod, targetCard, chosenCard, chosenLabel, fallbackExp) {
    let whyWrong = "";
    if (chosenCard) {
      whyWrong = `You selected the rule/entry for <strong class="sa">${esc(chosenCard.head)}</strong> (${esc(chosenCard.iast || "")} · ${esc(chosenCard.category || "")}): <em>"${esc(chosenCard.artha_en)}"</em>.`;
    } else if (chosenLabel) {
      whyWrong = `<strong>${chosenLabel}</strong> does not satisfy the grammatical condition requested by this prompt.`;
    }
    const whyRight = targetCard
      ? `<strong class="sa">${esc(targetCard.head)}</strong> (${esc(targetCard.iast || "")} · ${esc(targetCard.category || "")}): <span class="sa">${esc(targetCard.artha_sa || "")}</span> — <strong>${esc(targetCard.artha_en || "")}</strong>`
        + (targetCard.panini_note ? ` <br><em>Pāṇini rule: ${esc(targetCard.panini_note)}</em>` : "")
      : (fallbackExp || "");
    return renderDiagnosticBox(whyWrong, whyRight);
  }

  function explainParadigmWrong(chosenDetailHtml, correctDetailHtml) {
    return renderDiagnosticBox(chosenDetailHtml, correctDetailHtml);
  }

  window.SastrasvamExplain = {
    explainPadaRule,
    explainGanaRule,
    explainItRule,
    explainDhatuWrong,
    explainAvyayaWrong,
    explainGrammarWrong,
    explainParadigmWrong,
    renderDiagnosticBox,
  };
})();
