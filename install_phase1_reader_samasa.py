#!/usr/bin/env python3
r"""
Śāstrasvam — Phase 1 Expansion: Guided Śāstra Reader & Samāsa Lab (/reader)
===========================================================================
Adds the `/reader` module seamlessly into Śāstrasvam:
  1. Guided Interlinear Śāstra Reader (`sastrasvam_reader.js`):
     • Full 107 Ślokas (1,000 Names) of Śrī Viṣṇu Sahasranāma (loaded live from
       `/data/vsn_morphology.json`) + all 18 Mantras of the Īśāvāsya Upaniṣad.
     • Live Readability Coverage Meter computed from your actual mastered Dhātus.
     • Tap any word to decode Vibhakti, Samāsa, Pāṇinian derivation, Sanskrit audio,
       jump directly to its Dhātu card (`/dhatu`), or push unknown roots directly
       into Mandatory 2× Recovery!
  2. Samāsa & Vigraha Lab:
     • Interactive 6-Samāsa Pāṇinian reference guide + contrastive wrong/right
       drill across hundreds of authentic VSN compounds + classical Avyayībhāva/Dvandva.
  3. High-Leverage Root-Gap Finder:
     • Ranks unmastered Dhātus by frequency across all 1,000 VSN names so you study
       the roots that unlock the most real verses first.
  4. Clean Routing & Native Hooks:
     • Adds `Reader` tab to `.module-nav` in `index.html`.
     • Registers `/reader` in `app.js` + exposes `window.SastrasvamJumpToDhatu(id)`.
     • Exposes `window.SastrasvamAP.enqueueToRecovery(deck, cardId, reason)` in
       `anti_procrastination.js`.
     • Precaches `/sastrasvam_reader.js` & `/data/vsn_morphology.json` in `sw.js` (`v59`).

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\install_phase1_reader_samasa.py
"""

from __future__ import annotations

import re
from pathlib import Path

