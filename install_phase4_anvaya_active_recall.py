#!/usr/bin/env python3
r"""
Śāstrasvam — Phase 4: Anvaya & Kāraka Syntax Lab (/anvaya) + Active Typed Recall Mode
=====================================================================================
Bridges word-level morphology to full-sentence syntax and active production:

  1. Anvaya & Kāraka Syntax Lab (`/anvaya` · `sastrasvam_anvaya.js`):
     • Tab 1: Anvaya Builder — 24 curated verses across 3 difficulty levels
       (Subhāṣitas, Bhagavad Gītā, Upaniṣads). Tap scrambled Padaccheda tiles
       into logical prose order with hints, audio, and per-word Kāraka breakdowns.
     • Tab 2: Kāraka Role Drill — Identify Kartā, Karma, Karaṇa, Sampradāna,
       Apādāna, Adhikaraṇa, Sambandha (Ṣaṣṭhī), or Kriyāpada inside real verses
       with contrastive wrong-vs-right Aṣṭādhyāyī sūtra diagnostics.
     • Tab 3: 6-Kāraka Pāṇinian Reference Matrix (1.4.23–55 + 2.3.50).

  2. Active Production / Typed Recall Mode (`sastrasvam_active_recall.js`):
     • Adds a persistent `⌨ Active Typed Recall: ON / OFF` toggle to Dhātu MCQ,
       Avyaya MCQ, and Anti-Procrastination Modal quizzes (2× Recovery, Checkpoint,
       Day+1/Day+3 Error Log).
     • Conceals the 4 choices until you type the Sanskrit form (live IAST/HK →
       Devanāgarī preview) or English gloss, automatically firing native answer
       scoring & Recovery/Graduation tracking with zero fragile overrides.

  3. Clean Navigation & Offline Cache:
     • Adds `Anvaya` tab to `.module-nav`, registers `/anvaya` in `app.js`,
       precaches both new modules, and bumps `sw.js` to `sastrasvam-v62`.

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\install_phase4_anvaya_active_recall.py
"""

from __future__ import annotations

import re
from pathlib import Path

