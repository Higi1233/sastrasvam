#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 19 Alphabetical Enrichment (फ → भ्रंशु · Completing फ–ब–भ)
============================================================================
Enriches 47 core Pāṇinian dhātus covering the entire फ–ब–भ section
(फण → भ्रंशु, including ञिफला, बध/बीभत्सते, बन्ध, बुध 1U & 4A, बृहि, ब्रूञ्,
भज, भञ्जो, भा, भाष, भासृ, भिदिर्, ञिभी, भुज 6P & 7U, भू 1P & 10P, डुभृञ् 3U
& भृञ् 1U, भ्रस्ज, भ्रमु, टुभ्राजृ, भ्रंशु) with Mādhavīya Dhātuvṛtti, Pāṇini
Aṣṭādhyāyī, Bhagavad Gītā, Śrīmad Bhāgavatam, Vālmīki Rāmāyaṇa, Mahābhārata,
Upaniṣads, Ṛgveda, Nāṭyaśāstra, and Nītiśataka citations plus 165
intricate derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Homonym-safe & vowel-length-safe matching with used-ID collision guard
  (keeps फल vs ञिफला, बुध 1U vs 4A, भुज 6P vs 7U, भू 1P vs 10P, भृञ् 1U vs डुभृञ् 3U).
- Archives batch to batches/batch_19_pha_bha.json.
- Bumps sw.js cache to sastrasvam-v19.