READER_JS = r"""/* =========================================================================
 * Śāstrasvam — Phase 1: Guided Śāstra Reader & Samāsa Lab (/reader)
 * =========================================================================
 * Turns Śāstrasvam's 1,000-name Śrī Viṣṇu Sahasranāma morphology ledger
 * (107 ślokas) + all 18 Mantras of Īśāvāsya Upaniṣad into an interactive
 * reading & compound-mastery workbench:
 *   • Tab 1: Guided Reader — Tap any word for Padaccheda, Vibhakti, Samāsa,
 *     Pāṇinian derivation, live Dhātu mastery status, Jump to Dhātu Card,
 *     and one-tap "+ Send to 2× Recovery" integration!
 *   • Tab 2: Samāsa & Vigraha Lab — Classical 6-Samāsa Pāṇinian matrix +
 *     contrastive MCQ drill across hundreds of VSN compounds explaining WHY
 *     your chosen Samāsa is wrong & WHY the right Samāsa fits (Pāṇini sūtras).
 *   • Tab 3: Root-Gap Finder — Ranks unmastered Dhātus by reading frequency
 *     across the 1,000 VSN names so you study the highest-leverage roots first.
 * ========================================================================= */
(function () {
  const ISAVASYA = [
  {
    "num": 1,
    "text": "ईशा वास्यमिदं सर्वं यत्किञ्च जगत्यां जगत् । तेन त्यक्तेन भुञ्जीथा मा गृधः कस्यस्विद्धनम् ॥ १ ॥",
    "translation": "All this—whatever moves in this moving universe—is to be pervaded by the Lord. Protect yourself through renunciation; do not covet anyone's wealth.",
    "words": [
      {
        "w": "ईशा",
        "iast": "īśā",
        "decl": "Inst. Sg. Masc. (तृतीया एक.)",
        "samasa": "Simple",
        "der": "ईश (2A, ऐश्वर्ये) + क",
        "tr": "by the Lord / Supreme Ruler",
        "dhatu": "ईश"
      },
      {
        "w": "वास्यम्",
        "iast": "vāsyam",
        "decl": "Nom. Sg. Neut. (प्रथमा एक.)",
        "samasa": "Kṛdanta",
        "der": "वस (2A, आच्छादने) + णिच् + ण्यत् (Pāṇ. 3.1.124)",
        "tr": "to be enveloped / pervaded",
        "dhatu": "वस"
      },
      {
        "w": "जगत्याम्",
        "iast": "jagatyām",
        "decl": "Loc. Sg. Fem. (सप्तमी एक.)",
        "samasa": "Kṛdanta",
        "der": "गमॢ (1P) redup. + क्विप् + ङीप्",
        "tr": "in this moving world / earth",
        "dhatu": "गमॢ"
      },
      {
        "w": "त्यक्तेन",
        "iast": "tyaktena",
        "decl": "Inst. Sg. Neut. (तृतीया एक.)",
        "samasa": "Kṛdanta",
        "der": "त्यज (1P, हानौ) + क्त (कुत्व 8.2.30)",
        "tr": "through renunciation / detachment",
        "dhatu": "त्यज"
      },
      {
        "w": "भुञ्जीथाः",
        "iast": "bhuñjīthāḥ",
        "decl": "Vidhiliṅ 2sg Ātm.",
        "samasa": "Tiṅanta",
        "der": "भुज (7U, पालनाभ्यवहारयोः) + विधिलिङ् थास्",
        "tr": "you should sustain / enjoy (yourself)",
        "dhatu": "भुज"
      },
      {
        "w": "गृधः",
        "iast": "gṛdhaḥ",
        "decl": "Luṅ 2sg Par. (Mā-yoga)",
        "samasa": "Tiṅanta",
        "der": "गृधु (4P, अभिकाङ्क्षायाम्) + लुङ् (अडागमाभाव 6.4.74)",
        "tr": "(do not) covet / crave",
        "dhatu": "गृधु"
      }
    ]
  },
  {
    "num": 2,
    "text": "कुर्वन्नेवेह कर्माणि जिजीविषेच्छतं समाः । एवं त्वयि नान्यथेतोऽस्ति न कर्म लिप्यते नरे ॥ २ ॥",
    "translation": "Performing righteous actions here, one may wish to live a hundred years. Thus—and in no other way—action does not cling to you as a mortal.",
    "words": [
      {
        "w": "कुर्वन्",
        "iast": "kurvan",
        "decl": "Nom. Sg. Masc. (शतृ)",
        "samasa": "Kṛdanta",
        "der": "डुकृञ् (8U, करणे) + शतृ (Pāṇ. 3.2.124)",
        "tr": "while performing",
        "dhatu": "डुकृञ्"
      },
      {
        "w": "कर्माणि",
        "iast": "karmāṇi",
        "decl": "Acc. Pl. Neut. (द्वितीया बहु.)",
        "samasa": "Kṛdanta",
        "der": "डुकृञ् (8U) + मनिन् (Uṇādi 4.145)",
        "tr": "actions / duties",
        "dhatu": "डुकृञ्"
      },
      {
        "w": "जिजीविषेत्",
        "iast": "jijīviṣet",
        "decl": "Vidhiliṅ 3sg Par. (Sannanta)",
        "samasa": "Tiṅanta",
        "der": "जीव (1P) + सन् (Desiderative 3.1.7) + विधिलिङ्",
        "tr": "one should wish to live",
        "dhatu": "जीव"
      },
      {
        "w": "अस्ति",
        "iast": "asti",
        "decl": "Laṭ 3sg Par.",
        "samasa": "Tiṅanta",
        "der": "अस (2P, भुवि) + तिप्",
        "tr": "exists / is",
        "dhatu": "अस"
      },
      {
        "w": "लिप्यते",
        "iast": "lipyate",
        "decl": "Laṭ 3sg Karmaṇi (Passive)",
        "samasa": "Tiṅanta",
        "der": "लिप (6U, उपदेहे) + यक् (3.1.67) + ते",
        "tr": "clings / stains",
        "dhatu": "लिप"
      }
    ]
  },
  {
    "num": 3,
    "text": "असुर्या नाम ते लोका अन्धेन तमसावृताः । तांस्ते प्रेत्याभिगच्छन्ति ये के चात्महनो जनाः ॥ ३ ॥",
    "translation": "Demonic are those worlds enveloped in blinding darkness; to them after departing go all those who slay their own Self (through ignorance).",
    "words": [
      {
        "w": "आवृताः",
        "iast": "āvṛtāḥ",
        "decl": "Nom. Pl. Masc. (क्त)",
        "samasa": "Kṛdanta",
        "der": "आङ् + वृञ् (5U, वरणे) + क्त",
        "tr": "enveloped / shrouded",
        "dhatu": "वृञ्"
      },
      {
        "w": "प्रेत्य",
        "iast": "pretya",
        "decl": "Indeclinable (ल्यप्)",
        "samasa": "Kṛdanta",
        "der": "प्र + इण् (2P, गतौ) + ल्यप् (Pāṇ. 7.1.37)",
        "tr": "having departed (after death)",
        "dhatu": "इण्"
      },
      {
        "w": "अभिगच्छन्ति",
        "iast": "abhigacchanti",
        "decl": "Laṭ 3pl Par.",
        "samasa": "Tiṅanta",
        "der": "अभि + गमॢ (1P, गतौ) + झि",
        "tr": "they go toward / attain",
        "dhatu": "गमॢ"
      },
      {
        "w": "आत्महनः",
        "iast": "ātmahanaḥ",
        "decl": "Nom. Pl. Masc.",
        "samasa": "Upapada Tatpuruṣa",
        "der": "आत्मन् + हन (2P, हिंसायाम्) + क्विप्",
        "tr": "slayers of the Self (ignoring Ātman)",
        "dhatu": "हन"
      }
    ]
  },
  {
    "num": 4,
    "text": "अनेजदेकं मनसो जवीयो नैनद्देवा आप्नुवन्पूर्वमर्षत् । तद्धावतोऽन्यानत्येति तिष्ठत्तस्मिन्नपो मातरिश्वा दधाति ॥ ४ ॥",
    "translation": "Unmoving, the One is swifter than the mind; the senses could not overtake It, already gone ahead. Standing still, It outruns all that run; in It, Cosmic Prāṇa upholds all actions.",
    "words": [
      {
        "w": "अनेजत्",
        "iast": "anejat",
        "decl": "Nom. Sg. Neut.",
        "samasa": "Nañ-Tatpuruṣa",
        "der": "नञ् + एजृ (1A, कम्पने) + शतृ",
        "tr": "unmoving / unwavering",
        "dhatu": "एजृ"
      },
      {
        "w": "आप्नुवन्",
        "iast": "āpnuvan",
        "decl": "Laṅ 3pl Par.",
        "samasa": "Tiṅanta",
        "der": "आपॢ (5P, व्याप्तौ) + श्नु + झि (अडागमाभाव वैदिक)",
        "tr": "reached / overtook",
        "dhatu": "आपॢ"
      },
      {
        "w": "अत्येति",
        "iast": "atyeti",
        "decl": "Laṭ 3sg Par.",
        "samasa": "Tiṅanta",
        "der": "अति + इण् (2P, गतौ) + तिप्",
        "tr": "outruns / surpasses",
        "dhatu": "इण्"
      },
      {
        "w": "तिष्ठत्",
        "iast": "tiṣṭhat",
        "decl": "Nom. Sg. Neut. (शतृ)",
        "samasa": "Kṛdanta",
        "der": "ष्ठा (1P, गतिनिवृत्तौ) + शतृ",
        "tr": "standing completely still",
        "dhatu": "ष्ठा"
      },
      {
        "w": "दधाति",
        "iast": "dadhāti",
        "decl": "Laṭ 3sg Par.",
        "samasa": "Tiṅanta",
        "der": "डुधाञ् (3U, धारणे) + श्लु + तिप्",
        "tr": "sustains / apportions",
        "dhatu": "डुधाञ्"
      }
    ]
  },
  {
    "num": 5,
    "text": "तदेजति तन्नैजति तद्दूरे तद्वन्तिके । तदन्तरस्य सर्वस्य तदु सर्वस्यास्य बाह्यतः ॥ ५ ॥",
    "translation": "It moves and It moves not; It is far and yet very near. It is within all this, and It is also outside all this.",
    "words": [
      {
        "w": "एजति",
        "iast": "ejati",
        "decl": "Laṭ 3sg Par.",
        "samasa": "Tiṅanta",
        "der": "एजृ (1A/P, कम्पने) + तिप्",
        "tr": "moves / stirs",
        "dhatu": "एजृ"
      },
      {
        "w": "दूरे",
        "iast": "dūre",
        "decl": "Loc. Sg. Neut.",
        "samasa": "Simple",
        "der": "दूर (far, to the ignorant)",
        "tr": "afar / distant",
        "dhatu": ""
      },
      {
        "w": "अन्तिके",
        "iast": "antike",
        "decl": "Loc. Sg. Neut.",
        "samasa": "Simple",
        "der": "अन्तिक (very near, as the Self)",
        "tr": "right near / intimate",
        "dhatu": ""
      },
      {
        "w": "बाह्यतः",
        "iast": "bāhyataḥ",
        "decl": "Indeclinable (तसिल्)",
        "samasa": "Taddhita",
        "der": "बाह्य + तसिल् (Pāṇ. 5.3.7)",
        "tr": "outside / transcending",
        "dhatu": ""
      }
    ]
  },
  {
    "num": 6,
    "text": "यस्तु सर्वाणि भूतान्यात्मन्येवानुपश्यति । सर्वभूतेषु चात्मानं ततो न विजुगुप्सते ॥ ६ ॥",
    "translation": "He who sees all beings in the very Self, and the Self in all beings, feels no revulsion or hatred thereafter.",
    "words": [
      {
        "w": "भूतानि",
        "iast": "bhūtāni",
        "decl": "Acc. Pl. Neut.",
        "samasa": "Kṛdanta",
        "der": "भू (1P, सत्तायाम्) + क्त",
        "tr": "all living beings",
        "dhatu": "भू"
      },
      {
        "w": "अनुपश्यति",
        "iast": "anupaśyati",
        "decl": "Laṭ 3sg Par.",
        "samasa": "Tiṅanta",
        "der": "अनु + दृशिर् (1P, प्रेक्षणे) + तिप् (पश्य-आदेश 7.3.78)",
        "tr": "beholds continuously",
        "dhatu": "दृशिर्"
      },
      {
        "w": "सर्वभूतेषु",
        "iast": "sarvabhūteṣu",
        "decl": "Loc. Pl. Neut.",
        "samasa": "Karmadhāraya",
        "der": "सर्व + भूत (भू+क्त)",
        "tr": "within all beings",
        "dhatu": "भू"
      },
      {
        "w": "विजुगुप्सते",
        "iast": "vijugupsate",
        "decl": "Laṭ 3sg Ātm. (Sannanta)",
        "samasa": "Tiṅanta",
        "der": "वि + गुपू (1P) + सन् (Pāṇ. 3.1.5 गुप्तिज्किद्भ्यः सन्)",
        "tr": "recoils / feels revulsion",
        "dhatu": "गुपू"
      }
    ]
  },
  {
    "num": 7,
    "text": "यस्मिन्सर्वाणि भूतान्यात्मैवाभूद्विजानतः । तत्र को मोहः कः शोक एकत्वमनुपश्यतः ॥ ७ ॥",
    "translation": "When for the knower all beings have become the very Self, what delusion or what sorrow can remain for one beholding Oneness?",
    "words": [
      {
        "w": "अभूत्",
        "iast": "abhūt",
        "decl": "Luṅ 3sg Par.",
        "samasa": "Tiṅanta",
        "der": "भू (1P) + लुङ् (च्लेर्लुक् 2.4.77)",
        "tr": "has become",
        "dhatu": "भू"
      },
      {
        "w": "विजानतः",
        "iast": "vijānataḥ",
        "decl": "Gen. Sg. Masc. (शतृ)",
        "samasa": "Kṛdanta",
        "der": "वि + ज्ञा (9P, अवबोधने) + शतृ",
        "tr": "of the wise knower",
        "dhatu": "ज्ञा"
      },
      {
        "w": "मोहः",
        "iast": "mohaḥ",
        "decl": "Nom. Sg. Masc.",
        "samasa": "Kṛdanta",
        "der": "मुह (4P, वैचित्त्ये) + घञ्",
        "tr": "delusion / confusion",
        "dhatu": "मुह"
      },
      {
        "w": "शोकः",
        "iast": "śokaḥ",
        "decl": "Nom. Sg. Masc.",
        "samasa": "Kṛdanta",
        "der": "शुच (1P, शोके) + घञ् (कुत्व 7.3.52)",
        "tr": "grief / sorrow",
        "dhatu": "शुच"
      },
      {
        "w": "एकत्वम्",
        "iast": "ekatvam",
        "decl": "Acc. Sg. Neut.",
        "samasa": "Taddhita",
        "der": "एक + त्व (Bhāva 5.1.119)",
        "tr": "non-dual Oneness",
        "dhatu": ""
      }
    ]
  },
  {
    "num": 8,
    "text": "स पर्यगाच्छुक्रमकायमव्रणमस्नाविरं शुद्धमपापविद्धम् । कविर्मनीषी परिभूः स्वयम्भूः याथातथ्यतोऽर्थान्व्यदधाच्छाश्वतीभ्यः समाभ्यः ॥ ८ ॥",
    "translation": "He pervades all—effulgent, bodiless, scatheless, pure, untouched by evil. The Seer, Wise, All-Encompassing, Self-Existent has duly apportioned realities across eternal cycles.",
    "words": [
      {
        "w": "पर्यगात्",
        "iast": "paryagāt",
        "decl": "Luṅ 3sg Par.",
        "samasa": "Tiṅanta",
        "der": "परि + इण् (2P, गतौ) + लुङ् (गा-आदेश 2.4.45)",
        "tr": "encompassed / attained",
        "dhatu": "इण्"
      },
      {
        "w": "शुद्धम्",
        "iast": "śuddham",
        "decl": "Nom. Sg. Neut. (क्त)",
        "samasa": "Kṛdanta",
        "der": "शुध (4P, शौचे) + क्त (Bartholomae 8.2.40)",
        "tr": "spotlessly pure",
        "dhatu": "शुध"
      },
      {
        "w": "अपापविद्धम्",
        "iast": "apāpaviddham",
        "decl": "Nom. Sg. Neut.",
        "samasa": "Nañ-Tatpuruṣa",
        "der": "नञ् + पाप + व्यध (4P) + क्त (Samprasāraṇa)",
        "tr": "untouched by sin",
        "dhatu": "व्यध"
      },
      {
        "w": "स्वयम्भूः",
        "iast": "svayambhūḥ",
        "decl": "Nom. Sg. Masc.",
        "samasa": "Upapada Tatpuruṣa",
        "der": "स्वयम् + भू (1P) + क्विप्",
        "tr": "Self-Existent",
        "dhatu": "भू"
      },
      {
        "w": "व्यदधात्",
        "iast": "vyadadhāt",
        "decl": "Laṅ 3sg Par.",
        "samasa": "Tiṅanta",
        "der": "वि + डुधाञ् (3U, धारणे) + लङ्",
        "tr": "ordained / apportioned",
        "dhatu": "डुधाञ्"
      }
    ]
  },
  {
    "num": 9,
    "text": "अन्धं तमः प्रविशन्ति येऽविद्यामुपासते । ततो भूय इव ते तमो य उ विद्यायां रताः ॥ ९ ॥",
    "translation": "Into blinding darkness enter those who worship ritual/ignorance alone; into even greater darkness enter those who delight solely in dry conceptual knowledge.",
    "words": [
      {
        "w": "प्रविशन्ति",
        "iast": "praviśanti",
        "decl": "Laṭ 3pl Par.",
        "samasa": "Tiṅanta",
        "der": "प्र + विश (6P, प्रवेशने) + झि",
        "tr": "they enter",
        "dhatu": "विश"
      },
      {
        "w": "उपासते",
        "iast": "upāsate",
        "decl": "Laṭ 3pl Ātm.",
        "samasa": "Tiṅanta",
        "der": "उप + आस (2A, उपवेशने) + झ (अदभ्यस्तात् 7.1.4)",
        "tr": "they worship / pursue",
        "dhatu": "आस"
      },
      {
        "w": "रताः",
        "iast": "ratāḥ",
        "decl": "Nom. Pl. Masc. (क्त)",
        "samasa": "Kṛdanta",
        "der": "रमु (1A, क्रीडायाम्) + क्त (अनुनासिकलोप 6.4.37)",
        "tr": "delighting in / attached to",
        "dhatu": "रमु"
      }
    ]
  },
  {
    "num": 10,
    "text": "अन्यदेवाहुर्विद्ययाऽन्यदाहुरविद्यया । इति शुश्रुम धीराणां ये नस्तद्विचचक्षिरे ॥ १० ॥",
    "translation": "Distinct indeed is the fruit said to come from meditation, and distinct that from karma; so have we heard from the wise who explained it clearly to us.",
    "words": [
      {
        "w": "आहुः",
        "iast": "āhuḥ",
        "decl": "Laṭ 3pl Par. (Irreg.)",
        "samasa": "Tiṅanta",
        "der": "ब्रूञ् (2U) → आह-आदेश (Pāṇ. 3.4.84 ब्रुवः पञ्चानामादित आहो ब्रुवः)",
        "tr": "they declare / say",
        "dhatu": "ब्रूञ्"
      },
      {
        "w": "शुश्रुम",
        "iast": "śuśruma",
        "decl": "Liṭ 1pl Par.",
        "samasa": "Tiṅanta",
        "der": "श्रु (5P, श्रवणे) + लिट् मस्",
        "tr": "we have heard",
        "dhatu": "श्रु"
      },
      {
        "w": "विचचक्षिरे",
        "iast": "vicacakṣire",
        "decl": "Liṭ 3pl Ātm.",
        "samasa": "Tiṅanta",
        "der": "वि + चक्षिङ् (2A, व्यक्तायां वाचि) + लिट् इरेच्",
        "tr": "they explained lucidly",
        "dhatu": "चक्षिङ्"
      }
    ]
  },
  {
    "num": 11,
    "text": "विद्यां चाविद्यां च यस्तद्वेदोभयं सह । अविद्यया मृत्युं तीर्त्वा विद्ययाऽमृतमश्नुते ॥ ११ ॥",
    "translation": "He who knows both meditation and righteous action together crosses over death through karma and attains immortality through wisdom.",
    "words": [
      {
        "w": "वेद",
        "iast": "veda",
        "decl": "Laṭ 3sg Par. (Vedic/Liṭ-form)",
        "samasa": "Tiṅanta",
        "der": "विद (2P, ज्ञाने) + लट् (विदो लटो वा 3.4.83)",
        "tr": "knows directly",
        "dhatu": "विद"
      },
      {
        "w": "मृत्युम्",
        "iast": "mṛtyum",
        "decl": "Acc. Sg. Masc.",
        "samasa": "Kṛdanta",
        "der": "मृङ् (6A, प्राणत्यागे) + त्युक्",
        "tr": "mortality / death",
        "dhatu": "मृङ्"
      },
      {
        "w": "तीर्त्वा",
        "iast": "tīrtvā",
        "decl": "Indeclinable (क्त्वा)",
        "samasa": "Kṛdanta",
        "der": "तॄ (1P, तरणे) + क्त्वा (ईत्त्व 7.1.100)",
        "tr": "having crossed over",
        "dhatu": "तॄ"
      },
      {
        "w": "अश्नुते",
        "iast": "aśnute",
        "decl": "Laṭ 3sg Ātm.",
        "samasa": "Tiṅanta",
        "der": "अशू (5A, व्याप्तौ) + श्नु + ते",
        "tr": "attains / enjoys",
        "dhatu": "अशू"
      }
    ]
  },
  {
    "num": 12,
    "text": "अन्धं तमः प्रविशन्ति येऽसम्भूतिमुपासते । ततो भूय इव ते तमो य उ सम्भूत्यां रताः ॥ १२ ॥",
    "translation": "Into blinding darkness enter those who worship the unmanifest Prakṛti alone; into even greater darkness enter those attached solely to manifested Hiraṇyagarbha.",
    "words": [
      {
        "w": "असम्भूतिम्",
        "iast": "asambhūtim",
        "decl": "Acc. Sg. Fem.",
        "samasa": "Nañ-Tatpuruṣa",
        "der": "नञ् + सम् + भू (1P) + क्तिन्",
        "tr": "the Unmanifest (Prakṛti)",
        "dhatu": "भू"
      },
      {
        "w": "सम्भूत्याम्",
        "iast": "sambhūtyām",
        "decl": "Loc. Sg. Fem.",
        "samasa": "Kṛdanta",
        "der": "सम् + भू (1P) + क्तिन्",
        "tr": "in the Manifested (Hiraṇyagarbha)",
        "dhatu": "भू"
      }
    ]
  },
  {
    "num": 13,
    "text": "अन्यदेवाहुः सम्भवादन्यदाहुरसम्भवात् । इति शुश्रुम धीराणां ये नस्तद्विचचक्षिरे ॥ १३ ॥",
    "translation": "Distinct is the result declared from worship of the Manifest, and distinct from the Unmanifest; thus we have heard from the sages who taught us.",
    "words": [
      {
        "w": "सम्भवात्",
        "iast": "sambhavāt",
        "decl": "Abl. Sg. Masc. (पञ्चमी एक.)",
        "samasa": "Kṛdanta",
        "der": "सम् + भू (1P) + अप् (3.3.57)",
        "tr": "from the Manifest",
        "dhatu": "भू"
      },
      {
        "w": "असम्भवात्",
        "iast": "asambhavāt",
        "decl": "Abl. Sg. Masc.",
        "samasa": "Nañ-Tatpuruṣa",
        "der": "नञ् + सम् + भू (1P) + अप्",
        "tr": "from the Unmanifest",
        "dhatu": "भू"
      }
    ]
  },
  {
    "num": 14,
    "text": "सम्भूतिं च विनाशं च यस्तद्वेदोभयं सह । विनाशेन मृत्युं तीर्त्वा सम्भूत्याऽमृतमश्नुते ॥ १४ ॥",
    "translation": "He who knows both the Unmanifest and the Manifest together overcomes limitation through the Manifest and attains immortality through the Unmanifest.",
    "words": [
      {
        "w": "विनाशम्",
        "iast": "vināśam",
        "decl": "Acc. Sg. Masc.",
        "samasa": "Kṛdanta",
        "der": "वि + णश (4P, अदर्शने) + घञ्",
        "tr": "the perishable / manifested cosmos",
        "dhatu": "णश"
      },
      {
        "w": "अमृतम्",
        "iast": "amṛtam",
        "decl": "Acc. Sg. Neut.",
        "samasa": "Nañ-Tatpuruṣa",
        "der": "नञ् + मृङ् (6A) + क्त",
        "tr": "immortality",
        "dhatu": "मृङ्"
      }
    ]
  },
  {
    "num": 15,
    "text": "हिरण्मयेन पात्रेण सत्यस्यापिहितं मुखम् । तत्त्वं पूषन्नपावृणु सत्यधर्माय दृष्टये ॥ १५ ॥",
    "translation": "The face of Truth is veiled by a golden disc. Uncover it, O Nourisher (Sun), so that I whose Dharma is Truth may behold It.",
    "words": [
      {
        "w": "अपिहितम्",
        "iast": "apihitam",
        "decl": "Nom. Sg. Neut. (क्त)",
        "samasa": "Kṛdanta",
        "der": "अपि + डुधाञ् (3U) + क्त (दधातेर्हिः 7.4.42)",
        "tr": "covered / veiled",
        "dhatu": "डुधाञ्"
      },
      {
        "w": "अपावृणु",
        "iast": "apāvṛṇu",
        "decl": "Loṭ 2sg Par.",
        "samasa": "Tiṅanta",
        "der": "अप + आङ् + वृञ् (5U, वरणे) + श्नु + सिप्",
        "tr": "please uncover / unveil!",
        "dhatu": "वृञ्"
      },
      {
        "w": "सत्यधर्माय",
        "iast": "satyadharmāya",
        "decl": "Dat. Sg. Masc. (चतुर्थी एक.)",
        "samasa": "Bahuvrīhi",
        "der": "सत्य (अस+शतृ+यत्) + धर्म (धृञ्+मन्)",
        "tr": "for one devoted to Truth",
        "dhatu": "धृञ्"
      },
      {
        "w": "दृष्टये",
        "iast": "dṛṣṭaye",
        "decl": "Dat. Sg. Fem. (क्तिन्)",
        "samasa": "Kṛdanta",
        "der": "दृशिर् (1P, प्रेक्षणे) + क्तिन् (3.3.94)",
        "tr": "for direct vision / beholding",
        "dhatu": "दृशिर्"
      }
    ]
  },
  {
    "num": 16,
    "text": "पूषन्नेकर्षे यम सूर्य प्राजापत्य व्यूह रश्मीन्समूह तेजः । यत्ते रूपं कल्याणतमं तत्ते पश्यामि योऽसावसौ पुरुषः सोऽहमस्मि ॥ १६ ॥",
    "translation": "O Nourisher, Lone Seer, Controller, Sun, gather your rays and soften your blaze; I behold your most auspicious form. That Cosmic Person yonder—I am He!",
    "words": [
      {
        "w": "व्यूह",
        "iast": "vyūha",
        "decl": "Loṭ 2sg Par.",
        "samasa": "Tiṅanta",
        "der": "वि + ऊह (1U, वितर्के/नयने) + लोट्",
        "tr": "withdraw / disperse!",
        "dhatu": "ऊह"
      },
      {
        "w": "पश्यामि",
        "iast": "paśyāmi",
        "decl": "Laṭ 1sg Par.",
        "samasa": "Tiṅanta",
        "der": "दृशिर् (1P, प्रेक्षणे) + मिप् (पश्य-आदेश 7.3.78)",
        "tr": "I behold",
        "dhatu": "दृशिर्"
      },
      {
        "w": "अस्मि",
        "iast": "asmi",
        "decl": "Laṭ 1sg Par.",
        "samasa": "Tiṅanta",
        "der": "अस (2P, भुवि) + मिप्",
        "tr": "I am",
        "dhatu": "अस"
      }
    ]
  },
  {
    "num": 17,
    "text": "वायुरनिलममृतमथेदं भस्मान्तं शरीरम् । ॐ क्रतो स्मर कृतं स्मर क्रतो स्मर कृतं स्मर ॥ १७ ॥",
    "translation": "May this breath merge into the Immortal Cosmic Wind, while this body ends in ashes. Oṁ! O Mind/Resolve, remember—remember all that has been done!",
    "words": [
      {
        "w": "वायुः",
        "iast": "vāyuḥ",
        "decl": "Nom. Sg. Masc.",
        "samasa": "Kṛdanta",
        "der": "वा (2P, गतिगन्धनयोः) + उण्",
        "tr": "vital breath",
        "dhatu": "वा"
      },
      {
        "w": "अनिलम्",
        "iast": "anilam",
        "decl": "Acc. Sg. Masc.",
        "samasa": "Kṛdanta",
        "der": "अन (2P, प्राणने) + इलच्",
        "tr": "Cosmic Wind (Sūtrātmā)",
        "dhatu": "अन"
      },
      {
        "w": "स्मर",
        "iast": "smara",
        "decl": "Loṭ 2sg Par.",
        "samasa": "Tiṅanta",
        "der": "स्मृ (1P, चिन्तायाम्) + लोट्",
        "tr": "remember!",
        "dhatu": "स्मृ"
      },
      {
        "w": "कृतम्",
        "iast": "kṛtam",
        "decl": "Acc. Sg. Neut. (क्त)",
        "samasa": "Kṛdanta",
        "der": "डुकृञ् (8U, करणे) + क्त",
        "tr": "all deeds performed",
        "dhatu": "डुकृञ्"
      }
    ]
  },
  {
    "num": 18,
    "text": "अग्ने नय सुपथा राये अस्मान्विश्वानि देव वयुनानि विद्वान् । युयोध्यस्मज्जुहुराणमेनो भूयिष्ठां ते नमउक्तिं विधेम ॥ १८ ॥",
    "translation": "O Radiant Agni, lead us along the auspicious path to spiritual wealth, knowing all our deeds. Remove crooked sin from us; we offer You our deepest words of homage.",
    "words": [
      {
        "w": "नय",
        "iast": "naya",
        "decl": "Loṭ 2sg Par.",
        "samasa": "Tiṅanta",
        "der": "णीञ् (1U, प्रापणे) + लोट्",
        "tr": "lead us!",
        "dhatu": "णीञ्"
      },
      {
        "w": "विद्वान्",
        "iast": "vidvān",
        "decl": "Nom. Sg. Masc. (क्वसु)",
        "samasa": "Kṛdanta",
        "der": "विद (2P, ज्ञाने) + क्वसु (Pāṇ. 3.2.107)",
        "tr": "all-knowing",
        "dhatu": "विद"
      },
      {
        "w": "युयोधि",
        "iast": "yuyodhi",
        "decl": "Loṭ 2sg Par. (Vedic)",
        "samasa": "Tiṅanta",
        "der": "यु (2P/3P, पृथग्भावे) + लोट् हि→धि",
        "tr": "ward off / separate!",
        "dhatu": "यु"
      },
      {
        "w": "विधेम",
        "iast": "vidhema",
        "decl": "Vidhiliṅ 1pl Par.",
        "samasa": "Tiṅanta",
        "der": "वि + डुधाञ् (3U, धारणे) + विधिलिङ्",
        "tr": "may we offer",
        "dhatu": "डुधाञ्"
      }
    ]
  }
];

  const SAMASA_GUIDE = {
    Bahuvrīhi: {
      sa: "बहुव्रीहिः",
      sutra: "Pāṇ. 2.2.24 (अनेकमन्यपदार्थे)",
      head: "अन्यपदप्रधान (External referent / possessive)",
      desc: "Denotes an external person or thing POSSESSING the combined attribute (exocentric). Example: पद्मनाभः = 'He in whose navel is a lotus' (masculine even though नाभि is feminine).",
    },
    "Upapada Tatpuruṣa": {
      sa: "उपपदतत्पुरुषः",
      sutra: "Pāṇ. 2.2.19 (उपपदमतिङ्)",
      head: "उत्तरपदप्रधान (Verbal root + Kṛt suffix as final member)",
      desc: "A noun/prefix (Upapada) fuses obligatorily with a verbal derivative (`-दः`, `-कृत्`, `-हा`, `-जः`, `-धृक्`, `-गः`, `-ज्ञः`). Example: सर्वज्ञः = 'all-knowing' (सर्व + ज्ञा + क).",
    },
    Tatpuruṣa: {
      sa: "तत्पुरुषः",
      sutra: "Pāṇ. 2.1.22 (तत्पुरुषः)",
      head: "उत्तरपदप्रधान (Final member is the grammatical head)",
      desc: "First member stands in a Vibhakti (case) relation—most often Genitive (Ṣaṣṭhī) or Instrumental (Tṛtīyā)—to the final member. Example: देवपतिः = 'Lord of the Devas'.",
    },
    Karmadhāraya: {
      sa: "कर्मधारयः",
      sutra: "Pāṇ. 1.2.42 & 2.1.57 (विशेषणं विशेष्येण बहुलम्)",
      head: "उत्तरपदप्रधान (Same-case / Appositional modifier)",
      desc: "A subtype of Tatpuruṣa where both members refer to the SAME entity in the same case (Adjective + Noun or Upamāna + Upameya). Example: महादेवः = 'the Great Lord'.",
    },
    "Nañ-Tatpuruṣa": {
      sa: "नञ्तत्पुरुषः",
      sutra: "Pāṇ. 2.2.6 (नञ्)",
      head: "उत्तरपदप्रधान (Negation अ- / अन्-)",
      desc: "Negative particle `नञ्` (`अ-` before consonants, `अन्-` before vowels) negates the following noun/participle. Example: अनन्तम् = 'not having an end' / अव्ययम् = 'imperishable'.",
    },
    Avyayībhāva: {
      sa: "अव्ययीभावः",
      sutra: "Pāṇ. 2.1.5 (अव्ययीभावः)",
      head: "पूर्वपदप्रधान (Indeclinable adverbial compound)",
      desc: "First member is an Avyaya/Upasarga; the whole compound becomes a neuter indeclinable adverb. Example: यथाशक्ति = 'according to strength', प्रतिदिनम् = 'every day'.",
    },
    Dvandva: {
      sa: "द्वन्द्वः",
      sutra: "Pāṇ. 2.2.29 (चार्थे द्वन्द्वः)",
      head: "उभयपदप्रधान (Co-ordinative 'and')",
      desc: "Joins two or more co-equal nouns with the sense of 'च' (and). Example: भूतभव्यभवत् = 'past, future, and present', जन्ममृत्युजरा = 'birth, death, and aging'.",
    },
  };

  let vsnData = null;       // raw data/vsn_morphology.json
  let vsnShlokas = [];      // [{ num, text, names: [...] }]
  let dhatusList = [];
  let dhatuById = new Map();
  let dhatuByBare = new Map();
  let samasaPool = [];
  let loadingPromise = null;

  const ui = {
    tab: "read",            // "read" | "samasa" | "gaps"
    textId: "vsn",          // "vsn" | "isa"
    shlokaIdx: 0,
    selectedWordIdx: 0,
    unmasteredOnly: false,
    search: "",
    // Samāsa drill state
    samasaScore: 0,
    samasaTotal: 0,
    samasaStreak: 0,
    samasaQ: null,
    samasaAnswered: false,
    samasaChosen: null,
    showSamasaGuide: false,
  };

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function stripAnubandha(s) {
    return String(s || "")
      .trim()
      .replace(/^(डु|टु|ञि|ओ)/, "")
      .replace(/(ञ्|ङ्|ण्|क्|प्|त्|च्|ष्|इर्|ॢ|ृ|ू|ी|ु|ि|ओ|ए|आ|्)$/, "");
  }

  function speakSa(txt) {
    const clean = String(txt || "").replace(/<[^>]+>/g, "").replace(/[।॥०-९0-9]+/g, " ").trim();
    if (!clean) return;
    if (window.SastrasvamSuite?.speakSanskrit) {
      window.SastrasvamSuite.speakSanskrit(clean);
    } else if ("speechSynthesis" in window) {
      try {
        window.speechSynthesis.cancel();
        const u = new SpeechSynthesisUtterance(clean);
        u.lang = "sa-IN";
        u.rate = 0.85;
        window.speechSynthesis.speak(u);
      } catch (_) {}
    }
  }

  function classifySamasaFromDerivation(der, name) {
    const d = String(der || "");
    if (/Bahuvrīhi/i.test(d)) return "Bahuvrīhi";
    if (/Upapada/i.test(d)) return "Upapada Tatpuruṣa";
    if (/Karmadhāraya/i.test(d)) return "Karmadhāraya";
    if (/Dvandva/i.test(d)) return "Dvandva";
    if (/Avyayībhāva/i.test(d)) return "Avyayībhāva";
    if (/Tatpuruṣa/i.test(d)) return "Tatpuruṣa";
    if (/^नञ्/.test(d.trim()) && !/Bahuvrīhi/i.test(d)) return "Nañ-Tatpuruṣa";
    return "Kṛdanta / Simple";
  }

  function getDhatuStatus(dhatuId) {
    const ap = window.SastrasvamAP;
    const rec = dhatuId ? ap?.getState?.()?.decks?.dhatu?.srs?.[dhatuId] : null;
    if (!rec) return { code: "new", label: "Unstudied", cls: "rd-st-new" };
    if (ap.isCardMastered(rec)) return { code: "mastered", label: "✓ Mastered", cls: "rd-st-master" };
    if (ap.getGoodStreak(rec) === 1) return { code: "good1", label: "Good 1/2", cls: "rd-st-good1" };
    return { code: "learning", label: "Learning", cls: "rd-st-learn" };
  }

  function resolveDhatuObj(idOrRoot) {
    if (!idOrRoot) return null;
    if (dhatuById.has(idOrRoot)) return dhatuById.get(idOrRoot);
    const bare = stripAnubandha(idOrRoot);
    if (dhatuByBare.has(idOrRoot)) return dhatuByBare.get(idOrRoot);
    if (bare && dhatuByBare.has(bare)) return dhatuByBare.get(bare);
    return null;
  }

  async function ensureLoaded() {
    if (loadingPromise) return loadingPromise;
    loadingPromise = (async () => {
      try {
        const [dArr, vsnRes] = await Promise.all([
          window.SastrasvamCache
            ? window.SastrasvamCache.getDhatus()
            : fetch("/data/dhatus.json").then((r) => (r.ok ? r.json() : [])),
          fetch("/data/vsn_morphology.json").then((r) => (r.ok ? r.json() : null)).catch(() => null),
        ]);

        dhatusList = Array.isArray(dArr) ? dArr : [];
        dhatuById.clear();
        dhatuByBare.clear();
        for (const d of dhatusList) {
          dhatuById.set(d.id, d);
          if (!dhatuByBare.has(d.dhatu)) dhatuByBare.set(d.dhatu, d);
          const b = stripAnubandha(d.dhatu);
          if (b && !dhatuByBare.has(b)) dhatuByBare.set(b, d);
        }

        vsnData = vsnRes;
        vsnShlokas = [];
        samasaPool = [];

        if (vsnData && vsnData.names) {
          const byShloka = new Map();
          const allEntries = Object.values(vsnData.names).sort((a, b) => a.num - b.num);
          for (const entry of allEntries) {
            const sam = classifySamasaFromDerivation(entry.derivation, entry.name);
            const enriched = { ...entry, samasa: sam };
            if (!byShloka.has(entry.shloka)) {
              byShloka.set(entry.shloka, {
                num: entry.shloka,
                text: entry.shloka_text || "",
                names: [],
              });
            }
            byShloka.get(entry.shloka).names.push(enriched);

            if (SAMASA_GUIDE[sam]) {
              samasaPool.push({
                id: `vsn_${entry.num}`,
                word: entry.name.replace(/\s*\(\d+(?:st|nd)\)$/, ""),
                iast: entry.iast,
                samasa: sam,
                derivation: entry.derivation,
                translation: entry.translation,
                source: `Śrī Viṣṇu Sahasranāma · Śloka ${entry.shloka} (#${entry.num})`,
              });
            }
          }
          vsnShlokas = [...byShloka.values()].sort((a, b) => a.num - b.num);
        }

        // Add classical Avyayībhāva & Dvandva anchors so ALL 6+ Samāsa classes are richly represented in the Lab!
        const extraSamasas = [
          { id: "cls_1", word: "यथाशक्ति", iast: "yathāśakti", samasa: "Avyayībhāva", derivation: "यथा (Avyaya 'not transgressing') + शक्ति → शक्तिमनतिक्रम्य (Pāṇ. 2.1.7)", translation: "According to one's capacity (indeclinable adverb).", source: "Classical Vyākaraṇa · Pāṇ. 2.1.7" },
          { id: "cls_2", word: "प्रतिदिनम्", iast: "pratidinam", samasa: "Avyayībhāva", derivation: "प्रति (Avyaya 'every/vīpsā') + दिनम् → दिनं दिनं प्रति (Pāṇ. 2.1.6)", translation: "Every single day (indeclinable adverb).", source: "Classical Vyākaraṇa · Pāṇ. 2.1.6" },
          { id: "cls_3", word: "उपगङ्गम्", iast: "upagaṅgam", samasa: "Avyayībhāva", derivation: "उप (nearness) + गङ्गा → गङ्गायाः समीपम् (Pāṇ. 2.1.6 & 2.4.18)", translation: "Near the sacred river Gaṅgā (neuter indeclinable).", source: "Siddhānta Kaumudī · Avyayībhāva" },
          { id: "cls_4", word: "अनुविष्णु", iast: "anuviṣṇu", samasa: "Avyayībhāva", derivation: "अनु (following/after) + विष्णु → विष्णोः पश्चात् (Pāṇ. 2.1.6)", translation: "Following after Lord Viṣṇu.", source: "Siddhānta Kaumudī · Avyayībhāva" },
          { id: "cls_5", word: "सुखदुःखे", iast: "sukhaduḥkhe", samasa: "Dvandva", derivation: "सुखं च दुःखं च (Itaretara Dvandva, Dual · Pāṇ. 2.2.29)", translation: "Pleasure and pain (Gītā 2.38 'सुखदुःखे समे कृत्वा').", source: "Bhagavad Gītā 2.38" },
          { id: "cls_6", word: "रामलक्ष्मणौ", iast: "rāmalakṣmaṇau", samasa: "Dvandva", derivation: "रामश्च लक्ष्मणश्च (Itaretara Dvandva, Dual · Pāṇ. 2.2.29)", translation: "Śrī Rāma and Lakṣmaṇa.", source: "Vālmīki Rāmāyaṇa" },
          { id: "cls_7", word: "शीतोष्णम्", iast: "śītoṣṇam", samasa: "Dvandva", derivation: "शीतं च उष्णं च (Samāhāra Dvandva, Neut. Sg. · Pāṇ. 2.4.2)", translation: "Cold and heat together as a pair of opposites.", source: "Bhagavad Gītā 2.14" },
          { id: "cls_8", word: "मातापितरौ", iast: "mātāpitarau", samasa: "Dvandva", derivation: "माता च पिता च (Itaretara Dvandva, Pāṇ. 6.3.25 आनङ्)", translation: "Mother and father.", source: "Classical Vyākaraṇa · Pāṇ. 6.3.25" },
        ];
        samasaPool.push(...extraSamasas);
      } catch (err) {
        console.error("[SastrasvamReader] Load error:", err);
      }
    })();
    return loadingPromise;
  }

  function computeShlokaCoverage(shlokaObj, isIsa) {
    let total = 0;
    let mastered = 0;
    const list = isIsa ? shlokaObj.words : shlokaObj.names;
    for (const item of list) {
      const ids = isIsa
        ? (resolveDhatuObj(item.dhatu) ? [resolveDhatuObj(item.dhatu).id] : [])
        : (item.dhatu_ids || []);
      if (!ids.length) continue;
      total += 1;
      const allM = ids.every((id) => getDhatuStatus(id).code === "mastered");
      if (allM) mastered += 1;
    }
    const pct = total ? Math.round((mastered / total) * 100) : 100;
    return { mastered, total, pct };
  }

  function computeGlobalCoverage(isIsa) {
    const arr = isIsa ? ISAVASYA : vsnShlokas;
    let tot = 0, mast = 0;
    for (const s of arr) {
      const c = computeShlokaCoverage(s, isIsa);
      tot += c.total;
      mast += c.mastered;
    }
    return { mastered: mast, total: tot, pct: tot ? Math.round((mast / tot) * 100) : 0 };
  }

  /* -------------------- Tab 1: Guided Interlinear Śāstra Reader -------------------- */
  function buildReaderTab() {
    const isIsa = ui.textId === "isa";
    const allUnits = isIsa ? ISAVASYA : vsnShlokas;

    if (!isIsa && !vsnShlokas.length) {
      return `
        <div class="rd-empty">
          <strong>Śrī Viṣṇu Sahasranāma morphology ledger (<code>data/vsn_morphology.json</code>) not found yet.</strong><br>
          Run Batches 1–7 in <code>C:\\sastrasvam</code> or switch to <strong>Īśāvāsya Upaniṣad (18 Mantras)</strong> above to start reading immediately!
        </div>`;
    }

    const q = ui.search.trim().toLowerCase();
    const filtered = allUnits.filter((u) => {
      if (ui.unmasteredOnly) {
        const cov = computeShlokaCoverage(u, isIsa);
        if (cov.total > 0 && cov.mastered >= cov.total) return false;
      }
      if (!q) return true;
      if (String(u.num) === q) return true;
      if ((u.text || "").toLowerCase().includes(q)) return true;
      const items = isIsa ? u.words : u.names;
      return items.some((it) => {
        const blob = isIsa
          ? `${it.w} ${it.iast} ${it.der} ${it.tr} ${it.samasa}`
          : `${it.name} ${it.iast} ${it.derivation} ${it.translation} ${it.samasa} #${it.num}`;
        return blob.toLowerCase().includes(q);
      });
    });

    const gCov = computeGlobalCoverage(isIsa);

    const textBar = `
      <div class="rd-top-controls">
        <div class="rd-text-switch">
          <button type="button" class="rd-pill-btn ${!isIsa ? "active" : ""}" data-rd-text="vsn">📜 Viṣṇu Sahasranāma (107 Ślokas · 1,000 Names)</button>
          <button type="button" class="rd-pill-btn ${isIsa ? "active" : ""}" data-rd-text="isa">🔥 Īśāvāsya Upaniṣad (18 Mantras)</button>
        </div>
        <div class="rd-cov-widget" title="Percentage of root-linked words whose Dhātus you have mastered">
          <div class="rd-cov-text">Live Readability: <strong>${gCov.pct}%</strong> <span>(${gCov.mastered}/${gCov.total} root-words mastered)</span></div>
          <div class="rd-cov-track"><div class="rd-cov-fill" style="width:${gCov.pct}%"></div></div>
        </div>
      </div>
      <div class="rd-filter-bar">
        <select id="rd-jump-sel" class="avy-select" aria-label="Jump to verse">
          ${filtered.map((u, idx) => {
            const cov = computeShlokaCoverage(u, isIsa);
            const lbl = isIsa ? `Mantra ${u.num}` : `Śloka ${u.num} (#${u.names[0]?.num}–#${u.names[u.names.length - 1]?.num})`;
            return `<option value="${idx}" ${idx === ui.shlokaIdx ? "selected" : ""}>${lbl} · ${cov.pct}% known</option>`;
          }).join("")}
        </select>
        <input type="search" id="rd-search-inp" class="avy-search" value="${esc(ui.search)}" placeholder="Search name, root, Samāsa, or meaning..." />
        <label class="avy-check"><input type="checkbox" id="rd-unm-chk" ${ui.unmasteredOnly ? "checked" : ""} /> Needs study only</label>
      </div>`;

    if (!filtered.length) {
      return `${textBar}<div class="rd-empty">No matching verses for "${esc(ui.search)}". Clear your search or uncheck "Needs study only".</div>`;
    }

    if (ui.shlokaIdx >= filtered.length) ui.shlokaIdx = 0;
    const unit = filtered[ui.shlokaIdx];
    const items = isIsa ? unit.words : unit.names;
    if (ui.selectedWordIdx >= items.length) ui.selectedWordIdx = 0;
    const cur = items[ui.selectedWordIdx];
    const cov = computeShlokaCoverage(unit, isIsa);

    const chipsHtml = items.map((it, wi) => {
      const ids = isIsa
        ? (resolveDhatuObj(it.dhatu) ? [resolveDhatuObj(it.dhatu).id] : [])
        : (it.dhatu_ids || []);
      let dotCls = "rd-dot-nom";
      if (ids.length) {
        const codes = ids.map((id) => getDhatuStatus(id).code);
        if (codes.every((c) => c === "mastered")) dotCls = "rd-dot-master";
        else if (codes.some((c) => c === "good1")) dotCls = "rd-dot-good1";
        else if (codes.some((c) => c === "learning")) dotCls = "rd-dot-learn";
        else dotCls = "rd-dot-new";
      }
      const wTxt = isIsa ? it.w : it.name.replace(/\s*\(\d+(?:st|nd)\)$/, "");
      const numTag = isIsa ? "" : `<span class="rd-chip-num">#${it.num}</span>`;
      return `
        <button type="button" class="rd-word-chip ${wi === ui.selectedWordIdx ? "active" : ""}" data-rd-wi="${wi}">
          <span class="rd-dot ${dotCls}"></span>
          <span class="sa">${esc(wTxt)}</span>
          ${numTag}
        </button>`;
    }).join("");

    // Linked Dhātu cards for the selected word
    const linkedIds = isIsa
      ? (resolveDhatuObj(cur.dhatu) ? [resolveDhatuObj(cur.dhatu).id] : [])
      : (cur.dhatu_ids || []);
    const uniqueLinked = [...new Set(linkedIds)].map((id) => dhatuById.get(id)).filter(Boolean);

    const linkedHtml = uniqueLinked.length
      ? uniqueLinked.map((d) => {
          const st = getDhatuStatus(d.id);
          return `
            <div class="rd-root-card">
              <div class="rd-root-main">
                <div>
                  <span class="rd-root-sa sa">${esc(d.dhatu)}</span>
                  <span class="rd-root-meta">${d.gana}${d.pada} · ${esc(d.it_status)} · <span class="sa">${esc(d.lat_3sg)}</span></span>
                  <span class="rd-st-pill ${st.cls}">${st.label}</span>
                </div>
                <div class="rd-root-gloss"><span class="sa">${esc(d.artha_sa)}</span> — ${esc(d.artha_en)}</div>
              </div>
              <div class="rd-root-actions">
                <button type="button" class="rd-act-btn" data-rd-jump="${esc(d.id)}">Open Card →</button>
                <button type="button" class="rd-act-btn warn" data-rd-rec="${esc(d.id)}">+ 2× Recovery</button>
              </div>
            </div>`;
        }).join("")
      : `<div class="rd-root-none">Nominal / Avyaya / Bahuvrīhi stem (no separate Dhātu card linked).</div>`;

    const curWord = isIsa ? cur.w : cur.name.replace(/\s*\(\d+(?:st|nd)\)$/, "");
    const curDecl = isIsa ? cur.decl : cur.declension;
    const curDer = isIsa ? cur.der : cur.derivation;
    const curTr = isIsa ? cur.tr : cur.translation;
    const curSam = cur.samasa || "Simple";

    return `
      ${textBar}
      <div class="rd-verse-card">
        <div class="rd-verse-head">
          <div class="rd-verse-badges">
            <span class="vv-pill vv-pill-mod">${isIsa ? `ĪŚĀVĀSYA · MANTRA ${unit.num}/18` : `VIṢṆU SAHASRANĀMA · ŚLOKA ${unit.num}/107`}</span>
            <span class="vv-pill ${cov.pct === 100 ? "vv-pill-master" : "vv-pill-tag"}">${cov.mastered}/${cov.total} ROOTS MASTERED (${cov.pct}%)</span>
          </div>
          <div class="rd-verse-nav">
            <button type="button" class="rd-sm-btn" id="rd-say-verse">🔊 Listen</button>
            <button type="button" class="rd-sm-btn" id="rd-prev-v">← Prev</button>
            <button type="button" class="rd-sm-btn" id="rd-next-v">Next →</button>
          </div>
        </div>
        <div class="rd-verse-text sa">${esc(unit.text)}</div>
        ${isIsa && unit.translation ? `<div class="rd-verse-tr">${esc(unit.translation)}</div>` : ""}
        <div class="rd-legend">
          <span>Tap any word to decode:</span>
          <span><i class="rd-dot rd-dot-master"></i> Mastered</span>
          <span><i class="rd-dot rd-dot-good1"></i> Good 1/2</span>
          <span><i class="rd-dot rd-dot-learn"></i> Learning</span>
          <span><i class="rd-dot rd-dot-new"></i> Unstudied</span>
        </div>
        <div class="rd-word-strip">${chipsHtml}</div>
      </div>

      <div class="rd-decoder-card">
        <div class="rd-dec-top">
          <div class="rd-dec-word-group">
            <span class="rd-dec-word sa">${esc(curWord)}</span>
            <span class="rd-dec-iast">${esc(cur.iast)}</span>
            <button type="button" class="rd-sm-btn" id="rd-say-word">🔊</button>
          </div>
          <div class="rd-dec-tags">
            ${!isIsa ? `<span class="vv-pill vv-pill-new">Name #${cur.num}</span>` : ""}
            <span class="vv-pill vv-pill-tag">${esc(curSam)}</span>
          </div>
        </div>

        <div class="rd-dec-meaning">${esc(curTr)}</div>

        <div class="rd-dec-grid">
          <div class="rd-dec-cell">
            <div class="rd-dec-lbl">Vibhakti / Declension</div>
            <div class="rd-dec-val">${esc(curDecl)}</div>
          </div>
          <div class="rd-dec-cell">
            <div class="rd-dec-lbl">Pāṇinian Derivation (व्युत्पत्तिः)</div>
            <div class="rd-dec-val sa">${esc(curDer)}</div>
          </div>
        </div>

        <div class="rd-roots-section">
          <div class="rd-dec-lbl" style="margin-bottom:0.4rem">Linked Dhātu Cards · Study &amp; Active Recovery</div>
          ${linkedHtml}
        </div>
      </div>`;
  }

  /* -------------------- Tab 2: Samāsa & Vigraha Lab -------------------- */
  function nextSamasaQuestion() {
    if (!samasaPool.length) {
      ui.samasaQ = null;
      return;
    }
    const target = samasaPool[Math.floor(Math.random() * samasaPool.length)];
    const allTypes = Object.keys(SAMASA_GUIDE);
    const others = allTypes.filter((t) => t !== target.samasa).sort(() => Math.random() - 0.5).slice(0, 3);
    const opts = [target.samasa, ...others].sort(() => Math.random() - 0.5);
    ui.samasaQ = { target, opts };
    ui.samasaAnswered = false;
    ui.samasaChosen = null;
  }

  function buildSamasaTab() {
    if (!ui.samasaQ && samasaPool.length) nextSamasaQuestion();

    const guideHtml = ui.showSamasaGuide
      ? `<div class="rd-samasa-guide">
          ${Object.entries(SAMASA_GUIDE).map(([k, g]) => `
            <div class="rd-sg-item">
              <div class="rd-sg-head"><strong>${esc(k)}</strong> <span class="sa">(${esc(g.sa)})</span> · <em>${esc(g.sutra)}</em></div>
              <div class="rd-sg-meta">${esc(g.head)}</div>
              <div class="rd-sg-desc">${esc(g.desc)}</div>
            </div>`).join("")}
        </div>`
      : "";

    if (!ui.samasaQ) {
      return `<div class="rd-empty">Loading Samāsa pool...</div>`;
    }

    const q = ui.samasaQ;
    const t = q.target;

    let fbHtml = "";
    if (ui.samasaAnswered) {
      const ok = ui.samasaChosen === t.samasa;
      const rightInfo = SAMASA_GUIDE[t.samasa];
      const wrongInfo = SAMASA_GUIDE[ui.samasaChosen];
      const whyRight = `<strong>${esc(t.samasa)} (${esc(rightInfo.sa)})</strong> · <em>${esc(rightInfo.sutra)}</em> — ${esc(rightInfo.desc)}<br><strong>Derivation:</strong> <span class="sa">${esc(t.derivation)}</span>`;
      if (ok) {
        fbHtml = `<div class="ap-feedback ok"><strong>✓ Exact Samāsa!</strong><br>${whyRight}</div>`;
      } else {
        const whyWrong = `You chose <strong>${esc(ui.samasaChosen)} (${esc(wrongInfo?.sa || "")})</strong>, which is <em>${esc(wrongInfo?.head || "")}</em> — whereas <span class="sa">${esc(t.word)}</span> ("${esc(t.translation)}") does not match that head-word relationship.`;
        const box = window.SastrasvamExplain?.renderDiagnosticBox
          ? window.SastrasvamExplain.renderDiagnosticBox(whyWrong, whyRight)
          : `<div>${whyWrong}<br>${whyRight}</div>`;
        fbHtml = `<div class="ap-feedback bad">${box}</div>`;
      }
    }

    return `
      <div class="rd-samasa-top">
        <div class="ap-exam-meta" style="margin:0;flex:1">
          <span>Samāsa Pool: <strong>${samasaPool.length} Compounds</strong></span>
          <span>Score: <strong>${ui.samasaScore} / ${ui.samasaTotal}</strong> · Streak: <strong>${ui.samasaStreak}</strong></span>
        </div>
        <button type="button" class="rd-sm-btn" id="rd-toggle-sguide">${ui.showSamasaGuide ? "Hide 6-Samāsa Guide" : "📚 6-Samāsa Pāṇinian Guide"}</button>
      </div>
      ${guideHtml}
      <div class="ap-q-box" style="margin-top:0.75rem">
        <div class="ap-q-badge">Identify the Classical Samāsa · ${esc(t.source)}</div>
        <div class="ap-q-main sa" style="font-size:2.1rem">${esc(t.word)}</div>
        <div class="ap-q-sub">
          <span style="font-family:monospace;color:#93b4f5">${esc(t.iast)}</span>
          <button type="button" class="rd-sm-btn" id="rd-say-samasa" style="margin-left:0.45rem">🔊</button><br>
          <span style="display:inline-block;margin-top:0.35rem;color:var(--text)">${esc(t.translation)}</span>
        </div>
      </div>
      <div class="ap-opts" id="rd-samasa-opts">
        ${q.opts.map((opt) => {
          const g = SAMASA_GUIDE[opt];
          let cls = "ap-opt-btn";
          if (ui.samasaAnswered) {
            if (opt === t.samasa) cls += " correct";
            else if (opt === ui.samasaChosen) cls += " wrong";
          }
          return `<button type="button" class="${cls}" data-sam-opt="${esc(opt)}" ${ui.samasaAnswered ? "disabled" : ""}>
            <strong>${esc(opt)}</strong> <span class="sa" style="opacity:.82">(${esc(g.sa)})</span>
            <span style="display:block;font-size:0.74rem;opacity:.75;margin-top:0.12rem">${esc(g.head)}</span>
          </button>`;
        }).join("")}
      </div>
      ${fbHtml}
      <div class="ap-modal-footer" style="margin-top:0.75rem">
        ${ui.samasaAnswered ? `<button type="button" class="ap-cta-btn" id="rd-samasa-next">Next Compound →</button>` : ""}
      </div>`;
  }

  /* -------------------- Tab 3: High-Leverage Root-Gap Finder -------------------- */
  function buildGapsTab() {
    const counts = new Map();
    for (const sh of vsnShlokas) {
      for (const n of sh.names) {
        for (const id of (n.dhatu_ids || [])) {
          counts.set(id, (counts.get(id) || 0) + 1);
        }
      }
    }

    const ranked = [...counts.entries()]
      .map(([id, freq]) => ({ d: dhatuById.get(id), freq, st: getDhatuStatus(id) }))
      .filter((x) => x.d)
      .sort((a, b) => {
        // Unmastered first, then by highest frequency across the 1,000 names!
        const am = a.st.code === "mastered" ? 1 : 0;
        const bm = b.st.code === "mastered" ? 1 : 0;
        if (am !== bm) return am - bm;
        return b.freq - a.freq;
      });

    const unmastered = ranked.filter((x) => x.st.code !== "mastered");
    const top25 = unmastered.slice(0, 30);
    const unlockCount = top25.reduce((acc, x) => acc + x.freq, 0);

    if (!ranked.length) {
      return `<div class="rd-empty">Run VSN Batches 1–7 so <code>data/vsn_morphology.json</code> is populated, and your highest-leverage unmastered roots will appear here automatically.</div>`;
    }

    return `
      <div class="rd-gaps-banner">
        <div>
          <strong>High-Leverage Root Gap Finder</strong><br>
          <span style="font-size:0.82rem;color:var(--muted)">
            You have <strong>${unmastered.length}</strong> unmastered roots out of <strong>${ranked.length}</strong> Dhātus used across the 1,000 names.
            Mastering the top <strong>${top25.length}</strong> roots below immediately unlocks <strong>${unlockCount}</strong> name occurrences!
          </span>
        </div>
      </div>
      <div class="rd-gaps-list">
        ${top25.map((item, idx) => `
          <div class="rd-root-card">
            <div class="rd-root-main">
              <div>
                <span class="rd-rank">#${idx + 1}</span>
                <span class="rd-root-sa sa">${esc(item.d.dhatu)}</span>
                <span class="rd-root-meta">${item.d.gana}${item.d.pada} · <span class="sa">${esc(item.d.lat_3sg)}</span></span>
                <span class="vv-pill vv-pill-mod">${item.freq}× in VSN</span>
                <span class="rd-st-pill ${item.st.cls}">${item.st.label}</span>
              </div>
              <div class="rd-root-gloss"><span class="sa">${esc(item.d.artha_sa)}</span> — ${esc(item.d.artha_en)}</div>
            </div>
            <div class="rd-root-actions">
              <button type="button" class="rd-act-btn" data-rd-jump="${esc(item.d.id)}">Open Card →</button>
              <button type="button" class="rd-act-btn warn" data-rd-rec="${esc(item.d.id)}">+ 2× Recovery</button>
            </div>
          </div>`).join("")}
      </div>`;
  }

  /* -------------------- Master Renderer & Event Wiring -------------------- */
  function isReaderRoute() {
    const p = (window.location.pathname || "/").replace(/\/+$/, "") || "/";
    return p === "/reader";
  }

  async function renderReaderIfActive() {
    if (!isReaderRoute()) return false;
    const ph = document.getElementById("section-placeholder");
    if (!ph) return false;
    ph.classList.remove("hidden");

    await ensureLoaded();

    const bodyHtml =
      ui.tab === "read" ? buildReaderTab() :
      ui.tab === "samasa" ? buildSamasaTab() :
      buildGapsTab();

    ph.innerHTML = `
      <div class="rd-shell">
        <div class="rd-header">
          <div>
            <h2 class="rd-title">Śāstra Reader &amp; Samāsa Lab <span class="sa">(शास्त्रपाठः · समासः)</span></h2>
            <p class="rd-sub">Read real verses word-by-word, decode every Pāṇinian root &amp; compound, and push unknown roots straight into 2× Recovery.</p>
          </div>
          <div class="ap-tabs" style="margin:0">
            <button type="button" class="ap-tab-btn ${ui.tab === "read" ? "active" : ""}" data-rd-tab="read">📖 Guided Reader</button>
            <button type="button" class="ap-tab-btn ${ui.tab === "samasa" ? "active" : ""}" data-rd-tab="samasa">🧩 Samāsa Lab</button>
            <button type="button" class="ap-tab-btn ${ui.tab === "gaps" ? "active" : ""}" data-rd-tab="gaps">🎯 Root-Gap Finder</button>
          </div>
        </div>
        <div class="rd-body">${bodyHtml}</div>
      </div>`;

    wireEvents(ph);
    return true;
  }

  function wireEvents(ph) {
    ph.querySelectorAll("[data-rd-tab]").forEach((btn) => {
      btn.onclick = () => {
        ui.tab = btn.dataset.rdTab;
        renderReaderIfActive();
      };
    });

    ph.querySelectorAll("[data-rd-text]").forEach((btn) => {
      btn.onclick = () => {
        ui.textId = btn.dataset.rdText;
        ui.shlokaIdx = 0;
        ui.selectedWordIdx = 0;
        ui.search = "";
        renderReaderIfActive();
      };
    });

    const jumpSel = ph.querySelector("#rd-jump-sel");
    if (jumpSel) {
      jumpSel.onchange = () => {
        ui.shlokaIdx = Number(jumpSel.value) || 0;
        ui.selectedWordIdx = 0;
        renderReaderIfActive();
      };
    }

    const sInp = ph.querySelector("#rd-search-inp");
    if (sInp) {
      sInp.oninput = () => {
        const pos = sInp.selectionStart;
        ui.search = sInp.value;
        ui.shlokaIdx = 0;
        ui.selectedWordIdx = 0;
        renderReaderIfActive().then(() => {
          const ni = document.getElementById("rd-search-inp");
          if (ni) { ni.focus(); try { ni.setSelectionRange(pos, pos); } catch (_) {} }
        });
      };
    }

    const unmChk = ph.querySelector("#rd-unm-chk");
    if (unmChk) {
      unmChk.onchange = () => {
        ui.unmasteredOnly = !!unmChk.checked;
        ui.shlokaIdx = 0;
        ui.selectedWordIdx = 0;
        renderReaderIfActive();
      };
    }

    ph.querySelectorAll("[data-rd-wi]").forEach((chip) => {
      chip.onclick = () => {
        ui.selectedWordIdx = Number(chip.dataset.rdWi) || 0;
        renderReaderIfActive();
      };
    });

    const prevV = ph.querySelector("#rd-prev-v");
    const nextV = ph.querySelector("#rd-next-v");
    const totalOpts = ph.querySelectorAll("#rd-jump-sel option").length || 1;
    if (prevV) {
      prevV.onclick = () => {
        ui.shlokaIdx = (ui.shlokaIdx - 1 + totalOpts) % totalOpts;
        ui.selectedWordIdx = 0;
        renderReaderIfActive();
      };
    }
    if (nextV) {
      nextV.onclick = () => {
        ui.shlokaIdx = (ui.shlokaIdx + 1) % totalOpts;
        ui.selectedWordIdx = 0;
        renderReaderIfActive();
      };
    }

    const sayV = ph.querySelector("#rd-say-verse");
    if (sayV) {
      sayV.onclick = () => speakSa(ph.querySelector(".rd-verse-text")?.textContent || "");
    }
    const sayW = ph.querySelector("#rd-say-word");
    if (sayW) {
      sayW.onclick = () => speakSa(ph.querySelector(".rd-dec-word")?.textContent || "");
    }

    // Jump directly to Dhātu flashcard!
    ph.querySelectorAll("[data-rd-jump]").forEach((btn) => {
      btn.onclick = () => {
        const id = btn.dataset.rdJump;
        if (typeof window.SastrasvamJumpToDhatu === "function") {
          window.SastrasvamJumpToDhatu(id);
        } else {
          document.querySelector('.nav-tab[data-section="dhatu"]')?.click();
        }
      };
    });

    // Send root straight into Mandatory 2× Recovery!
    ph.querySelectorAll("[data-rd-rec]").forEach((btn) => {
      btn.onclick = () => {
        const id = btn.dataset.rdRec;
        const d = dhatuById.get(id);
        if (window.SastrasvamAP?.enqueueToRecovery) {
          window.SastrasvamAP.enqueueToRecovery("dhatu", id, "reader_gap");
          btn.textContent = "✓ In 2× Recovery";
          btn.disabled = true;
          if (window.SastrasvamToast) {
            window.SastrasvamToast(`Queued ${d?.dhatu || id} into Mandatory 2× Recovery!`, "ok");
          }
        }
      };
    });

    // Samāsa Lab controls
    const togSG = ph.querySelector("#rd-toggle-sguide");
    if (togSG) {
      togSG.onclick = () => {
        ui.showSamasaGuide = !ui.showSamasaGuide;
        renderReaderIfActive();
      };
    }
    const saySam = ph.querySelector("#rd-say-samasa");
    if (saySam) {
      saySam.onclick = () => speakSa(ui.samasaQ?.target?.word || "");
    }
    ph.querySelectorAll("[data-sam-opt]").forEach((btn) => {
      btn.onclick = () => {
        if (ui.samasaAnswered || !ui.samasaQ) return;
        ui.samasaAnswered = true;
        ui.samasaChosen = btn.dataset.samOpt;
        ui.samasaTotal += 1;
        if (ui.samasaChosen === ui.samasaQ.target.samasa) {
          ui.samasaScore += 1;
          ui.samasaStreak += 1;
        } else {
          ui.samasaStreak = 0;
        }
        renderReaderIfActive();
      };
    });
    const nextSam = ph.querySelector("#rd-samasa-next");
    if (nextSam) {
      nextSam.onclick = () => {
        nextSamasaQuestion();
        renderReaderIfActive();
      };
    }
  }

  function bindNavHooks() {
    document.querySelectorAll(".nav-tab").forEach((tab) => {
      tab.addEventListener("click", () => setTimeout(renderReaderIfActive, 55));
    });
    window.addEventListener("popstate", () => setTimeout(renderReaderIfActive, 55));
    document.addEventListener("keydown", (e) => {
      if (!isReaderRoute() || ui.tab !== "read") return;
      if (document.activeElement && ["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName)) return;
      if (e.code === "ArrowRight") {
        const b = document.getElementById("rd-next-v");
        if (b) { e.preventDefault(); b.click(); }
      } else if (e.code === "ArrowLeft") {
        const b = document.getElementById("rd-prev-v");
        if (b) { e.preventDefault(); b.click(); }
      }
    });
  }

  function init() {
    bindNavHooks();
    renderReaderIfActive();
    setTimeout(renderReaderIfActive, 220);
  }

  window.SastrasvamReader = {
    renderReaderIfActive,
    openTab: (t) => { ui.tab = t; renderReaderIfActive(); },
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();"""
READER_CSS = r"""/* ==================== Phase 1: Guided Śāstra Reader & Samāsa Lab (/reader) ==================== */
.rd-shell {
  width: 100%;
  text-align: left;
  display: flex;
  flex-direction: column;
  gap: 0.9rem;
}
.rd-header {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.75rem;
  padding-bottom: 0.7rem;
  border-bottom: 1px solid rgba(148, 163, 184, 0.18);
}
.rd-title {
  margin: 0 0 0.25rem;
  font-size: 1.35rem;
  color: var(--accent, #f6d38b);
}
html[data-theme="light"] .rd-title { color: #9a5b0c; }
.rd-sub {
  margin: 0;
  font-size: 0.84rem;
  color: var(--vv-muted, #94a3b8);
}

.rd-top-controls {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.75rem;
  margin-bottom: 0.7rem;
}
.rd-text-switch {
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
}
.rd-pill-btn {
  padding: 0.42rem 0.88rem;
  border-radius: 999px;
  border: 1px solid rgba(148, 163, 184, 0.28);
  background: rgba(255, 255, 255, 0.03);
  color: var(--text, #e2e8f0);
  font-size: 0.8rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.16s ease;
}
.rd-pill-btn.active {
  background: rgba(224, 169, 82, 0.18);
  border-color: rgba(224, 169, 82, 0.65);
  color: var(--accent, #f6d38b);
}
html[data-theme="light"] .rd-pill-btn { background: #fff; color: #1c1917; }
html[data-theme="light"] .rd-pill-btn.active { background: #fef7e6; color: #92400e; }

.rd-cov-widget {
  min-width: 220px;
  flex: 0 1 290px;
}
.rd-cov-text {
  font-size: 0.76rem;
  color: var(--vv-muted, #94a3b8);
  margin-bottom: 0.28rem;
}
.rd-cov-text strong { color: #6ee7b7; }
html[data-theme="light"] .rd-cov-text strong { color: #047857; }
.rd-cov-track {
  height: 7px;
  border-radius: 999px;
  background: rgba(148, 163, 184, 0.18);
  overflow: hidden;
}
.rd-cov-fill {
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, #e0a952, #34d399);
  transition: width 0.3s ease;
}

.rd-filter-bar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.55rem;
  margin-bottom: 0.85rem;
}
.rd-filter-bar .avy-search {
  flex: 1 1 220px;
  min-width: 180px;
}

.rd-verse-card,
.rd-decoder-card {
  background: var(--vv-card-bg, linear-gradient(180deg, #101726 0%, #0c1220 100%));
  border: 1px solid var(--vv-card-border, rgba(148, 163, 184, 0.2));
  border-radius: 18px;
  padding: 1.1rem 1.3rem;
  box-shadow: 0 14px 36px rgba(0, 0, 0, 0.24);
}
.rd-verse-card { margin-bottom: 0.85rem; }

.rd-verse-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-bottom: 0.75rem;
}
.rd-verse-badges {
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem;
}
.rd-verse-nav {
  display: flex;
  gap: 0.4rem;
}
.rd-sm-btn {
  padding: 0.34rem 0.72rem;
  border-radius: 9px;
  border: 1px solid rgba(148, 163, 184, 0.28);
  background: rgba(255, 255, 255, 0.04);
  color: var(--text, #e2e8f0);
  font-size: 0.78rem;
  font-weight: 600;
  cursor: pointer;
  transition: border-color 0.15s, background 0.15s;
}
.rd-sm-btn:hover {
  border-color: rgba(224, 169, 82, 0.55);
  background: rgba(224, 169, 82, 0.12);
}
html[data-theme="light"] .rd-sm-btn { background: #fff; color: #1c1917; }

.rd-verse-text {
  font-size: clamp(1.18rem, 2.2vw, 1.44rem);
  line-height: 1.72;
  color: var(--text, #f8fafc);
  font-weight: 600;
  padding: 0.55rem 0.85rem;
  border-radius: 12px;
  background: rgba(224, 169, 82, 0.06);
  border-left: 3px solid var(--accent, #e0a952);
  margin-bottom: 0.65rem;
}
.rd-verse-tr {
  font-size: 0.88rem;
  line-height: 1.55;
  color: var(--vv-muted, #cbd5e1);
  font-style: italic;
  margin-bottom: 0.65rem;
}

.rd-legend {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.7rem;
  font-size: 0.74rem;
  color: var(--vv-muted, #94a3b8);
  margin-bottom: 0.5rem;
}
.rd-dot {
  display: inline-block;
  width: 8px;
  height: 8px;
  border-radius: 999px;
  flex: 0 0 auto;
}
.rd-dot-master { background: #34d399; }
.rd-dot-good1 { background: #818cf8; }
.rd-dot-learn { background: #fbbf24; }
.rd-dot-new { background: #64748b; }
.rd-dot-nom { background: rgba(148, 163, 184, 0.38); }

.rd-word-strip {
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
}
.rd-word-chip {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.42rem 0.75rem;
  border-radius: 10px;
  border: 1px solid rgba(148, 163, 184, 0.24);
  background: rgba(255, 255, 255, 0.03);
  color: var(--text, #e2e8f0);
  font-size: 0.94rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.15s ease;
}
.rd-word-chip:hover {
  border-color: rgba(224, 169, 82, 0.52);
  transform: translateY(-1px);
}
.rd-word-chip.active {
  background: rgba(224, 169, 82, 0.18);
  border-color: rgba(224, 169, 82, 0.78);
  color: #fde68a;
  box-shadow: 0 4px 14px rgba(224, 169, 82, 0.16);
}
html[data-theme="light"] .rd-word-chip { background: #fff; color: #1c1917; }
html[data-theme="light"] .rd-word-chip.active { background: #fef3c7; color: #78350f; }
.rd-chip-num {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.68rem;
  opacity: 0.65;
}

/* Decoder Panel */
.rd-dec-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.5rem;
  padding-bottom: 0.6rem;
  border-bottom: 1px solid rgba(148, 163, 184, 0.16);
  margin-bottom: 0.7rem;
}
.rd-dec-word-group {
  display: flex;
  align-items: baseline;
  flex-wrap: wrap;
  gap: 0.55rem;
}
.rd-dec-word {
  font-size: 1.65rem;
  font-weight: 700;
  color: var(--accent, #f6d38b);
}
html[data-theme="light"] .rd-dec-word { color: #9a5b0c; }
.rd-dec-iast {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.95rem;
  color: #93b4f5;
}
html[data-theme="light"] .rd-dec-iast { color: #2563eb; }
.rd-dec-tags {
  display: flex;
  gap: 0.4rem;
  flex-wrap: wrap;
}
.rd-dec-meaning {
  font-size: 1.02rem;
  line-height: 1.52;
  color: var(--text, #f8fafc);
  font-weight: 500;
  margin-bottom: 0.8rem;
}
.rd-dec-grid {
  display: grid;
  grid-template-columns: minmax(180px, 0.85fr) minmax(240px, 1.5fr);
  gap: 0.65rem;
  margin-bottom: 0.85rem;
}
.rd-dec-cell {
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid rgba(148, 163, 184, 0.16);
  border-radius: 11px;
  padding: 0.62rem 0.78rem;
}
html[data-theme="light"] .rd-dec-cell { background: #fff; }
.rd-dec-lbl {
  font-size: 0.7rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--vv-muted, #94a3b8);
  margin-bottom: 0.25rem;
}
.rd-dec-val {
  font-size: 0.88rem;
  line-height: 1.5;
  color: var(--text, #e2e8f0);
}

/* Linked Dhātu Cards + Root-Gap Cards */
.rd-root-card {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.65rem;
  padding: 0.68rem 0.85rem;
  border-radius: 12px;
  border: 1px solid rgba(224, 169, 82, 0.25);
  background: rgba(15, 23, 42, 0.5);
  margin-bottom: 0.5rem;
}
html[data-theme="light"] .rd-root-card { background: #fffdf7; }
.rd-root-main { flex: 1 1 260px; }
.rd-rank {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.76rem;
  font-weight: 700;
  color: var(--vv-muted, #94a3b8);
  margin-right: 0.4rem;
}
.rd-root-sa {
  font-size: 1.18rem;
  font-weight: 700;
  color: var(--accent, #f6d38b);
  margin-right: 0.45rem;
}
html[data-theme="light"] .rd-root-sa { color: #9a5b0c; }
.rd-root-meta {
  font-size: 0.8rem;
  color: var(--vv-muted, #94a3b8);
  margin-right: 0.45rem;
}
.rd-root-gloss {
  font-size: 0.84rem;
  color: var(--text, #e2e8f0);
  margin-top: 0.22rem;
}
.rd-root-actions {
  display: flex;
  gap: 0.42rem;
  flex-wrap: wrap;
}
.rd-act-btn {
  padding: 0.38rem 0.78rem;
  border-radius: 9px;
  border: 1px solid rgba(129, 140, 248, 0.45);
  background: rgba(55, 48, 163, 0.22);
  color: #c7d2fe;
  font-size: 0.76rem;
  font-weight: 700;
  cursor: pointer;
}
.rd-act-btn.warn {
  border-color: rgba(244, 63, 94, 0.48);
  background: rgba(159, 18, 57, 0.2);
  color: #fda4af;
}
.rd-act-btn:disabled {
  opacity: 0.65;
  cursor: default;
}
html[data-theme="light"] .rd-act-btn { background: #eef2ff; color: #3730a3; }
html[data-theme="light"] .rd-act-btn.warn { background: #fff1f2; color: #be123c; }

.rd-st-pill {
  display: inline-block;
  padding: 0.1rem 0.48rem;
  border-radius: 999px;
  font-size: 0.68rem;
  font-weight: 700;
}
.rd-st-master { background: rgba(16, 185, 129, 0.18); color: #6ee7b7; }
.rd-st-good1 { background: rgba(99, 102, 241, 0.2); color: #a5b4fc; }
.rd-st-learn { background: rgba(245, 158, 11, 0.18); color: #fcd34d; }
.rd-st-new { background: rgba(148, 163, 184, 0.15); color: #94a3b8; }
html[data-theme="light"] .rd-st-master { color: #047857; }
html[data-theme="light"] .rd-st-good1 { color: #3730a3; }
html[data-theme="light"] .rd-st-learn { color: #b45309; }

.rd-root-none,
.rd-empty {
  padding: 1rem;
  border-radius: 12px;
  background: rgba(148, 163, 184, 0.08);
  color: var(--vv-muted, #94a3b8);
  font-size: 0.85rem;
}

/* Samāsa Lab */
.rd-samasa-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.6rem;
}
.rd-samasa-guide {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 0.6rem;
  margin-top: 0.7rem;
}
.rd-sg-item {
  padding: 0.68rem 0.82rem;
  border-radius: 12px;
  border: 1px solid rgba(224, 169, 82, 0.26);
  background: rgba(15, 23, 42, 0.55);
  font-size: 0.8rem;
  line-height: 1.48;
}
html[data-theme="light"] .rd-sg-item { background: #fff; }
.rd-sg-head { color: var(--accent, #f6d38b); margin-bottom: 0.2rem; }
html[data-theme="light"] .rd-sg-head { color: #9a5b0c; }
.rd-sg-meta { font-size: 0.74rem; color: #93b4f5; margin-bottom: 0.24rem; font-weight: 600; }
.rd-sg-desc { color: var(--vv-muted, #cbd5e1); }

.rd-gaps-banner {
  padding: 0.8rem 1rem;
  border-radius: 13px;
  background: rgba(224, 169, 82, 0.1);
  border: 1px solid rgba(224, 169, 82, 0.32);
  margin-bottom: 0.8rem;
}

@media (max-width: 768px) {
  .rd-dec-grid { grid-template-columns: 1fr; }
  .rd-verse-card, .rd-decoder-card { padding: 0.85rem 0.9rem; border-radius: 14px; }
  .rd-verse-text { font-size: 1.08rem; }
  .rd-word-chip { padding: 0.36rem 0.62rem; font-size: 0.86rem; }
  .rd-root-actions { width: 100%; }
  .rd-root-actions .rd-act-btn { flex: 1; text-align: center; }
}"""


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "app.js").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\install_phase1_reader_samasa.py")


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = read_norm(p)

    # 1. Add Reader nav tab cleanly after Avyayas
    tab_html = '<button type="button" class="nav-tab" data-section="reader">Reader</button>'
    if 'data-section="reader"' not in html:
        target = '<button type="button" class="nav-tab" data-section="avyaya">Avyayas</button>'
        if target in html:
            html = html.replace(target, f"{target}\n      {tab_html}", 1)
        else:
            html = html.replace("</nav>", f"      {tab_html}\n    </nav>", 1)

    # 2. Wire /sastrasvam_reader.js script
    sc = '<script src="/sastrasvam_reader.js"></script>'
    if sc not in html:
        if '<script src="/sastrasvam_card_dialog.js"></script>' in html:
            html = html.replace(
                '<script src="/sastrasvam_card_dialog.js"></script>',
                f'<script src="/sastrasvam_card_dialog.js"></script>\n  {sc}',
                1,
            )
        else:
            html = html.replace("</body>", f"  {sc}\n</body>", 1)

    p.write_text(html, encoding="utf-8")
    print("index.html: added Reader nav tab & wired /sastrasvam_reader.js")


