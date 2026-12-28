#!/usr/bin/env python3
r"""
Śāstrasvam — Phase 2 Expansion: Interactive Pāṇinian Sandhi Workbench (/sandhi)
===============================================================================
Adds the `/sandhi` module seamlessly into Śāstrasvam:
  1. Complete Laghusiddhāntakaumudī Sandhi Engine (`sastrasvam_sandhi.js`):
     • 22 core Pāṇinian Sandhi rules across Svara (8), Vyañjana/Hal (9), and
       Visarga (5) with 65 authentic classical & scriptural examples.
     • Tab 1: Sandhi-Viccheda (Split Lab) — split fused words into Word 1 + Word 2.
     • Tab 2: Sandhi-Yojana (Join Lab) — fuse Word 1 + Word 2 under exact rules.
     • Both tabs support MCQ (4 smart distractors) AND Active Typed Recall
       (type in IAST or Harvard-Kyoto with live Devanāgarī conversion!).
     • Tab 3: 22-Rule Pāṇinian Matrix with formulas, clickable audio examples,
       and 1-click "Drill (N) →" per individual sūtra.
     • Contrastive wrong-vs-right diagnostic feedback with full Prakriyā trace.
  2. Clean Navigation & Offline Support:
     • Adds `Sandhi` tab to `.module-nav` in `index.html`.
     • Registers `/sandhi` in `app.js`.
     • Precaches `/sastrasvam_sandhi.js` and bumps `sw.js` to `sastrasvam-v60`.

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\install_phase2_sandhi_lab.py
"""

from __future__ import annotations

import re
from pathlib import Path

