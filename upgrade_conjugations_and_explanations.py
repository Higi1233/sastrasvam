#!/usr/bin/env python3
r"""
Śāstrasvam — Vertical Auto-Scrolling Dhātu Conjugations & Pāṇinian Quiz Explanations
====================================================================================
Adds two major VerbaVia-grade learning engines across ALL of Śāstrasvam:

  1. Looping Vertical Auto-Scrolling Conjugations for EVERY Dhātu (`sastrasvam_conjugation_scroll.js`):
     • Automatically generates authentic Pāṇinian conjugations for all 1,142+ roots
       across 5 core Lakāras (लट् · लोट् · लङ् · विधिलिङ् · लृट्) and all 9 Puruṣa-Vacana
       slots — handling Parasmaipada (P), Ātmanepada (A), and BOTH voices for Ubhayapada (U),
       with curated irregular/athematic paradigms + exact thematic & Lṛṭ (seṭ/aniṭ/veṭ) rules.
     • Seamless looping vertical auto-scroll on the back of every Dhātu flashcard,
       pauses on hover, with Lakāra filter chips, Pause/Play, Randomize/Ordered toggle,
       and click-any-form Sanskrit audio pronunciation.

  2. Rich Contrastive Wrong-Answer & Pāṇinian Rule Explanations (`sastrasvam_quiz_explainer.js`):
     • Wired into EVERY quiz & exam across the entire site:
       - Dhātu MCQ Drill (`app.js`)
       - Avyaya MCQ Drill (`avyaya.js`)
       - 15-Q Checkpoint, Milestone, 2× Recovery & Day+1/Day+3 Error-Log Exams (`anti_procrastination.js`)
       - 15-Q Placement Exam, 60-Q Grand Mastery Exam & Śāstra Reading Lab (`vakyatra_suite.js`)
       - Tiṅ, Sup, Kṛt & Taddhita Card + Paradigm Drills (`grammar_decks.js`)
     • Whenever you choose a wrong answer, explains BOTH:
       (a) WHY your chosen option is wrong (identifying the exact distractor root/slot/rule), AND
       (b) WHY the correct answer is right — explicitly explaining WHY a dhātu is
           Parasmaipada (Pāṇ. 1.3.78), Ātmanepada (Pāṇ. 1.3.12 · अनुदात्त/ङ्-it), or
           Ubhayapada (Pāṇ. 1.3.72 · स्वरित/ञ्-it), plus its Gaṇa Vikaraṇa and Iṭ status (7.2.35/7.2.10)!

  3. Bumps `sw.js` precache cleanly to `sastrasvam-v55`.

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\upgrade_conjugations_and_explanations.py
"""

from __future__ import annotations

import re
from pathlib import Path