ANVAYA_JS = r"""/* =========================================================================
 * Śāstrasvam — Phase 4A: Anvaya & Kāraka Syntax Builder (/anvaya)
 * =========================================================================
 * Trains genuine Sanskrit sentence-parsing fluency across 3 interactive tabs:
 *   • Tab 1: Anvaya Builder — Tap scrambled Padaccheda tiles from 24 curated
 *     Subhāṣita, Gītā & Upaniṣad verses to reconstruct logical prose order
 *     (Kartā → Karma → Karaṇa/Adhikaraṇa → Kriyāpada) with per-word Kāraka
 *     feedback, hints, and Sanskrit audio.
 *   • Tab 2: Kāraka Role Drill — Identify the exact Pāṇinian Kāraka role
 *     (Kartā, Karma, Karaṇa, Sampradāna, Apādāna, Adhikaraṇa, Sambandha,
 *     or Kriyāpada) of a highlighted word inside a real verse, with
 *     contrastive wrong-vs-right sūtra diagnostics.
 *   • Tab 3: 6-Kāraka Pāṇinian Reference Matrix (with exact Aṣṭādhyāyī
 *     sūtras, Kartari vs Karmaṇi Vibhaktis, and why Ṣaṣṭhī is non-Kāraka).
 * ========================================================================= */
(function () {
  const KARAKAS = {
  "Kartā": {
    "sa": "कर्ता (प्रथमा · कर्तरि)",
    "sutra": "स्वतन्त्रः कर्ता (Pāṇ. 1.4.54)",
    "q": "कः / का / किम्? (Who performs the action?)",
    "vibhakti": "Nominative (प्रथमा) in Kartari · Instrumental (तृतीया) in Karmaṇi",
    "desc": "The independent agent who initiates or performs the verbal action."
  },
  "Karma": {
    "sa": "कर्म (द्वितीया · कर्तरि)",
    "sutra": "कर्तुरीप्सिततमं कर्म (Pāṇ. 1.4.49)",
    "q": "कम् / काम् / किम्? (Whom / What is directly acted upon?)",
    "vibhakti": "Accusative (द्वितीया) in Kartari · Nominative (प्रथमा) in Karmaṇi",
    "desc": "The direct object most directly desired or reached by the agent's action."
  },
  "Karaṇa": {
    "sa": "करणम् (तृतीया)",
    "sutra": "साधकतमं करणम् (Pāṇ. 1.4.42)",
    "q": "केन / कया? (By what means / instrument?)",
    "vibhakti": "Instrumental (तृतीया)",
    "desc": "The most effective means or instrument by which the action is accomplished."
  },
  "Sampradāna": {
    "sa": "सम्प्रदानम् (चतुर्थी)",
    "sutra": "कर्मणा यमभिप्रैति स सम्प्रदानम् (Pāṇ. 1.4.32)",
    "q": "कस्मै / कस्यै? (To whom / For whose sake?)",
    "vibhakti": "Dative (चतुर्थी)",
    "desc": "The recipient or beneficiary whom the agent intends to connect with the object."
  },
  "Apādāna": {
    "sa": "अपादानम् (पञ्चमी)",
    "sutra": "ध्रुवमपायेऽपादानम् (Pāṇ. 1.4.24)",
    "q": "कस्मात् / कस्याः? (From where / From what source?)",
    "vibhakti": "Ablative (पञ्चमी)",
    "desc": "The fixed point of departure, separation, origin, or cause of fear/learning."
  },
  "Adhikaraṇa": {
    "sa": "अधिकरणम् (सप्तमी)",
    "sutra": "आधारोऽधिकरणम् (Pāṇ. 1.4.45)",
    "q": "कुत्र / कस्मिन्? (Where / In what / When?)",
    "vibhakti": "Locative (सप्तमी)",
    "desc": "The physical, conceptual, or temporal locus/support where the action takes place."
  },
  "Sambandha": {
    "sa": "सम्बन्धः (षष्ठी · न कारकम्)",
    "sutra": "षष्ठी शेषे (Pāṇ. 2.3.50)",
    "q": "कस्य / कस्याः? (Of whom / Whose?)",
    "vibhakti": "Genitive (षष्ठी)",
    "desc": "Connects noun to noun (possession/part-whole). Strictly NOT one of the 6 Kārakas because it relates to a noun rather than directly to the verb."
  },
  "Kriyāpada": {
    "sa": "क्रियापदम् (तिङन्तम्)",
    "sutra": "लः कर्मणि च भावे चाकर्मकेभ्यः (Pāṇ. 3.4.69)",
    "q": "किं करोति / भवति? (What is the action / state?)",
    "vibhakti": "Finite Verb (Tiṅanta) or Predicate Participle",
    "desc": "The central verbal action around which all 6 Kārakas orbit and take their grammatical cases."
  }
};
  const VERSES = [
  {
    "id": "anv01",
    "level": 1,
    "source": "Subhāṣita · Hitopadeśa Intro",
    "shloka": "विद्या ददाति विनयं विनयाद्याति पात्रताम् ।",
    "translation": "True knowledge bestows humility; from humility one attains worthiness.",
    "anvaya": [
      {
        "w": "विद्या",
        "iast": "vidyā",
        "vib": "प्रथमा एक. (Fem.)",
        "role": "Kartā",
        "gloss": "knowledge"
      },
      {
        "w": "विनयम्",
        "iast": "vinayam",
        "vib": "द्वितीया एक. (Masc.)",
        "role": "Karma",
        "gloss": "humility"
      },
      {
        "w": "ददाति",
        "iast": "dadāti",
        "vib": "लट् प्र·एक (दा 3U)",
        "role": "Kriyāpada",
        "gloss": "bestows"
      },
      {
        "w": "विनयात्",
        "iast": "vinayāt",
        "vib": "पञ्चमी एक. (Masc.)",
        "role": "Apādāna",
        "gloss": "from humility"
      },
      {
        "w": "पात्रताम्",
        "iast": "pātratām",
        "vib": "द्वितीया एक. (Fem.)",
        "role": "Karma",
        "gloss": "worthiness"
      },
      {
        "w": "याति",
        "iast": "yāti",
        "vib": "लट् प्र·एक (या 2P)",
        "role": "Kriyāpada",
        "gloss": "attains"
      }
    ]
  },
  {
    "id": "anv02",
    "level": 1,
    "source": "Subhāṣita · Pañcatantra",
    "shloka": "उद्यमेन हि सिध्यन्ति कार्याणि न मनोरथैः ।",
    "translation": "Indeed, undertakings succeed through diligent effort, not through mere wishes.",
    "anvaya": [
      {
        "w": "कार्याणि",
        "iast": "kāryāṇi",
        "vib": "प्रथमा बहु. (Neut.)",
        "role": "Kartā",
        "gloss": "undertakings"
      },
      {
        "w": "उद्यमेन",
        "iast": "udyamena",
        "vib": "तृतीया एक. (Masc.)",
        "role": "Karaṇa",
        "gloss": "by diligent effort"
      },
      {
        "w": "हि",
        "iast": "hi",
        "vib": "अव्ययम्",
        "role": "Avyaya",
        "gloss": "indeed"
      },
      {
        "w": "सिध्यन्ति",
        "iast": "sidhyanti",
        "vib": "लट् प्र·बहु (सिध् 4P)",
        "role": "Kriyāpada",
        "gloss": "succeed"
      },
      {
        "w": "मनोरथैः",
        "iast": "manorathaiḥ",
        "vib": "तृतीया बहु. (Masc.)",
        "role": "Karaṇa",
        "gloss": "by mere wishes"
      },
      {
        "w": "न",
        "iast": "na",
        "vib": "अव्ययम्",
        "role": "Avyaya",
        "gloss": "not"
      }
    ]
  },
  {
    "id": "anv03",
    "level": 1,
    "source": "Subhāṣita · Nītiśataka",
    "shloka": "सत्येन धार्यते पृथ्वी सत्येन तपते रविः ।",
    "translation": "By Truth the earth is upheld; by Truth the sun shines brightly.",
    "anvaya": [
      {
        "w": "पृथ्वी",
        "iast": "pṛthvī",
        "vib": "प्रथमा एक. (Fem. · कर्मणि)",
        "role": "Karma",
        "gloss": "the earth (passive subject)"
      },
      {
        "w": "सत्येन",
        "iast": "satyena",
        "vib": "तृतीया एक. (Neut.)",
        "role": "Karaṇa",
        "gloss": "by Truth"
      },
      {
        "w": "धार्यते",
        "iast": "dhāryate",
        "vib": "लट् कर्मणि प्र·एक (धृ+णिच्)",
        "role": "Kriyāpada",
        "gloss": "is upheld"
      },
      {
        "w": "रविः",
        "iast": "raviḥ",
        "vib": "प्रथमा एक. (Masc.)",
        "role": "Kartā",
        "gloss": "the Sun"
      },
      {
        "w": "सत्येन",
        "iast": "satyena",
        "vib": "तृतीया एक. (Neut.)",
        "role": "Karaṇa",
        "gloss": "by Truth"
      },
      {
        "w": "तपते",
        "iast": "tapate",
        "vib": "लट् प्र·एक (तप् 1A)",
        "role": "Kriyāpada",
        "gloss": "shines / radiates"
      }
    ]
  },
  {
    "id": "anv04",
    "level": 1,
    "source": "Subhāṣita · Cāṇakya Nīti",
    "shloka": "परोपकाराय फलन्ति वृक्षाः परोपकाराय वहन्ति नद्यः ।",
    "translation": "Trees bear fruit for the welfare of others; rivers flow for the welfare of others.",
    "anvaya": [
      {
        "w": "वृक्षाः",
        "iast": "vṛkṣāḥ",
        "vib": "प्रथमा बहु. (Masc.)",
        "role": "Kartā",
        "gloss": "trees"
      },
      {
        "w": "परोपकाराय",
        "iast": "paropakārāya",
        "vib": "चतुर्थी एक. (Masc.)",
        "role": "Sampradāna",
        "gloss": "for helping others"
      },
      {
        "w": "फलन्ति",
        "iast": "phalanti",
        "vib": "लट् प्र·बहु (फल् 1P)",
        "role": "Kriyāpada",
        "gloss": "bear fruit"
      },
      {
        "w": "नद्यः",
        "iast": "nadyaḥ",
        "vib": "प्रथमा बहु. (Fem.)",
        "role": "Kartā",
        "gloss": "rivers"
      },
      {
        "w": "परोपकाराय",
        "iast": "paropakārāya",
        "vib": "चतुर्थी एक. (Masc.)",
        "role": "Sampradāna",
        "gloss": "for helping others"
      },
      {
        "w": "वहन्ति",
        "iast": "vahanti",
        "vib": "लट् प्र·बहु (वह् 1P)",
        "role": "Kriyāpada",
        "gloss": "flow"
      }
    ]
  },
  {
    "id": "anv05",
    "level": 1,
    "source": "Subhāṣita · Hitopadeśa",
    "shloka": "लोभात् क्रोधः प्रभवति लोभात् कामः प्रजायते ।",
    "translation": "From greed arises anger; from greed craving is born.",
    "anvaya": [
      {
        "w": "लोभात्",
        "iast": "lobhāt",
        "vib": "पञ्चमी एक. (Masc.)",
        "role": "Apādāna",
        "gloss": "from greed"
      },
      {
        "w": "क्रोधः",
        "iast": "krodhaḥ",
        "vib": "प्रथमा एक. (Masc.)",
        "role": "Kartā",
        "gloss": "anger"
      },
      {
        "w": "प्रभवति",
        "iast": "prabhavati",
        "vib": "लट् प्र·एक (प्र+भू 1P)",
        "role": "Kriyāpada",
        "gloss": "arises"
      },
      {
        "w": "लोभात्",
        "iast": "lobhāt",
        "vib": "पञ्चमी एक. (Masc.)",
        "role": "Apādāna",
        "gloss": "from greed"
      },
      {
        "w": "कामः",
        "iast": "kāmaḥ",
        "vib": "प्रथमा एक. (Masc.)",
        "role": "Kartā",
        "gloss": "craving"
      },
      {
        "w": "प्रजायते",
        "iast": "prajāyate",
        "vib": "लट् प्र·एक (प्र+जन् 4A)",
        "role": "Kriyāpada",
        "gloss": "is born"
      }
    ]
  },
  {
    "id": "anv06",
    "level": 1,
    "source": "Subhāṣita · Classical Proverb",
    "shloka": "अहिंसा परमो धर्मः धर्मो रक्षति रक्षितः ।",
    "translation": "Non-harm is the highest Dharma; Dharma, when protected, protects its protector.",
    "anvaya": [
      {
        "w": "अहिंसा",
        "iast": "ahiṁsā",
        "vib": "प्रथमा एक. (Fem.)",
        "role": "Kartā",
        "gloss": "non-harm"
      },
      {
        "w": "परमः धर्मः",
        "iast": "paramaḥ dharmaḥ",
        "vib": "प्रथमा एक. (Predicate)",
        "role": "Kartā",
        "gloss": "the highest Dharma"
      },
      {
        "w": "रक्षितः",
        "iast": "rakṣitaḥ",
        "vib": "प्रथमा एक. (क्त adj.)",
        "role": "Kartā",
        "gloss": "when protected"
      },
      {
        "w": "धर्मः",
        "iast": "dharmaḥ",
        "vib": "प्रथमा एक. (Masc.)",
        "role": "Kartā",
        "gloss": "Dharma"
      },
      {
        "w": "रक्षति",
        "iast": "rakṣati",
        "vib": "लट् प्र·एक (रक्ष् 1P)",
        "role": "Kriyāpada",
        "gloss": "protects"
      }
    ]
  },
  {
    "id": "anv07",
    "level": 1,
    "source": "Subhāṣita · Vidura Nīti",
    "shloka": "विद्वान् सर्वत्र पूज्यते न हि राजा कदाचन ।",
    "translation": "A wise scholar is revered everywhere; never so a king outside his realm.",
    "anvaya": [
      {
        "w": "विद्वान्",
        "iast": "vidvān",
        "vib": "प्रथमा एक. (Masc. · कर्मणि)",
        "role": "Karma",
        "gloss": "the wise scholar"
      },
      {
        "w": "सर्वत्र",
        "iast": "sarvatra",
        "vib": "अव्ययम् (स्थानवाचक)",
        "role": "Adhikaraṇa",
        "gloss": "everywhere"
      },
      {
        "w": "पूज्यते",
        "iast": "pūjyate",
        "vib": "लट् कर्मणि प्र·एक (पूज् 10U)",
        "role": "Kriyāpada",
        "gloss": "is revered"
      },
      {
        "w": "राजा",
        "iast": "rājā",
        "vib": "प्रथमा एक. (Masc.)",
        "role": "Karma",
        "gloss": "a king"
      },
      {
        "w": "कदाचन",
        "iast": "kadācana",
        "vib": "अव्ययम्",
        "role": "Avyaya",
        "gloss": "ever"
      },
      {
        "w": "न हि",
        "iast": "na hi",
        "vib": "अव्ययम्",
        "role": "Avyaya",
        "gloss": "certainly not"
      }
    ]
  },
  {
    "id": "anv08",
    "level": 1,
    "source": "Subhāṣita · Bhartṛhari",
    "shloka": "नमन्ति फलिनो वृक्षाः नमन्ति गुणिनो जनाः ।",
    "translation": "Fruit-laden trees bow gently down; virtuous people bow in humility.",
    "anvaya": [
      {
        "w": "फलिनः",
        "iast": "phalinaḥ",
        "vib": "प्रथमा बहु. (विशेषण)",
        "role": "Kartā",
        "gloss": "fruit-laden"
      },
      {
        "w": "वृक्षाः",
        "iast": "vṛkṣāḥ",
        "vib": "प्रथमा बहु. (Masc.)",
        "role": "Kartā",
        "gloss": "trees"
      },
      {
        "w": "नमन्ति",
        "iast": "namanti",
        "vib": "लट् प्र·बहु (नम् 1P)",
        "role": "Kriyāpada",
        "gloss": "bow down"
      },
      {
        "w": "गुणिनः",
        "iast": "guṇinaḥ",
        "vib": "प्रथमा बहु. (विशेषण)",
        "role": "Kartā",
        "gloss": "virtuous"
      },
      {
        "w": "जनाः",
        "iast": "janāḥ",
        "vib": "प्रथमा बहु. (Masc.)",
        "role": "Kartā",
        "gloss": "people"
      },
      {
        "w": "नमन्ति",
        "iast": "namanti",
        "vib": "लट् प्र·बहु (नम् 1P)",
        "role": "Kriyāpada",
        "gloss": "bow down"
      }
    ]
  },
  {
    "id": "anv09",
    "level": 2,
    "source": "Bhagavad Gītā 2.47",
    "shloka": "कर्मण्येवाधिकारस्ते मा फलेषु कदाचन ।",
    "translation": "Your authority is over action alone, never over its fruits at any time.",
    "anvaya": [
      {
        "w": "ते",
        "iast": "te",
        "vib": "षष्ठी एक. (युष्मद्)",
        "role": "Sambandha",
        "gloss": "your"
      },
      {
        "w": "अधिकारः",
        "iast": "adhikāraḥ",
        "vib": "प्रथमा एक. (Masc.)",
        "role": "Kartā",
        "gloss": "authority / right"
      },
      {
        "w": "कर्मणि",
        "iast": "karmaṇi",
        "vib": "सप्तमी एक. (Neut.)",
        "role": "Adhikaraṇa",
        "gloss": "in action"
      },
      {
        "w": "एव",
        "iast": "eva",
        "vib": "अव्ययम्",
        "role": "Avyaya",
        "gloss": "alone"
      },
      {
        "w": "फलेषु",
        "iast": "phaleṣu",
        "vib": "सप्तमी बहु. (Neut.)",
        "role": "Adhikaraṇa",
        "gloss": "in the fruits"
      },
      {
        "w": "कदाचन मा",
        "iast": "kadācana mā",
        "vib": "अव्ययम्",
        "role": "Avyaya",
        "gloss": "never (let it be)"
      }
    ]
  },
  {
    "id": "anv10",
    "level": 2,
    "source": "Bhagavad Gītā 4.39",
    "shloka": "श्रद्धावाँल्लभते ज्ञानं तत्परः संयतेन्द्रियः ।",
    "translation": "One endowed with faith, wholly devoted, and with mastered senses attains supreme Wisdom.",
    "anvaya": [
      {
        "w": "श्रद्धावान्",
        "iast": "śraddhāvān",
        "vib": "प्रथमा एक. (Masc.)",
        "role": "Kartā",
        "gloss": "one with faith"
      },
      {
        "w": "तत्परः",
        "iast": "tatparaḥ",
        "vib": "प्रथमा एक. (विशेषण)",
        "role": "Kartā",
        "gloss": "wholly devoted"
      },
      {
        "w": "संयतेन्द्रियः",
        "iast": "saṁyatendriyaḥ",
        "vib": "प्रथमा एक. (Bahuvrīhi)",
        "role": "Kartā",
        "gloss": "with mastered senses"
      },
      {
        "w": "ज्ञानम्",
        "iast": "jñānam",
        "vib": "द्वितीया एक. (Neut.)",
        "role": "Karma",
        "gloss": "Wisdom"
      },
      {
        "w": "लभते",
        "iast": "labhate",
        "vib": "लट् प्र·एक (लभ् 1A)",
        "role": "Kriyāpada",
        "gloss": "attains"
      }
    ]
  },
  {
    "id": "anv11",
    "level": 2,
    "source": "Bhagavad Gītā 2.62",
    "shloka": "सङ्गात्सञ्जायते कामः कामात्क्रोधोऽभिजायते ।",
    "translation": "From attachment springs desire; from frustrated desire anger is born.",
    "anvaya": [
      {
        "w": "सङ्गात्",
        "iast": "saṅgāt",
        "vib": "पञ्चमी एक. (Masc.)",
        "role": "Apādāna",
        "gloss": "from attachment"
      },
      {
        "w": "कामः",
        "iast": "kāmaḥ",
        "vib": "प्रथमा एक. (Masc.)",
        "role": "Kartā",
        "gloss": "desire"
      },
      {
        "w": "सञ्जायते",
        "iast": "sañjāyate",
        "vib": "लट् प्र·एक (सम्+जन् 4A)",
        "role": "Kriyāpada",
        "gloss": "springs forth"
      },
      {
        "w": "कामात्",
        "iast": "kāmāt",
        "vib": "पञ्चमी एक. (Masc.)",
        "role": "Apādāna",
        "gloss": "from desire"
      },
      {
        "w": "क्रोधः",
        "iast": "krodhaḥ",
        "vib": "प्रथमा एक. (Masc.)",
        "role": "Kartā",
        "gloss": "anger"
      },
      {
        "w": "अभिजायते",
        "iast": "abhijāyate",
        "vib": "लट् प्र·एक (अभि+जन् 4A)",
        "role": "Kriyāpada",
        "gloss": "is born"
      }
    ]
  },
  {
    "id": "anv12",
    "level": 2,
    "source": "Bhagavad Gītā 6.5",
    "shloka": "उद्धरेदात्मनाऽऽत्मानं नात्मानमवसादयेत् ।",
    "translation": "One should uplift oneself by one's own mind, and never let oneself sink into dejection.",
    "anvaya": [
      {
        "w": "आत्मना",
        "iast": "ātmanā",
        "vib": "तृतीया एक. (Masc.)",
        "role": "Karaṇa",
        "gloss": "by one's own Self/mind"
      },
      {
        "w": "आत्मानम्",
        "iast": "ātmānam",
        "vib": "द्वितीया एक. (Masc.)",
        "role": "Karma",
        "gloss": "oneself"
      },
      {
        "w": "उद्धरेत्",
        "iast": "uddharet",
        "vib": "विधिलिङ् प्र·एक (उत्+हृ 1U)",
        "role": "Kriyāpada",
        "gloss": "should uplift"
      },
      {
        "w": "आत्मानम्",
        "iast": "ātmānam",
        "vib": "द्वितीया एक. (Masc.)",
        "role": "Karma",
        "gloss": "oneself"
      },
      {
        "w": "न अवसादयेत्",
        "iast": "na avasādayet",
        "vib": "विधिलिङ् णिजन्त (अव+सद्)",
        "role": "Kriyāpada",
        "gloss": "should not degrade"
      }
    ]
  },
  {
    "id": "anv13",
    "level": 2,
    "source": "Bhagavad Gītā 4.8",
    "shloka": "धर्मसंस्थापनार्थाय सम्भवामि युगे युगे ।",
    "translation": "For the firm establishment of Dharma, I manifest Myself age after age.",
    "anvaya": [
      {
        "w": "अहम् (implied)",
        "iast": "(aham)",
        "vib": "प्रथमा एक. (अध्याहार)",
        "role": "Kartā",
        "gloss": "I (the Lord)"
      },
      {
        "w": "धर्मसंस्थापनार्थाय",
        "iast": "dharmasaṁsthāpanārthāya",
        "vib": "चतुर्थी एक. (Masc.)",
        "role": "Sampradāna",
        "gloss": "for establishing Dharma"
      },
      {
        "w": "युगे युगे",
        "iast": "yuge yuge",
        "vib": "सप्तमी एक. वीप्सा",
        "role": "Adhikaraṇa",
        "gloss": "in age after age"
      },
      {
        "w": "सम्भवामि",
        "iast": "sambhavāmi",
        "vib": "लट् उ·एक (सम्+भू 1P)",
        "role": "Kriyāpada",
        "gloss": "I manifest"
      }
    ]
  },
  {
    "id": "anv14",
    "level": 2,
    "source": "Bhagavad Gītā 2.23",
    "shloka": "नैनं छिन्दन्ति शस्त्राणि नैनं दहति पावकः ।",
    "translation": "Weapons do not cleave this Self; fire does not burn this Self.",
    "anvaya": [
      {
        "w": "शस्त्राणि",
        "iast": "śastrāṇi",
        "vib": "प्रथमा बहु. (Neut.)",
        "role": "Kartā",
        "gloss": "weapons"
      },
      {
        "w": "एनम्",
        "iast": "enam",
        "vib": "द्वितीया एक. (Masc.)",
        "role": "Karma",
        "gloss": "this (Self)"
      },
      {
        "w": "न छिन्दन्ति",
        "iast": "na chindanti",
        "vib": "लट् प्र·बहु (छिद् 7U)",
        "role": "Kriyāpada",
        "gloss": "do not cleave"
      },
      {
        "w": "पावकः",
        "iast": "pāvakaḥ",
        "vib": "प्रथमा एक. (Masc.)",
        "role": "Kartā",
        "gloss": "fire"
      },
      {
        "w": "एनम्",
        "iast": "enam",
        "vib": "द्वितीया एक. (Masc.)",
        "role": "Karma",
        "gloss": "this (Self)"
      },
      {
        "w": "न दहति",
        "iast": "na dahati",
        "vib": "लट् प्र·एक (दह् 1P)",
        "role": "Kriyāpada",
        "gloss": "does not burn"
      }
    ]
  },
  {
    "id": "anv15",
    "level": 2,
    "source": "Bhagavad Gītā 18.61",
    "shloka": "ईश्वरः सर्वभूतानां हृद्देशेऽर्जुन तिष्ठति ।",
    "translation": "O Arjuna, the Supreme Lord abides in the heart-region of all beings.",
    "anvaya": [
      {
        "w": "अर्जुन",
        "iast": "arjuna",
        "vib": "सम्बोधनम् (Voc.)",
        "role": "Avyaya",
        "gloss": "O Arjuna"
      },
      {
        "w": "ईश्वरः",
        "iast": "īśvaraḥ",
        "vib": "प्रथमा एक. (Masc.)",
        "role": "Kartā",
        "gloss": "the Supreme Lord"
      },
      {
        "w": "सर्वभूतानाम्",
        "iast": "sarvabhūtānām",
        "vib": "षष्ठी बहु. (Neut.)",
        "role": "Sambandha",
        "gloss": "of all beings"
      },
      {
        "w": "हृद्देशे",
        "iast": "hṛddeśe",
        "vib": "सप्तमी एक. (Masc.)",
        "role": "Adhikaraṇa",
        "gloss": "in the heart-region"
      },
      {
        "w": "तिष्ठति",
        "iast": "tiṣṭhati",
        "vib": "लट् प्र·एक (स्था 1P)",
        "role": "Kriyāpada",
        "gloss": "abides"
      }
    ]
  },
  {
    "id": "anv16",
    "level": 2,
    "source": "Bhagavad Gītā 10.10",
    "shloka": "ददामि बुद्धियोगं तं येन मामुपयान्ति ते ।",
    "translation": "I bestow that Yoga of luminous wisdom by which they come unto Me.",
    "anvaya": [
      {
        "w": "तम्",
        "iast": "tam",
        "vib": "द्वितीया एक. (विशेषण)",
        "role": "Karma",
        "gloss": "that"
      },
      {
        "w": "बुद्धियोगम्",
        "iast": "buddhiyogam",
        "vib": "द्वितीया एक. (Masc.)",
        "role": "Karma",
        "gloss": "Yoga of wisdom"
      },
      {
        "w": "ददामि",
        "iast": "dadāmi",
        "vib": "लट् उ·एक (दा 3U)",
        "role": "Kriyāpada",
        "gloss": "I bestow"
      },
      {
        "w": "ते",
        "iast": "te",
        "vib": "प्रथमा बहु. (Masc.)",
        "role": "Kartā",
        "gloss": "they (devotees)"
      },
      {
        "w": "येन",
        "iast": "yena",
        "vib": "तृतीया एक. (Masc.)",
        "role": "Karaṇa",
        "gloss": "by which"
      },
      {
        "w": "माम्",
        "iast": "mām",
        "vib": "द्वितीया एक. (अस्मद्)",
        "role": "Karma",
        "gloss": "Me"
      },
      {
        "w": "उपयान्ति",
        "iast": "upayānti",
        "vib": "लट् प्र·बहु (उप+या 2P)",
        "role": "Kriyāpada",
        "gloss": "attain / come to"
      }
    ]
  },
  {
    "id": "anv17",
    "level": 3,
    "source": "Īśāvāsya Upaniṣad 6",
    "shloka": "यस्तु सर्वाणि भूतान्यात्मन्येवानुपश्यति ।",
    "translation": "He who beholds all beings right within the very Self...",
    "anvaya": [
      {
        "w": "यः तु",
        "iast": "yaḥ tu",
        "vib": "प्रथमा एक. (Masc.)",
        "role": "Kartā",
        "gloss": "he who indeed"
      },
      {
        "w": "सर्वाणि भूतानि",
        "iast": "sarvāṇi bhūtāni",
        "vib": "द्वितीया बहु. (Neut.)",
        "role": "Karma",
        "gloss": "all beings"
      },
      {
        "w": "आत्मनि",
        "iast": "ātmani",
        "vib": "सप्तमी एक. (Masc.)",
        "role": "Adhikaraṇa",
        "gloss": "in the Self"
      },
      {
        "w": "एव",
        "iast": "eva",
        "vib": "अव्ययम्",
        "role": "Avyaya",
        "gloss": "alone / verily"
      },
      {
        "w": "अनुपश्यति",
        "iast": "anupaśyati",
        "vib": "लट् प्र·एक (अनु+दृश् 1P)",
        "role": "Kriyāpada",
        "gloss": "beholds continuously"
      }
    ]
  },
  {
    "id": "anv18",
    "level": 3,
    "source": "Īśāvāsya Upaniṣad 11",
    "shloka": "अविद्यया मृत्युं तीर्त्वा विद्ययाऽमृतमश्नुते ।",
    "translation": "Having crossed death through disciplined action, one attains immortality through wisdom.",
    "anvaya": [
      {
        "w": "अविद्यया",
        "iast": "avidyayā",
        "vib": "तृतीया एक. (Fem.)",
        "role": "Karaṇa",
        "gloss": "through karma"
      },
      {
        "w": "मृत्युम्",
        "iast": "mṛtyum",
        "vib": "द्वितीया एक. (Masc.)",
        "role": "Karma",
        "gloss": "mortality"
      },
      {
        "w": "तीर्त्वा",
        "iast": "tīrtvā",
        "vib": "क्त्वा-अव्ययम् (तॄ 1P)",
        "role": "Avyaya",
        "gloss": "having crossed"
      },
      {
        "w": "विद्यया",
        "iast": "vidyayā",
        "vib": "तृतीया एक. (Fem.)",
        "role": "Karaṇa",
        "gloss": "through wisdom"
      },
      {
        "w": "अमृतम्",
        "iast": "amṛtam",
        "vib": "द्वितीया एक. (Neut.)",
        "role": "Karma",
        "gloss": "immortality"
      },
      {
        "w": "अश्नुते",
        "iast": "aśnute",
        "vib": "लट् प्र·एक (अश् 5A)",
        "role": "Kriyāpada",
        "gloss": "attains"
      }
    ]
  },
  {
    "id": "anv19",
    "level": 3,
    "source": "Muṇḍaka Upaniṣad 3.1.6",
    "shloka": "सत्यमेव जयते नानृतं सत्येन पन्था विततो देवयानः ।",
    "translation": "Truth alone triumphs, not falsehood; by Truth the divine path is laid out.",
    "anvaya": [
      {
        "w": "सत्यम्",
        "iast": "satyam",
        "vib": "प्रथमा एक. (Neut.)",
        "role": "Kartā",
        "gloss": "Truth"
      },
      {
        "w": "एव",
        "iast": "eva",
        "vib": "अव्ययम्",
        "role": "Avyaya",
        "gloss": "alone"
      },
      {
        "w": "जयते",
        "iast": "jayate",
        "vib": "लट् प्र·एक (जि 1P/वैदिक A)",
        "role": "Kriyāpada",
        "gloss": "triumphs"
      },
      {
        "w": "देवयानः पन्थाः",
        "iast": "devayānaḥ panthāḥ",
        "vib": "प्रथमा एक. (Masc.)",
        "role": "Karma",
        "gloss": "the divine path"
      },
      {
        "w": "सत्येन",
        "iast": "satyena",
        "vib": "तृतीया एक. (Neut.)",
        "role": "Karaṇa",
        "gloss": "by Truth"
      },
      {
        "w": "विततः",
        "iast": "vitataḥ",
        "vib": "क्त-प्रथमा एक. (वि+तन् 8U)",
        "role": "Kriyāpada",
        "gloss": "is spread out"
      }
    ]
  },
  {
    "id": "anv20",
    "level": 3,
    "source": "Kaṭha Upaniṣad 1.3.14",
    "shloka": "उत्तिष्ठत जाग्रत प्राप्य वरान्निबोधत ।",
    "translation": "Arise! Awake! Having approached the great teachers, realize the Truth!",
    "anvaya": [
      {
        "w": "उत्तिष्ठत",
        "iast": "uttiṣṭhata",
        "vib": "लोट् म·बहु (उत्+स्था 1P)",
        "role": "Kriyāpada",
        "gloss": "arise!"
      },
      {
        "w": "जाग्रत",
        "iast": "jāgrata",
        "vib": "लोट् म·बहु (जागृ 2P)",
        "role": "Kriyāpada",
        "gloss": "awake!"
      },
      {
        "w": "वरान्",
        "iast": "varān",
        "vib": "द्वितीया बहु. (Masc.)",
        "role": "Karma",
        "gloss": "noble teachers"
      },
      {
        "w": "प्राप्य",
        "iast": "prāpya",
        "vib": "ल्यप्-अव्ययम् (प्र+आप् 5P)",
        "role": "Avyaya",
        "gloss": "having approached"
      },
      {
        "w": "निबोधत",
        "iast": "nibodhata",
        "vib": "लोट् म·बहु (नि+बुध् 1P)",
        "role": "Kriyāpada",
        "gloss": "realize!"
      }
    ]
  },
  {
    "id": "anv21",
    "level": 3,
    "source": "Taittirīya Upaniṣad 2.4.1",
    "shloka": "यतो वाचो निवर्तन्ते अप्राप्य मनसा सह ।",
    "translation": "From which words turn back, along with the mind, unable to reach It.",
    "anvaya": [
      {
        "w": "वाचः",
        "iast": "vācaḥ",
        "vib": "प्रथमा बहु. (Fem.)",
        "role": "Kartā",
        "gloss": "words / speech"
      },
      {
        "w": "मनसा सह",
        "iast": "manasā saha",
        "vib": "तृतीया एक. (सहयोगे 2.3.19)",
        "role": "Karaṇa",
        "gloss": "along with the mind"
      },
      {
        "w": "अप्राप्य",
        "iast": "aprāpya",
        "vib": "नञ्+ल्यप् (प्र+आप्)",
        "role": "Avyaya",
        "gloss": "not having reached"
      },
      {
        "w": "यतः",
        "iast": "yataḥ",
        "vib": "पञ्चमी-तसिल् (यद्)",
        "role": "Apādāna",
        "gloss": "from which (Brahman)"
      },
      {
        "w": "निवर्तन्ते",
        "iast": "nivartante",
        "vib": "लट् प्र·बहु (नि+वृत् 1A)",
        "role": "Kriyāpada",
        "gloss": "turn back"
      }
    ]
  },
  {
    "id": "anv22",
    "level": 3,
    "source": "Īśāvāsya Upaniṣad 15",
    "shloka": "हिरण्मयेन पात्रेण सत्यस्यापिहितं मुखम् ।",
    "translation": "The face of Truth is veiled by a radiant golden disc.",
    "anvaya": [
      {
        "w": "सत्यस्य",
        "iast": "satyasya",
        "vib": "षष्ठी एक. (Neut.)",
        "role": "Sambandha",
        "gloss": "of Truth"
      },
      {
        "w": "मुखम्",
        "iast": "mukham",
        "vib": "प्रथमा एक. (Neut. · कर्मणि)",
        "role": "Karma",
        "gloss": "the face"
      },
      {
        "w": "हिरण्मयेन पात्रेण",
        "iast": "hiraṇmayena pātreṇa",
        "vib": "तृतीया एक. (Neut.)",
        "role": "Karaṇa",
        "gloss": "by a golden disc"
      },
      {
        "w": "अपिहितम्",
        "iast": "apihitam",
        "vib": "क्त-प्रथमा एक. (अपि+धा 3U)",
        "role": "Kriyāpada",
        "gloss": "is veiled"
      }
    ]
  },
  {
    "id": "anv23",
    "level": 3,
    "source": "Bṛhadāraṇyaka Upaniṣad 1.3.28",
    "shloka": "असतो मा सद्गमय तमसो मा ज्योतिर्गमय ।",
    "translation": "Lead me from the unreal to the Real; lead me from darkness to Light.",
    "anvaya": [
      {
        "w": "मा",
        "iast": "mā (mām)",
        "vib": "द्वितीया एक. (अस्मद्)",
        "role": "Karma",
        "gloss": "me"
      },
      {
        "w": "असतः",
        "iast": "asataḥ",
        "vib": "पञ्चमी एक. (Neut.)",
        "role": "Apādāna",
        "gloss": "from the unreal"
      },
      {
        "w": "सत्",
        "iast": "sat",
        "vib": "द्वितीया एक. (Neut.)",
        "role": "Karma",
        "gloss": "to the Real"
      },
      {
        "w": "गमय",
        "iast": "gamaya",
        "vib": "लोट् म·एक णिजन्त (गम्+णिच्)",
        "role": "Kriyāpada",
        "gloss": "lead!"
      },
      {
        "w": "तमसः",
        "iast": "tamasaḥ",
        "vib": "पञ्चमी एक. (Neut.)",
        "role": "Apādāna",
        "gloss": "from darkness"
      },
      {
        "w": "ज्योतिः",
        "iast": "jyotiḥ",
        "vib": "द्वितीया एक. (Neut.)",
        "role": "Karma",
        "gloss": "to Light"
      },
      {
        "w": "गमय",
        "iast": "gamaya",
        "vib": "लोट् म·एक णिजन्त (गम्+णिच्)",
        "role": "Kriyāpada",
        "gloss": "lead!"
      }
    ]
  },
  {
    "id": "anv24",
    "level": 3,
    "source": "Śrī Viṣṇu Sahasranāma · Phalaśruti",
    "shloka": "व्यासप्रसादाच्छ्रुतवानेतद्गुह्यमहं परम् ।",
    "translation": "Through the grace of Sage Vyāsa, I have heard this supreme secret.",
    "anvaya": [
      {
        "w": "अहम्",
        "iast": "aham",
        "vib": "प्रथमा एक. (अस्मद्)",
        "role": "Kartā",
        "gloss": "I (Sañjaya)"
      },
      {
        "w": "व्यासप्रसादात्",
        "iast": "vyāsaprasādāt",
        "vib": "पञ्चमी एक. (Masc.)",
        "role": "Apādāna",
        "gloss": "through Vyāsa's grace"
      },
      {
        "w": "एतत् परमं गुह्यम्",
        "iast": "etat paramaṁ guhyam",
        "vib": "द्वितीया एक. (Neut.)",
        "role": "Karma",
        "gloss": "this supreme secret"
      },
      {
        "w": "श्रुतवान्",
        "iast": "śrutavān",
        "vib": "क्तवतु-प्रथमा एक. (श्रु 5P)",
        "role": "Kriyāpada",
        "gloss": "have heard"
      }
    ]
  }
];

  const ui = {
    tab: "builder",       // "builder" | "karaka" | "matrix"
    level: "all",         // "all" | "1" | "2" | "3"
    verseIdx: 0,
    poolOrder: [],        // shuffled indices of current verse's anvaya tokens
    placed: [],           // array of token indices placed by user
    checked: false,
    solvedIds: new Set(),
    // Karaka drill state
    kQ: null,
    kAnswered: false,
    kChosen: "",
    kScore: 0,
    kTotal: 0,
    kStreak: 0,
  };

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function speakSa(txt) {
    const clean = String(txt || "").replace(/<[^>]+>/g, "").replace(/[।॥()]/g, " ").trim();
    if (!clean) return;
    if (window.SastrasvamSuite?.speakSanskrit) window.SastrasvamSuite.speakSanskrit(clean);
    else if ("speechSynthesis" in window) {
      try {
        window.speechSynthesis.cancel();
        const u = new SpeechSynthesisUtterance(clean);
        u.lang = "sa-IN";
        u.rate = 0.84;
        window.speechSynthesis.speak(u);
      } catch (_) {}
    }
  }

  function getFilteredVerses() {
    if (ui.level === "all") return VERSES;
    return VERSES.filter((v) => String(v.level) === String(ui.level));
  }

  function initVerseBuilder(v) {
    if (!v) return;
    const idxs = v.anvaya.map((_, i) => i);
    // Fisher-Yates shuffle ensuring it isn't already in exact 0..N-1 order
    for (let attempt = 0; attempt < 5; attempt++) {
      for (let i = idxs.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [idxs[i], idxs[j]] = [idxs[j], idxs[i]];
      }
      if (idxs.some((val, pos) => val !== pos)) break;
    }
    ui.poolOrder = idxs;
    ui.placed = [];
    ui.checked = false;
  }

  function roleBadgeClass(role) {
    const map = {
      Kartā: "anv-r-karta",
      Karma: "anv-r-karma",
      Karaṇa: "anv-r-karana",
      Sampradāna: "anv-r-samp",
      Apādāna: "anv-r-apad",
      Adhikaraṇa: "anv-r-adhi",
      Sambandha: "anv-r-samb",
      Kriyāpada: "anv-r-kriya",
      Avyaya: "anv-r-avy",
    };
    return map[role] || "anv-r-avy";
  }

  /* -------------------- Tab 1: Interactive Anvaya Builder -------------------- */
  function buildBuilderTab() {
    const list = getFilteredVerses();
    if (ui.verseIdx >= list.length) ui.verseIdx = 0;
    const v = list[ui.verseIdx];
    if (!v) return `<div class="rd-empty">No verses in this level.</div>`;

    if (ui.poolOrder.length !== v.anvaya.length) initVerseBuilder(v);

    const isExactMatch =
      ui.checked &&
      ui.placed.length === v.anvaya.length &&
      ui.placed.every((tokIdx, pos) => v.anvaya[tokIdx].w === v.anvaya[pos].w);

    const lvlBar = `
      <div class="sn-filter-row">
        <div class="sn-branch-pills">
          ${[["all", `All Levels (${VERSES.length})`], ["1", "L1 · Subhāṣitas"], ["2", "L2 · Bhagavad Gītā"], ["3", "L3 · Upaniṣads"]].map(([k, lbl]) => `
            <button type="button" class="rd-pill-btn ${ui.level === k ? "active" : ""}" data-anv-lvl="${k}">${lbl}</button>`).join("")}
        </div>
        <div class="rd-verse-nav">
          <select id="anv-jump-sel" class="avy-select" aria-label="Choose verse">
            ${list.map((item, i) => `<option value="${i}" ${i === ui.verseIdx ? "selected" : ""}>${ui.solvedIds.has(item.id) ? "✓ " : ""}${i + 1}. ${esc(item.source)}</option>`).join("")}
          </select>
          <button type="button" class="rd-sm-btn" id="anv-prev-v">←</button>
          <button type="button" class="rd-sm-btn" id="anv-next-v">→</button>
        </div>
      </div>`;

    const placedHtml = ui.placed.length
      ? ui.placed.map((tokIdx, pos) => {
          const tok = v.anvaya[tokIdx];
          let stateCls = "";
          if (ui.checked) {
            stateCls = tok.w === v.anvaya[pos].w ? "is-ok" : "is-bad";
          }
          return `
            <button type="button" class="anv-tile placed ${stateCls}" data-anv-unplace="${pos}" title="Click to remove">
              <span class="anv-pos">${pos + 1}</span>
              <span class="sa">${esc(tok.w)}</span>
              ${ui.checked ? `<span class="anv-role-mini ${roleBadgeClass(tok.role)}">${esc(tok.role)}</span>` : ""}
            </button>`;
        }).join("")
      : `<div class="anv-drop-hint">Tap the Sanskrit word tiles below in logical <strong>Anvaya</strong> prose order (Subject → Object / Modifiers → Verb)...</div>`;

    const poolHtml = ui.poolOrder.map((tokIdx) => {
      const tok = v.anvaya[tokIdx];
      const used = ui.placed.includes(tokIdx);
      return `
        <button type="button" class="anv-tile pool ${used ? "is-used" : ""}" data-anv-pick="${tokIdx}" ${used ? "disabled" : ""}>
          <span class="sa">${esc(tok.w)}</span>
          <span class="anv-tile-iast">${esc(tok.iast)}</span>
        </button>`;
    }).join("");

    let resultHtml = "";
    if (ui.checked) {
      const breakdownRows = v.anvaya.map((tok, pos) => `
        <div class="anv-bk-row">
          <span class="anv-bk-num">${pos + 1}</span>
          <span class="anv-bk-word sa">${esc(tok.w)}</span>
          <span class="anv-role-mini ${roleBadgeClass(tok.role)}">${esc(tok.role)}</span>
          <span class="anv-bk-vib">${esc(tok.vib)}</span>
          <span class="anv-bk-gloss">${esc(tok.gloss)}</span>
        </div>`).join("");

      resultHtml = `
        <div class="ap-feedback ${isExactMatch ? "ok" : "bad"}" style="margin-top:0.85rem">
          <strong>${isExactMatch ? "✓ Perfect Anvaya Prose Order!" : "✗ Not quite — review the exact syntactic Anvaya below:"}</strong>
          <div style="margin:0.45rem 0;font-style:italic;color:var(--text)">"${esc(v.translation)}"</div>
          <div class="anv-bk-list">${breakdownRows}</div>
        </div>`;
    }

    return `
      ${lvlBar}
      <div class="rd-verse-card">
        <div class="rd-verse-head">
          <div class="rd-verse-badges">
            <span class="vv-pill vv-pill-mod">LEVEL ${v.level} · ${esc(v.source)}</span>
            ${ui.solvedIds.has(v.id) ? `<span class="vv-pill vv-pill-master">✓ SOLVED</span>` : ""}
          </div>
          <button type="button" class="rd-sm-btn" id="anv-say-shloka">🔊 Listen to Verse</button>
        </div>
        <div class="rd-verse-text sa">${esc(v.shloka)}</div>

        <div class="anv-zone-label">Your Anvaya Sequence (${ui.placed.length} / ${v.anvaya.length} words placed)</div>
        <div class="anv-drop-zone">${placedHtml}</div>

        <div class="anv-zone-label" style="margin-top:0.8rem">Word Bank (Tap in Prose Order)</div>
        <div class="anv-pool-zone">${poolHtml}</div>

        <div class="anv-actions">
          <button type="button" class="ap-cta-btn" id="anv-check-btn" ${ui.placed.length < v.anvaya.length ? "disabled" : ""}>✓ Check Anvaya</button>
          <button type="button" class="rd-sm-btn" id="anv-hint-btn" ${ui.placed.length >= v.anvaya.length ? "disabled" : ""}>💡 Hint (Next Word)</button>
          <button type="button" class="rd-sm-btn" id="anv-clear-btn">↺ Reset</button>
          ${ui.checked ? `<button type="button" class="rd-act-btn" id="anv-go-next">Next Verse →</button>` : ""}
        </div>

        ${resultHtml}
      </div>`;
  }

  /* -------------------- Tab 2: Kāraka Role Identification Drill -------------------- */
  function pickNextKarakaQ() {
    const candidates = [];
    for (const v of VERSES) {
      v.anvaya.forEach((tok, idx) => {
        if (KARAKAS[tok.role]) candidates.push({ verse: v, tok, idx });
      });
    }
    const prevKey = ui.kQ ? `${ui.kQ.verse.id}:${ui.kQ.idx}` : "";
    const filtered = candidates.filter((c) => `${c.verse.id}:${c.idx}` !== prevKey);
    const pick = filtered[Math.floor(Math.random() * filtered.length)] || candidates[0];

    const allRoles = Object.keys(KARAKAS);
    const others = allRoles.filter((r) => r !== pick.tok.role).sort(() => Math.random() - 0.5).slice(0, 3);
    const opts = [pick.tok.role, ...others].sort(() => Math.random() - 0.5);

    ui.kQ = { ...pick, opts };
    ui.kAnswered = false;
    ui.kChosen = "";
  }

  function buildKarakaDrillTab() {
    if (!ui.kQ) pickNextKarakaQ();
    const q = ui.kQ;
    const { verse, tok, opts } = q;

    let fbHtml = "";
    if (ui.kAnswered) {
      const ok = ui.kChosen === tok.role;
      const rightK = KARAKAS[tok.role];
      const wrongK = KARAKAS[ui.kChosen];
      const whyRight = `<strong>${esc(tok.role)}</strong> (<span class="sa">${esc(rightK.sa)}</span>) · <em>${esc(rightK.sutra)}</em><br>`
        + `In this verse, <strong class="sa">${esc(tok.w)}</strong> (${esc(tok.vib)} — "${esc(tok.gloss)}") answers <em>${esc(rightK.q)}</em> ${esc(rightK.desc)}`;

      if (ok) {
        fbHtml = `<div class="ap-feedback ok"><strong>✓ Exact Kāraka!</strong><br>${whyRight}<div style="margin-top:0.35rem;font-style:italic;opacity:.88">Translation: "${esc(verse.translation)}"</div></div>`;
      } else {
        const whyWrong = `You chose <strong>${esc(ui.kChosen)}</strong> (<span class="sa">${esc(wrongK?.sa || "")}</span>), which answers <em>"${esc(wrongK?.q || "")}"</em> (${esc(wrongK?.vibhakti || "")}). However, <strong class="sa">${esc(tok.w)}</strong> is in <strong>${esc(tok.vib)}</strong> ("${esc(tok.gloss)}"), not that syntactic role.`;
        const diag = window.SastrasvamExplain?.renderDiagnosticBox
          ? window.SastrasvamExplain.renderDiagnosticBox(whyWrong, whyRight)
          : `<div>${whyWrong}<br>${whyRight}</div>`;
        fbHtml = `<div class="ap-feedback bad">${diag}<div style="margin-top:0.45rem;font-style:italic;font-size:0.84rem">Full verse: "${esc(verse.translation)}"</div></div>`;
      }
    }

    // Highlight the target word cleanly inside the Anvaya sentence strip
    const contextStrip = verse.anvaya.map((t, i) =>
      i === q.idx
        ? `<mark class="anv-hl-word sa">${esc(t.w)}</mark>`
        : `<span class="sa" style="opacity:.82">${esc(t.w)}</span>`
    ).join(" ");

    return `
      <div class="ap-exam-meta" style="margin-bottom:0.75rem">
        <span>Kāraka Role Drill · <strong>${esc(verse.source)}</strong></span>
        <span>Score: <strong>${ui.kScore} / ${ui.kTotal}</strong> · Streak: <strong>${ui.kStreak}</strong></span>
      </div>
      <div class="ap-q-box">
        <div class="ap-q-badge">Identify the Pāṇinian Kāraka / Syntactic Role</div>
        <div class="rd-verse-text sa" style="margin:0.55rem 0;text-align:center">${esc(verse.shloka)}</div>
        <div class="anv-ctx-line">${contextStrip}</div>
        <div class="ap-q-sub" style="margin-top:0.55rem">
          What is the syntactic role of <strong class="sa" style="font-size:1.25rem;color:var(--accent,#f6d38b)">${esc(tok.w)}</strong>
          (<span style="font-family:monospace;color:#93b4f5">${esc(tok.iast)}</span>)?
          <button type="button" class="rd-sm-btn" id="anv-say-kq" style="margin-left:0.4rem">🔊</button>
        </div>
      </div>
      <div class="ap-opts">
        ${opts.map((role) => {
          const info = KARAKAS[role];
          let cls = "ap-opt-btn";
          if (ui.kAnswered) {
            if (role === tok.role) cls += " correct";
            else if (role === ui.kChosen) cls += " wrong";
          }
          return `<button type="button" class="${cls}" data-kar-ans="${esc(role)}" ${ui.kAnswered ? "disabled" : ""}>
            <strong>${esc(role)}</strong> <span class="sa" style="opacity:.82">(${esc(info.sa)})</span>
            <span style="display:block;font-size:0.75rem;opacity:.75;margin-top:0.12rem">${esc(info.q)}</span>
          </button>`;
        }).join("")}
      </div>
      ${fbHtml}
      <div class="ap-modal-footer" style="margin-top:0.75rem">
        ${ui.kAnswered ? `<button type="button" class="ap-cta-btn" id="anv-kar-next">Next Kāraka →</button>` : ""}
      </div>`;
  }

  /* -------------------- Tab 3: 6-Kāraka Pāṇinian Matrix -------------------- */
  function buildMatrixTab() {
    return `
      <div class="sn-matrix-intro">
        <strong>कारक-प्रकरणम् (Aṣṭādhyāyī 1.4.23–55):</strong> A <em>Kāraka</em> is any direct participant in accomplishing the verb's action (<em>क्रियान्वयि कारकम्</em>). That is why Pāṇini counts exactly <strong>6 Kārakas</strong>—excluding <strong>Ṣaṣṭhī (Sambandha)</strong>, which links noun-to-noun rather than directly to the verb.
      </div>
      <div class="sn-rule-grid">
        ${Object.entries(KARAKAS).map(([name, info]) => `
          <div class="sn-rule-card">
            <div class="sn-rc-top">
              <div>
                <div class="sn-rc-name">${esc(name)} <span class="sa">(${esc(info.sa)})</span></div>
                <div class="sn-rc-sutra sa">${esc(info.sutra)}</div>
              </div>
              <span class="anv-role-mini ${roleBadgeClass(name)}">${esc(name)}</span>
            </div>
            <div class="sn-rc-formula">${esc(info.vibhakti)}</div>
            <div class="sn-rc-desc" style="color:var(--text,#f1f5f9)"><strong>Question Test:</strong> ${esc(info.q)}</div>
            <div class="sn-rc-desc">${esc(info.desc)}</div>
          </div>`).join("")}
      </div>`;
  }

  function isAnvayaRoute() {
    const p = (window.location.pathname || "/").replace(/\/+$/, "") || "/";
    return p === "/anvaya";
  }

  function renderAnvayaIfActive() {
    if (!isAnvayaRoute()) return false;
    const ph = document.getElementById("section-placeholder");
    if (!ph) return false;
    ph.classList.remove("hidden");

    const bodyHtml =
      ui.tab === "builder" ? buildBuilderTab() :
      ui.tab === "karaka" ? buildKarakaDrillTab() :
      buildMatrixTab();

    ph.innerHTML = `
      <div class="rd-shell">
        <div class="rd-header">
          <div>
            <h2 class="rd-title">Anvaya &amp; Kāraka Syntax Lab <span class="sa">(अन्वय-कारकप्रकरणम्)</span></h2>
            <p class="rd-sub">Reconstruct prose word-order (Anvaya) from metrical verses and master all 6 Pāṇinian Kārakas in real Gītā &amp; Upaniṣad sentences.</p>
          </div>
          <div class="ap-tabs" style="margin:0">
            <button type="button" class="ap-tab-btn ${ui.tab === "builder" ? "active" : ""}" data-anv-tab="builder">🧩 Anvaya Builder</button>
            <button type="button" class="ap-tab-btn ${ui.tab === "karaka" ? "active" : ""}" data-anv-tab="karaka">⚖ Kāraka Drill</button>
            <button type="button" class="ap-tab-btn ${ui.tab === "matrix" ? "active" : ""}" data-anv-tab="matrix">📜 6-Kāraka Sūtras</button>
          </div>
        </div>
        <div class="rd-body">${bodyHtml}</div>
      </div>`;

    wireEvents(ph);
    return true;
  }

  function wireEvents(ph) {
    ph.querySelectorAll("[data-anv-tab]").forEach((b) => {
      b.onclick = () => { ui.tab = b.dataset.anvTab; renderAnvayaIfActive(); };
    });

    ph.querySelectorAll("[data-anv-lvl]").forEach((b) => {
      b.onclick = () => {
        ui.level = b.dataset.anvLvl;
        ui.verseIdx = 0;
        const list = getFilteredVerses();
        initVerseBuilder(list[0]);
        renderAnvayaIfActive();
      };
    });

    const list = getFilteredVerses();
    const curV = list[ui.verseIdx];

    const jumpSel = ph.querySelector("#anv-jump-sel");
    if (jumpSel) {
      jumpSel.onchange = () => {
        ui.verseIdx = Number(jumpSel.value) || 0;
        initVerseBuilder(list[ui.verseIdx]);
        renderAnvayaIfActive();
      };
    }

    const prevV = ph.querySelector("#anv-prev-v");
    const nextV = ph.querySelector("#anv-next-v");
    if (prevV) {
      prevV.onclick = () => {
        ui.verseIdx = (ui.verseIdx - 1 + list.length) % list.length;
        initVerseBuilder(list[ui.verseIdx]);
        renderAnvayaIfActive();
      };
    }
    if (nextV) {
      nextV.onclick = () => {
        ui.verseIdx = (ui.verseIdx + 1) % list.length;
        initVerseBuilder(list[ui.verseIdx]);
        renderAnvayaIfActive();
      };
    }

    const sayS = ph.querySelector("#anv-say-shloka");
    if (sayS && curV) sayS.onclick = () => speakSa(curV.shloka);

    ph.querySelectorAll("[data-anv-pick]").forEach((btn) => {
      btn.onclick = () => {
        if (ui.checked) return;
        const idx = Number(btn.dataset.anvPick);
        if (!ui.placed.includes(idx)) {
          ui.placed.push(idx);
          renderAnvayaIfActive();
        }
      };
    });

    ph.querySelectorAll("[data-anv-unplace]").forEach((btn) => {
      btn.onclick = () => {
        if (ui.checked) return;
        const pos = Number(btn.dataset.anvUnplace);
        ui.placed.splice(pos, 1);
        renderAnvayaIfActive();
      };
    });

    const hintBtn = ph.querySelector("#anv-hint-btn");
    if (hintBtn && curV) {
      hintBtn.onclick = () => {
        if (ui.checked) return;
        // Find first incorrect or missing slot and snap the right word in!
        let nextSlot = 0;
        while (nextSlot < ui.placed.length && curV.anvaya[ui.placed[nextSlot]].w === curV.anvaya[nextSlot].w) {
          nextSlot++;
        }
        // Trim any wrong suffix from nextSlot onward
        ui.placed = ui.placed.slice(0, nextSlot);
        if (nextSlot < curV.anvaya.length) {
          // Pick an unused index matching curV.anvaya[nextSlot].w
          const matchIdx = curV.anvaya.findIndex((t, i) => t.w === curV.anvaya[nextSlot].w && !ui.placed.includes(i));
          if (matchIdx >= 0) ui.placed.push(matchIdx);
        }
        renderAnvayaIfActive();
      };
    }

    const clrBtn = ph.querySelector("#anv-clear-btn");
    if (clrBtn && curV) {
      clrBtn.onclick = () => {
        ui.placed = [];
        ui.checked = false;
        renderAnvayaIfActive();
      };
    }

    const chkBtn = ph.querySelector("#anv-check-btn");
    if (chkBtn && curV) {
      chkBtn.onclick = () => {
        if (ui.placed.length < curV.anvaya.length) return;
        ui.checked = true;
        const ok = ui.placed.every((tokIdx, pos) => curV.anvaya[tokIdx].w === curV.anvaya[pos].w);
        if (ok) {
          ui.solvedIds.add(curV.id);
          speakSa(curV.shloka);
        }
        renderAnvayaIfActive();
      };
    }

    const goNext = ph.querySelector("#anv-go-next");
    if (goNext) {
      goNext.onclick = () => {
        ui.verseIdx = (ui.verseIdx + 1) % list.length;
        initVerseBuilder(list[ui.verseIdx]);
        renderAnvayaIfActive();
      };
    }

    // Kāraka Drill events
    const sayKQ = ph.querySelector("#anv-say-kq");
    if (sayKQ && ui.kQ) sayKQ.onclick = () => speakSa(ui.kQ.tok.w);

    ph.querySelectorAll("[data-kar-ans]").forEach((btn) => {
      btn.onclick = () => {
        if (ui.kAnswered || !ui.kQ) return;
        ui.kAnswered = true;
        ui.kChosen = btn.dataset.karAns;
        ui.kTotal += 1;
        if (ui.kChosen === ui.kQ.tok.role) {
          ui.kScore += 1;
          ui.kStreak += 1;
        } else {
          ui.kStreak = 0;
        }
        renderAnvayaIfActive();
      };
    });

    const karNext = ph.querySelector("#anv-kar-next");
    if (karNext) {
      karNext.onclick = () => {
        pickNextKarakaQ();
        renderAnvayaIfActive();
      };
    }
  }

  function bindNavHooks() {
    document.querySelectorAll(".nav-tab").forEach((tab) => {
      tab.addEventListener("click", () => setTimeout(renderAnvayaIfActive, 55));
    });
    window.addEventListener("popstate", () => setTimeout(renderAnvayaIfActive, 55));
    document.addEventListener("keydown", (e) => {
      if (!isAnvayaRoute() || ui.tab !== "karaka") return;
      if (e.key === "Enter" && ui.kAnswered) {
        const nb = document.getElementById("anv-kar-next");
        if (nb) { e.preventDefault(); nb.click(); }
      }
    });
  }

  function init() {
    bindNavHooks();
    renderAnvayaIfActive();
    setTimeout(renderAnvayaIfActive, 220);
  }

  window.SastrasvamAnvaya = {
    renderAnvayaIfActive,
    KARAKAS,
    VERSES,
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();"""
ACTIVE_RECALL_JS = r"""/* =========================================================================
 * Śāstrasvam — Phase 4B: Active Production / Typed Recall Engine
 * =========================================================================
 * Upgrades recognition-only MCQ drills & Anti-Procrastination exams
 * (2× Recovery, Checkpoint, Day+1/Day+3 Error Log, Dhātu MCQ, Avyaya MCQ)
 * with an opt-in "⌨ Active Typed Recall" toggle:
 *   • Conceals the 4 choices until you type your answer in Devanāgarī,
 *     IAST, Harvard-Kyoto (with live Devanāgarī preview!), or English gloss.
 *   • Exact/valid match automatically fires the native correct option button,
 *     preserving 100% of SM-2, 2× Recovery, Error-Log & cloud-sync logic!
 *   • Mismatch lets you either Reveal 4 Options or Mark Missed cleanly.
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
        <button type="button" class="rd-sm-btn ar-peek-btn">Reveal 4 Options</button>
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
        msgEl.innerHTML = `<span style="color:#fda4af">No direct match for "${val.replace(/</g, "&lt;")}" — refine or click <strong>Reveal 4 Options</strong>.</span>`;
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
})();"""
PHASE4_CSS = r"""/* ==================== Phase 4: Anvaya & Kāraka Lab (/anvaya) + Active Typed Recall ==================== */
.anv-zone-label {
  font-size: 0.72rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--vv-muted, #94a3b8);
  margin-bottom: 0.42rem;
}
.anv-drop-zone {
  min-height: 64px;
  padding: 0.65rem 0.75rem;
  border-radius: 13px;
  border: 1.5px dashed rgba(224, 169, 82, 0.42);
  background: rgba(8, 13, 24, 0.55);
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.48rem;
}
html[data-theme="light"] .anv-drop-zone {
  background: #fffdf7;
  border-color: rgba(180, 120, 30, 0.45);
}
.anv-drop-hint {
  font-size: 0.82rem;
  color: var(--vv-muted, #94a3b8);
}
.anv-pool-zone {
  display: flex;
  flex-wrap: wrap;
  gap: 0.48rem;
}
.anv-tile {
  display: inline-flex;
  align-items: center;
  gap: 0.42rem;
  padding: 0.45rem 0.8rem;
  border-radius: 11px;
  border: 1px solid rgba(148, 163, 184, 0.28);
  background: rgba(255, 255, 255, 0.04);
  color: var(--text, #f8fafc);
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: transform 0.14s ease, border-color 0.15s, background 0.15s, opacity 0.15s;
}
.anv-tile:hover:not(:disabled) {
  border-color: rgba(224, 169, 82, 0.62);
  background: rgba(224, 169, 82, 0.14);
  transform: translateY(-1px);
}
.anv-tile.is-used {
  opacity: 0.28;
  cursor: default;
}
.anv-tile.placed {
  background: rgba(99, 102, 241, 0.18);
  border-color: rgba(129, 140, 248, 0.5);
}
.anv-tile.placed.is-ok {
  background: rgba(16, 185, 129, 0.2);
  border-color: rgba(52, 211, 153, 0.65);
}
.anv-tile.placed.is-bad {
  background: rgba(244, 63, 94, 0.18);
  border-color: rgba(251, 113, 133, 0.65);
}
html[data-theme="light"] .anv-tile { background: #fff; color: #1c1917; }
html[data-theme="light"] .anv-tile.placed { background: #eef2ff; }
html[data-theme="light"] .anv-tile.placed.is-ok { background: #ecfdf5; }
html[data-theme="light"] .anv-tile.placed.is-bad { background: #fff1f2; }

.anv-pos {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 20px;
  height: 20px;
  border-radius: 999px;
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.7rem;
  font-weight: 700;
  background: rgba(224, 169, 82, 0.22);
  color: #fde68a;
}
html[data-theme="light"] .anv-pos { color: #78350f; }
.anv-tile-iast {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.72rem;
  color: #93b4f5;
  font-weight: 500;
}
html[data-theme="light"] .anv-tile-iast { color: #2563eb; }

.anv-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.5rem;
  margin-top: 0.9rem;
}

.anv-bk-list {
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
  margin-top: 0.45rem;
}
.anv-bk-row {
  display: grid;
  grid-template-columns: 24px minmax(110px, auto) auto minmax(120px, 1fr) 1fr;
  align-items: center;
  gap: 0.55rem;
  padding: 0.36rem 0.6rem;
  border-radius: 9px;
  background: rgba(255, 255, 255, 0.04);
  font-size: 0.82rem;
}
html[data-theme="light"] .anv-bk-row { background: rgba(255, 255, 255, 0.85); }
.anv-bk-num {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.74rem;
  color: var(--vv-muted, #94a3b8);
}
.anv-bk-word {
  font-size: 1rem;
  font-weight: 700;
  color: var(--accent, #f6d38b);
}
html[data-theme="light"] .anv-bk-word { color: #9a5b0c; }
.anv-bk-vib { font-size: 0.74rem; color: var(--vv-muted, #94a3b8); }
.anv-bk-gloss { color: var(--text, #e2e8f0); text-align: right; }
html[data-theme="light"] .anv-bk-gloss { color: #1c1917; }

/* Color-Coded Kāraka Badges */
.anv-role-mini {
  display: inline-block;
  padding: 0.1rem 0.48rem;
  border-radius: 999px;
  font-size: 0.68rem;
  font-weight: 700;
  white-space: nowrap;
}
.anv-r-karta  { background: rgba(16, 185, 129, 0.2); color: #6ee7b7; border: 1px solid rgba(52, 211, 153, 0.4); }
.anv-r-karma  { background: rgba(99, 102, 241, 0.22); color: #a5b4fc; border: 1px solid rgba(129, 140, 248, 0.45); }
.anv-r-karana { background: rgba(245, 158, 11, 0.2); color: #fcd34d; border: 1px solid rgba(251, 191, 36, 0.42); }
.anv-r-samp   { background: rgba(236, 72, 153, 0.2); color: #f9a8d4; border: 1px solid rgba(244, 114, 182, 0.42); }
.anv-r-apad   { background: rgba(244, 63, 94, 0.2); color: #fda4af; border: 1px solid rgba(251, 113, 133, 0.42); }
.anv-r-adhi   { background: rgba(14, 165, 233, 0.2); color: #7dd3fc; border: 1px solid rgba(56, 189, 248, 0.42); }
.anv-r-samb   { background: rgba(168, 85, 247, 0.2); color: #d8b4fe; border: 1px solid rgba(192, 132, 252, 0.42); }
.anv-r-kriya  { background: rgba(224, 169, 82, 0.22); color: #fde68a; border: 1px solid rgba(246, 211, 139, 0.48); }
.anv-r-avy    { background: rgba(148, 163, 184, 0.16); color: #cbd5e1; border: 1px solid rgba(148, 163, 184, 0.35); }
html[data-theme="light"] .anv-r-karta  { color: #047857; }
html[data-theme="light"] .anv-r-karma  { color: #3730a3; }
html[data-theme="light"] .anv-r-karana { color: #b45309; }
html[data-theme="light"] .anv-r-samp   { color: #be185d; }
html[data-theme="light"] .anv-r-apad   { color: #be123c; }
html[data-theme="light"] .anv-r-adhi   { color: #0369a1; }
html[data-theme="light"] .anv-r-samb   { color: #6b21a8; }
html[data-theme="light"] .anv-r-kriya  { color: #92400e; }
html[data-theme="light"] .anv-r-avy    { color: #44403c; }

.anv-ctx-line {
  font-size: 1.08rem;
  line-height: 1.75;
  padding: 0.4rem 0.65rem;
  border-radius: 10px;
  background: rgba(255, 255, 255, 0.03);
}
.anv-hl-word {
  background: rgba(224, 169, 82, 0.28);
  color: #fde68a;
  padding: 0.1rem 0.42rem;
  border-radius: 7px;
  border-bottom: 2px solid #e0a952;
  font-weight: 700;
}
html[data-theme="light"] .anv-hl-word { color: #78350f; }

/* Phase 4B: Active Typed Recall Mode (Drills & 2x Recovery) */
.ar-toggle-bar {
  display: flex;
  justify-content: flex-end;
  margin: 0.35rem 0 0.45rem;
}
.ar-toggle-btn {
  padding: 0.28rem 0.72rem;
  border-radius: 999px;
  border: 1px solid rgba(148, 163, 184, 0.3);
  background: rgba(255, 255, 255, 0.04);
  color: var(--vv-muted, #94a3b8);
  font-size: 0.75rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.16s ease;
}
.ar-toggle-btn.is-on {
  background: rgba(16, 185, 129, 0.16);
  border-color: rgba(52, 211, 153, 0.52);
  color: #6ee7b7;
}
html[data-theme="light"] .ar-toggle-btn { background: #fff; color: #57534e; }
html[data-theme="light"] .ar-toggle-btn.is-on { background: #ecfdf5; color: #047857; }

.ar-masked {
  display: none !important;
}
.ar-host-wrap {
  padding: 0.8rem 0.95rem;
  border-radius: 14px;
  border: 1px solid rgba(52, 211, 153, 0.35);
  background: rgba(15, 23, 42, 0.62);
  display: flex;
  flex-direction: column;
  gap: 0.55rem;
  margin-bottom: 0.5rem;
}
.ar-host-wrap.hidden {
  display: none !important;
}
html[data-theme="light"] .ar-host-wrap { background: #ffffff; }
.ar-prompt-hint {
  font-size: 0.8rem;
  color: var(--vv-muted, #cbd5e1);
}
.ar-inp-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.48rem;
}
.ar-inp {
  flex: 1 1 200px;
  min-height: 38px;
  font-size: 0.96rem !important;
}
.ar-live-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.45rem;
  font-size: 0.8rem;
  color: var(--vv-muted, #94a3b8);
}
.ar-live-dev {
  font-size: 1.12rem;
  color: var(--accent, #f6d38b);
  margin-left: 0.25rem;
}
html[data-theme="light"] .ar-live-dev { color: #9a5b0c; }

/* Keep desktop .module-nav neat as we now have 10 rich modules */
.module-nav {
  flex-wrap: wrap;
  gap: 0.28rem;
}
.module-nav .nav-tab {
  padding: 0.34rem 0.62rem;
  font-size: 0.8rem;
}

@media (max-width: 768px) {
  .anv-bk-row {
    grid-template-columns: 20px auto 1fr;
    gap: 0.35rem;
  }
  .anv-bk-vib, .anv-bk-gloss {
    grid-column: 2 / -1;
    text-align: left;
  }
  .anv-tile {
    padding: 0.38rem 0.65rem;
    font-size: 0.9rem;
  }
  .ar-inp { font-size: 16px !important; }
}"""


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "app.js").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\install_phase4_anvaya_active_recall.py")


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = read_norm(p)

    tab_html = '<button type="button" class="nav-tab" data-section="anvaya">Anvaya</button>'
    if 'data-section="anvaya"' not in html:
        for anchor in [
            '<button type="button" class="nav-tab" data-section="upasarga">Upasargas</button>',
            '<button type="button" class="nav-tab" data-section="sandhi">Sandhi</button>',
            '<button type="button" class="nav-tab" data-section="reader">Reader</button>',
            '<button type="button" class="nav-tab" data-section="avyaya">Avyayas</button>',
        ]:
            if anchor in html:
                html = html.replace(anchor, f"{anchor}\n      {tab_html}", 1)
                break
        else:
            html = html.replace("</nav>", f"      {tab_html}\n    </nav>", 1)

    for sc in ['<script src="/sastrasvam_anvaya.js"></script>', '<script src="/sastrasvam_active_recall.js"></script>']:
        if sc not in html:
            for anchor in [
                '<script src="/sastrasvam_upasarga.js"></script>',
                '<script src="/sastrasvam_sandhi.js"></script>',
                '<script src="/sastrasvam_reader.js"></script>',
                '<script src="/sastrasvam_card_dialog.js"></script>',
            ]:
                if anchor in html:
                    html = html.replace(anchor, f"{anchor}\n  {sc}", 1)
                    break
            else:
                html = html.replace("</body>", f"  {sc}\n</body>", 1)

    p.write_text(html, encoding="utf-8")
    print("index.html: added Anvaya nav tab & wired /sastrasvam_anvaya.js + /sastrasvam_active_recall.js")


