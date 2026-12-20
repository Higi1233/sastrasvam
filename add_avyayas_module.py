#!/usr/bin/env python3
"""
Śāstrasvam — Avyayas Card Category Installer (/avyaya)
======================================================
Adds the complete Avyayas card category (358 Pāṇinian-reconciled bilingual
indeclinables from Avyaya-śabda-saṅgrahaḥ, 6 semantic subcategories,
51 enriched with bilingual Prasthānatrayī/Itihāsa/Purāṇa citations,
Flashcards + MCQ Drill + Browse All, and /avyaya SPA routing).

Safe & idempotent — can be re-run without duplicating code.

Usage (inside C:\sastrasvam):
  py .\add_avyayas_module.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

AVYAYAS_DATA = json.loads(r"""[
  {
    "id": "avy_001",
    "num": 1,
    "avyaya": "अ",
    "iast": "a",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "अभावभेद-अप्राधान्य-ईषत्सादृश्यविरोधार्थेषु",
    "artha_sa_iast": "abhāva-bheda-aprādhānya-īṣat- sādṛśya-virodhārtheṣu",
    "artha_en": "(i) absence, e.g. ananta ('endless'); (ii) difference, e.g. asat ('not good'); (iii) inferiority, e.g. ayajña ('poor sacrifice'); (iv) diminutiveness, e.g. anudara ('slender'); (v) similarity, e.g. abrāhmaṇa ('resembling a brāhmaṇa'); (vi) oppositeness, e.g. asita ('black')",
    "panini_note": "Pāṇinian paryudāsa form of नञ् (nañ) used in samāsa (Pāṇini 2.2.6, 6.3.73: becomes अ before consonants, अन् before vowels).",
    "examples": []
  },
  {
    "id": "avy_002",
    "num": 2,
    "avyaya": "अकस्मात्",
    "iast": "akasmāt",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "अकारणात्, हठात्",
    "artha_sa_iast": "akāraṇāt, haṭhāt",
    "artha_en": "accidentally, causelessly; suddenly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_003",
    "num": 3,
    "avyaya": "अग्रतः",
    "iast": "agratas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "प्रथमे, सम्मुखे",
    "artha_sa_iast": "prathame, sammukhe",
    "artha_en": "first, in front of",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_004",
    "num": 4,
    "avyaya": "अघोः",
    "iast": "aghos",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने",
    "artha_sa_iast": "sambodhane",
    "artha_en": "O sinful one",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_005",
    "num": 5,
    "avyaya": "अङ्ग",
    "iast": "aṅga",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने",
    "artha_sa_iast": "sambodhane",
    "artha_en": "O dear one",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_006",
    "num": 6,
    "avyaya": "अचिरात्",
    "iast": "acirāt",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "शीघ्रम्",
    "artha_sa_iast": "śīghram",
    "artha_en": "quickly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_007",
    "num": 7,
    "avyaya": "अञ्जसा",
    "iast": "añjasā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "शीघ्रम्, सत्यम्",
    "artha_sa_iast": "śīghram, satyam",
    "artha_en": "quickly; truly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_008",
    "num": 8,
    "avyaya": "अट्टट्ट",
    "iast": "aṭṭaṭṭa",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "उच्चशब्दे",
    "artha_sa_iast": "ucca-śabde",
    "artha_en": "loudly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_009",
    "num": 9,
    "avyaya": "अतः",
    "iast": "atas",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "अत एव",
    "artha_sa_iast": "ata eva",
    "artha_en": "therefore",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "अथ<u>ातो</u> ब्रह्मजिज्ञासा।",
        "source": "Brahma Sūtra (ब्रह्मसूत्रम्) · 1.1.1 (१.१.१)",
        "translation": "Now, therefore (ataḥ — for this reason), begins the inquiry into Brahman."
      },
      {
        "quote_html": "निवसिष्यसि मय्येव <u>अत</u> ऊर्ध्वं न संशयः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 12.8 (श्रीमद्भगवद्गीता १२.८)",
        "translation": "Hereafter (ata ūrdhvam — after this) you shall surely dwell in Me alone; of this there is no doubt."
      }
    ]
  },
  {
    "id": "avy_010",
    "num": 10,
    "avyaya": "अति",
    "iast": "ati",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "अधिकम्",
    "artha_sa_iast": "adhikam",
    "artha_en": "very, beyond",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_011",
    "num": 11,
    "avyaya": "अतीव",
    "iast": "atīva",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "अतिशयम्, अधिकम्",
    "artha_sa_iast": "atiśayam, adhikam",
    "artha_en": "extremely; beyond",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_012",
    "num": 12,
    "avyaya": "अत्र",
    "iast": "atra",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "अस्मिन्",
    "artha_sa_iast": "asmin",
    "artha_en": "in this, here",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>अत्र</u> शूरा महेष्वासा भीमार्जुनसमा युधि।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 1.4 (श्रीमद्भगवद्गीता १.४)",
        "translation": "Here (atra) are mighty archers equal in battle to Bhīma and Arjuna."
      },
      {
        "quote_html": "नास्त्य<u>त्र</u> संशयः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 8.5 (श्रीमद्भगवद्गीता ८.५)",
        "translation": "Regarding this (atra — herein), there is no doubt whatsoever."
      }
    ]
  },
  {
    "id": "avy_013",
    "num": 13,
    "avyaya": "अथ",
    "iast": "atha",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "मङ्गलानन्तरारम्भप्रश्नकार्त्स्न्यार्थेषु",
    "artha_sa_iast": "maṅgalānantarārambha-praśna- kārtsnyārtheṣu",
    "artha_en": "(i) auspiciousness, e.g atha yogānuśāsanam (ii) contiguousness, e.g imaṁ dīkṣaya, atha enaṁ pāṭhaya (“initiate this person. (then) Teach him”) (iii) beginning, e.g atha śabdānuśāsanam (“now begins the treatise on grammar”) (iv) questioning, e.g atha śaknoṣi bhoktum (“are you able to eat?”), but usually with another interrogative: athātra- bhavatī katham ittham-bhūtā (“why is Her Honour like this?”) (v) entirety, e.g atha dharmaṁ vyākhyāsyāmaḥ (“we shall explain dharma in its entirety”)",
    "panini_note": "Pāṇinian & Bhāṣya standard opening: अथ शब्दानुशासनम् / अथ योगानुशासनम् (marks auspicious beginning and continuity).",
    "examples": [
      {
        "quote_html": "<u>अथ</u>ातो ब्रह्मजिज्ञासा।",
        "source": "Brahma Sūtra (ब्रह्मसूत्रम्) · 1.1.1 (१.१.१)",
        "translation": "Now, therefore (atha — auspicious beginning after spiritual qualification), begins the inquiry into Brahman."
      },
      {
        "quote_html": "<u>अथ</u> शब्दानुशासनम्।",
        "source": "Śāstra / Vyākaraṇa (शास्त्रव्याकरणम्) · Patañjali Mahābhāṣya 1.1.1 (पतञ्जलिमहाभाष्यम् १.१.१)",
        "translation": "Now begins (atha) the systematic instruction of Sanskrit grammar (Vyākaraṇa)."
      }
    ]
  },
  {
    "id": "avy_014",
    "num": 14,
    "avyaya": "अथ किम्",
    "iast": "atha kim",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "स्वीकारे",
    "artha_sa_iast": "svī-kāre",
    "artha_en": "yes",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_015",
    "num": 15,
    "avyaya": "अथो",
    "iast": "atho",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "मङ्गलानन्तरारम्भप्रश्नकार्त्स्न्यार्थेषु",
    "artha_sa_iast": "maṅgalānantarārambha-praśna- kārtsnyārtheṣu",
    "artha_en": "same as atha",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_016",
    "num": 16,
    "avyaya": "अद्धा",
    "iast": "addhā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "सत्यम्, यथार्थम्",
    "artha_sa_iast": "satyam, yathārtham",
    "artha_en": "truly; properly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_017",
    "num": 17,
    "avyaya": "अद्य",
    "iast": "adya",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "अद्य, इदानीम्",
    "artha_sa_iast": "adya, idānīm",
    "artha_en": "today, now",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "इद<u>मद्य</u> मया लब्धमिमं प्राप्स्ये मनोरथम्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 16.13 (श्रीमद्भगवद्गीता १६.१३)",
        "translation": "The deluded boast: 'This has been gained by me today (adya), and that desire I shall obtain tomorrow.'"
      }
    ]
  },
  {
    "id": "avy_018",
    "num": 18,
    "avyaya": "अधरात्",
    "iast": "adharāt",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "नीचार्थे",
    "artha_sa_iast": "nīcārthe",
    "artha_en": "down, under, below",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_019",
    "num": 19,
    "avyaya": "अधरेण",
    "iast": "adhareṇa",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "नीचार्थे",
    "artha_sa_iast": "nīcārthe",
    "artha_en": "down, under, below",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_020",
    "num": 20,
    "avyaya": "अधः",
    "iast": "adhas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "नीचार्थे",
    "artha_sa_iast": "nīcārthe",
    "artha_en": "down, under, below",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_021",
    "num": 21,
    "avyaya": "अधस्तात्",
    "iast": "adhastāt",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "नीचार्थे",
    "artha_sa_iast": "nīcārthe",
    "artha_en": "down, under, below",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_022",
    "num": 22,
    "avyaya": "अधुना",
    "iast": "adhunā",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "इदानीम्",
    "artha_sa_iast": "idānīm",
    "artha_en": "now",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "संजय उवाच... <u>अधुना</u> तव दर्शयामि।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 11 (Context) (श्रीमद्भगवद्गीता ११ (प्रसङ्गः))",
        "translation": "Adhunā ('now, at this very moment') marks immediate present time in classical and epic dialogue."
      }
    ]
  },
  {
    "id": "avy_023",
    "num": 23,
    "avyaya": "अनु",
    "iast": "anu",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "पश्चात्, लक्षीकृत्य",
    "artha_sa_iast": "paścāt, lakṣī-kṛtya",
    "artha_en": "after; towards, in regard to, according to",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_024",
    "num": 24,
    "avyaya": "अनुपदम्",
    "iast": "anupadam",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "तदनन्तरम्",
    "artha_sa_iast": "tad-anantaram",
    "artha_en": "after that, then",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_025",
    "num": 25,
    "avyaya": "अन्ततः",
    "iast": "antatas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "शेषार्थे, न्यूनार्थे",
    "artha_sa_iast": "śeṣārthe, nyūnārthe",
    "artha_en": "finally; in the lowest way",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_026",
    "num": 26,
    "avyaya": "अन्तः (अन्तर्)",
    "iast": "antar",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "मध्ये, शेषे, अन्तःकरणे च",
    "artha_sa_iast": "madhye, śeṣe, antaḥkaraṇe ca",
    "artha_en": "between, among, within; remainder, end; the heart, mind, soul",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_027",
    "num": 27,
    "avyaya": "अन्तरा",
    "iast": "antarā",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "व्यतिरेकेण, मध्ये",
    "artha_sa_iast": "vyatirekeṇa, madhye",
    "artha_en": "without, except; between, among",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_028",
    "num": 28,
    "avyaya": "अन्तरेण",
    "iast": "antareṇa",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "विना",
    "artha_sa_iast": "vinā",
    "artha_en": "without, except",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_029",
    "num": 29,
    "avyaya": "अन्यत्",
    "iast": "anyat",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "अन्यप्रकारः",
    "artha_sa_iast": "anya-prakāraḥ",
    "artha_en": "besides, on the other way",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_030",
    "num": 30,
    "avyaya": "अन्यतरेद्युः",
    "iast": "anyataredyus",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "द्वयोर् मध्ये एकदिने",
    "artha_sa_iast": "dvayor madhye eka-dine",
    "artha_en": "on either of two days",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_031",
    "num": 31,
    "avyaya": "अन्यतः",
    "iast": "anyatas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "अन्यत्र, अन्यप्रकारेण",
    "artha_sa_iast": "anyatra, anya-prakāreṇa",
    "artha_en": "elsewhere; otherwise",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_032",
    "num": 32,
    "avyaya": "अन्यत्र",
    "iast": "anyatra",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "अन्यस्थाने, अन्यविषये",
    "artha_sa_iast": "anya-sthāne, anya-viṣaye",
    "artha_en": "elsewhere; on the other hand",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_033",
    "num": 33,
    "avyaya": "अन्यथा",
    "iast": "anyathā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "अन्येन प्रकारेण",
    "artha_sa_iast": "anyena prakāreṇa",
    "artha_en": "otherwise",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_034",
    "num": 34,
    "avyaya": "अन्यदा",
    "iast": "anyadā",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "अन्यस्मिन् समये",
    "artha_sa_iast": "anyasmin samaye",
    "artha_en": "at another time",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_035",
    "num": 35,
    "avyaya": "अन्येद्युः",
    "iast": "anyedyus",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "अपरदिने",
    "artha_sa_iast": "apara-dine",
    "artha_en": "on the other day, on the following day",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_036",
    "num": 36,
    "avyaya": "अपरेद्युः",
    "iast": "aparedyus",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "अपरदिने",
    "artha_sa_iast": "apara-dine",
    "artha_en": "on the other day, on the following day",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_037",
    "num": 37,
    "avyaya": "अभि",
    "iast": "abhi",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "प्रति",
    "artha_sa_iast": "prati",
    "artha_en": "towards",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_038",
    "num": 38,
    "avyaya": "अभितः",
    "iast": "abhitas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "सर्वस्यां दिशि, समीपे",
    "artha_sa_iast": "sarvasyāṁ diśi, samīpe",
    "artha_en": "all around, in every direction; near",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_039",
    "num": 39,
    "avyaya": "अमा",
    "iast": "amā",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "सह, चन्द्रकलायाम्",
    "artha_sa_iast": "saha, candra-kalāyām",
    "artha_en": "with; one sixteenth part of the moon",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_040",
    "num": 40,
    "avyaya": "अमुत्र",
    "iast": "amutra",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "परलोके",
    "artha_sa_iast": "para-loke",
    "artha_en": "in the other world",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_041",
    "num": 41,
    "avyaya": "अयि",
    "iast": "ayi",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "कोमलसम्बोधने, प्रश्ने च",
    "artha_sa_iast": "komala-sambodhane, praśne ca",
    "artha_en": "vocative of tender calling; a particle of kind inquiry",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_042",
    "num": 42,
    "avyaya": "अये",
    "iast": "aye",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने स्मरणे च",
    "artha_sa_iast": "sambodhane smaraṇe ca",
    "artha_en": "vocative; particle of remembrance",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_043",
    "num": 43,
    "avyaya": "अरे",
    "iast": "are",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "नीचसम्बोधने",
    "artha_sa_iast": "nīca-sambodhane",
    "artha_en": "vocative for an inferior person",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_044",
    "num": 44,
    "avyaya": "अरे रे",
    "iast": "are re",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "नीचसम्बोधने",
    "artha_sa_iast": "nīca-sambodhane",
    "artha_en": "vocative for an inferior person",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_045",
    "num": 45,
    "avyaya": "अर्वाक्",
    "iast": "arvāk",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "पूर्वे, पश्चात्, वक्रार्थे च",
    "artha_sa_iast": "pūrve, paścāt, vakrārthe ca",
    "artha_en": "before; after; turned towards",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_046",
    "num": 46,
    "avyaya": "अर्वाच्",
    "iast": "arvāc",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "पूर्वे, पश्चात्, वक्रार्थे च",
    "artha_sa_iast": "pūrve, paścāt, vakrārthe ca",
    "artha_en": "before; after; turned towards",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_047",
    "num": 47,
    "avyaya": "अलम्",
    "iast": "alam",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "व्यर्थसमर्थयोः",
    "artha_sa_iast": "vyartha-samarthayoḥ",
    "artha_en": "enough of, no need of, e.g alaṁ lakṣa-lābhaiḥ (“Thousands and thousands of other benedictions are of no use to me”); sufficient, able to, e.g alaṁ bhoktum (“able to eat”)",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "तस्मात्<u>अलम्</u> बहुना उक्तेन।",
        "source": "Itihāsa (इतिहासः) · Mahābhārata (महाभारतम्)",
        "translation": "Enough (alam — governs instrumental in the sense of prohibition/sufficiency) of speaking much."
      },
      {
        "quote_html": "दैत्येभ्यो हरिर्<u>अलम्</u>।",
        "source": "Śāstra / Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 2.3.16 (पाणिनीय-अष्टाध्यायी २.३.१६)",
        "translation": "Lord Hari is more than a match/sufficient (alam — governs dative) for all the demons."
      }
    ]
  },
  {
    "id": "avy_048",
    "num": 48,
    "avyaya": "अवश्यम्",
    "iast": "avaśyam",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "निश्चये",
    "artha_sa_iast": "niścaye",
    "artha_en": "certainly",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>अवश्य</u>मेव भोक्तव्यं कृतं कर्म शुभाशुभम्।",
        "source": "Purāṇa (पुराणम्) · Purāṇa Tradition (Brahmavaivarta / Mahābhārata) (पुराणपरम्परा)",
        "translation": "One must certainly/inevitably (avaśyam) experience the fruits of good and bad karma performed."
      }
    ]
  },
  {
    "id": "avy_049",
    "num": 49,
    "avyaya": "असि",
    "iast": "asi",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "त्वमर्थे",
    "artha_sa_iast": "tvam-arthe",
    "artha_en": "you",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_050",
    "num": 50,
    "avyaya": "अस्तम्",
    "iast": "astam",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "अदर्शने, नाशे",
    "artha_sa_iast": "adarśane, nāśe",
    "artha_en": "disappearance; destruction",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_051",
    "num": 51,
    "avyaya": "अस्ति",
    "iast": "asti",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "भवत्यर्थे, तिष्ठत्यर्थे च",
    "artha_sa_iast": "bhavaty-arthe, tiṣṭhaty-arthe ca",
    "artha_en": "existent; present",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_052",
    "num": 52,
    "avyaya": "अस्तु",
    "iast": "astu",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "भवतु",
    "artha_sa_iast": "bhavatu",
    "artha_en": "so be it",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_053",
    "num": 53,
    "avyaya": "अस्मि",
    "iast": "asmi",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "अहमर्थे",
    "artha_sa_iast": "aham-arthe",
    "artha_en": "I",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_054",
    "num": 54,
    "avyaya": "अहह",
    "iast": "ahaha",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "खेदे, आश्चर्ये च",
    "artha_sa_iast": "khede, āścarye ca",
    "artha_en": "interjection of lamentation or wonder",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_055",
    "num": 55,
    "avyaya": "अहहा",
    "iast": "ahahā",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "खेदे, आश्चर्ये च",
    "artha_sa_iast": "khede, āścarye ca",
    "artha_en": "interjection of lamentation or wonder",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_056",
    "num": 56,
    "avyaya": "अहे",
    "iast": "ahe",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने",
    "artha_sa_iast": "sambodhane",
    "artha_en": "vocative of reproach or rejection",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_057",
    "num": 57,
    "avyaya": "अहो",
    "iast": "aho",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "आश्चर्ये",
    "artha_sa_iast": "āścarye",
    "artha_en": "interjection of wonder, e.g aho gītasya mādhuryam (“Oh, the sweetness of the song!”, or “What a sweet song!”)",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>अहो</u> बत महत्पापं कर्तुं व्यवसिता वयम्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 1.45 (श्रीमद्भगवद्गीता १.४५)",
        "translation": "Alas! Oh (aho bata — grief and wonder), we are resolved to commit a grievous sin!"
      },
      {
        "quote_html": "पिबत भागवतं रसमालयं मुहुर<u>हो</u> रसिका भुवि भावुकाः।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 1.1.3 (श्रीमद्भागवतम् १.१.३)",
        "translation": "Oh (aho), connoisseurs of spiritual nectar on earth, drink again and again this Bhāgavatam!"
      }
    ]
  },
  {
    "id": "avy_058",
    "num": 58,
    "avyaya": "अहो बत",
    "iast": "aho bata",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "कारुण्ये",
    "artha_sa_iast": "kāruṇye",
    "artha_en": "interjection of compassion, translatable as “alas”",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_059",
    "num": 59,
    "avyaya": "अह्नाय",
    "iast": "ahnāya",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "शीघ्रम्, तत्क्षणात्",
    "artha_sa_iast": "śīghram, tat-kṣaṇāt",
    "artha_en": "quickly; instantly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_060",
    "num": 60,
    "avyaya": "आ",
    "iast": "ā",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "स्मरणे, पर्यन्तार्थे च",
    "artha_sa_iast": "smaraṇe, paryantārthe ca",
    "artha_en": "particle of remembrance; or in the sense of limit",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_061",
    "num": 61,
    "avyaya": "आम्",
    "iast": "ām",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "स्मरणे, स्वीकारे च",
    "artha_sa_iast": "smaraṇe, svī-kāre ca",
    "artha_en": "particle of remembrance; yes",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_062",
    "num": 62,
    "avyaya": "आः",
    "iast": "āḥ",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "विरक्तौ पीडायां च",
    "artha_sa_iast": "viraktau pīḍāyāṁ ca",
    "artha_en": "interjection of disaffection or pain",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_063",
    "num": 63,
    "avyaya": "आरात्",
    "iast": "ārāt",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "दूरे, समीपे च",
    "artha_sa_iast": "dūre, samīpe ca",
    "artha_en": "far; near",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_064",
    "num": 64,
    "avyaya": "आविः",
    "iast": "āvis",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "प्रकाशे",
    "artha_sa_iast": "prakāśe",
    "artha_en": "manifestly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_065",
    "num": 65,
    "avyaya": "आहो",
    "iast": "āho",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "सन्देहे, प्रश्ने च",
    "artha_sa_iast": "sandehe, praśne ca",
    "artha_en": "particle of doubt; second part of a double interrogation, translatable as “or” (see āho svid for example).",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_066",
    "num": 66,
    "avyaya": "आहो स्विद्",
    "iast": "āho svid",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "प्रश्ने, सन्देहे च",
    "artha_sa_iast": "praśne, sandehe ca",
    "artha_en": "second part of a double interrogation, translatable as “or” e.g kim īśvarānapekṣikam āho svid īśvarāpekṣam (“Is it independent of God or dependent on God?”); particle of doubt",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_067",
    "num": 67,
    "avyaya": "इ",
    "iast": "i",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "खेदे, कोपे च",
    "artha_sa_iast": "khede, kope ca",
    "artha_en": "interjection of lamentation or anger",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_068",
    "num": 68,
    "avyaya": "इतः",
    "iast": "itas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "ततः, अत्र",
    "artha_sa_iast": "tataḥ, atra",
    "artha_en": "from this; here",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_069",
    "num": 69,
    "avyaya": "इतस् ततः",
    "iast": "itas tataḥ",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "अत्र तत्र",
    "artha_sa_iast": "atra tatra",
    "artha_en": "here and there",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_070",
    "num": 70,
    "avyaya": "इतरेद्युः",
    "iast": "itaredyus",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "अन्यदिने",
    "artha_sa_iast": "anya-dine",
    "artha_en": "on another day",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_071",
    "num": 71,
    "avyaya": "इति",
    "iast": "iti",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "इदमर्थे, शेषे, अत एव",
    "artha_sa_iast": "idam-arthe, śeṣe, ata eva",
    "artha_en": "this (quotation); thus ends; therefore, thus",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>इति</u> मत्वा भजन्ते मां बुधा भावसमन्विताः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 10.8 (श्रीमद्भगवद्गीता १०.८)",
        "translation": "Knowing thus (iti — closing thought/quotation marker), the wise worship Me with heartfelt devotion."
      },
      {
        "quote_html": "<u>इति</u> ते ज्ञानमाख्यातं गुह्याद्गुह्यतरं मया।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 18.63 (श्रीमद्भगवद्गीता १८.६३)",
        "translation": "Thus (iti — concluding a teaching) I have declared to you the most confidential wisdom."
      }
    ]
  },
  {
    "id": "avy_072",
    "num": 72,
    "avyaya": "इतिह",
    "iast": "itiha",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "परम्परायाम्",
    "artha_sa_iast": "paramparāyām",
    "artha_en": "according to tradition",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_073",
    "num": 73,
    "avyaya": "इत्थम्",
    "iast": "ittham",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "अनेन प्रकारेण",
    "artha_sa_iast": "anena prakāreṇa",
    "artha_en": "thus, in this way",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_074",
    "num": 74,
    "avyaya": "इदानीम्",
    "iast": "idānīm",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "अधुना",
    "artha_sa_iast": "adhunā",
    "artha_en": "now",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_075",
    "num": 75,
    "avyaya": "इव",
    "iast": "iva",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "सदृशार्थे, वाक्यालङ्कारे च",
    "artha_sa_iast": "sadṛśārthe, vākyālaṅkāre ca",
    "artha_en": "as if, like; ornamentation of a sentence",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "लिप्यते न स पापेन पद्मपत्रम<u>िवा</u>म्भसा।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 5.10 (श्रीमद्भगवद्गीता ५.१०)",
        "translation": "One who dedicates all actions to Brahman is untouched by sin, like (iva) a lotus leaf by water."
      },
      {
        "quote_html": "मयि सर्वमिदं प्रोतं सूत्रे मणिगणा <u>इव</u>।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 7.7 (श्रीमद्भगवद्गीता ७.७)",
        "translation": "All this universe is strung upon Me like (iva) pearls upon a thread."
      }
    ]
  },
  {
    "id": "avy_076",
    "num": 76,
    "avyaya": "इः",
    "iast": "is",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "खेदे, विस्मये च",
    "artha_sa_iast": "khede, vismaye ca",
    "artha_en": "interjection of lamentation or wonder",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_077",
    "num": 77,
    "avyaya": "इह",
    "iast": "iha",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "अत्र",
    "artha_sa_iast": "atra",
    "artha_en": "in this, here",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "न हि ज्ञानेन सदृशं पवित्रम<u>िह</u> विद्यते।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 4.38 (श्रीमद्भगवद्गीता ४.३८)",
        "translation": "Indeed, nothing here in this world (iha) exists as purifying as spiritual knowledge."
      },
      {
        "quote_html": "कुर्वन्नेवे<u>ह</u> कर्माणि जिजीविषेच्छतं समाः।",
        "source": "Śruti (श्रुतिः) · Īśāvāsya Upaniṣad 2 (ईशावास्योपनिषत् २)",
        "translation": "Performing selfless duties here (iha), one should wish to live a hundred years."
      }
    ]
  },
  {
    "id": "avy_078",
    "num": 78,
    "avyaya": "ईषत्",
    "iast": "īṣat",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "स्वल्पे",
    "artha_sa_iast": "sv-alpe",
    "artha_en": "little, slightly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_079",
    "num": 79,
    "avyaya": "उ",
    "iast": "u",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "वितर्के, पादपूरणे च",
    "artha_sa_iast": "vitarke, pāda-pūraṇe ca",
    "artha_en": "interjection of conjecture; used for filling out a line of verse",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_080",
    "num": 80,
    "avyaya": "उच्चकैः",
    "iast": "uccakais",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "उच्चे, अधिके च",
    "artha_sa_iast": "ucce, adhike ca",
    "artha_en": "high, loud; more",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_081",
    "num": 81,
    "avyaya": "उच्चैः",
    "iast": "uccais",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "उच्चे, अधिके च",
    "artha_sa_iast": "ucce, adhike ca",
    "artha_en": "high, above, loud; more",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>उच्चैः</u>श्रवसमश्वानां विद्धि माममृतोद्भवम्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 10.27 (श्रीमद्भगवद्गीता १०.२७)",
        "translation": "Among horses, know Me to be Uccaiḥśravas (born from the churning of nectar, whose fame/ears are lofty — uccaiḥ)."
      }
    ]
  },
  {
    "id": "avy_082",
    "num": 82,
    "avyaya": "उत",
    "iast": "uta",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "संशये, समुच्चये च",
    "artha_sa_iast": "saṁśaye, samuccaye ca",
    "artha_en": "particle of doubt; or",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_083",
    "num": 83,
    "avyaya": "उताहो",
    "iast": "utāho",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "प्रश्ने, विकल्पे च",
    "artha_sa_iast": "praśne, vikalpe ca",
    "artha_en": "second part of a double interrogation, translatable as “or” e.g kaccit tvam asi mānuṣī utāho surāṅganā (“Are you a mortal woman or a demigoddess?”); or",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_084",
    "num": 84,
    "avyaya": "उताहो स्विद्",
    "iast": "utāho svid",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "प्रश्ने, विकल्पे च",
    "artha_sa_iast": "praśne, vikalpe ca",
    "artha_en": "second part of a double interrogation, translatable as “or” (see utāho for example) ; or",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_085",
    "num": 85,
    "avyaya": "उत्तरतः",
    "iast": "uttaratas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "उत्तरे",
    "artha_sa_iast": "uttare",
    "artha_en": "to the north, on the north side",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_086",
    "num": 86,
    "avyaya": "उत्तरात्",
    "iast": "uttarāt",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "उत्तरे",
    "artha_sa_iast": "uttare",
    "artha_en": "to the north, on the north side",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_087",
    "num": 87,
    "avyaya": "उत्तरेण",
    "iast": "uttareṇa",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "उत्तरे",
    "artha_sa_iast": "uttare",
    "artha_en": "to the north, on the north side",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_088",
    "num": 88,
    "avyaya": "उत्तरेद्युः",
    "iast": "uttaredyus",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "परदिने",
    "artha_sa_iast": "para-dine",
    "artha_en": "tomorrow",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_089",
    "num": 89,
    "avyaya": "उदक्",
    "iast": "udak",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "उत्तरस्यां दिशि",
    "artha_sa_iast": "uttarasyāṁ diśi",
    "artha_en": "in the northern direction",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_090",
    "num": 90,
    "avyaya": "उपजोषम्",
    "iast": "upajoṣam",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "आनन्दे, सन्तोषे च",
    "artha_sa_iast": "ānande, santoṣe ca",
    "artha_en": "blissfully, satisfactorily",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_091",
    "num": 91,
    "avyaya": "उपयोषम्",
    "iast": "upayoṣam",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "आनन्दे, सन्तोषे च",
    "artha_sa_iast": "ānande, santoṣe ca",
    "artha_en": "blissfully, satisfactorily",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_092",
    "num": 92,
    "avyaya": "उपरि",
    "iast": "upari",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "उच्चस्थाने",
    "artha_sa_iast": "ucca-sthāne",
    "artha_en": "above, upon",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_093",
    "num": 93,
    "avyaya": "उपांशु",
    "iast": "upāṁśu",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "निर्जने",
    "artha_sa_iast": "nirjane",
    "artha_en": "secretly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_094",
    "num": 94,
    "avyaya": "उभयतः",
    "iast": "ubhayatas",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "उभयेन प्रकारेण",
    "artha_sa_iast": "ubhayena prakāreṇa",
    "artha_en": "in both ways",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_095",
    "num": 95,
    "avyaya": "उभयेद्युः",
    "iast": "ubhayedyus",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "उभयदिने",
    "artha_sa_iast": "ubhaya-dine",
    "artha_en": "on both days",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_096",
    "num": 96,
    "avyaya": "उम्",
    "iast": "um",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "क्रोधे, प्रतिज्ञायां च",
    "artha_sa_iast": "krodhe, pratijñāyāṁ ca",
    "artha_en": "interjection of anger; particle of assent",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_097",
    "num": 97,
    "avyaya": "उररी",
    "iast": "urarī",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "स्वीकारे",
    "artha_sa_iast": "svī-kāre",
    "artha_en": "particle of acceptance",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_098",
    "num": 98,
    "avyaya": "उरी",
    "iast": "urī",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "स्वीकारे",
    "artha_sa_iast": "svī-kāre",
    "artha_en": "particle of acceptance",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_099",
    "num": 99,
    "avyaya": "उरुरि",
    "iast": "ururi",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "स्वीकारे",
    "artha_sa_iast": "svī-kāre",
    "artha_en": "particle of acceptance",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_100",
    "num": 100,
    "avyaya": "उषा",
    "iast": "uṣā",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "प्रातः",
    "artha_sa_iast": "prātaḥ",
    "artha_en": "morning",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_101",
    "num": 101,
    "avyaya": "ऊ",
    "iast": "ū",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "दुःखे",
    "artha_sa_iast": "duḥkhe",
    "artha_en": "particle of misery",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_102",
    "num": 102,
    "avyaya": "ऊम्",
    "iast": "ūm",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "गर्वे, क्रोधे च",
    "artha_sa_iast": "garve, krodhe ca",
    "artha_en": "particle of pride or anger; also of doubt, interrogation, or option",
    "panini_note": "Amara-kośa & Pāṇinian lexicons note ऊम् for interrogation/doubt as well as anger or pride.",
    "examples": []
  },
  {
    "id": "avy_103",
    "num": 103,
    "avyaya": "ऊररी",
    "iast": "ūrarī",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "स्वीकारे",
    "artha_sa_iast": "svī-kāre",
    "artha_en": "particle of acceptance",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_104",
    "num": 104,
    "avyaya": "ऊरी",
    "iast": "ūrī",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "स्वीकारे",
    "artha_sa_iast": "svī-kāre",
    "artha_en": "particle of acceptance",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_105",
    "num": 105,
    "avyaya": "ऊरुरि",
    "iast": "ūruri",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "स्वीकारे",
    "artha_sa_iast": "svī-kāre",
    "artha_en": "particle of acceptance",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_106",
    "num": 106,
    "avyaya": "ऊर्ध्वम्",
    "iast": "ūrdhvam",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "उपरि",
    "artha_sa_iast": "upari",
    "artha_en": "upwards, above, upon",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_107",
    "num": 107,
    "avyaya": "ऊषा",
    "iast": "ūṣā",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "प्रातः",
    "artha_sa_iast": "prātaḥ",
    "artha_en": "morning",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_108",
    "num": 108,
    "avyaya": "ऋते",
    "iast": "ṛte",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "विना",
    "artha_sa_iast": "vinā",
    "artha_en": "without, except",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>ऋते</u>ऽपि त्वां न भविष्यन्ति सर्वे येऽवस्थिताः प्रत्यनीकेषु योधाः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 11.32 (श्रीमद्भगवद्गीता ११.३२)",
        "translation": "Even without (ṛte — governs accusative/ablative) you, none of the warriors arrayed in the opposing ranks shall survive."
      }
    ]
  },
  {
    "id": "avy_109",
    "num": 109,
    "avyaya": "ए",
    "iast": "e",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "स्मरणे, सम्बोधने च",
    "artha_sa_iast": "smaraṇe, sambodhane ca",
    "artha_en": "particle of remembrance; vocative",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_110",
    "num": 110,
    "avyaya": "एकत्र",
    "iast": "ekatra",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "एकस्थाने, सहयोगेन",
    "artha_sa_iast": "eka-sthāne, saha-yogena",
    "artha_en": "in one place; all together",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_111",
    "num": 111,
    "avyaya": "एकदा",
    "iast": "ekadā",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "एकस्मिन् समये",
    "artha_sa_iast": "ekasmin samaye",
    "artha_en": "once",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_112",
    "num": 112,
    "avyaya": "एकैकशः",
    "iast": "ekaikaśas",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "एकक्रमेण",
    "artha_sa_iast": "eka-krameṇa",
    "artha_en": "one by one",
    "panini_note": "Pāṇini 5.4.43 (सङ्ख्यैकवचनाच्च वीप्सायाम्): standard form takes -शस् suffix → एकैकशः; source PDF prints 'ekaikaśam'.",
    "examples": []
  },
  {
    "id": "avy_113",
    "num": 113,
    "avyaya": "एतर्हि",
    "iast": "etarhi",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "इदानीम्, अतः कारणात्",
    "artha_sa_iast": "idānīm, ataḥ kāraṇāt",
    "artha_en": "now, for this reason",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_114",
    "num": 114,
    "avyaya": "एव",
    "iast": "eva",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "अवधारणे",
    "artha_sa_iast": "avadhāraṇe",
    "artha_en": "particle of restriction which is used for emphasis, sometimes translatable as “only”",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "सत्यम<u>ेव</u> जयते नानृतम्।",
        "source": "Śruti (श्रुतिः) · Muṇḍaka Upaniṣad 3.1.6 (मुण्डकोपनिषत् ३.१.६)",
        "translation": "Truth alone (eva — emphatic restriction) triumphs, never falsehood."
      },
      {
        "quote_html": "कर्मण्य<u>ेवा</u>धिकारस्ते मा फलेषु कदाचन।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.47 (श्रीमद्भगवद्गीता २.४७)",
        "translation": "Your right is to action alone (eva), never to its fruits."
      }
    ]
  },
  {
    "id": "avy_115",
    "num": 115,
    "avyaya": "एवम्",
    "iast": "evam",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "अनेन प्रकारेण, सम्मतौ च",
    "artha_sa_iast": "anena prakāreṇa, sammatau ca",
    "artha_en": "thus, so, in this way; yes",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>एवं</u> ज्ञात्वा कृतं कर्म पूर्वैरपि मुमुक्षुभिः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 4.15 (श्रीमद्भगवद्गीता ४.१५)",
        "translation": "Knowing thus (evam — in this way), the ancient seekers of liberation also performed action."
      }
    ]
  },
  {
    "id": "avy_116",
    "num": 116,
    "avyaya": "ऐ",
    "iast": "ai",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "स्मरणे, सम्बोधने",
    "artha_sa_iast": "smaraṇe, sambodhane",
    "artha_en": "particle of remembrance; vocative",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_117",
    "num": 117,
    "avyaya": "ऐषमः",
    "iast": "aiṣamas",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "अस्मिन् वत्सरे",
    "artha_sa_iast": "asmin vatsare",
    "artha_en": "in this year",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_118",
    "num": 118,
    "avyaya": "ओ",
    "iast": "o",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने, स्मरणे च",
    "artha_sa_iast": "sambodhane, smaraṇe ca",
    "artha_en": "vocative; particle of remembrance",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_119",
    "num": 119,
    "avyaya": "ओम्",
    "iast": "om",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "प्रणवे, स्वीकारे च",
    "artha_sa_iast": "praṇave, svīkāre ca",
    "artha_en": "oṁkāra; yes",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>ओम्</u> इत्येतदक्षरमिदं सर्वम्।",
        "source": "Śruti (श्रुतिः) · Māṇḍūkya Upaniṣad 1 (माण्डूक्योपनिषत् १)",
        "translation": "This imperishable syllable Oṁ (om) is all this universe—past, present, and future."
      },
      {
        "quote_html": "<u>ओम्</u> तत्सदिति निर्देशो ब्रह्मणस्त्रिविधः स्मृतः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 17.23 (श्रीमद्भगवद्गीता १७.२३)",
        "translation": "Oṁ Tat Sat is declared the threefold designation of the Supreme Brahman."
      }
    ]
  },
  {
    "id": "avy_120",
    "num": 120,
    "avyaya": "औ",
    "iast": "au",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने",
    "artha_sa_iast": "sambodhane",
    "artha_en": "vocative",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_121",
    "num": 121,
    "avyaya": "कच्चित्",
    "iast": "kaccid",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "प्रश्ने, इच्छाप्रकाशे च",
    "artha_sa_iast": "praśne, icchā-prakāśe ca",
    "artha_en": "a yes / no question marker translatable as “whether” in the word for word but as a question mark in the translation e.g kaccit te anāmayaṁ tāta (“Are you possessed of good health, my dear brother?”); particle revealing one’s desire, translatable as “I hope”",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>कच्चि</u>देतच्छ्रुतं पार्थ त्वयैकाग्रेण चेतसा।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 18.72 (श्रीमद्भगवद्गीता १८.७२)",
        "translation": "Have you heard (kaccit — polite yes/no inquiry particle) this, O Pārtha, with an attentive mind?"
      }
    ]
  },
  {
    "id": "avy_122",
    "num": 122,
    "avyaya": "कति",
    "iast": "kati",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "कियति",
    "artha_sa_iast": "kiyati",
    "artha_en": "how many?",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_123",
    "num": 123,
    "avyaya": "कथम्",
    "iast": "katham",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "केन प्रकारेण",
    "artha_sa_iast": "kena prakāreṇa",
    "artha_en": "how, in which way? why?",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>कथं</u> भीष्ममहं सङ्ख्ये द्रोणं च मधुसूदन। इषुभिः प्रतियोत्स्यामि॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.4 (श्रीमद्भगवद्गीता २.४)",
        "translation": "How (katham) can I fight back with arrows against Bhīṣma and Droṇa in battle, O Madhusūdana?"
      }
    ]
  },
  {
    "id": "avy_124",
    "num": 124,
    "avyaya": "कदा",
    "iast": "kadā",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "कस्मिन् समये",
    "artha_sa_iast": "kasmin samaye",
    "artha_en": "at which time? when?",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_125",
    "num": 125,
    "avyaya": "कदाचन",
    "iast": "kadācana",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "कस्मिंश्चित् समये",
    "artha_sa_iast": "kasmiṁścit samaye",
    "artha_en": "sometimes",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_126",
    "num": 126,
    "avyaya": "कदाचित्",
    "iast": "kadācid",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "कस्मिंश्चित् समये",
    "artha_sa_iast": "kasmiṁścit samaye",
    "artha_en": "sometimes",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "न जायते म्रियते वा <u>कदाचि</u>त्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.20 (श्रीमद्भगवद्गीता २.२०)",
        "translation": "The eternal soul is never (na... kadācit — at any time) born, nor does it ever die."
      }
    ]
  },
  {
    "id": "avy_127",
    "num": 127,
    "avyaya": "कर्हि",
    "iast": "karhi",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "कदा",
    "artha_sa_iast": "kadā",
    "artha_en": "when? at what time?",
    "panini_note": "Pāṇini 5.3.15 & 5.3.21: कर्हि means 'when?'; source PDF mistakenly copies 'sometimes' in English.",
    "examples": []
  },
  {
    "id": "avy_128",
    "num": 128,
    "avyaya": "कर्हिचित्",
    "iast": "karhicid",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "कस्मिंश्चित् समये",
    "artha_sa_iast": "kasmiṁścit samaye",
    "artha_en": "sometimes",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_129",
    "num": 129,
    "avyaya": "कामम्",
    "iast": "kāmam",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "यथेष्टम्, पर्याप्तम्",
    "artha_sa_iast": "yatheṣṭam, paryāptam",
    "artha_en": "at will, freely; enough",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_130",
    "num": 130,
    "avyaya": "किं पुनः",
    "iast": "kiṁ punaḥ",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "वक्तुम् अधिकं किम्",
    "artha_sa_iast": "vaktum adhikaṁ kim",
    "artha_en": "what more is there to say?",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_131",
    "num": 131,
    "avyaya": "किं वा",
    "iast": "kiṁ vā",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "अथ वा",
    "artha_sa_iast": "atha vā",
    "artha_en": "or else",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_132",
    "num": 132,
    "avyaya": "किं स्वित्",
    "iast": "kiṁ svit",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "सम्भावनायाम्, वितर्के च",
    "artha_sa_iast": "sambhāvanāyām, vitarke ca",
    "artha_en": "possibly; perhaps",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_133",
    "num": 133,
    "avyaya": "किं च",
    "iast": "kiṁ ca",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "अपि च",
    "artha_sa_iast": "api ca",
    "artha_en": "furthermore, moreover",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_134",
    "num": 134,
    "avyaya": "किञ्चन",
    "iast": "kiñcana",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "किञ्चित्",
    "artha_sa_iast": "kiñcit",
    "artha_en": "little; something",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_135",
    "num": 135,
    "avyaya": "किञ्चित्",
    "iast": "kiñcid",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "स्वल्पे, कियदंशे च",
    "artha_sa_iast": "sv-alpe, kiyad-aṁśe ca",
    "artha_en": "little; something",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_136",
    "num": 136,
    "avyaya": "किन्तु",
    "iast": "kintu",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "परन्तु",
    "artha_sa_iast": "parantu",
    "artha_en": "but",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_137",
    "num": 137,
    "avyaya": "किं नु",
    "iast": "kiṁ nu",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "संशये",
    "artha_sa_iast": "saṁśaye",
    "artha_en": "expression of doubt, translatable as “whether”",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_138",
    "num": 138,
    "avyaya": "किम्",
    "iast": "kim",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "कुत्सितार्थे, प्रश्ने, वितर्के च",
    "artha_sa_iast": "kutsitārthe, praśne, vitarke ca",
    "artha_en": "bad e.g kiṁ-rājā (“a bad king”); a yes / no question marker translatable as “whether” in the word for word but as a question mark in the translation e.g kim svapna etat (“Is this a dream?”), sometimes kim also means kim artham (“why?”); perhaps",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "धर्मक्षेत्रे कुरुक्षेत्रे समवेता युयुत्सवः। मामकाः पाण्डवाश्चैव <u>किम</u>कुर्वत सञ्जय॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 1.1 (श्रीमद्भगवद्गीता १.१)",
        "translation": "Assembled on the sacred field of Kurukṣetra eager for battle, what (kim) did my sons and the Pāṇḍavas do, O Sañjaya?"
      }
    ]
  },
  {
    "id": "avy_139",
    "num": 139,
    "avyaya": "किम् इति",
    "iast": "kim iti",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "किम् अर्थम्",
    "artha_sa_iast": "kim artham",
    "artha_en": "why?",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_140",
    "num": 140,
    "avyaya": "किम् उ",
    "iast": "kim u",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "सम्भावनायाम्, वितर्के च",
    "artha_sa_iast": "sambhāvanāyām, vitarke ca",
    "artha_en": "possibly; perhaps",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_141",
    "num": 141,
    "avyaya": "किम् उत",
    "iast": "kim uta",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "सम्भावनायाम्, वितर्के च",
    "artha_sa_iast": "sambhāvanāyām, vitarke ca",
    "artha_en": "possibly; perhaps",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_142",
    "num": 142,
    "avyaya": "किल",
    "iast": "kila",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "निश्चितार्थे, अलीके, सम्भावनायाम्, वार्त्तायां च",
    "artha_sa_iast": "niścitārthe, alīke, sambhāvanāyām, vārttāyāṁ ca",
    "artha_en": "certainly, indeed; falsely, pretendedly; possibly; reportedly",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "गायन्ति देवाः <u>किल</u> गीतकानि धन्यास्तु ते भारतभूमिभागे।",
        "source": "Purāṇa (पुराणम्) · Viṣṇu Purāṇa 2.3.24 (विष्णुपुराणम् २.३.२४)",
        "translation": "Indeed / as is celebrated (kila), the devas themselves sing songs praising those born in Bhārata."
      }
    ]
  },
  {
    "id": "avy_143",
    "num": 143,
    "avyaya": "कु",
    "iast": "ku",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "कुत्सिते, पापे, मन्दे, अमङ्गले च",
    "artha_sa_iast": "kutsite, pāpe, mande, amaṅgale ca",
    "artha_en": "contemptible, bad; sinful; slow, slightly; inauspicious",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_144",
    "num": 144,
    "avyaya": "कुतः",
    "iast": "kutas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "कस्मात् स्थानात्, किं निमित्तम्",
    "artha_sa_iast": "kasmāt sthānāt, kiṁ nimittam",
    "artha_en": "from where?; why?",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>कुत</u>स्त्वा कश्मलमिदं विषमे समुपस्थितम्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.2 (श्रीमद्भगवद्गीता २.२)",
        "translation": "From where / why (kutaḥ) has this faint-heartedness come upon you at this critical hour?"
      },
      {
        "quote_html": "अशान्तस्य <u>कुत</u>ः सुखम्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.66 (श्रीमद्भगवद्गीता २.६६)",
        "translation": "For one who lacks inner peace, whence (kutaḥ) can there be happiness?"
      }
    ]
  },
  {
    "id": "avy_145",
    "num": 145,
    "avyaya": "कुत्र",
    "iast": "kutra",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "कस्मिन् स्थाने, कस्मिन् विषये",
    "artha_sa_iast": "kasmin sthāne, kasmin viṣaye",
    "artha_en": "where? on which topic?",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_146",
    "num": 146,
    "avyaya": "कुत्रचित्",
    "iast": "kutracid",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "कस्मिंश्चित् स्थाने",
    "artha_sa_iast": "kasmiṁścit sthāne",
    "artha_en": "somewhere",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_147",
    "num": 147,
    "avyaya": "कृतम्",
    "iast": "kṛtam",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "वारणार्थे",
    "artha_sa_iast": "vāraṇārthe",
    "artha_en": "enough of",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_148",
    "num": 148,
    "avyaya": "कृते",
    "iast": "kṛte",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "निमित्तम्",
    "artha_sa_iast": "nimittam",
    "artha_en": "for the sake of",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_149",
    "num": 149,
    "avyaya": "केशाकेशि",
    "iast": "keśākeśi",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "केशेषु केशेषु आक्रम्य यद् युद्धम्",
    "artha_sa_iast": "keśeṣu keśeṣu ākramya yad yuddham",
    "artha_en": "hair to hair (head against head in battle)",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_150",
    "num": 150,
    "avyaya": "क्रमशः",
    "iast": "kramaśas",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "परपरक्रमेण",
    "artha_sa_iast": "para-para-krameṇa",
    "artha_en": "sequentially",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_151",
    "num": 151,
    "avyaya": "क्व",
    "iast": "kva",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "कुत्र",
    "artha_sa_iast": "kutra",
    "artha_en": "where?",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_152",
    "num": 152,
    "avyaya": "क्वचन",
    "iast": "kvacana",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "कुत्रचित्, कस्मिंश्चित् समये",
    "artha_sa_iast": "kutracit, kasmiṁścit samaye",
    "artha_en": "somewhere; at some time",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_153",
    "num": 153,
    "avyaya": "खलु",
    "iast": "khalu",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "निश्चये, वाक्यालङ्कारे च",
    "artha_sa_iast": "niścaye, vākyālaṅkāre ca",
    "artha_en": "certainly, indeed; ornamentation of a sentence",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "सर्वं <u>खल्</u>विदं ब्रह्म।",
        "source": "Śruti (श्रुतिः) · Chāndogya Upaniṣad 3.14.1 (छान्दोग्योपनिषत् ३.१४.१)",
        "translation": "Verily, indeed (khalu), all this universe is rooted in Brahman."
      }
    ]
  },
  {
    "id": "avy_154",
    "num": 154,
    "avyaya": "चतुर्धा",
    "iast": "caturdhā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "चतुःप्रकारेण",
    "artha_sa_iast": "catuḥ-prakāreṇa",
    "artha_en": "in four ways, fourfold",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_155",
    "num": 155,
    "avyaya": "चिरम्",
    "iast": "ciram",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "चिरकालम्, बहुकालम् (व्याप्य)",
    "artha_sa_iast": "cira-kālam, bahu-kālam (vyāpya)",
    "artha_en": "for a long time",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_156",
    "num": 156,
    "avyaya": "चिरेण",
    "iast": "cireṇa",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "चिरकालम्, बहुकालम् (व्याप्य)",
    "artha_sa_iast": "cira-kālam, bahu-kālam (vyāpya)",
    "artha_en": "for a long time",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_157",
    "num": 157,
    "avyaya": "चिराय",
    "iast": "cirāya",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "चिरकालम्, बहुकालम् (व्याप्य)",
    "artha_sa_iast": "cira-kālam, bahu-kālam (vyāpya)",
    "artha_en": "for a long time",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_158",
    "num": 158,
    "avyaya": "चिररात्राय",
    "iast": "cira-rātrāya",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "चिरकालम्, बहुकालम् (व्याप्य)",
    "artha_sa_iast": "cira-kālam, bahu-kālam (vyāpya)",
    "artha_en": "for a long time",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_159",
    "num": 159,
    "avyaya": "चिरात्",
    "iast": "cirāt",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "चिरकालम्, बहुकालम् (व्याप्य)",
    "artha_sa_iast": "cira-kālam, bahu-kālam (vyāpya)",
    "artha_en": "for a long time",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_160",
    "num": 160,
    "avyaya": "चिरस्य",
    "iast": "cirasya",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "चिरकालम्, बहुकालम् (व्याप्य)",
    "artha_sa_iast": "cira-kālam, bahu-kālam (vyāpya)",
    "artha_en": "for a long time",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_161",
    "num": 161,
    "avyaya": "चिरे",
    "iast": "cire",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "चिरकालम्, बहुकालम् (व्याप्य)",
    "artha_sa_iast": "cira-kālam, bahu-kālam (vyāpya)",
    "artha_en": "for a long time",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_162",
    "num": 162,
    "avyaya": "चेत्",
    "iast": "ced",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "यदि",
    "artha_sa_iast": "yadi",
    "artha_en": "if",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "अथ <u>चेत्</u>त्वमिमं धर्म्यं सङ्ग्रामं न करिष्यसि।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.33 (श्रीमद्भगवद्गीता २.३३)",
        "translation": "Now if (cet — postpositive conditional 'if') you will not engage in this righteous battle, you shall forfeit your duty."
      }
    ]
  },
  {
    "id": "avy_163",
    "num": 163,
    "avyaya": "जातु",
    "iast": "jātu",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "कदाचित्",
    "artha_sa_iast": "kadācit",
    "artha_en": "sometimes",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_164",
    "num": 164,
    "avyaya": "जोषम्",
    "iast": "joṣam",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "तूष्णीम्, सुखे च",
    "artha_sa_iast": "tūṣṇīm, sukhe ca",
    "artha_en": "silently; happily",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_165",
    "num": 165,
    "avyaya": "झटिति",
    "iast": "jhaṭiti",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "शीघ्रम्",
    "artha_sa_iast": "śīghram",
    "artha_en": "quickly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_166",
    "num": 166,
    "avyaya": "ततः",
    "iast": "tatas",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "तस्माद् धेतोः, तदनन्तरम्",
    "artha_sa_iast": "tasmād dhetoḥ, tad-anantaram",
    "artha_en": "therefore; after that, then",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>ततो</u> मां तत्त्वतो ज्ञात्वा विशते तदनन्तरम्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 18.55 (श्रीमद्भगवद्गीता १८.५५)",
        "translation": "Then / thereupon (tataḥ), truly knowing Me in essence, one enters into My supreme abode."
      }
    ]
  },
  {
    "id": "avy_167",
    "num": 167,
    "avyaya": "तत्र",
    "iast": "tatra",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "तस्मिन् स्थाने",
    "artha_sa_iast": "tasmin sthāne",
    "artha_en": "there",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "न <u>तत्र</u> सूर्यो भाति न चन्द्रतारकम्।",
        "source": "Śruti (श्रुतिः) · Kaṭha Upaniṣad 2.2.15 (कठोपनिषत् २.२.१५)",
        "translation": "There (tatra — in that supreme abode of Brahman) the sun does not shine, nor the moon nor stars."
      }
    ]
  },
  {
    "id": "avy_168",
    "num": 168,
    "avyaya": "तथा",
    "iast": "tathā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "तेन प्रकारेण",
    "artha_sa_iast": "tena prakāreṇa",
    "artha_en": "thus, in that way",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>तथा</u> शरीराणि विहाय जीर्णान्यन्यानि संयाति नवानि देही।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.22 (श्रीमद्भगवद्गीता २.२२)",
        "translation": "In the very same way (tathā — correlative of yathā), the embodied soul leaves worn-out bodies and enters new ones."
      }
    ]
  },
  {
    "id": "avy_169",
    "num": 169,
    "avyaya": "तथा हि",
    "iast": "tathā hi",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "दृष्टान्ततः",
    "artha_sa_iast": "dṛṣṭāntataḥ",
    "artha_en": "for example",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_170",
    "num": 170,
    "avyaya": "तत्",
    "iast": "tad",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "तस्मात्, तन्निमित्तम्",
    "artha_sa_iast": "tasmāt, tan-nimittam",
    "artha_en": "after that, then; therefore",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_171",
    "num": 171,
    "avyaya": "तदा",
    "iast": "tadā",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "तस्मिन् समये",
    "artha_sa_iast": "tasmin samaye",
    "artha_en": "then",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "यदा यदा हि धर्मस्य ग्लानिर्भवति भारत... <u>तदा</u>त्मानं सृजाम्यहम्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 4.7 (श्रीमद्भगवद्गीता ४.७)",
        "translation": "Whenever dharma declines, then (tadā — correlative of yadā) I manifest Myself."
      }
    ]
  },
  {
    "id": "avy_172",
    "num": 172,
    "avyaya": "तदानीम्",
    "iast": "tadānīm",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "तस्मिन् समये",
    "artha_sa_iast": "tasmin samaye",
    "artha_en": "then",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_173",
    "num": 173,
    "avyaya": "तर्हि",
    "iast": "tarhi",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "तदा, ततः",
    "artha_sa_iast": "tadā, tataḥ",
    "artha_en": "then; therefore",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_174",
    "num": 174,
    "avyaya": "तावत्",
    "iast": "tāvat",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "साकल्ये, वाक्यालङ्कारे, तत्परिमिते च",
    "artha_sa_iast": "sākalye, vākyālaṅkāre, tat- parimite ca",
    "artha_en": "(i) totality e.g yāvat dattam, tāvat bhuktam (“all that was given was eaten”) (ii) ornamentation of a sentence e.g itas tāvad āgamyatām (“first come here”), gaccha tāvat (“just go”), gatā tāvat (“she is indeed gone”), kas tāvad bhrama (“what is a bhrama, actually?”), saṁjñā tāvad dvi-vidhā, pūrvā avarā ca (“Saṁjñā is actually of two kinds: pūrvā and avarā”) (iii) measurement e.g so much, so many, so far, so long e.g tāvac chobate mūrkho yāvat kiñcin na bhāṣate (“so long a fool shines as long as he says nothing”)",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "यावानर्थ उदपाने... <u>तावा</u>न्सर्वेषु वेदेषु ब्राह्मणस्य विजानतः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.46 (श्रीमद्भगवद्गीता २.४६)",
        "translation": "As much purpose as a small pond serves when water floods everywhere, so much (tāvān / tāvat) do all ritual Vedas serve for an enlightened knower of Brahman."
      }
    ]
  },
  {
    "id": "avy_175",
    "num": 175,
    "avyaya": "तिरः",
    "iast": "tiras",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "अप्रकाशे, वक्रार्थे च",
    "artha_sa_iast": "aprakāśe, vakrārthe ca",
    "artha_en": "(i) (as a prefix) disappearance e.g tiro-bhāvaḥ (“disappearance”), tiras-kāraḥ (“concealment, disregard”). (ii) (as an adverb) indirectly, across",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_176",
    "num": 176,
    "avyaya": "तिर्यक्",
    "iast": "tiryak",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "वक्रार्थे, पार्श्वे च",
    "artha_sa_iast": "vakrārthe, pārśve ca",
    "artha_en": "indirectly, across; on the side",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_177",
    "num": 177,
    "avyaya": "तु",
    "iast": "tu",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "किन्तु, पुनः",
    "artha_sa_iast": "kintu, punaḥ",
    "artha_en": "but; also",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "मात्रास्पर्शास्<u>तु</u> कौन्तेय शीतोष्णसुखदुःखदाः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.14 (श्रीमद्भगवद्गीता २.१४)",
        "translation": "But / however (tu — postpositive particle), O Kaunteya, sensory contacts are temporary; endure them."
      }
    ]
  },
  {
    "id": "avy_178",
    "num": 178,
    "avyaya": "तूष्णीम्",
    "iast": "tūṣṇīm",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "मौनिनि, स्थिरे च",
    "artha_sa_iast": "maunini, sthire ca",
    "artha_en": "silent; fixed",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "न योत्स्य इति गोविन्दमुक्त्वा <u>तूष्णीं</u> बभूव ह।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.9 (श्रीमद्भगवद्गीता २.९)",
        "translation": "Saying 'I will not fight' to Govinda, Arjuna became completely silent (tūṣṇīm)."
      }
    ]
  },
  {
    "id": "avy_179",
    "num": 179,
    "avyaya": "त्रिः",
    "iast": "tris",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "वारत्रयम्",
    "artha_sa_iast": "vāra-trayam",
    "artha_en": "three times, thrice",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_180",
    "num": 180,
    "avyaya": "त्रेधा",
    "iast": "tredhā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "त्रिप्रकारेण",
    "artha_sa_iast": "tri-prakāreṇa",
    "artha_en": "in three ways, threefold",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_181",
    "num": 181,
    "avyaya": "त्रैधम्",
    "iast": "traidham",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "त्रिप्रकारेण",
    "artha_sa_iast": "tri-prakāreṇa",
    "artha_en": "in three ways, threefold",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_182",
    "num": 182,
    "avyaya": "दक्षिणतः",
    "iast": "dakṣiṇatas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "दक्षिणास्यां दिशि",
    "artha_sa_iast": "dakṣiṇāsyāṁ diśi",
    "artha_en": "to the south, on the south side",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_183",
    "num": 183,
    "avyaya": "दक्षिणात्",
    "iast": "dakṣiṇāt",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "दक्षिणास्यां दिशि",
    "artha_sa_iast": "dakṣiṇāsyāṁ diśi",
    "artha_en": "to the south, on the south side",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_184",
    "num": 184,
    "avyaya": "दक्षिणेन",
    "iast": "dakṣiṇena",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "दक्षिणास्यां दिशि",
    "artha_sa_iast": "dakṣiṇāsyāṁ diśi",
    "artha_en": "to the south, on the south side",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_185",
    "num": 185,
    "avyaya": "दण्डादण्डि",
    "iast": "daṇḍādaṇḍi",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "दण्डेन दण्डेनाक्रम्य यद् युद्धम्",
    "artha_sa_iast": "daṇḍena daṇḍenākramya yad yuddham",
    "artha_en": "club against club (in battle)",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_186",
    "num": 186,
    "avyaya": "दिवा",
    "iast": "divā",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "दिने",
    "artha_sa_iast": "dine",
    "artha_en": "during the day",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_187",
    "num": 187,
    "avyaya": "दिष्ट्या",
    "iast": "diṣṭyā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "भाग्येन",
    "artha_sa_iast": "bhāgyena",
    "artha_en": "by good fortune",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_188",
    "num": 188,
    "avyaya": "दुष्ठु",
    "iast": "duṣṭhu",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "कु, निन्दिते",
    "artha_sa_iast": "ku, nindite",
    "artha_en": "same as ku; badly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_189",
    "num": 189,
    "avyaya": "दैवात्",
    "iast": "daivāt",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "दैवक्रमेण",
    "artha_sa_iast": "daiva-krameṇa",
    "artha_en": "by destiny",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_190",
    "num": 190,
    "avyaya": "द्राक्",
    "iast": "drāk",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "शीघ्रम्",
    "artha_sa_iast": "śīghram",
    "artha_en": "quickly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_191",
    "num": 191,
    "avyaya": "द्विः",
    "iast": "dvis",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "द्विवारम्",
    "artha_sa_iast": "dvi-vāram",
    "artha_en": "two times, twice",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_192",
    "num": 192,
    "avyaya": "द्विधा",
    "iast": "dvidhā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "द्विवारम्, द्विप्रकारम्",
    "artha_sa_iast": "dvi-vāram, dvi-prakāram",
    "artha_en": "two times, twice; in two ways, twofold",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_193",
    "num": 193,
    "avyaya": "द्वेधा",
    "iast": "dvedhā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "द्विवारम्, द्विप्रकारम्",
    "artha_sa_iast": "dvi-vāram, dvi-prakāram",
    "artha_en": "two times, twice; in two ways, twofold",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_194",
    "num": 194,
    "avyaya": "धिक्",
    "iast": "dhik",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "निन्दायाम्",
    "artha_sa_iast": "nindāyām",
    "artha_en": "shame on, to hell with",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_195",
    "num": 195,
    "avyaya": "न",
    "iast": "na",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "निषेधे",
    "artha_sa_iast": "niṣedhe",
    "artha_en": "not",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>न</u>ैनं छिन्दन्ति शस्त्राणि <u>न</u>ैनं दहति पावकः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.23 (श्रीमद्भगवद्गीता २.२३)",
        "translation": "Weapons do not (na) cleave this soul, nor (na) does fire burn it."
      }
    ]
  },
  {
    "id": "avy_196",
    "num": 196,
    "avyaya": "नञ्",
    "iast": "nañ",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "निषेधे",
    "artha_sa_iast": "niṣedhe",
    "artha_en": "not",
    "panini_note": "Pāṇinian prasajya-pratiṣedha negation particle (नञ्); used independently as न.",
    "examples": []
  },
  {
    "id": "avy_197",
    "num": 197,
    "avyaya": "नक्तम्",
    "iast": "naktam",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "रात्रौ",
    "artha_sa_iast": "rātrau",
    "artha_en": "at night",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_198",
    "num": 198,
    "avyaya": "न चेत्",
    "iast": "na ced",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "तन् न सति",
    "artha_sa_iast": "tan na sati",
    "artha_en": "if not",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_199",
    "num": 199,
    "avyaya": "ननु",
    "iast": "nanu",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "प्रश्ने, अवधारणे, विरोधोक्तौ",
    "artha_sa_iast": "praśne, avadhāraṇe, virodhoktau",
    "artha_en": "particle of interrogation, translatable as “is he not? are you not? am I not? etc.”; particle of restriction which is used for emphasis, sometimes translatable as “only”; particle of objection i.e but, well",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>ननु</u> ब्रह्मणो जगत्कारणत्वमुक्तम्।",
        "source": "Brahma Sūtra (ब्रह्मसूत्रम्) · Brahma Sūtra Bhāṣya Tradition (ब्रह्मसूत्रभाष्यम्)",
        "translation": "In Vedānta commentaries, nanu ('surely / is it not so that...?') introduces a sharp logical question or objection."
      }
    ]
  },
  {
    "id": "avy_200",
    "num": 200,
    "avyaya": "नमः",
    "iast": "namas",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "नमस्कारे, प्रणामे च",
    "artha_sa_iast": "namas-kāre, praṇāme ca",
    "artha_en": "reverence, respect; obeisance, prostration",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>नम</u>ो भगवते वासुदेवाय।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 1.1.1 (Invocation) (श्रीमद्भागवतम् १.१.१)",
        "translation": "Reverent obeisances (namaḥ — governs dative by Pāṇini 2.3.16 नमःस्वस्तिस्वाहास्वधालंवषड्योगाच्च) unto Lord Vāsudeva."
      }
    ]
  },
  {
    "id": "avy_201",
    "num": 201,
    "avyaya": "नवधा",
    "iast": "navadhā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "नवप्रकारेण",
    "artha_sa_iast": "nava-prakāreṇa",
    "artha_en": "in nine ways, ninefold",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_202",
    "num": 202,
    "avyaya": "नवशः",
    "iast": "navaśas",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "नवभिर् नवभिः",
    "artha_sa_iast": "navabhir navabhiḥ",
    "artha_en": "by groups of nine",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_203",
    "num": 203,
    "avyaya": "न हि",
    "iast": "na hi",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "निषेधे",
    "artha_sa_iast": "niṣedhe",
    "artha_en": "not",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_204",
    "num": 204,
    "avyaya": "ना",
    "iast": "nā",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "निषेधे",
    "artha_sa_iast": "niṣedhe",
    "artha_en": "not",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_205",
    "num": 205,
    "avyaya": "नाना",
    "iast": "nānā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "बहुविधेषु",
    "artha_sa_iast": "bahu-vidheṣu",
    "artha_en": "in many ways, variously",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_206",
    "num": 206,
    "avyaya": "नाम",
    "iast": "nāma",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "आख्यायाम्, सम्भावनायाम्, प्रकाश्ये च",
    "artha_sa_iast": "ākhyāyām, sambhāvanāyām, prakāśye ca",
    "artha_en": "named; surely, indeed, possibly, granted",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_207",
    "num": 207,
    "avyaya": "नास्ति",
    "iast": "nāsti",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "न भवतीत्य् अर्थे",
    "artha_sa_iast": "na bhavatīty arthe",
    "artha_en": "there is not",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_208",
    "num": 208,
    "avyaya": "निकषा",
    "iast": "nikaṣā",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "निकटे",
    "artha_sa_iast": "nikaṭe",
    "artha_en": "near",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_209",
    "num": 209,
    "avyaya": "नितराम्",
    "iast": "nitarām",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "अवश्यम्, अत्यन्तम्",
    "artha_sa_iast": "avaśyam, atyantam",
    "artha_en": "certainly, necessarily; extremely",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_210",
    "num": 210,
    "avyaya": "नित्यदा",
    "iast": "nityadā",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "सर्वदा",
    "artha_sa_iast": "sarvadā",
    "artha_en": "always",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_211",
    "num": 211,
    "avyaya": "नीचकैः",
    "iast": "nīcakais",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "क्षुद्रे, स्वल्पे, निम्ने",
    "artha_sa_iast": "kṣudre, sv-alpe, nimne",
    "artha_en": "insignificantly; softly; below",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_212",
    "num": 212,
    "avyaya": "नीचैः",
    "iast": "nīcais",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "क्षुद्रे, स्वल्पे, निम्ने",
    "artha_sa_iast": "kṣudre, sv-alpe, nimne",
    "artha_en": "insignificantly; softly; below",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_213",
    "num": 213,
    "avyaya": "नु",
    "iast": "nu",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "सन्देहे वा अनिश्चये",
    "artha_sa_iast": "sandehe vā aniścaye",
    "artha_en": "particle of doubt or uncertainty",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_214",
    "num": 214,
    "avyaya": "नूनम्",
    "iast": "nūnam",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "निश्चये, वितर्के च",
    "artha_sa_iast": "niścaye, vitarke ca",
    "artha_en": "certainly, particle of conjecture",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_215",
    "num": 215,
    "avyaya": "नो",
    "iast": "no",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "निषेधे, न",
    "artha_sa_iast": "niṣedhe, na",
    "artha_en": "and not; not",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_216",
    "num": 216,
    "avyaya": "नो चेत्",
    "iast": "no ced",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "तन् न सति",
    "artha_sa_iast": "tan na sati",
    "artha_en": "if not",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_217",
    "num": 217,
    "avyaya": "न्यक्",
    "iast": "nyak",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "नीचे, घृण्ये च",
    "artha_sa_iast": "nīce, ghṛṇye ca",
    "artha_en": "downwards, humbly; vilely",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_218",
    "num": 218,
    "avyaya": "पञ्चधा",
    "iast": "pañcadhā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "पञ्चभिः प्रकारैः",
    "artha_sa_iast": "pañcabhiḥ prakāraiḥ",
    "artha_en": "in five ways, fivefold",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_219",
    "num": 219,
    "avyaya": "परम्",
    "iast": "param",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "केवलम्, अनन्तरम्",
    "artha_sa_iast": "kevalam, anantaram",
    "artha_en": "but; after",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_220",
    "num": 220,
    "avyaya": "परश्वः",
    "iast": "para-śvas",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "आगामिनि तृतीयदिने",
    "artha_sa_iast": "āgāmini tṛtīya-dine",
    "artha_en": "on the day after tomorrow",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_221",
    "num": 221,
    "avyaya": "परःश्वः",
    "iast": "paraḥ-śvas",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "आगामिनि तृतीयदिने",
    "artha_sa_iast": "āgāmini tṛtīya-dine",
    "artha_en": "on the day after tomorrow",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_222",
    "num": 222,
    "avyaya": "पराक्",
    "iast": "parāk",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "वक्रे, कुटिले च",
    "artha_sa_iast": "vakre, kuṭile ca",
    "artha_en": "indirectly, across; crookedly, dishonestly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_223",
    "num": 223,
    "avyaya": "परारि",
    "iast": "parāri",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "गतवत्सरात् पूर्वम्",
    "artha_sa_iast": "gata-vatsarāt pūrvam",
    "artha_en": "before last year",
    "panini_note": "Pāṇini 5.3.22 (सद्यःपरुत्परार्यैषमः...): standard form is परारि (parāri); source PDF prints 'parāsi'.",
    "examples": []
  },
  {
    "id": "avy_224",
    "num": 224,
    "avyaya": "परितः",
    "iast": "paritas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "चतुर्दिक्षु",
    "artha_sa_iast": "catur-dikṣu",
    "artha_en": "all around, in all four directions",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_225",
    "num": 225,
    "avyaya": "परुत्",
    "iast": "parut",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "गतवत्सरे",
    "artha_sa_iast": "gata-vatsare",
    "artha_en": "last year",
    "panini_note": "Pāṇini 5.3.22: परुत् means गतवत्सरे ('last year'); source PDF mistakenly prints 'para-dine / tomorrow'.",
    "examples": []
  },
  {
    "id": "avy_226",
    "num": 226,
    "avyaya": "परेद्यवि",
    "iast": "paredyavi",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "परदिने",
    "artha_sa_iast": "para-dine",
    "artha_en": "tomorrow",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_227",
    "num": 227,
    "avyaya": "परेद्युः",
    "iast": "paredyus",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "परदिने",
    "artha_sa_iast": "para-dine",
    "artha_en": "tomorrow",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_228",
    "num": 228,
    "avyaya": "पश्चात्",
    "iast": "paścāt",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "परे, पश्चिमे च",
    "artha_sa_iast": "pare, paścime ca",
    "artha_en": "after; westward, backwards",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_229",
    "num": 229,
    "avyaya": "पुनः पुनः",
    "iast": "punaḥ punar",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "वारं वारम्, पुनः पुनः",
    "artha_sa_iast": "vāraṁ vāram, punaḥ punaḥ",
    "artha_en": "time and time again; again and again",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_230",
    "num": 230,
    "avyaya": "पुनः (पुनर्)",
    "iast": "punar",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "पुनः, अप्रथमे",
    "artha_sa_iast": "punaḥ, aprathame",
    "artha_en": "furthermore; again",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "मामुपेत्य <u>पुन</u>र्जन्म दुःखालयमशाश्वतम्। नाप्नुवन्ति महात्मानः॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 8.15 (श्रीमद्भगवद्गीता ८.१५)",
        "translation": "Having attained Me, great souls do not take birth again (punar — r-ending avyaya)."
      }
    ]
  },
  {
    "id": "avy_231",
    "num": 231,
    "avyaya": "पुरतः",
    "iast": "puratas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "सम्मुखे",
    "artha_sa_iast": "sammukhe",
    "artha_en": "in front",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_232",
    "num": 232,
    "avyaya": "पुरः",
    "iast": "puras",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "पूर्वस्यां दिशि, प्रथमे, सम्मुखे",
    "artha_sa_iast": "pūrvasyāṁ diśi, prathame, sammukhe",
    "artha_en": "eastward; first; in front",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_233",
    "num": 233,
    "avyaya": "पुरस्तात्",
    "iast": "purastāt",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "पूर्वस्यां दिशि, प्रथमे, सम्मुखे",
    "artha_sa_iast": "pūrvasyāṁ diśi, prathame, sammukhe",
    "artha_en": "eastward; first; in front",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_234",
    "num": 234,
    "avyaya": "पुरा",
    "iast": "purā",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "पूर्वस्मिन् काले, निकटे च",
    "artha_sa_iast": "pūrvasmin kāle, nikaṭe ca",
    "artha_en": "previously; soon",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "लोकेऽस्मिन्द्विविधा निष्ठा <u>पुरा</u> प्रोक्ता मयानघ।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 3.3 (श्रीमद्भगवद्गीता ३.३)",
        "translation": "Formerly / of old (purā), O sinless Arjuna, I declared a twofold spiritual path in this world."
      }
    ]
  },
  {
    "id": "avy_235",
    "num": 235,
    "avyaya": "पूर्वेण",
    "iast": "pūrveṇa",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "पूर्वस्यां दिशि, पूर्वकाले च",
    "artha_sa_iast": "pūrvasyāṁ diśi, pūrva-kāle ca",
    "artha_en": "eastward; previously",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_236",
    "num": 236,
    "avyaya": "पूर्वेद्युः",
    "iast": "pūrvedyus",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "पूर्वदिने",
    "artha_sa_iast": "pūrva-dine",
    "artha_en": "yesterday",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_237",
    "num": 237,
    "avyaya": "पृथक्",
    "iast": "pṛthak",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "भिन्ने",
    "artha_sa_iast": "bhinne",
    "artha_en": "separately",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>पृथक्</u>त्वेन तु यज्ज्ञानं नानाभावान्<u>पृथग्</u>विधान्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 18.21 (श्रीमद्भगवद्गीता १८.२१)",
        "translation": "That knowledge which sees separate (pṛthak) independent realities in different beings is rājasika."
      }
    ]
  },
  {
    "id": "avy_238",
    "num": 238,
    "avyaya": "पृष्ठतः",
    "iast": "pṛṣṭhatas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "पश्चाद्भागे",
    "artha_sa_iast": "paścād-bhāge",
    "artha_en": "behind, on the back",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_239",
    "num": 239,
    "avyaya": "प्रकामम्",
    "iast": "prakāmam",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "यथेष्टम्, यथेच्छम्",
    "artha_sa_iast": "yatheṣṭam, yatheccham",
    "artha_en": "as desired; according to one’s will",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_240",
    "num": 240,
    "avyaya": "प्रगे",
    "iast": "prage",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "प्रत्यूषे",
    "artha_sa_iast": "praty-ūṣe",
    "artha_en": "at dawn",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_241",
    "num": 241,
    "avyaya": "प्रत्यक्",
    "iast": "pratyak",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "पश्चात्, पूर्वे, पश्चिमे",
    "artha_sa_iast": "paścāt, pūrve, paścime",
    "artha_en": "after, before, westward, backwards",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_242",
    "num": 242,
    "avyaya": "प्रत्यहम्",
    "iast": "pratyaham",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "प्रतिदिनम्",
    "artha_sa_iast": "prati-dinam",
    "artha_en": "everyday",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_243",
    "num": 243,
    "avyaya": "प्रत्युत",
    "iast": "pratyuta",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "वैपरीत्ये",
    "artha_sa_iast": "vaiparītye",
    "artha_en": "on the contrary, rather",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_244",
    "num": 244,
    "avyaya": "प्रसह्य",
    "iast": "prasahya",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "हठात्, बलपूर्वकम्",
    "artha_sa_iast": "haṭhāt, bala-pūrvakam",
    "artha_en": "necessarily; forcibly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_245",
    "num": 245,
    "avyaya": "प्राक्",
    "iast": "prāk",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "पूर्वम्",
    "artha_sa_iast": "pūrvam",
    "artha_en": "previously",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_246",
    "num": 246,
    "avyaya": "प्रातः (प्रातर्)",
    "iast": "prātar",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "प्रभाते",
    "artha_sa_iast": "prabhāte",
    "artha_en": "in the morning",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_247",
    "num": 247,
    "avyaya": "प्रादुः (प्रादुर्)",
    "iast": "prādur",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "व्यक्तार्थे",
    "artha_sa_iast": "vyaktārthe",
    "artha_en": "manifest",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_248",
    "num": 248,
    "avyaya": "प्राध्वम्",
    "iast": "prādhvam",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "आनुकूल्ये",
    "artha_sa_iast": "ānukūlye",
    "artha_en": "favorably",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_249",
    "num": 249,
    "avyaya": "प्रायशः",
    "iast": "prāyaśas",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "बाहुल्यरूपेण",
    "artha_sa_iast": "bāhulya-rūpeṇa",
    "artha_en": "generally",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_250",
    "num": 250,
    "avyaya": "प्रायः",
    "iast": "prāyas",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "बाहुल्येन",
    "artha_sa_iast": "bāhulyena",
    "artha_en": "generally",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_251",
    "num": 251,
    "avyaya": "प्राह्णे",
    "iast": "prāhṇe",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "प्रभाते",
    "artha_sa_iast": "prabhāte",
    "artha_en": "in the morning",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_252",
    "num": 252,
    "avyaya": "प्रेत्य",
    "iast": "pretya",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "परलोके, परकाले च",
    "artha_sa_iast": "para-loke, para-kāle ca",
    "artha_en": "in the other world; at the time of death",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_253",
    "num": 253,
    "avyaya": "फट्",
    "iast": "phaṭ",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "मन्त्रांशविशेषे, अस्त्रमन्त्रे, अनुकारशब्दे च",
    "artha_sa_iast": "mantrāṁśa-viśeṣe, astra-mantre, anukāra-śabde ca",
    "artha_en": "special syllable of a mantra; a weapon mantra; an imitative word",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_254",
    "num": 254,
    "avyaya": "बत",
    "iast": "bata",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "खेदे, विस्मये, हर्षे च",
    "artha_sa_iast": "khede, vismaye, harṣe ca",
    "artha_en": "an interjection of grief, wonder, or joy",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_255",
    "num": 255,
    "avyaya": "बहिः",
    "iast": "bahis",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "बहिर्भागे",
    "artha_sa_iast": "bahir-bhāge",
    "artha_en": "outside, externally",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "स्पर्शान्कृत्वा <u>बहि</u>र्बाह्यान्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 5.27 (श्रीमद्भगवद्गीता ५.२७)",
        "translation": "Shutting out (bahiḥ — outside) external sense contacts and steadying the gaze between the eyebrows."
      }
    ]
  },
  {
    "id": "avy_256",
    "num": 256,
    "avyaya": "बहुशः",
    "iast": "bahuśas",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "बहुरूपेण, बाहुल्यरूपेण च",
    "artha_sa_iast": "bahu-rūpeṇa, bāhulya-rūpeṇa ca",
    "artha_en": "abundantly, repeatedly; generally",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_257",
    "num": 257,
    "avyaya": "बाढम्",
    "iast": "bāḍham",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "स्वीकारे",
    "artha_sa_iast": "svī-kāre",
    "artha_en": "yes, certainly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_258",
    "num": 258,
    "avyaya": "भगोः",
    "iast": "bhagos",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने",
    "artha_sa_iast": "sambodhane",
    "artha_en": "O fortunate one",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_259",
    "num": 259,
    "avyaya": "भूयः",
    "iast": "bhūyas",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "बाहुल्येन, वारं वारम्",
    "artha_sa_iast": "bāhulyena, vāraṁ vāram",
    "artha_en": "exceedingly; again",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>भूय</u> एव महाबाहो शृणु मे परमं वचः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 10.1 (श्रीमद्भगवद्गीता १०.१)",
        "translation": "Once again / further (bhūyaḥ), O mighty-armed Arjuna, hear My supreme word."
      }
    ]
  },
  {
    "id": "avy_260",
    "num": 260,
    "avyaya": "भूरि",
    "iast": "bhūri",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "बहुलम्, बहु",
    "artha_sa_iast": "bahulam, bahu",
    "artha_en": "frequently; abundantly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_261",
    "num": 261,
    "avyaya": "भूरिशः",
    "iast": "bhūriśas",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "बहुवारम्, बहुशः",
    "artha_sa_iast": "bahu-vāram, bahuśaḥ",
    "artha_en": "frequently; generally",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_262",
    "num": 262,
    "avyaya": "भृशम्",
    "iast": "bhṛśam",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "अतिशयम्, बहुवारम्",
    "artha_sa_iast": "atiśayam, bahu-vāram",
    "artha_en": "exceedingly; frequently",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_263",
    "num": 263,
    "avyaya": "भो",
    "iast": "bho",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने",
    "artha_sa_iast": "sambodhane",
    "artha_en": "vocative of respect",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_264",
    "num": 264,
    "avyaya": "भोः",
    "iast": "bhos",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने",
    "artha_sa_iast": "sambodhane",
    "artha_en": "vocative of respect",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_265",
    "num": 265,
    "avyaya": "मङ्क्षु",
    "iast": "maṅkṣu",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "शीघ्रम्, अतिशयम् च",
    "artha_sa_iast": "śīghram, atiśayam ca",
    "artha_en": "quickly; exceedingly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_266",
    "num": 266,
    "avyaya": "मत्",
    "iast": "mat",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "मदीयार्थे",
    "artha_sa_iast": "madīyārthe",
    "artha_en": "my, mine",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_267",
    "num": 267,
    "avyaya": "मनाक्",
    "iast": "manāk",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "ईषत्",
    "artha_sa_iast": "īṣat",
    "artha_en": "slightly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_268",
    "num": 268,
    "avyaya": "मम",
    "iast": "mama",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "ममतायाम्",
    "artha_sa_iast": "mamatāyām",
    "artha_en": "my, mine",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_269",
    "num": 269,
    "avyaya": "मा",
    "iast": "mā",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "निषेधे, निन्दायां च",
    "artha_sa_iast": "niṣedhe, nindāyāṁ ca",
    "artha_en": "particle of prohibition or criticism, translatable as “don’t” e.g mā gamaḥ (“don’t go”)",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "कर्मण्येवाधिकारस्ते <u>मा</u> फलेषु कदाचन।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.47 (श्रीमद्भगवद्गीता २.४७)",
        "translation": "Never (mā — particle of prohibition) claim entitlement to the fruits of action."
      },
      {
        "quote_html": "अहं त्वा सर्वपापेभ्यो मोक्षयिष्यामि <u>मा</u> शुचः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 18.66 (श्रीमद्भगवद्गीता १८.६६)",
        "translation": "Do not (mā + unaugmented aorist) grieve!"
      }
    ]
  },
  {
    "id": "avy_270",
    "num": 270,
    "avyaya": "मिथः",
    "iast": "mithas",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "परस्परम्, रहसि च",
    "artha_sa_iast": "parasparam, rahasi ca",
    "artha_en": "mutually; secretly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_271",
    "num": 271,
    "avyaya": "मिथ्या",
    "iast": "mithyā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "निष्फले, असत्ये च",
    "artha_sa_iast": "niṣphale, asatye ca",
    "artha_en": "uselessly; falsely",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_272",
    "num": 272,
    "avyaya": "मुधा",
    "iast": "mudhā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "वृथा, निष्फले च",
    "artha_sa_iast": "vṛthā, niṣphale ca",
    "artha_en": "falsely; uselessly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_273",
    "num": 273,
    "avyaya": "मुहुः (मुहुर्)",
    "iast": "muhur",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "वारं वारम्",
    "artha_sa_iast": "vāraṁ vāram",
    "artha_en": "again and again",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "पिबत भागवतं रसमालयं <u>मुहु</u>रहो रसिका भुवि भावुकाः।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 1.1.3 (श्रीमद्भागवतम् १.१.३)",
        "translation": "Drink again and again (muhuḥ — r-ending avyaya) this nectar of the Śrīmad Bhāgavatam!"
      }
    ]
  },
  {
    "id": "avy_274",
    "num": 274,
    "avyaya": "मृषा",
    "iast": "mṛṣā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "मिथ्या",
    "artha_sa_iast": "mithyā",
    "artha_en": "uselessly; falsely",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_275",
    "num": 275,
    "avyaya": "यतः",
    "iast": "yatas",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "यस्माद् धेतोः, यथाविधे च",
    "artha_sa_iast": "yasmād dhetoḥ, yathā-vidhe ca",
    "artha_en": "since, because; that, in order that",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_276",
    "num": 276,
    "avyaya": "यत्र",
    "iast": "yatra",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "यस्मिन् स्थाने",
    "artha_sa_iast": "yasmin sthāne",
    "artha_en": "where",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>यत्र</u> योगेश्वरः कृष्णो <u>यत्र</u> पार्थो धनुर्धरः। तत्र श्रीर्विजयो भूतिर्ध्रुवा नीतिर्मतिर्मम॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 18.78 (श्रीमद्भगवद्गीता १८.७८)",
        "translation": "Wherever (yatra) is Kṛṣṇa, Lord of Yoga, and wherever (yatra) is Arjuna the archer—there surely abide fortune, victory, and righteousness."
      }
    ]
  },
  {
    "id": "avy_277",
    "num": 277,
    "avyaya": "यथा",
    "iast": "yathā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "येन प्रकारेण, सत्ये, अनतिक्रमे च",
    "artha_sa_iast": "yena prakāreṇa, satye, anatikrame ca",
    "artha_en": "in which way, as, how e.g yathā brahma tathāpnoti nibodha me (“hear from me how he reaches Brahman”); properly, correctly; in accordance with e.g yathā-śakti (“according to one’s ability”).",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "ये <u>यथा</u> मां प्रपद्यन्ते तांस्तथैव भजाम्यहम्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 4.11 (श्रीमद्भगवद्गीता ४.११)",
        "translation": "In whatever way (yathā) people surrender unto Me, in that very way I reciprocate with them."
      }
    ]
  },
  {
    "id": "avy_278",
    "num": 278,
    "avyaya": "यथातथम्",
    "iast": "yathā-tatham",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "यथायोग्यम्, यथार्थे च",
    "artha_sa_iast": "yathā-yogyam, yathārthe ca",
    "artha_en": "properly; in accordance with the truth, exactly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_279",
    "num": 279,
    "avyaya": "यथायथम्",
    "iast": "yathā-yatham",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "यथायोग्यम्, यथार्थे च",
    "artha_sa_iast": "yathā-yogyam, yathārthe ca",
    "artha_en": "properly; in accordance with the truth, exactly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_280",
    "num": 280,
    "avyaya": "यथार्हम्",
    "iast": "yathārham",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "यथायोग्यम्, यथार्थे च",
    "artha_sa_iast": "yathā-yogyam, yathārthe ca",
    "artha_en": "properly; in accordance with the truth, exactly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_281",
    "num": 281,
    "avyaya": "यथावत्",
    "iast": "yathā-vat",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "यथायोग्यम्, यथार्थे च",
    "artha_sa_iast": "yathā-yogyam, yathārthe ca",
    "artha_en": "properly; in accordance with the truth, exactly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_282",
    "num": 282,
    "avyaya": "यथास्वम्",
    "iast": "yathā-svam",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "यथायोग्यम्, यथार्थे च",
    "artha_sa_iast": "yathā-yogyam, yathārthe ca",
    "artha_en": "properly; in accordance with the truth, exactly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_283",
    "num": 283,
    "avyaya": "यत्",
    "iast": "yad",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "यस्माद् धेतोः, यथाविधे च",
    "artha_sa_iast": "yasmād dhetoḥ, yathā-vidhe ca",
    "artha_en": "since, because; that, so that e.g kiṁ yan na vetsi tvam (“how is it that you do not know?”) kiṁ śakyaṁ kartuṁ yan na krudhyate nṛpaḥ (“what can be done in order that the king will not be angry”)",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_284",
    "num": 284,
    "avyaya": "यदा",
    "iast": "yadā",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "यस्मिन् समये",
    "artha_sa_iast": "yasmin samaye",
    "artha_en": "when",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>यदा</u> <u>यदा</u> हि धर्मस्य ग्लानिर्भवति भारत।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 4.7 (श्रीमद्भगवद्गीता ४.७)",
        "translation": "Whenever (yadā yadā) there is a decline in dharma, O Bhārata, I manifest Myself."
      }
    ]
  },
  {
    "id": "avy_285",
    "num": 285,
    "avyaya": "यदि",
    "iast": "yadi",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "सम्भावनायाम्",
    "artha_sa_iast": "sambhāvanāyām",
    "artha_en": "if",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>यदि</u> ह्यहं न वर्तेयं जातु कर्मण्यतन्द्रितः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 3.23 (श्रीमद्भगवद्गीता ३.२३)",
        "translation": "For if (yadi) I were ever to cease acting tirelessly, humanity would follow My path everywhere."
      }
    ]
  },
  {
    "id": "avy_286",
    "num": 286,
    "avyaya": "यावत्",
    "iast": "yāvat",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "साकल्ये, परिमाणे, पर्यन्ते च",
    "artha_sa_iast": "sākalye, parimāṇe, paryante ca",
    "artha_en": "(i) totality e.g yāvat dattam, tāvat bhuktam (“all that was given was eaten”) (ii) measurement e.g as much, as many, as far as, as long as (while) (iii) limit e.g up to, until e.g sarpa-vivaraṁ yāvat (“up to the serpent’s hole”), sūryodayaṁ yāvat (“until sunrise”)",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_287",
    "num": 287,
    "avyaya": "युगपत्",
    "iast": "yugapat",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "एककालिकम्",
    "artha_sa_iast": "eka-kālikam",
    "artha_en": "simultaneously",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_288",
    "num": 288,
    "avyaya": "रहः",
    "iast": "rahas",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "निर्जने",
    "artha_sa_iast": "nirjane",
    "artha_en": "in seclusion, secretly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_289",
    "num": 289,
    "avyaya": "रे",
    "iast": "re",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने",
    "artha_sa_iast": "sambodhane",
    "artha_en": "vocative",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_290",
    "num": 290,
    "avyaya": "वरम्",
    "iast": "varam",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "उत्कृष्टे",
    "artha_sa_iast": "utkṛṣṭe",
    "artha_en": "better e.g varaṁ gacchāmi (“it is better that I go”)",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_291",
    "num": 291,
    "avyaya": "वषट्",
    "iast": "vaṣaṭ",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "आहुतिमन्त्रे",
    "artha_sa_iast": "āhuti-mantre",
    "artha_en": "a mantra for offering oblations",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_292",
    "num": 292,
    "avyaya": "वौषट्",
    "iast": "vauṣaṭ",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "आहुतिमन्त्रे",
    "artha_sa_iast": "āhuti-mantre",
    "artha_en": "a mantra for offering oblations",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_293",
    "num": 293,
    "avyaya": "वा",
    "iast": "vā",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "विकल्पे, वितर्के, समुच्चये, उपमायाम्, वाक्यपूरणे च",
    "artha_sa_iast": "vikalpe, vitarke, samuccaye, upamāyām, vākya-pūraṇe ca",
    "artha_en": "or; perhaps e.g kiṁ vā śakuntalety asya mātur ākhyā (“is his mother’s name perhaps Śakuntalā?”); and; as, like e.g hṛṣṭo garjati cātidarpita-balo duryodhano vā śikhī (“Duryodhana, thrilled and proud as a peacock of his strength, roars”); sometimes merely used as an expletive",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_294",
    "num": 294,
    "avyaya": "विधिवत्",
    "iast": "vidhi-vat",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "यथाविधि",
    "artha_sa_iast": "yathā-vidhi",
    "artha_en": "according to the rules",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_295",
    "num": 295,
    "avyaya": "विना",
    "iast": "vinā",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "व्यतिरेकेण",
    "artha_sa_iast": "vyatirekeṇa",
    "artha_en": "except",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_296",
    "num": 296,
    "avyaya": "विश्वक्",
    "iast": "viśvak",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "सर्वत्र, सर्वव्यापिनि",
    "artha_sa_iast": "sarvatra, sarva-vyāpini",
    "artha_en": "everywhere; all-pervading",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_297",
    "num": 297,
    "avyaya": "विष्वक्",
    "iast": "viṣvak",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "सर्वत्र, सर्वव्यापिनि",
    "artha_sa_iast": "sarvatra, sarva-vyāpini",
    "artha_en": "everywhere; all-pervading",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_298",
    "num": 298,
    "avyaya": "वृथा",
    "iast": "vṛthā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "अकारणम्",
    "artha_sa_iast": "akāraṇam",
    "artha_en": "uselessly; falsely",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_299",
    "num": 299,
    "avyaya": "शनैः",
    "iast": "śanais",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "क्रमशः, अल्पे अल्पे च",
    "artha_sa_iast": "kramaśaḥ, alpe alpe ca",
    "artha_en": "gradually; little by little",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>शनैः</u> <u>शनै</u>रुपरमेद्बुद्ध्या धृतिगृहीतया।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 6.25 (श्रीमद्भगवद्गीता ६.२५)",
        "translation": "Little by little, gradually (śanaiḥ śanaiḥ), one should attain quietude through a steadfast intellect."
      }
    ]
  },
  {
    "id": "avy_300",
    "num": 300,
    "avyaya": "शश्वत्",
    "iast": "śaśvat",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "निरन्तरम्, वारं वारम्",
    "artha_sa_iast": "nirantaram, vāraṁ vāram",
    "artha_en": "always; again and again",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_301",
    "num": 301,
    "avyaya": "शान्तम्",
    "iast": "śāntam",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "निवृत्तम्, वारितम्",
    "artha_sa_iast": "nivṛttam, vāritam",
    "artha_en": "ceased; forbidden, translatable as “heaven forbid” or “may there be no”",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_302",
    "num": 302,
    "avyaya": "श्रत्",
    "iast": "śrad",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "श्रद्धायाम्",
    "artha_sa_iast": "śraddhāyām",
    "artha_en": "faith",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_303",
    "num": 303,
    "avyaya": "श्वः",
    "iast": "śvas",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "आगामिदिने",
    "artha_sa_iast": "āgāmi-dine",
    "artha_en": "tomorrow",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_304",
    "num": 304,
    "avyaya": "संवत्",
    "iast": "saṁvat",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "वत्सरे",
    "artha_sa_iast": "vatsare",
    "artha_en": "year, in the year",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_305",
    "num": 305,
    "avyaya": "सकृत्",
    "iast": "sakṛt",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "एकवारम्",
    "artha_sa_iast": "eka-vāram",
    "artha_en": "once",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_306",
    "num": 306,
    "avyaya": "सत्रा",
    "iast": "satrā",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "सहितम्",
    "artha_sa_iast": "sahitam",
    "artha_en": "together with",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_307",
    "num": 307,
    "avyaya": "सदा",
    "iast": "sadā",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "सर्वदा",
    "artha_sa_iast": "sarvadā",
    "artha_en": "always",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>सदा</u> तद्भावभावितः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 8.6 (श्रीमद्भगवद्गीता ८.६)",
        "translation": "Whatever state of being one remembers at the end of life, being ever (sadā) absorbed in that thought, that alone one attains."
      }
    ]
  },
  {
    "id": "avy_308",
    "num": 308,
    "avyaya": "सद्यः",
    "iast": "sadyas",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "तत्क्षणे",
    "artha_sa_iast": "tat-kṣaṇe",
    "artha_en": "immediately",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_309",
    "num": 309,
    "avyaya": "सपदि",
    "iast": "sapadi",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "शीघ्रम्, सहार्थे च",
    "artha_sa_iast": "śīghram, sahārthe ca",
    "artha_en": "quickly; immediately",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_310",
    "num": 310,
    "avyaya": "समन्ततः",
    "iast": "samantatas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "सर्वतः",
    "artha_sa_iast": "sarvataḥ",
    "artha_en": "all around, everywhere",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_311",
    "num": 311,
    "avyaya": "समन्तात्",
    "iast": "samantāt",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "चतुर्दिक्षु, सर्वतः",
    "artha_sa_iast": "catur-dikṣu, sarvataḥ",
    "artha_en": "in all four directionss; everywhere",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_312",
    "num": 312,
    "avyaya": "समम्",
    "iast": "samam",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "सह, एकधा",
    "artha_sa_iast": "saha, ekadhā",
    "artha_en": "together with; in the same way",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_313",
    "num": 313,
    "avyaya": "समया",
    "iast": "samayā",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "समीपे",
    "artha_sa_iast": "samīpe",
    "artha_en": "near",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_314",
    "num": 314,
    "avyaya": "समुपयोषम्",
    "iast": "samupayoṣam",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "हर्षे, भाग्ये च",
    "artha_sa_iast": "harṣe, bhāgye ca",
    "artha_en": "happily; entirely according to one’s wish",
    "panini_note": "Variant of Pāṇinian/Amara-kośa समुपजोषम् (samupajoṣam).",
    "examples": []
  },
  {
    "id": "avy_315",
    "num": 315,
    "avyaya": "सम्प्रति",
    "iast": "samprati",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "अधुना",
    "artha_sa_iast": "adhunā",
    "artha_en": "now",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_316",
    "num": 316,
    "avyaya": "सम्यक्",
    "iast": "samyak",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "सत्यम्, सर्वतोभावेन, साकल्येन",
    "artha_sa_iast": "satyam, sarvato-bhāvena, sākalyena",
    "artha_en": "truly, properly; thoroughly; completely",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_317",
    "num": 317,
    "avyaya": "सर्वतः",
    "iast": "sarvatas",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "सर्वप्रकारेण, सर्वस्यां दिशि",
    "artha_sa_iast": "sarva-prakāreṇa, sarvasyāṁ diśi",
    "artha_en": "in all ways; everywhere, in all directions",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_318",
    "num": 318,
    "avyaya": "सर्वत्र",
    "iast": "sarvatra",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "सर्वस्थाने",
    "artha_sa_iast": "sarva-sthāne",
    "artha_en": "everywhere",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "यो मां पश्यति <u>सर्वत्र</u> सर्वं च मयि पश्यति।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 6.30 (श्रीमद्भगवद्गीता ६.३०)",
        "translation": "For one who sees Me everywhere (sarvatra) and sees everything in Me, I am never lost."
      }
    ]
  },
  {
    "id": "avy_319",
    "num": 319,
    "avyaya": "सर्वथा",
    "iast": "sarvathā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "सर्वप्रकारेण",
    "artha_sa_iast": "sarva-prakāreṇa",
    "artha_en": "in all ways",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_320",
    "num": 320,
    "avyaya": "सर्वदा",
    "iast": "sarvadā",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "सर्वस्मिन् समये",
    "artha_sa_iast": "sarvasmin samaye",
    "artha_en": "always",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_321",
    "num": 321,
    "avyaya": "सह",
    "iast": "saha",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "समम्",
    "artha_sa_iast": "samam",
    "artha_en": "together with",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>सह</u> नाववतु। <u>सह</u> नौ भुनक्तु। <u>सह</u> वीर्यं करवावहै।",
        "source": "Śruti (श्रुतिः) · Taittirīya Upaniṣad 2.1.1 (तैत्तिरीयोपनिषत् २.१.१)",
        "translation": "May the Lord protect us both together (saha); may He nourish us together; may we exert spiritual energy together."
      }
    ]
  },
  {
    "id": "avy_322",
    "num": 322,
    "avyaya": "सहसा",
    "iast": "sahasā",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "हठात्, अतर्कितम्",
    "artha_sa_iast": "haṭhāt, atarkitam",
    "artha_en": "forcibly; unexpectedly, suddenly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_323",
    "num": 323,
    "avyaya": "साकम्",
    "iast": "sākam",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "सह",
    "artha_sa_iast": "saha",
    "artha_en": "together with",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_324",
    "num": 324,
    "avyaya": "साक्षात्",
    "iast": "sākṣāt",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "प्रत्यक्षम्",
    "artha_sa_iast": "pratyakṣam",
    "artha_en": "directly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_325",
    "num": 325,
    "avyaya": "साचि",
    "iast": "sāci",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "वक्रे, नते च",
    "artha_sa_iast": "vakre, nate ca",
    "artha_en": "indirectly, across; crookedly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_326",
    "num": 326,
    "avyaya": "सामि",
    "iast": "sāmi",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "कियदंशे",
    "artha_sa_iast": "kiyad-aṁśe",
    "artha_en": "incompletely, half",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_327",
    "num": 327,
    "avyaya": "साम्प्रतम्",
    "iast": "sāmpratam",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "सम्प्रति, उचितम्",
    "artha_sa_iast": "samprati, ucitam",
    "artha_en": "now; properly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_328",
    "num": 328,
    "avyaya": "सायम्",
    "iast": "sāyam",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "सन्ध्याकाले",
    "artha_sa_iast": "sandhyā-kāle",
    "artha_en": "at dusk, in the evening",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_329",
    "num": 329,
    "avyaya": "सार्धम्",
    "iast": "sārdham",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "सह",
    "artha_sa_iast": "saha",
    "artha_en": "together with",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_330",
    "num": 330,
    "avyaya": "सुचिरम्",
    "iast": "suciram",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "बहुकालम्",
    "artha_sa_iast": "bahu-kālam",
    "artha_en": "for a long time",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_331",
    "num": 331,
    "avyaya": "सुतराम्",
    "iast": "sutarām",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "अगत्या, अवश्यम्, अत्यन्तम्",
    "artha_sa_iast": "agatyā, avaśyam, atyantam",
    "artha_en": "necessarily, certainly; exceedingly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_332",
    "num": 332,
    "avyaya": "सुष्ठु",
    "iast": "suṣṭhu",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "उत्तमम्",
    "artha_sa_iast": "uttamam",
    "artha_en": "excellently, well",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_333",
    "num": 333,
    "avyaya": "स्थाने",
    "iast": "sthāne",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "उचितम्",
    "artha_sa_iast": "ucitam",
    "artha_en": "properly",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_334",
    "num": 334,
    "avyaya": "स्म",
    "iast": "sma",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "अतीते",
    "artha_sa_iast": "atīte",
    "artha_en": "a particle used to indicate the past tense (used with Laṭ to express past tense; Pāṇini 3.2.118)",
    "panini_note": "Pāṇini 3.2.118 (लट् स्मे): used after a present-tense (Laṭ) verb to express past action (e.g., वसति स्म — 'used to dwell').",
    "examples": []
  },
  {
    "id": "avy_335",
    "num": 335,
    "avyaya": "स्वधा",
    "iast": "svadhā",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "मन्त्रविशेषे",
    "artha_sa_iast": "mantra-viśeṣe",
    "artha_en": "a mantra for offering oblations to the forefathers",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_336",
    "num": 336,
    "avyaya": "स्वयम्",
    "iast": "svayam",
    "category": "manner",
    "category_en": "Manner, Degree & Measure",
    "category_sa": "रीतिपरिमाणवाचकाः",
    "artha_sa": "निजार्थे, आत्मावच्छिन्ने",
    "artha_sa_iast": "nijārthe, ātmāvacchinne",
    "artha_en": "a reflexive pronoun e.g myself, yourself, himself, herself, itself, themselves; personally, of one’s own accord, spontaneously",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>स्वय</u>मेवात्मनात्मानं वेत्थ त्वं पुरुषोत्तम।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 10.15 (श्रीमद्भगवद्गीता १०.१५)",
        "translation": "You alone know Yourself by Yourself (svayam), O Supreme Person!"
      }
    ]
  },
  {
    "id": "avy_337",
    "num": 337,
    "avyaya": "स्वः (स्वर्)",
    "iast": "svar",
    "category": "place",
    "category_en": "Place & Direction",
    "category_sa": "स्थानदिग्वाचकाः",
    "artha_sa": "स्वर्गे",
    "artha_sa_iast": "svarge",
    "artha_en": "svarga-loka (“the heavenly planets”)",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_338",
    "num": 338,
    "avyaya": "स्वस्ति",
    "iast": "svasti",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "शुभे, मङ्गले च",
    "artha_sa_iast": "śubhe, maṅgale ca",
    "artha_en": "good fortune; auspiciousness",
    "panini_note": "",
    "examples": [
      {
        "quote_html": "<u>स्वस्ती</u>त्युक्त्वा महर्षिसिद्धसङ्घाः स्तुवन्ति त्वां स्तुतिभिः पुष्कलाभिः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 11.21 (श्रीमद्भगवद्गीता ११.२१)",
        "translation": "Crying 'May all be auspicious!' (svasti — governs dative by Pāṇini 2.3.16), hosts of great sages praise You."
      }
    ]
  },
  {
    "id": "avy_339",
    "num": 339,
    "avyaya": "स्वाहा",
    "iast": "svāhā",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "मन्त्रविशेषे",
    "artha_sa_iast": "mantra-viśeṣe",
    "artha_en": "a mantra for offering oblations",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_340",
    "num": 340,
    "avyaya": "स्वित्",
    "iast": "svit",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "प्रश्ने, वितर्के, संशये च",
    "artha_sa_iast": "praśne, vitarke, saṁśaye ca",
    "artha_en": "particle of interrogation, conjecture, or doubt",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_341",
    "num": 341,
    "avyaya": "ह",
    "iast": "ha",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने, पादपूरणे च",
    "artha_sa_iast": "sambodhane, pāda-pūraṇe ca",
    "artha_en": "vocative; used for filling out a line of verse",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_342",
    "num": 342,
    "avyaya": "हंहो",
    "iast": "haṁho",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने",
    "artha_sa_iast": "sambodhane",
    "artha_en": "vocative",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_343",
    "num": 343,
    "avyaya": "हञ्जे",
    "iast": "hañje",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "नीचं प्रति सम्बोधने",
    "artha_sa_iast": "nīcaṁ prati sambodhane",
    "artha_en": "vocative for an inferior person",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_344",
    "num": 344,
    "avyaya": "हण्डे",
    "iast": "haṇḍe",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "चेटीं प्रति सम्बोधने",
    "artha_sa_iast": "ceṭīṁ prati sambodhane",
    "artha_en": "vocative for a woman of a lower caste",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_345",
    "num": 345,
    "avyaya": "हन्त",
    "iast": "hanta",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "खेदे, हर्षे च",
    "artha_sa_iast": "khede, harṣe ca",
    "artha_en": "interjection of grief or joy",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_346",
    "num": 346,
    "avyaya": "हला",
    "iast": "halā",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सखीं प्रति सम्बोधने",
    "artha_sa_iast": "sakhīṁ prati sambodhane",
    "artha_en": "vocative for a female friend",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_347",
    "num": 347,
    "avyaya": "हा",
    "iast": "hā",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "विषादे, शोके, पीडायां च",
    "artha_sa_iast": "viṣāde, śoke, pīḍāyāṁ ca",
    "artha_en": "interjection of despair, grief, or pain",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_348",
    "num": 348,
    "avyaya": "हिरुक्",
    "iast": "hiruk",
    "category": "conj",
    "category_en": "Conjunctions & Prepositions",
    "category_sa": "संयोजकोपपदाः",
    "artha_sa": "भिन्ने, मध्ये च",
    "artha_sa_iast": "bhinne, madhye ca",
    "artha_en": "without, except; amongst",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_349",
    "num": 349,
    "avyaya": "हिहि",
    "iast": "hihi",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "हास्ये, हास्यशब्दे, आह्लादे च",
    "artha_sa_iast": "hāsye, hāsya-śabde, āhlāde ca",
    "artha_en": "laughter; the sound of laughter; exclamation of joy",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_350",
    "num": 350,
    "avyaya": "ही",
    "iast": "hī",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "हास्ये, हास्यशब्दे, आह्लादे च",
    "artha_sa_iast": "hāsye, hāsya-śabde, āhlāde ca",
    "artha_en": "laughter; the sound of laughter; exclamation of joy",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_351",
    "num": 351,
    "avyaya": "हीही",
    "iast": "hīhī",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "हास्ये, हास्यशब्दे, आह्लादे च",
    "artha_sa_iast": "hāsye, hāsya-śabde, āhlāde ca",
    "artha_en": "laughter; the sound of laughter; exclamation of joy",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_352",
    "num": 352,
    "avyaya": "हुम्",
    "iast": "hum",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "स्वीकारे",
    "artha_sa_iast": "svī-kāre",
    "artha_en": "particle of acceptance",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_353",
    "num": 353,
    "avyaya": "हूम्",
    "iast": "hūm",
    "category": "neg_q",
    "category_en": "Negation, Emphasis & Question",
    "category_sa": "निषेधावधारणप्रश्नाः",
    "artha_sa": "स्वीकारे",
    "artha_sa_iast": "svī-kāre",
    "artha_en": "particle of acceptance",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_354",
    "num": 354,
    "avyaya": "हे",
    "iast": "he",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने",
    "artha_sa_iast": "sambodhane",
    "artha_en": "vocative",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_355",
    "num": 355,
    "avyaya": "हेहे",
    "iast": "hehe",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने",
    "artha_sa_iast": "sambodhane",
    "artha_en": "vocative",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_356",
    "num": 356,
    "avyaya": "है",
    "iast": "hai",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने",
    "artha_sa_iast": "sambodhane",
    "artha_en": "vocative",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_357",
    "num": 357,
    "avyaya": "हो",
    "iast": "ho",
    "category": "voc_rit",
    "category_en": "Vocatives, Interjections & Ritual",
    "category_sa": "सम्बोधनविस्मयमन्त्राः",
    "artha_sa": "सम्बोधने",
    "artha_sa_iast": "sambodhane",
    "artha_en": "vocative",
    "panini_note": "",
    "examples": []
  },
  {
    "id": "avy_358",
    "num": 358,
    "avyaya": "ह्यः",
    "iast": "hyas",
    "category": "time",
    "category_en": "Time",
    "category_sa": "कालवाचकाः",
    "artha_sa": "पूर्वदिने",
    "artha_sa_iast": "pūrva-dine",
    "artha_en": "yesterday",
    "panini_note": "Pāṇini 5.3.22: ह्यः means पूर्वदिने ('yesterday'); source PDF mistakenly prints 'para-dine' in the Sanskrit column.",
    "examples": []
  }
]""")

AVYAYA_HTML = r"""    <section id="section-avyaya" class="avy-section hidden">
      <div class="avy-topbar">
        <div class="avy-mode-group">
          <button type="button" class="avy-mode-btn active" data-avy-mode="flashcards">Flashcards</button>
          <button type="button" class="avy-mode-btn" data-avy-mode="mcq">MCQ Drill</button>
          <button type="button" class="avy-mode-btn" data-avy-mode="browse">Browse All</button>
        </div>
        <div class="avy-mastery-pill" id="avy-mastery-pill">0 / 358 Mastered</div>
      </div>

      <div class="avy-filters">
        <select id="avy-cat-filter" class="avy-select" aria-label="Filter by category">
          <option value="all">All Categories (358)</option>
          <option value="time">Time · कालवाचकाः</option>
          <option value="place">Place &amp; Direction · स्थानदिग्वाचकाः</option>
          <option value="manner">Manner, Degree &amp; Measure · रीतिपरिमाणवाचकाः</option>
          <option value="conj">Conjunctions &amp; Prepositions · संयोजकोपपदाः</option>
          <option value="neg_q">Negation, Emphasis &amp; Question · निषेधावधारणप्रश्नाः</option>
          <option value="voc_rit">Vocatives, Interjections &amp; Ritual · सम्बोधनविस्मयमन्त्राः</option>
        </select>

        <select id="avy-group-filter" class="avy-select" aria-label="Filter by starting letter">
          <option value="all">All Akṣaras (अ–ह)</option>
          <option value="vowels">अ–औ (Vowels)</option>
          <option value="ka">क–घ (Ka-varga)</option>
          <option value="ca">च–झ (Ca-varga)</option>
          <option value="ta">त–न (Ta-varga)</option>
          <option value="pa">प–म (Pa-varga)</option>
          <option value="ya">य–व (Antaḥstha)</option>
          <option value="sa">श–ह (Ūṣman)</option>
        </select>

        <label class="avy-check"><input type="checkbox" id="avy-toggle-tags" /> Show tags on front</label>
        <label class="avy-check"><input type="checkbox" id="avy-toggle-quoted" /> Scriptural quotes only</label>
        <label class="avy-check"><input type="checkbox" id="avy-toggle-unmastered" /> Unmastered only</label>
      </div>

      <!-- Flashcards View -->
      <div id="avy-view-flashcards" class="avy-view">
        <div class="avy-progress-row">
          <span id="avy-counter">Card 0 of 0</span>
          <span id="avy-deck-hint">Click card or press Space to flip</span>
        </div>

        <div class="avy-card" id="avy-card" tabindex="0" role="button" aria-label="Flip Avyaya flashcard">
          <div class="avy-card-front" id="avy-card-front">
            <div class="avy-front-tags hidden" id="avy-front-tags"></div>
            <div class="avy-front-word sa" id="avy-front-word"></div>
            <div class="avy-front-iast" id="avy-front-iast"></div>
            <div class="avy-flip-hint">Tap to reveal meaning</div>
          </div>

          <div class="avy-card-back hidden" id="avy-card-back">
            <div class="avy-back-header">
              <div>
                <span class="avy-back-word sa" id="avy-back-word"></span>
                <span class="avy-back-iast" id="avy-back-iast"></span>
              </div>
              <span class="avy-back-meta" id="avy-back-meta"></span>
            </div>

            <div class="avy-core-line" id="avy-back-core"></div>
            <div class="panini-note hidden" id="avy-panini-note"></div>

            <div class="reveal-bar">
              <button type="button" class="reveal-btn hidden" id="avy-btn-toggle-examples">Show Scriptural Usage</button>
            </div>

            <div class="section-block hidden" id="avy-sec-examples">
              <div class="section-label">Scriptural Usage</div>
              <div id="avy-back-examples" class="examples-list"></div>
            </div>
          </div>
        </div>

        <div class="avy-controls">
          <button type="button" class="avy-ctrl-btn" id="avy-btn-prev">← Prev</button>
          <button type="button" class="avy-ctrl-btn avy-master-btn" id="avy-btn-master">Mark Mastered</button>
          <button type="button" class="avy-ctrl-btn" id="avy-btn-shuffle">Shuffle</button>
          <button type="button" class="avy-ctrl-btn" id="avy-btn-next">Next →</button>
        </div>
      </div>

      <!-- MCQ Drill View -->
      <div id="avy-view-mcq" class="avy-view hidden">
        <div class="avy-mcq-card">
          <div class="avy-mcq-top">
            <span id="avy-mcq-meta">Avyaya MCQ Drill</span>
            <span id="avy-mcq-score">Score: 0 / 0 · Streak: 0</span>
          </div>
          <div class="avy-mcq-prompt">
            <div class="avy-mcq-word sa" id="avy-mcq-word"></div>
            <div class="avy-mcq-iast" id="avy-mcq-iast"></div>
          </div>
          <div class="avy-mcq-options" id="avy-mcq-options"></div>
          <div class="avy-mcq-feedback hidden" id="avy-mcq-feedback"></div>
          <div class="avy-mcq-actions">
            <button type="button" class="avy-ctrl-btn avy-primary-btn" id="avy-mcq-next">Next Question →</button>
          </div>
        </div>
      </div>

      <!-- Browse All View -->
      <div id="avy-view-browse" class="avy-view hidden">
        <div class="avy-browse-bar">
          <input type="search" id="avy-browse-search" class="avy-search" placeholder="Search Avyaya in Devanāgarī, IAST, Sanskrit, or English..." />
          <span class="avy-browse-count" id="avy-browse-count"></span>
        </div>
        <div class="avy-browse-grid" id="avy-browse-grid"></div>
      </div>
    </section>"""

AVYAYA_CSS = r"""/* ==================== Avyayas Module (/avyaya) ==================== */
.avy-section {
  max-width: 920px;
  margin: 0 auto;
  padding: 1rem 0 2.5rem;
}