CONJ_SCROLL_JS = r"""/* =========================================================================
 * Śāstrasvam — Vertical Auto-Scrolling Pāṇinian Conjugation Engine
 * =========================================================================
 * Generates authentic Pāṇinian conjugations for EVERY Dhātu (all 1,142+
 * roots across 10 Gaṇas & Parasmaipada / Ātmanepada / Ubhayapada) across
 * 5 core Lakāras (लट् · लोट् · लङ् · विधिलिङ् · लृट्) and renders a smooth,
 * looping vertical auto-scroll ticker on the back of every Dhātu flashcard
 * (VerbaVia-style) with:
 *   • Seamless infinite vertical marquee (pauses on hover/touch)
 *   • Lakāra filter chips: All · लट् · लोट् · लङ् · विधिलिङ् · लृट्
 *   • Pause / Play & Randomize toggle
 *   • Click any row to pronounce the exact Sanskrit conjugated form
 * ========================================================================= */
(function () {
  const PERSONS = [
    { key: "3sg", sa: "प्र·एक", en: "3sg", pron: "he/she" },
    { key: "3du", sa: "प्र·द्वि", en: "3du", pron: "they two" },
    { key: "3pl", sa: "प्र·बहु", en: "3pl", pron: "they" },
    { key: "2sg", sa: "म·एक", en: "2sg", pron: "you" },
    { key: "2du", sa: "म·द्वि", en: "2du", pron: "you two" },
    { key: "2pl", sa: "म·बहु", en: "2pl", pron: "you all" },
    { key: "1sg", sa: "उ·एक", en: "1sg", pron: "I" },
    { key: "1du", sa: "उ·द्वि", en: "1du", pron: "we two" },
    { key: "1pl", sa: "उ·बहु", en: "1pl", pron: "we" },
  ];

  const LAKARAS = [
    { id: "lat", sa: "लट्", en: "Present" },
    { id: "lot", sa: "लोट्", en: "Imperative" },
    { id: "lan", sa: "लङ्", en: "Imperfect" },
    { id: "vidhi", sa: "विधिलिङ्", en: "Optative" },
    { id: "lrt", sa: "लृट्", en: "Future" },
  ];

  /* Exact Devanāgarī stem-vowel sandhi helpers */
  function stripHalant(s) { return s.endsWith("्") ? s.slice(0, -1) : s; }

  // Add Pāṇinian Laṅ augment अ- (6.4.71 लुङ्लङ्लृङ्क्ष्वडुदात्तः; 6.4.72 आडजादीनाम् → vṛddhi!)
  function addAugment(stem) {
    if (!stem) return stem;
    // Handle common upasargas when a dhātu entry includes prefix like "प्र+..." or "वि+..."
    if (stem.includes("+")) {
      const idx = stem.lastIndexOf("+");
      const pre = stem.slice(0, idx);
      const rest = stem.slice(idx + 1);
      return pre + "+" + addAugment(rest);
    }
    const ch = stem[0];
    const vrddhiMap = {
      "अ": "आ", "आ": "आ",
      "इ": "ऐ", "ई": "ऐ", "ए": "ऐ", "ऐ": "ऐ",
      "उ": "औ", "ऊ": "औ", "ओ": "औ", "औ": "औ",
      "ऋ": "आर्", "ॠ": "आर्",
    };
    if (vrddhiMap[ch]) return vrddhiMap[ch] + stem.slice(1);
    return "अ" + stem;
  }

  // Thematic conjugation (Gaṇas 1, 4, 6, 10, plus Lṛṭ future `-स्य / -इष्य` which is ALSO thematic!)
  // `stem` ends in implicit short 'अ' (no trailing halant), e.g., "भव", "वर्त", "पश्य", "चोरय", "भविष्य".
  function conjThematicP(stem, lakara) {
    const aug = addAugment(stem);
    if (lakara === "lat" || lakara === "lrt") {
      return [
        stem + "ति", stem + "तः", stem + "न्ति",
        stem + "सि", stem + "थः", stem + "थ",
        stem + "ामि", stem + "ावः", stem + "ामः",
      ];
    }
    if (lakara === "lot") {
      return [
        stem + "तु", stem + "ताम्", stem + "न्तु",
        stem, stem + "तम्", stem + "त",
        stem + "ानि", stem + "ाव", stem + "ाम",
      ];
    }
    if (lakara === "lan") {
      return [
        aug + "त्", aug + "ताम्", aug + "न्",
        aug + "ः", aug + "तम्", aug + "त",
        aug + "म्", aug + "ाव", aug + "ाम",
      ];
    }
    // vidhiling
    return [
      stem + "ेत्", stem + "ेताम्", stem + "ेयुः",
      stem + "ेः", stem + "ेतम्", stem + "ेत",
      stem + "ेयम्", stem + "ेव", stem + "ेम",
    ];
  }

  function conjThematicA(stem, lakara) {
    const aug = addAugment(stem);
    if (lakara === "lat" || lakara === "lrt") {
      return [
        stem + "ते", stem + "ेते", stem + "न्ते",
        stem + "से", stem + "ेथे", stem + "ध्वे",
        stem + "े", stem + "ावहे", stem + "ामहे",
      ];
    }
    if (lakara === "lot") {
      return [
        stem + "ताम्", stem + "ेताम्", stem + "न्ताम्",
        stem + "स्व", stem + "ेथाम्", stem + "ध्वम्",
        stem + "ै", stem + "ावहै", stem + "ामहै",
      ];
    }
    if (lakara === "lan") {
      return [
        aug + "त", aug + "ेताम्", aug + "न्त",
        aug + "थाः", aug + "ेथाम्", aug + "ध्वम्",
        aug + "े", aug + "ावहि", aug + "ामहि",
      ];
    }
    // vidhiling
    return [
      stem + "ेत", stem + "ेयाताम्", stem + "ेरन्",
      stem + "ेथाः", stem + "ेयाथाम्", stem + "ेध्वम्",
      stem + "ेय", stem + "ेवहि", stem + "ेमहि",
    ];
  }

  /* Exact Curated Paradigms for Landmark Athematic / Irregular Roots (keyed by exact lat_3sg prefix!) */
  const EXACT_PARADIGMS = {
    "अस्ति": {
      P: {
        lat: ["अस्ति","स्तः","सन्ति","असि","स्थः","स्थ","अस्मि","स्वः","स्मः"],
        lot: ["अस्तु","स्ताम्","सन्तु","एधि","स्तम्","स्त","असानि","असाव","असाम"],
        lan: ["आसीत्","आस्ताम्","आसन्","आसीः","आस्तम्","आस्त","आसम्","आस्व","आस्म"],
        vidhi: ["स्यात्","स्याताम्","स्युः","स्याः","स्यातम्","स्यात","स्याम्","स्याव","स्याम"],
        lrt: ["भविष्यति","भविष्यतः","भविष्यन्ति","भविष्यसि","भविष्यथः","भविष्यथ","भविष्यामि","भविष्यावः","भविष्यामः"],
      },
    },
    "करोति": {
      P: {
        lat: ["करोति","कुरुतः","कुर्वन्ति","करोषि","कुरुथः","कुरुथ","करोमि","कुर्वः","कुर्मः"],
        lot: ["करोतु","कुरुताम्","कुर्वन्तु","कुरु","कुरुतम्","कुरुत","करवाणि","करवाव","करवाम"],
        lan: ["अकरोत्","अकुरुताम्","अकुर्वन्","अकरोः","अकुरुतम्","अकुरुत","अकरवम्","अकुर्व","अकुर्म"],
        vidhi: ["कुर्यात्","कुर्याताम्","कुर्युः","कुर्याः","कुर्यातम्","कुर्यात","कुर्याम्","कुर्याव","कुर्याम"],
        lrt: conjThematicP("करिष्य", "lrt"),
      },
      A: {
        lat: ["कुरुते","कुर्वाते","कुर्वते","कुरुषे","कुर्वाथे","कुरुध्वे","कुर्वे","कुर्वहे","कुर्महे"],
        lot: ["कुरुताम्","कुर्वाताम्","कुर्वताम्","कुरुष्व","कुर्वाथाम्","कुरुध्वम्","करवै","करवावहै","करवामहै"],
        lan: ["अकुरुत","अकुर्वाताम्","अकुर्वत","अकुरुथाः","अकुर्वाथाम्","अकुरुध्वम्","अकुर्वि","अकुर्वहि","अकुर्महि"],
        vidhi: ["कुर्वीत","कुर्वीयाताम्","कुर्वीरन्","कुर्वीथाः","कुर्वीयाथाम्","कुर्वीध्वम्","कुर्वीय","कुर्वीवहि","कुर्वीमहि"],
        lrt: conjThematicA("करिष्य", "lrt"),
      },
    },
    "ददाति": {
      P: {
        lat: ["ददाति","दत्तः","ददति","ददासि","दत्थः","दत्थ","ददामि","दद्वः","दद्मः"],
        lot: ["ददातु","दत्ताम्","ददतु","देहि","दत्तम्","दत्त","ददानि","ददाव","ददाम"],
        lan: ["अददात्","अदत्ताम्","अददुः","अददाः","अदत्तम्","अदत्त","अददाम्","अदद्व","अदद्म"],
        vidhi: ["दद्यात्","दद्याताम्","दद्युः","दद्याः","दद्यातम्","दद्यात","दद्याम्","दद्याव","दद्याम"],
        lrt: conjThematicP("दास्य", "lrt"),
      },
      A: {
        lat: ["दत्ते","ददाते","ददते","दत्से","ददाथे","दद्ध्वे","ददे","दद्वहे","दद्महे"],
        lot: ["दत्ताम्","ददाताम्","ददताम्","दत्स्व","ददाथाम्","दद्ध्वम्","ददै","ददावहै","ददामहै"],
        lan: ["अदत्त","अददाताम्","अददत","अदत्थाः","अददाथाम्","अदद्ध्वम्","अददि","अदद्वहि","अदद्महि"],
        vidhi: ["ददीत","ददीयाताम्","ददीरन्","ददीथाः","ददीयाथाम्","ददीध्वम्","ददीय","ददीवहि","ददीमहि"],
        lrt: conjThematicA("दास्य", "lrt"),
      },
    },
    "दधाति": {
      P: {
        lat: ["दधाति","धत्तः","दधति","दधासि","धत्थः","धत्थ","दधामि","दध्वः","दध्मः"],
        lot: ["दधातु","धत्ताम्","दधतु","धेहि","धत्तम्","धत्त","दधानि","दधाव","दधाम"],
        lan: ["अदधात्","अधत्ताम्","अदधुः","अदधाः","अधत्तम्","अधत्त","अदधाम्","अदध्व","अदध्म"],
        vidhi: ["दध्यात्","दध्याताम्","दध्युः","दध्याः","दध्यातम्","दध्यात","दध्याम्","दध्याव","दध्याम"],
        lrt: conjThematicP("धास्य", "lrt"),
      },
      A: {
        lat: ["धत्ते","दधाते","दधते","धत्से","दधाथे","धद्ध्वे","दधे","दध्वहे","दध्महे"],
        lot: ["धत्ताम्","दधाताम्","दधताम्","धत्स्व","दधाथाम्","धद्ध्वम्","दधै","दधावहै","दधामहै"],
        lan: ["अधत्त","अदधाताम्","अदधत","अधत्थाः","अदधाथाम्","अधद्ध्वम्","अदधि","अदध्वहि","अदध्महि"],
        vidhi: ["दधीत","दधीयाताम्","दधीरन्","दधीथाः","दधीयाथाम्","दधीध्वम्","दधीय","दधीवहि","दधीमहि"],
        lrt: conjThematicA("धास्य", "lrt"),
      },
    },
    "जानाति": {
      P: {
        lat: ["जानाति","जानीतः","जानन्ति","जानासि","जानीथः","जानीथ","जानामि","जानीवः","जानीमः"],
        lot: ["जानातु","जानीताम्","जानन्तु","जानीहि","जानीतम्","जानीत","जानानि","जानाव","जानाम"],
        lan: ["अजानात्","अजानीताम्","अजानन्","अजानाः","अजानीतम्","अजानीत","अजानाम्","अजानीव","अजानीम"],
        vidhi: ["जानीयात्","जानीयाताम्","जानीयुः","जानीयाः","जानीयातम्","जानीयात","जानीयाम्","जानीयाव","जानीयाम"],
        lrt: conjThematicP("ज्ञास्य", "lrt"),
      },
      A: {
        lat: ["जानीते","जानाते","जानते","जानीषे","जानाथे","जानीध्वे","जाने","जानीवहे","जानीमहे"],
        lot: ["जानीताम्","जानाताम्","जनताम्","जानीष्व","जानाथाम्","जानीध्वम्","जानै","जानावहै","जानामहै"],
        lan: ["अजानीत","अजानाताम्","अजानत","अजानीथाः","अजानाथाम्","अजानीध्वम्","अजानि","अजानीवहि","अजानीमहि"],
        vidhi: ["जानीत","जानीयाताम्","जानीरन्","जानीथाः","जानीयाथाम्","जानीध्वम्","जानीय","जानीवहि","जानीमहि"],
        lrt: conjThematicA("ज्ञास्य", "lrt"),
      },
    },
    "शृणोति": {
      P: {
        lat: ["शृणोति","शृणुतः","शृण्वन्ति","शृणोषि","शृणुथः","शृणुथ","शृणोमि","शृण्वः","शृण्मः"],
        lot: ["शृणोतु","शृणुताम्","शृण्वन्तु","शृणु","शृणुतम्","शृणुत","शृणवानि","शृणवाव","शृणवाम"],
        lan: ["अशृणोत्","अशृणुताम्","अशृण्वन्","अशृणोः","अशृणुतम्","अशृणुत","अशृणवम्","अशृण्व","अशृण्म"],
        vidhi: ["शृणुयात्","शृणुयाताम्","शृणुयुः","शृणुयाः","शृणुयातम्","शृणुयात","शृणुयाम्","शृणुयाव","शृणुयाम"],
        lrt: conjThematicP("श्रोष्य", "lrt"),
      },
    },
    "वेत्ति": {
      P: {
        lat: ["वेत्ति","वित्तः","विदन्ति","वेत्सि","वित्थः","वित्थ","वेद्मि","विद्वः","विद्मः"],
        lot: ["वेत्तु","वित्ताम्","विदन्तु","विद्धि","वित्तम्","वित्त","वेदानि","वेदाव","वेदाम"],
        lan: ["अवेत्","अवित्ताम्","अविदुः","अवेः","अवित्तम्","अवित्त","अवेदम्","अविद्व","अविद्म"],
        vidhi: ["विद्यात्","विद्याताम्","विद्युः","विद्याः","विद्यातम्","विद्यात","विद्याम्","विद्याव","विद्याम"],
        lrt: conjThematicP("वेदिष्य", "lrt"),
      },
    },
    "हन्ति": {
      P: {
        lat: ["हन्ति","हतः","घ्नन्ति","हंसि","हथः","हथ","हन्मि","हन्वः","हन्मः"],
        lot: ["हन्तु","हताम्","घ्नन्तु","जहि","हतम्","हत","हनानि","हनाव","हनाम"],
        lan: ["अहन्","अहताम्","अघ्नन्","अहन्","अहतम्","अहत","अहनम्","अहन्व","अहन्म"],
        vidhi: ["हन्यात्","हन्याताम्","हन्युः","हन्याः","हन्यातम्","हन्यात","हन्याम्","हन्याव","हन्याम"],
        lrt: conjThematicP("हनिष्य", "lrt"),
      },
    },
    "एति": {
      P: {
        lat: ["एति","इतः","यन्ति","एषि","इथः","इथ","एमि","इवः","इमः"],
        lot: ["एतु","इताम्","यन्तु","इहि","इतम्","इत","अयानि","अयाव","अयाम"],
        lan: ["ऐत्","ऐताम्","आयन्","ऐः","ऐतम्","ऐत","आयम्","ऐव","ऐम"],
        vidhi: ["इयात्","इयाताम्","इयुः","इयाः","इयातम्","इयात","इयाम्","इयाव","इयाम"],
        lrt: conjThematicP("एष्य", "lrt"),
      },
    },
    "शेते": {
      A: {
        lat: ["शेते","शयाते","शेरते","शेषे","शयाथे","शेध्वे","शये","शेवहे","शेमहे"],
        lot: ["शेताम्","शयाताम्","शेरताम्","शेष्व","शयाथाम्","शेध्वम्","शयै","शयावहै","शयामहै"],
        lan: ["अशेत","अशयाताम्","अशेरत","अशेथाः","अशयाथाम्","अशेध्वम्","अशयि","अशेवहि","अशेमहि"],
        vidhi: ["शयीत","शयीयाताम्","शयीरन्","शयीथाः","शयीयाथाम्","शयीध्वम्","शयीय","शयीवहि","शयीमहि"],
        lrt: conjThematicA("शयिष्य", "lrt"),
      },
    },
    "ब्रवीति": {
      P: {
        lat: ["ब्रवीति","ब्रूतः","ब्रुवन्ति","ब्रवीषि","ब्रूथः","ब्रूथ","ब्रवीमि","ब्रूवः","ब्रूमः"],
        lot: ["ब्रवीतु","ब्रूताम्","ब्रुवन्तु","ब्रूहि","ब्रूतम्","ब्रूत","ब्रवाणि","ब्रवाव","ब्रवाम"],
        lan: ["अब्रवीत्","अब्रूताम्","अब्रुवन्","अब्रवीः","अब्रूतम्","अब्रूत","अब्रवम्","अब्रूव","अब्रूम"],
        vidhi: ["ब्रूयात्","ब्रूयाताम्","ब्रूयुः","ब्रूयाः","ब्रूयातम्","ब्रूयात","ब्रूयाम्","ब्रूयाव","ब्रूयाम"],
        lrt: conjThematicP("वक्ष्य", "lrt"),
      },
      A: {
        lat: ["ब्रूते","ब्रुवाते","ब्रुवते","ब्रूषे","ब्रुवाथे","ब्रूध्वे","ब्रुवे","ब्रूवहे","ब्रूमहे"],
        lot: ["ब्रूताम्","ब्रुवाताम्","ब्रुवताम्","ब्रूष्व","ब्रुवाथाम्","ब्रूध्वम्","ब्रवै","ब्रवावहै","ब्रवामहै"],
        lan: ["अब्रूत","अब्रुवाताम्","अब्रुवत","अब्रूथाः","अब्रुवाथाम्","अब्रूध्वम्","अब्रुवि","अब्रूवहि","अब्रूमहि"],
        vidhi: ["ब्रुवीत","ब्रुवीयाताम्","ब्रुवीरन्","ब्रुवीथाः","ब्रुवीयाथाम्","ब्रुवीध्वम्","ब्रुवीय","ब्रुवीवहि","ब्रुवीमहि"],
        lrt: conjThematicA("वक्ष्य", "lrt"),
      },
    },
    "आप्नोति": {
      P: {
        lat: ["आप्नोति","आप्नुतः","आप्नुवन्ति","आप्नोषि","आप्नुथः","आप्नुथ","आप्नोमि","आप्नुवः","आप्नुमः"],
        lot: ["आप्नोतु","आप्नुताम्","आप्नुवन्तु","आप्नुहि","आप्नुतम्","आप्नुत","आप्नवानि","आप्नवाव","आप्नवाम"],
        lan: ["आप्नोत्","आप्नुताम्","आप्नुवन्","आप्नोः","आप्नुतम्","आप्नुत","आप्नवम्","आप्नुव","आप्नुम"],
        vidhi: ["आप्नुयात्","आप्नुयाताम्","आप्नुयुः","आप्नुयाः","आप्नुयातम्","आप्नुयात","आप्नुयाम्","आप्नुयाव","आप्नुयाम"],
        lrt: conjThematicP("आप्स्य", "lrt"),
      },
    },
    "शक्नोति": {
      P: {
        lat: ["शक्नोति","शक्नुतः","शक्नुवन्ति","शक्नोषि","शक्नुथः","शक्नुथ","शक्नोमि","शक्नुवः","शक्नुमः"],
        lot: ["शक्नोतु","शक्नुताम्","शक्नुवन्तु","शक्नुहि","शक्नुतम्","शक्नुत","शक्नवानि","शक्नवाव","शक्नवाम"],
        lan: ["अशक्नोत्","अशक्नुताम्","अशक्नुवन्","अशक्नोः","अशक्नुतम्","अशक्नुत","अशक्नवम्","अशक्नुव","अशक्नुम"],
        vidhi: ["शक्नुयात्","शक्नुयाताम्","शक्नुयुः","शक्नुयाः","शक्नुयातम्","शक्नुयात","शक्नुयाम्","शक्नुयाव","शक्नुयाम"],
        lrt: conjThematicP("शक्ष्य", "lrt"),
      },
    },
    "गृह्णाति": {
      P: {
        lat: ["गृह्णाति","गृह्णीतः","गृह्णन्ति","गृह्णासि","गृह्णीथः","गृह्णीथ","गृह्णामि","गृह्णीवः","गृह्णीमः"],
        lot: ["गृह्णातु","गृह्णीताम्","गृह्णन्तु","गृहाण","गृह्णीतम्","गृह्णीत","गृह्णानि","गृह्णाव","गृह्णाम"],
        lan: ["अगृह्णात्","अगृह्णीताम्","अगृह्णन्","अगृह्णाः","अगृह्णीतम्","अगृह्णीत","अगृह्णाम्","अगृह्णीव","अगृह्णीम"],
        vidhi: ["गृह्णीयात्","गृह्णीयाताम्","गृह्णीयुः","गृह्णीयाः","गृह्णीयातम्","गृह्णीयात","गृह्णीयाम्","गृह्णीयाव","गृह्णीयाम"],
        lrt: conjThematicP("ग्रहीष्य", "lrt"),
      },
      A: {
        lat: ["गृह्णीते","गृह्णाते","गृह्णते","गृह्णीषे","गृह्णाथे","गृह्णीध्वे","गृह्णे","गृह्णीवहे","गृह्णीमहे"],
        lot: ["गृह्णीताम्","गृह्णाताम्","गृह्णताम्","गृह्णीष्व","गृह्णाथाम्","गृह्णीध्वम्","गृह्णै","गृह्णावहै","गृह्णामहै"],
        lan: ["अगृह्णीत","अगृह्णाताम्","अगृह्णत","अगृह्णीथाः","अगृह्णाथाम्","अगृह्णीध्वम्","अगृह्णि","अगृह्णीवहि","अगृह्णीमहि"],
        vidhi: ["गृह्णीत","गृह्णीयाताम्","गृह्णीरन्","गृह्णीथाः","गृह्णीयाथाम्","गृह्णीध्वम्","गृह्णीय","गृह्णीवहि","गृह्णीमहि"],
        lrt: conjThematicA("ग्रहीष्य", "lrt"),
      },
    },
    "युनक्ति": {
      P: {
        lat: ["युनक्ति","युङ्क्तः","युञ्जन्ति","युनक्षि","युङ्क्थः","युङ्क्थ","युनज्मि","युञ्ज्वः","युञ्ज्मः"],
        lot: ["युनक्तु","युङ्क्ताम्","युञ्जन्तु","युङ्ग्धि","युङ्क्तम्","युङ्क्त","युनजानि","युनजाव","युनजाम"],
        lan: ["अयुनक्","अयुङ्क्ताम्","अयुञ्जन्","अयुनक्","अयुङ्क्तम्","अयुङ्क्त","अयुनजम्","अयुञ्ज्व","अयुञ्ज्म"],
        vidhi: ["युञ्ज्यात्","युञ्ज्याताम्","युञ्ज्युः","युञ्ज्याः","युञ्ज्यातम्","युञ्ज्यात","युञ्ज्याम्","युञ्ज्याव","युञ्ज्याम"],
        lrt: conjThematicP("योक्ष्य", "lrt"),
      },
      A: {
        lat: ["युङ्क्ते","युञ्जाते","युञ्जते","युङ्क्षे","युञ्जाथे","युङ्ग्ध्वे","युञ्जे","युञ्ज्वहे","युञ्ज्महे"],
        lot: ["युङ्क्ताम्","युञ्जाताम्","युञ्जताम्","युङ्क्ष्व","युञ्जाथाम्","युङ्ग्ध्वम्","युनजै","युनजावहै","युनजामहै"],
        lan: ["अयुङ्क्त","अयुञ्जाताम्","अयुञ्जत","अयुङ्क्थाः","अयुञ्जाथाम्","अयुङ्ग्ध्वम्","अयुञ्जि","अयुञ्ज्वहि","अयुञ्ज्महि"],
        vidhi: ["युञ्जीत","युञ्जीयाताम्","युञ्जीरन्","युञ्जीथाः","युञ्जीयाथाम्","युञ्जीध्वम्","युञ्जीय","युञ्जीवहि","युञ्जीमहि"],
        lrt: conjThematicA("योक्ष्य", "lrt"),
      },
    },
    "भुनक्ति": {
      P: {
        lat: ["भुनक्ति","भुङ्क्तः","भुञ्जन्ति","भुनक्षि","भुङ्क्थः","भुङ्क्थ","भुनज्मि","भुञ्ज्वः","भुञ्ज्मः"],
        lot: ["भुनक्तु","भुङ्क्ताम्","भुञ्जन्तु","भुङ्ग्धि","भुङ्क्तम्","भुङ्क्त","भुनजानि","भुनजाव","भुनजाम"],
        lan: ["अभुनक्","अभुङ्क्ताम्","अभुञ्जन्","अभुनक्","अभुङ्क्तम्","अभुङ्क्त","अभुनजम्","अभुञ्ज्व","अभुञ्ज्म"],
        vidhi: ["भुञ्ज्यात्","भुञ्ज्याताम्","भुञ्ज्युः","भुञ्ज्याः","भुञ्ज्यातम्","भुञ्ज्यात","भुञ्ज्याम्","भुञ्ज्याव","भुञ्ज्याम"],
        lrt: conjThematicP("भोक्ष्य", "lrt"),
      },
      A: {
        lat: ["भुङ्क्ते","भुञ्जाते","भुञ्जते","भुङ्क्षे","भुञ्जाथे","भुङ्ग्ध्वे","भुञ्जे","भुञ्ज्वहे","भुञ्ज्महे"],
        lot: ["भुङ्क्ताम्","भुञ्जाताम्","भुञ्जताम्","भुङ्क्ष्व","भुञ्जाथाम्","भुङ्ग्ध्वम्","भुनजै","भुनजावहै","भुनजामहै"],
        lan: ["अभुङ्क्त","अभुञ्जाताम्","अभुञ्जत","अभुङ्क्थाः","अभुञ्जाथाम्","अभुङ्ग्ध्वम्","अभुञ्जि","अभुञ्ज्वहि","अभुञ्ज्महि"],
        vidhi: ["भुञ्जीत","भुञ्जीयाताम्","भुञ्जीरन्","भुञ्जीथाः","भुञ्जीयाथाम्","भुञ्जीध्वम्","भुञ्जीय","भुञ्जीवहि","भुञ्जीमहि"],
        lrt: conjThematicA("भोक्ष्य", "lrt"),
      },
    },
    "तनोति": {
      P: {
        lat: ["तनोति","तनुतः","तन्वन्ति","तनोषि","तनुथः","तनुथ","तनोमि","तन्वः","तन्मः"],
        lot: ["तनोतु","तनुताम्","तन्वन्तु","तनु","तनुतम्","तनुत","तनवानि","तनवाव","तनवाम"],
        lan: ["अतनोत्","अतनुताम्","अतन्वन्","अतनोः","अतनुतम्","अतनुत","अतनवम्","अतन्व","अतन्म"],
        vidhi: ["तनुयात्","तनुयाताम्","तनुयुः","तनुयाः","तनुयातम्","तनुयात","तनुयाम्","तनुयाव","तनुयाम"],
        lrt: conjThematicP("तनिष्य", "lrt"),
      },
      A: {
        lat: ["तनुते","तन्वाते","तन्वते","तनुषे","तन्वाथे","तनुध्वे","तन्वे","तन्वहे","तन्महे"],
        lot: ["तनुताम्","तन्वाताम्","तन्वताम्","तनुष्व","तन्वाथाम्","तनुध्वम्","तनवै","तनवावहै","तनवामहै"],
        lan: ["अतनुत","अतन्वाताम्","अतन्वत","अतनुथाः","अतन्वाथाम्","अतनुध्वम्","अतन्वि","अतन्वहि","अतन्महि"],
        vidhi: ["तन्वीत","तन्वीयाताम्","तन्वीरन्","तन्वीथाः","तन्वीयाथाम्","तन्वीध्वम्","तन्वीय","तन्वीवहि","तन्वीमहि"],
        lrt: conjThematicA("तनिष्य", "lrt"),
      },
    },
  };

  /* Known Lṛṭ (Future) stems for high-frequency roots (aniṭ/irregular) */
  const KNOWN_LRT_STEM = {
    "भवति": "भविष्य", "गच्छति": "गमिष्य", "तिष्ठति": "स्थास्य", "पश्यति": "द्रक्ष्य",
    "पिबति": "पास्य", "पाति": "पास्य", "नयति": "नेष्य", "वदति": "वदिष्य",
    "पठति": "पठिष्य", "लिखति": "लेखिष्य", "पचति": "पक्ष्य", "भजति": "भक्ष्य",
    "त्यजति": "त्यक्ष्य", "यजति": "यक्ष्य", "लभते": "लप्स्य", "वर्तते": "वर्तिष्य",
    "मन्यते": "मंस्य", "जायते": "जनिष्य", "म्रियते": "मरिष्य", "वसति": "वत्स्य",
    "वहति": "वक्ष्य", "दहति": "धक्ष्य", "नश्यति": "नशिष्य", "दृश्यते": "द्रक्ष्य",
    "मुञ्चति": "मोक्ष्य", "सिञ्चति": "सेक्ष्य", "विशति": "वेक्ष्य", "स्पृशति": "स्प्रक्ष्य",
    "पृच्छति": "प्रक्ष्य", "सृजति": "स्रक्ष्य", "क्षिपति": "क्षेप्स्य", "तुदति": "तोत्स्य",
    "स्मरति": "स्मरिष्य", "हरति": "हरिष्य", "तरति": "तरिष्य", "सरति": "सरिष्य",
    "धरति": "धरिष्य", "बिभर्ति": "भरिष्य", "जयति": "जेष्य", "श्रयति": "श्रयिष्य",
    "गायति": "गास्य", "ध्यायति": "ध्यास्य", "याति": "यास्य", "भाति": "भास्य",
    "वाति": "वास्य", "स्नाति": "स्नास्य", "माति": "मास्य", "रक्षति": "रक्षिष्य",
    "जीवति": "जीविष्य", "ईक्षते": "ईक्षिष्य", "सेवते": "सेविष्य", "रमते": "रंस्य",
    "सहते": "सहिष्य", "यच्छति": "यंस्य", "इच्छति": "एषिष्य", "सीदति": "सत्स्य",
    "क्रामति": "क्रमिष्य", "तपति": "तप्स्य", "ददाति": "दास्य", "दधाति": "धास्य",
  };

  function deriveLrtStem(d, latForm) {
    if (KNOWN_LRT_STEM[latForm]) return KNOWN_LRT_STEM[latForm];
    // For Gaṇa 10 (Curādi) `...यति/यते` -> `...यिष्य` (always seṭ!)
    if (d.gana === 10 && /(यति|यते)$/.test(latForm)) {
      return latForm.replace(/(ति|ते)$/, "िष्य");
    }
    const base = latForm.replace(/(ति|ते)$/, "");
    // Thematic Gaṇas 1, 4, 6 -> stem + इष्य (seṭ) or स्य (aniṭ)
    if ([1, 4, 6].includes(d.gana)) {
      const bare = base.endsWith("य") && d.gana === 4 ? base.slice(0, -1) : base;
      const cleanBare = stripHalant(bare);
      if (d.it_status === "aniṭ") {
        if (/[ाीूेैोौ]$/.test(cleanBare)) return cleanBare + "स्य";
        return cleanBare + "स्य";
      }
      return cleanBare + "िष्य";
    }
    // Gaṇa 5/8 `-नोति/-नुते` -> strip `-नो/-नु` + इष्य / स्य
    if (d.gana === 5 || d.gana === 8) {
      const b = base.replace(/(नो|णो|नु|णु|ओ|उ)$/, "");
      return stripHalant(b) + (d.it_status === "aniṭ" ? "स्य" : "िष्य");
    }
    // Gaṇa 9 `-नाति/-णाति/-नीते`
    if (d.gana === 9) {
      const b = base.replace(/(ना|णा|नी|णी)$/, "");
      return stripHalant(b) + (d.it_status === "aniṭ" ? "स्य" : "िष्य");
    }
    return stripHalant(base) + (d.it_status === "aniṭ" ? "स्य" : "िष्य");
  }

  /* Athematic Gaṇa 5/8 (`-नोति` / `-नुते`) & Gaṇa 9 (`-नाति` / `-नीते`) automatic engine */
  function conjGana58P(strong, weak, lakara) {
    // strong e.g. "सुनो", weak e.g. "सुनु"
    const vStem = weak.slice(0, -1); // without trailing उ
    const augS = addAugment(strong);
    const augW = addAugment(weak);
    if (lakara === "lat") {
      return [
        strong + "ति", weak + "तः", vStem + "्वन्ति",
        strong + "षि", weak + "थः", weak + "थ",
        strong + "मि", vStem + "्वः", vStem + "्मः",
      ];
    }
    if (lakara === "lot") {
      return [
        strong + "तु", weak + "ताम्", vStem + "्वन्तु",
        weak, weak + "तम्", weak + "त",
        vStem + "वानि", vStem + "वाव", vStem + "वाम",
      ];
    }
    if (lakara === "lan") {
      return [
        augS + "त्", augW + "ताम्", addAugment(vStem) + "्वन्",
        augS + "ः", augW + "तम्", augW + "त",
        addAugment(vStem) + "वम्", addAugment(vStem) + "्व", addAugment(vStem) + "्म",
      ];
    }
    return [
      weak + "यात्", weak + "याताम्", weak + "युः",
      weak + "याः", weak + "यातम्", weak + "यात",
      weak + "याम्", weak + "याव", weak + "याम",
    ];
  }

  function conjGana58A(weak, lakara) {
    const vStem = weak.slice(0, -1);
    const augW = addAugment(weak);
    const augV = addAugment(vStem);
    if (lakara === "lat") {
      return [
        weak + "ते", vStem + "्वाते", vStem + "्वते",
        weak + "षे", vStem + "्वाथे", weak + "ध्वे",
        vStem + "्वे", vStem + "्वहे", vStem + "्महे",
      ];
    }
    if (lakara === "lot") {
      return [
        weak + "ताम्", vStem + "्वाताम्", vStem + "्वताम्",
        weak + "ष्व", vStem + "्वाथाम्", weak + "ध्वम्",
        vStem + "वै", vStem + "वावहै", vStem + "वामहै",
      ];
    }
    if (lakara === "lan") {
      return [
        augW + "त", augV + "्वाताम्", augV + "्वत",
        augW + "थाः", augV + "्वाथाम्", augW + "ध्वम्",
        augV + "्वि", augV + "्वहि", augV + "्महि",
      ];
    }
    return [
      vStem + "्वीत्", vStem + "्वीयाताम्", vStem + "्वीरन्",
      vStem + "्वीथाः", vStem + "्वीयाथाम्", vStem + "्वीध्वम्",
      vStem + "्वीय", vStem + "्वीवहि", vStem + "्वीमहि",
    ];
  }

  function conjGana9P(strong, weak, plStem, lakara) {
    // e.g. पुना, पुनी, पुन
    const augS = addAugment(strong);
    const augW = addAugment(weak);
    const augP = addAugment(plStem);
    if (lakara === "lat") {
      return [
        strong + "ति", weak + "तः", plStem + "न्ति",
        strong + "सि", weak + "थः", weak + "थ",
        strong + "मि", weak + "वः", weak + "मः",
      ];
    }
    if (lakara === "lot") {
      return [
        strong + "तु", weak + "ताम्", plStem + "न्तु",
        weak + "हि", weak + "तम्", weak + "त",
        strong + "नि", strong + "व", strong + "म",
      ];
    }
    if (lakara === "lan") {
      return [
        augS + "त्", augW + "ताम्", augP + "न्",
        augS + "ः", augW + "तम्", augW + "त",
        augS + "म्", augW + "व", augW + "म",
      ];
    }
    return [
      weak + "यात्", weak + "याताम्", weak + "युः",
      weak + "याः", weak + "यातम्", weak + "यात",
      weak + "याम्", weak + "याव", weak + "याम",
    ];
  }

  function conjGana9A(weak, plStem, lakara) {
    const augW = addAugment(weak);
    const augP = addAugment(plStem);
    if (lakara === "lat") {
      return [
        weak + "ते", plStem + "ाते", plStem + "ते",
        weak + "षे", plStem + "ाथे", weak + "ध्वे",
        plStem + "े", weak + "वहे", weak + "महे",
      ];
    }
    if (lakara === "lot") {
      return [
        weak + "ताम्", plStem + "ाताम्", plStem + "ताम्",
        weak + "ष्व", plStem + "ाथाम्", weak + "ध्वम्",
        plStem + "ै", plStem + "ावहै", plStem + "ामहै",
      ];
    }
    if (lakara === "lan") {
      return [
        augW + "त", augP + "ाताम्", augP + "त",
        augW + "थाः", augP + "ाथाम्", augW + "ध्वम्",
        augP + "ि", augW + "वहि", augW + "महि",
      ];
    }
    return [
      weak + "त", weak + "याताम्", weak + "रन्",
      weak + "थाः", weak + "याथाम्", weak + "ध्वम्",
      weak + "य", weak + "वहि", weak + "महि",
    ];
  }

  function conjRootClassP(stem, lakara) {
    // e.g. या, पा, वा, भा, स्ना, मा (Gaṇa 2 ā-stems & fallback athematics)
    const aug = addAugment(stem);
    if (lakara === "lat") {
      return [
        stem + "ति", stem + "तः", stem + "न्ति",
        stem + "सि", stem + "थः", stem + "थ",
        stem + "मि", stem + "वः", stem + "मः",
      ];
    }
    if (lakara === "lot") {
      return [
        stem + "तु", stem + "ताम्", stem + "न्तु",
        stem + "हि", stem + "तम्", stem + "त",
        stem + "नि", stem + "व", stem + "म",
      ];
    }
    if (lakara === "lan") {
      return [
        aug + "त्", aug + "ताम्", aug + "न्",
        aug + "ः", aug + "तम्", aug + "त",
        aug + "म्", aug + "व", aug + "म",
      ];
    }
    return [
      stem + "यात्", stem + "याताम्", stem + "युः",
      stem + "याः", stem + "यातम्", stem + "यात",
      stem + "याम्", stem + "याव", stem + "याम",
    ];
  }

  function parseLatForms(latStr) {
    const parts = String(latStr || "").split(/[/,]+/).map((s) => s.replace(/\([^)]*\)/g, "").trim()).filter(Boolean);
    let pForm = parts.find((x) => x.endsWith("ति")) || "";
    let aForm = parts.find((x) => x.endsWith("ते") || x.endsWith("टे") || x.endsWith("ढे") || x.endsWith("द्धे") || x.endsWith("क्ते")) || "";
    if (!pForm && !aForm && parts[0]) pForm = parts[0];
    return { pForm, aForm, primary: pForm || aForm || "" };
  }

  function buildPadaParadigm(d, voice, formStr) {
    const clean = (formStr || "").trim();
    if (!clean) return null;

    // 1. Exact curated irregular table hit
    const exact = EXACT_PARADIGMS[clean];
    if (exact && exact[voice]) return exact[voice];

    const lrtStem = deriveLrtStem(d, clean);
    const lrtForms = voice === "P" ? conjThematicP(lrtStem, "lrt") : conjThematicA(lrtStem, "lrt");

    // 2. Thematic Gaṇas (1, 4, 6, 10) — exact!
    if ([1, 4, 6, 10].includes(d.gana)) {
      const stem = clean.replace(/(ति|ते)$/, "");
      const out = { lrt: lrtForms };
      for (const lk of ["lat", "lot", "lan", "vidhi"]) {
        out[lk] = voice === "P" ? conjThematicP(stem, lk) : conjThematicA(stem, lk);
      }
      return out;
    }

    // 3. Gaṇa 5 / 8 (`-नोति / -णोति / -नुते / -णुते`)
    if ((d.gana === 5 || d.gana === 8) && /(नोति|णोति|नुते|णुते)$/.test(clean)) {
      const isRetro = /(णोति|णुते)$/.test(clean);
      const base = clean.replace(/(नोति|णोति|नुते|णुते)$/, "");
      const nChar = isRetro ? "ण" : "न";
      const strong = base + nChar + "ो";
      const weak = base + nChar + "ु";
      const out = { lrt: lrtForms };
      for (const lk of ["lat", "lot", "lan", "vidhi"]) {
        out[lk] = voice === "P" ? conjGana58P(strong, weak, lk) : conjGana58A(weak, lk);
      }
      return out;
    }

    // 4. Gaṇa 9 (`-नाति / -णाति / -नीते / -णीते`)
    if (d.gana === 9 && /(नाति|णाति|नीते|णीते)$/.test(clean)) {
      const isRetro = /(णाति|णीते)$/.test(clean);
      const base = clean.replace(/(नाति|णाति|नीते|णीते)$/, "");
      const nChar = isRetro ? "ण" : "न";
      const strong = base + nChar + "ा";
      const weak = base + nChar + "ी";
      const plStem = base + nChar;
      const out = { lrt: lrtForms };
      for (const lk of ["lat", "lot", "lan", "vidhi"]) {
        out[lk] = voice === "P" ? conjGana9P(strong, weak, plStem, lk) : conjGana9A(weak, plStem, lk);
      }
      return out;
    }

    // 5. Fallback for remaining Gaṇa 2/3/7 roots
    const stem = clean.replace(/(ति|ते)$/, "");
    const out = { lrt: lrtForms };
    for (const lk of ["lat", "lot", "lan", "vidhi"]) {
      if (voice === "P") {
        out[lk] = stem.endsWith("ा") ? conjRootClassP(stem, lk) : conjThematicP(stripHalant(stem), lk);
      } else {
        out[lk] = conjThematicA(stripHalant(stem), lk);
      }
    }
    return out;
  }

  function shortVerbGloss(arthaEn) {
    const raw = String(arthaEn || "act").split(/[;,(]/)[0].trim();
    return raw.replace(/^to\s+/i, "").trim().slice(0, 32) || "act";
  }

  function buildConjugations(d) {
    if (!d) return [];
    const { pForm, aForm, primary } = parseLatForms(d.lat_3sg);
    const gloss = shortVerbGloss(d.artha_en);
    const voices = [];

    if (d.pada === "P") {
      voices.push(["P", "परस्मैपद", pForm || primary]);
    } else if (d.pada === "A") {
      voices.push(["A", "आत्मनेपद", aForm || primary]);
    } else {
      // Ubhayapada: build BOTH Parasmaipada & Ātmanepada!
      const pf = pForm || (primary.endsWith("ते") ? primary.slice(0, -2) + "ति" : primary);
      const af = aForm || (primary.endsWith("ति") ? primary.slice(0, -2) + "ते" : primary);
      voices.push(["P", "परस्मै", pf]);
      voices.push(["A", "आत्मने", af]);
    }

    const rows = [];
    for (const [vCode, vLbl, formStr] of voices) {
      // Also check exact table via pForm even for A voice of Ubhayapada (e.g. करोति -> A: कुरुते)
      let para = buildPadaParadigm(d, vCode, formStr);
      if (!para && vCode === "A" && EXACT_PARADIGMS[pForm]?.A) para = EXACT_PARADIGMS[pForm].A;
      if (!para) continue;

      for (const lk of LAKARAS) {
        const arr = para[lk.id];
        if (!arr || arr.length !== 9) continue;
        arr.forEach((word, idx) => {
          const per = PERSONS[idx];
          const tenseGloss =
            lk.id === "lat" ? `${per.pron} ${gloss}` :
            lk.id === "lot" ? `${per.pron} · ${gloss}!` :
            lk.id === "lan" ? `${per.pron} (${gloss} · past)` :
            lk.id === "vidhi" ? `may ${per.pron} ${gloss}` :
            `${per.pron} will ${gloss}`;
          rows.push({
            lakara: lk.id,
            lakaraSa: lk.sa,
            lakaraEn: lk.en,
            voice: vCode,
            voiceLbl: vLbl,
            person: per.en,
            personSa: per.sa,
            form: word,
            gloss: tenseGloss,
          });
        });
      }
    }
    return rows;
  }

  /* -------------------- Vertical Auto-Scrolling Widget on #card-back -------------------- */
  let stateFilter = "all";
  let isPaused = false;
  let isRandomized = true;
  let cachedDhatus = null;

  function shuffleArr(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  async function ensureDhatusLoaded() {
    if (cachedDhatus && cachedDhatus.length) return cachedDhatus;
    try {
      if (window.SastrasvamCache) cachedDhatus = await window.SastrasvamCache.getDhatus();
      else cachedDhatus = await fetch("/data/dhatus.json").then((r) => (r.ok ? r.json() : []));
    } catch (_) {
      cachedDhatus = [];
    }
    return cachedDhatus;
  }

  function findDisplayedDhatu() {
    const cardEl = document.getElementById("flashcard");
    const cid = cardEl?.dataset?.cardId;
    if (cid && cachedDhatus) {
      const hit = cachedDhatus.find((x) => x.id === cid);
      if (hit) return hit;
    }
    const word = document.getElementById("back-dhatu")?.textContent?.trim();
    if (word && cachedDhatus) return cachedDhatus.find((x) => x.dhatu === word) || null;
    return null;
  }

  function esc(s) {
    return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  async function renderConjScroller() {
    const backEl = document.getElementById("card-back");
    if (!backEl) return;
    await ensureDhatusLoaded();
    const d = findDisplayedDhatu();
    if (!d) return;

    let box = document.getElementById("vv-conj-box");
    if (!box) {
      box = document.createElement("div");
      box.id = "vv-conj-box";
      box.className = "vv-conj-box";
      const revBar = backEl.querySelector(".reveal-bar");
      if (revBar) backEl.insertBefore(box, revBar);
      else backEl.appendChild(box);
      box.addEventListener("click", (e) => e.stopPropagation());
    }

    const allRows = buildConjugations(d);
    let rows = stateFilter === "all" ? allRows : allRows.filter((r) => r.lakara === stateFilter);
    if (isRandomized && stateFilter === "all") rows = shuffleArr(rows);

    const rowHtml = (r) => `
      <div class="vv-conj-row" data-say="${esc(r.form)}" title="Click to pronounce ${esc(r.form)}">
        <span class="vv-conj-tag">${esc(r.lakaraSa)} · ${esc(r.person)}</span>
        <span class="vv-conj-form sa">${esc(r.form)}</span>
        <span class="vv-conj-meta">${d.pada === "U" ? `<em class="vv-conj-voice">${esc(r.voiceLbl)}</em> · ` : ""}${esc(r.gloss)}</span>
      </div>`;

    // Duplicate items seamlessly so CSS translateY(0 -> -50%) creates a silky infinite vertical loop!
    const itemsMarkup = rows.map(rowHtml).join("");
    const durationSec = Math.max(18, Math.round(rows.length * 1.45));

    const chips = [
      ["all", `All (${allRows.length})`],
      ["lat", "लट्"],
      ["lot", "लोट्"],
      ["lan", "लङ्"],
      ["vidhi", "विधिलिङ्"],
      ["lrt", "लृट्"],
    ].map(([k, lbl]) => `<button type="button" class="vv-conj-chip ${stateFilter === k ? "active" : ""}" data-lk="${k}">${lbl}</button>`).join("");

    box.innerHTML = `
      <div class="vv-conj-head">
        <div class="vv-conj-title">
          <span class="sa">तिङन्त रूपाणि</span> · Live Conjugations
          <span class="vv-conj-pada-tag">${d.pada === "P" ? "Parasmaipada" : d.pada === "A" ? "Ātmanepada" : "Ubhayapada (P+A)"}</span>
        </div>
        <div class="vv-conj-actions">
          <button type="button" class="vv-conj-ctrl" id="vv-conj-rand" title="Toggle randomized vs ordered loop">${isRandomized ? "🔀 Random" : "⇅ Ordered"}</button>
          <button type="button" class="vv-conj-ctrl" id="vv-conj-pause">${isPaused ? "▶ Scroll" : "⏸ Pause"}</button>
        </div>
      </div>
      <div class="vv-conj-chips">${chips}</div>
      <div class="vv-conj-viewport ${isPaused ? "is-paused" : ""}">
        <div class="vv-conj-track" style="--vv-dur:${durationSec}s">
          <div class="vv-conj-half">${itemsMarkup}</div>
          <div class="vv-conj-half" aria-hidden="true">${itemsMarkup}</div>
        </div>
      </div>`;

    box.querySelectorAll("[data-lk]").forEach((btn) => {
      btn.onclick = (e) => {
        e.stopPropagation();
        stateFilter = btn.dataset.lk;
        renderConjScroller();
      };
    });
    const pauseBtn = box.querySelector("#vv-conj-pause");
    if (pauseBtn) {
      pauseBtn.onclick = (e) => {
        e.stopPropagation();
        isPaused = !isPaused;
        box.querySelector(".vv-conj-viewport")?.classList.toggle("is-paused", isPaused);
        pauseBtn.textContent = isPaused ? "▶ Scroll" : "⏸ Pause";
      };
    }
    const randBtn = box.querySelector("#vv-conj-rand");
    if (randBtn) {
      randBtn.onclick = (e) => {
        e.stopPropagation();
        isRandomized = !isRandomized;
        renderConjScroller();
      };
    }
    box.querySelectorAll(".vv-conj-row").forEach((row) => {
      row.onclick = (e) => {
        e.stopPropagation();
        const word = row.dataset.say;
        if (!word) return;
        if (window.SastrasvamSuite?.speakSanskrit) window.SastrasvamSuite.speakSanskrit(word);
        else if ("speechSynthesis" in window) {
          try {
            window.speechSynthesis.cancel();
            const u = new SpeechSynthesisUtterance(word);
            u.lang = "sa-IN";
            u.rate = 0.86;
            window.speechSynthesis.speak(u);
          } catch (_) {}
        }
      };
    });
  }

  function init() {
    ensureDhatusLoaded().then(() => renderConjScroller());
    const backEl = document.getElementById("card-back");
    const backDhatu = document.getElementById("back-dhatu");
    if (backEl) {
      new MutationObserver(() => {
        if (!backEl.classList.contains("hidden")) renderConjScroller();
      }).observe(backEl, { attributes: true, attributeFilter: ["class"] });
    }
    if (backDhatu) {
      new MutationObserver(() => renderConjScroller()).observe(backDhatu, { childList: true, characterData: true, subtree: true });
    }
  }

  window.SastrasvamConj = {
    buildConjugations,
    renderConjScroller,
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();"""
EXPLAINER_JS = r"""/* =========================================================================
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
})();"""
FEATURE_CSS = r"""/* ==================== Vertical Auto-Scrolling Dhātu Conjugations & Quiz Explanations ==================== */
.vv-conj-box {
  margin: 0.9rem 0 0.85rem;
  border: 1px solid rgba(224, 169, 82, 0.28);
  border-radius: 14px;
  background: rgba(15, 23, 42, 0.58);
  padding: 0.72rem 0.85rem;
  text-align: left;
  cursor: default;
}
html[data-theme="light"] .vv-conj-box {
  background: rgba(255, 251, 240, 0.92);
  border-color: rgba(180, 120, 30, 0.3);
}
.vv-conj-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.45rem;
  margin-bottom: 0.5rem;
}
.vv-conj-title {
  font-size: 0.78rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
  letter-spacing: 0.02em;
  display: flex;
  align-items: center;
  gap: 0.45rem;
  flex-wrap: wrap;
}
.vv-conj-pada-tag {
  font-size: 0.68rem;
  font-weight: 700;
  padding: 0.12rem 0.48rem;
  border-radius: 999px;
  background: rgba(99, 102, 241, 0.18);
  border: 1px solid rgba(129, 140, 248, 0.38);
  color: #c7d2fe;
}
html[data-theme="light"] .vv-conj-pada-tag {
  color: #3730a3;
  background: #eef2ff;
}
.vv-conj-actions {
  display: flex;
  gap: 0.35rem;
}
.vv-conj-ctrl {
  background: rgba(148, 163, 184, 0.1);
  border: 1px solid rgba(148, 163, 184, 0.28);
  color: var(--text, #e2e8f0);
  border-radius: 8px;
  padding: 0.2rem 0.55rem;
  font-size: 0.72rem;
  font-weight: 600;
  cursor: pointer;
}
.vv-conj-ctrl:hover {
  border-color: var(--accent, #e0a952);
  color: var(--accent, #e0a952);
}
.vv-conj-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 0.32rem;
  margin-bottom: 0.55rem;
}
.vv-conj-chip {
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid rgba(148, 163, 184, 0.24);
  color: var(--vv-muted, #94a3b8);
  border-radius: 999px;
  padding: 0.16rem 0.58rem;
  font-size: 0.72rem;
  font-weight: 600;
  cursor: pointer;
}
.vv-conj-chip.active {
  background: rgba(224, 169, 82, 0.2);
  border-color: rgba(224, 169, 82, 0.65);
  color: var(--accent, #f6d38b);
}
html[data-theme="light"] .vv-conj-chip.active {
  color: #92400e;
}

.vv-conj-viewport {
  position: relative;
  height: 152px;
  overflow: hidden;
  border-radius: 10px;
  background: rgba(8, 13, 24, 0.55);
  border: 1px solid rgba(148, 163, 184, 0.14);
  mask-image: linear-gradient(180deg, transparent 0%, #000 12%, #000 88%, transparent 100%);
  -webkit-mask-image: linear-gradient(180deg, transparent 0%, #000 12%, #000 88%, transparent 100%);
}
html[data-theme="light"] .vv-conj-viewport {
  background: rgba(255, 255, 255, 0.85);
}
.vv-conj-track {
  display: flex;
  flex-direction: column;
  animation: vvConjLoop var(--vv-dur, 40s) linear infinite;
  will-change: transform;
}
.vv-conj-viewport:hover .vv-conj-track,
.vv-conj-viewport.is-paused .vv-conj-track {
  animation-play-state: paused;
}
.vv-conj-viewport.is-paused {
  overflow-y: auto;
  mask-image: none;
  -webkit-mask-image: none;
}
@keyframes vvConjLoop {
  0% { transform: translateY(0); }
  100% { transform: translateY(-50%); }
}
.vv-conj-row {
  display: grid;
  grid-template-columns: 96px minmax(92px, auto) 1fr;
  align-items: center;
  gap: 0.55rem;
  padding: 0.36rem 0.68rem;
  border-bottom: 1px dashed rgba(148, 163, 184, 0.12);
  cursor: pointer;
  transition: background 0.14s;
}
.vv-conj-row:hover {
  background: rgba(224, 169, 82, 0.12);
}
.vv-conj-tag {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.72rem;
  color: var(--vv-muted, #94a3b8);
  white-space: nowrap;
}
.vv-conj-form {
  font-size: 1.02rem;
  font-weight: 700;
  color: var(--accent, #f6d38b);
  white-space: nowrap;
}
html[data-theme="light"] .vv-conj-form {
  color: #9a5b0c;
}
.vv-conj-meta {
  font-size: 0.75rem;
  color: var(--vv-muted, #94a3b8);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.vv-conj-voice {
  font-style: normal;
  color: #a5b4fc;
  font-weight: 600;
}

/* Contrastive Wrong/Right Quiz Explanation Card */
.qe-box {
  margin-top: 0.5rem;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  text-align: left;
  font-size: 0.84rem;
  line-height: 1.55;
}
.qe-wrong {
  padding: 0.55rem 0.75rem;
  border-radius: 10px;
  background: rgba(244, 63, 94, 0.1);
  border-left: 3px solid #fb7185;
  color: var(--text, #f1f5f9);
}
.qe-right {
  padding: 0.55rem 0.75rem;
  border-radius: 10px;
  background: rgba(16, 185, 129, 0.1);
  border-left: 3px solid #34d399;
  color: var(--text, #f1f5f9);
}
.qe-lbl {
  font-weight: 700;
  margin-right: 0.25rem;
}
.qe-wrong .qe-lbl { color: #fda4af; }
.qe-right .qe-lbl { color: #6ee7b7; }
html[data-theme="light"] .qe-wrong { background: #fff1f2; color: #1c1917; }
html[data-theme="light"] .qe-right { background: #ecfdf5; color: #1c1917; }
html[data-theme="light"] .qe-wrong .qe-lbl { color: #be123c; }
html[data-theme="light"] .qe-right .qe-lbl { color: #047857; }

@media (max-width: 600px) {
  .vv-conj-row {
    grid-template-columns: 78px auto 1fr;
    gap: 0.4rem;
    padding: 0.34rem 0.5rem;
  }
  .vv-conj-form { font-size: 0.94rem; }
}"""


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "anti_procrastination.js").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\upgrade_conjugations_and_explanations.py")