def patch_app_js(root: Path) -> None:
    p = root / "app.js"
    js = read_norm(p)

    # 1. Register `reader` in SECTION_INFO
    if "reader:" not in js and "avyaya:" in js:
        js = re.sub(
            r'(avyaya:\s*\{[^\n]+\},?)',
            r'\1\n  reader: { title: "Śāstra Reader & Samāsa Lab (शास्त्रपाठः)", desc: "Interactive word-by-word verse decoder, Samāsa Lab & Root-Gap Finder." },',
            js,
            count=1,
        )

    # 2. Trigger SastrasvamReader when switching to reader section
    if "window.SastrasvamReader?.renderReaderIfActive?.();" not in js:
        if "window.SastrasvamGrammarDecks?.renderActiveModule?.();" in js:
            js = js.replace(
                "window.SastrasvamGrammarDecks?.renderActiveModule?.();",
                "window.SastrasvamGrammarDecks?.renderActiveModule?.();\n  if (sec === \"reader\") window.SastrasvamReader?.renderReaderIfActive?.();",
                1,
            )

    # 3. Expose SastrasvamJumpToDhatu(cardId) so clicking "Open Card →" in Reader lands directly on that exact Dhātu!
    if "window.SastrasvamJumpToDhatu" not in js:
        jump_fn = """
window.SastrasvamJumpToDhatu = function (cardId) {
  if (!cardId || !allDhatus.length) return;
  const tab = document.querySelector('.nav-tab[data-section="dhatu"]');
  if (tab) tab.click();
  // Ensure flashcard mode is active
  const fcBtn = document.querySelector('.mode-btn[data-mode="flashcard"]');
  if (fcBtn) fcBtn.click();
  // Reset filters if card is filtered out
  let idx = filteredDhatus.findIndex((d) => d.id === cardId);
  if (idx === -1) {
    ["filter-batch", "filter-gana", "filter-pada"].forEach((fid) => {
      const s = el(fid);
      if (s) s.value = "all";
    });
    if (el("toggle-quoted")) el("toggle-quoted").checked = false;
    applyFilters();
    idx = filteredDhatus.findIndex((d) => d.id === cardId);
  }
  if (idx >= 0) {
    currentIndex = idx;
    isFlipped = false;
    renderFlashcard();
    window.SastrasvamAP?.renderInlineGradeBar?.("dhatu");
    window.SastrasvamVV?.syncAllDecorations?.();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }
};
"""
        js = js.rstrip() + "\n" + jump_fn

    p.write_text(js, encoding="utf-8")
    print("app.js: registered /reader route & exposed window.SastrasvamJumpToDhatu()")