.avy-topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.75rem;
  margin-bottom: 0.85rem;
}

.avy-mode-group {
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
}

.avy-mode-btn {
  background: var(--surface-2, #1c1e24);
  color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38);
  padding: 0.45rem 0.95rem;
  border-radius: 8px;
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
}
.avy-mode-btn:hover { border-color: var(--accent, #e0a952); }
.avy-mode-btn.active {
  background: var(--accent, #e0a952);
  color: #121316;
  border-color: var(--accent, #e0a952);
}

.avy-mastery-pill {
  background: var(--surface-2, #1c1e24);
  border: 1px solid rgba(224, 169, 82, 0.35);
  color: var(--accent, #e0a952);
  padding: 0.35rem 0.85rem;
  border-radius: 999px;
  font-size: 0.82rem;
  font-weight: 600;
}

.avy-filters {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.65rem;
  margin-bottom: 1.25rem;
}

.avy-select {
  background: var(--surface-2, #1c1e24);
  color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 8px;
  padding: 0.42rem 0.7rem;
  font-size: 0.84rem;
}

.avy-check {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.83rem;
  color: var(--muted, #9aa0ad);
  cursor: pointer;
}

.avy-progress-row {
  display: flex;
  justify-content: space-between;
  font-size: 0.82rem;
  color: var(--muted, #9aa0ad);
  margin-bottom: 0.6rem;
}

.avy-card {
  background: var(--surface, #16181d);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 16px;
  padding: 2rem 1.75rem;
  min-height: 290px;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  justify-content: center;
  transition: border-color 0.15s ease;
}
.avy-card:hover { border-color: rgba(224, 169, 82, 0.5); }

.avy-card-front {
  text-align: center;
  padding: 1.5rem 0;
}
.avy-front-tags {
  display: inline-block;
  font-size: 0.78rem;
  color: var(--accent, #e0a952);
  background: var(--accent-soft, rgba(224, 169, 82, 0.12));
  border: 1px solid rgba(224, 169, 82, 0.35);
  border-radius: 999px;
  padding: 0.25rem 0.75rem;
  margin-bottom: 1rem;
}
.avy-front-word {
  font-size: 3rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
  line-height: 1.25;
}
.avy-front-iast {
  font-size: 1.1rem;
  color: var(--muted, #9aa0ad);
  margin-top: 0.45rem;
}
.avy-flip-hint {
  margin-top: 1.6rem;
  font-size: 0.78rem;
  color: var(--muted, #9aa0ad);
  opacity: 0.75;
}

.avy-back-header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  flex-wrap: wrap;
  gap: 0.5rem;
  border-bottom: 1px solid var(--border, #2c2f38);
  padding-bottom: 0.65rem;
  margin-bottom: 0.75rem;
}
.avy-back-word {
  font-size: 1.65rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
  margin-right: 0.5rem;
}
.avy-back-iast {
  font-size: 0.95rem;
  color: var(--muted, #9aa0ad);
}
.avy-back-meta {
  font-size: 0.8rem;
  color: var(--muted, #9aa0ad);
}

.avy-core-line {
  font-size: 1.38rem;
  font-weight: 600;
  text-align: center;
  padding: 1.25rem 0.5rem;
  margin-bottom: 0.65rem;
  color: var(--text, #e8e6e1);
  line-height: 1.65;
}
.avy-core-sa-iast {
  display: block;
  font-size: 0.88rem;
  font-weight: 400;
  color: var(--muted, #9aa0ad);
  margin-top: 0.35rem;
}

.avy-controls {
  display: flex;
  justify-content: center;
  gap: 0.65rem;
  flex-wrap: wrap;
  margin-top: 1.15rem;
}
.avy-ctrl-btn {
  background: var(--surface-2, #1c1e24);
  color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38);
  padding: 0.55rem 1.05rem;
  border-radius: 10px;
  font-size: 0.86rem;
  font-weight: 600;
  cursor: pointer;
}
.avy-ctrl-btn:hover { border-color: var(--accent, #e0a952); }
.avy-master-btn.mastered {
  background: rgba(66, 185, 131, 0.16);
  border-color: #42b983;
  color: #6ee7b7;
}
.avy-primary-btn {
  background: var(--accent, #e0a952);
  color: #121316;
  border-color: var(--accent, #e0a952);
}

/* MCQ */
.avy-mcq-card {
  background: var(--surface, #16181d);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 16px;
  padding: 1.75rem;
}
.avy-mcq-top {
  display: flex;
  justify-content: space-between;
  font-size: 0.82rem;
  color: var(--muted, #9aa0ad);
  margin-bottom: 1rem;
}
.avy-mcq-prompt {
  text-align: center;
  margin: 0.75rem 0 1.4rem;
}
.avy-mcq-word {
  font-size: 2.4rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
}
.avy-mcq-iast {
  font-size: 1rem;
  color: var(--muted, #9aa0ad);
  margin-top: 0.25rem;
}
.avy-mcq-options {
  display: grid;
  grid-template-columns: 1fr;
  gap: 0.6rem;
}
.avy-mcq-opt {
  text-align: left;
  background: var(--surface-2, #1c1e24);
  color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 10px;
  padding: 0.75rem 1rem;
  font-size: 0.92rem;
  cursor: pointer;
  line-height: 1.45;
}
.avy-mcq-opt:hover:not(:disabled) { border-color: var(--accent, #e0a952); }
.avy-mcq-opt.correct { background: rgba(66, 185, 131, 0.18); border-color: #42b983; }
.avy-mcq-opt.wrong { background: rgba(239, 68, 68, 0.18); border-color: #ef4444; }
.avy-mcq-feedback {
  margin-top: 1rem;
  padding: 0.75rem 1rem;
  border-radius: 10px;
  background: var(--surface-2, #1c1e24);
  font-size: 0.88rem;
  color: var(--text, #e8e6e1);
  line-height: 1.5;
}
.avy-mcq-actions {
  display: flex;
  justify-content: flex-end;
  margin-top: 1rem;
}

/* Browse */
.avy-browse-bar {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  margin-bottom: 1rem;
}
.avy-search {
  flex: 1;
  background: var(--surface-2, #1c1e24);
  color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 10px;
  padding: 0.6rem 0.95rem;
  font-size: 0.92rem;
}
.avy-browse-count {
  font-size: 0.82rem;
  color: var(--muted, #9aa0ad);
  white-space: nowrap;
}
.avy-browse-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(265px, 1fr));
  gap: 0.75rem;
}
.avy-browse-item {
  background: var(--surface, #16181d);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 12px;
  padding: 0.9rem 1rem;
  cursor: pointer;
  transition: border-color 0.15s ease;
}
.avy-browse-item:hover { border-color: var(--accent, #e0a952); }
.avy-browse-item.mastered { border-left: 3px solid #42b983; }
.avy-browse-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 0.4rem;
  margin-bottom: 0.35rem;
}
.avy-browse-word {
  font-size: 1.2rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
}
.avy-browse-iast {
  font-size: 0.8rem;
  color: var(--muted, #9aa0ad);
}
.avy-browse-sa {
  font-size: 0.86rem;
  color: var(--text, #e8e6e1);
  margin-bottom: 0.2rem;
}
.avy-browse-en {
  font-size: 0.83rem;
  color: var(--muted, #9aa0ad);
  line-height: 1.45;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.avy-badge-row {
  display: flex;
  gap: 0.4rem;
  margin-top: 0.45rem;
  flex-wrap: wrap;
}
.avy-mini-badge {
  font-size: 0.7rem;
  color: var(--accent, #e0a952);
  background: var(--accent-soft, rgba(224, 169, 82, 0.12));
  padding: 0.12rem 0.45rem;
  border-radius: 6px;
}"""

AVYAYA_JS = r"""/* Śāstrasvam — Avyayas Module (/avyaya) */
(function () {
  const STORAGE_KEY = "sastrasvam_avyaya_mastered_v1";
  let allAvyayas = [];
  let filtered = [];
  let currentIdx = 0;
  let isFlipped = false;
  let currentMode = "flashcards";
  let loaded = false;
  let bound = false;

  let mcqCorrect = 0;
  let mcqTotal = 0;
  let mcqStreak = 0;
  let mcqAnswered = false;

  const $ = (id) => document.getElementById(id);

  function loadMastered() {
    try {
      return new Set(JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]"));
    } catch {
      return new Set();
    }
  }

  let masteredSet = loadMastered();

  function saveMastered() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify([...masteredSet]));
    updateMasteryPill();
  }

  function updateMasteryPill() {
    const pill = $("avy-mastery-pill");
    if (pill) {
      pill.textContent = `${masteredSet.size} / ${allAvyayas.length || 358} Mastered`;
    }
  }

  function normSearch(str) {
    return (str || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/ṁ|ṃ/g, "m")
      .replace(/ḥ/g, "h")
      .replace(/ṛ|ṝ/g, "r")
      .replace(/ś|ṣ/g, "s")
      .replace(/ṭ/g, "t")
      .replace(/ḍ/g, "d")
      .replace(/ṇ|ṅ|ñ/g, "n");
  }

  function getAksaraGroup(iast) {
    const s = normSearch(iast).trim();
    if (!s) return "vowels";
    const c = s[0];
    if ("aeiou".includes(c) || iast.startsWith("ṛ") || iast.startsWith("ā") || iast.startsWith("ī") || iast.startsWith("ū")) return "vowels";
    if ("kg".includes(c)) return "ka";
    if ("cj".includes(c)) return "ca";
    if ("tdn".includes(c)) return "ta";
    if ("pbm".includes(c)) return "pa";
    if ("yrlv".includes(c)) return "ya";
    return "sa";
  }

  function applyFilters() {
    const cat = $("avy-cat-filter").value;
    const grp = $("avy-group-filter").value;
    const qOnly = $("avy-toggle-quoted").checked;
    const uOnly = $("avy-toggle-unmastered").checked;

    filtered = allAvyayas.filter((item) => {
      if (cat !== "all" && item.category !== cat) return false;
      if (grp !== "all" && getAksaraGroup(item.iast) !== grp) return false;
      if (qOnly && !(item.examples && item.examples.length)) return false;
      if (uOnly && masteredSet.has(item.id)) return false;
      return true;
    });

    currentIdx = 0;
    isFlipped = false;
    if (currentMode === "flashcards") renderFlashcard();
    else if (currentMode === "mcq") renderMcq();
    else renderBrowse();
  }

  function resetReveal() {
    const sec = $("avy-sec-examples");
    const btn = $("avy-btn-toggle-examples");
    if (sec) sec.classList.add("hidden");
    if (btn) {
      btn.classList.remove("open");
      btn.textContent = "Show Scriptural Usage";
    }
  }

  function renderFlashcard() {
    resetReveal();
    const front = $("avy-card-front");
    const back = $("avy-card-back");
    const counter = $("avy-counter");

    if (!filtered.length) {
      counter.textContent = "0 matching Avyayas";
      front.classList.remove("hidden");
      back.classList.add("hidden");
      $("avy-front-tags").classList.add("hidden");
      $("avy-front-word").textContent = "—";
      $("avy-front-iast").textContent = "No Avyayas match your current filters.";
      return;
    }

    if (currentIdx >= filtered.length) currentIdx = 0;
    if (currentIdx < 0) currentIdx = filtered.length - 1;
    const item = filtered[currentIdx];

    counter.textContent = `Card ${currentIdx + 1} of ${filtered.length} (#${item.num})`;

    const showTags = $("avy-toggle-tags").checked;
    const tagsEl = $("avy-front-tags");
    tagsEl.textContent = `${item.category_en} · ${item.category_sa}`;
    tagsEl.classList.toggle("hidden", !showTags);
    $("avy-front-word").textContent = item.avyaya;
    $("avy-front-iast").textContent = item.iast;

    $("avy-back-word").textContent = item.avyaya;
    $("avy-back-iast").textContent = item.iast;
    $("avy-back-meta").textContent = `#${item.num} · ${item.category_en} (${item.category_sa})`;
    $("avy-back-core").innerHTML =
      `<span class="sa">${item.artha_sa}</span> — ${item.artha_en}` +
      `<span class="avy-core-sa-iast">(${item.artha_sa_iast})</span>`;

    const pNote = $("avy-panini-note");
    if (item.panini_note) {
      pNote.textContent = item.panini_note;
      pNote.classList.remove("hidden");
    } else {
      pNote.textContent = "";
      pNote.classList.add("hidden");
    }

    const exBtn = $("avy-btn-toggle-examples");
    const exList = $("avy-back-examples");
    if (item.examples && item.examples.length) {
      exBtn.classList.remove("hidden");
      exList.innerHTML = item.examples
        .map(
          (ex) => `
          <div class="example-item">
            <div class="example-quote sa">${ex.quote_html}</div>
            <div class="example-source">${ex.source}</div>
            <div class="example-translation">${ex.translation}</div>
          </div>`
        )
        .join("");
    } else {
      exBtn.classList.add("hidden");
      exList.innerHTML = "";
    }

    const masterBtn = $("avy-btn-master");
    const isMastered = masteredSet.has(item.id);
    masterBtn.classList.toggle("mastered", isMastered);
    masterBtn.textContent = isMastered ? "✓ Mastered" : "Mark Mastered";

    front.classList.toggle("hidden", isFlipped);
    back.classList.toggle("hidden", !isFlipped);
  }

  function flipCard() {
    if (!filtered.length) return;
    isFlipped = !isFlipped;
    $("avy-card-front").classList.toggle("hidden", isFlipped);
    $("avy-card-back").classList.toggle("hidden", !isFlipped);
  }

  function shortMeaning(item) {
    const en = item.artha_en.length > 95 ? item.artha_en.slice(0, 92) + "…" : item.artha_en;
    return `${item.artha_sa} — ${en}`;
  }

  function renderMcq() {
    mcqAnswered = false;
    const fb = $("avy-mcq-feedback");
    fb.classList.add("hidden");
    const optsWrap = $("avy-mcq-options");

    if (filtered.length < 4) {
      $("avy-mcq-word").textContent = "—";
      $("avy-mcq-iast").textContent = "Need at least 4 Avyayas in the current filter for MCQ Drill.";
      optsWrap.innerHTML = "";
      return;
    }

    const target = filtered[Math.floor(Math.random() * filtered.length)];
    $("avy-mcq-meta").textContent = `${target.category_en} · #${target.num}`;
    $("avy-mcq-word").textContent = target.avyaya;
    $("avy-mcq-iast").textContent = target.iast;

    const pool = allAvyayas.filter((x) => x.id !== target.id && x.artha_en !== target.artha_en);
    const distractors = [];
    const usedEn = new Set([target.artha_en]);
    while (distractors.length < 3 && pool.length) {
      const pick = pool.splice(Math.floor(Math.random() * pool.length), 1)[0];
      if (!usedEn.has(pick.artha_en)) {
        usedEn.add(pick.artha_en);
        distractors.push(pick);
      }
    }

    const choices = [target, ...distractors].sort(() => Math.random() - 0.5);
    optsWrap.innerHTML = "";
    choices.forEach((choice) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "avy-mcq-opt";
      btn.innerHTML = shortMeaning(choice);
      btn.addEventListener("click", () => {
        if (mcqAnswered) return;
        mcqAnswered = true;
        mcqTotal++;
        const isRight = choice.id === target.id;
        if (isRight) {
          mcqCorrect++;
          mcqStreak++;
          btn.classList.add("correct");
        } else {
          mcqStreak = 0;
          btn.classList.add("wrong");
          optsWrap.querySelectorAll(".avy-mcq-opt").forEach((b, i) => {
            if (choices[i].id === target.id) b.classList.add("correct");
          });
        }
        optsWrap.querySelectorAll(".avy-mcq-opt").forEach((b) => (b.disabled = true));
        $("avy-mcq-score").textContent = `Score: ${mcqCorrect} / ${mcqTotal} · Streak: ${mcqStreak}`;
        fb.innerHTML = `<strong>${isRight ? "Correct!" : "Incorrect."}</strong> ` +
          `<span class="sa">${target.avyaya}</span> (${target.iast}): <span class="sa">${target.artha_sa}</span> — ${target.artha_en}` +
          (target.panini_note ? `<br><em>${target.panini_note}</em>` : "");
        fb.classList.remove("hidden");
      });
      optsWrap.appendChild(btn);
    });
  }

  function renderBrowse() {
    const qRaw = ($("avy-browse-search").value || "").trim();
    const q = normSearch(qRaw);
    const list = filtered.filter((item) => {
      if (!q) return true;
      const blob = `${item.avyaya} ${item.iast} ${item.artha_sa} ${item.artha_sa_iast} ${item.artha_en} ${item.category_en} ${item.category_sa}`;
      return normSearch(blob).includes(q) || blob.includes(qRaw);
    });

    $("avy-browse-count").textContent = `${list.length} Avyayas`;
    const grid = $("avy-browse-grid");
    grid.innerHTML = "";

    const frag = document.createDocumentFragment();
    list.forEach((item) => {
      const card = document.createElement("div");
      card.className = "avy-browse-item" + (masteredSet.has(item.id) ? " mastered" : "");
      card.innerHTML = `
        <div class="avy-browse-head">
          <span class="avy-browse-word sa">${item.avyaya}</span>
          <span class="avy-browse-iast">${item.iast} · #${item.num}</span>
        </div>
        <div class="avy-browse-sa sa">${item.artha_sa}</div>
        <div class="avy-browse-en">${item.artha_en}</div>
        <div class="avy-badge-row">
          <span class="avy-mini-badge">${item.category_en}</span>
          ${item.examples && item.examples.length ? `<span class="avy-mini-badge">${item.examples.length} quote${item.examples.length > 1 ? "s" : ""}</span>` : ""}
        </div>`;
      card.addEventListener("click", () => {
        const idxInFiltered = filtered.findIndex((x) => x.id === item.id);
        if (idxInFiltered >= 0) {
          currentIdx = idxInFiltered;
          isFlipped = false;
          switchMode("flashcards");
        }
      });
      frag.appendChild(card);
    });
    grid.appendChild(frag);
  }

  function switchMode(mode) {
    currentMode = mode;
    document.querySelectorAll(".avy-mode-btn").forEach((b) =>
      b.classList.toggle("active", b.dataset.avyMode === mode)
    );
    $("avy-view-flashcards").classList.toggle("hidden", mode !== "flashcards");
    $("avy-view-mcq").classList.toggle("hidden", mode !== "mcq");
    $("avy-view-browse").classList.toggle("hidden", mode !== "browse");

    if (mode === "flashcards") renderFlashcard();
    else if (mode === "mcq") renderMcq();
    else renderBrowse();
  }

  function bindEvents() {
    if (bound) return;
    bound = true;

    document.querySelectorAll(".avy-mode-btn").forEach((btn) => {
      btn.addEventListener("click", () => switchMode(btn.dataset.avyMode));
    });

    $("avy-cat-filter").addEventListener("change", applyFilters);
    $("avy-group-filter").addEventListener("change", applyFilters);
    $("avy-toggle-tags").addEventListener("change", renderFlashcard);
    $("avy-toggle-quoted").addEventListener("change", applyFilters);
    $("avy-toggle-unmastered").addEventListener("change", applyFilters);

    $("avy-card").addEventListener("click", flipCard);
    $("avy-btn-toggle-examples").addEventListener("click", (e) => {
      e.stopPropagation();
      const sec = $("avy-sec-examples");
      const isOpen = !sec.classList.toggle("hidden");
      e.currentTarget.classList.toggle("open", isOpen);
      e.currentTarget.textContent = isOpen ? "Hide Scriptural Usage" : "Show Scriptural Usage";
    });

    $("avy-btn-prev").addEventListener("click", () => {
      if (!filtered.length) return;
      currentIdx = (currentIdx - 1 + filtered.length) % filtered.length;
      isFlipped = false;
      renderFlashcard();
    });

    $("avy-btn-next").addEventListener("click", () => {
      if (!filtered.length) return;
      currentIdx = (currentIdx + 1) % filtered.length;
      isFlipped = false;
      renderFlashcard();
    });

    $("avy-btn-shuffle").addEventListener("click", () => {
      for (let i = filtered.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [filtered[i], filtered[j]] = [filtered[j], filtered[i]];
      }
      currentIdx = 0;
      isFlipped = false;
      renderFlashcard();
    });

    $("avy-btn-master").addEventListener("click", () => {
      if (!filtered.length) return;
      const item = filtered[currentIdx];
      if (masteredSet.has(item.id)) masteredSet.delete(item.id);
      else masteredSet.add(item.id);
      saveMastered();
      if ($("avy-toggle-unmastered").checked) applyFilters();
      else renderFlashcard();
    });

    $("avy-mcq-next").addEventListener("click", renderMcq);
    $("avy-browse-search").addEventListener("input", renderBrowse);

    document.addEventListener("keydown", (e) => {
      const sec = $("section-avyaya");
      if (!sec || sec.classList.contains("hidden")) return;
      if (document.activeElement && ["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName)) return;
      if (currentMode !== "flashcards") return;
      if (e.code === "Space") {
        e.preventDefault();
        flipCard();
      } else if (e.code === "ArrowRight") {
        $("avy-btn-next").click();
      } else if (e.code === "ArrowLeft") {
        $("avy-btn-prev").click();
      }
    });
  }

  window.initAvyayaView = async function initAvyayaView() {
    bindEvents();
    if (!loaded) {
      try {
        const res = await fetch("/data/avyayas.json");
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        allAvyayas = await res.json();
        loaded = true;
        updateMasteryPill();
        applyFilters();
      } catch (err) {
        $("avy-front-word").textContent = "Error";
        $("avy-front-iast").textContent = `Could not load /data/avyayas.json (${err.message})`;
      }
    } else {
      updateMasteryPill();
    }
  };

  if (window.location.pathname.replace(/^\/|\/$/g, "") === "avyaya") {
    window.initAvyayaView();
  }
})();"""


def locate_repo_root() -> Path:
    candidates = [
        Path.cwd(),
        Path(__file__).resolve().parent,
        Path(r"C:\sastrasvam"),
    ]
    for c in candidates:
        if (c / "index.html").exists() and (c / "app.js").exists():
            return c
    raise SystemExit(
        "ERROR: Could not find index.html and app.js.\n"
        "Place this script in C:\\sastrasvam and run: py .\\add_avyayas_module.py"
    )


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = p.read_text(encoding="utf-8-sig")
    changed = False

    if 'data-section="avyaya"' not in html:
        new_html, n = re.subn(
            r'(<button[^>]*data-section="taddhita"[^>]*>.*?</button>)',
            r'\1\n        <button type="button" class="nav-tab" data-section="avyaya">Avyayas</button>',
            html,
            count=1,
        )
        if n == 0:
            new_html, n = re.subn(
                r'(<button[^>]*data-section="dhatu"[^>]*>.*?</button>)',
                r'\1\n        <button type="button" class="nav-tab" data-section="avyaya">Avyayas</button>',
                html,
                count=1,
            )
        if n == 0:
            raise SystemExit("index.html: could not locate .nav-tab buttons")
        html = new_html
        changed = True

    if 'id="section-avyaya"' not in html:
        if '<section id="section-placeholder"' in html:
            html = html.replace(
                '<section id="section-placeholder"',
                AVYAYA_HTML.strip() + '\n\n    <section id="section-placeholder"',
                1,
            )
        elif "</main>" in html:
            html = html.replace("</main>", AVYAYA_HTML.strip() + "\n  </main>", 1)
        else:
            raise SystemExit("index.html: could not locate </main>")
        changed = True

    if "/avyaya.js" not in html:
        if '<script src="/app.js"></script>' in html:
            html = html.replace(
                '<script src="/app.js"></script>',
                '<script src="/app.js"></script>\n  <script src="/avyaya.js"></script>',
                1,
            )
        elif "</body>" in html:
            html = html.replace("</body>", '  <script src="/avyaya.js"></script>\n</body>', 1)
        changed = True

    if changed:
        p.write_text(html, encoding="utf-8")
        print("index.html: updated (nav tab + #section-avyaya + /avyaya.js)")
    else:
        print("index.html: already patched")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    css = p.read_text(encoding="utf-8-sig")
    if "/* ==================== Avyayas Module (/avyaya) ==================== */" in css:
        print("styles.css: already patched")
    else:
        p.write_text(css.rstrip() + "\n\n" + AVYAYA_CSS.strip() + "\n", encoding="utf-8")
        print("styles.css: appended Avyayas styles")


def patch_app_js(root: Path) -> None:
    p = root / "app.js"
    js = p.read_text(encoding="utf-8-sig")
    changed = False

    if "avyaya:" not in js and "const SECTION_INFO = {" in js:
        js = js.replace(
            "taddhita: {",
            'avyaya: { title: "Avyayas (अव्ययानि)", desc: "" },\n  taddhita: {',
            1,
        )
        changed = True

    new_block = """const isDhatu = key === "dhatu";
  const isAvyaya = key === "avyaya";
  const placeholder = el("section-placeholder");
  const avyayaSec = el("section-avyaya");
  document.querySelectorAll("main > *:not(#section-placeholder):not(#section-avyaya)").forEach((node) => {
    if (isDhatu) {
      if (node.classList.contains("view")) {
        node.classList.toggle("hidden", node.id !== `view-${currentMode}`);
      } else {
        node.classList.remove("hidden");
      }
    } else {
      node.classList.add("hidden");
    }
  });
  if (avyayaSec) {
    avyayaSec.classList.toggle("hidden", !isAvyaya);
    if (isAvyaya && typeof window.initAvyayaView === "function") {
      window.initAvyayaView();
    }
  }
  if (placeholder) {
    placeholder.classList.toggle("hidden", isDhatu || isAvyaya);
    if (!isDhatu && !isAvyaya) {
      el("placeholder-title").textContent = SECTION_INFO[key].title;
      el("placeholder-desc").textContent = SECTION_INFO[key].desc;
    }
  }"""

    if 'const isAvyaya = key === "avyaya";' not in js:
        pattern = re.compile(
            r'const isDhatu = key === "dhatu";.*?el\("placeholder-desc"\)\.textContent = SECTION_INFO\[key\]\.desc;\s*\}\s*\}',
            re.DOTALL,
        )
        new_js, n = pattern.subn(new_block, js, count=1)
        if n == 0:
            raise SystemExit("app.js: could not locate navigateSection body")
        js = new_js
        changed = True

    if changed:
        p.write_text(js, encoding="utf-8")
        print("app.js: updated SPA router with /avyaya route")
    else:
        print("app.js: already patched")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")

    data_dir = root / "data"
    data_dir.mkdir(exist_ok=True)
    data_file = data_dir / "avyayas.json"
    data_file.write_text(json.dumps(AVYAYAS_DATA, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"data/avyayas.json: wrote {len(AVYAYAS_DATA)} Avyayas")

    js_file = root / "avyaya.js"
    js_file.write_text(AVYAYA_JS.strip() + "\n", encoding="utf-8")
    print("avyaya.js: created")

    patch_index_html(root)
    patch_styles_css(root)
    patch_app_js(root)

    quoted = sum(1 for x in AVYAYAS_DATA if x.get("examples"))
    total_q = sum(len(x.get("examples", [])) for x in AVYAYAS_DATA)
    notes = sum(1 for x in AVYAYAS_DATA if x.get("panini_note"))
    print("\n=== Avyayas Module Verification ===")
    print(f"Total Avyayas installed   : {len(AVYAYAS_DATA)}")
    print(f"With scriptural citations : {quoted} ({total_q} bilingual quotes)")
    print(f"Pāṇinian clash notes      : {notes}")
    print("Live route after push     : https://sastrasvam.pages.dev/avyaya")
    print("\nRun next to deploy:")
    print("  git add .")
    print('  git commit -m "Add Avyayas card category (358 Paninian avyayas + /avyaya route)"')
    print("  git push")


if __name__ == "__main__":
    main()