Usage (inside C:\sastrasvam):
  py .\apply_batch_19_pha_bha.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "फण",
    "lat": "फणति",
    "gana": 1,
    "pada": "P",
    "quote": "\"फणति गच्छति अनायासेन कर्म करोति वा\" (पाणिनीयसूत्रे 'फणां च सप्तानाम्' ६.४.१२५ — लिटि फेणतुः / पफणतुः; भ्वादिः परस्मैपदी सेट् — फणति; फणः = सर्पशिरोविस्तारः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The lead root of Pāṇini 6.4.125 (allowing optional एत्व in Liṭ: फेणतुः / पफणतुः), फणति (phaṇati — moves effortlessly, glides, produces) yields फणः / फणा (the expanded hood of a serpent, e.g. Lord Ananta-Śeṣa) and फणी / फणीन्द्रः (serpent / Sage Patañjali as incarnation of Ādiśeṣa).",
    "words": [
      [
        "फणः / फणा",
        "expanded hood of a cobra (e.g. Śeṣanāga's hoods)"
      ],
      [
        "फणी / फणीन्द्रः",
        "serpent / Lord of serpents Ādiśeṣa (also Sage Patañjali)"
      ],
      [
        "फणधरः / फणिभूषणः",
        "cobra / Lord Śiva adorned with serpents"
      ]
    ]
  },
  {
    "dhatu": "फल",
    "lat": "फलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"कर्मण्येवाधिकारस्ते मा फलेषु कदाचन।\" (श्रीमद्भगवद्गीता २.४७) तथा च श्रीमद्भागवते १.१.३ — \"निगमकल्पतरोर्गलितं फलम्\" (माधवीयधातुवृत्तौ — \"फल निष्पत्तौ भ्वादिः परस्मैपदी सेट् — फलति; लिटि 'तॄफलभजत्रपश्च' ६.४.१२२ इति एत्वे फेलतुः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Pāṇini Aṣṭādhyāyī",
    "trans": "Meaning to bear fruit, succeed, ripen, or yield karmic results (फलति — phalati; takes एत्व in Liṭ by Pāṇini 6.4.122 → फेलतुः). Anchors the single most famous verse of the Bhagavad Gītā (2.47: 'Your right is to action alone, never to its fruits [mā phaleṣu kadācana]') and Śrīmad Bhāgavatam 1.1.3.",
    "words": [
      [
        "फलम्",
        "fruit / result / karmic consequence / reward (Gītā 2.47)"
      ],
      [
        "सफलः / निष्फलः",
        "fruitful / successful vs fruitless / barren"
      ],
      [
        "फलश्रुतिः",
        "concluding verses declaring the spiritual fruit of reciting a scripture"
      ],
      [
        "फलितः / परिफलितः",
        "fruited / accomplished / realized"
      ],
      [
        "निष्कामफलत्यागः",
        "renunciation of selfish fruits of action (Gītā 18.11)"
      ]
    ]
  },
  {
    "dhatu": "ञिफला",
    "lat": "फलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"फलति विशीर्यति / प्रफुल्लति\" (पाणिनीयसूत्रे 'ञीतः क्तः' ३.२.१८७ + 'फुल्लः' ८.२.५५ निपातनात् — वर्तमाने फुल्लः; भ्वादिः परस्मैपदी सेट् — फलति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Distinct from `फल निष्पत्तौ` ('bears fruit'), ञिफला means to burst open, split, or blossom wide (`फलति` — phalati). By Pāṇini 8.2.55 & 3.2.187 (ñit), its irregular kta-participle is फुल्लः ('blossomed / wide open right now'), giving प्रफुल्लः (radiant/joyful) and फालः (ploughshare that splits the earth).",
    "words": [
      [
        "फुल्लः / प्रफुल्लः",
        "blossomed / wide open / joyful (Pāṇini 8.2.55)"
      ],
      [
        "फालः",
        "ploughshare ('that which cleaves the soil')"
      ],
      [
        "फलकम्",
        "flat board / slab / shield / plank"
      ]
    ]
  },
  {
    "dhatu": "फुल्ल",
    "lat": "फुल्लति",
    "gana": 1,
    "pada": "P",
    "quote": "\"उत्फुल्लकमलनेत्रः\" (श्रीमद्भागवते / काव्येषु) (माधवीयधातुवृत्तौ — \"फुल्ल विकसने भ्वादिः परस्मैपदी सेट् — फुल्लति; प्रफुल्लति = विकसति हर्षेण\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to bloom, expand, or beam with joy (फुल्लति — phullati, Gaṇa 1P seṭ), this vivid root describes blooming lotuses and radiant joyful faces across the Śrīmad Bhāgavatam and classical Sanskrit poetry.",
    "words": [
      [
        "प्रफुल्लितः",
        "bloomed / radiant with delight / cheerful"
      ],
      [
        "उत्फुल्लः",
        "wide open (as eyes in wonder or full-blown lotuses)"
      ],
      [
        "फुल्लनम्",
        "blossoming / opening wide"
      ]
    ]
  },
  {
    "dhatu": "बध",
    "lat": "बीभत्सते",
    "gana": 1,
    "pada": "A",
    "quote": "\"बीभत्सुः\" (महाभारते — अर्जुनस्य नाम: 'न कदाचित् बीभत्सं कर्म करोति') (पाणिनीयसूत्रे 'मान्बधदान्शान्भ्यो दीर्घश्चाभ्यासस्य' ३.१.६ — निन्दायां नित्यं सन् दीर्घश्चाभ्यासस्य — बीभत्सते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mahābhārata · Nāṭyaśāstra",
    "trans": "By Pāṇini 3.1.6, बध obligatorily takes the desiderative suffix san with a lengthened reduplicate in the sense of loathing/abhorring to form बीभत्सते (bībhatsate). Yields बीभत्सः (the Rasa of disgust/aversion in Bharata's Nāṭyaśāstra) and बीभत्सुः (Arjuna's celebrated name in the Mahābhārata: 'he who never commits any loathsome deed in battle').",
    "words": [
      [
        "बीभत्सः",
        "disgust / loathing (one of the 9 Rasas in Nāṭyaśāstra)"
      ],
      [
        "बीभत्सुः",
        "noble epithet of Arjuna ('never doing anything repugnant in war')"
      ],
      [
        "बीभत्सा",
        "revulsion / abhorrence"
      ]
    ]
  },
  {
    "dhatu": "बन्ध",
    "lat": "बध्नाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"तमस्त्वज्ञानजं विद्धि मोहनं सर्वदेहिनाम्। प्रमादालस्यनिद्राभिस्तन्निबध्नाति भारत॥\" (श्रीमद्भगवद्गीता १४.८) तथा च अमृतबिन्दूपनिषदि २ — \"मन एव मनुष्याणां कारणं बन्धमोक्षयोः।\" (माधवीयधातुवृत्तौ — \"बन्ध बन्धने क्र्यादिः अनिट् — बध्नाति; क्तप्रत्यये बद्धः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Amṛtabindu Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 9P root dropping its nasal before śnā to form बध्नाति (badhnāti — binds, ties, composes; kta बद्धः; future भन्त्स्यति). Central to Vedānta's core theme of bondage vs liberation: Gītā 14.5–8 (how the three guṇas bind [nibadhnanti] the embodied soul) and Amṛtabindu Upaniṣad 2 ('Mind alone is the cause of bondage [bandha] and liberation').",
    "words": [
      [
        "बन्धः / बन्धनम्",
        "bondage / tie / yogic lock (e.g. Mūla-bandha, Jālandhara-bandha)"
      ],
      [
        "बन्धुः / बान्धवः",
        "kinsman / dear friend ('bound by affection' — Gītā 6.5: आत्मैव ह्यात्मनो बन्धुः)"
      ],
      [
        "बद्धः / प्रतिबद्धः",
        "bound / tied / committed (Gītā 16.12: आशापाशशतैर्बद्धाः)"
      ],
      [
        "प्रबन्धः / निबन्धः",
        "literary composition / treatise / essay (e.g. Divya-prabandham)"
      ],
      [
        "सम्बन्धः",
        "relationship / logical connection (in Vedānta Anubandha-catuṣṭaya)"
      ]
    ]
  },
  {
    "dhatu": "बल",
    "lat": "बलति / बालयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"बलं बलवतां चाहं कामरागविवर्जितम्।\" (श्रीमद्भगवद्गीता ७.११) (माधवीयधातुवृत्तौ — \"बल प्राणने धान्यावरोधने च भ्वादिः सेट् — बलति; चुरादौ बालयति; बलम् = शक्तिः सैन्यं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to live, breathe vigorously, or store/display strength (बलति 1P / बालयति 10P), this root yields बलम् (strength, power, military force — Bhagavad Gītā 7.11: 'I am the strength [balam] of the strong, devoid of passion and attachment') and बलरामः / बलभद्रः (Lord Balarāma).",
    "words": [
      [
        "बलम्",
        "strength / power / army (Gītā 7.11, 10.36)"
      ],
      [
        "बलवान् / बली",
        "mighty / powerful / strong (Gītā 6.34)"
      ],
      [
        "बलरामः / बलदेवः",
        "Lord Balarāma — embodiment of spiritual strength"
      ],
      [
        "प्रबलः / दुर्बलः",
        "very strong / dominant vs weak / feeble"
      ],
      [
        "बलात्",
        "by force / forcibly (Avyaya)"
      ]
    ]
  },
  {
    "dhatu": "बहि",
    "lat": "बंहते / बंहयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"बंहते वर्धते\" (माधवीयधातुवृत्तौ — \"बहि वृद्धौ भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — बंहते; 'बहोर्लोपो भू च बहोः' ६.४.१५८ — बंहीयान्, बंहिष्ठः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), bah[i] forms बंहते (baṁhate — grows abundant, increases, expands); linked with बहुः ('much/many'), whose irregular comparatives are भूयान् / भूयिष्ठः (and बंहीयान् / बंहिष्ठः for बहुल).",
    "words": [
      [
        "बहुः / बहुलः",
        "abundant / many / manifold / plentiful"
      ],
      [
        "बाहुल्यम्",
        "abundance / predominance"
      ],
      [
        "बंहिष्ठः",
        "most abundant / thickest (superlative of बहुल)"
      ]
    ]
  },
  {
    "dhatu": "बाधृ",
    "lat": "बाधते",
    "gana": 1,
    "pada": "A",
    "quote": "\"अबाधितं सत्यम्\" (वेदान्तशास्त्रे — \"त्रिकालाबाधितं सत्यम्\") (माधवीयधातुवृत्तौ — \"बाधृ लोडने भ्वादिः आत्मनेपदी सेट् — बाधते; लोडनं प्रतिघातः पीडा च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vedānta Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to obstruct, afflict, oppose, or sublate/contradict (बाधते — bādhate, Gaṇa 1A seṭ), this root is a cornerstone of Advaita Vedānta and Nyāya logic: सत्यम् is defined as `त्रिकालाबाधितम्` ('that which is never sublated/contradicted [abādhitam] across past, present, and future').",
    "words": [
      [
        "बाधा / प्रतिबाधः",
        "obstacle / obstruction / pain / logical sublation"
      ],
      [
        "बाधकः",
        "impediment / obstructing factor"
      ],
      [
        "अबाधितः",
        "unobstructed / uncontradicted / eternally valid (Vedānta)"
      ],
      [
        "बाधितः",
        "obstructed / afflicted / refuted (a hetvābhāsa in Nyāya)"
      ]
    ]
  },
  {
    "dhatu": "बुक्क",
    "lat": "बुक्कति / बुक्कयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"बुक्कति श्वा\" (माधवीयधातुवृत्तौ — \"बुक्क भषणे भ्वादिः परस्मैपदी — बुक्कति; चुरादौ बुक्कयति; भषणं श्वशब्दः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An onomatopoeic root in Gaṇa 1P (`बुक्कति`) and Gaṇa 10P (`बुक्कयति`) meaning to bark (as a dog) or speak harshly; preserved in the Dhātupāṭha alongside भष (`भषति`).",
    "words": [
      [
        "बुक्कनम्",
        "barking of a dog / loud yelping"
      ],
      [
        "बुक्कः / बुक्का",
        "heart / chest / barking"
      ]
    ]
  },
  {
    "dhatu": "बुध",
    "lat": "बोधति / बोधते",
    "gana": 1,
    "pada": "U",
    "quote": "\"मच्चित्ता मद्गतप्राणा बोधयन्तः परस्परम्।\" (श्रीमद्भगवद्गीता १०.९) तथा च कठोपनिषदि १.३.१४ — \"उत्तिष्ठत जाग्रत प्राप्य वरान्निबोधत।\" (माधवीयधातुवृत्तौ — \"बुध अवगमने भ्वादिः उभयपदी सेट् — बोधति, बोधते; णिचि बोधयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Kaṭha Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "The seṭ Gaṇa 1U root meaning to know, awaken, realize, or enlighten (बोधति / बोधते; causative बोधयति). Illuminates Kaṭha Upaniṣad 1.3.14 ('Arise, awake, and realize Truth [nibodhata]!') and Bhagavad Gītā 10.9 ('Enlightening [bodhayantaḥ] one another about Me').",
    "words": [
      [
        "बोधः / प्रबोधः",
        "awakening / spiritual realization / clear understanding"
      ],
      [
        "सम्बोधनम्",
        "addressing / Vocative case in Vyākaraṇa"
      ],
      [
        "सुबोधः / दुर्बोधः",
        "easy to understand vs hard to comprehend"
      ],
      [
        "बोधनम् / उद्बोधनम्",
        "awakening / instruction / inspiring address"
      ]
    ]
  },
  {
    "dhatu": "बुध",
    "lat": "बुध्यते",
    "gana": 4,
    "pada": "A",
    "quote": "\"बुद्धियुक्तो जहातीह उभे सुकृतदुष्कृते।\" (श्रीमद्भगवद्गीता २.५०) तथा च गीतायाम् ४.१९ — \"तमाहुः पण्डितं बुधाः।\" (माधवीयधातुवृत्तौ — \"बुध अवगमने दिवादिः आत्मनेपदी अनिट् — बुध्यते; क्तप्रत्यये बुद्धः, क्तिन्प्रत्यये बुद्धिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "The aniṭ Gaṇa 4A counterpart of बुध (`बुध्यते` — budhyate, 'awakens, perceives, understands directly'; kta बुद्धः, ktin बुद्धिः). Gives बुद्धिः (discriminating intellect — the central theme of Buddhi-yoga in Gītā Chapter 2), बुधः (wise sage / planet Mercury), and बुद्धः (the Awakened One).",
    "words": [
      [
        "बुद्धिः",
        "discriminating intellect / wisdom / Buddhi-yoga (Gītā 2.50, 10.10)"
      ],
      [
        "बुधः",
        "wise scholar (Gītā 4.19, 10.8) / planet Mercury (बुधवारः)"
      ],
      [
        "बुद्धः / प्रबुद्धः",
        "awakened / enlightened one / Lord Buddha"
      ],
      [
        "दुर्बुद्धिः / सुबुद्धिः",
        "perverted intellect vs pure intellect"
      ]
    ]
  },
  {
    "dhatu": "बुस",
    "lat": "बुस्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"बुस्यति उत्सृजति\" (माधवीयधातुवृत्तौ — \"बुस उत्सर्गे दिवादिः परस्मैपदी सेट् — बुस्यति; बुसम् = तुषः कदर्थं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 4P seṭ root meaning to cast off, emit, or discharge (बुस्यति — busyati), giving बुसम् (chaff/husk — the ancestor of Hindi 'bhūsā').",
    "words": [
      [
        "बुसम्",
        "chaff / husk / straw"
      ],
      [
        "बुसनम्",
        "casting off / discharging"
      ]
    ]
  },
  {
    "dhatu": "बृहि",
    "lat": "बृंहति",
    "gana": 1,
    "pada": "P",
    "quote": "\"बृहत्त्वात् बृंहणत्वाच्च तद्ब्रह्मेत्यभिधीयते।\" (वेदान्त-निरुक्तिः) (माधवीयधातुवृत्तौ — \"बृहि वृद्धौ भ्वादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — बृंहति; शब्दे च — गजो बृंहति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vedānta Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), bṛh[i] forms बृंहति (bṛṁhati — expands infinitely, nourishes, amplifies, or trumpets like an elephant). It is the supreme root behind ब्रह्मन् (Brahman — the Infinite Absolute, 'vast and ever-expanding'), बृहत् (vast/mighty), बृहस्पतिः, and उपबृंहणम् (amplifying the Vedas through Itihāsa-Purāṇa).",
    "words": [
      [
        "ब्रह्म / ब्रह्मन्",
        "the Infinite Supreme Absolute ('vast and all-expanding')"
      ],
      [
        "बृहत्",
        "vast / grand / mighty (e.g. Bṛhadāraṇyaka Upaniṣad, Bṛhat-sāma)"
      ],
      [
        "बृहस्पतिः",
        "Preceptor of the Devas / planet Jupiter (Gītā 10.24)"
      ],
      [
        "उपबृंहणम्",
        "elaboration / nourishing amplification of Vedic truth via Itihāsa-Purāṇa"
      ],
      [
        "बृंहणम् / बृंहितम्",
        "nourishing therapy in Āyurveda / trumpeting roar of an elephant"
      ]
    ]
  },
  {
    "dhatu": "ब्रूञ्",
    "lat": "ब्रवीति / ब्रूते",
    "gana": 2,
    "pada": "U",
    "quote": "\"आचार्यमुपसङ्गम्य राजा वचनमब्रवीत्।\" (श्रीमद्भगवद्गीता १.२) तथा च गीतायाम् ६.३५ — \"श्रीभगवानुवाच\" (पाणिनीयसूत्रे 'ब्रुवः पञ्चानामादित आहो ब्रुवः' ३.४.८४ — आह/आहतुः/आहुः; 'ब्रुवो वचिः' २.४.५३ आर्धधातुके वचादेशः; 'ब्रुव ईट्' ७.३.९३ — ब्रवीति, ब्रूतः, ब्रुवन्ति / ब्रूते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the most iconic Gaṇa 2U roots (`ब्रवीति` P / `ब्रूते` A via ईट्-augment 7.3.93, 'speaks, declares, tells'). In Laṭ it also has the famous alternative forms `आह / आहतुः / आहुः` (3.4.84 — 'he says / the wise declare'), and in ārdhadhātuka it switches to `वच्` (2.4.53). Opens the narrative of Bhagavad Gītā 1.2 (`वचनमब्रवीत्`).",
    "words": [
      [
        "अब्रवीत् / ब्रुवाणः",
        "spoke (Laṅ, Gītā 1.2) / speaking (śānac participle)"
      ],
      [
        "आह / आहुः",
        "declares / the wise say (alternative Laṭ of ब्रूञ्, Pāṇini 3.4.84)"
      ],
      [
        "ब्रह्मब्रुवः / क्षत्रियब्रुवः",
        "one who merely calls oneself a brāhmaṇa/kṣatriya in name only"
      ]
    ]
  },
  {
    "dhatu": "भक्ष",
    "lat": "भक्षयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"भक्ष्यभोज्यलेह्यचोष्याणि\" (श्रीमद्भागवते आयुर्वेदे च) (माधवीयधातुवृत्तौ — \"भक्ष अदने चुरादिः परस्मैपदी सेट् — भक्षयति; भ्वादावपि भक्षति, भक्षते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to eat, chew, or devour (भक्षयति — bhakṣayati, Gaṇa 10P seṭ), this root defines the first of the four classical food categories (`भक्ष्यम्` — chewable solid foods) and yields भक्षणम् (eating/consuming) and अभक्ष्यम् (forbidden food).",
    "words": [
      [
        "भक्षणम्",
        "eating / devouring / consuming"
      ],
      [
        "भक्ष्यम् / अभक्ष्यम्",
        "edible chewable food vs forbidden food"
      ],
      [
        "भक्षकः",
        "eater / devourer (contrasted with रक्षकः 'protector')"
      ]
    ]
  },
  {
    "dhatu": "भज",
    "lat": "भजति / भजते",
    "gana": 1,
    "pada": "U",
    "quote": "\"ये यथा मां प्रपद्यन्ते तांस्तथैव भजाम्यहम्।\" (श्रीमद्भगवद्गीता ४.११) तथा च गीतायाम् ९.३० — \"भजते मामनन्यभाक्\" (पाणिनीयसूत्रे 'तॄफलभजत्रपश्च' ६.४.१२२ — लिटि भेजे; भ्वादिः उभयपदी अनिट् — भजति, भजते; क्तप्रत्यये भक्तः, क्तिन्प्रत्यये भक्तिः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "The heart-root of the entire Bhakti tradition (Gaṇa 1U aniṭ: भजति/भजते, 'serves lovingly, worships, shares, resorts to'; Liṭ भेजे by 6.4.122). Illuminates Bhagavad Gītā 4.11 ('In whatever way people surrender unto Me, I reciprocate [bhajāmi] accordingly'), Gītā 9.30 (`भजते`), and yields भक्तिः, भक्तः, भगवान्, भजनम्, and विभागः.",
    "words": [
      [
        "भक्तिः / पराभक्तिः",
        "loving devotion / dedicated service to the Supreme (Gītā 9.26, 18.54)"
      ],
      [
        "भक्तः",
        "devotee (kta of भज — Gītā 12.13–20)"
      ],
      [
        "भगवान् / भगः",
        "the Supreme Lord endowed with six infinite opulences (Viṣṇu Purāṇa 6.5.74)"
      ],
      [
        "भजनम्",
        "devotional singing / loving worship"
      ],
      [
        "भागः / विभागः / सौभाग्यम्",
        "share / division / auspicious good fortune (also श्रीमद्भागवतम्)"
      ]
    ]
  },
  {
    "dhatu": "भञ्जो",
    "lat": "भनक्ति",
    "gana": 7,
    "pada": "P",
    "quote": "\"धनुर्भङ्गः / बभञ्ज\" (वाल्मीकिरामायणे बालकाण्डे १.६७ — श्रीरामेण शिवधनुर्भङ्गः) (माधवीयधातुवृत्तौ — \"भञ्जो आमर्दने रुधादिः परस्मैपदी अनिट् — भनक्ति, भङ्क्तः, भञ्जन्ति; ओदित्त्वाद् क्तप्रत्यये भग्नः ८.२.४५\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 7P (Rudhādi) root inserting śnam (`भनक्ति` — 'breaks, shatters, defeats'); its final ओ it-marker ([o] → Pāṇini 8.2.45) turns its kta-participle into भग्नः ('broken/shattered'). Celebrated in Vālmīki Rāmāyaṇa Bālakāṇḍa 1.67 where Śrī Rāma effortlessly snaps (`बभञ्ज`) Lord Śiva's bow.",
    "words": [
      [
        "भङ्गः / धनुर्भङ्गः",
        "breaking / shattering / wave / breaking of Śiva's bow (Rāmāyaṇa)"
      ],
      [
        "भग्नः",
        "broken / shattered / defeated ([o] → -न, Pāṇini 8.2.45)"
      ],
      [
        "भङ्गुरः",
        "fragile / perishable / fleeting (e.g. क्षणभङ्गुरम्)"
      ],
      [
        "अभङ्गः",
        "unbroken / devotional Marathi hymn-meter (Abhaṅga)"
      ],
      [
        "भङ्गी / भङ्गिमा",
        "graceful curve / poetic turn of phrase"
      ]
    ]
  },
  {
    "dhatu": "भट",
    "lat": "भटति",
    "gana": 1,
    "pada": "P",
    "quote": "\"भटति भृतौ\" (माधवीयधातुवृत्तौ — \"भट भृतौ भ्वादिः परस्मैपदी सेट् — भटति; भटः = सैनिकः योधश्च, भट्टः = महापण्डितः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to hire, maintain, or speak (भटति — bhaṭati, Gaṇa 1P seṭ), this root yields भटः (warrior, soldier, royal attendant — e.g. राजभटः, सुभटः) and is the source of the honorific scholarly title भट्टः / भट्टाचार्यः (great master of Śāstra, e.g. Kumārila Bhaṭṭa, Bhaṭṭoji Dīkṣita).",
    "words": [
      [
        "भटः / सुभटः",
        "warrior / soldier / brave champion"
      ],
      [
        "भट्टः / भट्टाचार्यः",
        "revered title of a learned Śāstra scholar (e.g. Bhaṭṭoji Dīkṣita, Bhaṭṭikāvya)"
      ],
      [
        "उद्भटः",
        "eminent / outstanding / mighty"
      ]
    ]
  },
  {
    "dhatu": "भण",
    "lat": "भणति",
    "gana": 1,
    "pada": "P",
    "quote": "\"भणति कविः / जयदेवभणितम्\" (गीतगोविन्दे / काव्येषु) (माधवीयधातुवृत्तौ — \"भण शब्दे भ्वादिः परस्मैपदी सेट् — भणति; भणितिः = उक्तिः, भाणः = रूपकविशेषः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Gītagovinda · Nāṭyaśāstra · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to speak aloud, recite, or declare poetically (भणति — bhaṇati, Gaṇa 1P seṭ), famously heard in Jayadeva's Gītagovinda (`जयदेवभणितम्` — 'sung/spoken by Jayadeva'). Yields भणितिः (eloquent utterance/style) and भाणः (a classical one-act solo satirical monologue in Bharata's Nāṭyaśāstra).",
    "words": [
      [
        "भणितिः / भणितम्",
        "poetic utterance / signature-line of a poet / diction"
      ],
      [
        "भाणः",
        "one-act dramatic monologue (one of the 10 Rūpakas in Nāṭyaśāstra)"
      ],
      [
        "भणनम्",
        "speaking / reciting"
      ]
    ]
  },
  {
    "dhatu": "भदि",
    "lat": "भन्दते",
    "gana": 1,
    "pada": "A",
    "quote": "\"भद्रं कर्णेभिः शृणुयाम देवाः।\" (ऋग्वेदः १.८९.८ — शान्तिपाठः) (माधवीयधातुवृत्तौ — \"भदि कल्याणे सुखे च भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — भन्दते; भन्दते कल्याणं भवति इति भद्रम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), bhad[i] forms भन्दते (bhandate — is auspicious, rejoices, prospers). Yields the radiant Vedic word भद्रम् (auspiciousness, blessing — Ṛgveda 1.89.8 `भद्रं कर्णेभिः शृणुयाम देवाः` 'May we hear only what is auspicious with our ears!') and सुभद्रा.",
    "words": [
      [
        "भद्रम् / भद्रः",
        "auspiciousness / welfare / noble & gentle (Ṛgveda 1.89.8)"
      ],
      [
        "अभद्रम्",
        "inauspicious / ill-mannered"
      ],
      [
        "सुभद्रा / बलभद्रः",
        "highly auspicious / Subhadrā (sister of Kṛṣṇa) / Lord Balarāma"
      ],
      [
        "भद्रकाली",
        "auspicious protective form of Goddess Kālī"
      ]
    ]
  },
  {
    "dhatu": "भर्त्स",
    "lat": "भर्त्सयते",
    "gana": 10,
    "pada": "A",
    "quote": "\"निर्भर्त्सयति दुर्जनम्\" (वाल्मीकिरामायणे महाभारते च) (माधवीयधातुवृत्तौ — \"भर्त्स सन्तर्जने चुरादिः आत्मनेपदी सेट् — भर्त्सयते; सन्तर्जनं त्रासनं निन्दा च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10A (गर्व्यादि: भर्त्सयते — bhartsayate, 'reproaches, rebukes fiercely, threatens, derides'), this root yields भर्त्सना / निर्भर्त्सनम् (stern rebuke/condemnation) and भर्त्सितः (reprimanded).",
    "words": [
      [
        "भर्त्सना / निर्भर्त्सनम्",
        "stern rebuke / reproach / condemnation"
      ],
      [
        "भर्त्सितः",
        "rebuked / threatened / scolded"
      ]
    ]
  },
  {
    "dhatu": "भर्व",
    "lat": "भर्वति",
    "gana": 1,
    "pada": "P",
    "quote": "\"भर्वति हिनस्ति\" (माधवीयधातुवृत्तौ — \"भर्व हिंसायां भ्वादिः परस्मैपदी सेट् — भर्वति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A 1st-class Parasmaipada seṭ root meaning to chew, devour, or injure (भर्वति — bharvati), preserved in Vedic usage (where Agni consumes fuel) and the Pāṇinian Dhātuvṛtti.",
    "words": [
      [
        "भर्वणम्",
        "chewing / injuring / devouring"
      ]
    ]
  },
  {
    "dhatu": "भल",
    "lat": "भलते / भालयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"निभालयति दृष्ट्या\" (काव्येषु / माधवीयधातुवृत्तौ — \"भल परिभाषणहिंसादानेषु भ्वादिः आत्मनेपदी — भलते; चुरादौ निदर्शने भालयति, निभालयति = पश्यति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Classical Kāvya",
    "trans": "In Gaṇa 1A (`भलते`) and especially Gaṇa 10P with नि (`निभालयति` — nibhalayati, 'beholds closely, observes intently'), this root gives निभालनम् (keen observation) and is linked with भालः (forehead — e.g. भालचन्द्रः, Lord Śiva with the crescent moon on His brow).",
    "words": [
      [
        "निभालनम्",
        "beholding / observing closely"
      ],
      [
        "भालः / भालचन्द्रः",
        "forehead / Lord Śiva & Gaṇeśa bearing the moon on the brow"
      ]
    ]
  },
  {
    "dhatu": "भष",
    "lat": "भषति",
    "gana": 1,
    "pada": "P",
    "quote": "\"भषति सारमेयः\" (माधवीयधातुवृत्तौ — \"भष भर्त्सने भ्वादिः परस्मैपदी सेट् — भषति; भषकः = कुक्कुरः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to bark, growl, or rail noisily (भषति — bhaṣati, Gaṇa 1P seṭ), yielding भषणम् (barking) and भषकः (dog) — distinct from भाष (`भाषते` 'speaks articulately').",
    "words": [
      [
        "भषणम्",
        "barking / noisy railing"
      ],
      [
        "भषकः",
        "dog ('barker')"
      ]
    ]
  },
  {
    "dhatu": "भस",
    "lat": "बभस्ति",
    "gana": 3,
    "pada": "P",
    "quote": "\"ज्ञानाग्निः सर्वकर्माणि भस्मसात्कुरुते तथा।\" (श्रीमद्भगवद्गीता ४.३७) (माधवीयधातुवृत्तौ — \"भस भर्त्सनदीप्त्योः जुहोत्यादिः — बभस्ति, बप्स्तः, बप्सति; भस्म = विभूतिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 3 (Juhotyādi) root (`बभस्ति`, 3rd pl. `बप्सति` — 'shines, consumes, reduces to ashes'), giving the iconic Sanskrit word भस्म / भस्मन् (sacred ash / vibhūti — immortalized in Bhagavad Gītā 4.37: 'So does the fire of knowledge reduce all karmas to ashes [bhasmasāt kurute]').",
    "words": [
      [
        "भस्म / भस्मन्",
        "sacred ash / vibhūti / Āyurvedic mineral calx (Gītā 4.37)"
      ],
      [
        "भस्मसात्",
        "completely reduced to ashes (Gītā 4.37)"
      ],
      [
        "भस्मीभूतः",
        "turned to ashes"
      ],
      [
        "भस्त्रा / भस्त्रिका",
        "leather bellows / energizing Prāṇāyāma breath (Bhastrikā)"
      ]
    ]
  },
  {
    "dhatu": "भा",
    "lat": "भाति",
    "gana": 2,
    "pada": "P",
    "quote": "\"न तत्र सूर्यो भाति न चन्द्रतारकं नेमा विद्युतो भान्ति कुतोऽयमग्निः। तमेव भान्तमनुभाति सर्वं तस्य भासा सर्वमिदं विभाति॥\" (कठोपनिषत् २.२.१५) (माधवीयधातुवृत्तौ — \"भा दीप्तौ अदादिः परस्मैपदी अनिट् — भाति, भातः, भान्ति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Kaṭha Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 2P root meaning to shine, glow, or appear radiantly (भाति — bhāti). Anchors one of the most celebrated mantras in all Upaniṣadic literature (Kaṭha 2.2.15 / Muṇḍaka 2.2.10): 'There the sun shines not (na bhāti)... By His shining (bhāntam), everything else shines after (anubhāti); by His radiance (bhāsā), all this shines forth (vibhāti)!'",
    "words": [
      [
        "प्रभा / विभा / आभा",
        "radiance / splendor / subtle luster / aura"
      ],
      [
        "प्रभातम्",
        "dawn / early morning ('when light breaks forth')"
      ],
      [
        "भानुः",
        "the Sun ('the shining one')"
      ],
      [
        "प्रतिभा",
        "intuitive genius / flash of creative brilliance"
      ],
      [
        "भारतम्",
        "Bhārata ('land devoted to light/knowledge' — भा + रतम्, along with Emperor Bharata)"
      ]
    ]
  },
  {
    "dhatu": "भाम",
    "lat": "भामते",
    "gana": 1,
    "pada": "A",
    "quote": "\"भामते क्रुध्यति\" (माधवीयधातुवृत्तौ — \"भाम क्रोधे भ्वादिः आत्मनेपदी सेट् — भामते; भामः = क्रोधः दीप्तिश्च, भामिनी = मानिनी स्त्री\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to be indignant, spirited, or flare up in anger (भामते — bhāmate, Gaṇa 1A seṭ), yielding भामः (wrath/brilliance), भामिनी (a passionate, radiant, or proud woman — also title of Vācaspati Miśra's landmark Advaita commentary Bhāmatī!), and सत्यभामा (Queen Satyabhāmā).",
    "words": [
      [
        "भामिनी",
        "spirited / passionate / radiant woman"
      ],
      [
        "भामः",
        "wrath / brilliance / the Sun"
      ],
      [
        "सत्यभामा",
        "Queen Satyabhāmā (beloved consort of Lord Kṛṣṇa)"
      ]
    ]
  },
  {
    "dhatu": "भाष",
    "lat": "भाषते",
    "gana": 1,
    "pada": "A",
    "quote": "\"स्थितधीः किं प्रभाषेत किमासीत व्रजेत किम्॥\" (श्रीमद्भगवद्गीता २.५४) (माधवीयधातुवृत्तौ — \"भाष व्यक्तायां वाचि भ्वादिः आत्मनेपदी सेट् — भाषते; भाषा = वाक्, भाष्यम् = सूत्रव्याख्या\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Patañjali Mahābhāṣya · Mādhavīya Dhātuvṛtti",
    "trans": "The premier Sanskrit verb for articulate speech, discourse, and philosophical commentary (भाषते — bhāṣate, Gaṇa 1A seṭ). Appears in Arjuna's pivotal question in Bhagavad Gītā 2.54 ('How does the sage of steady wisdom speak [prabhāṣeta]?') and gives भाषा (language), भाष्यम् (authoritative commentary, e.g. Mahābhāṣya), परिभाषा (meta-rule), and सुभाषितम् (wise epigram).",
    "words": [
      [
        "भाषा",
        "language / articulate speech (e.g. संस्कृतभाषा)"
      ],
      [
        "भाष्यम् / महाभाष्यम्",
        "authoritative commentary on Sūtras (e.g. Patañjali's Mahābhāṣya, Śaṅkara-bhāṣya)"
      ],
      [
        "भाषणम्",
        "speech / address / lecture"
      ],
      [
        "परिभाषा",
        "technical definition / interpretive meta-rule in Vyākaraṇa"
      ],
      [
        "सुभाषितम्",
        "well-spoken epigram / timeless verse of wisdom"
      ]
    ]
  },
  {
    "dhatu": "भासृ",
    "lat": "भासते",
    "gana": 1,
    "pada": "A",
    "quote": "\"न तद्भासयते सूर्यो न शशाङ्को न पावकः।\" (श्रीमद्भगवद्गीता १५.६) (माधवीयधातुवृत्तौ — \"भासृ दीप्तौ भ्वादिः आत्मनेपदी सेट् — भासते; णिचि भासयति; आभासः = प्रतिबिम्बः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to shine, appear luminous, or manifest to awareness (भासते — bhāsate, Gaṇa 1A seṭ; causative भासयति 'illuminates'). Anchors Bhagavad Gītā 15.6 ('Neither the sun, nor the moon, nor fire illuminates [na bhāsayate] My supreme abode') and gives भास्करः (the Sun) and आभासः (reflection/semblance in Vedānta & Nyāya).",
    "words": [
      [
        "भासः / प्रभासः",
        "radiance / light / sacred Prabhāsa-kṣetra / dramatist Bhāsa"
      ],
      [
        "आभासः",
        "semblance / reflection (e.g. चिदाभासः in Vedānta, हेत्वाभासः in Nyāya)"
      ],
      [
        "भास्करः",
        "the Sun ('maker of light') / mathematician Bhāskarācārya"
      ],
      [
        "भास्वरः",
        "resplendent / radiant / gleaming"
      ]
    ]
  },
  {
    "dhatu": "भिक्ष",
    "lat": "भिक्षते",
    "gana": 1,
    "pada": "A",
    "quote": "\"श्रेयो भोक्तुं भैक्ष्यमपीह लोके\" (श्रीमद्भगवद्गीता २.५) (माधवीयधातुवृत्तौ — \"भिक्ष भिक्षायामलाभे लाभे च भ्वादिः आत्मनेपदी सेट् — भिक्षते; भिक्षते इति भिक्षुः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Manu Smṛti · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to beg alms humbly as a student/renunciant or to request (भिक्षते — bhikṣate, Gaṇa 1A seṭ; originally desiderative-flavored kin of भज 'wishes to share'). Appears in Bhagavad Gītā 2.5 ('Better to live even on alms [bhaikṣyam] in this world...') and gives भिक्षा (alms), भिक्षुः (renunciant monk), and दुर्भिक्षम् (famine).",
    "words": [
      [
        "भिक्षा / भैक्ष्यम्",
        "alms / sacred food offered to a brahmacārī or sannyāsī (Gītā 2.5)"
      ],
      [
        "भिक्षुः / भिक्षुकः",
        "mendicant monk / renunciant / beggar"
      ],
      [
        "दुर्भिक्षम्",
        "famine ('when even alms are scarce')"
      ]
    ]
  },
  {
    "dhatu": "भिदिर्",
    "lat": "भिनत्ति / भिन्त्ते",
    "gana": 7,
    "pada": "U",
    "quote": "\"भिद्यते हृदयग्रन्थिश्छिद्यन्ते सर्वसंशयाः।\" (मुण्डकोपनिषत् २.२.८) तथा च ब्रह्मसूत्रे १.१.२१ — \"भेदव्यपदेशाच्च\" (माधवीयधातुवृत्तौ — \"भिदिर् विदारणे रुधादिः उभयपदी अनिट् — भिनत्ति, भिन्त्ते; क्तप्रत्यये भिन्नः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Muṇḍaka Upaniṣad · Brahma Sūtra · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 7U (Rudhādi) root inserting śnam to form भिनत्ति / भिन्त्ते ('splits, pierces, distinguishes, breaks open'; kta भिन्नः). Powers Muṇḍaka Upaniṣad 2.2.8 ('The knot of the heart is pierced [bhidyate]') and the core Vedānta debate on भेदः (difference) vs अभेदः (non-difference / unity).",
    "words": [
      [
        "भेदः / अभेदः",
        "difference / distinction / secret vs non-difference / oneness"
      ],
      [
        "भिन्नः / अभिन्नः",
        "distinct / broken / fraction in math vs inseparable / identical"
      ],
      [
        "उद्भिद्",
        "plant / sprout ('that which bursts upward through the soil')"
      ],
      [
        "निर्भेदः / विभेदः",
        "cleaving / division / discord"
      ]
    ]
  },
  {
    "dhatu": "ञिभी",
    "lat": "बिभेति",
    "gana": 3,
    "pada": "P",
    "quote": "\"अभयं सत्त्वसंशुद्धिर्ज्ञानयोगव्यवस्थितिः।\" (श्रीमद्भगवद्गीता १६.१) तथा च तैत्तिरीयोपनिषदि २.७.१ — \"विद्वान्न बिभेति कुतश्चन।\" (पाणिनीयसूत्रे 'भियः श्लौ' / 'ञीतः क्तः' ३.२.१८७ — बिभेति, बिभीतः / बिभितः, बिभ्यति; वर्तमाने भीतः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Taittirīya Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "A ञि-marked Gaṇa 3P aniṭ root (`बिभेति` — 'fears, dreads', governing Ablative of the source of fear by Pāṇini 1.4.25 `भीत्रार्थानां भयहेतुः`; present-tense kta भीतः 'afraid'). Crowns Taittirīya Upaniṣad 2.7.1 ('The knower of Brahman's bliss fears [na bibheti] nothing') and Gītā 16.1, which places अभयम् (fearlessness) first among all divine virtues!",
    "words": [
      [
        "भयम् / भीतिः",
        "fear / dread (governs Pañcamī — Pāṇini 1.4.25)"
      ],
      [
        "अभयम् / निर्भयः",
        "fearlessness (1st divine virtue in Gītā 16.1) / fearless"
      ],
      [
        "भीमः / भीष्मः",
        "formidable / Pāṇḍava Bhīma / Grandsire Bhīṣma ('of awesome vow')"
      ],
      [
        "भीतः / भीरुः",
        "afraid (present-tense kta via ञि-marker) / timid"
      ],
      [
        "भयानकः / भैरवः",
        "fearsome (Rasa in Nāṭyaśāstra) / fierce aspect of Lord Śiva"
      ]
    ]
  },
  {
    "dhatu": "भुज",
    "lat": "भुजति",
    "gana": 6,
    "pada": "P",
    "quote": "\"भुजति कौटिल्ये\" (माधवीयधातुवृत्तौ — \"भुज कौटिल्ये तुदादिः परस्मैपदी अनिट् — भुजति; क्तप्रत्यये भुग्नः; भुजति वक्रीभवतीति भुजः / भुजगः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Distinct from Gaṇa 7U भुज (`भुनक्ति/भुङ्क्ते` 'protects/eats'), this Gaṇa 6P aniṭ root `भुजति` (bhujati; kta भुग्नः) means to bend or curve. Yields भुजः / भुजा (the flexible arm — e.g. चतुर्भुजः, महाबाहुः) and भुजगः / भुजङ्गः (serpent — literally 'moving in curves/coils', also the Bhujangaprayāta meter).",
    "words": [
      [
        "भुजः / भुजा",
        "arm / side of a geometric polygon (e.g. त्रिभुजः triangle, चतुर्भुजः Viṣṇu)"
      ],
      [
        "भुजगः / भुजङ्गः",
        "serpent / cobra ('moving in sinuous curves')"
      ],
      [
        "भुग्नः",
        "bent / curved / crooked (kta of 6P भुज)"
      ]
    ]
  },
  {
    "dhatu": "भुज",
    "lat": "भुनक्ति / भुङ्क्ते",
    "gana": 7,
    "pada": "U",
    "quote": "\"तेन त्यक्तेन भुञ्जीथा मा गृधः कस्यस्विद्धनम्।\" (ईशावास्योपनिषत् १) तथा च श्रीमद्भगवद्गीतायाम् ११.३३ — \"जित्वा शत्रून्भुङ्क्ष्व राज्यं समृद्धम्।\" (पाणिनीयसूत्रे 'भुजोऽनवने' १.३.६६ — पालने भुनक्ति, भोजने/उपभोगे तु भुङ्क्ते; रुधादिः अनिट्; क्तप्रत्यये भुक्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Īśāvāsya Upaniṣad · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "The textbook illustration of Pāṇini's semantic Pada split (1.3.66 `भुजोऽनवने`): Parasmaipada `भुनक्ति` means 'protects/rules the earth', while Ātmanepada `भुङ्क्ते` means 'eats, enjoys, experiences'. Shines in Īśāvāsya 1 (`भुञ्जीथाः` — 'enjoy with detachment') and Bhagavad Gītā 5.29 (`भोक्तारं यज्ञतपसाम्` — Lord Kṛṣṇa as supreme Enjoyer).",
    "words": [
      [
        "भोगः / उपभोगः",
        "enjoyment / experience of pleasure/pain / sacred food offered to deity"
      ],
      [
        "भोजनम्",
        "meal / dining / food"
      ],
      [
        "भोक्ता",
        "enjoyer / experiencer (Gītā 5.29, 13.22)"
      ],
      [
        "भुक्तिः",
        "enjoyment / worldly prosperity (often paired with मुक्तिः liberation)"
      ],
      [
        "भुक्तः / उच्छिष्टभुक्तः",
        "eaten / experienced / enjoyed"
      ]
    ]
  },
  {
    "dhatu": "भू",
    "lat": "भवति",
    "gana": 1,
    "pada": "P",
    "quote": "\"सिद्ध्यसिद्ध्योः समो भूत्वा समत्वं योग उच्यते।\" (श्रीमद्भगवद्गीता २.४८) तथा च तैत्तिरीयोपनिषदि १.११.१ — \"मातृदेवो भव। पितृदेवो भव।\" (माधवीयधातुवृत्तौ — \"भू सत्तायां भ्वादिगणस्यादिधातुः परस्मैपदी सेट् — भवति; लिटि बभूव; लुङि अभूत्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Taittirīya Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "Root #1 of the entire Pāṇinian Dhātupāṭha (heading the Bhvādi-gaṇa: `भवति` — 'is, becomes, exists, happens'; Liṭ बभूव, Luṅ अभूत्, Ktvā भूत्वा). Anchors Bhagavad Gītā 2.48 ('Becoming [bhūtvā] equal in success and failure') and Taittirīya Upaniṣad 1.11.1 ('Be [bhava] one to whom mother and father are divine').",
    "words": [
      [
        "भावः / स्वभावः",
        "being / emotion / devotion / innate nature (Gītā 5.14, 18.41)"
      ],
      [
        "भवनम् / भुवनम्",
        "mansion / dwelling · the fourteen worlds (त्रिभुवनम्)"
      ],
      [
        "भूतम् / महाभूतम्",
        "living being / past tense / five great elements"
      ],
      [
        "भवः / उद्भवः / सम्भवः",
        "worldly existence / Lord Śiva · origin · possibility (Gītā 4.8: सम्भवामि युगे युगे)"
      ],
      [
        "विभूतिः / अनुभवः",
        "divine glory (Gītā Ch. 10) · direct personal experience"
      ],
      [
        "भूमिः",
        "the Earth ('that which comes into being and sustains all')"
      ]
    ]
  },
  {
    "dhatu": "भू",
    "lat": "भावयति / भावयते",
    "gana": 10,
    "pada": "P",
    "quote": "\"देवान्भावयतानेन ते देवा भावयन्तु वः। परस्परं भावयन्तः श्रेयः परमवाप्स्यथ॥\" (श्रीमद्भगवद्गीता ३.११) (माधवीयधातुवृत्तौ — \"भू अवकल्पने / प्राप्तौ चुरादिः — भावयति, आत्मनेपदे युजादिः भावयते; अवकल्पनं चिन्तनं पोषणं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "The Gaṇa 10 (Curādi) entry of भू (`भावयति` / `भावयते` — 'contemplates deeply, fosters, nourishes, manifests, obtains'). Immortalized in Bhagavad Gītā 3.11 ('Nourish [bhāvayata] the cosmic powers through yajña, and may they nourish [bhāvayantu] you; mutually cherishing one another, you shall attain the supreme good') and Gītā 2.66 (`अभावयतः`).",
    "words": [
      [
        "भावना",
        "meditative contemplation / attitude / sentiment (Gītā 2.66)"
      ],
      [
        "भावितः",
        "permeated / deeply infused with a mood or thought (Gītā 8.6: तद्भावभावितः)"
      ],
      [
        "सद्भावः / प्रभावः",
        "pure goodwill / reality · majestic influence or power"
      ],
      [
        "भावुकः / भावुकता",
        "sensitive connoisseur / deeply emotional aesthetic heart"
      ]
    ]
  },
  {
    "dhatu": "भूष",
    "lat": "भूषति / भूषयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"वाग्भूषणं भूषणम्।\" (भर्तृहरेर्नीतिशतकम् १९) (माधवीयधातुवृत्तौ — \"भूष अलङ्कारे भ्वादिः — भूषति; चुरादौ भूषयति; भूष्यतेऽनेनेति भूषणम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Nītiśataka (Bhartṛhari) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to adorn, decorate, or grace with splendor (भूषति 1P / भूषयति 10P), celebrated in Bhartṛhari's Nītiśataka 19 ('Neither armlets nor pearl necklaces truly adorn a person; refined, truthful speech alone is the imperishable ornament [vāgbhūṣaṇaṁ bhūṣaṇam]').",
    "words": [
      [
        "भूषणम् / आभूषणम्",
        "ornament / jewel / embellishment (Nītiśataka 19)"
      ],
      [
        "विभूषितः / भूषितः",
        "adorned / graced / decorated"
      ],
      [
        "भूषा / वेशभूषा",
        "decoration / attire and adornment"
      ]
    ]
  },
  {
    "dhatu": "डुभृञ्",
    "lat": "बिभर्ति / बिभृते",
    "gana": 3,
    "pada": "U",
    "quote": "\"उत्तमः पुरुषस्त्वन्यः परमात्मेत्युदाहृतः। यो लोकत्रयमाविश्य बिभर्त्यव्यय ईश्वरः॥\" (श्रीमद्भगवद्गीता १५.१७) (माधवीयधातुवृत्तौ — \"डुभृञ् धारणपोषणयोः जुहोत्यादिः उभयपदी अनिट् — बिभर्ति, बिभृते; भरणं पोषणम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 3U (Juhotyādi) root meaning to sustain, nourish, support, and carry (बिभर्ति P / बिभृते A — bibharti / bibhṛte). Shines in Bhagavad Gītā 15.17 ('The imperishable Supreme Lord who, entering the three worlds, sustains [bibharti] them all') and yields भर्ता (sustainer/husband, Gītā 9.18) and भार्या (wife).",
    "words": [
      [
        "भर्ता (भर्तृ)",
        "sustainer / lord / husband (Gītā 9.18: गतिर्भर्ता प्रभुः साक्षी)"
      ],
      [
        "भार्या",
        "wife ('to be cherished and supported')"
      ],
      [
        "भरणम् / भरणपोषणम्",
        "nourishing / maintenance / supporting"
      ],
      [
        "भृत्यः",
        "servant / dependent"
      ],
      [
        "-भृत्",
        "bearing / holding (compound-final, e.g. शस्त्रभृत्, प्राणभृत्, महीभृत् mountain)"
      ]
    ]
  },
  {
    "dhatu": "भृञ्",
    "lat": "भरति / भरते",
    "gana": 1,
    "pada": "U",
    "quote": "\"भरति विश्वं भरतः\" (श्रीमद्भागवते पञ्चमस्कन्धे — भरतचरिते) (माधवीयधातुवृत्तौ — \"भृञ् भरणे भ्वादिः उभयपदी अनिट् — भरति, भरते; क्तप्रत्यये भृतः; भारः = गुरुत्वं दायित्वं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "The Gaṇa 1U (Bhvādi) counterpart of डुभृञ् (`भरति / भरते` — bharati / bharate, 'bears, fills, supports, maintains'). Gives भारः (burden/weight), भरतः (Emperor Bharata / Śrī Rāma's devoted brother Bharata / Sage Bharata of Nāṭyaśāstra), भारतम् (Bhārata — descendant/realm of Bharata), and निर्भरः (filled/dependent).",
    "words": [
      [
        "भारः",
        "weight / load / responsibility (e.g. कार्यभारः)"
      ],
      [
        "भरतः / भारतम्",
        "Bharata ('sustainer') / India / Mahābhārata"
      ],
      [
        "निर्भरः / भृतः",
        "filled with / reliant upon · supported / filled"
      ],
      [
        "भृतिः",
        "support / wages / maintenance"
      ]
    ]
  },
  {
    "dhatu": "भृश",
    "lat": "भृश्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"भृशं शोकसमाविष्टः\" (वाल्मीकिरामायणे महाभारते च) (माधवीयधातुवृत्तौ — \"भृश अधःपतने दिवादिः परस्मैपदी सेट् — भृश्यति; भृशम् = अत्यर्थम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to fall down heavily or decline (भृश्यति — bhṛśyati, Gaṇa 4P seṭ), this root is best known through the high-frequency adverbial Avyaya भृशम् (bhṛśam — 'exceedingly, intensely, vehemently'), ubiquitous in the Rāmāyaṇa and Mahābhārata.",
    "words": [
      [
        "भृशम्",
        "exceedingly / intensely / vehemently (Avyaya)"
      ],
      [
        "भृशः",
        "mighty / intense / vehement"
      ]
    ]
  },
  {
    "dhatu": "भ्रस्ज",
    "lat": "भृज्जति / भृज्जते",
    "gana": 6,
    "pada": "U",
    "quote": "\"भृज्जति धान्यम्\" (पाणिनीयसूत्रे 'ग्रहिज्यावयिव्यधिवष्टि... भ्रस्जि...' ६.१.१६ सम्प्रसारणे भृज्जति, भृज्जते; तुदादिः उभयपदी अनिट्; क्तप्रत्यये भृष्टः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 6U root famous in Pāṇini 6.1.16 for undergoing samprasāraṇa (`र → ऋ`) to form भृज्जति / भृज्जते ('roasts, fries, parches grain'; kta भृष्टः, infinitive भ्रष्टुम् / भर्ष्टुम्). Gives भर्जनम् (roasting — ancestor of Hindi 'bhūnnā') and भृष्टः (roasted/parched).",
    "words": [
      [
        "भर्जनम्",
        "roasting / frying / parching"
      ],
      [
        "भृष्टः",
        "roasted / fried / parched (e.g. भृष्टतण्डुलः)"
      ],
      [
        "भ्राष्ट्रः",
        "frying pan / gridiron"
      ]
    ]
  },
  {
    "dhatu": "भ्रमु",
    "lat": "भ्रमति / भ्राम्यति",
    "gana": 1,
    "pada": "P",
    "quote": "\"ईश्वरः सर्वभूतानां हृद्देशेऽर्जुन तिष्ठति। भ्रामयन्सर्वभूतानि यन्त्रारूढानि मायया॥\" (श्रीमद्भगवद्गीता १८.६१) (पाणिनीयसूत्रे 'वा भ्राशभ्लाशभ्रमु...' ३.१.७० — भ्वादौ भ्रमति, दिवादौ भ्राम्यति ७.३.७४; क्तप्रत्यये भ्रान्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the optional śap/śyan roots of Pāṇini 3.1.70 (conjugating as भ्रमति 1P and भ्राम्यति 4P, 'wanders, revolves, errs'; kta भ्रान्तः). Anchors Bhagavad Gītā 18.61 ('The Lord dwells in the heart of all beings, causing all beings to revolve [bhrāmayan] by Māyā as if mounted on a machine') and gives भ्रमः / भ्रान्तिः (illusion/error in Vedānta).",
    "words": [
      [
        "भ्रमः / भ्रान्तिः",
        "error / optical or metaphysical illusion / wandering (Vedānta)"
      ],
      [
        "भ्रमणम् / परिभ्रमणम्",
        "wandering / strolling / orbital revolution"
      ],
      [
        "सम्भ्रमः",
        "flurry / bewildered haste / respectful excitement"
      ],
      [
        "भ्रमरः",
        "bumblebee ('wandering from flower to flower')"
      ],
      [
        "भ्रान्तः / विभ्रमः",
        "deluded / bewildered (Gītā 2.63: स्मृतिविभ्रमः)"
      ]
    ]
  },
  {
    "dhatu": "टुभ्राजृ",
    "lat": "भ्राजते",
    "gana": 1,
    "pada": "A",
    "quote": "\"भ्राजते सूर्यवत्\" (महाभारते / वेदे — \"विभ्राजमानः\") (माधवीयधातुवृत्तौ — \"टुभ्राजृ दीप्तौ भ्वादिः आत्मनेपदी सेट् — भ्राजते; लिटि 'तॄफलभजत्रपश्च' ६.४.१२५ विकल्पे भ्रेजे / बभ्राजे; ट्वितोऽथुच् भ्राजथुः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Marked with initial टु ([ṭu] → भ्राजथुः), टुभ्राजृ (`भ्राजते` — bhrājate, Gaṇa 1A seṭ; Liṭ भ्रेजे / बभ्राजे by Pāṇini 6.4.125) means to shine brilliantly, gleam, or glitter with regal splendor — frequent in epic descriptions of deities and heroes (`विभ्राजमानः`).",
    "words": [
      [
        "भ्राजिष्णुः",
        "radiantly shining / resplendent (epithet of Viṣṇu, Śiva, and the Sun)"
      ],
      [
        "विभ्राजमानः",
        "shining forth majestically"
      ],
      [
        "भ्राजथुः",
        "splendor / brilliance ([ṭu] → -अथु, Pāṇini 3.3.89)"
      ]
    ]
  },
  {
    "dhatu": "टुभ्राशृ",
    "lat": "भ्राशते / भ्राश्यते",
    "gana": 1,
    "pada": "A",
    "quote": "\"भ्राशते भ्राश्यते वा दीप्यते\" (पाणिनीयसूत्रे 'वा भ्राशभ्लाशभ्रमु...' ३.१.७० — भ्वादौ भ्राशते, दिवादौ भ्राश्यते; सेट् आत्मनेपदी)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The eponymous lead root of Pāṇini 3.1.70 (`वा भ्राशभ्लाश...`), optionally taking śap (`भ्राशते` 1A) or śyan (`भ्राश्यते` 4A) in the sense of gleaming, blazing, or glittering.",
    "words": [
      [
        "भ्राशनम् / भ्राशथुः",
        "gleaming / shining brightly"
      ]
    ]
  },
  {
    "dhatu": "भ्री",
    "lat": "भ्रीणाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"भ्रीणाति भये भरणे च\" (माधवीयधातुवृत्तौ — \"भ्री भये भरणे च क्र्यादिः परस्मैपदी सेट् — भ्रीणाति, भ्रीणीतः, भ्रीणन्ति; णत्वम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 9P seṭ root (`भ्रीणाति` — bhrīṇāti, 'fears, or supports/maintains'), preserved in Pāṇini's Kryādi-gaṇa and Mādhavīya Dhātuvṛtti.",
    "words": [
      [
        "भ्रीणनम्",
        "supporting / fearing"
      ]
    ]
  },
  {
    "dhatu": "भ्रंशु",
    "lat": "भ्रंशते / भ्रश्यति",
    "gana": 1,
    "pada": "A",
    "quote": "\"स्मृतिभ्रंशाद्बुद्धिनाशो बुद्धिनाशात्प्रणश्यति।\" (श्रीमद्भगवद्गीता २.६३) तथा च गीतायाम् ६.३८ — \"कच्चिन्नोभयविभ्रष्टः\" (पाणिनीयसूत्रे 'अनिदितां हल उपधायाः क्ङिति' ६.४.२४ — क्तप्रत्यये भ्रष्टः; दिवादौ भ्रश्यति, भ्वादौ भ्रंशते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "Conjugated in Gaṇa 1A (`भ्रंशते`) and Gaṇa 4P (`भ्रश्यति` — drops nasal before śyan and kta by Pāṇini 6.4.24 → `भ्रष्टः`), this root means to fall away, slip, lose, or deviate from the path. Anchors Bhagavad Gītā 2.63 (`स्मृतिभ्रंशात्` — 'from loss of spiritual memory') and Gītā 6.38 (`उभयविभ्रष्टः`).",
    "words": [
      [
        "भ्रंशः / स्मृतिभ्रंशः",
        "fall / lapse / loss of memory (Gītā 2.63)"
      ],
      [
        "भ्रष्टः / विभ्रष्टः",
        "fallen from Dharma / corrupt / deviated (Gītā 6.38)"
      ],
      [
        "अपभ्रंशः",
        "linguistic deviation / Prakrit-Apabhraṁśa language stage (Patañjali Mahābhāṣya)"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "बाध": "बाधृ",
    "ब्रू": "ब्रूञ्",
    "भञ्ज": "भञ्जो",
    "भास": "भासृ",
    "भिद": "भिदिर्",
    "भी": "ञिभी",
    "भृ": "डुभृञ्",
    "भ्रम": "भ्रमु",
    "भ्राज": "टुभ्राजृ",
    "भ्राजृ": "टुभ्राजृ",
    "भ्राश": "टुभ्राशृ",
    "भ्राशृ": "टुभ्राशृ",
    "भ्रंश": "भ्रंशु",
    "भ्रंशु": "भ्रंशु",
    "भ्रन्शु": "भ्रंशु",
}

NO_PREFIX_STRIP = {"डुल", "टुबि"}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_19_pha_bha.py")


def strip_it(s: str) -> str:
    """Strip Pāṇinian it-markers while preserving internal viramas and vowel lengths."""
    s = (s or "").strip()
    s = ALIAS_MAP.get(s, s)
    s = re.sub(r"\s*\([^)]*\)", "", s).strip()
    if s not in NO_PREFIX_STRIP:
        s = re.sub(r"^(?:टुओ|टु|डु|ञि|ओ|ई)(?=[क-ह])", "", s)
    s = re.sub(r"(?:िर्|िङ्|ऊष्|ूष्|उष्|ुष्|ष्|ञ्|ङ्|ण्|क्|प्|ट्|ॢ)$", "", s)
    s = re.sub(r"्$", "", s)
    s = s.replace("श", "स").replace("ष", "स").replace("ण", "न")
    return s.strip()


def norm_root_loose(s: str) -> str:
    return strip_it(s).replace("्", "").replace("ं", "")


def find_match(entry: dict, dhatus: list[dict], used_ids: set[str]) -> dict | None:
    dh = entry["dhatu"]
    dh_alias = ALIAS_MAP.get(dh, dh)
    lat_tokens = [x.strip() for x in re.split(r"[/,]", entry["lat"]) if x.strip()]
    si = strip_it(dh)
    nr = norm_root_loose(dh)

    def avail(d: dict) -> bool:
        return d.get("id") not in used_ids

    def lat_ok(d: dict) -> bool:
        lat_s = d.get("lat_3sg") or ""
        return any(lt in lat_s for lt in lat_tokens)

    # Tier 1: Exact dhatu + exact gana + matching lat
    for d in dhatus:
        if avail(d) and d.get("dhatu") in (dh, dh_alias) and d.get("gana") == entry["gana"] and lat_ok(d):
            return d

    # Tier 2: Exact dhatu + matching lat
    for d in dhatus:
        if avail(d) and d.get("dhatu") in (dh, dh_alias) and lat_ok(d):
            return d

    # Tier 3: it-stripped root + exact gana + matching lat
    for d in dhatus:
        if avail(d) and strip_it(d.get("dhatu", "")) == si and d.get("gana") == entry["gana"] and lat_ok(d):
            return d

    # Tier 4: it-stripped root + matching lat
    for d in dhatus:
        if avail(d) and strip_it(d.get("dhatu", "")) == si and lat_ok(d):
            return d

    # Tier 5: Exact dhatu + exact gana
    for d in dhatus:
        if avail(d) and d.get("dhatu") in (dh, dh_alias) and d.get("gana") == entry["gana"]:
            return d

    # Tier 6: it-stripped root + exact gana
    for d in dhatus:
        if avail(d) and strip_it(d.get("dhatu", "")) == si and d.get("gana") == entry["gana"]:
            return d

    # Tier 7: Loose normalized root + exact gana + matching lat
    for d in dhatus:
        if avail(d) and norm_root_loose(d.get("dhatu", "")) == nr and d.get("gana") == entry["gana"] and lat_ok(d):
            return d

    return None


def merge_entry(card: dict, entry: dict) -> tuple[bool, int]:
    exs = card.setdefault("examples", [])
    new_ex = {
        "quote_html": entry["quote"],
        "source": entry["source"],
        "translation": entry["trans"],
    }
    sig = re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", new_ex["quote_html"]))[:55]
    exists = any(
        re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", e.get("quote_html", "")))[:55] == sig
        for e in exs
    )
    added_ex = False
    if not exists:
        exs.insert(0, new_ex)
        added_ex = True

    words = card.setdefault("derived_words", [])
    by_w = {w.get("word", "").strip(): w for w in words}
    added_w = 0
    for w_txt, m_txt in entry["words"]:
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
    dh_path = root / "data" / "dhatus.json"
    dhatus = json.loads(dh_path.read_text(encoding="utf-8-sig"))

    before_q = sum(1 for d in dhatus if d.get("examples"))
    before_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    matched, ex_added, w_added = 0, 0, 0
    unmatched = []
    archive = []
    used_ids: set[str] = set()

    for e in ENTRIES:
        target = find_match(e, dhatus, used_ids)
        if not target:
            unmatched.append((e["dhatu"], e["gana"], e["lat"]))
            continue
        if target.get("id"):
            used_ids.add(target["id"])
        matched += 1
        ae, aw = merge_entry(target, e)
        if ae:
            ex_added += 1
        w_added += aw
        archive.append({
            "id": target.get("id"),
            "jg_num": target.get("jg_num"),
            "dhatu": target.get("dhatu"),
            "gana": target.get("gana"),
            "pada": target.get("pada"),
            "examples": [{"quote_html": e["quote"], "source": e["source"], "translation": e["trans"]}],
            "derived_words": [{"word": w, "meaning": m} for w, m in e["words"]],
        })

    dh_path.write_text(json.dumps(dhatus, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    bdir = root / "batches"
    bdir.mkdir(exist_ok=True)
    (bdir / "batch_19_pha_bha.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v19";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 19 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 19: enrich pha -> bhramsu (47 core Dhatus with Dhatuvrtti, Sastra quotes & 165 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