def patch_app_js(root: Path) -> None:
    p = root / "app.js"
    js = read_norm(p)

    if "anvaya:" not in js:
        for pat in [r'(upasarga:\s*\{[^\n]+\},?)', r'(sandhi:\s*\{[^\n]+\},?)', r'(reader:\s*\{[^\n]+\},?)', r'(avyaya:\s*\{[^\n]+\},?)']:
            if re.search(pat, js):
                js = re.sub(
                    pat,
                    r'\1\n  anvaya: { title: "Anvaya & Kāraka Syntax Lab (अन्वय-कारकम्)", desc: "Interactive prose-order builder, Kāraka role drill & 6-Kāraka Pāṇinian matrix." },',
                    js,
                    count=1,
                )
                break

    if "window.SastrasvamAnvaya?.renderAnvayaIfActive?.();" not in js:
        for anchor in [
            'if (sec === "upasarga") window.SastrasvamUpasarga?.renderUpasargaIfActive?.();',
            'if (sec === "sandhi") window.SastrasvamSandhi?.renderSandhiIfActive?.();',
            'if (sec === "reader") window.SastrasvamReader?.renderReaderIfActive?.();',
            "window.SastrasvamGrammarDecks?.renderActiveModule?.();",
        ]:
            if anchor in js:
                js = js.replace(
                    anchor,
                    anchor + '\n  if (sec === "anvaya") window.SastrasvamAnvaya?.renderAnvayaIfActive?.();',
                    1,
                )
                break

    p.write_text(js, encoding="utf-8")
    print("app.js: registered /anvaya route")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    if not p.exists():
        return
    css = read_norm(p)
    marker = "/* ==================== Phase 4: Anvaya & Kāraka Lab (/anvaya) + Active Typed Recall ==================== */"
    if marker in css:
        css = css[: css.index(marker)].rstrip() + "\n\n" + PHASE4_CSS.strip() + "\n"
    else:
        css = css.rstrip() + "\n\n" + PHASE4_CSS.strip() + "\n"
    p.write_text(css, encoding="utf-8")
    print("styles.css: installed Anvaya Builder, Kāraka badges & Active Typed Recall styling")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    for asset in ['"/sastrasvam_anvaya.js"', '"/sastrasvam_active_recall.js"']:
        if asset not in sw:
            for anchor in ['"/sastrasvam_upasarga.js"', '"/sastrasvam_sandhi.js"', '"/sastrasvam_peak.js"']:
                if anchor in sw:
                    sw = sw.replace(anchor, f'{anchor},\n  {asset}', 1)
                    break
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 62)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        print(f"sw.js: precached Phase 4 modules & ensured cache sastrasvam-v{next_v}")
    p.write_text(sw, encoding="utf-8")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")

    a_js = root / "sastrasvam_anvaya.js"
    a_js.write_text(ANVAYA_JS.strip() + "\n", encoding="utf-8")
    print(f"sastrasvam_anvaya.js: wrote {a_js.stat().st_size:,} bytes")

    ar_js = root / "sastrasvam_active_recall.js"
    ar_js.write_text(ACTIVE_RECALL_JS.strip() + "\n", encoding="utf-8")
    print(f"sastrasvam_active_recall.js: wrote {ar_js.stat().st_size:,} bytes")

    patch_index_html(root)
    patch_app_js(root)
    patch_styles_css(root)
    patch_sw_js(root)

    print("\n=== PHASE 4 COMPLETE: ANVAYA & KĀRAKA LAB (/anvaya) + ACTIVE TYPED RECALL ===")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "Phase 4: Add Anvaya & Karaka Syntax Lab (/anvaya) & Active Typed Recall mode for Drills & Recovery"')
    print("  git push")


if __name__ == "__main__":
    main()