SANDHI_JS = r"""/* =========================================================================
 * Śāstrasvam — Phase 2: Interactive Pāṇinian Sandhi Workbench (/sandhi)
 * =========================================================================
 * Closes the #1 reading bottleneck in Sanskrit with 3 interactive labs:
 *   • Tab 1: Sandhi-Viccheda (Split Lab) — Split fused words into Word 1 + Word 2
 *     with MCQ or Active IAST→Devanāgarī Typed Production mode!
 *   • Tab 2: Sandhi-Yojana (Join Lab) — Fuse Word 1 + Word 2 under exact
 *     Svara, Vyañjana, and Visarga rules (MCQ or Active Typed mode!).
 *   • Tab 3: Pāṇinian Sūtra Matrix — Complete 22-rule Laghusiddhāntakaumudī
 *     reference with formulas, audio examples, and 1-click "Drill this Rule".
 *   • Every wrong answer shows a rich contrastive diagnostic explaining WHY
 *     your answer fails & the step-by-step Pāṇinian Prakriyā trace.
 * ========================================================================= */
(function () {
  const RULES = [
  {
    "id": "svara_dirgha",
    "branch": "Svara",
    "branch_sa": "स्वरसन्धिः",
    "name": "Savarṇa-Dīrgha",
    "name_sa": "सवर्णदीर्घः",
    "sutra": "अकः सवर्णे दीर्घः (Pāṇ. 6.1.101)",
    "formula": "अ/आ + अ/आ → आ · इ/ई + इ/ई → ई · उ/ऊ + उ/ऊ → ऊ · ऋ + ऋ → ॠ",
    "rule": "When a simple vowel (अक्: अ, इ, उ, ऋ, ऌ) is followed by a homogeneous (सवर्ण) vowel, both merge into a single long vowel."
  },
  {
    "id": "svara_guna",
    "branch": "Svara",
    "branch_sa": "स्वरसन्धिः",
    "name": "Guṇa Sandhi",
    "name_sa": "गुणसन्धिः",
    "sutra": "आद्गुणः (Pāṇ. 6.1.87) · उरण् रपरः (1.1.51)",
    "formula": "अ/आ + इ/ई → ए · + उ/ऊ → ओ · + ऋ/ॠ → अर् · + ऌ → अल्",
    "rule": "When अ or आ is followed by a dissimilar simple vowel (इ, उ, ऋ, ऌ), both combine into the corresponding Guṇa substitute (ए, ओ, अर्, अल्)."
  },
  {
    "id": "svara_vrddhi",
    "branch": "Svara",
    "branch_sa": "स्वरसन्धिः",
    "name": "Vṛddhi Sandhi",
    "name_sa": "वृद्धिसन्धिः",
    "sutra": "वृद्धिरेचि (Pāṇ. 6.1.88)",
    "formula": "अ/आ + ए/ऐ → ऐ · अ/आ + ओ/औ → औ",
    "rule": "When अ or आ is followed by a diphthong (एच्: ए, ऐ, ओ, औ), both coalesce into the Vṛddhi vowel (ऐ or औ)."
  },
  {
    "id": "svara_yan",
    "branch": "Svara",
    "branch_sa": "स्वरसन्धिः",
    "name": "Yaṇ Sandhi",
    "name_sa": "यण्सन्धिः",
    "sutra": "इको यणचि (Pāṇ. 6.1.77)",
    "formula": "इ/ई → य् · उ/ऊ → व् · ऋ/ॠ → र् · ऌ → ल् (before dissimilar vowel)",
    "rule": "When इक् (इ, उ, ऋ, ऌ) is followed by a dissimilar vowel (अच्), the first vowel turns into its semivowel (यण्: य्, व्, र्, ल्)."
  },
  {
    "id": "svara_ayadi",
    "branch": "Svara",
    "branch_sa": "स्वरसन्धिः",
    "name": "Ayādi Sandhi",
    "name_sa": "अयादिसन्धिः",
    "sutra": "एचोऽयवायावः (Pāṇ. 6.1.78)",
    "formula": "ए → अय् · ओ → अव् · ऐ → आय् · औ → आव् (before any vowel)",
    "rule": "When एच् (ए, ओ, ऐ, औ) is followed by any vowel, it transforms respectively into अय्, अव्, आय्, or आव्."
  },
  {
    "id": "svara_purvarupa",
    "branch": "Svara",
    "branch_sa": "स्वरसन्धिः",
    "name": "Pūrvarūpa Sandhi",
    "name_sa": "पूर्वरूपसन्धिः",
    "sutra": "एङः पदान्तादति (Pāṇ. 6.1.109)",
    "formula": "पदान्त ए/ओ + अ → एऽ / ओऽ (Avagraha absorbs initial अ)",
    "rule": "When word-final ए or ओ is followed by short अ, the अ merges into the preceding vowel (marked by Avagraha ऽ)."
  },
  {
    "id": "svara_pararupa",
    "branch": "Svara",
    "branch_sa": "स्वरसन्धिः",
    "name": "Pararūpa Sandhi",
    "name_sa": "पररूपसन्धिः",
    "sutra": "एङि पररूपम् (Pāṇ. 6.1.94)",
    "formula": "अ-ending Upasarga + verb starting with ए/ओ → ए / ओ (overrides Vṛddhi)",
    "rule": "When an upasarga ending in short अ (प्र, उप, अव) precedes a verbal root starting with ए or ओ, the following vowel replaces both (blocking Vṛddhi)."
  },
  {
    "id": "svara_pragrhya",
    "branch": "Svara",
    "branch_sa": "स्वरसन्धिः",
    "name": "Prakṛtibhāva (Pragṛhya)",
    "name_sa": "प्रकृतिभावः (प्रगृह्यम्)",
    "sutra": "ईदूदेद्द्विवचनं प्रगृह्यम् (1.1.11) · प्लुतप्रगृह्या अचि नित्यम् (6.1.125)",
    "formula": "Dual ending in ई / ऊ / ए + vowel → NO sandhi (remains separate)",
    "rule": "Dual forms ending in ई, ऊ, or ए are designated Pragṛhya and remain completely unchanged before any following vowel."
  },
  {
    "id": "hal_scu",
    "branch": "Vyañjana",
    "branch_sa": "व्यञ्जनसन्धिः",
    "name": "Ścutva (Palatalization)",
    "name_sa": "श्चुत्वसन्धिः",
    "sutra": "स्तोः श्चुना श्चुः (Pāṇ. 8.4.40)",
    "formula": "स् / त-वर्ग (त्,थ्,द्,ध्,न्) + श् / च-वर्ग → श् / च-वर्ग (च्,छ्,ज्,झ्,ञ्)",
    "rule": "Dental स् or any consonant of the त-varga in contact with palatal श् or च-varga shifts to its matching palatal counterpart."
  },
  {
    "id": "hal_stu",
    "branch": "Vyañjana",
    "branch_sa": "व्यञ्जनसन्धिः",
    "name": "Ṣṭutva (Retroflexion)",
    "name_sa": "ष्टुत्वसन्धिः",
    "sutra": "ष्टुना ष्टुः (Pāṇ. 8.4.41)",
    "formula": "स् / त-वर्ग + ष् / ट-वर्ग → ष् / ट-वर्ग (ट्,ठ्,ड्,ढ्,ण्)",
    "rule": "Dental स् or त-varga in contact with retroflex ष् or ट-varga shifts to its matching retroflex counterpart."
  },
  {
    "id": "hal_jash",
    "branch": "Vyañjana",
    "branch_sa": "व्यञ्जनसन्धिः",
    "name": "Jaśtva (Voicing)",
    "name_sa": "जश्त्वसन्धिः",
    "sutra": "झलां जशोऽन्ते (Pāṇ. 8.2.39)",
    "formula": "पदान्त क्,च्,ट्,त्,प् → ग्,ज्,ड्,द्,ब् (before vowel or voiced sound)",
    "rule": "A word-final stop/obstruent (झल्) becomes the unaspirated voiced 3rd consonant of its class (जश्: ग्, ज्, ड्, द्, ब्) before vowels or voiced consonants."
  },
  {
    "id": "hal_car",
    "branch": "Vyañjana",
    "branch_sa": "व्यञ्जनसन्धिः",
    "name": "Cartva (Devoicing)",
    "name_sa": "चर्त्वसन्धिः",
    "sutra": "खरि च (Pāṇ. 8.4.55)",
    "formula": "झल् (voiced/aspirated stop) + खर् (unvoiced) → चर् (क्,च्,ट्,त्,प्)",
    "rule": "Before any unvoiced consonant (खर्: 1st/2nd class letters or श्, ष्, स्), a preceding stop becomes the unvoiced unaspirated 1st letter of its class."
  },
  {
    "id": "hal_anunasika",
    "branch": "Vyañjana",
    "branch_sa": "व्यञ्जनसन्धिः",
    "name": "Anunāsika (Nasalization)",
    "name_sa": "अनुनासिकसन्धिः",
    "sutra": "यरोऽनुनासिकेऽनुनासिको वा (8.4.45) · प्रत्यये भाषायां नित्यम्",
    "formula": "क्,च्,ट्,त्,प् + nasal (न्/म्) → ङ्,ञ्,ण्,न्,म् (5th class nasal)",
    "rule": "Before a nasal consonant, a preceding stop becomes the 5th (nasal) consonant of its own class—obligatory before nasal suffixes like -मय / -मात्र."
  },
  {
    "id": "hal_torli",
    "branch": "Vyañjana",
    "branch_sa": "व्यञ्जनसन्धिः",
    "name": "Torli (Lateral Assimilation)",
    "name_sa": "तोर्लि / परसवर्णसन्धिः",
    "sutra": "तोर्लि (Pāṇ. 8.4.60)",
    "formula": "त्/द् + ल् → ल्ल · न् + ल् → ँल्ल्",
    "rule": "Any dental त-varga consonant followed by ल् assimilates into ल् (nasalized ँल् when original consonant was न्)."
  },
  {
    "id": "hal_anusvara",
    "branch": "Vyañjana",
    "branch_sa": "व्यञ्जनसन्धिः",
    "name": "Anusvāra & Parasavarṇa",
    "name_sa": "अनुस्वार-परसवर्णसन्धिः",
    "sutra": "मोऽनुस्वारः (8.3.23) · अनुस्वारस्य ययि परसवर्णः (8.4.58)",
    "formula": "पदान्त म् + consonant → ं (optional/internal homorganic nasal)",
    "rule": "Word-final म् before a consonant becomes Anusvāra (ं); word-internally (as in सम् + कल्पः), Anusvāra assimilates to the following stop's class nasal (ङ्, ञ्, ण्, न्, म्)."
  },
  {
    "id": "hal_purvasavarna",
    "branch": "Vyañjana",
    "branch_sa": "व्यञ्जनसन्धिः",
    "name": "Pūrvasavarṇa (h → 4th Stop)",
    "name_sa": "पूर्वसवर्णसन्धिः",
    "sutra": "झयो होऽन्यतरस्याम् (Pāṇ. 8.4.62)",
    "formula": "ग्,ज्,ड्,द्,ब् + ह् → ग्घ, ज्झ, ड्ढ, द्ध, ब्भ",
    "rule": "Following a stop (after Jaśtva voicing), initial ह् transforms into the voiced aspirate (4th letter) of the preceding stop's class (e.g., तत् + हितम् → तद्धितम्)."
  },
  {
    "id": "hal_chatva",
    "branch": "Vyañjana",
    "branch_sa": "व्यञ्जनसन्धिः",
    "name": "Chhatva (ś → ch)",
    "name_sa": "छत्वसन्धिः",
    "sutra": "शश्छोऽटि (Pāṇ. 8.4.63)",
    "formula": "त्/च् + श् (before vowel/semivowel) → च्छ",
    "rule": "After a stop (palatalized to च् via Ścutva), following श् followed by an अण्/अट् sound optionally (and classically) becomes छ्."
  },
  {
    "id": "vis_utva",
    "branch": "Visarga",
    "branch_sa": "विसर्गसन्धिः",
    "name": "Visarga Utva (ः → ओ)",
    "name_sa": "उत्वसन्धिः",
    "sutra": "अतो रोरप्लुतादप्लुते (6.1.113) · हशि च (6.1.114)",
    "formula": "अः + अ → ओऽ · अः + हश् (voiced consonant) → ओ",
    "rule": "Visarga preceded by short अ becomes उ before short अ or any voiced consonant (हश्), then merges with the preceding अ into ओ by Guṇa (6.1.87)."
  },
  {
    "id": "vis_satva",
    "branch": "Visarga",
    "branch_sa": "विसर्गसन्धिः",
    "name": "Visarga Satva (ः → स् / श् / ष्)",
    "name_sa": "सत्वसन्धिः",
    "sutra": "विसर्जनीयस्य सः (Pāṇ. 8.3.34) + श्चुत्व/ष्टुत्व",
    "formula": "ः + त्/थ् → स्त/स्थ · + च्/छ् → श्च/श्छ · + ट्/ठ् → ष्ट/ष्ठ",
    "rule": "Before unvoiced dentals, palatals, or retroflexes, Visarga becomes स्, which then palatalizes to श् before च्/छ् or retroflexes to ष् before ट्/ठ्."
  },
  {
    "id": "vis_rutva",
    "branch": "Visarga",
    "branch_sa": "विसर्गसन्धिः",
    "name": "Visarga Rutva / Repha (ः → र्)",
    "name_sa": "रुत्व / रेफसन्धिः",
    "sutra": "ससजुषो रुः (8.2.66) · भोभगो... (non-अ/आ precedes ः)",
    "formula": "(इ/ई/उ/ऊ/ए/ऐ/ओ/औ)ः + vowel or voiced consonant → र्",
    "rule": "When Visarga is preceded by any vowel OTHER than अ/आ and followed by a vowel or voiced consonant, it remains as र् (Repha)."
  },
  {
    "id": "vis_lopa",
    "branch": "Visarga",
    "branch_sa": "विसर्गसन्धिः",
    "name": "Visarga Lopa (Elision)",
    "name_sa": "विसर्गलोपसन्धिः",
    "sutra": "भोभगोअघोअपूर्वस्य योऽशि (8.3.17) · लोपः शाकल्यस्य (8.3.19) · 6.1.132",
    "formula": "आः + vowel/voiced → आ · अः + non-अ vowel → अ · सः/एषः + cons → स/एष",
    "rule": "Visarga drops completely after आ before vowels/voiced consonants, after अ before dissimilar vowels, and in सः/एषः before any consonant (with no further vowel sandhi)."
  },
  {
    "id": "vis_rori",
    "branch": "Visarga",
    "branch_sa": "विसर्गसन्धिः",
    "name": "Repha Lopa + Lengthening (रो रि)",
    "name_sa": "रो रि / पूर्वदीर्घसन्धिः",
    "sutra": "रो रि (8.3.14) · ढ्रलोपे पूर्वस्य दीर्घोऽणः (6.3.111)",
    "formula": "(अ/इ/उ)र् + र् → आ/ई/ऊ + र् (1st र् drops, preceding vowel lengthens)",
    "rule": "When र् is followed by another र्, the first र् is elided (8.3.14) and a preceding short अ, इ, or उ lengthens to आ, ई, or ऊ (6.3.111)."
  }
];
  const ITEMS = [
  {
    "id": "sd1",
    "ruleId": "svara_dirgha",
    "p1": "हिम",
    "p2": "आलयः",
    "joined": "हिमालयः",
    "meaning": "Abode of snow (Himālaya)",
    "step": "हिम् + अ + आ + लयः → अ+आ = आ [6.1.101] → हिमालयः",
    "jDist": [
      "हिमलयः",
      "हिमेलयः",
      "हिमौलयः"
    ],
    "sDist": [
      "हिमा + लयः",
      "हिम + लयः",
      "हिम् + आलयः"
    ]
  },
  {
    "id": "sd2",
    "ruleId": "svara_dirgha",
    "p1": "विद्या",
    "p2": "अर्थी",
    "joined": "विद्यार्थी",
    "meaning": "Seeker of knowledge (student)",
    "step": "विद्य् + आ + अ + र्थी → आ+अ = आ [6.1.101] → विद्यार्थी",
    "jDist": [
      "विद्यर्थी",
      "विद्येर्थी",
      "विद्याऽर्थी"
    ],
    "sDist": [
      "विद्या + आर्थी",
      "विद्य + अर्थी",
      "विद्यार् + थी"
    ]
  },
  {
    "id": "sd3",
    "ruleId": "svara_dirgha",
    "p1": "मुनि",
    "p2": "इन्द्रः",
    "joined": "मुनीन्द्रः",
    "meaning": "Chief among sages",
    "step": "मुन् + इ + इ + न्द्रः → इ+इ = ई [6.1.101] → मुनीन्द्रः",
    "jDist": [
      "मुनिन्द्रः",
      "मुनेन्द्रः",
      "मुन्यिन्द्रः"
    ],
    "sDist": [
      "मुनी + न्द्रः",
      "मुनि + न्द्रः",
      "मुन् + इन्द्रः"
    ]
  },
  {
    "id": "sd4",
    "ruleId": "svara_dirgha",
    "p1": "भानु",
    "p2": "उदयः",
    "joined": "भानूदयः",
    "meaning": "Sunrise",
    "step": "भान् + उ + उ + दयः → उ+उ = ऊ [6.1.101] → भानूदयः",
    "jDist": [
      "भानुदयः",
      "भानोदयः",
      "भान्वुदयः"
    ],
    "sDist": [
      "भानू + दयः",
      "भानु + दयः",
      "भान् + उदयः"
    ]
  },
  {
    "id": "sd5",
    "ruleId": "svara_dirgha",
    "p1": "पितृ",
    "p2": "ऋणम्",
    "joined": "पितॄणम्",
    "meaning": "Debt to one's ancestors",
    "step": "पित् + ऋ + ऋ + णम् → ऋ+ऋ = ॠ [6.1.101] → पितॄणम्",
    "jDist": [
      "पितृणम्",
      "पित्रृणम्",
      "पितरणम्"
    ],
    "sDist": [
      "पितृ + णम्",
      "पितर् + ऋणम्",
      "पित् + ऋणम्"
    ]
  },
  {
    "id": "sd6",
    "ruleId": "svara_dirgha",
    "p1": "महा",
    "p2": "आत्मा",
    "joined": "महात्मा",
    "meaning": "Great-souled one (Mahātmā)",
    "step": "मह् + आ + आ + त्मा → आ+आ = आ [6.1.101] → महात्मा",
    "jDist": [
      "महत्मा",
      "महाऽत्मा",
      "महेत्मा"
    ],
    "sDist": [
      "महा + त्मा",
      "महत् + आत्मा",
      "मह + त्मा"
    ]
  },
  {
    "id": "sg1",
    "ruleId": "svara_guna",
    "p1": "उप",
    "p2": "इन्द्रः",
    "joined": "उपेन्द्रः",
    "meaning": "Younger brother of Indra (Vāmana/Viṣṇu)",
    "step": "उप् + अ + इ + न्द्रः → अ+इ = ए [6.1.87] → उपेन्द्रः",
    "jDist": [
      "उपइन्द्रः",
      "उपैन्द्रः",
      "उपीन्द्रः"
    ],
    "sDist": [
      "उपे + न्द्रः",
      "उप + एन्द्रः",
      "उप् + इन्द्रः"
    ]
  },
  {
    "id": "sg2",
    "ruleId": "svara_guna",
    "p1": "महा",
    "p2": "ईशः",
    "joined": "महेशः",
    "meaning": "Great Lord (Maheśa)",
    "step": "मह् + आ + ई + शः → आ+ई = ए [6.1.87] → महेशः",
    "jDist": [
      "महीशः",
      "महैशः",
      "महाईशः"
    ],
    "sDist": [
      "मह + ईशः",
      "महा + एशः",
      "महे + शः"
    ]
  },
  {
    "id": "sg3",
    "ruleId": "svara_guna",
    "p1": "सूर्य",
    "p2": "उदयः",
    "joined": "सूर्योदयः",
    "meaning": "Rising of the Sun",
    "step": "सूर्य् + अ + उ + दयः → अ+उ = ओ [6.1.87] → सूर्योदयः",
    "jDist": [
      "सूर्यूदयः",
      "सूर्यौदयः",
      "सूर्यउदयः"
    ],
    "sDist": [
      "सूर्यः + उदयः",
      "सूर्य + ओदयः",
      "सूर्यो + दयः"
    ]
  },
  {
    "id": "sg4",
    "ruleId": "svara_guna",
    "p1": "देव",
    "p2": "ऋषिः",
    "joined": "देवर्षिः",
    "meaning": "Celestial sage (Nārada)",
    "step": "देव् + अ + ऋ + षिः → अ+ऋ = अर् [6.1.87 + 1.1.51] → देवर्षिः",
    "jDist": [
      "देवारिषिः",
      "देवऋषिः",
      "देवर्षः"
    ],
    "sDist": [
      "देव + अर्षिः",
      "देवर् + षिः",
      "देवा + ऋषिः"
    ]
  },
  {
    "id": "sg5",
    "ruleId": "svara_guna",
    "p1": "तव",
    "p2": "लृकारः",
    "joined": "तवल्कारः",
    "meaning": "Your letter ऌ (classic Kaumudī example)",
    "step": "तव् + अ + ऌ + कारः → अ+ऌ = अल् [6.1.87 + 1.1.51] → तवल्कारः",
    "jDist": [
      "तवलृकारः",
      "तवाल्कारः",
      "तवत्कारः"
    ],
    "sDist": [
      "तवल् + कारः",
      "तव + ल्कारः",
      "तवा + लृकारः"
    ]
  },
  {
    "id": "sv1",
    "ruleId": "svara_vrddhi",
    "p1": "एक",
    "p2": "एकम्",
    "joined": "एकैकम्",
    "meaning": "One by one",
    "step": "एक् + अ + ए + कम् → अ+ए = ऐ [6.1.88] → एकैकम्",
    "jDist": [
      "एकेकम्",
      "एकएकम्",
      "एकीकम्"
    ],
    "sDist": [
      "एक + ऐकम्",
      "एके + कम्",
      "एक् + एकम्"
    ]
  },
  {
    "id": "sv2",
    "ruleId": "svara_vrddhi",
    "p1": "सदा",
    "p2": "एव",
    "joined": "सदैव",
    "meaning": "Always indeed",
    "step": "सद् + आ + ए + व → आ+ए = ऐ [6.1.88] → सदैव",
    "jDist": [
      "सदेव",
      "सदाएव",
      "सदयव"
    ],
    "sDist": [
      "सदा + ऐव",
      "सद् + एव",
      "सदे + व"
    ]
  },
  {
    "id": "sv3",
    "ruleId": "svara_vrddhi",
    "p1": "महा",
    "p2": "औषधम्",
    "joined": "महौषधम्",
    "meaning": "Supreme medicine / panacea",
    "step": "मह् + आ + औ + षधम् → आ+औ = औ [6.1.88] → महौषधम्",
    "jDist": [
      "महोाषधम्",
      "महोऽषधम्",
      "महोष्धम्"
    ],
    "sDist": [
      "महौ + षधम्",
      "मह + ओषधम्",
      "महा + षधम्"
    ]
  },
  {
    "id": "sv4",
    "ruleId": "svara_vrddhi",
    "p1": "वन",
    "p2": "ओषधिः",
    "joined": "वनौषधिः",
    "meaning": "Forest medicinal herb",
    "step": "वन् + अ + ओ + षधिः → अ+ओ = औ [6.1.88] → वनौषधिः",
    "jDist": [
      "वनोषधिः",
      "वनओषधिः",
      "वनावषधिः"
    ],
    "sDist": [
      "वनौ + षधिः",
      "वना + औषधिः",
      "वन् + ओषधिः"
    ]
  },
  {
    "id": "sy1",
    "ruleId": "svara_yan",
    "p1": "इति",
    "p2": "आदि",
    "joined": "इत्यादि",
    "meaning": "Et cetera (beginning with this)",
    "step": "इत् + इ + आदि → इ → य् [6.1.77] → इत् + य् + आदि → इत्यादि",
    "jDist": [
      "इतादि",
      "इतीदि",
      "इतेदि"
    ],
    "sDist": [
      "इत्य + आदि",
      "इति + यदि",
      "इत् + आदि"
    ]
  },
  {
    "id": "sy2",
    "ruleId": "svara_yan",
    "p1": "प्रति",
    "p2": "एकम्",
    "joined": "प्रत्येकम्",
    "meaning": "Each and every one",
    "step": "प्रत् + इ + एकम् → इ → य् [6.1.77] → प्रत् + य् + एकम् → प्रत्येकम्",
    "jDist": [
      "प्रतेकम्",
      "प्रतैकम्",
      "प्रतियेकम्"
    ],
    "sDist": [
      "प्रत्य + एकम्",
      "प्रति + ऐकम्",
      "प्रत् + एकम्"
    ]
  },
  {
    "id": "sy3",
    "ruleId": "svara_yan",
    "p1": "सु",
    "p2": "आगतम्",
    "joined": "स्वागतम्",
    "meaning": "Welcome (well-come)",
    "step": "स् + उ + आगतम् → उ → व् [6.1.77] → स् + व् + आगतम् → स्वागतम्",
    "jDist": [
      "सुआगतम्",
      "सोगतम्",
      "सवागतम्"
    ],
    "sDist": [
      "स्व + आगतम्",
      "स्व + गतम्",
      "सु + गतम्"
    ]
  },
  {
    "id": "sy4",
    "ruleId": "svara_yan",
    "p1": "अनु",
    "p2": "अयः",
    "joined": "अन्वयः",
    "meaning": "Syntactic prose order (Anvaya)",
    "step": "अन् + उ + अयः → उ → व् [6.1.77] → अन् + व् + अयः → अन्वयः",
    "jDist": [
      "अनयः",
      "अनूयः",
      "अनोयः"
    ],
    "sDist": [
      "अन्व + यः",
      "अनु + वयः",
      "अन् + वयः"
    ]
  },
  {
    "id": "sy5",
    "ruleId": "svara_yan",
    "p1": "पितृ",
    "p2": "आज्ञा",
    "joined": "पित्राज्ञा",
    "meaning": "Father's command",
    "step": "पित् + ऋ + आज्ञा → ऋ → र् [6.1.77] → पित् + र् + आज्ञा → पित्राज्ञा",
    "jDist": [
      "पितृआज्ञा",
      "पितराज्ञा",
      "पितॄज्ञा"
    ],
    "sDist": [
      "पित्र + आज्ञा",
      "पितर् + आज्ञा",
      "पितृ + ज्ञा"
    ]
  },
  {
    "id": "sy6",
    "ruleId": "svara_yan",
    "p1": "यदि",
    "p2": "अपि",
    "joined": "यद्यपि",
    "meaning": "Even though / although",
    "step": "यद् + इ + अपि → इ → य् [6.1.77] → यद् + य् + अपि → यद्यपि",
    "jDist": [
      "यदपि",
      "यदीपि",
      "यदेपि"
    ],
    "sDist": [
      "यद्य + अपि",
      "यत् + अपि",
      "यदि + यपि"
    ]
  },
  {
    "id": "sa1",
    "ruleId": "svara_ayadi",
    "p1": "ने",
    "p2": "अनम्",
    "joined": "नयनम्",
    "meaning": "Eye / leading (णीञ् + ल्युट्)",
    "step": "न् + ए + अनम् → ए → अय् [6.1.78] → न् + अय् + अनम् → नयनम्",
    "jDist": [
      "नेऽनम्",
      "नायनम्",
      "नेनम्"
    ],
    "sDist": [
      "नय + अनम्",
      "नै + अनम्",
      "न + यनम्"
    ]
  },
  {
    "id": "sa2",
    "ruleId": "svara_ayadi",
    "p1": "पो",
    "p2": "अनः",
    "joined": "पवनः",
    "meaning": "Purifying wind (पूञ् + ल्युट्)",
    "step": "प् + ओ + अनः → ओ → अव् [6.1.78] → प् + अव् + अनः → पवनः",
    "jDist": [
      "पोऽनः",
      "पावनः",
      "पोनः"
    ],
    "sDist": [
      "पौ + अनः",
      "पव + अनः",
      "प + वनः"
    ]
  },
  {
    "id": "sa3",
    "ruleId": "svara_ayadi",
    "p1": "गै",
    "p2": "अकः",
    "joined": "गायकः",
    "meaning": "Singer (गै + ण्वुल्)",
    "step": "ग् + ऐ + अकः → ऐ → आय् [6.1.78] → ग् + आय् + अकः → गायकः",
    "jDist": [
      "गयकः",
      "गैकः",
      "गेयकः"
    ],
    "sDist": [
      "गे + अकः",
      "गाय + अकः",
      "गा + यकः"
    ]
  },
  {
    "id": "sa4",
    "ruleId": "svara_ayadi",
    "p1": "पौ",
    "p2": "अकः",
    "joined": "पावकः",
    "meaning": "Purifier / Sacred Fire (पूञ् + ण्वुल्)",
    "step": "प् + औ + अकः → औ → आव् [6.1.78] → प् + आव् + अकः → पावकः",
    "jDist": [
      "पवकः",
      "पौकः",
      "पौऽकः"
    ],
    "sDist": [
      "पो + अकः",
      "पाव + अकः",
      "पा + वकः"
    ]
  },
  {
    "id": "sa5",
    "ruleId": "svara_ayadi",
    "p1": "हरे",
    "p2": "ए",
    "joined": "हरये",
    "meaning": "Unto Lord Hari (Dative Sg.)",
    "step": "हर् + ए + ए → ए → अय् [6.1.78] → हर् + अय् + ए → हरये",
    "jDist": [
      "हरेए",
      "हारे",
      "हरेये"
    ],
    "sDist": [
      "हरै + ए",
      "हर + ये",
      "हरि + ए"
    ]
  },
  {
    "id": "sp1",
    "ruleId": "svara_purvarupa",
    "p1": "हरे",
    "p2": "अव",
    "joined": "हरेऽव",
    "meaning": "O Hari, protect!",
    "step": "पदान्त ए + अ → अ merges into ए [6.1.109] → हरेऽव",
    "jDist": [
      "हरयव",
      "हरैव",
      "हराव"
    ],
    "sDist": [
      "हर + अव",
      "हरे + व",
      "हरि + अव"
    ]
  },
  {
    "id": "sp2",
    "ruleId": "svara_purvarupa",
    "p1": "विष्णो",
    "p2": "अव",
    "joined": "विष्णोऽव",
    "meaning": "O Viṣṇu, protect!",
    "step": "पदान्त ओ + अ → अ merges into ओ [6.1.109] → विष्णोऽव",
    "jDist": [
      "विष्णवव",
      "विष्णौव",
      "विष्णोव"
    ],
    "sDist": [
      "विष्णु + अव",
      "विष्णो + व",
      "विष्ण + अव"
    ]
  },
  {
    "id": "sp3",
    "ruleId": "svara_purvarupa",
    "p1": "लोके",
    "p2": "अस्मिन्",
    "joined": "लोकेऽस्मिन्",
    "meaning": "In this world (Gītā 3.3)",
    "step": "पदान्त ए + अ → Pūrvarūpa [6.1.109] → लोकेऽस्मिन्",
    "jDist": [
      "लोकयस्मिन्",
      "लोकैस्मिन्",
      "लोकेस्मिन्"
    ],
    "sDist": [
      "लोक + अस्मिन्",
      "लोके + स्मिन्",
      "लोका + अस्मिन्"
    ]
  },
  {
    "id": "sr1",
    "ruleId": "svara_pararupa",
    "p1": "प्र",
    "p2": "एजते",
    "joined": "प्रेजते",
    "meaning": "Trembles forth (classic Pararūpa)",
    "step": "अ-ending Upasarga प्र + verb एजते → Pararūpa [6.1.94] blocks Vṛddhi → प्रेजते",
    "jDist": [
      "प्रैजते",
      "प्रयजते",
      "प्रएजते"
    ],
    "sDist": [
      "प्र + इजते",
      "प्रे + जते",
      "प्रा + एजते"
    ]
  },
  {
    "id": "sr2",
    "ruleId": "svara_pararupa",
    "p1": "उप",
    "p2": "ओषति",
    "joined": "उपोषति",
    "meaning": "Burns near / shines",
    "step": "अ-ending Upasarga उप + verb ओषति → Pararūpa [6.1.94] blocks Vṛddhi → उपोषति",
    "jDist": [
      "उपौषति",
      "उपवषति",
      "उपओषति"
    ],
    "sDist": [
      "उप + उषति",
      "उपो + षति",
      "उपा + ओषति"
    ]
  },
  {
    "id": "sgp1",
    "ruleId": "svara_pragrhya",
    "p1": "हरी",
    "p2": "एतौ",
    "joined": "हरी एतौ",
    "meaning": "These two Haris (Dual Pragṛhya)",
    "step": "हरी is dual ending in ई → Pragṛhya [1.1.11] → no Yaṇ sandhi [6.1.125] → हरी एतौ",
    "jDist": [
      "हर्येतौ",
      "हरेतौ",
      "हरीऽतौ"
    ],
    "sDist": [
      "हरि + एतौ",
      "हरे + एतौ",
      "हर् + एतौ"
    ]
  },
  {
    "id": "sgp2",
    "ruleId": "svara_pragrhya",
    "p1": "विष्णू",
    "p2": "इमौ",
    "joined": "विष्णू इमौ",
    "meaning": "These two Viṣṇus (Dual Pragṛhya)",
    "step": "विष्णू is dual ending in ऊ → Pragṛhya [1.1.11] → no Yaṇ sandhi [6.1.125] → विष्णू इमौ",
    "jDist": [
      "विष्ण्विमौ",
      "विष्णोमौ",
      "विष्णूऽमौ"
    ],
    "sDist": [
      "विष्णु + इमौ",
      "विष्णो + इमौ",
      "विष्णू + मौ"
    ]
  },
  {
    "id": "hs1",
    "ruleId": "hal_scu",
    "p1": "सत्",
    "p2": "चित्",
    "joined": "सच्चित्",
    "meaning": "Existence–Consciousness",
    "step": "सत् + चित् → त् + च् → च् [8.4.40 स्तोः श्चुना श्चुः] → सच्चित्",
    "jDist": [
      "सद्चित्",
      "सत्चित्",
      "सञ्चित्"
    ],
    "sDist": [
      "सच् + चित्",
      "स + च्चित्",
      "सन् + चित्"
    ]
  },
  {
    "id": "hs2",
    "ruleId": "hal_scu",
    "p1": "उत्",
    "p2": "चारणम्",
    "joined": "उच्चारणम्",
    "meaning": "Pronunciation / utterance",
    "step": "उत् + चारणम् → त् → च् before च् [8.4.40] → उच्चारणम्",
    "jDist": [
      "उत्चारणम्",
      "उद्चारणम्",
      "उञ्चारणम्"
    ],
    "sDist": [
      "उच् + चारणम्",
      "उ + चारणम्",
      "उन् + चारणम्"
    ]
  },
  {
    "id": "hs3",
    "ruleId": "hal_scu",
    "p1": "रामस्",
    "p2": "शेते",
    "joined": "रामश्शेते",
    "meaning": "Śrī Rāma rests/sleeps",
    "step": "रामस् + शेते → स् → श् before श् [8.4.40] → रामश्शेते",
    "jDist": [
      "रामस्शेते",
      "रामोषेते",
      "रामशेते"
    ],
    "sDist": [
      "रामश् + शेते",
      "राम + शेते",
      "रामः + ते"
    ]
  },
  {
    "id": "hs4",
    "ruleId": "hal_scu",
    "p1": "शार्ङ्गिन्",
    "p2": "जय",
    "joined": "शार्ङ्गिञ्जय",
    "meaning": "O Bow-wielder, be victorious!",
    "step": "शार्ङ्गिन् + जय → न् → ञ् before ज् [8.4.40] → शार्ङ्गिञ्जय",
    "jDist": [
      "शार्ङ्गिन्जय",
      "शार्ङ्गिज्जय",
      "शार्ङ्गिङ्जय"
    ],
    "sDist": [
      "शार्ङ्गिञ् + जय",
      "शार्ङ्गि + जय",
      "शार्ङ्गित् + जय"
    ]
  },
  {
    "id": "ht1",
    "ruleId": "hal_stu",
    "p1": "तत्",
    "p2": "टीका",
    "joined": "तट्टीका",
    "meaning": "Its commentary (Ṭīkā)",
    "step": "तत् + टीका → त् → ट् before ट् [8.4.41 ष्टुना ष्टुः] → तट्टीका",
    "jDist": [
      "तत्टीका",
      "तड्टीका",
      "तच्चीका"
    ],
    "sDist": [
      "तट् + टीका",
      "त + टीका",
      "तद् + ईका"
    ]
  },
  {
    "id": "ht2",
    "ruleId": "hal_stu",
    "p1": "उत्",
    "p2": "डयनम्",
    "joined": "उड्डयनम्",
    "meaning": "Soaring upward / flight",
    "step": "उत् → उद् [8.2.39] + डयनम् → द् → ड् before ड् [8.4.41] → उड्डयनम्",
    "jDist": [
      "उत्डयनम्",
      "उट्डयनम्",
      "उद्दयनम्"
    ],
    "sDist": [
      "उड् + डयनम्",
      "उत् + दयनम्",
      "उ + डयनम्"
    ]
  },
  {
    "id": "ht3",
    "ruleId": "hal_stu",
    "p1": "इष्",
    "p2": "तः",
    "joined": "इष्टः",
    "meaning": "Desired / beloved (इष् + क्त)",
    "step": "इष् + तः → त् → ट् after ष् [8.4.41 ष्टुना ष्टुः] → इष्टः",
    "jDist": [
      "इष्तः",
      "इस्तः",
      "इष्ठः"
    ],
    "sDist": [
      "इस् + टः",
      "इष् + टः",
      "इश् + तः"
    ]
  },
  {
    "id": "hj1",
    "ruleId": "hal_jash",
    "p1": "वाक्",
    "p2": "ईशः",
    "joined": "वागीशः",
    "meaning": "Lord of Speech (VSN #802)",
    "step": "पदान्त क् + ई → क् → ग् [8.2.39 झलां जशोऽन्ते] → वागीशः",
    "jDist": [
      "वाकीशः",
      "वाङ्गीशः",
      "वाघीशः"
    ],
    "sDist": [
      "वाग् + ईशः",
      "वाक् + एशः",
      "वा + गीशः"
    ]
  },
  {
    "id": "hj2",
    "ruleId": "hal_jash",
    "p1": "जगत्",
    "p2": "ईशः",
    "joined": "जगदीशः",
    "meaning": "Lord of the Universe",
    "step": "पदान्त त् + ई → त् → द् [8.2.39 झलां जशोऽन्ते] → जगदीशः",
    "jDist": [
      "जगतीशः",
      "जगनीशः",
      "जगधीशः"
    ],
    "sDist": [
      "जगद् + ईशः",
      "जग + दीशः",
      "जगति + ईशः"
    ]
  },
  {
    "id": "hj3",
    "ruleId": "hal_jash",
    "p1": "दिक्",
    "p2": "गजः",
    "joined": "दिग्गजः",
    "meaning": "Directional cosmic elephant",
    "step": "पदान्त क् + ग् → क् → ग् [8.2.39] → दिग्गजः",
    "jDist": [
      "दिक्गजः",
      "दिङ्गजः",
      "दिघ्गजः"
    ],
    "sDist": [
      "दिग् + गजः",
      "दि + ग्गजः",
      "दिक् + कजः"
    ]
  },
  {
    "id": "hj4",
    "ruleId": "hal_jash",
    "p1": "षट्",
    "p2": "आननः",
    "joined": "षडाननः",
    "meaning": "Six-faced (Kārttikeya)",
    "step": "पदान्त ट् + आ → ट् → ड् [8.2.39] → षडाननः",
    "jDist": [
      "षटाननः",
      "षणाननः",
      "षढाननः"
    ],
    "sDist": [
      "षड् + आननः",
      "षट् + अननः",
      "ष + डाननः"
    ]
  },
  {
    "id": "hj5",
    "ruleId": "hal_jash",
    "p1": "अप्",
    "p2": "जम्",
    "joined": "अब्जम्",
    "meaning": "Water-born (lotus)",
    "step": "पदान्त प् + ज् → प् → ब् [8.2.39] → अब्जम्",
    "jDist": [
      "अप्जम्",
      "अम्जम्",
      "अभ्जम्"
    ],
    "sDist": [
      "अब् + जम्",
      "अ + ब्जम्",
      "अप् + अजम्"
    ]
  },
  {
    "id": "hc1",
    "ruleId": "hal_car",
    "p1": "सद्",
    "p2": "कारः",
    "joined": "सत्कारः",
    "meaning": "Reverent hospitality",
    "step": "द् + unvoiced क् (खर्) → द् → त् [8.4.55 खरि च] → सत्कारः",
    "jDist": [
      "सद्कारः",
      "सग्कारः",
      "सन्कारः"
    ],
    "sDist": [
      "स + त्कारः",
      "सद् + गारः",
      "सत् + गारः"
    ]
  },
  {
    "id": "hc2",
    "ruleId": "hal_car",
    "p1": "तद्",
    "p2": "परः",
    "joined": "तत्परः",
    "meaning": "Single-pointedly devoted",
    "step": "द् + unvoiced प् (खर्) → द् → त् [8.4.55 खरि च] → तत्परः",
    "jDist": [
      "तद्परः",
      "तप्परः",
      "तन्परः"
    ],
    "sDist": [
      "त + त्परः",
      "तद् + बरः",
      "तन् + परः"
    ]
  },
  {
    "id": "hn1",
    "ruleId": "hal_anunasika",
    "p1": "वाक्",
    "p2": "मयम्",
    "joined": "वाङ्मयम्",
    "meaning": "Literature (composed of speech)",
    "step": "क् + suffix -मय → obligatory nasal ङ् [8.4.45 + प्रत्यये भाषायां नित्यम्] → वाङ्मयम्",
    "jDist": [
      "वाग्मयम्",
      "वाक्मयम्",
      "वान्मयम्"
    ],
    "sDist": [
      "वाङ् + मयम्",
      "वाम् + मयम्",
      "वाग् + अमयम्"
    ]
  },
  {
    "id": "hn2",
    "ruleId": "hal_anunasika",
    "p1": "जगत्",
    "p2": "नाथः",
    "joined": "जगन्नाथः",
    "meaning": "Lord of the Universe (Jagannātha)",
    "step": "त् + न् → त् → 5th dental न् [8.4.45] → जगन्नाथः",
    "jDist": [
      "जगत्नाथः",
      "जगद्नाथः",
      "जगञ्नाथः"
    ],
    "sDist": [
      "जगन् + नाथः",
      "जग + न्नाथः",
      "जगत् + अनाथः"
    ]
  },
  {
    "id": "hn3",
    "ruleId": "hal_anunasika",
    "p1": "चित्",
    "p2": "मयः",
    "joined": "चिन्मयः",
    "meaning": "Pure Consciousness (Cinmaya)",
    "step": "त् + suffix -मय → obligatory dental nasal न् [8.4.45] → चिन्मयः",
    "jDist": [
      "चिद्मयः",
      "चित्मयः",
      "चिम्मयः"
    ],
    "sDist": [
      "चिन् + मयः",
      "चिम् + मयः",
      "चित् + अमयः"
    ]
  },
  {
    "id": "hn4",
    "ruleId": "hal_anunasika",
    "p1": "षट्",
    "p2": "मासः",
    "joined": "षण्मासः",
    "meaning": "Six months",
    "step": "ट् + म् → ट् → retroflex nasal ण् [8.4.45] → षण्मासः",
    "jDist": [
      "षड्मासः",
      "षट्मासः",
      "षन्मासः"
    ],
    "sDist": [
      "षण् + मासः",
      "षन् + मासः",
      "षट् + आमासः"
    ]
  },
  {
    "id": "hl1",
    "ruleId": "hal_torli",
    "p1": "तत्",
    "p2": "लयः",
    "joined": "तल्लयः",
    "meaning": "Absorption in That",
    "step": "त् + ल् → त् → ल् [8.4.60 तोर्लि] → तल्लयः",
    "jDist": [
      "तत्लयः",
      "तद्लयः",
      "तन्लयः"
    ],
    "sDist": [
      "तल् + लयः",
      "त + ल्लयः",
      "तन् + लयः"
    ]
  },
  {
    "id": "hl2",
    "ruleId": "hal_torli",
    "p1": "उत्",
    "p2": "लेखः",
    "joined": "उल्लेखः",
    "meaning": "Mention / inscription",
    "step": "त् + ल् → त् → ल् [8.4.60 तोर्लि] → उल्लेखः",
    "jDist": [
      "उत्लेखः",
      "उद्लेखः",
      "उन्लेखः"
    ],
    "sDist": [
      "उल् + लेखः",
      "उ + ल्लेखः",
      "उन् + लेखः"
    ]
  },
  {
    "id": "hm1",
    "ruleId": "hal_anusvara",
    "p1": "सम्",
    "p2": "कल्पः",
    "joined": "सङ्कल्पः",
    "meaning": "Noble resolve (Saṅkalpa)",
    "step": "सम् + कल्पः → सं + कल्पः [8.3.23] → ं → ङ् before क् [8.4.58] → सङ्कल्पः",
    "jDist": [
      "सम्कल्पः",
      "सन्कल्पः",
      "सञ्कल्पः"
    ],
    "sDist": [
      "सङ् + कल्पः",
      "सन् + कल्पः",
      "स + ङ्कल्पः"
    ]
  },
  {
    "id": "hm2",
    "ruleId": "hal_anusvara",
    "p1": "सम्",
    "p2": "तोषः",
    "joined": "सन्तोषः",
    "meaning": "Serene contentment (Santoṣa)",
    "step": "सम् + तोषः → सं + तोषः [8.3.23] → ं → न् before त् [8.4.58] → सन्तोषः",
    "jDist": [
      "सम्पतोषः",
      "सङ्तोषः",
      "सण्तोषः"
    ],
    "sDist": [
      "सन् + तोषः",
      "सत् + तोषः",
      "सम् + दोषः"
    ]
  },
  {
    "id": "hp1",
    "ruleId": "hal_purvasavarna",
    "p1": "तत्",
    "p2": "हितम्",
    "joined": "तद्धितम्",
    "meaning": "Secondary nominal suffix (Taddhita)",
    "step": "तत् → तद् [8.2.39] + हितम् → ह् → ध् [8.4.62 झयो होऽन्यतरस्याम्] → तद्धितम्",
    "jDist": [
      "तत्हितम्",
      "तद्हितम्",
      "तथ्थितम्"
    ],
    "sDist": [
      "तद् + धितम्",
      "तत् + धितम्",
      "तध् + हितम्"
    ]
  },
  {
    "id": "hp2",
    "ruleId": "hal_purvasavarna",
    "p1": "उत्",
    "p2": "हारः",
    "joined": "उद्धारः",
    "meaning": "Upliftment / deliverance (Uddhāra)",
    "step": "उत् → उद् [8.2.39] + हारः → ह् → ध् [8.4.62] → उद्धारः",
    "jDist": [
      "उत्हारः",
      "उद्हारः",
      "उत्धारः"
    ],
    "sDist": [
      "उद् + धारः",
      "उत् + धारः",
      "उध् + हारः"
    ]
  },
  {
    "id": "hp3",
    "ruleId": "hal_purvasavarna",
    "p1": "वाक्",
    "p2": "हरिः",
    "joined": "वाग्घरिः",
    "meaning": "Hari as the word/speech (classic Kaumudī)",
    "step": "वाक् → वाग् [8.2.39] + हरिः → ह् → घ् [8.4.62] → वाग्घरिः",
    "jDist": [
      "वाक्हरिः",
      "वाग्हरिः",
      "वाङ्घरिः"
    ],
    "sDist": [
      "वाग् + घरिः",
      "वाक् + घरिः",
      "वाघ् + हरिः"
    ]
  },
  {
    "id": "hch1",
    "ruleId": "hal_chatva",
    "p1": "तत्",
    "p2": "शिवः",
    "joined": "तच्छिवः",
    "meaning": "That auspicious Lord Śiva",
    "step": "तत् → तच् [8.4.40] + शिवः → श् → छ् [8.4.63 शश्छोऽटि] → तच्छिवः",
    "jDist": [
      "तत्शिवः",
      "तच्शिवः",
      "तद्शिवः"
    ],
    "sDist": [
      "तत् + छिवः",
      "तच् + छिवः",
      "तद् + छिवः"
    ]
  },
  {
    "id": "hch2",
    "ruleId": "hal_chatva",
    "p1": "उत्",
    "p2": "श्वासः",
    "joined": "उच्छ्वासः",
    "meaning": "Exhalation / chapter division",
    "step": "उत् → उच् [8.4.40] + श्वासः → श् → छ् [8.4.63] → उच्छ्वासः",
    "jDist": [
      "उत्श्वासः",
      "उद्श्वासः",
      "उच्श्वासः"
    ],
    "sDist": [
      "उत् + छ्वासः",
      "उच् + छ्वासः",
      "उद् + छ्वासः"
    ]
  },
  {
    "id": "vu1",
    "ruleId": "vis_utva",
    "p1": "मनः",
    "p2": "रथः",
    "joined": "मनोरथः",
    "meaning": "Heart's wish / chariot of the mind",
    "step": "मनस् → मनर् → मन-उ [6.1.114 हशि च] → अ+उ = ओ [6.1.87] → मनोरथः",
    "jDist": [
      "मनर्रथः",
      "मनसरथः",
      "मनारथः"
    ],
    "sDist": [
      "मनो + रथः",
      "मन + उरथः",
      "मनस् + अरथः"
    ]
  },
  {
    "id": "vu2",
    "ruleId": "vis_utva",
    "p1": "तपः",
    "p2": "वनम्",
    "joined": "तपोवनम्",
    "meaning": "Sacred forest of austerity",
    "step": "तपः + voiced व् → ः → उ [6.1.114] → अ+उ = ओ → तपोवनम्",
    "jDist": [
      "तपर्वनम्",
      "तपस्वनम्",
      "तपावनम्"
    ],
    "sDist": [
      "तपो + वनम्",
      "तप + उवनम्",
      "तपस् + अवनम्"
    ]
  },
  {
    "id": "vu3",
    "ruleId": "vis_utva",
    "p1": "रामः",
    "p2": "अयम्",
    "joined": "रामोऽयम्",
    "meaning": "This is Śrī Rāma",
    "step": "रामः + अ → राम-उ [6.1.113] → रामो + अ → रामोऽयम् [6.1.109]",
    "jDist": [
      "रामरयम्",
      "राम अयम्",
      "रामसयम्"
    ],
    "sDist": [
      "रामो + यम्",
      "राम + अयम्",
      "रामाः + अयम्"
    ]
  },
  {
    "id": "vu4",
    "ruleId": "vis_utva",
    "p1": "यशः",
    "p2": "दा",
    "joined": "यशोदा",
    "meaning": "Bestower of glory (Mother Yaśodā)",
    "step": "यशः + voiced द् → ः → उ [6.1.114] → अ+उ = ओ → यशोदा",
    "jDist": [
      "यशर्दा",
      "यशस्दा",
      "यशादा"
    ],
    "sDist": [
      "यशो + दा",
      "यश + उदा",
      "यशाः + दा"
    ]
  },
  {
    "id": "vs1",
    "ruleId": "vis_satva",
    "p1": "नमः",
    "p2": "ते",
    "joined": "नमस्ते",
    "meaning": "Salutations to You (Namaste)",
    "step": "नमः + dental त् → ः → स् [8.3.34 विसर्जनीयस्य सः] → नमस्ते",
    "jDist": [
      "नमोते",
      "नमरते",
      "नमश्ते"
    ],
    "sDist": [
      "नमस् + अते",
      "नम + स्ते",
      "नमो + ते"
    ]
  },
  {
    "id": "vs2",
    "ruleId": "vis_satva",
    "p1": "रामः",
    "p2": "च",
    "joined": "रामश्च",
    "meaning": "And Śrī Rāma",
    "step": "रामः + च → रामस् + च [8.3.34] → स् → श् [8.4.40] → रामश्च",
    "jDist": [
      "रामस्च",
      "रामोच",
      "रामष्च"
    ],
    "sDist": [
      "रामश् + च",
      "राम + श्च",
      "रामाः + च"
    ]
  },
  {
    "id": "vs3",
    "ruleId": "vis_satva",
    "p1": "निः",
    "p2": "चलः",
    "joined": "निश्चलः",
    "meaning": "Unwavering / completely steady",
    "step": "निः + च → निस् + च [8.3.34] → स् → श् [8.4.40] → निश्चलः",
    "jDist": [
      "निर्चलः",
      "निस्चलः",
      "निष्चलः"
    ],
    "sDist": [
      "निश् + चलः",
      "नि + श्चलः",
      "नीः + चलः"
    ]
  },
  {
    "id": "vs4",
    "ruleId": "vis_satva",
    "p1": "धनुः",
    "p2": "टङ्कारः",
    "joined": "धनुष्टङ्कारः",
    "meaning": "Twang of the bowstring",
    "step": "धनुः + ट् → धनुस् + ट् [8.3.34] → स् → ष् [8.4.41] → धनुष्टङ्कारः",
    "jDist": [
      "धनुस्तङ्कारः",
      "धनुर्टङ्कारः",
      "धनुश्टङ्कारः"
    ],
    "sDist": [
      "धनुष् + टङ्कारः",
      "धनु + ष्टङ्कारः",
      "धनुः + तङ्कारः"
    ]
  },
  {
    "id": "vr1",
    "ruleId": "vis_rutva",
    "p1": "निः",
    "p2": "गुणः",
    "joined": "निर्गुणः",
    "meaning": "Beyond the three Guṇas (VSN #840)",
    "step": "इ-preceded निः + voiced ग् → ः → र् [8.2.66 ससजुषो रुः] → निर्गुणः",
    "jDist": [
      "निस्गुणः",
      "निोगुणः",
      "नीगुणः"
    ],
    "sDist": [
      "निर् + उगुणः",
      "नि + र्गुणः",
      "नीः + गुणः"
    ]
  },
  {
    "id": "vr2",
    "ruleId": "vis_rutva",
    "p1": "आयुः",
    "p2": "वेदः",
    "joined": "आयुर्वेदः",
    "meaning": "Science of life (Āyurveda)",
    "step": "उ-preceded आयुः + voiced व् → ः → र् [8.2.66] → आयुर्वेदः",
    "jDist": [
      "आयुस्वेदः",
      "आयोवेदः",
      "आयूवेदः"
    ],
    "sDist": [
      "आयुर् + एदः",
      "आयु + र्वेदः",
      "आयूः + वेदः"
    ]
  },
  {
    "id": "vr3",
    "ruleId": "vis_rutva",
    "p1": "मुनिः",
    "p2": "इति",
    "joined": "मुनिरिति",
    "meaning": "Thus (spoke) the sage",
    "step": "इ-preceded मुनिः + vowel इ → ः → र् [8.2.66] → मुनिरिति",
    "jDist": [
      "मुनीिति",
      "मुनियिति",
      "मुनि इति"
    ],
    "sDist": [
      "मुनिर् + ति",
      "मुनि + रिति",
      "मुनीः + इति"
    ]
  },
  {
    "id": "vr4",
    "ruleId": "vis_rutva",
    "p1": "दुः",
    "p2": "लभः",
    "joined": "दुर्लभः",
    "meaning": "Rarely attained (VSN #777)",
    "step": "उ-preceded दुः + voiced ल् → ः → र् [8.2.66] → दुर्लभः",
    "jDist": [
      "दुस्लभः",
      "दोलभः",
      "दूलभः"
    ],
    "sDist": [
      "दु + र्लभः",
      "दूः + लभः",
      "दुल् + लभः"
    ]
  },
  {
    "id": "vl1",
    "ruleId": "vis_lopa",
    "p1": "देवाः",
    "p2": "इह",
    "joined": "देवा इह",
    "meaning": "The Devas here",
    "step": "आ-preceded देवाः + vowel इ → ः → य् → लोप [8.3.17 + 8.3.19]; no further Guṇa! → देवा इह",
    "jDist": [
      "देवेह",
      "देवारिह",
      "देवाऽइह"
    ],
    "sDist": [
      "देव + इह",
      "देवा + इह",
      "देवे + इह"
    ]
  },
  {
    "id": "vl2",
    "ruleId": "vis_lopa",
    "p1": "सः",
    "p2": "गच्छति",
    "joined": "स गच्छति",
    "meaning": "He goes",
    "step": "सः before any consonant → obligatory su-lopa [6.1.132] → स गच्छति",
    "jDist": [
      "सो गच्छति",
      "सर्गच्छति",
      "सस्गच्छति"
    ],
    "sDist": [
      "स + गच्छति",
      "सो + गच्छति",
      "सा + गच्छति"
    ]
  },
  {
    "id": "vl3",
    "ruleId": "vis_lopa",
    "p1": "रामः",
    "p2": "आगच्छति",
    "joined": "राम आगच्छति",
    "meaning": "Śrī Rāma arrives",
    "step": "अ-preceded रामः + dissimilar vowel आ → ः drops [8.3.19]; no Dīrgha sandhi (असिद्ध 8.2.1)! → राम आगच्छति",
    "jDist": [
      "रामागच्छति",
      "रामोऽगच्छति",
      "रामरागच्छति"
    ],
    "sDist": [
      "राम + आगच्छति",
      "रामाः + आगच्छति",
      "रामो + आगच्छति"
    ]
  },
  {
    "id": "vrr1",
    "ruleId": "vis_rori",
    "p1": "निः",
    "p2": "रोगः",
    "joined": "नीरोगः",
    "meaning": "Completely free from disease",
    "step": "निर् + रोगः → 1st र् drops [8.3.14 रो रि] → इ lengthens to ई [6.3.111] → नीरोगः",
    "jDist": [
      "निर्रोगः",
      "निरोगः",
      "निःरोगः"
    ],
    "sDist": [
      "नीः + रोगः",
      "नी + रोगः",
      "नि + रोगः"
    ]
  },
  {
    "id": "vrr2",
    "ruleId": "vis_rori",
    "p1": "निः",
    "p2": "रसः",
    "joined": "नीरसः",
    "meaning": "Dry / devoid of flavor",
    "step": "निर् + रसः → 1st र् drops [8.3.14] → इ → ई [6.3.111] → नीरसः",
    "jDist": [
      "निर्रसः",
      "निरसः",
      "निःरसः"
    ],
    "sDist": [
      "नीः + रसः",
      "नी + रसः",
      "नि + रसः"
    ]
  },
  {
    "id": "vrr3",
    "ruleId": "vis_rori",
    "p1": "पुनः",
    "p2": "रमते",
    "joined": "पुना रमते",
    "meaning": "Delights once again",
    "step": "पुनर् + रमते → 1st र् drops [8.3.14] → अ → आ [6.3.111] → पुना रमते",
    "jDist": [
      "पुनो रमते",
      "पुनर्रमते",
      "पुन रमते"
    ],
    "sDist": [
      "पुना + रमते",
      "पुन + रमते",
      "पुनाः + रमते"
    ]
  }
];

  const ruleMap = new Map(RULES.map((r) => [r.id, r]));

  const ui = {
    tab: "viccheda",       // "viccheda" | "yojana" | "matrix"
    branch: "all",         // "all" | "Svara" | "Vyañjana" | "Visarga"
    ruleFilter: "all",     // "all" | rule.id
    inputMode: "mcq",      // "mcq" | "type"
    q: null,
    answered: false,
    chosenText: "",
    isCorrect: false,
    score: 0,
    total: 0,
    streak: 0,
    typedVal: "",
  };

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function speakSa(txt) {
    const clean = String(txt || "").replace(/<[^>]+>/g, "").replace(/[+→]/g, " ").trim();
    if (!clean) return;
    if (window.SastrasvamSuite?.speakSanskrit) window.SastrasvamSuite.speakSanskrit(clean);
    else if ("speechSynthesis" in window) {
      try {
        window.speechSynthesis.cancel();
        const u = new SpeechSynthesisUtterance(clean);
        u.lang = "sa-IN";
        u.rate = 0.85;
        window.speechSynthesis.speak(u);
      } catch (_) {}
    }
  }

  /* Live Devanāgarī <-> IAST helpers for Active Production Mode */
  function devToIast(str) {
    if (!str) return "";
    const V = { "अ":"a","आ":"ā","इ":"i","ई":"ī","उ":"u","ऊ":"ū","ऋ":"ṛ","ॠ":"ṝ","ऌ":"ḷ","ए":"e","ऐ":"ai","ओ":"o","औ":"au" };
    const M = { "ा":"ā","ि":"i","ी":"ī","ु":"u","ू":"ū","ृ":"ṛ","ॄ":"ṝ","ॢ":"ḷ","े":"e","ै":"ai","ो":"o","ौ":"au" };
    const C = {
      "क":"k","ख":"kh","ग":"g","घ":"gh","ङ":"ṅ",
      "च":"c","छ":"ch","ज":"j","झ":"jh","ञ":"ñ",
      "ट":"ṭ","ठ":"ṭh","ड":"ḍ","ढ":"ḍh","ण":"ṇ",
      "त":"t","थ":"th","द":"d","ध":"dh","न":"n",
      "प":"p","फ":"ph","ब":"b","भ":"bh","म":"m",
      "य":"y","र":"r","ल":"l","व":"v",
      "श":"ś","ष":"ṣ","स":"s","ह":"h",
    };
    const S = { "ं":"ṁ","ः":"ḥ","ँ":"m̐","ऽ":"'" };
    let out = "";
    for (let i = 0; i < str.length; i++) {
      const ch = str[i];
      if (C[ch]) {
        const nxt = str[i + 1];
        if (nxt === "्") { out += C[ch]; i++; }
        else if (M[nxt]) { out += C[ch] + M[nxt]; i++; }
        else { out += C[ch] + "a"; }
      } else if (V[ch]) out += V[ch];
      else if (S[ch]) out += S[ch];
      else if (ch !== "्") out += ch;
    }
    return out;
  }

  // Flexible IAST / Harvard-Kyoto -> Devanāgarī converter for effortless keyboard typing!
  function romanToDev(input) {
    if (!input) return "";
    // If already contains Devanāgarī, keep verbatim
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
    const VOW_IND = [
      ["ai","ऐ"],["au","औ"],["aa","आ"],["ā","आ"],["A","आ"],["ii","ई"],["ī","ई"],["I","ई"],
      ["uu","ऊ"],["ū","ऊ"],["U","ऊ"],["ṝ","ॠ"],["RR","ॠ"],["ṛ","ऋ"],["R","ऋ"],["ḷ","ऌ"],["L","ऌ"],
      ["a","अ"],["i","इ"],["u","उ"],["e","ए"],["o","ओ"],
    ];
    const VOW_MAT = {
      "अ":"","आ":"ा","इ":"ि","ई":"ी","उ":"ु","ऊ":"ू","ऋ":"ृ","ॠ":"ॄ","ऌ":"ॢ","ए":"े","ऐ":"ै","ओ":"ो","औ":"ौ",
    };
    let out = "";
    let i = 0;
    while (i < s.length) {
      const rest = s.slice(i);
      if (rest[0] === "'" || rest[0] === "’") { out += "ऽ"; i++; continue; }
      if (rest[0] === "ṁ" || rest[0] === "ṃ" || rest[0] === "M") { out += "ं"; i++; continue; }
      if (rest[0] === "ḥ" || rest[0] === "H") { out += "ः"; i++; continue; }
      if (rest.startsWith("m̐") || rest[0] === "~") { out += "ँ"; i += rest.startsWith("m̐") ? 2 : 1; continue; }

      let matchedC = null;
      for (const [rom, dev] of CONS) {
        if (rest.startsWith(rom)) { matchedC = [rom, dev]; break; }
      }
      if (matchedC) {
        i += matchedC[0].length;
        const afterC = s.slice(i);
        let matchedV = null;
        for (const [vrom, vdev] of VOW_IND) {
          if (afterC.startsWith(vrom)) { matchedV = [vrom, vdev]; break; }
        }
        if (matchedV) {
          out += matchedC[1] + VOW_MAT[matchedV[1]];
          i += matchedV[0].length;
        } else {
          out += matchedC[1] + "्";
        }
        continue;
      }

      let matchedV = null;
      for (const [vrom, vdev] of VOW_IND) {
        if (rest.startsWith(vrom)) { matchedV = [vrom, vdev]; break; }
      }
      if (matchedV) {
        out += matchedV[1];
        i += matchedV[0].length;
        continue;
      }

      out += s[i];
      i++;
    }
    return out;
  }

  function normAnswer(s) {
    return romanToDev(String(s || ""))
      .replace(/\s*\+\s*/g, " + ")
      .replace(/\s+/g, " ")
      .replace(/ṁ|ṃ/g, "ं")
      .trim();
  }

  function getFilteredItems() {
    return ITEMS.filter((it) => {
      const r = ruleMap.get(it.ruleId);
      if (ui.ruleFilter !== "all" && it.ruleId !== ui.ruleFilter) return false;
      if (ui.branch !== "all" && r?.branch !== ui.branch) return false;
      return true;
    });
  }

  function pickNextQuestion() {
    const pool = getFilteredItems();
    if (!pool.length) {
      ui.q = null;
      return;
    }
    const prevId = ui.q?.item?.id;
    const candidates = pool.length > 1 ? pool.filter((x) => x.id !== prevId) : pool;
    const item = candidates[Math.floor(Math.random() * candidates.length)];
    const rule = ruleMap.get(item.ruleId);

    const isSplit = ui.tab === "viccheda";
    const correctAns = isSplit ? `${item.p1} + ${item.p2}` : item.joined;
    const distractors = isSplit ? item.sDist : item.jDist;
    const opts = [correctAns, ...distractors].sort(() => Math.random() - 0.5);

    ui.q = { item, rule, isSplit, correctAns, opts };
    ui.answered = false;
    ui.chosenText = "";
    ui.isCorrect = false;
    ui.typedVal = "";
  }

  function buildWrongDiagnostic(q, chosenStr) {
    const { item, rule, isSplit, correctAns } = q;
    const whyWrong = isSplit
      ? `You chose <strong class="sa">${esc(chosenStr)}</strong> (${esc(devToIast(chosenStr))}), which either breaks across a non-morphemic boundary or supplies phonemes that do not yield <span class="sa">${esc(item.joined)}</span> under <strong>${esc(rule.name)}</strong>.`
      : `You chose <strong class="sa">${esc(chosenStr)}</strong> (${esc(devToIast(chosenStr))}), which does not apply the exact phonological substitution required for <span class="sa">${esc(item.p1)} + ${esc(item.p2)}</span>.`;

    const whyRight = `<strong>${esc(rule.name)} (${esc(rule.name_sa)})</strong> · <em>${esc(rule.sutra)}</em><br>`
      + `<strong>Rule:</strong> ${esc(rule.rule)}<br>`
      + `<strong>Prakriyā:</strong> <span class="sa" style="color:var(--accent,#f6d38b);font-weight:700">${esc(item.step)}</span><br>`
      + `<strong>Answer:</strong> <strong class="sa">${esc(correctAns)}</strong> (${esc(devToIast(correctAns))}) — <em>${esc(item.meaning)}</em>`;

    if (window.SastrasvamExplain?.renderDiagnosticBox) {
      return window.SastrasvamExplain.renderDiagnosticBox(whyWrong, whyRight);
    }
    return `<div>${whyWrong}<br>${whyRight}</div>`;
  }

  function buildDrillTab() {
    const pool = getFilteredItems();
    const isSplit = ui.tab === "viccheda";
    if (!ui.q || ui.q.isSplit !== isSplit || !pool.some((x) => x.id === ui.q.item.id)) {
      pickNextQuestion();
    }

    const activeRuleObj = ui.ruleFilter !== "all" ? ruleMap.get(ui.ruleFilter) : null;

    const filterRow = `
      <div class="sn-filter-row">
        <div class="sn-branch-pills">
          ${["all", "Svara", "Vyañjana", "Visarga"].map((b) => `
            <button type="button" class="rd-pill-btn ${ui.branch === b && ui.ruleFilter === "all" ? "active" : ""}" data-sn-branch="${b}">
              ${b === "all" ? `All Branches (${ITEMS.length})` : b === "Svara" ? "स्वर · Svara" : b === "Vyañjana" ? "व्यञ्जन · Hal" : "विसर्ग · Visarga"}
            </button>`).join("")}
        </div>
        <div class="sn-mode-toggle">
          <button type="button" class="rd-sm-btn ${ui.inputMode === "mcq" ? "sn-act" : ""}" data-sn-imode="mcq">MCQ (4 Options)</button>
          <button type="button" class="rd-sm-btn ${ui.inputMode === "type" ? "sn-act" : ""}" data-sn-imode="type">⌨ Type Recall (IAST → देव)</button>
        </div>
      </div>
      ${activeRuleObj ? `
        <div class="sn-focus-banner">
          <span>Focused Drill: <strong>${esc(activeRuleObj.name)}</strong> · <span class="sa">${esc(activeRuleObj.sutra)}</span></span>
          <button type="button" class="rd-sm-btn" id="sn-clear-rule">✕ All Rules</button>
        </div>` : ""}`;

    if (!ui.q) {
      return `${filterRow}<div class="rd-empty">No Sandhi items match this filter.</div>`;
    }

    const q = ui.q;
    const { item, rule, correctAns } = q;

    const promptMain = isSplit
      ? `<span class="sa">${esc(item.joined)}</span>`
      : `<span class="sa">${esc(item.p1)}</span> <span class="sn-plus">+</span> <span class="sa">${esc(item.p2)}</span>`;

    const promptSub = isSplit
      ? `<span style="font-family:monospace;color:#93b4f5">${esc(devToIast(item.joined))}</span> · <em>"${esc(item.meaning)}"</em><br>Choose or type the exact <strong>Sandhi-Viccheda (Word 1 + Word 2)</strong>:`
      : `<span style="font-family:monospace;color:#93b4f5">${esc(devToIast(item.p1))} + ${esc(devToIast(item.p2))}</span> · <em>"${esc(item.meaning)}"</em><br>Apply <strong>${esc(rule.branch)} Sandhi</strong> to form the fused Sanskrit word:`;

    let interactionHtml = "";
    if (ui.inputMode === "mcq") {
      interactionHtml = `
        <div class="ap-opts" id="sn-opts">
          ${q.opts.map((opt) => {
            let cls = "ap-opt-btn";
            if (ui.answered) {
              if (opt === correctAns) cls += " correct";
              else if (opt === ui.chosenText) cls += " wrong";
            }
            return `<button type="button" class="${cls}" data-sn-opt="${esc(opt)}" ${ui.answered ? "disabled" : ""}>
              <span class="sa" style="font-size:1.15rem;font-weight:700">${esc(opt)}</span>
              <span style="display:block;font-family:monospace;font-size:0.78rem;color:#93b4f5;margin-top:0.12rem">${esc(devToIast(opt))}</span>
            </button>`;
          }).join("")}
        </div>`;
    } else {
      const livePreview = romanToDev(ui.typedVal);
      interactionHtml = `
        <form class="sn-type-box" id="sn-type-form">
          <div class="sn-type-hint">
            Type in <strong>Devanāgarī</strong> or <strong>IAST / Harvard-Kyoto</strong> (${isSplit ? "e.g., <code>jagat + IzaH</code> or <code>jagat + īśaḥ</code>" : "e.g., <code>jagadIzaH</code> or <code>jagadīśaḥ</code>"}):
          </div>
          <div class="sn-type-row">
            <input type="text" id="sn-type-inp" class="avy-search" value="${esc(ui.typedVal)}" placeholder="${isSplit ? "word1 + word2" : "fused form..."}" ${ui.answered ? "disabled" : ""} autocomplete="off" />
            <button type="submit" class="ap-cta-btn" ${ui.answered ? "disabled" : ""}>Check Answer</button>
          </div>
          <div class="sn-preview-line">Live Devanāgarī Preview: <strong class="sa" id="sn-live-dev">${esc(livePreview || "—")}</strong></div>
        </form>`;
    }

    let fbHtml = "";
    if (ui.answered) {
      if (ui.isCorrect) {
        fbHtml = `
          <div class="ap-feedback ok">
            <strong>✓ Exact ${esc(rule.name)}!</strong>
            <div style="margin-top:0.35rem;font-size:0.86rem;line-height:1.55">
              <strong>Sūtra:</strong> <span class="sa">${esc(rule.sutra)}</span><br>
              <strong>Prakriyā:</strong> <span class="sa" style="color:var(--accent,#f6d38b);font-weight:700">${esc(item.step)}</span>
            </div>
          </div>`;
      } else {
        fbHtml = `<div class="ap-feedback bad">${buildWrongDiagnostic(q, ui.chosenText)}</div>`;
      }
    }

    return `
      ${filterRow}
      <div class="ap-exam-meta" style="margin-bottom:0.7rem">
        <span>${isSplit ? "✂ Sandhi-Viccheda (Split)" : "🔗 Sandhi-Yojana (Join)"} · Pool: <strong>${pool.length}</strong></span>
        <span>Score: <strong>${ui.score} / ${ui.total}</strong> · Streak: <strong>${ui.streak}</strong></span>
      </div>
      <div class="ap-q-box">
        <div class="ap-q-badge">${esc(rule.branch)} Sandhi (${esc(rule.branch_sa)})</div>
        <div class="ap-q-main" style="font-size:2rem;display:flex;align-items:center;justify-content:center;gap:0.55rem;flex-wrap:wrap">
          ${promptMain}
          <button type="button" class="rd-sm-btn" id="sn-say-prompt" title="Pronounce">🔊</button>
        </div>
        <div class="ap-q-sub">${promptSub}</div>
      </div>
      ${interactionHtml}
      ${fbHtml}
      <div class="ap-modal-footer" style="margin-top:0.75rem">
        ${ui.answered ? `<button type="button" class="ap-cta-btn" id="sn-next-q">Next Sandhi →</button>` : ""}
      </div>`;
  }

  function buildMatrixTab() {
    const branches = ["Svara", "Vyañjana", "Visarga"];
    return `
      <div class="sn-matrix-intro">
        Complete <strong>Laghusiddhāntakaumudī Sandhi-Prakaraṇa</strong> (22 Pāṇinian rules across Svara, Vyañjana &amp; Visarga). Click <strong>Drill Rule →</strong> on any card to practice that exact sūtra immediately.
      </div>
      ${branches.map((br) => {
        const list = RULES.filter((r) => r.branch === br);
        const brSa = list[0]?.branch_sa || "";
        return `
          <div class="sn-branch-block">
            <h3 class="sn-branch-head">${br} Sandhi <span class="sa">(${brSa})</span> · ${list.length} Rules</h3>
            <div class="sn-rule-grid">
              ${list.map((r) => {
                const exs = ITEMS.filter((it) => it.ruleId === r.id);
                return `
                  <div class="sn-rule-card">
                    <div class="sn-rc-top">
                      <div>
                        <div class="sn-rc-name">${esc(r.name)} <span class="sa">(${esc(r.name_sa)})</span></div>
                        <div class="sn-rc-sutra sa">${esc(r.sutra)}</div>
                      </div>
                      <button type="button" class="rd-act-btn" data-sn-drill-rule="${esc(r.id)}">Drill (${exs.length}) →</button>
                    </div>
                    <div class="sn-rc-formula sa">${esc(r.formula)}</div>
                    <div class="sn-rc-desc">${esc(r.rule)}</div>
                    <div class="sn-rc-exs">
                      ${exs.slice(0, 3).map((e) => `
                        <button type="button" class="sn-ex-pill" data-sn-say="${esc(e.joined)}" title="${esc(e.meaning)} — click to listen">
                          <span class="sa">${esc(e.p1)} + ${esc(e.p2)} = <strong>${esc(e.joined)}</strong></span> 🔊
                        </button>`).join("")}
                    </div>
                  </div>`;
              }).join("")}
            </div>
          </div>`;
      }).join("")}`;
  }

  function isSandhiRoute() {
    const p = (window.location.pathname || "/").replace(/\/+$/, "") || "/";
    return p === "/sandhi";
  }

  function renderSandhiIfActive() {
    if (!isSandhiRoute()) return false;
    const ph = document.getElementById("section-placeholder");
    if (!ph) return false;
    ph.classList.remove("hidden");

    const bodyHtml = ui.tab === "matrix" ? buildMatrixTab() : buildDrillTab();

    ph.innerHTML = `
      <div class="rd-shell">
        <div class="rd-header">
          <div>
            <h2 class="rd-title">Pāṇinian Sandhi Workbench <span class="sa">(सन्धिप्रकरणम्)</span></h2>
            <p class="rd-sub">Master Svara, Vyañjana, and Visarga Sandhi with split/join drills, live IAST→Devanāgarī typed recall, and exact Aṣṭādhyāyī sūtras.</p>
          </div>
          <div class="ap-tabs" style="margin:0">
            <button type="button" class="ap-tab-btn ${ui.tab === "viccheda" ? "active" : ""}" data-sn-tab="viccheda">✂ Viccheda (Split)</button>
            <button type="button" class="ap-tab-btn ${ui.tab === "yojana" ? "active" : ""}" data-sn-tab="yojana">🔗 Yojana (Join)</button>
            <button type="button" class="ap-tab-btn ${ui.tab === "matrix" ? "active" : ""}" data-sn-tab="matrix">📜 22-Rule Matrix</button>
          </div>
        </div>
        <div class="rd-body">${bodyHtml}</div>
      </div>`;

    wireEvents(ph);
    return true;
  }

  function wireEvents(ph) {
    ph.querySelectorAll("[data-sn-tab]").forEach((b) => {
      b.onclick = () => {
        ui.tab = b.dataset.snTab;
        if (ui.tab !== "matrix") pickNextQuestion();
        renderSandhiIfActive();
      };
    });

    ph.querySelectorAll("[data-sn-branch]").forEach((b) => {
      b.onclick = () => {
        ui.branch = b.dataset.snBranch;
        ui.ruleFilter = "all";
        pickNextQuestion();
        renderSandhiIfActive();
      };
    });

    ph.querySelectorAll("[data-sn-imode]").forEach((b) => {
      b.onclick = () => {
        ui.inputMode = b.dataset.snImode;
        ui.typedVal = "";
        renderSandhiIfActive();
      };
    });

    const clrRule = ph.querySelector("#sn-clear-rule");
    if (clrRule) {
      clrRule.onclick = () => {
        ui.ruleFilter = "all";
        pickNextQuestion();
        renderSandhiIfActive();
      };
    }

    const sayPrompt = ph.querySelector("#sn-say-prompt");
    if (sayPrompt && ui.q) {
      sayPrompt.onclick = () => speakSa(ui.q.isSplit ? ui.q.item.joined : `${ui.q.item.p1} ${ui.q.item.p2}`);
    }

    ph.querySelectorAll("[data-sn-opt]").forEach((btn) => {
      btn.onclick = () => {
        if (ui.answered || !ui.q) return;
        ui.answered = true;
        ui.chosenText = btn.dataset.snOpt;
        ui.total += 1;
        ui.isCorrect = ui.chosenText === ui.q.correctAns;
        if (ui.isCorrect) { ui.score += 1; ui.streak += 1; speakSa(ui.q.item.joined); }
        else { ui.streak = 0; }
        renderSandhiIfActive();
      };
    });

    const typeInp = ph.querySelector("#sn-type-inp");
    const liveDev = ph.querySelector("#sn-live-dev");
    if (typeInp) {
      if (!ui.answered) setTimeout(() => typeInp.focus(), 20);
      typeInp.oninput = () => {
        ui.typedVal = typeInp.value;
        if (liveDev) liveDev.textContent = romanToDev(ui.typedVal) || "—";
      };
    }

    const typeForm = ph.querySelector("#sn-type-form");
    if (typeForm) {
      typeForm.onsubmit = (e) => {
        e.preventDefault();
        if (ui.answered || !ui.q || !ui.typedVal.trim()) return;
        ui.answered = true;
        const converted = normAnswer(ui.typedVal);
        const expected = normAnswer(ui.q.correctAns);
        ui.chosenText = converted;
        ui.total += 1;
        ui.isCorrect = converted === expected || converted.replace(/\s+/g, "") === expected.replace(/\s+/g, "");
        if (ui.isCorrect) { ui.score += 1; ui.streak += 1; speakSa(ui.q.item.joined); }
        else { ui.streak = 0; }
        renderSandhiIfActive();
      };
    }

    const nextBtn = ph.querySelector("#sn-next-q");
    if (nextBtn) {
      nextBtn.onclick = () => {
        pickNextQuestion();
        renderSandhiIfActive();
      };
    }

    ph.querySelectorAll("[data-sn-drill-rule]").forEach((btn) => {
      btn.onclick = () => {
        ui.ruleFilter = btn.dataset.snDrillRule;
        ui.branch = "all";
        ui.tab = "viccheda";
        pickNextQuestion();
        renderSandhiIfActive();
      };
    });

    ph.querySelectorAll("[data-sn-say]").forEach((btn) => {
      btn.onclick = () => speakSa(btn.dataset.snSay);
    });
  }

  function bindNavHooks() {
    document.querySelectorAll(".nav-tab").forEach((tab) => {
      tab.addEventListener("click", () => setTimeout(renderSandhiIfActive, 55));
    });
    window.addEventListener("popstate", () => setTimeout(renderSandhiIfActive, 55));
    document.addEventListener("keydown", (e) => {
      if (!isSandhiRoute() || ui.tab === "matrix") return;
      if (e.key === "Enter" && ui.answered) {
        const nb = document.getElementById("sn-next-q");
        if (nb) { e.preventDefault(); nb.click(); }
      }
    });
  }

  function init() {
    bindNavHooks();
    renderSandhiIfActive();
    setTimeout(renderSandhiIfActive, 220);
  }

  window.SastrasvamSandhi = {
    renderSandhiIfActive,
    romanToDev,
    RULES,
    ITEMS,
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();"""
SANDHI_CSS = r"""/* ==================== Phase 2: Interactive Pāṇinian Sandhi Workbench (/sandhi) ==================== */
.sn-filter-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.6rem;
  margin-bottom: 0.75rem;
}
.sn-branch-pills,
.sn-mode-toggle {
  display: flex;
  flex-wrap: wrap;
  gap: 0.38rem;
}
.rd-sm-btn.sn-act {
  background: rgba(99, 102, 241, 0.22);
  border-color: rgba(129, 140, 248, 0.6);
  color: #c7d2fe;
}
html[data-theme="light"] .rd-sm-btn.sn-act {
  background: #eef2ff;
  color: #3730a3;
}
.sn-focus-banner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.5rem;
  padding: 0.55rem 0.85rem;
  border-radius: 11px;
  background: rgba(224, 169, 82, 0.12);
  border: 1px solid rgba(224, 169, 82, 0.4);
  margin-bottom: 0.75rem;
  font-size: 0.84rem;
}
.sn-plus {
  color: var(--accent, #e0a952);
  font-weight: 700;
  margin: 0 0.25rem;
}

/* Active Typed Recall Box */
.sn-type-box {
  margin-top: 0.75rem;
  padding: 0.9rem 1rem;
  border-radius: 14px;
  background: rgba(15, 23, 42, 0.55);
  border: 1px solid rgba(148, 163, 184, 0.22);
  display: flex;
  flex-direction: column;
  gap: 0.6rem;
}
html[data-theme="light"] .sn-type-box { background: #ffffff; }
.sn-type-hint {
  font-size: 0.82rem;
  color: var(--vv-muted, #94a3b8);
}
.sn-type-row {
  display: flex;
  gap: 0.55rem;
  flex-wrap: wrap;
}
.sn-type-row input {
  flex: 1 1 220px;
  font-size: 1rem !important;
}
.sn-preview-line {
  font-size: 0.86rem;
  color: var(--vv-muted, #94a3b8);
}
.sn-preview-line strong {
  font-size: 1.24rem;
  color: var(--accent, #f6d38b);
  margin-left: 0.35rem;
}
html[data-theme="light"] .sn-preview-line strong { color: #9a5b0c; }

/* 22-Rule Pāṇinian Matrix */
.sn-matrix-intro {
  padding: 0.75rem 0.95rem;
  border-radius: 12px;
  background: rgba(224, 169, 82, 0.09);
  border: 1px solid rgba(224, 169, 82, 0.28);
  font-size: 0.85rem;
  margin-bottom: 1rem;
}
.sn-branch-block {
  margin-bottom: 1.25rem;
}
.sn-branch-head {
  font-size: 1.02rem;
  color: var(--accent, #f6d38b);
  margin: 0 0 0.6rem;
  padding-bottom: 0.35rem;
  border-bottom: 1px solid rgba(148, 163, 184, 0.16);
}
html[data-theme="light"] .sn-branch-head { color: #9a5b0c; }
.sn-rule-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
  gap: 0.75rem;
}
.sn-rule-card {
  background: var(--vv-card-bg, linear-gradient(180deg, #101726 0%, #0c1220 100%));
  border: 1px solid rgba(148, 163, 184, 0.2);
  border-radius: 14px;
  padding: 0.82rem 0.95rem;
  display: flex;
  flex-direction: column;
  gap: 0.45rem;
}
.sn-rc-top {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 0.5rem;
}
.sn-rc-name {
  font-size: 0.94rem;
  font-weight: 700;
  color: var(--text, #f8fafc);
}
.sn-rc-sutra {
  font-size: 0.76rem;
  color: var(--accent, #e0a952);
  margin-top: 0.12rem;
}
html[data-theme="light"] .sn-rc-sutra { color: #9a5b0c; }
.sn-rc-formula {
  font-size: 0.8rem;
  padding: 0.36rem 0.58rem;
  border-radius: 8px;
  background: rgba(99, 102, 241, 0.12);
  border: 1px solid rgba(129, 140, 248, 0.25);
  color: #c7d2fe;
}
html[data-theme="light"] .sn-rc-formula {
  background: #eef2ff;
  color: #3730a3;
}
.sn-rc-desc {
  font-size: 0.8rem;
  line-height: 1.48;
  color: var(--vv-muted, #cbd5e1);
}
.sn-rc-exs {
  display: flex;
  flex-wrap: wrap;
  gap: 0.35rem;
  margin-top: 0.15rem;
}
.sn-ex-pill {
  padding: 0.24rem 0.56rem;
  border-radius: 999px;
  border: 1px solid rgba(224, 169, 82, 0.3);
  background: rgba(224, 169, 82, 0.08);
  color: var(--text, #e2e8f0);
  font-size: 0.76rem;
  cursor: pointer;
}
.sn-ex-pill:hover {
  background: rgba(224, 169, 82, 0.2);
}
html[data-theme="light"] .sn-ex-pill {
  background: #fef7e6;
  color: #1c1917;
}

@media (max-width: 768px) {
  .sn-rule-grid { grid-template-columns: 1fr; }
  .sn-branch-pills, .sn-mode-toggle {
    flex-wrap: nowrap;
    overflow-x: auto;
    width: 100%;
    scrollbar-width: none;
  }
  .sn-branch-pills > *, .sn-mode-toggle > * { flex: 0 0 auto; white-space: nowrap; }
}"""


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "app.js").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\install_phase2_sandhi_lab.py")


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = read_norm(p)

    tab_html = '<button type="button" class="nav-tab" data-section="sandhi">Sandhi</button>'
    if 'data-section="sandhi"' not in html:
        for anchor in [
            '<button type="button" class="nav-tab" data-section="reader">Reader</button>',
            '<button type="button" class="nav-tab" data-section="avyaya">Avyayas</button>',
        ]:
            if anchor in html:
                html = html.replace(anchor, f"{anchor}\n      {tab_html}", 1)
                break
        else:
            html = html.replace("</nav>", f"      {tab_html}\n    </nav>", 1)

    sc = '<script src="/sastrasvam_sandhi.js"></script>'
    if sc not in html:
        for anchor in [
            '<script src="/sastrasvam_reader.js"></script>',
            '<script src="/sastrasvam_card_dialog.js"></script>',
        ]:
            if anchor in html:
                html = html.replace(anchor, f"{anchor}\n  {sc}", 1)
                break
        else:
            html = html.replace("</body>", f"  {sc}\n</body>", 1)

    p.write_text(html, encoding="utf-8")
    print("index.html: added Sandhi nav tab & wired /sastrasvam_sandhi.js")


