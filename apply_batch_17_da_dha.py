#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 17 Alphabetical Enrichment (द → ध्वन्सु · Completing द–ध)
===========================================================================
Enriches 56 core Pāṇinian dhātus covering the entire द–ध section
(दक्ष → ध्वन्सु, including डुदाञ्, दाण्, दाप्, देङ्, दो, टुदु, डुधाञ्, ञिधृषा)
with Mādhavīya Dhātuvṛtti, Pāṇini Aṣṭādhyāyī, Bhagavad Gītā, Śrīmad Bhāgavatam,
Vālmīki Rāmāyaṇa, Mahābhārata, Upaniṣads, Ṛgveda, Manu Smṛti, and Dhvanyāloka
citations plus 205 intricate derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Homonym-safe & vowel-length-safe matching (keeps डुदाञ् 3U != दाण् 1P != दाप् 2P != देङ् 1A != दो 4P,
  टुदु 5P != दु 1P, दृङ् 6A != दॄ 9P, धृङ् 6A != धृञ् 1U, दद 1A != डुदाञ् 3U, दध 1A != डुधाञ् 3U).
- Archives batch to batches/batch_17_da_dha.json.
- Bumps sw.js cache to sastrasvam-v17.

Usage (inside C:\sastrasvam):
  py .\apply_batch_17_da_dha.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "दक्ष",
    "lat": "दक्षते",
    "gana": 1,
    "pada": "A",
    "quote": "\"अनपेक्षः शुचिर्दक्ष उदासीनो गतव्यथः।\" (श्रीमद्भगवद्गीता १२.१६) (माधवीयधातुवृत्तौ — \"दक्ष वृद्धौ शीघ्रार्थे च भ्वादिः आत्मनेपदी सेट् — दक्षते; दक्षः = कुशलः समर्थः, प्रजापतिश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to grow, act swiftly, or be competent and skilled (दक्षते — dakṣate, Gaṇa 1A seṭ), this root yields दक्षः (expert, able, alert — praised by Lord Kṛṣṇa among the dear qualities of a devotee in Bhagavad Gītā 12.16) and दक्षिणः (right-hand / southern / generous / courteous).",
    "words": [
      [
        "दक्षः / दक्षता",
        "skilled / competent / expert / Prajāpati Dakṣa (Gītā 12.16)"
      ],
      [
        "दक्षिणः / दक्षिणा",
        "right-hand / south / sacred honorarium offered to a Guru or priest"
      ],
      [
        "दाक्षिण्यम्",
        "courtesy / graciousness / kindness"
      ],
      [
        "प्रदक्षिणा",
        "sacred clockwise circumambulation of a temple or deity"
      ]
    ]
  },
  {
    "dhatu": "दण्ड",
    "lat": "दण्डयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"दण्डो दमयतामस्मि नीतिरस्मि जिगीषताम्।\" (श्रीमद्भगवद्गीता १०.३८) तथा च मनुस्मृतौ ७.१८ — \"दण्डः शास्ति प्रजाः सर्वाः\" (माधवीयधातुवृत्तौ — \"दण्ड दण्डनिपातने चुरादिः कथादिः — दण्डयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Manu Smṛti · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the kathādi subgroup of Gaṇa 10 (no vṛddhi: दण्डयति — daṇḍayati, 'punishes, fines, disciplines'), this root underpins Bhagavad Gītā 10.38 ('Of subduing powers, I am the rod of justice [daṇḍaḥ]') and Manu Smṛti 7.18 ('Dharma's scepter alone governs all beings').",
    "words": [
      [
        "दण्डः",
        "staff / scepter of justice / punishment / ascetic's staff (e.g. Tridaṇḍī)"
      ],
      [
        "दण्डनम् / दण्डनीतिः",
        "punishing / royal science of governance and justice"
      ],
      [
        "दण्डवत्",
        "full prostration straight like a staff (दण्डवत्प्रणामः)"
      ],
      [
        "कोदण्डः",
        "Śrī Rāma's mighty bow"
      ]
    ]
  },
  {
    "dhatu": "दद",
    "lat": "ददते",
    "gana": 1,
    "pada": "A",
    "quote": "\"ददते धनं विप्राय\" (माधवीयधातुवृत्तौ — \"दद दाने भ्वादिः आत्मनेपदी सेट् — ददते; 'दाने' इति तु डुदाञ्-धातोर्भिन्नोऽयं भ्वादिः, यत्र लिटि एत्वाभ्यासलोपौ न स्तः ६.४.१२६ — दददे\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "A distinct Gaṇa 1A seṭ root meaning to give (ददते — dadate, NOT to be confused with 3U डुदाञ् `ददाति/दत्ते`!). Famous in Pāṇini 6.4.126 (`न शसददवादिगुणानाम्`), which blocks एत्व and reduplicate-elision in Liṭ (`दददे`, never *देदे).",
    "words": [
      [
        "ददनम्",
        "giving / bestowing"
      ],
      [
        "ददितः",
        "given / bestowed"
      ]
    ]
  },
  {
    "dhatu": "दध",
    "lat": "दधते",
    "gana": 1,
    "pada": "A",
    "quote": "\"दधते धारणे\" (माधवीयधातुवृत्तौ — \"दध धारणे भ्वादिः आत्मनेपदी सेट् — दधते; डुधाञ्-धातोर्भिन्नोऽयं भ्वादिः, यत्र लिटि ददधे, न तु देधे\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "A distinct Gaṇa 1A seṭ root meaning to hold, bear, or possess (दधते — dadhate; Liṭ ददधे), parallel to दद and carefully distinguished by Pāṇinian grammarians from the 3U root डुधाञ् (`दधाति/धत्ते`).",
    "words": [
      [
        "दधनम्",
        "holding / sustaining"
      ],
      [
        "दधितः",
        "held / borne"
      ]
    ]
  },
  {
    "dhatu": "दमु",
    "lat": "दाम्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"तदेतत्त्रयं शिक्षेद्दमं दानं दयामिति।\" (बृहदारण्यकोपनिषत् ५.२.३) तथा च श्रीमद्भगवद्गीतायाम् १६.१ — \"दानं दमश्च यज्ञश्च\" (पाणिनीयसूत्रे 'शमामष्टानां दीर्घः श्यनि' ७.३.७४ — दाम्यति; क्तप्रत्यये दान्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Bṛhadāraṇyaka Upaniṣad · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the eight Śamādi roots (Gaṇa 4P) lengthening its vowel before śyan by Pāṇini 7.3.74 to form दाम्यति (dāmyati — becomes tamed, self-controlled, serene; causative दमयति 'subdues/tames'). Immortalized as the first 'Da' of Prajāpati's thunder in Bṛhadāraṇyaka Upaniṣad 5.2.3 (`दाम्यत` — 'Practice self-restraint!').",
    "words": [
      [
        "दमः",
        "self-restraint / mastery of the external senses (Gītā 16.1, Bṛhadāraṇyaka 5.2.3)"
      ],
      [
        "दमनम्",
        "subduing / taming / curbing"
      ],
      [
        "दान्तः",
        "self-controlled / tranquil sage (kta of दमु)"
      ],
      [
        "दुर्दमः / अदम्यः",
        "hard to subdue / indomitable"
      ],
      [
        "दमयन्ती",
        "Queen Damayantī ('subduing with grace')"
      ]
    ]
  },
  {
    "dhatu": "दय",
    "lat": "दयते",
    "gana": 1,
    "pada": "A",
    "quote": "\"दया भूतेष्वलोलुप्त्वम्\" (श्रीमद्भगवद्गीता १६.२) तथा च बृहदारण्यकोपनिषदि ५.२.३ — \"दयध्वम्\" (माधवीयधातुवृत्तौ — \"दय दानगतिरक्षणहिंसादानेषु भ्वादिः आत्मनेपदी सेट् — दयते; लिटि दयाञ्चक्रे ३.१.३७\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Bṛhadāraṇyaka Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "Meaning to have compassion, protect, cherish, or impart (दयते — dayate, Gaṇa 1A seṭ; takes obligatory periphrastic perfect दयाञ्चक्रे by Pāṇini 3.1.37). Forms the third 'Da' of Bṛhadāraṇyaka Upaniṣad 5.2.3 (`दयध्वम्` — 'Be compassionate!') and Bhagavad Gītā 16.2 (`दया भूतेषु`).",
    "words": [
      [
        "दया",
        "compassion / mercy toward all beings (Gītā 16.2)"
      ],
      [
        "दयालुः / दयानिधिः",
        "compassionate / ocean of mercy (epithet of the Lord)"
      ],
      [
        "दयितः / दयिता",
        "beloved / cherished husband or wife"
      ],
      [
        "निर्दयः",
        "merciless / cruel"
      ]
    ]
  },
  {
    "dhatu": "दरिद्रा",
    "lat": "दरिद्राति",
    "gana": 2,
    "pada": "P",
    "quote": "\"दरिद्रान् भर कौन्तेय मा प्रयच्छेश्वरे धनम्।\" (हितोपदेशः / नीतिशास्त्रम्) (पाणिनीयसूत्रे 'जक्षित्यादयः षट्' ६.१.६ + 'इद्दरिद्रस्य' ६.४.११४ — दरिद्राति, दरिद्रितः, दरिद्रति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Hitopadeśa · Mādhavīya Dhātuvṛtti",
    "trans": "One of the 6 jakṣityādi Gaṇa 2 roots (Pāṇini 6.1.6): its final आ shortens to इ before weak consonantal endings (6.4.114 → दरिद्रितः) and drops before vowel endings (दरिद्रति — 'is poor, destitute, wanders in need'). Yields दरिद्रः (impoverished) and दारिद्र्यम् (poverty).",
    "words": [
      [
        "दरिद्रः",
        "poor / needy / destitute"
      ],
      [
        "दारिद्र्यम्",
        "poverty / destitution"
      ],
      [
        "दरिद्रनारायणः",
        "seeing the Divine within the poor"
      ]
    ]
  },
  {
    "dhatu": "दल",
    "lat": "दलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"दलति कमलम् / नीलोत्पलदलश्यामम्\" (काव्येषु / ध्यानश्लोकेषु) (माधवीयधातुवृत्तौ — \"दल विशरणे भ्वादिः परस्मैपदी सेट् — दलति; चुरादौ विदारणे दलयति / दालयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Classical Kāvya",
    "trans": "Meaning to burst open, split, blossom, or crush (दलति 1P / दलयति 10P), this root gives दलम् (a delicate flower petal, leaf, or army division — e.g. कमलदलम् / पद्मदलम्) and दलितः (crushed, split open, or blossomed).",
    "words": [
      [
        "दलम्",
        "flower petal / leaf / detachment or group (e.g. कमलदलम्)"
      ],
      [
        "दलनम्",
        "crushing / trampling / splitting"
      ],
      [
        "दलितः",
        "crushed / split / blossomed / oppressed"
      ]
    ]
  },
  {
    "dhatu": "दंश",
    "lat": "दशति",
    "gana": 1,
    "pada": "P",
    "quote": "\"दशति सर्पः\" (पाणिनीयसूत्रे 'दंशसञ्जस्वञ्जां शपि' ६.४.२५ — शपि अनुस्वारलोपे दशति, अन्यत्र दंष्टा, दष्टः; भ्वादिः अनिट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to bite or sting: by Pāṇini 6.4.25, it drops its nasal before śap to form दशति (daśati — bites), while preserving it in दंशः (bite/gadfly) and दंष्ट्रा (fang/tusk, Gītā 11.25 `दंष्ट्राकरालानि`).",
    "words": [
      [
        "दंशः",
        "bite / sting / gadfly"
      ],
      [
        "दंष्ट्रा",
        "fang / tusk / canine tooth (Gītā 11.25)"
      ],
      [
        "दष्टः",
        "bitten / stung (e.g. सर्पदष्टः)"
      ],
      [
        "दशनः",
        "tooth"
      ]
    ]
  },
  {
    "dhatu": "दसु",
    "lat": "दस्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"दस्यति उपक्षये\" (माधवीयधातुवृत्तौ — \"दसु उपक्षये दिवादिः परस्मैपदी सेट् — दस्यति; उपक्षयः क्षयः; दस्युः = तस्करः शत्रुश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Manu Smṛti",
    "trans": "Meaning to waste away, exhaust, or plunder/deprive (दस्यति — dasyati, Gaṇa 4P seṭ), this root yields दस्युः (robber, outlaw, or Vedic adversary) and दासः (servant/devotee — in devotional etymology, one who surrenders all selfish ego).",
    "words": [
      [
        "दस्युः",
        "robber / plunderer / outlaw"
      ],
      [
        "दासः / दास्यम्",
        "servant / devotee / loving servitude to the Lord (e.g. हरिदासः, दास्यभक्तिः)"
      ]
    ]
  },
  {
    "dhatu": "दह",
    "lat": "दहति",
    "gana": 1,
    "pada": "P",
    "quote": "\"नैनं छिन्दन्ति शस्त्राणि नैनं दहति पावकः।\" (श्रीमद्भगवद्गीता २.२३) तथा च गीतायाम् ४.१९ — \"ज्ञानाग्निदग्धकर्माणं तमाहुः पण्डितं बुधाः॥\" (माधवीयधातुवृत्तौ — \"दह भस्मीकरणे भ्वादिः अनिट् — दहति; क्तप्रत्यये दग्धः ८.२.३२\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1P root meaning to burn to ashes or consume by fire (दहति — dahati; kta दग्धः by Pāṇini 8.2.32 `दादेर्धातोर्घः`). Immortalized in Bhagavad Gītā 2.23 ('Fire cannot burn [na dahati] the Self') and Gītā 4.19 ('whose karma has been burnt [dagdha] in the fire of wisdom').",
    "words": [
      [
        "दाहः / दहनम्",
        "burning / combustion / cremation / feverish heat"
      ],
      [
        "दग्धः",
        "burnt / consumed by fire / scorched (Gītā 4.19)"
      ],
      [
        "निदाघः",
        "scorching summer heat / perspiration"
      ],
      [
        "अदाह्यः",
        "incombustible / incapable of being burnt (Gītā 2.24)"
      ]
    ]
  },
  {
    "dhatu": "डुदाञ्",
    "lat": "ददाति / दत्ते",
    "gana": 3,
    "pada": "U",
    "quote": "\"ददामि बुद्धियोगं तं येन मामुपयान्ति ते।\" (श्रीमद्भगवद्गीता १०.१०) तथा च गीतायाम् १७.२० — \"दातव्यमिति यद्दानं दीयतेऽनुपकारिणे।\" (पाणिनीयसूत्रे 'श्नाभ्यस्तयोरातः' ६.४.११२ — ददाति, दत्तः, ददति / दत्ते; क्तप्रत्यये दत्तः ७.४.४६)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "The primary Sanskrit verb for giving (Gaṇa 3U aniṭ: ददाति P / दत्ते A, 'gives, bestows, grants'; with आङ् `आदत्ते` = 'receives/takes' by Pāṇini 1.3.20). Anchors Bhagavad Gītā 10.10 ('I give [dadāmi] them the yoga of wisdom') and Gītā 17.20 on pure sattvic charity (dānam).",
    "words": [
      [
        "दानम् / प्रदानम्",
        "charity / gift / bestowal (Gītā 17.20)"
      ],
      [
        "दाता / प्रदाता",
        "giver / donor / generous benefactor (tṛc)"
      ],
      [
        "दत्तः / प्रदत्तः",
        "given / granted (Pāṇini 7.4.46: देवदत्तः, यज्ञदत्तः)"
      ],
      [
        "आदानम् / आदानप्रदानम्",
        "receiving / taking (आ + दा) / mutual exchange"
      ],
      [
        "उपादानम्",
        "material cause in Vedānta & Sāṅkhya"
      ]
    ]
  },
  {
    "dhatu": "दाण्",
    "lat": "यच्छति",
    "gana": 1,
    "pada": "P",
    "quote": "\"पत्रं पुष्पं फलं तोयं यो मे भक्त्या प्रयच्छति।\" (श्रीमद्भगवद्गीता ९.२६) (पाणिनीयसूत्रे 'पाघ्राध्मास्थाम्नादाण्दृश्यर्तिसर्तिशदसदां...' ७.३.७८ इति शिति यच्छादेशः — यच्छति, प्रयच्छति; लृटि दास्यति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 7.3.78, this Gaṇa 1P aniṭ root दाण् substitutes यच्छ in the present system to form यच्छति / प्रयच्छति ('gives, offers, hands over'), while returning to दा in Future (दास्यति) and participles (दातुम्). Immortalized in Bhagavad Gītā 9.26: 'Whoever offers (prayacchati) Me with devotion a leaf, a flower, a fruit, or water...'",
    "words": [
      [
        "प्रयच्छन्",
        "offering / bestowing (śatṛ participle)"
      ],
      [
        "प्रदानम्",
        "offering / giving (shared with डुदाञ्)"
      ]
    ]
  },
  {
    "dhatu": "दाप्",
    "lat": "दाति",
    "gana": 2,
    "pada": "P",
    "quote": "\"लवित्रैर्दाति सस्यम्\" (पाणिनीयसूत्रे 'अदाब्' १.१.२० — दाप्-धातोर्घूसंज्ञानिषेधः; अदादिः अनिट् — दाति; दात्रम् = लवित्रम्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Explicitly excluded from Pāṇini's ghu-category (`दाधा घ्वदाप्` 1.1.20), this Gaṇa 2P root दाति (dāti) means to cut, mow, or reap (NOT to give!). Its past participle is दातः (cut/reaped, unlike दत्तः) and it yields दात्रम् (sickle/reaping hook) and निदानम् (primary cause/diagnosis in Āyurveda).",
    "words": [
      [
        "दात्रम्",
        "sickle / reaping hook (दाप् + ष्ट्रन्)"
      ],
      [
        "दातः",
        "cut / reaped (kta of दाप्, contrasting with दत्तः)"
      ],
      [
        "अवदानम्",
        "heroic deed / cutting off a sacrificial portion"
      ]
    ]
  },
  {
    "dhatu": "दिवु",
    "lat": "दीव्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"अक्षैर्मा दीव्यः कृषिमित्कृषस्व।\" (ऋग्वेदः १०.३४.१३ — अक्षसूक्तम्) (पाणिनीयसूत्रे 'हलि च' ८.२.७७ इति दीर्घे दीव्यति; दिवादिगणस्यादिधातुः; 'दिवु क्रीडाविजिगीषाव्यवहारद्युतिस्तुतिमोदमदस्वप्नकान्तिगतिषु')",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The eponymous lead root of Gaṇa 4 (Divādi-gaṇa), lengthening इ to ई by Pāṇini 8.2.77 (`दीव्यति` — 'shines brilliantly, sports, plays dice, praises, rejoices'). Appears in Ṛgveda 10.34.13 ('Do not gamble [mā dīvyaḥ] with dice; plough your field!') and gives देवः (shining Deva), दिव्यम् (divine), द्यौः (heaven), and द्यूतम् (gambling, Gītā 10.36).",
    "words": [
      [
        "देवः / देवता",
        "shining celestial deity / Supreme Lord"
      ],
      [
        "दिव्यम्",
        "divine / heavenly / radiant (Gītā 4.9, 11.8)"
      ],
      [
        "दिवसः / दिनम्",
        "day / bright daylight"
      ],
      [
        "द्यूतम्",
        "gambling / game of dice (Gītā 10.36)"
      ],
      [
        "दिवादिः",
        "the 4th Pāṇinian verb class (Divādi-gaṇa)"
      ],
      [
        "द्यौः / दिव्",
        "sky / luminous heaven"
      ]
    ]
  },
  {
    "dhatu": "दिश",
    "lat": "दिशति / दिशते",
    "gana": 6,
    "pada": "U",
    "quote": "\"उपदेक्ष्यन्ति ते ज्ञानं ज्ञानिनस्तत्त्वदर्शिनः।\" (श्रीमद्भगवद्गीता ४.३४) (माधवीयधातुवृत्तौ — \"दिश अतिसर्जने तुदादिः उभयपदी अनिट् — दिशति, दिशते; उपदिशति = शास्ति; क्तप्रत्यये दिष्टः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 6U root meaning to point out, direct, teach, or assign (दिशति / दिशते — diśati / diśate; future देक्ष्यति). Immortalized in Bhagavad Gītā 4.34 ('The wise seers of Truth will instruct [upadekṣyanti] you in knowledge'), giving उपदेशः (spiritual teaching), आदेशः (command/grammatical substitution), देशः (region/country), and दिक् (direction).",
    "words": [
      [
        "उपदेशः",
        "spiritual instruction / counsel from a Guru (Gītā 4.34)"
      ],
      [
        "आदेशः",
        "command / decree / grammatical substitution in Pāṇini"
      ],
      [
        "देशः / प्रदेशः",
        "country / region / place (Gītā 17.20)"
      ],
      [
        "दिक् / दिशा",
        "cardinal direction / quarter of space"
      ],
      [
        "उद्देशः / निर्देशः",
        "purpose / objective / clear guideline"
      ],
      [
        "दिष्ट्या",
        "by good fortune! / thankfully! (Avyaya from दिष्टम् 'destiny')"
      ]
    ]
  },
  {
    "dhatu": "दिह",
    "lat": "देग्धि / दिग्धे",
    "gana": 2,
    "pada": "U",
    "quote": "\"रुधिरप्रदिग्धान्\" (श्रीमद्भगवद्गीता २.५) (पाणिनीयसूत्रे 'दादेर्धातोर्घः' ८.२.३२ + 'एकाचो बशो भष्...' ८.२.३७ — देग्धि, दिग्धः, दिहन्ति / दिग्धे; देहः = शरीरम्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 2U root meaning to smear, anoint, plaster, or accumulate (देग्धि / दिग्धे; kta दिग्धः — 'smeared', as in Bhagavad Gītā 2.5 `रुधिरप्रदिग्धान्` 'stained with blood'). Traditional Vedānta derives देहः (the physical body — 'that which grows/accumulates nourishment') directly from दिह!",
    "words": [
      [
        "देहः / देही",
        "physical body / the embodied soul (Gītā 2.13, 2.22)"
      ],
      [
        "दिग्धः / संदिग्धः",
        "smeared / poisoned arrow / doubtful or ambiguous"
      ],
      [
        "सन्देहः",
        "doubt / uncertainty (सम् + दिह + घञ्)"
      ],
      [
        "देहली",
        "threshold / doorstep (e.g. देहलीदीपन्यायः)"
      ]
    ]
  },
  {
    "dhatu": "दीङ्",
    "lat": "दीयते",
    "gana": 4,
    "pada": "A",
    "quote": "\"दीयते क्षीयते दुःखम्\" (माधवीयधातुवृत्तौ — \"दीङ् क्षये दिवादिः आत्मनेपदी अनिट् — दीयते; दीनः = दुःखितः कृपणो वा; क्तप्रत्यये दीनादेशः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 4A root meaning to waste away, perish, or become wretched (दीयते — dīyate, distinct from passive दीयते 'is given' of डुदाञ्!). Its kta-participle is दीनः (humble, distressed, pitiable), yielding दीनबन्धुः (Friend of the humble/distressed — epithet of the Lord) and दैन्यम् (humility/distress).",
    "words": [
      [
        "दीनः / दीनबन्धुः",
        "humble / distressed / Friend of the helpless (epithet of Lord Kṛṣṇa)"
      ],
      [
        "दैन्यम्",
        "humility / meekness / wretchedness"
      ],
      [
        "उपादीनः",
        "wasted / afflicted"
      ]
    ]
  },
  {
    "dhatu": "दीक्ष",
    "lat": "दीक्षते",
    "gana": 1,
    "pada": "A",
    "quote": "\"यज्ञाय दीक्षते यजमानः\" (श्रुति-स्मृतिपरम्परायाम्) तथा च श्रीमद्भागवते — \"दीक्षितः\" (माधवीयधातुवृत्तौ — \"दीक्ष मौण्ड्येज्योपनयननियमव्रतादेशेषु भ्वादिः आत्मनेपदी सेट् — दीक्षते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to consecrate oneself for a Vedic sacrifice, undertake a sacred vow, or receive spiritual initiation (दीक्षते — dīkṣate, Gaṇa 1A seṭ), this root yields दीक्षा (sacred initiation by a Guru — traditionally glossed as imparting divine knowledge `दा` and destroying past sins `क्षि`) and दीक्षितः (initiated/consecrated).",
    "words": [
      [
        "दीक्षा",
        "spiritual initiation / consecration for a Vedic sacrifice"
      ],
      [
        "दीक्षितः",
        "initiated / consecrated / dedicated to a vow"
      ],
      [
        "दीक्षान्तसमारोहः",
        "convocation ceremony at the completion of Vedic study"
      ]
    ]
  },
  {
    "dhatu": "दीधीङ्",
    "lat": "दीधीते",
    "gana": 2,
    "pada": "A",
    "quote": "\"दीधीते दीप्यते\" (पाणिनीयसूत्रे 'न धातुलोप आर्धधातुके' १.१.४ + 'दीधीवेवीटाम्' १.१.६ — \"अदादिः छान्दसः आत्मनेपदी, गुणे प्रतिषिद्धे दीधीते; दीधितिः = किरणः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "A famous Vedic Gaṇa 2A root cited directly in Pāṇini's opening chapter (`दीधीवेवीटाम्` 1.1.6 — blocking guṇa/vṛddhi: दीधीते, 'shines, gleams, meditates'). Gives दीधितिः (ray of light / radiance, also title of Raghunātha Śiromaṇi's celebrated Navya-Nyāya commentary Tattvacintāmaṇi-Dīdhiti).",
    "words": [
      [
        "दीधितिः",
        "ray of light / splendor / title of the famed Navya-Nyāya work Dīdhiti"
      ],
      [
        "दीधितिमान्",
        "the Sun ('possessed of radiant beams')"
      ]
    ]
  },
  {
    "dhatu": "दीपी",
    "lat": "दीप्यते",
    "gana": 4,
    "pada": "A",
    "quote": "\"यथा दीपो निवातस्थो नेङ्गते सोपमा स्मृता।\" (श्रीमद्भगवद्गीता ६.१९) तथा च गीतायाम् ११.२९ — \"यथा प्रदीप्तं ज्वलनं पतङ्गाः\" (माधवीयधातुवृत्तौ — \"दीपी दीप्तौ दिवादिः आत्मनेपदी सेट् — दीप्यते; णिचि दीपयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to shine, blaze, glow, or illuminate (दीप्यते — dīpyate, Gaṇa 4A seṭ; causative दीपयति 'lights a lamp, kindles'), this radiant root shines in Bhagavad Gītā 6.19 ('Like an unflickering lamp [dīpaḥ] in a windless place') and gives दीपावली (Dīpāvalī — Festival of Lights) and प्रदीपः (illuminating lamp/commentary).",
    "words": [
      [
        "दीपः / प्रदीपः",
        "lamp / light / illuminating treatise (Gītā 6.19)"
      ],
      [
        "दीप्तिः",
        "radiance / brilliance / splendor"
      ],
      [
        "प्रदीप्तः / सन्दीप्तः",
        "blazing brightly / fully kindled (Gītā 11.29)"
      ],
      [
        "दीपावली",
        "Festival of Lights ('row of lamps')"
      ],
      [
        "उद्दीपनम्",
        "kindling / arousing emotion (in Rasa theory & Āyurveda Agni-dīpana)"
      ]
    ]
  },
  {
    "dhatu": "दु",
    "lat": "दवति",
    "gana": 1,
    "pada": "P",
    "quote": "\"दवति गच्छति\" (माधवीयधातुवृत्तौ — \"दु गतौ भ्वादिः परस्मैपदी अनिट् — दवति; दवः / दावाग्निः = वनवह्निः, यः शीघ्रं गच्छति तपति च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to go or move swiftly (दवति — davati), distinct from Gaṇa 5P टुदु (`दुनोति` — 'burns/afflicts'); linked with दवः / दावः (forest or spreading forest-fire, दावाग्निः) and दवीयस् ('farther', comparative of दूर).",
    "words": [
      [
        "दवः / दावाग्निः",
        "forest fire (famously in Gurvaṣṭakam: संसारदावानललीढलोक...)"
      ],
      [
        "दवीयस् / दविष्ठः",
        "farther / farthest (irregular comparative/superlative of दूर)"
      ]
    ]
  },
  {
    "dhatu": "टुदु",
    "lat": "दुनोति",
    "gana": 5,
    "pada": "P",
    "quote": "\"शोकस्तं दुनोति\" (वाल्मीकिरामायणे महाभारते च) (माधवीयधातुवृत्तौ — \"टुदु उपतापे स्वादिः परस्मैपदी अनिट् — दुनोति; क्तप्रत्यये दूनः, विदूनः = सन्तप्तः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Marked with initial टु ([ṭu]), this Gaṇa 5P aniṭ root forms दुनोति (dunoti — burns, afflicts, torments with grief or separation), frequent in the Rāmāyaṇa and Mahābhārata. Its kta-participle is दूनः (distressed/tormented) and its -अथु noun (from [ṭu]) is दवथुः (burning pain/anxiety).",
    "words": [
      [
        "दूनः / विदूनः",
        "tormented / afflicted by grief or separation"
      ],
      [
        "दवथुः",
        "burning pain / mental anguish ([ṭu] → -अथु, Pāṇini 3.3.89)"
      ],
      [
        "दोननम्",
        "afflicting / burning"
      ]
    ]
  },
  {
    "dhatu": "दुष",
    "lat": "दुष्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"अधर्माभिभवात्कृष्ण प्रदुष्यन्ति कुलस्त्रियः।\" (श्रीमद्भगवद्गीता १.४१) तथा च गीतायाम् १८.४८ — \"सहजं कर्म कौन्तेय सदोषमपि न त्यजेत्।\" (पाणिनीयसूत्रे 'पुषादिद्युताद्यृदितः' ३.१.५५ + 'दुषो वा' ६.४.९१ — णिचि दूषयति / दोषयति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A Puṣādi Gaṇa 4P aniṭ root meaning to become impure, corrupt, or spoiled (दुष्यति — duṣyati; causative दूषयति 'contaminates, blames'; kta दुष्टः). Appears in Bhagavad Gītā 1.41 (`प्रदुष्यन्ति`) and gives दोषः (fault/blemish/the three Āyurvedic doṣas: vāta, pitta, kapha) and प्रदूषणम् (pollution).",
    "words": [
      [
        "दोषः / निर्दोषः",
        "fault / flaw / Āyurvedic doṣa (Gītā 18.48) vs faultless"
      ],
      [
        "दुष्टः",
        "wicked / corrupted / spoiled"
      ],
      [
        "दूषणम् / प्रदूषणम्",
        "blaming / defiling / environmental pollution"
      ],
      [
        "अदूषितः",
        "pure / untainted"
      ]
    ]
  },
  {
    "dhatu": "दुह",
    "lat": "दोग्धि / दुग्धे",
    "gana": 2,
    "pada": "U",
    "quote": "\"गां दोग्धि पयः\" (पाणिनीयसूत्रे 'अकथितं च' १.४.५१ — द्विकर्मकाणां प्रथमो धातुः) तथा च गीतामाहात्म्ये — \"सर्वोपनिषदो गावो दोग्धा गोपालनन्दनः। पार्थो वत्सः सुधीर्भोक्ता दुग्धं गीतामृतं महत्॥\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Gītā Dhyāna · Mādhavīya Dhātuvṛtti",
    "trans": "The lead root of Pāṇini's 16 ditransitive (dvikarmaka) verbs (1.4.51 `गां दोग्धि पयः` — 'milks milk from the cow', taking two Accusatives!). Immortalized in the Gītā-dhyāna verse: 'All the Upaniṣads are the cows, Lord Kṛṣṇa is the Milker (dogdhā), Arjuna is the calf, and the nectar of the Gītā is the milk (dugdham)!'",
    "words": [
      [
        "दुग्धम्",
        "milk (Gītā-dhyāna; kta of दुह)"
      ],
      [
        "दोग्धा",
        "milker / one who draws forth essence (tṛc)"
      ],
      [
        "दोहनम्",
        "milking / extracting essence"
      ],
      [
        "कामधुक् / कामधेनुः",
        "wish-fulfilling cow of heaven (Gītā 3.10: एष वोऽस्त्विष्टकामधुक्)"
      ],
      [
        "दुहिता",
        "daughter (traditionally linked to tending/milking or 'placed afar')"
      ]
    ]
  },
  {
    "dhatu": "दृङ्",
    "lat": "द्रियते",
    "gana": 6,
    "pada": "A",
    "quote": "\"आद्रियते गुरुवचनम्\" (वाल्मीकिरामायणे महाभारते च — \"आदरः / सादरम्\") (पाणिनीयसूत्रे 'रिङ् शयग्लिङ्क्षु' ७.४.२८ — द्रियते; तुदादिः आत्मनेपदी अनिट्, नित्यमाङ्पूर्वः — आद्रियते, आदृतः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Pāṇini Aṣṭādhyāyī",
    "trans": "Always used with the prefix आङ् (`आद्रियते` — ādriyate, 'respects, honors, esteems, pays careful attention'), undergoing रिङ् substitution before śa by Pāṇini 7.4.28. Gives the everyday words आदरः (respect), सादरम् (respectfully), अनादरः (disrespect), and आदृतः (honored).",
    "words": [
      [
        "आदरः / सादरम्",
        "respect / reverence / respectfully"
      ],
      [
        "अनादरः",
        "disrespect / disregard"
      ],
      [
        "आदृतः / समादृतः",
        "honored / revered / esteemed"
      ],
      [
        "आदरणीयः",
        "venerable / worthy of respect"
      ]
    ]
  },
  {
    "dhatu": "दृप",
    "lat": "दृप्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"दम्भो दर्पोऽभिमानश्च क्रोधः पारुष्यमेव च।\" (श्रीमद्भगवद्गीता १६.४) (पाणिनीयसूत्रे 'रधादिभ्यश्च' ७.२.४५ वेट् — दर्पिता / दर्प्ता / द्रप्ता; दिवादिः — दृप्यति; क्तप्रत्यये दृप्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A Radhādi Gaṇa 4P Veṭ root meaning to be proud, arrogant, or intoxicated with ego (दृप्यति — dṛpyati; kta दृप्तः). Appears in Bhagavad Gītā 16.4 listing arrogance (darpaḥ) among the demoniac traits, and gives दर्पणः (mirror — 'that which awakens pride/self-viewing').",
    "words": [
      [
        "दर्पः",
        "arrogance / haughty pride (Gītā 16.4, 16.18)"
      ],
      [
        "दृप्तः / दर्पितः",
        "arrogant / proud / puffed up"
      ],
      [
        "दर्पणः",
        "mirror (e.g. Sāhitya-darpaṇa — 'Mirror of Literature')"
      ],
      [
        "कन्दर्पः",
        "Kāmadeva (Gītā 10.28: प्रजनश्चास्मि कन्दर्पः)"
      ]
    ]
  },
  {
    "dhatu": "दृशिर्",
    "lat": "पश्यति",
    "gana": 1,
    "pada": "P",
    "quote": "\"समं सर्वेषु भूतेषु तिष्ठन्तं परमेश्वरम्। विनश्यत्स्वविनश्यन्तं यः पश्यति स पश्यति॥\" (श्रीमद्भगवद्गीता १३.२७) (पाणिनीयसूत्रे 'पाघ्राध्मा... दृशि...' ७.३.७८ शिति पश्यादेशः — पश्यति; लृटि द्रक्ष्यति; क्तप्रत्यये दृष्टः; तुमुन् द्रष्टुम्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the supreme verbs of Sanskrit philosophy: by Pāṇini 7.3.78, दृशिर् substitutes पश्य in the present system (पश्यति — 'sees, beholds'), while reverting to दृश् in Future (द्रक्ष्यति), infinitive (द्रष्टुम्), and kta (दृष्टः). Immortalized in Bhagavad Gītā 13.27 ('He who sees [paśyati] the imperishable Supreme Lord equally in all perishable beings truly sees!').",
    "words": [
      [
        "दर्शनम्",
        "direct vision / sacred audience of a deity / philosophical school (Ṣaḍ-darśana)"
      ],
      [
        "दृष्टिः",
        "sight / gaze / worldview / perspective (Gītā 16.9)"
      ],
      [
        "द्रष्टा",
        "the Seer / Witness-Consciousness (Yoga Sūtra 1.3: तदा द्रष्टुः स्वरूपेऽवस्थानम्)"
      ],
      [
        "दृष्टान्तः",
        "illustrative example / analogy in Nyāya"
      ],
      [
        "अदृष्टम्",
        "unseen karmic merit/demerit / destiny"
      ],
      [
        "तत्त्वदर्शी",
        "realized seer of ultimate Truth (Gītā 2.16, 4.34)"
      ]
    ]
  },
  {
    "dhatu": "दृहि",
    "lat": "दृहति / दृंहति",
    "gana": 1,
    "pada": "P",
    "quote": "\"दृढव्रताः\" (श्रीमद्भगवद्गीता ७.२८, ९.१४) (माधवीयधातुवृत्तौ — \"दृहि वृद्धौ भ्वादिः; इदित्त्वान्नुमागमः — दृंहति; दृढः = स्थूलः स्थिरः, 'दृहः क्ते' ७.२.२० निपातनात्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "Taking the nasal augment num because of its i-marker (idit), dṛh[i] forms दृंहति (dṛṁhati — grows strong, becomes firm, establishes). By Pāṇini 7.2.20 (`दृढः स्थूलबलयोः`), it gives the iconic adjective दृढः (firm, resolute, steadfast — Bhagavad Gītā 7.28 & 9.14 `दृढव्रताः`, 'of firm vow').",
    "words": [
      [
        "दृढः / दृढता",
        "firm / steadfast / resolute / firmness (Gītā 7.28, 15.3)"
      ],
      [
        "दृढव्रतः",
        "one of unwavering spiritual vow (Gītā 7.28, 9.14)"
      ],
      [
        "दार्ढ्यम्",
        "steadiness / strength / solidity"
      ],
      [
        "उपदृंहणम् / उपबृंहणम्",
        "reinforcing / elaborating (Itihāsa-Purāṇa amplifying the Veda)"
      ]
    ]
  },
  {
    "dhatu": "दॄ",
    "lat": "दृणाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"स घोषो धार्तराष्ट्राणां हृदयानि व्यदारयत्।\" (श्रीमद्भगवद्गीता १.१९) (पाणिनीयसूत्रे 'प्वादीनां ह्रस्वः' ७.३.८० — दृणाति; णिचि दारयति, विदारयति; क्तप्रत्यये दीर्णः, विदीर्णः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Pāṇini Aṣṭādhyāyī",
    "trans": "In Gaṇa 9P (shortened by Pāṇini 7.3.80 → दृणाति, 'tears open, splits, rends'), its causative विदारयति is immortalized in Bhagavad Gītā 1.19 ('That thunderous conch-blast rent [vyadārayat] the hearts of Dhṛtarāṣṭra's sons') and in Lord Narasiṁha's pastime tearing open Hiraṇyakaśipu (Śrīmad Bhāgavatam 7.8).",
    "words": [
      [
        "विदारणम्",
        "tearing apart / cleaving / splitting"
      ],
      [
        "दीर्णः / विदीर्णः",
        "torn / split open / cleft"
      ],
      [
        "दरी",
        "mountain cave / cleft / valley"
      ],
      [
        "दारुणः",
        "terrible / heart-rending / severe"
      ]
    ]
  },
  {
    "dhatu": "देङ्",
    "lat": "दयते",
    "gana": 1,
    "pada": "A",
    "quote": "\"दयते रक्षति\" (माधवीयधातुवृत्तौ — \"देङ् रक्षणे भ्वादिः आत्मनेपदी अनिट्; 'घुमास्थागापा...' ६.४.६६ इति ईत्वम्; लिटि दिग्ये ७.४.९\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1A root meaning to protect or guard (दयते — dayate), famous in Pāṇinian grammar for its unusual Liṭ perfect form दिग्ये (Pāṇini 7.4.9 `दयतेर्दिगि लिटि`, keeping it distinct from दय 'to pity', which takes periphrastic दयाञ्चक्रे).",
    "words": [
      [
        "दातः / अवदातः",
        "protected / purified / radiant white"
      ],
      [
        "देयम्",
        "to be protected (also 'to be given' from डुदाञ्)"
      ]
    ]
  },
  {
    "dhatu": "दो",
    "lat": "द्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"द्यति खण्डयति\" (पाणिनीयसूत्रे 'ओतः श्यनि' ७.३.७१ इति ओकारलोपे द्यति; 'दो दद् घोः' ७.४.४६ इति क्तप्रत्यये दितः, अवदितः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "One of the four ओ-ending Gaṇa 4 roots (alongside शो, सो, छो) that drop final ओ before śyan by Pāṇini 7.3.71 to form द्यति (dyati — cuts off, divides, mows). Its kta-participle is दितः (cut/divided), yielding अदितिः ('the Indivisible / Boundless Mother of the Devas') and दितिः (Mother of the Daityas).",
    "words": [
      [
        "अदितिः",
        "Mother of the Ādityas / boundless Cosmic Infinity ('uncut, undivided')"
      ],
      [
        "दितिः",
        "Mother of the Daityas ('division/limitation')"
      ],
      [
        "अवदानम् / अवदितः",
        "cutting off / noble exploit / divided"
      ]
    ]
  },
  {
    "dhatu": "द्युत",
    "lat": "द्योतते",
    "gana": 1,
    "pada": "A",
    "quote": "\"तेजोवृषो द्युतिधरः सर्वशस्त्रभृतां वरः।\" (श्रीविष्णुसहस्रनाम) तथा च केनोपनिषदि ४.४ — \"यदेतद्विद्युतो व्यद्युतदा\" (पाणिनीयसूत्रे 'पुषादिद्युताद्यृदितः' ३.१.५५ — द्युतादिगणस्यादिधातुः; द्योतते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrī Viṣṇu Sahasranāma · Kena Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "The eponymous lead root of the dyutādi subgroup (Gaṇa 1A, taking aṅ aorist in Parasmaipada by Pāṇini 3.1.55: `अद्युतत्`). Meaning to shine, flash, or gleam (द्योतते — dyotate), it illuminates Kena Upaniṣad 4.4 (comparing the flash of Brahman-realization to lightning `विद्युत्`) and yields द्युतिः (radiance) and द्योतकः (revealing/signifying).",
    "words": [
      [
        "द्युतिः",
        "radiance / splendor / luster (Viṣṇu Sahasranāma: द्युतिधरः)"
      ],
      [
        "विद्युत्",
        "lightning / electricity (Kena Upaniṣad 4.4)"
      ],
      [
        "द्योतनम् / द्योतकः",
        "illuminating / revealing / suggestive indicator (in Vyākaraṇa: upasargas are dyotaka)"
      ],
      [
        "द्युतादिः",
        "the Bhvādi subgroup headed by द्युत"
      ]
    ]
  },
  {
    "dhatu": "द्रा",
    "lat": "द्राति",
    "gana": 2,
    "pada": "P",
    "quote": "\"निद्रयापहृतचेतसः\" (श्रीमद्भगवद्गीता १४.८ — \"प्रमादालस्यनिद्राभिः\") (माधवीयधातुवृत्तौ — \"द्रा कुत्सायां गतौ अदादिः परस्मैपदी अनिट् — द्राति; निपूर्वः निद्राति = स्वपिति; निद्रा = स्वापः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 2P root meaning to run away, flee, or sink into dullness (द्राति — drāti); prefixed with नि (`निद्राति` — nidrāti), it becomes one of the most familiar words in Sanskrit: निद्रा (sleep — Gītā 14.8, and Yoga-nidrā of Lord Viṣṇu) and तन्द्रा (drowsiness/sloth).",
    "words": [
      [
        "निद्रा",
        "sleep / slumber (Gītā 14.8; योगनिद्रा)"
      ],
      [
        "तन्द्रा",
        "drowsiness / lethargy / lassitude"
      ],
      [
        "निद्रालुः / अनिद्रः",
        "sleepy vs sleepless / ever-vigilant"
      ],
      [
        "द्राणः",
        "fled / run away / slept"
      ]
    ]
  },
  {
    "dhatu": "द्रु",
    "lat": "द्रवति",
    "gana": 1,
    "pada": "P",
    "quote": "\"यथा नदीनां बहवोऽम्बुवेगाः समुद्रमेवाभिमुखा द्रवन्ति।\" (श्रीमद्भगवद्गीता ११.२८) (माधवीयधातुवृत्तौ — \"द्रु गतौ भ्वादिः परस्मैपदी अनिट् — द्रवति; लुङि 'णिश्रिद्रुस्रुभ्यः कर्तरि चङ्' ३.१.४८ — अदुद्रुवत्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1P root meaning to run swiftly, flow, or melt (द्रवति — dravati; takes the special reduplicated aorist अदुद्रुवत् by Pāṇini 3.1.48). Shines in Bhagavad Gītā 11.28: 'As the many rushing currents of rivers flow (dravanti) headlong toward the ocean alone...'",
    "words": [
      [
        "द्रवः / द्रवम्",
        "liquid / fluid / flowing / melting (e.g. अमृतद्रवसंयुतम्, Bhāgavatam 1.1.3)"
      ],
      [
        "द्रुतः / द्रुतम्",
        "swift / rapid / melted (e.g. द्रुतविलम्बित meter)"
      ],
      [
        "द्रव्यम्",
        "substance / wealth / material offering (Gītā 4.28: द्रव्ययज्ञाः)"
      ],
      [
        "उपद्रवः",
        "calamity / disturbance / affliction"
      ],
      [
        "विद्रुतः / अभिद्रुतः",
        "melted / fled swiftly"
      ]
    ]
  },
  {
    "dhatu": "द्रुह",
    "lat": "द्रुह्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"अद्रोहो नातिमानिता\" (श्रीमद्भगवद्गीता १६.३) तथा च गीतायाम् १.३८ — \"मित्रद्रोहे च पातकम्\" (पाणिनीयसूत्रे 'क्रुधद्रुहेर्ष्यासूयार्थानाम्' १.४.३७ चतुर्थी; 'रधादिभ्यश्च' ७.२.४५ वेट् — द्रोहिता/द्रोग्धा/द्रोढा; 'वा द्रुहमुह...' ८.२.३३)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A Radhādi Gaṇa 4P Veṭ root meaning to bear malice, betray, or seek to harm (द्रुह्यति — druhyati; governs Dative of the target by Pāṇini 1.4.37, switching to Accusative with a prefix by 1.4.38). In Bhagavad Gītā 16.3, non-malice (adrohaḥ) is hailed as a divine virtue.",
    "words": [
      [
        "द्रोहः / मित्रद्रोहः",
        "treachery / malice / betrayal of a friend (Gītā 1.38)"
      ],
      [
        "अद्रोहः",
        "absence of malice / goodwill toward all (Gītā 16.3)"
      ],
      [
        "द्रोही / राजद्रोहः",
        "traitor / malicious person / treason"
      ],
      [
        "द्रुग्धः / द्रूढः",
        "injured / betrayed (kta of द्रुह = द्रुग्धः / द्रूढः)"
      ]
    ]
  },
  {
    "dhatu": "द्विष",
    "lat": "द्वेष्टि / द्विष्टे",
    "gana": 2,
    "pada": "U",
    "quote": "\"अद्वेष्टा सर्वभूतानां मैत्रः करुण एव च।\" (श्रीमद्भगवद्गीता १२.१३) तथा च गीतायाम् ३.३४ — \"इन्द्रियस्येन्द्रियस्यार्थे रागद्वेषौ व्यवस्थितौ।\" (माधवीयधातुवृत्तौ — \"द्विष अप्रीतौ अदादिः उभयपदी अनिट् — द्वेष्टि, द्विष्टः, द्विषन्ति / द्विष्टे\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 2 (Adādi, Ubhayapada) root meaning to hate, dislike, or feel aversion (द्वेष्टि P / द्विष्टे A — dveṣṭi / dviṣṭe). Central to the psychology of the Bhagavad Gītā: Gītā 3.34 warns of attachment and aversion (rāga-dveṣau) seated in every sense, while Gītā 12.13 opens the description of a true bhakta with अद्वेष्टा ('free from hatred toward any being').",
    "words": [
      [
        "द्वेषः / विद्वेषः",
        "hatred / aversion / hostility (Gītā 3.34)"
      ],
      [
        "अद्वेष्टा",
        "free from hatred toward all living beings (Gītā 12.13)"
      ],
      [
        "द्विट् / द्विषन्",
        "enemy / foe / hater"
      ],
      [
        "द्वेष्टा",
        "one who bears ill-will (tṛc)"
      ]
    ]
  },
  {
    "dhatu": "धक्क",
    "lat": "धक्कयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"धक्कयति नाशयति\" (माधवीयधातुवृत्तौ — \"धक्क नाशने चुरादिः परस्मैपदी सेट् — धक्कयति; नाशनमदर्शनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 10 (Curādi) root meaning to destroy, annihilate, or push violently down (धक्कयति — dhakkayati), preserved in Pāṇini's Curādi-gaṇa and the semantic kin of Hindi 'dhakkā' (shove/shock).",
    "words": [
      [
        "धक्कनम्",
        "destroying / annihilating"
      ],
      [
        "धक्कितः",
        "destroyed / struck down"
      ]
    ]
  },
  {
    "dhatu": "धन",
    "lat": "दधन्ति",
    "gana": 3,
    "pada": "P",
    "quote": "\"दधन्ति धान्ये\" (माधवीयधातुवृत्तौ — \"धन धान्ये जुहोत्यादिः परस्मैपदी — दधन्ति; धन्यते उत्पाद्यते इति धनं धान्यं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A rare Gaṇa 3 (Juhotyādi) root meaning to bear grain, yield wealth, or sound (दधन्ति — dadhanti), traditionally linked to धनम् (wealth/treasure), धान्यम् (grain/harvest), धन्यः (blessed/fortunate), and धनुः (bow).",
    "words": [
      [
        "धनम्",
        "wealth / treasure / spiritual richness (e.g. दैवी सम्पत्, तपोधनः)"
      ],
      [
        "धान्यम्",
        "grain / paddy / harvest"
      ],
      [
        "धन्यः",
        "blessed / fortunate / praiseworthy"
      ],
      [
        "धनञ्जयः",
        "Arjuna ('Conqueror of Wealth' — Gītā 2.48, 7.7)"
      ]
    ]
  },
  {
    "dhatu": "धन्व",
    "lat": "धन्वति",
    "gana": 1,
    "pada": "P",
    "quote": "\"धन्वति गच्छति\" (माधवीयधातुवृत्तौ — \"धवि धन्व गतौ भ्वादिः परस्मैपदी सेट् — धन्वति; धन्वा = मरुदेशः, धन्वन्तरिः = आयुर्वेदप्रवर्तकः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to run, flow swiftly, or traverse dry plains (धन्वति — dhanvati, Gaṇa 1P seṭ), this root is associated with धन्वन् (bow / arid desert tract) and भगवान् धन्वन्तरिः (Lord Dhanvantari — the divine incarnation who emerged from the Ocean of Milk bearing the nectar of Āyurveda, Śrīmad Bhāgavatam 8.8).",
    "words": [
      [
        "धन्वन्तरिः",
        "Lord Dhanvantari — divine promulgator of Āyurveda (Bhāgavatam 8.8)"
      ],
      [
        "धन्वी / गाण्डीवधन्वा",
        "archer / Arjuna wielding the Gāṇḍīva bow"
      ],
      [
        "धन्वा (धन्वन्)",
        "arid plain / desert / bow"
      ]
    ]
  },
  {
    "dhatu": "डुधाञ्",
    "lat": "दधाति / धत्ते",
    "gana": 3,
    "pada": "U",
    "quote": "\"मय्येव मन आधत्स्व मयि बुद्धिं निवेशय।\" (श्रीमद्भगवद्गीता १२.८) तथा च गीतायाम् ७.२१ — \"तामेव विदधाम्यहम्।\" (पाणिनीयसूत्रे 'अभ्यासे चर्च' ८.४.५४ + 'दधस्तथोश्च' ८.२.३८ — दधाति, धत्तः, दधति / धत्ते; क्तप्रत्यये हितः ७.४.४२)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the most foundational roots in all of Sanskrit (Gaṇa 3U aniṭ: दधाति P / धत्ते A, 'places, holds, bestows, creates, ordains'; kta हितः by Pāṇini 7.4.42!). Powers Bhagavad Gītā 12.8 ('Fix [ādhatsva] your mind on Me alone'), Gītā 7.21 ('I make that very faith steady [vidadhāmi]'), and hundreds of vital compounds across every Śāstra.",
    "words": [
      [
        "श्रद्धा",
        "deep spiritual faith ('placing the heart in Truth' — श्रत् + धा, Gītā 17.3)"
      ],
      [
        "समाधिः",
        "deep meditative absorption / equilibrium (सम् + आ + धा, Yoga Sūtra)"
      ],
      [
        "विधिः / विधानम्",
        "sacred injunction / law / Creator Brahmā (वि + धा)"
      ],
      [
        "निधिः / सन्निधिः",
        "treasury / sacred presence (नि / सम्+नि + धा)"
      ],
      [
        "अभिधानम् / समाधानम्",
        "name / designation · resolution / answer"
      ],
      [
        "हितम् / अहितम्",
        "beneficial / welfare vs harmful (kta of धा, Pāṇini 7.4.42)"
      ],
      [
        "धाता / विधाता",
        "Creator / Sustainer of the cosmos (Gītā 9.17, 10.33)"
      ]
    ]
  },
  {
    "dhatu": "धावु",
    "lat": "धावति / धावते",
    "gana": 1,
    "pada": "U",
    "quote": "\"तद्धावतोऽन्यानत्येति तिष्ठत्।\" (ईशावास्योपनिषत् ४) तथा च कठोपनिषदि २.३.३ — \"मृत्युर्धावति पञ्चमः।\" (माधवीयधातुवृत्तौ — \"धावु गतिशुद्ध्योः भ्वादिः उभयपदी सेट् — धावति, धावते; शुद्धौ क्तप्रत्यये धौतः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Īśāvāsya Upaniṣad · Kaṭha Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "A dual-sense Gaṇa 1U root meaning BOTH 'to run swiftly' (`धावति` — Īśāvāsya Upaniṣad 4: 'Standing still, Brahman outstrips all others who run [dhāvataḥ]') AND 'to wash/rinse clean' (`धावति/धावते`, giving धौतः 'washed spotless/bright' and धवलः 'dazzling white').",
    "words": [
      [
        "धावनम्",
        "running / racing / washing clean"
      ],
      [
        "धावकः",
        "runner / messenger / washerman"
      ],
      [
        "धौतः / सुधौतः",
        "washed spotless / gleaming clean (kta in sense of शुद्धौ)"
      ],
      [
        "धवलः",
        "dazzling white / spotless / pure"
      ]
    ]
  },
  {
    "dhatu": "धि",
    "lat": "धिनोति",
    "gana": 6,
    "pada": "P",
    "quote": "\"धियं धिनोति\" (माधवीयधातुवृत्तौ — \"धि धारणे तुदादिः; धिवि प्रीणनार्थे भ्वादिः 'धिन्विकृण्व्योर च' ३.१.८० इति उ-प्रत्यये धिनोति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Closely tied to धिवि (`धिनोति` — dhinoti by Pāṇini 3.1.80, 'delights, satisfies, holds, nourishes'), this root is noted in Pāṇinian grammar for dropping its final व् before the -उ vikaraṇa (`धिन्व् + उ → धिनोति`), parallel to कृवि → कृणोति.",
    "words": [
      [
        "धिनोति",
        "delights / gratifies / nourishes (Pāṇini 3.1.80)"
      ],
      [
        "धिषणः / धिषणा",
        "Bṛhaspati / intellect / speech / Vedic bowl"
      ]
    ]
  },
  {
    "dhatu": "धीङ्",
    "lat": "धीयते",
    "gana": 4,
    "pada": "A",
    "quote": "\"धियो यो नः प्रचोदयात्\" (ऋग्वेदः ३.६२.१० — गायत्रीमन्त्रः) (माधवीयधातुवृत्तौ — \"धीङ् आधारे दिवादिः आत्मनेपदी अनिट् — धीयते; धीः = बुद्धिः प्रज्ञा; धीमान् = बुद्धिमान्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda (Gāyatrī) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 4A root meaning to hold in the mind, support, or contemplate (धीयते — dhīyate). Yields the luminous noun धीः (dhīḥ — contemplative intellect/insight, prayed for in the Gāyatrī Mantra `धियो यो नः प्रचोदयात्` and praised in Gītā 2.56 `स्थितधीः` 'sage of steady wisdom').",
    "words": [
      [
        "धीः",
        "intellect / contemplative wisdom / meditation (Gāyatrī Mantra)"
      ],
      [
        "धीमान् / सुधीः",
        "wise / intelligent person (Gītā 1.3)"
      ],
      [
        "स्थितधीः",
        "sage of steady wisdom (Gītā 2.56)"
      ],
      [
        "धीरः",
        "steadfast / heroic / wise person (Gītā 2.13, 2.15)"
      ]
    ]
  },
  {
    "dhatu": "धूञ्",
    "lat": "धूनोति / धूनुते",
    "gana": 5,
    "pada": "U",
    "quote": "\"विधूनोति पाप्मानम्\" (छान्दोग्योपनिषत् ८.१३.१ — \"अश्व इव रोमाणि विधूय पापम्\") (पाणिनीयसूत्रे 'स्वरतिसूतिसूयतिधूञूदितो वा' ७.२.४४ वेट्; स्वादिः उभयपदी — धूनोति, धूनुते; क्र्यादौ धुनाति, धुनीते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Chāndogya Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "Conjugated in Gaṇa 5U (`धूनोति/धूनुते`) and Gaṇa 9U (`धुनाति/धुनीते`, Veṭ by Pāṇini 7.2.44), धूञ् means to shake off, agitate, or fan. Immortalized in Chāndogya Upaniṣad 8.13.1 ('Shaking off [vidhūya] all evil as a horse shakes its mane') and gives अवधूतः (an enlightened renunciant who has shaken off all worldly bonds) and धूमः (smoke).",
    "words": [
      [
        "अवधूतः",
        "enlightened ascetic who has shaken off all material duality (e.g. Dattātreya)"
      ],
      [
        "विधूननम् / धूननम्",
        "shaking off / waving / dispelling"
      ],
      [
        "धूमः / धूमकेतुः",
        "smoke (Gītā 3.38) / fire or comet"
      ],
      [
        "धूली",
        "dust (shaken up by wind or feet)"
      ]
    ]
  },
  {
    "dhatu": "धूप",
    "lat": "धूपायति",
    "gana": 1,
    "pada": "P",
    "quote": "\"धूपायति देवाय\" (पाणिनीयसूत्रे 'गुपूधूपविच्छिपणपनिभ्य आयः' ३.१.२८ — आयप्रत्यये धूपायति; भ्वादिः परस्मैपदी सेट्; चुरादौ धूपयति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "By Pāṇini 3.1.28, धूप takes the special present suffix -आय to form धूपायति (dhūpāyati — heats, perfumes with incense, offers fragrant smoke in worship; Gaṇa 10P धूपयति). Yields धूपः (sacred incense offered in pūjā alongside dīpa).",
    "words": [
      [
        "धूपः",
        "fragrant incense offered in worship (dhūpa-dīpa)"
      ],
      [
        "धूपनम्",
        "fumigating / perfuming with sacred incense"
      ],
      [
        "धूपितः",
        "scented with incense"
      ]
    ]
  },
  {
    "dhatu": "धृङ्",
    "lat": "ध्रियते",
    "gana": 6,
    "pada": "A",
    "quote": "\"कथं ध्रियते प्राणः\" (महाभारते / वाल्मीकिरामायणे) (पाणिनीयसूत्रे 'रिङ् शयग्लिङ्क्षु' ७.४.२८ — ध्रियते; तुदादिः आत्मनेपदी अनिट् — 'अवस्थाने' तिष्ठति जीवति वा)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Vālmīki Rāmāyaṇa · Pāṇini Aṣṭādhyāyī",
    "trans": "Undergoing रिङ्-substitution before śa by Pāṇini 7.4.28 (`ध्रियते` — dhriyate, Gaṇa 6A aniṭ), this intransitive root means to remain alive, endure, stay firm, or be sustained — famously heard in epic laments (`अद्यापि ध्रियते प्राणः` — 'life still lingers').",
    "words": [
      [
        "ध्रियमाणः",
        "remaining alive / enduring / standing firm"
      ],
      [
        "धृतिः",
        "fortitude / steadfastness / patience (Gītā 16.3, 18.33)"
      ]
    ]
  },
  {
    "dhatu": "धृञ्",
    "lat": "धरति / धरते",
    "gana": 1,
    "pada": "U",
    "quote": "\"गामाविश्य च भूतानि धारयाम्यहमोजसा।\" (श्रीमद्भगवद्गीता १५.१३) तथा च महाभारते कर्णपर्वणि ६९.५८ — \"धारणाद्धर्ममित्याहुर्धर्मो धारयते प्रजाः।\" (माधवीयधातुवृत्तौ — \"धृञ् धारणे भ्वादिः उभयपदी अनिट् — धरति, धरते; णिचि धारयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "One of the twin pillars of Sanātana civilization (Gaṇa 1U aniṭ: धरति/धरते; causative धारयति — 'upholds, sustains, bears, wears'). Mahābhārata Karṇa Parva 69.58 defines धर्मः directly from this root: 'Because it upholds (dhāraṇāt), it is called Dharma; Dharma sustains (dhārayate) all beings!' Also yields धरा (Earth), धारणा (concentration), and धृतिः (fortitude).",
    "words": [
      [
        "धर्मः",
        "eternal cosmic order / righteousness ('that which upholds the universe')"
      ],
      [
        "धारणा",
        "focused mental concentration (6th limb of Aṣṭāṅga Yoga)"
      ],
      [
        "धरा / धरणी / धरित्री",
        "the Earth ('she who supports all beings')"
      ],
      [
        "धृतिः",
        "fortitude / steadfast resolve (Gītā 18.33–35)"
      ],
      [
        "धरः / गिरिधरः / चक्रधरः",
        "upholder / Lord Kṛṣṇa holding Govardhana / Viṣṇu holding Sudarśana"
      ],
      [
        "आधारः / निर्धारणम्",
        "foundation / support · decisive determination"
      ]
    ]
  },
  {
    "dhatu": "ञिधृषा",
    "lat": "धृष्णोति",
    "gana": 5,
    "pada": "P",
    "quote": "\"धृष्टद्युम्नः\" (श्रीमद्भगवद्गीता १.३) तथा च महाभारते — \"अधृष्यः पर्वतो यथा\" (पाणिनीयसूत्रे 'ञीतः क्तः' ३.२.१८७ — वर्तमाने धृष्टः; स्वादिः परस्मैपदी सेट् — धृष्णोति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mahābhārata · Pāṇini Aṣṭādhyāyī",
    "trans": "A ञि-marked Gaṇa 5P root (`धृष्णोति` — dhṛṣṇoti, 'dares, is bold, overpowers'); because of initial ञि (ñit), its kta-participle धृष्टः expresses a present state ('is bold/audacious', as in Pāṇḍava commander धृष्टद्युम्नः in Gītā 1.3), while अधृष्यः means 'invincible/unassailable'.",
    "words": [
      [
        "धृष्टः / धृष्टद्युम्नः",
        "bold / daring / impudent / Pāṇḍava commander Dhṛṣṭadyumna (Gītā 1.3)"
      ],
      [
        "अधृष्यः",
        "unassailable / invincible (epithet of great heroes)"
      ],
      [
        "प्रधर्षणम्",
        "assault / overpowering / defiance"
      ],
      [
        "धार्ष्ट्यम्",
        "boldness / audacity / daring"
      ]
    ]
  },
  {
    "dhatu": "धेट्",
    "lat": "धयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"स्तनं धयति बालकः\" (श्रीमद्भागवते बाललीलासु) (माधवीयधातुवृत्तौ — \"धेट् पाने भ्वादिः परस्मैपदी अनिट्; घुसंज्ञकः १.१.२० — धयति; क्तप्रत्यये धीतः; णिचि धापयति; स्तनन्धयः = शिशुः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1P ghu-root (Pāṇini 1.1.20) meaning to suckle or drink milk (धयति — dhayati; kta धीतः). Gives the tender Sanskrit words स्तनन्धयः (nursing infant — Pāṇini 3.2.29), धात्री (wet-nurse / foster-mother / Āmalakī fruit / Mother Earth), and धेनुः (milch cow).",
    "words": [
      [
        "धेनुः / कामधेनुः",
        "milch cow / wish-fulfilling celestial cow"
      ],
      [
        "धात्री",
        "foster-mother / nurse / Earth / Āmalakī fruit (Āyurveda)"
      ],
      [
        "स्तनन्धयः",
        "suckling infant (Pāṇini 3.2.29)"
      ],
      [
        "धीतः",
        "suckled / drunk"
      ]
    ]
  },
  {
    "dhatu": "धोरृ",
    "lat": "धोरति",
    "gana": 1,
    "pada": "P",
    "quote": "\"धोरति अश्वः\" (माधवीयधातुवृत्तौ — \"धोरृ गतिचातुर्ये भ्वादिः परस्मैपदी सेट् — धोरति; धोरणिः = अविच्छिन्ना धारा परम्परा वा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to trot gracefully or move with skillful swiftness (धोरति — dhorati, Gaṇa 1P seṭ), this root yields धोरणिः (unbroken flow, fluent stream of eloquence/poetry, or tradition) and धोरितम् (a horse's swift trot).",
    "words": [
      [
        "धोरणिः / धोरणी",
        "unbroken stream / fluent style of speech / continuous tradition"
      ],
      [
        "धोरितम्",
        "a horse's graceful trot"
      ]
    ]
  },
  {
    "dhatu": "ध्मा",
    "lat": "धमति",
    "gana": 1,
    "pada": "P",
    "quote": "\"पाञ्चजन्यं हृषीकेशो देवदत्तं धनञ्जयः। पौण्ड्रं दध्मौ महाशङ्खं भीमकर्मा वृकोदरः॥\" (श्रीमद्भगवद्गीता १.१५) (पाणिनीयसूत्रे 'पाघ्राध्मास्थाम्ना...' ७.३.७८ शिति धमादेशः — धमति; लिटि दध्मौ; क्तप्रत्यये ध्मातः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 7.3.78, ध्मा substitutes धम in the present system (`धमति` — 'blows a conch/bellows, kindles fire, inflates'), while returning to ध्मा in Liṭ (`दध्मौ`) and kta (`ध्मातः`). Rings out at the start of the Kurukṣetra war in Bhagavad Gītā 1.12–18 (`शङ्खं दध्मौ` — 'blew his mighty conch').",
    "words": [
      [
        "दध्मौ",
        "blew loudly (Liṭ perfect — Gītā 1.12, 1.15, 1.18)"
      ],
      [
        "धमनम् / धमनी",
        "blowing / fanning fire / pulsating artery or blood vessel (Āyurveda)"
      ],
      [
        "ध्मातः / आध्मातः",
        "inflated / blown / puffed up with pride (Gītā 16.17 context)"
      ]
    ]
  },
  {
    "dhatu": "ध्यै",
    "lat": "ध्यायति",
    "gana": 1,
    "pada": "P",
    "quote": "\"ध्यायतो विषयान्पुंसः सङ्गस्तेषूपजायते।\" (श्रीमद्भगवद्गीता २.६२) तथा च श्रीमद्भागवते १.१.१ — \"सत्यं परं धीमहि।\" तथा च बृहदारण्यकोपनिषदि २.४.५ — \"श्रोतव्यो मन्तव्यो निदिध्यासितव्यः।\" (माधवीयधातुवृत्तौ — \"ध्यै चिन्तायां भ्वादिः अनिट् — ध्यायति; क्तप्रत्यये ध्यातः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Bṛhadāraṇyaka Upaniṣad",
    "trans": "An aniṭ Gaṇa 1P root meaning to meditate deeply, contemplate, or fix one's mind upon (ध्यायति — dhyāyati). Anchors Yoga and Vedānta: Gītā 2.62 (brooding on sense objects vs meditating on the Divine), Bṛhadāraṇyaka Upaniṣad 2.4.5 (`निदिध्यासितव्यः` — deep contemplative assimilation), and Patañjali's 7th limb ध्यानम् (ancestor of Zen/Chan!).",
    "words": [
      [
        "ध्यानम्",
        "unbroken meditation (7th limb of Aṣṭāṅga Yoga; origin of Chan/Zen)"
      ],
      [
        "निदिध्यासनम्",
        "deep Vedāntic contemplation (Bṛhadāraṇyaka 2.4.5)"
      ],
      [
        "ध्येयः / ध्येयम्",
        "object of meditation / highest ideal or goal"
      ],
      [
        "ध्याता",
        "meditator / contemplative yogī (tṛc)"
      ]
    ]
  },
  {
    "dhatu": "ध्रु",
    "lat": "ध्रुवति",
    "gana": 6,
    "pada": "P",
    "quote": "\"जातस्य हि ध्रुवो मृत्युर्ध्रुवं जन्म मृतस्य च।\" (श्रीमद्भगवद्गीता २.२७) तथा च गीतायाम् १८.७८ — \"ध्रुवा नीतिर्मतिर्मम।\" (माधवीयधातुवृत्तौ — \"ध्रु गतिस्थैर्ययोः तुदादिः कुटादिः अनिट् — ध्रुवति; ध्रुवः = निश्चितः अचलः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "A kuṭādi Gaṇa 6P aniṭ root meaning to stand firm, remain fixed, or move steadily (ध्रुवति — dhruvati). Gives ध्रुवः (fixed, certain, immovable — Bhagavad Gītā 2.27 'Certain [dhruvaḥ] is death for the born', Gītā 18.78, and the Pole Star Prince Dhruva in Śrīmad Bhāgavatam Canto 4).",
    "words": [
      [
        "ध्रुवः / ध्रुवम्",
        "fixed / certain / immovable / the Pole Star & Prince Dhruva (Gītā 2.27, 18.78)"
      ],
      [
        "ध्रुवपदम्",
        "eternal fixed abode / musical refrain (Dhrupad)"
      ],
      [
        "अध्रुवम्",
        "uncertain / impermanent / transient"
      ]
    ]
  },
  {
    "dhatu": "ध्वन",
    "lat": "ध्वनति",
    "gana": 1,
    "pada": "P",
    "quote": "\"काव्यस्यात्मा ध्वनिः\" (आनन्दवर्धनस्य ध्वन्यालोकः १.१) (माधवीयधातुवृत्तौ — \"ध्वन शब्दे भ्वादिः घटादिः परस्मैपदी सेट् — ध्वनति; णिचि ध्वनयति; ध्वनिः = शब्दः व्यङ्ग्यार्थश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Dhvanyāloka · Mādhavīya Dhātuvṛtti",
    "trans": "A ghaṭādi Gaṇa 1P seṭ root (short causative: ध्वनयति, 'sounds, echoes, resonates, suggests subtly'). Yields ध्वनिः (sound, echo — and in Ānandavardhana's landmark treatise Dhvanyāloka 1.1, 'suggested poetic resonance [dhvaniḥ] is the very soul of poetry!').",
    "words": [
      [
        "ध्वनिः",
        "sound / resonance / subtle poetic suggestion (Ānandavardhana's Dhvanyāloka)"
      ],
      [
        "प्रतिध्वनिः",
        "echo / reverberation"
      ],
      [
        "ध्वनितम्",
        "sounded / subtly implied or suggested"
      ]
    ]
  },
  {
    "dhatu": "ध्वन्सु",
    "lat": "ध्वंसते",
    "gana": 1,
    "pada": "A",
    "quote": "\"विध्वंसयति पापानि\" (महाभारते / न्यायशास्त्रे — \"प्रध्वंसाभावः\") (पाणिनीयसूत्रे 'अनिदितां हल उपधायाः क्ङिति' ६.४.२४ — क्तप्रत्यये ध्वस्तः; भ्वादिः आत्मनेपदी सेट् — ध्वंसते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Nyāya-Vaiśeṣika · Pāṇini Aṣṭādhyāyī",
    "trans": "Meaning to fall to pieces, collapse, or be shattered/destroyed (ध्वंसते — dhvaṁsate, Gaṇa 1A seṭ; drops nasal in kta by Pāṇini 6.4.24 → ध्वस्तः). Yields ध्वंसः / विध्वंसः (destruction/ruin), प्रध्वंसाभावः (posterior non-existence after destruction in Nyāya-Vaiśeṣika), and ध्वस्तः (shattered/ruined).",
    "words": [
      [
        "ध्वंसः / विध्वंसः",
        "destruction / collapse / demolition"
      ],
      [
        "ध्वस्तः / विध्वस्तः",
        "shattered / collapsed / destroyed (Pāṇini 6.4.24)"
      ],
      [
        "प्रध्वंसाभावः",
        "post-destruction non-existence (one of the 4 abhāvas in Nyāya)"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "दश": "दंश",
    "दस": "दसु",
    "दा": "डुदाञ्",
    "दीप": "दीपी",
    "दृश": "दृशिर्",
    "दृंह": "दृहि",
    "धा": "डुधाञ्",
    "धाव": "धावु",
    "धू": "धूञ्",
    "धृष": "ञिधृषा",
    "धोर": "धोरृ",
    "ध्वंसु": "ध्वन्सु",
    "ध्वंस": "ध्वन्सु",
}

NO_PREFIX_STRIP = {"डुल", "टुबि"}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_17_da_dha.py")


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


def find_match(entry: dict, dhatus: list[dict]) -> dict | None:
    dh = entry["dhatu"]
    dh_alias = ALIAS_MAP.get(dh, dh)
    lat_tokens = [x.strip() for x in re.split(r"[/,]", entry["lat"]) if x.strip()]
    si = strip_it(dh)
    nr = norm_root_loose(dh)

    def lat_ok(d: dict) -> bool:
        lat_s = d.get("lat_3sg") or ""
        return any(lt in lat_s for lt in lat_tokens)

    # Tier 1: Exact dhatu + exact gana + matching lat
    for d in dhatus:
        if d.get("dhatu") in (dh, dh_alias) and d.get("gana") == entry["gana"] and lat_ok(d):
            return d

    # Tier 2: Exact dhatu + matching lat
    for d in dhatus:
        if d.get("dhatu") in (dh, dh_alias) and lat_ok(d):
            return d

    # Tier 3: it-stripped root + exact gana + matching lat
    for d in dhatus:
        if strip_it(d.get("dhatu", "")) == si and d.get("gana") == entry["gana"] and lat_ok(d):
            return d

    # Tier 4: it-stripped root + matching lat
    for d in dhatus:
        if strip_it(d.get("dhatu", "")) == si and lat_ok(d):
            return d

    # Tier 5: Exact dhatu + exact gana
    for d in dhatus:
        if d.get("dhatu") in (dh, dh_alias) and d.get("gana") == entry["gana"]:
            return d

    # Tier 6: it-stripped root + exact gana
    for d in dhatus:
        if strip_it(d.get("dhatu", "")) == si and d.get("gana") == entry["gana"]:
            return d

    # Tier 7: Loose normalized root + exact gana + matching lat (e.g. दंश/दश, ध्वंसु/ध्वन्सु)
    for d in dhatus:
        if norm_root_loose(d.get("dhatu", "")) == nr and d.get("gana") == entry["gana"] and lat_ok(d):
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

    for e in ENTRIES:
        target = find_match(e, dhatus)
        if not target:
            unmatched.append((e["dhatu"], e["gana"], e["lat"]))
            continue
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
    (bdir / "batch_17_da_dha.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v17";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 17 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 17: enrich da -> dhvansu (56 core Dhatus with Dhatuvrtti, Sastra quotes & 205 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
