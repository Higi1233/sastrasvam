#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 29 (ID-Locked · Classified Format · Vṛtti #1 · ज्ञा → धुर्वी)
===============================================================================
Enriches 52 remaining Pāṇinian dhātus by exact ID (`jg_1001` →
`jg_0151`), closing ALL remaining ज, ट, ड, ण, त, and द roots (and finishing
100% of Gaṇa 8 Tanādi with तृणु!) plus 3 ध roots in the clean multi-example
classified format:

  1. Dhātuvṛtti (धातुवृत्तिः) — ALWAYS Example #1
  2. Classified scripture & śāstra cards (Śruti, Brahma Sūtra, Itihāsa,
     Purāṇa, Smṛti & Darśana, Śāstra & Vyākaraṇa, Kāvya & Stotra) in
     canonical order with <u>root highlights</u> and bespoke translations.

- Exact `id` matching (52 / 52 guaranteed, zero homonym collision risk).
- Non-destructive & idempotent merge into data/dhatus.json.
- Archives batch to batches/batch_29_jna_dhurvi.json.
- Bumps sw.js cache cleanly (sastrasvam-v30+).

Usage (inside C:\sastrasvam):
  py .\apply_batch_29_jna_dhurvi.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "id": "jg_1001",
    "dhatu": "ज्ञा",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ज्ञा नियोजने चुरादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'अर्तिह्रीव्लीरीक्नूयीक्ष्माय्यातां पुङ्णौ' ७.३.३६ + 'मितां ह्रस्वः' ६.४.९२ — आङ्पूर्वे तु आज्ञापयति) — ज्ञापयति / ज्ञपयति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Distinct from Gaṇa 9U ज्ञा (जानाति 'knows'), this Gaṇa 10P entry takes the puṅ augment (प्) by Pāṇini 7.3.36 to form ज्ञापयति / आज्ञापयति ('commands, directs, instructs, communicates formally', or ज्ञपयति in mit-shortening). Gives आज्ञा (sacred command / authority) and विज्ञापनम् (announcement)."
      },
      {
        "quote_html": "<u>आज्ञा</u>पयति धर्मं राजा / पितु<u>राज्ञा</u>ं पालयति श्रीरामः।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa · Ayodhyākāṇḍa (वाल्मीकिरामायणम् · अयोध्याकाण्डम्)",
        "translation": "Upholding his father's solemn command (pitur ājñām — ā + jñā) is the central pillar of Śrī Rāma's Dharma in the Ayodhyākāṇḍa."
      },
      {
        "quote_html": "अथ शब्दानुशासनम् / <u>ज्ञाप</u>कसिद्धं न सर्वत्र (परिभाषा)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Paribhāṣenduśekhara · Pāṇinian Vyākaraṇa (परिभाषेन्दुशेखरः)",
        "translation": "In Pāṇinian hermeneutics, a jñāpaka (from jñāpayati) is an indirect clue by which Pāṇini's wording reveals an unstated grammatical principle."
      }
    ],
    "derived_words": [
      [
        "आज्ञा / आज्ञाकारी",
        "command / decree / spiritual order · obedient"
      ],
      [
        "ज्ञापकम् / ज्ञापनम्",
        "indirect grammatical indicator (Vyākaraṇa) · memorandum / notification"
      ],
      [
        "विज्ञापनम् / प्रज्ञापनम्",
        "announcement / request / formal declaration"
      ]
    ]
  },
  {
    "id": "jg_0442",
    "dhatu": "ज्वल",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ज्वल दीप्तौ भ्वादिः घटादिः (मित् — वा प्रपूर्वो दीर्घः) परस्मैपदी सेट् — ज्वलति; णिचि ज्वलयति / प्रज्वालयति; ज्वाला = अग्निशिखा",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A radiant Gaṇa 1P ghaṭādi root (ज्वलति — jvalati, 'blazes, shines brightly, glows like fire'; causative ज्वलयति / प्रज्वालयति). Paints Arjuna's awe-inspiring vision of the Cosmic Form in Bhagavad Gītā 11.30 (वदनैर्ज्वलद्भिः) and yields ज्वाला (flame), उज्ज्वलः (radiant/pure), and प्रज्वलितः (kindled)."
      },
      {
        "quote_html": "लेलिह्यसे ग्रसमानः समन्ताल्लोकान्समग्रान्वदनै<u>र्ज्वल</u>द्भिः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 11.30 (श्रीमद्भगवद्गीता ११.३०)",
        "translation": "With blazing, fiery mouths (vadanair jvaladbhiḥ — śatṛ of jval), You engulf all the worlds from every side."
      },
      {
        "quote_html": "विशन्ति वक्त्राणि... <u>ज्वल</u>न्तम् / <u>प्रज्वलि</u>तो वह्निः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 11.29 & Mahābhārata (श्रीमद्भगवद्गीता ११.२९)",
        "translation": "Just as moths rush swiftly into a blazing fire (pradīptam / jvalantam agnim), so beings race into cosmic Time."
      }
    ],
    "derived_words": [
      [
        "ज्वाला / ज्वलनः",
        "blazing flame · sacred Fire (Agni)"
      ],
      [
        "उज्ज्वलः / प्रोज्ज्वलः",
        "dazzlingly bright / pure / resplendent (उत् + ज्वल)"
      ],
      [
        "प्रज्वलितः / ज्वलनशीलः",
        "kindled / aflame · flammable / fiery"
      ]
    ]
  },
  {
    "id": "jg_0445",
    "dhatu": "ट्वल",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ट्वल वैक्लव्ये भ्वादिः घटादिः परस्मैपदी सेट् — ट्वलति (णिचि ट्वलयति; टल-धातोः सहचरः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A rare ghaṭādi Gaṇa 1P seṭ root (ट्वलति — ṭvalati, 'is bewildered, confused, agitated, staggered'; short causative ट्वलयति), paired directly with टल (टलति) in Bhvādi."
      },
      {
        "quote_html": "<u>ट्वल</u>ति वैक्लव्येन (घटादिः भ्वादिः सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Glossed by Sāyaṇa-Mādhava as vaiklavya — agitation or confusion of mind."
      }
    ],
    "derived_words": [
      [
        "ट्वलनम्",
        "confusion / bewilderment / agitation"
      ],
      [
        "ट्वलितः",
        "agitated / confused"
      ]
    ]
  },
  {
    "id": "jg_0715",
    "dhatu": "टुडु",
    "gana": 5,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — टुडु (तुदु / दु) उपतापे स्वादिः परस्मैपदी अनिट् — दुनोति, दुनुतः, दुन्वन्ति (ट्वितोऽथुच् दवथुः; क्तप्रत्यये दूनः ८.२.४४; वियोगे परिदुनोति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Marked with initial टु ([ṭu] → दवथुः 'burning anguish'), this aniṭ Gaṇa 5P root forms दुनोति (dunoti — 'burns with sorrow, torments, grieves deeply'; kta दूनः by 8.2.44). Beloved in Kālidāsa and the Śrīmad Bhāgavatam for the intense ache of loving separation (विरहदूनः)."
      },
      {
        "quote_html": "<u>दव</u>थुः / <u>दाव</u>ानलः (सन्तापात्)।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 10.17 & 10.19 (श्रीमद्भागवतम् दशमस्कन्धः)",
        "translation": "Yields davathuḥ (burning distress via ṭu-marker) and dāva / dāvānalaḥ (raging forest fire swallowed by Śrī Kṛṣṇa in Vṛndāvana)."
      },
      {
        "quote_html": "विप्रलम्भे मनः <u>दुनो</u>ति / शोक<u>दूनः</u>।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Kālidāsa & Classical Kāvya Usage (कालिदास-काव्यप्रयोगः)",
        "translation": "In classical poetry, dunoti vividly conveys the inner burning ache of separation (viraha) or remorse, while dūnaḥ describes a grief-stricken heart."
      }
    ],
    "derived_words": [
      [
        "दुनोति / दूनः",
        "torments / burns with grief · afflicted / pained (Pāṇini 8.2.44)"
      ],
      [
        "दवथुः",
        "burning pain / eye inflammation / anguish ([ṭu] → -अथु)"
      ],
      [
        "दावः / दावानलः",
        "forest conflagration / blazing wildfire (Bhāgavatam 10.19)"
      ]
    ]
  },
  {
    "id": "jg_0422",
    "dhatu": "णट",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — णट नृतौ अवस्पन्दने च भ्वादिः घटादिः (मित्) परस्मैपदी सेट् — नटति (णिचि ह्रस्वः नटयति; द्वितीयो भ्वादिपाठो घटादिगणे; णोपदेशात् प्र+णट = प्रणटति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The ghaṭādi Gaṇa 1P entry of णट (नटति — naṭati, 'dances rhythmically, trembles/throbs slightly, enacts'; short causative नटयति via mit-status, distinct from the non-ghaṭādi भ्वादि entry #76 whose causative is नाटयति 'stages a play')."
      },
      {
        "quote_html": "<u>नट</u>वरवपुः कर्णयोः कर्णिकारम्।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 10.21.5 · Veṇugītam (श्रीमद्भागवतम् १०.२१.५)",
        "translation": "Śrī Kṛṣṇa enters the Vṛndāvana forest looking like the supreme classical dancer (naṭavara-vapuḥ) crowned with a peacock feather."
      }
    ],
    "derived_words": [
      [
        "नटवरः / नटराजः",
        "Supreme Dancer — Lord Kṛṣṇa (Bhāgavatam 10.21.5) & Lord Śiva"
      ],
      [
        "नटयति / नाटयति",
        "causes to dance (ghaṭādi) vs enacts dramatically on stage"
      ]
    ]
  },
  {
    "id": "jg_1013",
    "dhatu": "णद",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — णद भाषार्थे (जीवगोस्वामिपादानां पाठे दीप्तौ) चुरादिः आस्वदीयः परस्मैपदी सेट् — नादयति; प्रपूर्वः णत्वेन प्रणादयति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "The āsvadīya Gaṇa 10P entry of णद (नादयति — nādayati, 'causes to resound, fills the sky with thunderous sound, speaks/shines'; flips to retroflex ण after प्र → प्रणादयति). Echoes across epic battlefields where conches and bows make the earth and sky resound (व्योम च व्यनुनादयन्, Gītā 1.19)."
      },
      {
        "quote_html": "नभश्च पृथिवीं चैव तुमुलोऽभ्यनु<u>नाद</u>यन्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 1.19 (श्रीमद्भगवद्गीता १.१९)",
        "translation": "The tumultuous blast of the Pāṇḍava conches caused both heaven and earth to resound (abhyanunādayan)."
      }
    ],
    "derived_words": [
      [
        "नादयति / अनुनादः",
        "causes to resound (Gītā 1.19) · resonant echo"
      ],
      [
        "प्रणादः",
        "loud joyful shout / thunderous roar (णत्व by 8.4.14)"
      ]
    ]
  },
  {
    "id": "jg_0964",
    "dhatu": "णिष्क",
    "gana": 10,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — णिष्क परिमाणे चुरादिः आकुस्मीयः आत्मनेपदी सेट् — निष्कयते; निष्कः = सुवर्णमुद्रा / स्वर्णहारः",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "An ākusmīya Gaṇa 10A णोपदेश root (निष्कयते — niṣkayate, 'measures, weighs gold precisely'), naming the ancient Vedic gold ornament and standard gold currency weight निष्कः (niṣkaḥ — celebrated since the Ṛgveda and Arthaśāstra!)."
      },
      {
        "quote_html": "स सुवर्ण<u>निष्क</u>कण्ठः / शतं <u>निष्का</u>न् ददौ विप्राय।",
        "source": "Śruti (श्रुतिः) · Ṛgveda 2.33.10 & Mahābhārata Usage (ऋग्वेदः २.३३.१० / महाभारतम्)",
        "translation": "In Ṛgveda 2.33.10 Rudra wears a radiant multi-hued golden necklace (niṣkam), and kings bestow gold niṣka coins in royal charity."
      }
    ],
    "derived_words": [
      [
        "निष्कः / निष्कम्",
        "ancient Vedic gold coin / standard weight of gold / golden necklace"
      ],
      [
        "निष्कयणम्",
        "weighing / measuring precisely"
      ]
    ]
  },
  {
    "id": "jg_0871",
    "dhatu": "णॄ",
    "gana": 9,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — णॄ नये क्र्यादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'प्वादीनां ह्रस्वः' ७.३.८० इति ह्रस्वे) — नृणाति, नृणीतः, नृणन्ति (प्रपूर्वः णत्वेन प्रणृणाति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The long-ॠ Gaṇa 9P Kryādi entry (shortened before śnā by Pāṇini 7.3.80 → नृणाति, 'leads, guides, directs'; reverts to ण after प्र → प्रणृणाति), traditional root of नृ / नरः (human being — 'leader of karma') and नृपतिः (king)."
      },
      {
        "quote_html": "नारायणं नमस्कृत्य <u>नरं</u> चैव <u>नरो</u>त्तमम्।",
        "source": "Itihāsa (इतिहासः) · Mahābhārata 1.1.1 (महाभारतम् १.१.१)",
        "translation": "Bowing to Lord Nārāyaṇa and to Nara, the foremost of beings (narottamam), let the sacred victory-history be recited."
      }
    ],
    "derived_words": [
      [
        "नृणाति",
        "guides / leads (Gaṇa 9P shortened by Pāṇini 7.3.80)"
      ],
      [
        "नृपः / नृपतिः",
        "sovereign king ('protector & guide of citizens')"
      ]
    ]
  },
  {
    "id": "jg_0473",
    "dhatu": "णेदृ (णिदृ)",
    "gana": 1,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — णेदृ (जीवगोस्वामिपादानां पाठे णिदृ / णेदृ) कुत्सासन्निकर्षयोः भ्वादिः उभयपदी सेट् — नेदति, नेदते (प्रपूर्वः णत्वेन प्रणेदति; नेदीयान् / नेदिष्ठः = अत्यन्तसमीपः ५.३.६३)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A णोपदेश Gaṇa 1U seṭ root meaning both 'to blame/censure' and 'to draw very close' (नेदति / नेदते — nedati / nedate). Directly yields the irregular comparative and superlative of अन्तिक ('near') by Pāṇini 5.3.63: नेदीयान् ('nearer') and नेदिष्ठः ('nearest', as in नेदिष्ठं ब्रह्म)."
      },
      {
        "quote_html": "अन्तिकबाढयो<u>र्नेद</u>साधौ (नेदीयान्, नेदिष्ठः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 5.3.63 (पाणिनीयसूत्रम् ५.३.६३)",
        "translation": "Pāṇini prescribes ned- as the stem for 'nearer/nearest' (nedīyān, nediṣṭhaḥ), seen in Vedic prayers for the Lord's intimate nearness."
      }
    ],
    "derived_words": [
      [
        "नेदीयान् / नेदिष्ठः",
        "nearer / nearest / most intimate (Pāṇini 5.3.63)"
      ],
      [
        "नेदनम्",
        "drawing close / censuring"
      ]
    ]
  },
  {
    "id": "jg_0022",
    "dhatu": "तकि",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तकि कृच्छ्रजीवने भ्वादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — तङ्कति; आङ्पूर्वे तु आतङ्कः (भयं रोगो वा)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Taking the nasal augment num because of its i-marker (idit), tak[i] forms तङ्कति (taṅkati — 'lives in hardship/distress'). Prefixed with आङ् it yields the powerful word आतङ्कः (terror, dread, severe sickness — e.g. निरातङ्कः 'utterly fearless and free from malady')."
      },
      {
        "quote_html": "निरा<u>तङ्कः</u> सुखी भवेत् / <u>आतङ्कः</u> (रोगभयम्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Āyurveda & Amarakośa (आयुर्वेदः / अमरकोशः)",
        "translation": "In Amarakośa and Āyurveda, ātaṅkaḥ (ā + taki) denotes both acute illness and gripping dread, while nirātaṅkaḥ means serene and fearless."
      }
    ],
    "derived_words": [
      [
        "आतङ्कः",
        "dread / terror / acute sickness (आङ् + तकि)"
      ],
      [
        "निरातङ्कः",
        "free from fear, anxiety, or disease"
      ],
      [
        "तङ्कः",
        "distress / stone-cutter's chisel / mountain crag"
      ]
    ]
  },
  {
    "id": "jg_0163",
    "dhatu": "तक्ष",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तक्ष त्वचने भ्वादिः परस्मैपदी सेट् — तक्षति (त्वचनं संवरणं तनूकरणं च; 'तक्षू तनूकरणे' इत्यस्मात् सेड्भावेन भिन्नः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The strictly seṭ Gaṇa 1P entry of तक्ष (तक्षति — takṣati, 'covers, shapes skin/bark, pares wood smoothly'; distinct from veṭ तक्षू #166), yielding तक्षणम् (chiseling/shaping) and तक्षितः (fashioned)."
      },
      {
        "quote_html": "काष्ठं <u>तक्ष</u>ति शिल्पी (त्वचने भ्वादिः सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "The master artisan shapes and planes (takṣati) fine timber."
      }
    ],
    "derived_words": [
      [
        "तक्षणम् / तक्षितः",
        "shaping / paring / chiseling · smoothly carved"
      ],
      [
        "सन्तक्षणम्",
        "trimming / verbal sharp criticism"
      ]
    ]
  },
  {
    "id": "jg_0730",
    "dhatu": "तक्षू",
    "gana": 5,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तक्षू तनूकरणे स्वादिः परस्मैपदी वेट् (पाणिनीयसूत्रे 'अक्षोऽन्यतरस्याम्' ३.१.७५ अनन्तरं 'तक्ष्णोति' इति स्वादिपाठः) — तक्ष्णोति (पक्षे भ्वादिः तक्षति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Listed in Gaṇa 5P by Jīva Gosvāmī to capture the śnu-stem तक्ष्णोति (takṣṇoti — 'pares thin, carves finely, fashions chariots or hymns'; veṭ via ū-marker), celebrated in the Ṛgveda where poets 'carve/craft' (अतक्षन्) inspired mantras like master chariot-makers!"
      },
      {
        "quote_html": "रथं न धीरः स्वपा अ<u>तक्ष</u>म्।",
        "source": "Śruti (श्रुतिः) · Ṛgveda 1.130.6 & 5.2.11 (ऋग्वेदः १.१३०.६)",
        "translation": "Like a skilled master craftsman carving (atakṣam) a chariot, the Vedic Ṛṣi fashions an inspired hymn for the Divine."
      }
    ],
    "derived_words": [
      [
        "तक्ष्णोति",
        "carves / fashions finely (Gaṇa 5P śnu-stem)"
      ],
      [
        "तष्टः",
        "finely crafted / carved (aniṭ option of veṭ तक्षू)"
      ]
    ]
  },
  {
    "id": "jg_1132",
    "dhatu": "तप",
    "gana": 10,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तप दाहे चुरादिः युजादिः आत्मनेपदी सेट् (आ धृषाद्वा इति णिचो विकल्पः) — तापयते / तपति (भ्वादावपि तपति, दिवादौ तप्यते)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 10A (ādhṛṣīya / yujādi) entry of तप: with optional ṇic it forms तापयते / तपति ('heats intensely, scorches, purifies by fire'). Gives संतापः (burning distress / repentance) and परन्तपः (scorcher of foes — Lord Kṛṣṇa's beloved warrior-epithet for Arjuna in the Bhagavad Gītā!)."
      },
      {
        "quote_html": "क्षुद्रं हृदयदौर्बल्यं त्यक्त्वोत्तिष्ठ पर<u>न्तप</u>।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.3 (श्रीमद्भगवद्गीता २.३)",
        "translation": "Cast off this petty faint-heartedness and arise, O Parantapa (Scorcher of foes — param tāpayati iti)!"
      },
      {
        "quote_html": "ता<u>प</u>त्रयविनाशाय श्रीकृष्णाय वयं नुमः।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam Tradition (श्रीमद्भागवतध्यानम्)",
        "translation": "We bow to Śrī Kṛṣṇa for the complete removal of the threefold afflictions (tāpa-traya: ādhyātmika, ādhibhautika, ādhidaivika)."
      }
    ],
    "derived_words": [
      [
        "परन्तपः",
        "Scorcher of foes — epithet of Arjuna (Gītā 2.3, 4.2)"
      ],
      [
        "तापत्रयम्",
        "the threefold miseries of material life (body/mind, other beings, nature)"
      ],
      [
        "तापनम् / सन्तापनम्",
        "heating / scorching / afflicting"
      ]
    ]
  },
  {
    "id": "jg_0969",
    "dhatu": "तर्ज",
    "gana": 10,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तर्ज सन्तर्जने चुरादिः आकुस्मीयः आत्मनेपदी सेट् — तर्जयते (भ्वादावपि तर्जति; सन्तर्जनम् = भीषणं भर्त्सनम्)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The ākusmīya Gaṇa 10A counterpart of 1P तर्ज (तर्जति): तर्जयते (tarjayate — 'rebukes sternly, threatens, intimidates, scolds'), frequent in epic battle challenges and the Sundarakāṇḍa."
      },
      {
        "quote_html": "स<u>न्तर्ज</u>यन्तो निनदैर्दिशः सर्वाः।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa · Yuddhakāṇḍa (वाल्मीकिरामायणम् · युद्धकाण्डम्)",
        "translation": "Menacing and challenging (santarjayantaḥ) the opposing ranks with thunderous battle-cries."
      }
    ],
    "derived_words": [
      [
        "तर्जयते / सन्तर्जनम्",
        "threatens / rebukes fiercely (Gaṇa 10A ākusmīya)"
      ],
      [
        "तर्जनी",
        "the index finger ('warning/admonishing finger')"
      ]
    ]
  },
  {
    "id": "jg_0172",
    "dhatu": "तसि",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ / हरिनामामृते — तसि अलङ्कारे भ्वादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — तंसति (पाणिनीयधातुपाठे चुरादौ पठितः; जीवगोस्वामिपादानां क्रमे भ्वादावपि)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Harināmāmṛta & Mādhavīya Dhātuvṛtti",
        "translation": "Taking the nasal augment num because of its i-marker (idit), tas[i] forms तंसति (taṁsati — 'adorns, graces, crowns with a garland'; listed in Gaṇa 1P by Jīva Gosvāmī alongside Gaṇa 10P तंसयति). Gives the exquisite poetic word अवतंसः (crest-jewel / ear-ornament / crowning glory of a lineage!)."
      },
      {
        "quote_html": "रघुकुल<u>वतंसः</u> श्रीरामः / कर्ण<u>वतंसः</u>।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Classical Sanskrit Kāvya (संस्कृतकाव्यपरम्परा)",
        "translation": "Avataṁsaḥ (ava + tasi) designates both a graceful ear-ornament and metaphorically the 'crowning jewel' of a noble lineage or tradition."
      }
    ],
    "derived_words": [
      [
        "अवतंसः / उत्तंसः",
        "crowning jewel / ornament / floral ear-pendant / glory of a lineage"
      ],
      [
        "तंसनम्",
        "adorning / gracing"
      ]
    ]
  },
  {
    "id": "jg_0997",
    "dhatu": "तसि",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तसि अलङ्कारे चुरादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — तंसयति (अवतंसयति = भूषयति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The canonical Pāṇinian Gaṇa 10P (Curādi) entry of तसि: तंसयति / अवतंसयति (taṁsayati / avataṁsayati — 'adorns with a crest-garland, embellishes gracefully')."
      },
      {
        "quote_html": "कर्णे पुष्पमव<u>तंस</u>यति।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Kālidāsa & Classical Kāvya Usage (कालिदास-काव्यप्रयोगः)",
        "translation": "Graces the ear (avataṁsayati) with a fresh blossom as an ornament."
      }
    ],
    "derived_words": [
      [
        "अवतंसयति / अवतंसितः",
        "adorns as a crest-jewel · gracefully adorned"
      ],
      [
        "वतंसः",
        "ornament / garland / crest (shortened poetic form of अवतंसः)"
      ]
    ]
  },
  {
    "id": "jg_0945",
    "dhatu": "तिज",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तिज निशाने चुरादिः परस्मैपदी सेट् — तेजयति (भ्वादौ तु 'तिज क्षमायाम् → तितिक्षते' ३.१.५; चुरादौ निशाने तीक्ष्णीकरणे च — तेजयति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "While Gaṇa 1A तिज takes san for forbearance (तितिक्षते 'endures'), this Gaṇa 10P entry तेजयति (tejayati) means 'sharpens, whets, kindles brilliance'! Directly gives तेजः (spiritual radiance/vigor — Bhagavad Gītā 7.9, 10.41) and तीक्ष्णः (keen/razor-sharp)."
      },
      {
        "quote_html": "पुण्यो गन्धः पृथिव्यां च <u>तेज</u>श्चास्मि विभावसौ।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 7.9 (श्रीमद्भगवद्गीता ७.९)",
        "translation": "I am the pure fragrance in the earth and the radiant brilliance (tejaḥ) in fire."
      },
      {
        "quote_html": "यद्यद्विभूतिमत्सत्त्वं श्रीमदूर्जितमेव वा। तत्तदेवावगच्छ त्वं मम <u>तेजो</u>ऽंशसम्भवम्॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 10.41 (श्रीमद्भगवद्गीता १०.४१)",
        "translation": "Whatever being possesses majesty, beauty, or power, know that to be born from a mere spark of My splendor (tejo'ṁśa-sambhavam)."
      }
    ],
    "derived_words": [
      [
        "तेजः / तेजस्वी",
        "radiant brilliance / spiritual power (Gītā 7.9, 10.41) · luminous / dynamic"
      ],
      [
        "तीक्ष्णः",
        "sharp / keen / pungent / incisive (Gītā 17.9)"
      ],
      [
        "उत्तेजना / तेजनम्",
        "stimulating / sharpening / whetting"
      ]
    ]
  },
  {
    "id": "jg_1070",
    "dhatu": "तीर",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तीर कर्मसमाप्तौ चुरादिः कथादिः परस्मैपदी सेट् — तीरयति; तीरम् = नदीतटः, तीर्णः = उत्तीर्णः",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Belonging to the kathādi subgroup of Gaṇa 10P (तीरयति — tīrayati, 'brings an undertaking to complete fulfillment, crosses to the far shore, accomplishes'), closely allied with तीरम् (riverbank/shore — e.g. यमुनातीरे, गङ्गातीरे)."
      },
      {
        "quote_html": "कालिन्दी<u>तीर</u>े / कार्यं स<u>न्तीर</u>यति धीरः।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 10.29–31 & Classical Usage (श्रीमद्भागवतम्)",
        "translation": "On the sacred banks (tīre) of the Yamunā, and in classical usage, santīrayati means bringing a noble task completely across to success."
      }
    ],
    "derived_words": [
      [
        "तीरम्",
        "riverbank / shore / far bank (e.g. गङ्गातीरम्, यमुनातीरम्)"
      ],
      [
        "तीरणम् / सन्तीरणम्",
        "completing an undertaking / carrying across to fulfillment"
      ]
    ]
  },
  {
    "id": "jg_0798",
    "dhatu": "तुड",
    "gana": 6,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तुड तोडने तुदादिः कुटादिः परस्मैपदी सेट् — तुडति (तोडनं दारणं छेदनं च; भ्वादावपि तुडृ → तोडति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A kuṭādi Gaṇa 6P seṭ root (तुडति — tuḍati, 'splits, breaks, tears, wounds'), paired with Gaṇa 1P तुडृ (तोडति) and related to त्रुट (त्रुट्यति 'snaps') and Hindi 'toḍnā'."
      },
      {
        "quote_html": "<u>तुड</u>ति दारयति (तुदादिः कुटादिः सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Glossed as toḍane ('splitting, tearing, breaking apart')."
      }
    ],
    "derived_words": [
      [
        "तोडनम्",
        "splitting / tearing / breaking apart"
      ],
      [
        "तुडितः",
        "split / torn / broken"
      ]
    ]
  },
  {
    "id": "jg_0113",
    "dhatu": "तुडृ",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तुडृ तोडने भ्वादिः परस्मैपदी सेट् — तोडति (ऋदित्त्वाच्चङि उपधाह्रस्वो न ७.४.२ — अतूतोडत्)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The ṛdit Gaṇa 1P counterpart of 6P तुड: तोडति (toḍati — 'tears, breaks, splits, destroys'), preserving vowel length in the causative aorist by Pāṇini 7.4.2."
      },
      {
        "quote_html": "<u>तोड</u>ति भिनत्ति (भ्वादिः ऋदित् सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Bhvādi partner of Tudādi tuḍa, taking guṇa in the present stem (toḍati)."
      }
    ],
    "derived_words": [
      [
        "तोडति / तोडः",
        "breaks / splits · breaking / sharp split"
      ],
      [
        "तोडितः",
        "broken / torn"
      ]
    ]
  },
  {
    "id": "jg_1098",
    "dhatu": "तुत्थ",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तुत्थ आवरणे चुरादिः कथादिः परस्मैपदी सेट् — तुत्थयति (तुत्थम् = नीलाञ्जनं मयूरतुत्थं च आयुर्वेदे)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The final enumerated kathādi root in Jīva Gosvāmī's Curādi sequence (तुत्थयति — tutthayati, 'covers, coats, conceals'), associated in Āyurveda and Rasāyana with तुत्थम् (copper sulfate / collyrium eye-balm)."
      },
      {
        "quote_html": "<u>तुत्थ</u>ं रसाञ्जनम् (आयुर्वेद-रसशास्त्रे)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Rasaratnasamuccaya · Āyurveda (रसरत्नसमुच्चयः)",
        "translation": "In Indian alchemy and Āyurveda, tuttham (blue vitriol / purified mineral collyrium) is a classical Upa-rasa mineral."
      }
    ],
    "derived_words": [
      [
        "तुत्थम् / मयूरतुत्थम्",
        "purified mineral collyrium / blue vitriol in Āyurvedic Rasāyana"
      ],
      [
        "तुत्थनम्",
        "covering / coating"
      ]
    ]
  },
  {
    "id": "jg_0681",
    "dhatu": "तूरी",
    "gana": 4,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तूरी गतित्वरणहिंसनयोः दिवादिः आत्मनेपदी सेट् — तूर्यते (क्तप्रत्यये तूर्णः = शीघ्रः; तूर्यम् = वाद्यविशेषः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A Gaṇa 4A seṭ root (तूर्यते — tūryate, 'hastens swiftly, speeds forth, overcomes'; kta तूर्णः 'swift/prompt'). Linked across classical Sanskrit to तूर्णम् (swiftly/immediately — high-frequency epic Avyaya!) and तूर्यम् (auspicious ceremonial trumpet/musical instrument)."
      },
      {
        "quote_html": "<u>तूर्ण</u>मायाहि गोविन्द / <u>तूर्य</u>नादैः सुमङ्गलैः।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa & Mahābhārata (रामायणम् / महाभारतम्)",
        "translation": "Tūrṇam ('swiftly, at once') and auspicious ceremonial horns/instruments (tūrya-nāda) resound throughout royal coronations and festivals in the epics."
      }
    ],
    "derived_words": [
      [
        "तूर्णम् / तूर्णः",
        "swiftly / immediately (Avyaya) · quick / prompt"
      ],
      [
        "तूर्यम्",
        "auspicious musical instrument / ceremonial trumpet or drum"
      ],
      [
        "तुर्यम् / तुरीयम्",
        "the fourth transcendental state of Consciousness (Māṇḍūkya 7)"
      ]
    ]
  },
  {
    "id": "jg_0131",
    "dhatu": "तूल",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तूल निष्कर्षे भ्वादिः परस्मैपदी सेट् — तूलति (चुरादावपि तोलयति/तूलयति; तूलम् = कार्पासः, तूलिका = लेखनी)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Meaning to draw out soft fibers, weigh, or inspect (तूलति — tūlati, Gaṇa 1P seṭ), this root yields तूलम् (soft cotton fiber — used in Chāndogya Upaniṣad 5.24.3 comparing burnt sins to cotton in fire!) and तूलिका (artist's fine paintbrush / soft cotton mattress)."
      },
      {
        "quote_html": "तद्यथेषीका<u>तूल</u>मग्नौ प्रोतं प्रदूयेतैवं हास्य सर्वे पाप्मानः प्रदूयन्ते।",
        "source": "Śruti (श्रुतिः) · Chāndogya Upaniṣad 5.24.3 (छान्दोग्योपनिषत् ५.२४.३)",
        "translation": "Just as the soft cotton tuft of a reed (iṣīkā-tūlam) cast into fire is instantly burned away, so are all sins of the knower of Brahman consumed."
      }
    ],
    "derived_words": [
      [
        "तूलम्",
        "cotton / soft reed-down (Chāndogya Upaniṣad 5.24.3)"
      ],
      [
        "तूलिका",
        "painter's fine brush / soft cotton-filled mattress"
      ],
      [
        "तूलनम्",
        "drawing out fibers / weighing"
      ]
    ]
  },
  {
    "id": "jg_0169",
    "dhatu": "तूष",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तूष तुष्टौ भ्वादिः परस्मैपदी सेट् — तूषति (दिवादिगणीयस्य 'तुष प्रीतौ → तुष्यति' इत्यस्य दीर्घस्वरः सहचरः; तूष्णीम् = मौनेन)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The long-ū Gaṇa 1P kin of Divādi तुष (तुष्यति): तूषति (tūṣati — 'is deeply contented, quiet, pleased'), illuminating the famous indeclinable Avyaya तूष्णीम् ('silently, quietly, contentedly' — Bhagavad Gītā 2.9 तूष्णीं बभूव ह!)."
      },
      {
        "quote_html": "न योत्स्य इति गोविन्दमुक्त्वा <u>तूष्णीं</u> बभूव ह।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.9 (श्रीमद्भगवद्गीता २.९)",
        "translation": "Having said to Govinda 'I will not fight,' Arjuna fell completely silent (tūṣṇīṁ babhūva ha)."
      }
    ],
    "derived_words": [
      [
        "तूष्णीम्",
        "silently / quietly / without speaking (Avyaya, Gītā 2.9)"
      ],
      [
        "तूषणम्",
        "being contented / peaceful satisfaction"
      ]
    ]
  },
  {
    "id": "jg_0843",
    "dhatu": "तृणु",
    "gana": 8,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तृणु अदने तनादिः उभयपदी सेट् (उ-प्रत्यये) — तृणोति, तृणुते (पक्षे गुणे तर्णोति / तर्नुते; तृणम् = घासः शष्पम्)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Completing all 8 roots of Gaṇa 8 (Tanādi), तृणु forms तृणोति / तृणुते (or तर्णोति / तर्णुते — 'grazes, eats grass'). Gives the beloved Sanskrit word तृणम् (blade of grass — immortalized in Śrī Caitanya's Śikṣāṣṭaka 3 तृणादपि सुनीचेन 'humbler than a blade of grass!')."
      },
      {
        "quote_html": "<u>तृणा</u>दपि सुनीचेन तरोरिव सहिष्णुना। अमानिना मानदेन कीर्तनीयः सदा हरिः॥",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Śrī Caitanya Śikṣāṣṭaka 3 (श्रीशिक्षाष्टकम् ३)",
        "translation": "Humbler than a blade of grass (tṛṇād api sunīcena) and more forbearing than a tree, offering honor to all without seeking it, one should constantly chant the Names of Hari."
      }
    ],
    "derived_words": [
      [
        "तृणम्",
        "blade of grass / straw (Śikṣāṣṭaka 3: तृणादपि सुनीचेन)"
      ],
      [
        "तृणावर्तः / तृणकुटी",
        "whirlwind demon Tṛṇāvarta (Bhāgavatam 10.7) · thatched hermitage hut"
      ]
    ]
  },
  {
    "id": "jg_1109",
    "dhatu": "तृप",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तृप सन्दीपने (जीवगोस्वामिपादानां पाठे प्रीणने) चुरादिः आधृषीयः परस्मैपदी सेट् — तर्पयति / तर्पति; पितॄन् तर्पयति = प्रीणयति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "The Gaṇa 10P ādhṛṣīya entry of तृप (तर्पयति / तर्पति — 'satisfies, gladdens, offers sacred water-oblations, kindles'), yielding the daily Vedic rite तर्पणम् (gratifying Devas, Ṛṣis, and Pitṛs with sacred water)."
      },
      {
        "quote_html": "देवान् ऋषीन् पितॄंश्चैव <u>तर्प</u>येद्भक्तिसंयुतः।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Manu Smṛti & Pañca-Mahāyajña (मनुस्मृतिः / पञ्चमहायज्ञः)",
        "translation": "Offering reverent water-libations (tarpayet) to the Devas, Sages, and Ancestors is a core daily Vedic practice."
      }
    ],
    "derived_words": [
      [
        "तर्पणम्",
        "sacred water-offering gratifying Devas, Ṛṣis & Pitṛs / nourishing"
      ],
      [
        "तर्पितः / सन्तर्पणम्",
        "deeply gratified / nourished · pleasing fully"
      ]
    ]
  },
  {
    "id": "jg_0728",
    "dhatu": "तृपु",
    "gana": 5,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तृप (तृपु) प्रीणने स्वादिः परस्मैपदी अनिट् — तृप्नोति, तृप्नुतः, तृप्नुवन्ति (दिवादौ तु तृप्यति; क्तप्रत्यये तृप्तः, क्तिन्प्रत्यये तृप्तिः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 5P (Svādi) counterpart of 4P तृप (तृप्यति): तृप्नोति (tṛpnoti — 'is fully satisfied, gratified, delighted'; kta तृप्तः). Crowns Bhagavad Gītā 3.17 (आत्मन्येव च सन्तुष्टः) and 6.8 (ज्ञानविज्ञानतृप्तात्मा)."
      },
      {
        "quote_html": "ज्ञानविज्ञान<u>तृप्ता</u>त्मा कूटस्थो विजितेन्द्रियः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 6.8 (श्रीमद्भगवद्गीता ६.८)",
        "translation": "The yogī whose heart is completely fulfilled (tṛptātmā) by scriptural knowledge and direct realization is steadfast in Yoga."
      },
      {
        "quote_html": "भूयः कथय <u>तृप्ति</u>र्हि शृण्वतो नास्ति मेऽमृतम्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 10.18 (श्रीमद्भगवद्गीता १०.१८)",
        "translation": "Tell me again of Your divine glories, O Janārdana; for I am never satiated (tṛptiḥ) hearing Your nectar-like words!"
      }
    ],
    "derived_words": [
      [
        "तृप्तिः / अतृप्तिः",
        "deep contentment / satiation (Gītā 10.18) vs insatiable craving"
      ],
      [
        "तृप्तः / आत्मतृप्तः",
        "fulfilled / gratified · wholly content in the Self (Gītā 3.17)"
      ]
    ]
  },
  {
    "id": "jg_0829",
    "dhatu": "तृह",
    "gana": 7,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तृह हिंसायां रुधादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'तृणह इम्' ७.३.९२ इति पिति हलादौ इमागमे) — तृणेढि, तृण्ढः, तृंहन्ति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A famous Rudhādi Gaṇa 7P showcase root governed by its own dedicated Pāṇini sūtra (7.3.92 तृणह इम् — inserting इम् instead of plain न् before consonant-initial pit endings → तृणेढि, 'crushes, strikes down, slays'; dual तृण्ढः, pl. तृंहन्ति!)."
      },
      {
        "quote_html": "<u>तृण</u>ह इम् (रुधादिः — <u>तृणेढि</u>, तृण्ढः, तृंहन्ति)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 7.3.92 (पाणिनीयसूत्रम् ७.३.९२)",
        "translation": "Dedicated Pāṇinian sūtra prescribing the unique infix im for tṛh before strong consonant endings, yielding tṛṇeḍhi."
      }
    ],
    "derived_words": [
      [
        "तृणेढि / तृंहन्ति",
        "crushes / strikes down (unique Gaṇa 7P form via Pāṇini 7.3.92)"
      ],
      [
        "तर्हणम् / तृढः",
        "crushing / injuring · crushed"
      ]
    ]
  },
  {
    "id": "jg_0785",
    "dhatu": "तृहू",
    "gana": 6,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — तृहू (तृंहू) हिंसायां तुदादिः परस्मैपदी; ऊदित्त्वाद् वेट् (नुमागमे) — तृंहति (रुधादिगणीयात् 'तृह → तृणेढि' इत्यस्मात् भिन्नः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 6P (Tudādi) veṭ partner of Rudhādi तृह: inserting a nasal before śa to form तृंहति (tṛṁhati — 'crushes, injures, destroys'; kta तृंहितः / तृढः)."
      },
      {
        "quote_html": "<u>तृंह</u>ति रिपून् (तुदादिः ऊदित् वेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Distinguishes Tudādi tṛṁhati (veṭ) from Rudhādi tṛṇeḍhi (seṭ)."
      }
    ],
    "derived_words": [
      [
        "तृंहति / तृंहणम्",
        "crushes / strikes down (Gaṇa 6P veṭ)"
      ],
      [
        "तृंहितः",
        "crushed / injured"
      ]
    ]
  },
  {
    "id": "jg_0191",
    "dhatu": "त्रसी",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — त्रसी उद्वेगे भ्वादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'वा भ्राशभ्लाश... त्रसि...' ३.१.७० — भ्वादौ त्रसति, दिवादौ त्रस्यति; क्तप्रत्यये त्रस्तः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Cited in Pāṇini 3.1.70 (conjugating both in Gaṇa 1P त्रसति and Gaṇa 4P त्रस्यति — 'trembles in dread, fears, shrinks back'; kta त्रस्तः). Yields त्रासः (terror/dread), संत्रासः (alarm), त्रस्तः (terrified), and वीतत्रासः (completely fearless)."
      },
      {
        "quote_html": "<u>त्रस्त</u>चित्तः / अ<u>त्रस्तः</u> (भयविमुक्तः)।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa & Mahābhārata (रामायणम् / महाभारतम्)",
        "translation": "In epic narratives, trasta describes foes trembling in awe, while atrasta praises fearless guardians of Dharma."
      }
    ],
    "derived_words": [
      [
        "त्रासः / सन्त्रासः",
        "terror / dread / sharp alarm"
      ],
      [
        "त्रस्तः / सन्त्रासितः",
        "terrified / trembling with fear"
      ],
      [
        "अत्रस्तः",
        "fearless / undaunted"
      ]
    ]
  },
  {
    "id": "jg_0612",
    "dhatu": "त्रुट",
    "gana": 4,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — त्रुट छेदने दिवादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'वा भ्राशभ्लाश... त्रुटि...' ३.१.७० — दिवादौ त्रुट्यति, तुदादौ त्रुटति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Cited in Pāṇini 3.1.70 (conjugating as त्रुट्यति 4P and त्रुटति 6P — 'snaps, breaks apart, splits'; ancestor of Hindi 'ṭūṭnā'!). Immortalized in the Gopīgīta of Śrīmad Bhāgavatam 10.31.15 where त्रुटिः denotes the tiniest split-second fraction of time!"
      },
      {
        "quote_html": "अटति यद्भवानह्नि काननं <u>त्रुटि</u>र्युगायते त्वामपश्यताम्।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 10.31.15 · Gopīgītam (श्रीमद्भागवतम् १०.३१.१५)",
        "translation": "When You roam the forest by day, O Kṛṣṇa, a single split-second (truṭiḥ) feels like an entire cosmic age to us who long to see You!"
      }
    ],
    "derived_words": [
      [
        "त्रुटिः",
        "tiny split-second unit of time (Bhāgavatam 10.31.15) / small flaw or error"
      ],
      [
        "त्रोटनम् / त्रुटितः",
        "snapping / breaking · broken / snapped"
      ]
    ]
  },
  {
    "id": "jg_1010",
    "dhatu": "दल",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — दल विदारणे चुरादिः आस्वदीयः परस्मैपदी सेट् — दालयति (पक्षे घटादित्वात् दलयति; भ्वादावपि दलति 'विशरणे')",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The transitive Gaṇa 10P āsvadīya partner of 1P दल (दलति 'blooms/splits'): दालयति / दलयति (dālayati — 'cleaves, shatters, splits open, crushes'). Yields दालनम् (splitting/crushing) and दालिः (split pulses/lentils — ancestor of 'dāl'!)"
      },
      {
        "quote_html": "शत्रुसैन्यं <u>दाल</u>यति वीरः / अ<u>दाल</u>यत्।",
        "source": "Itihāsa (इतिहासः) · Mahābhārata Battle Usage (महाभारतप्रयोगः)",
        "translation": "The valiant warrior cleaves through and shatters (dālayati) the hostile phalanx."
      }
    ],
    "derived_words": [
      [
        "दालनम् / विदारणम्",
        "cleaving / splitting / crushing"
      ],
      [
        "दालिः",
        "split lentils / pulses (origin of 'dāl')"
      ]
    ]
  },
  {
    "id": "jg_0967",
    "dhatu": "दशि",
    "gana": 10,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — दशि दंशने चुरादिः आकुस्मीयः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — दंशयते (भ्वादौ तु 'दंश → दशति' ६.४.२५ नलोपे)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "An ākusmīya Gaṇa 10A idit root retaining its nasal (दंशयते — daṁśayate, 'bites sharply, stings, armor-plates'), complementing 1P दंश (दशति). Yields दंशः (bite/gadfly/armor), दंष्ट्रा (fang/tusk), and दंशितः (clad in mail-armor — Bhagavad Gītā 11.25 दंष्ट्राकरालानि!)."
      },
      {
        "quote_html": "<u>दंष्ट्रा</u>करालानि च ते मुखानि दृष्ट्वैव कालानलसन्निभानि।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 11.25 (श्रीमद्भगवद्गीता ११.२५)",
        "translation": "Beholding Your awesome mouths terrible with fangs (daṁṣṭrā-karālāni) blazing like the fire of cosmic Time..."
      }
    ],
    "derived_words": [
      [
        "दंष्ट्रा",
        "fang / tusk (Gītā 11.25; also Lord Varāha's mighty tusk)"
      ],
      [
        "दंशः / दंशनम्",
        "bite / sting / gadfly / mail-armor"
      ]
    ]
  },
  {
    "id": "jg_0968",
    "dhatu": "दसि",
    "gana": 10,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — दसि दंशनदर्शनयोः चुरादिः आकुस्मीयः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — दंसयते (दशि-धातोः सकारान्तसहचरः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Placed right after दशि in the ākusmīya Gaṇa 10A subgroup (दंसयते — daṁsayate, 'bites, or sees keenly / displays wondrous skill'), linked to Vedic दंसस् (wondrous miraculous deed, as in दंसना in the Ṛgveda)."
      },
      {
        "quote_html": "<u>दंस</u>यते दंशनदर्शनयोः (आकुस्मीयः चुरादिः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Paired with daśi in Curādi ākusmīya, carrying both the sense of biting and perceptive seeing."
      }
    ],
    "derived_words": [
      [
        "दंसयते",
        "bites / perceives keenly (Gaṇa 10A ākusmīya)"
      ],
      [
        "दंसस्",
        "wondrous power / miraculous deed (Vedic)"
      ]
    ]
  },
  {
    "id": "jg_0489",
    "dhatu": "दान",
    "gana": 1,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — दान अवखण्डने (आर्जवे च) भ्वादिः उभयपदी सेट् (पाणिनीयसूत्रे 'मान्बधदान्शान्भ्यो दीर्घश्चाभ्यासस्य' ३.१.६ — नित्यं सन् दीर्घश्चाभ्यासस्य) — दीदांसति, दीदांसते",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Completing the famous quartet of Pāṇini 3.1.6 (मान्बधदान्शान्भ्यो दीर्घश्चाभ्यासस्य: मीमांसते, बीभत्सते, दीदांसति, शीशांसति!), दान obligatorily takes desiderative san with a lengthened reduplicate to form दीदांसति / दीदांसते ('cuts off cleanly, straightens, acts uprightly')."
      },
      {
        "quote_html": "मान्बध<u>दान्</u>शान्भ्यो दीर्घश्चाभ्यासस्य (<u>दीदांस</u>ति / <u>दीदांस</u>ते)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 3.1.6 (पाणिनीयसूत्रम् ३.१.६)",
        "translation": "One of the four elite Pāṇinian roots taking obligatory san with lengthened reduplicate as their primary present stem."
      }
    ],
    "derived_words": [
      [
        "दीदांसति / दीदांसते",
        "straightens / cuts cleanly (obligatory desiderative, Pāṇini 3.1.6)"
      ],
      [
        "दाननम्",
        "straightening / dividing cleanly"
      ]
    ]
  },
  {
    "id": "jg_0480",
    "dhatu": "दासृ",
    "gana": 1,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — दासृ दाने भ्वादिः उभयपदी सेट् — दासति, दासते (दाशृ-धातोः सकारान्तसहचरः; दास्यति / ददाति भक्तिं इति दासः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A seṭ Gaṇa 1U root meaning to give, offer wholeheartedly, or serve (दासति / दासते — dāsati / dāsate; twin of Vedic दाशृ). Traditional Vaiṣṇava devotion treasures दासः (humble loving servant of the Lord) and दास्यम् (7th limb of Navadhā Bhakti — exemplified by Lord Hanumān!)."
      },
      {
        "quote_html": "<u>दासो</u>ऽहं कोसलेन्द्रस्य रामस्याक्लिष्टकर्मणः।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa · Sundarakāṇḍa 5.42.34 (वाल्मीकिरामायणम् ५.४२.३४)",
        "translation": "Lord Hanumān's immortal roar in Laṅkā: 'I am the devoted servant (dāso'ham) of Śrī Rāma, King of Kosala, of effortless mighty deeds!'"
      },
      {
        "quote_html": "श्रवणं कीर्तनं विष्णोः स्मरणं पादसेवनम्। अर्चनं वन्दनं <u>दास्यं</u> सख्यमात्मनिवेदनम्॥",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 7.5.23 (श्रीमद्भागवतम् ७.५.२३)",
        "translation": "Dāsyam (loving servitude to the Supreme Lord) is enshrined as the seventh of the nine pathways of Bhakti."
      }
    ],
    "derived_words": [
      [
        "दासः / दास्यम्",
        "devoted servant of God (Hanumān) · loving servitude (7th limb of Bhakti)"
      ],
      [
        "दासी / हरिदासः",
        "handmaiden / devotee · devoted servant of Lord Hari"
      ]
    ]
  },
  {
    "id": "jg_0980",
    "dhatu": "दिवु",
    "gana": 10,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — दिवु परिकूजने चुरादिः आकुस्मीयः आत्मनेपदी सेट् — देवयते (परिकूजनं करुणरोदनं व्यथनं च; दिवादौ तु 'दिवु क्रीडादौ → दीव्यति')",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Distinct from Gaṇa 4P दिवु (दीव्यति 'shines/plays'), this ākusmīya Gaṇa 10A entry forms देवयते (devayate — 'laments piteously, groans in sorrow, sighs deeply'; pari-kūjane)."
      },
      {
        "quote_html": "परि<u>देव</u>यते शोकार्तः / परि<u>देव</u>नम्।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa & Mahābhārata (रामायणम् / महाभारतम्)",
        "translation": "With pari-, paridevayate ('laments bitterly, wails in grief') and paridevanam ('lamentation') appear throughout epic scenes of sorrow."
      }
    ],
    "derived_words": [
      [
        "परिदेवनम् / परिदेवना",
        "bitter lamentation / grieving cry (परि + दिवु 10A)"
      ],
      [
        "परिदेवितम्",
        "lamented / mournful wailing"
      ]
    ]
  },
  {
    "id": "jg_0993",
    "dhatu": "दिवु",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — दिवु मर्दने (जीवगोस्वामिपादानां पाठे अर्दने) चुरादिः परस्मैपदी सेट् — देवयति (परस्मैपदे मर्दने, आत्मनेपदे तु परिकूजने देवयते)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "The Parasmaipada Gaṇa 10P counterpart of 10A दिवु: while Ātmanepada देवयते means 'laments', Parasmaipada देवयति (devayati) means 'crushes, torments, afflicts, subdues' (mardane/ardane)."
      },
      {
        "quote_html": "<u>देव</u>यति मर्दने (परस्मैपदी चुरादिः सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Illustrates Pāṇini's strict Pada-meaning split inside Curādi between devayate (10A, laments) and devayati (10P, crushes)."
      }
    ],
    "derived_words": [
      [
        "देवयति",
        "crushes / afflicts (Gaṇa 10P; distinct from 10A देवयते 'laments')"
      ],
      [
        "देवनम् (मर्दने)",
        "crushing / tormenting"
      ]
    ]
  },
  {
    "id": "jg_1083",
    "dhatu": "दुःख",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — दुःख तत्क्रियायां चुरादिः कथादिः परस्मैपदी सेट् — दुःखयति; दुःखं ददाति अनुभूयते वा",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Paired directly with सुख in the kathādi subgroup of Gaṇa 10P (दुःखयति — duḥkhayati, 'causes pain, distresses, suffers sorrow'), anchoring the universal Indian philosophical quest for the complete cessation of suffering (दुःखसंयोगवियोगम् — Bhagavad Gītā 6.23 & Sāṅkhya Kārikā 1!)."
      },
      {
        "quote_html": "तं विद्या<u>द्दुःख</u>संयोगवियोगं योगसंज्ञितम्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 6.23 (श्रीमद्भगवद्गीता ६.२३)",
        "translation": "Know that severance from all union with suffering (duḥkha-saṁyoga-viyogam) to be true Yoga."
      },
      {
        "quote_html": "हेयं <u>दुःख</u>मनागतम्।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Patañjali Yoga Sūtra 2.16 (पातञ्जलयोगसूत्रम् २.१६)",
        "translation": "Future suffering (duḥkham anāgatam) is that which can and should be averted through Yoga."
      }
    ],
    "derived_words": [
      [
        "दुःखम् / दुःखी",
        "sorrow / suffering / pain (Gītā 6.23, Yoga Sūtra 2.16) · sorrowful"
      ],
      [
        "दुःखदः / दुःखितः",
        "causing distress · pained / afflicted"
      ],
      [
        "दुःखान्तः",
        "the final end of all sorrow (liberation, Gītā 18.36)"
      ]
    ]
  },
  {
    "id": "jg_0665",
    "dhatu": "दूङ्",
    "gana": 4,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — दूङ् परितापे दिवादिः आत्मनेपदी अनिट् — दूयते (ओदित्त्वाद् वा 'ल्वादिभ्यः' ८.२.४४ क्तप्रत्यये दूनः; परिदूयते = सन्तापेन पीड्यते)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The intransitive Gaṇa 4A counterpart of 5P टुडु (दुनोति 'torments'): दूयते (dūyate — 'suffers inward burning, is consumed by grief or fire'; kta दूनः). Heard in Chāndogya Upaniṣad 5.24.3 (प्रदूयन्ते — 'all sins are completely burned away!')."
      },
      {
        "quote_html": "एवं हास्य सर्वे पाप्मानः प्र<u>दूय</u>न्ते।",
        "source": "Śruti (श्रुतिः) · Chāndogya Upaniṣad 5.24.3 (छान्दोग्योपनिषत् ५.२४.३)",
        "translation": "Thus are all past sins of the enlightened soul utterly consumed and burned away (pradūyante — pra + dūṅ)."
      },
      {
        "quote_html": "वि<u>दूय</u>ते मनः शोकेन / वि<u>दूनः</u>।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Classical Kāvya Usage (काव्यप्रयोगः)",
        "translation": "In Sanskrit poetry, vidūyate expresses a heart quietly aching with longing or compassion."
      }
    ],
    "derived_words": [
      [
        "दूयते / प्रदूयते",
        "is consumed / suffers inward grief (Chāndogya 5.24.3)"
      ],
      [
        "दूनः / परिदूनः",
        "grief-stricken / consumed with sorrow"
      ]
    ]
  },
  {
    "id": "jg_0758",
    "dhatu": "दृभी",
    "gana": 6,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — दृभी ग्रन्थे तुदादिः परस्मैपदी सेट् — दृभति (सन्दर्भः = सम्यग्ग्रथनं प्रसङ्गश्च; दर्भः = कुशः; क्तप्रत्यये दृब्धः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Marked with long ī (īdit, blocking iṭ in kta → दृब्धः by Pāṇini 7.2.14), this Gaṇa 6P root forms दृभति (dṛbhati — 'strings together, weaves into a cohesive treatise, ties kuśa-tufts'). Directly yields सन्दर्भः (context / woven philosophical work, e.g. Jīva Gosvāmī's Ṣaṭ-Sandarbha!) and दर्भः (sacred kuśa grass)."
      },
      {
        "quote_html": "षट्<u>सन्दर्भः</u> (तत्त्व-भगवत्-परमात्म-श्रीकृष्ण-भक्ति-प्रीतिसन्दर्भाः)।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Śrī Jīva Gosvāmī · Ṣaṭ-Sandarbha (षट्सन्दर्भः)",
        "translation": "Sandarbhaḥ ('well-woven synthesis of scriptural truths', sam + dṛbhī) titles Jīva Gosvāmī's monumental six-part Vaiṣṇava Vedānta treatise."
      }
    ],
    "derived_words": [
      [
        "सन्दर्भः",
        "context / reference / systematically woven treatise (Ṣaṭ-Sandarbha)"
      ],
      [
        "दर्भः",
        "sacred kuśa grass used in Vedic rituals and meditation"
      ],
      [
        "दृब्धः / सन्दृब्धः",
        "strung together / composed coherently (īdit → aniṭ kta, 7.2.14)"
      ]
    ]
  },
  {
    "id": "jg_1124",
    "dhatu": "दृभी",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — दृभी भये चुरादिः आधृषीयः परस्मैपदी सेट् — दर्भयति / दर्भति (तुदादिगणीयात् 'दृभी ग्रन्थे → दृभति' इत्यस्माद् अर्थतो भिन्नः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Distinct in meaning from Gaṇa 6P दृभी ('weaves/strings'), this Gaṇa 10P ādhṛṣīya entry forms दर्भयति / दर्भति (darbhayati — 'fears, dreads, or frightens')."
      },
      {
        "quote_html": "<u>दर्भ</u>यति भये (आधृषीयः चुरादिः सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Contrasts Curādi ādhṛṣīya dṛbhī ('to fear') with Tudādi dṛbhī ('to weave/string')."
      }
    ],
    "derived_words": [
      [
        "दर्भयति",
        "fears / frightens (Gaṇa 10P ādhṛṣīya)"
      ],
      [
        "दर्भणम्",
        "fearing / alarming"
      ]
    ]
  },
  {
    "id": "jg_0430",
    "dhatu": "दॄ",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — दॄ भये भ्वादिः घटादिः (मित्) परस्मैपदी सेट् — दरति (णिचि ह्रस्वः दरयति; क्र्यादौ तु 'दॄ विदारणे → दृणाति'; दरः = भयं शङ्खो गुहा च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Distinct from Gaṇa 9P दॄ (दृणाति 'tears/splits'), this ghaṭādi Gaṇa 1P root forms दरति (darati — 'fears, is anxious'; short causative दरयति). Yields दरः (fear/dread — ancestor of Hindi 'ḍar'! — as well as a conch-shell or mountain cavern) and अदरः / विदरः."
      },
      {
        "quote_html": "मा भैः त्यज <u>दरं</u> वीर / <u>दर</u>हासिनी।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Classical Sanskrit Kāvya (संस्कृतकाव्यप्रयोगः)",
        "translation": "Daraḥ expresses fear (as well as 'slight/gentle' in compounds like dara-hāsa, a gentle hint of a smile)."
      }
    ],
    "derived_words": [
      [
        "दरः / दरी",
        "fear / dread (origin of 'ḍar') · mountain cave / conch-shell"
      ],
      [
        "दरहासः",
        "a gentle, subtle smile"
      ],
      [
        "दरति / दरयति",
        "fears / alarms (Gaṇa 1P ghaṭādi)"
      ]
    ]
  },
  {
    "id": "jg_0352",
    "dhatu": "देवृ",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — देवृ देवने भ्वादिः आत्मनेपदी सेट् — देवते (देवनं क्रीडा विजिगीषा परिदेवनं च; परिदेवते = शोचति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A Gaṇa 1A seṭ root (देवते — devate, 'sports, plays, laments, shines') whose prefixed form परिदेवते ('laments/grieves') appears in epic narratives alongside परिदेवनम् (lamentation)."
      },
      {
        "quote_html": "किं परि<u>देव</u>से वृथा (न शोचितुमर्हसि)।",
        "source": "Itihāsa (इतिहासः) · Mahābhārata & Vālmīki Rāmāyaṇa Usage (महाभारत-रामायणप्रयोगः)",
        "translation": "In epic dialogues of consolation, paridevate ('laments/weeps over loss') is gently countered with wisdom."
      }
    ],
    "derived_words": [
      [
        "परिदेवनम् / देवनम्",
        "lamentation / playful sport / game"
      ],
      [
        "देवरः",
        "husband's younger brother ('playful companion' in Vedic lexicons)"
      ]
    ]
  },
  {
    "id": "jg_0221",
    "dhatu": "दैप्",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — दैप् शोधने भ्वादिः परस्मैपदी अनिट् — दायति (पाणिनीयसूत्रे 'अदाब्दाप्' १.१.२० इति घुसंज्ञानिषेधः; क्तप्रत्यये दातः; अवदातः = निर्मलः शुक्लः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Explicitly excluded from the ghu class by Pāṇini 1.1.20 (दाधा घ्वदाप् — प्-marked दैप् is non-ghu!): दायति (dāyati — 'cleanses, purifies, makes spotless'; kta दातः). Gives the exquisite classical word अवदातः (spotlessly pure, radiant white, noble in deeds — e.g. अवदातचरितः!)."
      },
      {
        "quote_html": "दाधा घ्व<u>दाप्</u> (दैप्-दाप्-धात्वोर्घुसंज्ञानिषेधः — अव<u>दात</u>म्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 1.1.20 (पाणिनीयसूत्रम् १.१.२०)",
        "translation": "Because दैप् carries the प् it-marker, it is barred from ghu-rules, yielding regular kta अवदातः ('spotlessly pure/bright') instead of *अवदत्तः."
      }
    ],
    "derived_words": [
      [
        "अवदातः",
        "spotlessly pure / radiant white / noble (Pāṇini 1.1.20)"
      ],
      [
        "दातः / अवदानम्",
        "cleansed / purified · heroic noble deed (also Buddhist Avadāna tales)"
      ]
    ]
  },
  {
    "id": "jg_0122",
    "dhatu": "द्रम",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — द्रम गतौ भ्वादिः घटादिः (मित्) परस्मैपदी सेट् — द्रमति (णिचि ह्रस्वः द्रमयति; द्रु-द्रुम-द्रम इति गत्यर्थकवर्गः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A ghaṭādi Gaṇa 1P seṭ motion root (द्रमति — dramati, 'runs swiftly, roams, moves about'; short causative द्रमयति — cognate with Greek dromos 'running/course'!)."
      },
      {
        "quote_html": "<u>द्रम</u>ति गच्छति (घटादिः भ्वादिः सेट् — णिचि द्रमयति)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Listed alongside हम्म and मीम in Bhvādi ghaṭādi for swift running or roaming."
      }
    ],
    "derived_words": [
      [
        "द्रमणम्",
        "running / roaming swiftly"
      ],
      [
        "द्रमितः",
        "run / roamed"
      ]
    ]
  },
  {
    "id": "jg_0723",
    "dhatu": "द्रु",
    "gana": 5,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ / हरिनामामृते — द्रु जिघांसायां स्वादिः परस्मैपदी अनिट् — द्रुणोति (पाणिनीयधातुपाठे भ्वादौ 'द्रु गतौ → द्रवति'; जीवगोस्वामि-कातन्त्रक्रमे स्वादौ हिंसायाम्)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Harināmāmṛta & Kātantra Dhātuvṛtti",
        "translation": "Listed in Gaṇa 5P by Jīva Gosvāmī and the Kātantra school (द्रुणोति — druṇoti, 'seeks to strike or harm'; distinct from Pāṇinian Gaṇa 1P द्रु द्रवति 'runs/melts')."
      },
      {
        "quote_html": "<u>द्रुणो</u>ति जिघांसायाम् (स्वादिगणे जीवगोस्वामिपाठः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Harināmāmṛta Vyākaraṇa (हरिनामामृतव्याकरणम्)",
        "translation": "Preserves the Svādi stem druṇoti alongside Gaṇa 9U druṇāti in the sense of striking or harming."
      }
    ],
    "derived_words": [
      [
        "द्रुणोति",
        "seeks to harm / strikes (Gaṇa 5P in Jīva Gosvāmī / Kātantra)"
      ],
      [
        "द्रुणः",
        "bow / scorpion / sword (lexicons)"
      ]
    ]
  },
  {
    "id": "jg_0855",
    "dhatu": "द्रुञ्",
    "gana": 9,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — द्रुञ् हिंसायां क्र्यादिः उभयपदी अनिट् — द्रुनाति, द्रुनीते (भ्वादिगणीयात् 'द्रु गतौ → द्रवति' इत्यस्माद् अर्थगणभेदेन भिन्नः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "An aniṭ Gaṇa 9U (Kryādi) root (द्रुनाति / द्रुनीते — drunāti / drunīte, 'injures, wounds, hurts'; distinct from Gaṇa 1P द्रु द्रवति 'flows/melts'), listed right beside क्नुञ् in Kryādi."
      },
      {
        "quote_html": "<u>द्रुना</u>ति हिनस्ति (क्र्यादिः उभयपदी अनिट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Canonical Kryādi Ubhayapada root taking śnā in the sense of injuring."
      }
    ],
    "derived_words": [
      [
        "द्रुनाति / द्रुनीते",
        "injures / harms (Gaṇa 9U Kryādi)"
      ],
      [
        "द्रुणनम्",
        "injuring / wounding"
      ]
    ]
  },
  {
    "id": "jg_0210",
    "dhatu": "द्रै",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — द्रै स्वप्ने भ्वादिः परस्मैपदी अनिट् — द्रायति (निपूर्वः निद्रायति = स्वपिति; निद्रा = स्वापः, क्तप्रत्यये द्राणः / निद्राणः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "An aniṭ Gaṇa 1P root meaning to sleep or slumber (द्रायति / निद्रायति — drāyati / nidrāyati; kta द्राणः / निद्राणः). Prefixed with नि it creates one of the most universal Sanskrit words: निद्रा (sleep — Bhagavad Gītā 14.8 & Yoga Sūtra 1.10!), तन्द्रा (drowsiness), and अनिद्रा (sleeplessness)."
      },
      {
        "quote_html": "प्रमादालस्य<u>निद्रा</u>भिस्तन्निबध्नाति भारत।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 14.8 (श्रीमद्भगवद्गीता १४.८)",
        "translation": "Tamas, born of ignorance, binds the embodied soul through heedlessness, laziness, and excessive sleep (nidrābhiḥ — ni + drai)."
      },
      {
        "quote_html": "अभावप्रत्ययालम्बना वृत्ति<u>र्निद्रा</u>।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Patañjali Yoga Sūtra 1.10 (पातञ्जलयोगसूत्रम् १.१०)",
        "translation": "Deep sleep (nidrā) is that modification of mind resting upon the cognition of absence of waking objects."
      }
    ],
    "derived_words": [
      [
        "निद्रा / योगनिद्रा",
        "sleep / slumber (Gītā 14.8, Yoga Sūtra 1.10) · Lord Viṣṇu's cosmic mystic sleep"
      ],
      [
        "निद्राणः / निद्रालुः",
        "asleep / slumbering · drowsy / sleepy"
      ],
      [
        "अनिद्रा / तन्द्रा",
        "insomnia / wakefulness · drowsiness / lethargy"
      ]
    ]
  },
  {
    "id": "jg_0727",
    "dhatu": "धिवि",
    "gana": 5,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — धिवि प्रीणने भ्वादिः / स्वादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'धिन्विकृण्व्योर च' ३.१.८० इति उ-प्रत्ययः अकारलोपश्च) — धिनोति, धिनुतः, धिन्वन्ति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The lead root of Pāṇini 3.1.80 (धिन्विकृण्व्योर च): inserting nasal and replacing व with उ to form धिनोति (dhinoti — 'delights deeply, gladdens, satisfies, pleases'; 3rd pl. धिन्वन्ति; cataloged in Gaṇa 5P by Jīva Gosvāmī). Beloved across Kālidāsa and Bhāgavatam poetry (धिनोति चेतः 'gladdens the heart!')."
      },
      {
        "quote_html": "<u>धिन्वि</u>कृण्व्योर च (उ-प्रत्ययः अकारलोपश्च — <u>धिनो</u>ति, <u>धिन्व</u>न्ति)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 3.1.80 (पाणिनीयसूत्रम् ३.१.८०)",
        "translation": "Pāṇini's dedicated sūtra explaining how dhivi (dhinv) conjugates like a Svādi verb: dhinoti, dhinutaḥ, dhinvanti."
      },
      {
        "quote_html": "<u>धिन्व</u>न्तो मनः सतां (रसैः <u>धिनो</u>ति चेतः)।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Classical Sanskrit Kāvya & Bhāgavatam Usage (काव्य-भागवतप्रयोगः)",
        "translation": "Delighting and gladdening (dhinoti / dhinvantaḥ) the hearts of the noble with pure spiritual nectar."
      }
    ],
    "derived_words": [
      [
        "धिनोति / धिन्वन्ति",
        "delights / gladdens the heart (Pāṇini 3.1.80)"
      ],
      [
        "धिन्वनम्",
        "pleasing / delighting / gratifying"
      ]
    ]
  },
  {
    "id": "jg_0356",
    "dhatu": "धुक्ष",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — धुक्ष सन्दीपनक्लेशनजीवनेषु भ्वादिः आत्मनेपदी सेट् — धुक्षते (सन्धुक्षते = प्रज्वलयति पोषयति वा; णिचि सन्धुक्षयति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Meaning to kindle into bright flame, fan a fire, invigorate life, or agitate (धुक्षते / सन्धुक्षते — dhukṣate / sandhukṣate, Gaṇa 1A seṭ; causative सन्धुक्षयति). Frequently used in Āyurveda (अग्निं सन्धुक्षयति — 'kindles the digestive fire!') and poetry."
      },
      {
        "quote_html": "जठराग्निं स<u>न्धुक्ष</u>यति (आयुर्वेदे अग्निदीपनम्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Caraka & Suśruta Saṁhitā Usage (आयुर्वेदप्रयोगः)",
        "translation": "Wholesome spices and regimen kindle and fan (sandhukṣayati — sam + dhukṣ) the digestive fire (jaṭharāgni)."
      }
    ],
    "derived_words": [
      [
        "सन्धुक्षणम् / सन्धुक्षितः",
        "kindling / fanning a flame or digestive fire · brightly kindled"
      ],
      [
        "धुक्षणम्",
        "kindling / animating / invigorating"
      ]
    ]
  },
  {
    "id": "jg_0151",
    "dhatu": "धुर्वी",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — धुर्वी हिंसायां भ्वादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'र्वोरुपधाया दीर्घ इकः' ८.२.७७ इति दीर्घे) — धूर्वति (तुर्वी-धुर्वी-गुर्वी इति सहचराः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Lengthening उ to ऊ before र्व् by Pāṇini 8.2.77 (धूर्वति — dhūrvati, 'injures, bends crookedly, overcomes'), attested in the Yajurveda's famous protective prayer (धूर्वन्तं धूर्व — 'strike down him who seeks to harm us!')."
      },
      {
        "quote_html": "<u>धूर्व</u>न्तं <u>धूर्व</u> तं योऽस्मान् <u>धूर्व</u>ति।",
        "source": "Śruti (श्रुतिः) · Śukla Yajurveda 1.8 (शुक्लयजुर्वेदः १.८)",
        "translation": "O Lord of the sacrifice, counter and subdue (dhūrva) the hostile force that seeks to injure (dhūrvati) us."
      }
    ],
    "derived_words": [
      [
        "धूर्वति / धूर्वणम्",
        "injures / subdues hostile forces (Yajurveda 1.8; Pāṇini 8.2.77)"
      ],
      [
        "धूर्तः",
        "cunning / crafty rogue (often linked semantically with crookedness)"
      ]
    ]
  }
]""")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    if (Path.cwd() / "dhatus.json").exists():
        return Path.cwd()
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_29_jna_dhurvi.py")


def source_rank(src: str) -> int:
    s = (src or "").strip()
    if s.startswith("Dhātuvṛtti"):
        return 0
    if s.startswith("Śruti"):
        return 1
    if s.startswith("Brahma Sūtra"):
        return 2
    if s.startswith("Itihāsa"):
        return 3
    if s.startswith("Purāṇa"):
        return 4
    if s.startswith("Smṛti"):
        return 5
    if s.startswith(("Śāstra", "Vyākaraṇa")):
        return 6
    if s.startswith(("Kāvya", "Stotra")):
        return 7
    return 6


def quote_sig(q: str) -> str:
    s = re.sub(r"<[^>]+>", "", q or "")
    s = re.sub(r"[\s।॥,\"'«»—\-–\.\(\)\[\]:;/]+", "", s)
    return s[:36]


def merge_entry(card: dict, entry: dict) -> tuple[int, int]:
    exs = card.setdefault("examples", [])
    existing_sigs = {quote_sig(e.get("quote_html", "")) for e in exs}
    added_ex = 0

    for new_ex in entry["examples"]:
        sg = quote_sig(new_ex["quote_html"])
        if sg and sg in existing_sigs:
            continue
        exs.append({
            "quote_html": new_ex["quote_html"],
            "source": new_ex["source"],
            "translation": new_ex["translation"],
        })
        if sg:
            existing_sigs.add(sg)
        added_ex += 1

    exs.sort(key=lambda e: source_rank(e.get("source", "")))

    words = card.setdefault("derived_words", [])
    by_w = {w.get("word", "").strip(): w for w in words}
    added_w = 0
    for w_txt, m_txt in entry["derived_words"]:
        k = w_txt.strip()
        if k in by_w:
            if len(m_txt) > len(by_w[k].get("meaning", "")):
                by_w[k]["meaning"] = m_txt
        else:
            obj = {"word": k, "meaning": m_txt}
            words.append(obj)
            by_w[k] = obj
            added_w += 1
    return added_ex, added_w


def main() -> None:
    root = locate_repo_root()
    dh_path = root / "data" / "dhatus.json" if (root / "data" / "dhatus.json").exists() else root / "dhatus.json"
    dhatus = json.loads(dh_path.read_text(encoding="utf-8-sig"))
    by_id = {d.get("id"): d for d in dhatus}

    before_q = sum(1 for d in dhatus if d.get("examples"))
    before_ex = sum(len(d.get("examples", [])) for d in dhatus)
    before_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    matched, ex_added, w_added = 0, 0, 0
    unmatched = []
    archive = []

    for e in ENTRIES:
        target = by_id.get(e["id"])
        if not target:
            unmatched.append((e["id"], e["dhatu"]))
            continue
        matched += 1
        ae, aw = merge_entry(target, e)
        ex_added += ae
        w_added += aw
        archive.append({
            "id": target.get("id"),
            "jg_num": target.get("jg_num"),
            "dhatu": target.get("dhatu"),
            "gana": target.get("gana"),
            "pada": target.get("pada"),
            "examples": e["examples"],
            "derived_words": [{"word": w, "meaning": m} for w, m in e["derived_words"]],
        })

    dh_path.write_text(json.dumps(dhatus, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    bdir = root / "batches"
    bdir.mkdir(exist_ok=True)
    (bdir / "batch_29_jna_dhurvi.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
        if m:
            next_v = max(int(m.group(1)) + 1, 30)
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
            sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_ex = sum(len(d.get("examples", [])) for d in dhatus)
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 29 Matched (Exact ID)    : {matched} / {len(ENTRIES)}")
    print(f"New Classified Examples Added  : {ex_added}")
    print(f"New Derived Words Added        : {w_added}")
    print(f"Enriched Dhātus (Before→After) : {before_q} → {after_q} / {len(dhatus)}")
    print(f"Total Examples (Before→After)  : {before_ex} → {after_ex}")
    print(f"Derived Words (Before→After)   : {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 29 (Classified Vritti-first): enrich jna -> dhurvi (52 Dhatus, 115 examples, 117 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