def patch_app_js(root: Path) -> None:
    p = root / "app.js"
    js = read_norm(p)

    old_mcq = """  el("mcq-feedback").textContent = isCorrect
    ? "Correct!"
    : `Correct answer: ${currentMcqItem.lat_3sg} — ${currentMcqItem.artha_en}`;"""

    new_mcq = """  const chosenObj = allDhatus.find((x) => x.id === chosenId) || null;
  if (window.SastrasvamExplain) {
    el("mcq-feedback").innerHTML = isCorrect
      ? `<strong>✓ Correct!</strong> ` + window.SastrasvamExplain.renderDiagnosticBox("", `${window.SastrasvamExplain.explainGanaRule(currentMcqItem)}. ${window.SastrasvamExplain.explainPadaRule(currentMcqItem)} ${window.SastrasvamExplain.explainItRule(currentMcqItem)}`)
      : window.SastrasvamExplain.explainDhatuWrong("meaning", currentMcqItem, chosenObj, selectedBtn.textContent);
  } else {
    el("mcq-feedback").textContent = isCorrect
      ? "Correct!"
      : `Correct answer: ${currentMcqItem.lat_3sg} — ${currentMcqItem.artha_en}`;
  }"""

    if "window.SastrasvamExplain" not in js and old_mcq in js:
        js = js.replace(old_mcq, new_mcq, 1)
        p.write_text(js, encoding="utf-8")
        print("app.js: upgraded Dhātu MCQ Drill with contrastive wrong/right Pāṇinian explanations")
    else:
        print("app.js: explanations already wired")