def patch_anti_procrastination_js(root: Path) -> None:
    p = root / "anti_procrastination.js"
    if not p.exists():
        return
    js = read_norm(p)

    # Expose enqueueToRecovery(deck, cardId, reason) on window.SastrasvamAP
    if "enqueueToRecovery:" not in js:
        anchor = "    renderInlineGradeBar,"
        replacement = """    renderInlineGradeBar,
    enqueueToRecovery: (deck, cardId, reason = "reader_gap") => {
      if (!state.decks[deck] || !cardId) return false;
      enqueueRecovery(deck, cardId, reason);
      saveState();
      renderHud();
      renderLockOverlays();
      return true;
    },"""
        if anchor in js:
            js = js.replace(anchor, replacement, 1)
        elif "    renderLockOverlays," in js:
            js = js.replace("    renderLockOverlays,", "    renderLockOverlays,\n" + replacement.split("\n", 1)[1], 1)
        p.write_text(js, encoding="utf-8")
        print("anti_procrastination.js: exposed window.SastrasvamAP.enqueueToRecovery() for Reader integration")
    else:
        print("anti_procrastination.js: enqueueToRecovery already exposed")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    if not p.exists():
        return
    css = read_norm(p)
    marker = "/* ==================== Phase 1: Guided Śāstra Reader & Samāsa Lab (/reader) ==================== */"
    if marker in css:
        css = css[: css.index(marker)].rstrip() + "\n\n" + READER_CSS.strip() + "\n"
    else:
        css = css.rstrip() + "\n\n" + READER_CSS.strip() + "\n"
    p.write_text(css, encoding="utf-8")
    print("styles.css: installed Guided Śāstra Reader & Samāsa Lab styling")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    for asset in ['"/sastrasvam_reader.js"', '"/data/vsn_morphology.json"']:
        if asset not in sw:
            if '"/sastrasvam_card_dialog.js"' in sw:
                sw = sw.replace('"/sastrasvam_card_dialog.js"', f'"/sastrasvam_card_dialog.js",\n  {asset}', 1)
            elif '"/sastrasvam_peak.js"' in sw:
                sw = sw.replace('"/sastrasvam_peak.js"', f'"/sastrasvam_peak.js",\n  {asset}', 1)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 59)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        print(f"sw.js: precached /sastrasvam_reader.js & /data/vsn_morphology.json (cache sastrasvam-v{next_v})")
    p.write_text(sw, encoding="utf-8")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")

    r_js = root / "sastrasvam_reader.js"
    r_js.write_text(READER_JS.strip() + "\n", encoding="utf-8")
    print(f"sastrasvam_reader.js: wrote {r_js.stat().st_size:,} bytes")

    patch_index_html(root)
    patch_app_js(root)
    patch_anti_procrastination_js(root)
    patch_styles_css(root)
    patch_sw_js(root)

    print("\n=== PHASE 1 COMPLETE: GUIDED ŚĀSTRA READER & SAMĀSA LAB (/reader) ===")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "Phase 1: Add Guided Sastra Reader (107 VSN slokas + 18 Isavasya mantras), Samasa Lab & Root-Gap Finder (/reader)"')
    print("  git push")


if __name__ == "__main__":
    main()