def patch_app_js(root: Path) -> None:
    p = root / "app.js"
    js = read_norm(p)

    if "sandhi:" not in js:
        if "reader:" in js:
            js = re.sub(
                r'(reader:\s*\{[^\n]+\},?)',
                r'\1\n  sandhi: { title: "Pāṇinian Sandhi Workbench (सन्धिप्रकरणम्)", desc: "Interactive Sandhi-Viccheda, Sandhi-Yojana, live IAST typed recall & 22-Rule Matrix." },',
                js,
                count=1,
            )
        elif "avyaya:" in js:
            js = re.sub(
                r'(avyaya:\s*\{[^\n]+\},?)',
                r'\1\n  sandhi: { title: "Pāṇinian Sandhi Workbench (सन्धिप्रकरणम्)", desc: "Interactive Sandhi-Viccheda, Sandhi-Yojana, live IAST typed recall & 22-Rule Matrix." },',
                js,
                count=1,
            )

    if "window.SastrasvamSandhi?.renderSandhiIfActive?.();" not in js:
        if 'if (sec === "reader") window.SastrasvamReader?.renderReaderIfActive?.();' in js:
            js = js.replace(
                'if (sec === "reader") window.SastrasvamReader?.renderReaderIfActive?.();',
                'if (sec === "reader") window.SastrasvamReader?.renderReaderIfActive?.();\n  if (sec === "sandhi") window.SastrasvamSandhi?.renderSandhiIfActive?.();',
                1,
            )
        elif "window.SastrasvamGrammarDecks?.renderActiveModule?.();" in js:
            js = js.replace(
                "window.SastrasvamGrammarDecks?.renderActiveModule?.();",
                'window.SastrasvamGrammarDecks?.renderActiveModule?.();\n  if (sec === "sandhi") window.SastrasvamSandhi?.renderSandhiIfActive?.();',
                1,
            )

    p.write_text(js, encoding="utf-8")
    print("app.js: registered /sandhi route")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    if not p.exists():
        return
    css = read_norm(p)
    marker = "/* ==================== Phase 2: Interactive Pāṇinian Sandhi Workbench (/sandhi) ==================== */"
    if marker in css:
        css = css[: css.index(marker)].rstrip() + "\n\n" + SANDHI_CSS.strip() + "\n"
    else:
        css = css.rstrip() + "\n\n" + SANDHI_CSS.strip() + "\n"
    p.write_text(css, encoding="utf-8")
    print("styles.css: installed Sandhi Workbench styling")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    asset = '"/sastrasvam_sandhi.js"'
    if asset not in sw:
        for anchor in ['"/sastrasvam_reader.js"', '"/sastrasvam_card_dialog.js"', '"/sastrasvam_peak.js"']:
            if anchor in sw:
                sw = sw.replace(anchor, f'{anchor},\n  {asset}', 1)
                break
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 60)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        print(f"sw.js: precached /sastrasvam_sandhi.js & ensured cache sastrasvam-v{next_v}")
    p.write_text(sw, encoding="utf-8")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")

    s_js = root / "sastrasvam_sandhi.js"
    s_js.write_text(SANDHI_JS.strip() + "\n", encoding="utf-8")
    print(f"sastrasvam_sandhi.js: wrote {s_js.stat().st_size:,} bytes")

    patch_index_html(root)
    patch_app_js(root)
    patch_styles_css(root)
    patch_sw_js(root)

    print("\n=== PHASE 2 COMPLETE: INTERACTIVE PĀṆINIAN SANDHI WORKBENCH (/sandhi) ===")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "Phase 2: Add Paninian Sandhi Workbench (Viccheda, Yojana, IAST typed recall & 22-Rule Matrix)"')
    print("  git push")


if __name__ == "__main__":
    main()