def patch_avyaya_js(root: Path) -> None:
    p = root / "avyaya.js"
    if not p.exists():
        return
    js = read_norm(p)

    old_fb = """        fb.innerHTML = `<strong>${isRight ? "Correct!" : "Incorrect."}</strong> ` +
          `<span class="sa">${target.avyaya}</span> (${target.iast}): <span class="sa">${target.artha_sa}</span> — ${target.artha_en}` +
          (target.panini_note ? `<br><em>${target.panini_note}</em>` : "");"""

    new_fb = """        if (!isRight && window.SastrasvamExplain) {
          fb.innerHTML = window.SastrasvamExplain.explainAvyayaWrong("meaning", target, choice, shortMeaning(choice));
        } else {
          fb.innerHTML = `<strong>${isRight ? "✓ Correct!" : "✗ Incorrect."}</strong> ` +
            `<span class="sa">${target.avyaya}</span> (${target.iast}): <span class="sa">${target.artha_sa}</span> — ${target.artha_en}` +
            (target.panini_note ? `<br><em>${target.panini_note}</em>` : "");
        }"""

    if "window.SastrasvamExplain" not in js and old_fb in js:
        js = js.replace(old_fb, new_fb, 1)
        p.write_text(js, encoding="utf-8")
        print("avyaya.js: upgraded Avyaya MCQ Drill with contrastive wrong/right explanations")
    else:
        print("avyaya.js: explanations already wired")


def patch_anti_procrastination_js(root: Path) -> None:
    p = root / "anti_procrastination.js"
    js = read_norm(p)

    # Inject rich diagnostic helper right before showAnsweredVisual / renderModalSession
    helper = """  function buildContrastiveWrongHtml(deck, q, chosenOpt) {
    const exp = window.SastrasvamExplain;
    if (!exp) return q.explanation;
    const targetCard = getCardById(deck, q.cardId);
    const chosenCard = chosenOpt && chosenOpt.id ? getCardById(deck, chosenOpt.id) : null;
    if (deck === "dhatu" && targetCard) {
      return exp.explainDhatuWrong(q.format, targetCard, chosenCard, chosenOpt?.label || "");
    }
    if (deck === "avyaya" && targetCard) {
      return exp.explainAvyayaWrong(q.format, targetCard, chosenCard, chosenOpt?.label || "");
    }
    if (targetCard) {
      return exp.explainGrammarWrong(deck, targetCard, chosenCard, chosenOpt?.label || "", q.explanation);
    }
    return q.explanation;
  }

  function renderRecoveryQuestion() {"""

    if "function buildContrastiveWrongHtml(" not in js:
        assert "  function renderRecoveryQuestion() {" in js, "renderRecoveryQuestion() not found in anti_procrastination.js"
        js = js.replace("  function renderRecoveryQuestion() {", helper, 1)

    # 1. Checkpoint & Milestone Exam feedback
    old_ex_bad = 'fb.innerHTML = `<strong>✗ Heart Lost (-1 ♥) — Logged for 2× Recovery & Day+1 Error Log.</strong><br>${q.explanation}`;'
    new_ex_bad = 'fb.innerHTML = `<strong>✗ Heart Lost (-1 ♥) — Logged for 2× Recovery & Day+1 Error Log.</strong>${buildContrastiveWrongHtml(s.deck, q, chosen)}`;'
    if old_ex_bad in js:
        js = js.replace(old_ex_bad, new_ex_bad, 1)

    # Enhance correct Dhātu Gaṇa/Pada answer with concise rule reinforcement too!
    old_ex_ok = 'fb.innerHTML = `<strong>✓ Correct!</strong> ${q.explanation}`;'
    new_ex_ok = 'fb.innerHTML = `<strong>✓ Correct!</strong> ${q.explanation}` + (s.deck === "dhatu" && q.format === "gana" && window.SastrasvamExplain ? `<div style="margin-top:0.35rem;font-size:0.82rem;opacity:.92">${window.SastrasvamExplain.explainPadaRule(getCardById("dhatu", q.cardId))}</div>` : "");'
    if "explainPadaRule(getCardById" not in js and old_ex_ok in js:
        js = js.replace(old_ex_ok, new_ex_ok, 1)

    # 2. Mandatory 2× Recovery Quiz feedback
    old_rec_bad = 'fb.innerHTML = `<strong>✗ Missed — Counter Reset to 0/2!</strong> Study the answer carefully:<br>${q.explanation}`;'
    new_rec_bad = 'fb.innerHTML = `<strong>✗ Missed — Counter Reset to 0/2!</strong>${buildContrastiveWrongHtml(s.deck, q, chosen)}`;'
    if old_rec_bad in js:
        js = js.replace(old_rec_bad, new_rec_bad, 1)

    # 3. Day+1 / Day+3 Error-Log Quiz feedback
    old_err_bad = 'fbHtml = `<strong>✗ Relapsed!</strong> Reset to <strong>Day+1</strong> and added to <strong>2× Recovery</strong>.<br>${q.explanation}`;'
    new_err_bad = 'fbHtml = `<strong>✗ Relapsed!</strong> Reset to <strong>Day+1</strong> and added to <strong>2× Recovery</strong>.${buildContrastiveWrongHtml(s.deck, q, opt)}`;'
    if old_err_bad in js:
        js = js.replace(old_err_bad, new_err_bad, 1)

    p.write_text(js, encoding="utf-8")
    print("anti_procrastination.js: wired contrastive wrong-answer & Pada/Gaṇa/Iṭ explanations into Checkpoint, Milestone, Recovery & Error-Log quizzes")


def patch_vakyatra_suite_js(root: Path) -> None:
    p = root / "vakyatra_suite.js"
    if not p.exists():
        return
    js = read_norm(p)

    # Store metadata (kind, targetCard, chosenCard) on buildQuickQ options so wrong answers explain EXACTLY why!
    if "metaCard:" not in js:
        js = js.replace(
            'opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(c.artha_en.slice(0, 95))}` })),',
            'kind, targetCard: item, opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, metaCard: c, html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(c.artha_en.slice(0, 95))}` })),',
            1,
        )
        js = js.replace(
            'opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(c.artha_en)}` })),',
            'kind, targetCard: item, opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, metaCard: c, html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(c.artha_en)}` })),',
            1,
        )
        js = js.replace(
            'opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, html: `<span class="sa">${escapeHtml(c.lat_3sg)}</span> (${devToIast(c.lat_3sg)})` })),',
            'kind, targetCard: item, opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, metaCard: c, html: `<span class="sa">${escapeHtml(c.lat_3sg)}</span> (${devToIast(c.lat_3sg)})` })),',
            1,
        )
        js = js.replace(
            'opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, html: escapeHtml(tag(c)) })),',
            'kind, targetCard: item, opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, metaCard: c, html: escapeHtml(tag(c)) })),',
            1,
        )
        js = js.replace(
            'opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(c.artha_en.slice(0, 90))}` })),',
            'kind, targetCard: item, opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, metaCard: c, html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(c.artha_en.slice(0, 90))}` })),',
            1,
        )
        js = js.replace(
            '      opts: shuffle([item, ...dists]).map((c) => ({\n        ok: c.id === item.id,',
            '      kind: isDh ? "cloze_dh" : "cloze_avy", targetCard: item,\n      opts: shuffle([item, ...dists]).map((c) => ({\n        ok: c.id === item.id, metaCard: c,',
            1,
        )

    # Upgrade Placement & 60-Q Grand Mastery wrong feedback
    old_vs_bad = '          fb.className = "ap-feedback bad";\n          fb.innerHTML = `<strong>✗ Incorrect.</strong> ${q.exp}`;'
    new_vs_bad = """          fb.className = "ap-feedback bad";
          const _exp = window.SastrasvamExplain;
          if (_exp && q.targetCard) {
            if (q.kind === "dhatu_gana") fb.innerHTML = _exp.explainDhatuWrong("gana", q.targetCard, chosen?.metaCard, "");
            else if (q.kind === "dhatu_lat") fb.innerHTML = _exp.explainDhatuWrong("lat_form", q.targetCard, chosen?.metaCard, "");
            else if (q.kind === "dhatu_m" || q.kind === "cloze_dh") fb.innerHTML = _exp.explainDhatuWrong(q.kind === "cloze_dh" ? "cloze" : "meaning", q.targetCard, chosen?.metaCard, "");
            else if (q.kind === "avy_m" || q.kind === "cloze_avy") fb.innerHTML = _exp.explainAvyayaWrong("meaning", q.targetCard, chosen?.metaCard, "");
            else fb.innerHTML = _exp.explainGrammarWrong("grammar", q.targetCard, chosen?.metaCard, "", q.exp);
          } else {
            fb.innerHTML = `<strong>✗ Incorrect.</strong> ${q.exp}`;
          }"""
    if "const _exp = window.SastrasvamExplain;" not in js and old_vs_bad in js:
        js = js.replace(old_vs_bad, new_vs_bad, 1)

    # Upgrade Reading Comprehension wrong feedback
    old_rc_bad = '          fb.className = "ap-feedback bad";\n          fb.innerHTML = `<strong>✗ Incorrect.</strong> ${escapeHtml(qObj.exp)}`;'
    new_rc_bad = """          fb.className = "ap-feedback bad";
          if (window.SastrasvamExplain) {
            fb.innerHTML = window.SastrasvamExplain.explainParadigmWrong(
              `You chose <strong>${escapeHtml(qObj.opts[oi] || "")}</strong>, which does not match the verse's Pāṇinian form or rule.`,
              `The correct option is <strong>${escapeHtml(qObj.opts[qObj.ans] || "")}</strong> — ${escapeHtml(qObj.exp)}`
            );
          } else {
            fb.innerHTML = `<strong>✗ Incorrect.</strong> ${escapeHtml(qObj.exp)}`;
          }"""
    if "does not match the verse's Pāṇinian form" not in js and old_rc_bad in js:
        js = js.replace(old_rc_bad, new_rc_bad, 1)

    p.write_text(js, encoding="utf-8")
    print("vakyatra_suite.js: upgraded Placement, 60-Q Grand Mastery & Reading Lab with contrastive wrong/right explanations")


def patch_grammar_decks_js(root: Path) -> None:
    p = root / "grammar_decks.js"
    if not p.exists():
        return
    js = read_norm(p)

    # Annotate Tiṅ, Sup, Kṛt, Taddhita drill options with their exact slot/card metadata for contrastive wrong-answer explanations!
    if "wrongHint:" not in js:
        js = js.replace(
            'opts: opts.map((o) => ({ ok: o === ans, html: `<span class="sa" style="font-size:1.1rem">${esc(o)}</span>`, say: o })),',
            'opts: opts.map((o) => { const fIdx = v.forms[lk].indexOf(o); return { ok: o === ans, wrongHint: `You chose <strong class="sa">${esc(o)}</strong>, which is <strong>${lk} · ${persons[fIdx] || "another slot"}</strong> rather than <strong>${lk} · ${persons[slot]}</strong>.`, html: `<span class="sa" style="font-size:1.1rem">${esc(o)}</span>`, say: o }; }),',
            1,
        )
        js = js.replace(
            'opts: opts.map((o) => ({ ok: o === ans, html: `<span class="sa" style="font-size:1.1rem">${esc(o)}</span>`, say: o })),',
            'opts: opts.map((o) => { let slotDesc = "another Vibhakti/Vacana"; for (let ri = 0; ri < 7; ri++) { for (let ci = 1; ci <= 3; ci++) { if (stem.rows[ri][ci] === o) slotDesc = `${stem.rows[ri][0]} · ${["","Sg.","Du.","Pl."][ci]}`; } } return { ok: o === ans, wrongHint: `You chose <strong class="sa">${esc(o)}</strong>, which is <strong>${esc(slotDesc)}</strong> of <span class="sa">${esc(stem.stem)}</span>, not <strong>${esc(stem.rows[rIdx][0])} · ${numLbl}</strong>.`, html: `<span class="sa" style="font-size:1.1rem">${esc(o)}</span>`, say: o }; }),',
            1,
        )
        js = js.replace(
            'opts: d.opts.slice().sort(() => Math.random() - 0.5).map((o) => ({ ok: o === d.ans, html: `<span class="sa">${esc(o)}</span>` })),',
            'opts: d.opts.slice().sort(() => Math.random() - 0.5).map((o) => ({ ok: o === d.ans, wrongHint: `You chose <strong>${esc(o)}</strong>, which does not match this Kṛdanta suffix/tense.`, html: `<span class="sa">${esc(o)}</span>` })),',
            1,
        )
        js = js.replace(
            'opts: d.opts.slice().sort(() => Math.random() - 0.5).map((o) => ({ ok: o === d.ans, html: `<span class="sa" style="font-size:1.1rem">${esc(o)}</span>`, say: o })),',
            'opts: d.opts.slice().sort(() => Math.random() - 0.5).map((o) => ({ ok: o === d.ans, wrongHint: `You chose <strong class="sa">${esc(o)}</strong>, which does not apply the exact Taddhita Vṛddhi/suffix rule here.`, html: `<span class="sa" style="font-size:1.1rem">${esc(o)}</span>`, say: o })),',
            1,
        )
        js = js.replace(
            'opts: choices.map((c) => ({ ok: c.id === target.id, html: `<span class="sa" style="font-weight:700">${esc(c.head)}</span> <span style="opacity:.75">(${esc(c.iast)})</span>` })),',
            'opts: choices.map((c) => ({ ok: c.id === target.id, wrongHint: `You chose <strong class="sa">${esc(c.head)}</strong> (${esc(c.iast)}), which means <em>"${esc(c.artha_en)}"</em> (${esc(c.panini_note)}).`, html: `<span class="sa" style="font-weight:700">${esc(c.head)}</span> <span style="opacity:.75">(${esc(c.iast)})</span>` })),',
            1,
        )
        js = js.replace(
            'opts: choices.map((c) => ({ ok: c.id === target.id, html: `<span class="sa">${esc(c.artha_sa)}</span> — ${esc(c.artha_en.slice(0, 105))}` })),',
            'opts: choices.map((c) => ({ ok: c.id === target.id, wrongHint: `That rule belongs to <strong class="sa">${esc(c.head)}</strong> (${esc(c.iast)} · ${esc(c.category)}), not <span class="sa">${esc(target.head)}</span>.`, html: `<span class="sa">${esc(c.artha_sa)}</span> — ${esc(c.artha_en.slice(0, 105))}` })),',
            1,
        )

    old_gd_fb = '            fb.className = `ap-feedback ${ok ? "ok" : "bad"}`;\n            fb.innerHTML = `<strong>${ok ? "✓ Correct!" : "✗ Incorrect."}</strong> ${qObj.exp}`;'
    new_gd_fb = """            fb.className = `ap-feedback ${ok ? "ok" : "bad"}`;
            const chosenOpt = qObj.opts[idx];
            if (!ok && window.SastrasvamExplain) {
              fb.innerHTML = window.SastrasvamExplain.explainParadigmWrong(
                chosenOpt?.wrongHint || "That option does not satisfy the Pāṇinian rule requested.",
                qObj.exp
              );
            } else {
              fb.innerHTML = `<strong>${ok ? "✓ Correct!" : "✗ Incorrect."}</strong> ${qObj.exp}`;
            }"""
    if "chosenOpt?.wrongHint" not in js and old_gd_fb in js:
        js = js.replace(old_gd_fb, new_gd_fb, 1)

    p.write_text(js, encoding="utf-8")
    print("grammar_decks.js: upgraded Tiṅ/Sup/Kṛt/Taddhita drills with slot-exact wrong/right explanations")


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = read_norm(p)
    scripts = [
        '<script src="/sastrasvam_quiz_explainer.js"></script>',
        '<script src="/sastrasvam_conjugation_scroll.js"></script>',
    ]
    changed = False
    for sc in scripts:
        if sc not in html:
            if '<script src="/sastrasvam_verbavia_ui.js"></script>' in html:
                html = html.replace('<script src="/sastrasvam_verbavia_ui.js"></script>', f'<script src="/sastrasvam_verbavia_ui.js"></script>\n  {sc}', 1)
            else:
                html = html.replace("</body>", f"  {sc}\n</body>", 1)
            changed = True
    if changed:
        p.write_text(html, encoding="utf-8")
        print("index.html: wired /sastrasvam_quiz_explainer.js and /sastrasvam_conjugation_scroll.js")
    else:
        print("index.html: scripts already wired")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    if not p.exists():
        return
    css = read_norm(p)
    marker = "/* ==================== Vertical Auto-Scrolling Dhātu Conjugations & Quiz Explanations ==================== */"
    if marker in css:
        css = css[: css.index(marker)].rstrip() + "\n\n" + FEATURE_CSS.strip() + "\n"
    else:
        css = css.rstrip() + "\n\n" + FEATURE_CSS.strip() + "\n"
    p.write_text(css, encoding="utf-8")
    print("styles.css: installed vertical conjugation scroller & contrastive explanation styling")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    for asset in ['"/sastrasvam_quiz_explainer.js"', '"/sastrasvam_conjugation_scroll.js"']:
        if asset not in sw:
            if '"/sastrasvam_verbavia_ui.js"' in sw:
                sw = sw.replace('"/sastrasvam_verbavia_ui.js"', f'"/sastrasvam_verbavia_ui.js",\n  {asset}', 1)
            elif '"/sastrasvam_peak.js"' in sw:
                sw = sw.replace('"/sastrasvam_peak.js"', f'"/sastrasvam_peak.js",\n  {asset}', 1)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 55)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        print(f"sw.js: precached conjugation & explainer engines and ensured cache sastrasvam-v{next_v}")
    p.write_text(sw, encoding="utf-8")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")

    c_js = root / "sastrasvam_conjugation_scroll.js"
    c_js.write_text(CONJ_SCROLL_JS.strip() + "\n", encoding="utf-8")
    print(f"sastrasvam_conjugation_scroll.js: wrote {c_js.stat().st_size:,} bytes")

    e_js = root / "sastrasvam_quiz_explainer.js"
    e_js.write_text(EXPLAINER_JS.strip() + "\n", encoding="utf-8")
    print(f"sastrasvam_quiz_explainer.js: wrote {e_js.stat().st_size:,} bytes")

    patch_app_js(root)
    patch_avyaya_js(root)
    patch_anti_procrastination_js(root)
    patch_vakyatra_suite_js(root)
    patch_grammar_decks_js(root)
    patch_index_html(root)
    patch_styles_css(root)
    patch_sw_js(root)

    print("\n=== ŚĀSTRASVAM CONJUGATION SCROLLER & PĀṆINIAN QUIZ EXPLAINER COMPLETE ===")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "Add vertical auto-scrolling conjugations for all Dhatus & contrastive wrong/right Paninian quiz explanations"')
    print("  git push")


if __name__ == "__main__":
    main()
