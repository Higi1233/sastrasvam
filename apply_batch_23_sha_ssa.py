#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 23 Alphabetical Enrichment (श → ष · Completing श–ष)
======================================================================
Enriches 52 core Pāṇinian dhātus covering the entire श–ष section
(शकॢ → ञिष्वप, including all flagship श roots like शकॢ, शदॢ, शमु, शासु,
शिक्ष, शिषॢ, शीङ्, शुच, शुध, शुभ, शुष, शॄ, शो, श्रमु, श्रिञ्, श्रु, श्लिष,
श्वस, टुओश्वि AND all major Pāṇinian षोपदेश roots: षञ्ज, षदॢ, षनु, षह, षिच,
षिधु 1P & 4P, षिञ्, षिवु, षुञ्, षूङ् 2A & 4A, षू 6P, षूद, ष्ठिवु, ष्ठा,
ष्णिह, ष्मिङ्, ष्वञ्ज, ञिष्वप) with Mādhavīya Dhātuvṛtti, Pāṇini Aṣṭādhyāyī,
Bhagavad Gītā, Śrīmad Bhāgavatam, Vālmīki Rāmāyaṇa, Mahābhārata, Upaniṣads,
Yoga Sūtra, Ṛgveda, and Āyurveda citations plus 172 derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Preserves palatal श DISTINCT from ष/स (keeps शदॢ != षदॢ, शमु != समु) while
  safely normalizing षोपदेश variants (ष्ठा/स्था, ष्णिह/स्निह, ष्मिङ्/स्मि,
  ष्वञ्ज/स्वञ्ज, ञिष्वप/स्वप, ष→स) with used-ID collision guard.
- Archives batch to batches/batch_23_sha_ssa.json.
- Bumps sw.js cache to sastrasvam-v23.

Usage (inside C:\sastrasvam):
  py .\apply_batch_23_sha_ssa.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "शकॢ",
    "lat": "शक्नोति",
    "gana": 5,
    "pada": "P",
    "quote": "\"अथ चित्तं समाधातुं न शक्नोषि मयि स्थिरम्।\" (श्रीमद्भगवद्गीता १२.९) (माधवीयधातुवृत्तौ — \"शकॢ शक्तौ स्वादिः परस्मैपदी अनिट् — शक्नोति, शक्नुतः, शक्नुवन्ति; क्तप्रत्यये शक्तः, लृटि शक्ष्यति; दिवादौ मर्षणे शक्यति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "The universal aniṭ Gaṇa 5P verb of capability and power (`शक्नोति` — śaknoti, 'is able, has strength to'; future `शक्ष्यति`, kta `शक्तः`). Spoken gently by Lord Kṛṣṇa in Bhagavad Gītā 12.9 ('If you are unable [na śaknoṣi] to fix your mind steadily on Me, seek Me through Abhyāsa-yoga'), giving शक्तिः (divine energy / Goddess Śakti), शक्यम् (possible), and शक्रः (Lord Indra).",
    "words": [
      [
        "शक्तिः / पराशक्तिः",
        "power / divine energy / Goddess Śakti / potency of words"
      ],
      [
        "शक्तः / अशक्तः / सशक्तः",
        "capable / strong vs unable vs empowered"
      ],
      [
        "शक्यम् / अशक्यम्",
        "possible / feasible vs impossible (Gītā 11.48)"
      ],
      [
        "शक्रः",
        "Lord Indra ('the Mighty One')"
      ]
    ]
  },
  {
    "dhatu": "शकि",
    "lat": "शङ्कते",
    "gana": 1,
    "pada": "A",
    "quote": "\"न शङ्केत धर्ममार्गे\" (माधवीयधातुवृत्तौ — \"शकि शङ्कायां भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — शङ्कते; शङ्का = सन्देहः भयञ्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), śak[i] forms `शङ्कते` (śaṅkate — doubts, suspects, hesitates, apprehends). Yields शङ्का (doubt/apprehension), आशङ्का (foreboding/fear), निःशङ्कः (fearless/free from doubt), and शङ्कितः (suspicious/hesitant).",
    "words": [
      [
        "शङ्का / आशङ्का",
        "doubt / suspicion / anxious apprehension"
      ],
      [
        "निःशङ्कः / निःशङ्कम्",
        "free from doubt / fearless / unhesitatingly"
      ],
      [
        "शङ्कितः / सशङ्कः",
        "apprehensive / doubtful / hesitant"
      ]
    ]
  },
  {
    "dhatu": "शठ",
    "lat": "शठयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"शठे शाठ्यं समाचरेत्\" (नीतिशास्त्रे प्रसिद्धोक्तिः) (माधवीयधातुवृत्तौ — \"शठ कैतवे चुरादिः परस्मैपदी सेट् — शठयति; शठः = धूर्तः वञ्चकः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Nītiśāstra · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10P (`शठयति` — śaṭhayati, 'deceives, acts cunningly/wickedly'), this root yields शठः (rogue, deceitful person — listed as a stock character-type in Nāṭyaśāstra and in Bhagavad Gītā 18.28 describing tāmasic agents) and शाठ्यम् (guile/deceit).",
    "words": [
      [
        "शठः",
        "deceitful / cunning rogue (Gītā 18.28: नैष्कृतिकः शठः)"
      ],
      [
        "शाठ्यम्",
        "deceitfulness / guile / crookedness"
      ]
    ]
  },
  {
    "dhatu": "शदॢ",
    "lat": "शीयते",
    "gana": 1,
    "pada": "A",
    "quote": "\"शीयते पर्णं वृक्षात्\" (पाणिनीयसूत्रे 'शदेः शितः' १.३.६० + 'पाघ्राध्मा... शदसदां... शीयसीदाः' ७.३.७८ — शिति आत्मनेपदे शीयादेशः शीयते; लृटि शत्स्यति; क्तप्रत्यये शन्नः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "A classic Pāṇinian showcase root: by 1.3.60 & 7.3.78, शदॢ substitutes `शीय` in the present system with Ātmanepada (`शीयते` — 'falls off, decays, withers'), while reverting to Parasmaipada `शत्स्यति` in Future and `शातयति` ('cuts/strikes down') in Causative. Gives शातनम् (cutting off, e.g. `शत्रुशातनः`) and शदः (falling leaf/fruit).",
    "words": [
      [
        "शातनम् / अरिशातनः",
        "cutting down / shattering · vanquisher of foes"
      ],
      [
        "शन्नः",
        "fallen off / withered (kta of शदॢ)"
      ]
    ]
  },
  {
    "dhatu": "शप",
    "lat": "शपति / शपते",
    "gana": 1,
    "pada": "U",
    "quote": "\"सत्येन शपे\" (वाल्मीकिरामायणे महाभारते च) (माधवीयधातुवृत्तौ — \"शप आक्रोशे भ्वादिः उभयपदी अनिट् — शपति, शपते; दिवादावपि शप्यति/शप्यते; शापः = अभिशापः, शपथः = प्रतिज्ञा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ root conjugated in Gaṇa 1U (`शपति/शपते`) and Gaṇa 4U (`शप्यति/शप्यते`) meaning both 'to pronounce a solemn curse' and 'to swear a sacred oath' (in Ātmanepada: `सत्येन शपे` — 'I swear by Truth!'). Yields शापः / अभिशापः (curse), शपथः (solemn oath), and शप्तः (cursed).",
    "words": [
      [
        "शापः / अभिशापः",
        "solemn curse pronounced by a sage (e.g. Durvāsā's curse)"
      ],
      [
        "शपथः",
        "sacred oath / solemn vow"
      ],
      [
        "शप्तः / अभिशप्तः",
        "cursed / under a curse"
      ]
    ]
  },
  {
    "dhatu": "शमु",
    "lat": "शाम्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"लब्ध्वा शान्तिं परां न चिरेणाधिगच्छति।\" (श्रीमद्भगवद्गीता ४.३९) तथा च गीतायाम् ६.३ — \"योगारूढस्य तस्यैव शमः कारणमुच्यते॥\" (पाणिनीयसूत्रे 'शमामष्टानां दीर्घः श्यनि' ७.३.७४ — शमादिगणस्यादिधातुः शाम्यति; क्तप्रत्यये शान्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "The eponymous lead root of the 8-root Śamādi subgroup (lengthening its vowel before śyan by Pāṇini 7.3.74 → `शाम्यति`, 'grows calm, subsides, attains peace'; kta `शान्तः`). Anchors the supreme goal of Vedānta: शान्तिः (inner peace — `ॐ शान्तिः शान्तिः शान्तिः`), शमः (tranquility of mind, Gītā 6.3, 18.42), and प्रशान्तः (serene).",
    "words": [
      [
        "शमः",
        "inner tranquility / mastery of the mind (1st of Ṣaṭ-sampatti, Gītā 6.3, 18.42)"
      ],
      [
        "शान्तिः / प्रशान्तिः",
        "supreme peace / serenity (Gītā 2.70, 4.39)"
      ],
      [
        "शान्तः / प्रशान्तः",
        "calm / peaceful / pacified (kta of शमु)"
      ],
      [
        "शमनम् / उपशमः",
        "pacifying / soothing / complete cessation (Māṇḍūkya 7: प्रपञ्चोपशमम्)"
      ],
      [
        "शमादिः",
        "the 8-root Divādi subgroup headed by शमु (Pāṇini 7.3.74)"
      ]
    ]
  },
  {
    "dhatu": "शश",
    "lat": "शशति",
    "gana": 1,
    "pada": "P",
    "quote": "\"न तद्भासयते सूर्यो न शशाङ्को न पावकः।\" (श्रीमद्भगवद्गीता १५.६) तथा च गीतायाम् १०.२१ — \"नक्षत्राणामहं शशी॥\" (माधवीयधातुवृत्तौ — \"शश प्लुतगतौ भ्वादिः परस्मैपदी सेट् — शशति; शशः = शशकः, शशाङ्कः = चन्द्रः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to leap, bound, or hop (`शशति` — śaśati, Gaṇa 1P seṭ; Liṭ `शशास/शेशतुः` blocked by 6.4.126), this root gives शशः / शशकः (the leaping hare/rabbit) and the poetic Sanskrit names of the Moon: शशाङ्कः ('hare-marked', Gītā 15.6) and शशी (Gītā 10.21).",
    "words": [
      [
        "शशः / शशकः",
        "hare / rabbit ('the hopper')"
      ],
      [
        "शशाङ्कः / शशी (शशिन्)",
        "the Moon ('bearing the hare-mark' — Gītā 10.21, 15.6)"
      ],
      [
        "शशधरः",
        "the Moon / Lord Śiva (शशधरशेखरः)"
      ]
    ]
  },
  {
    "dhatu": "शंसु",
    "lat": "शंसति",
    "gana": 1,
    "pada": "P",
    "quote": "\"अनाश्रितः कर्मफलं कार्यं कर्म करोति यः\" / \"प्रशस्तम्\" (श्रीमद्भगवद्गीता १७.२६ — \"प्रशस्ते कर्मणि तथा सच्छब्दः पार्थ युज्यते॥\") (पाणिनीयसूत्रे 'अनिदितां हल उपधायाः क्ङिति' ६.४.२४ — क्तप्रत्यये शस्तः, प्रशस्तः; भ्वादिः परस्मैपदी सेट् — शंसति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "Meaning to praise, extol, recite hymns, or declare (`शंसति` — śaṁsati, Gaṇa 1P seṭ; drops nasal in kta by Pāṇini 6.4.24 → `शस्तः / प्रशस्तः`). Appears in Bhagavad Gītā 17.26 (`प्रशस्ते कर्मणि` — 'auspicious, praiseworthy deeds'), giving प्रशंसा (praise), प्रशस्तिः (royal eulogy/inscription), and नृशंसः (cruel/menacing).",
    "words": [
      [
        "प्रशंसा / प्रशस्तिः",
        "praise / commendation · poetic eulogy or royal inscription"
      ],
      [
        "प्रशस्तः / शस्तः",
        "praiseworthy / auspicious / approved (Gītā 17.26)"
      ],
      [
        "शंसनम्",
        "praising / reciting / declaring"
      ],
      [
        "नृशंसः",
        "cruel / wicked (literally 'threatening/injuring men' — नि + शंसु)"
      ]
    ]
  },
  {
    "dhatu": "शासु",
    "lat": "शास्ति",
    "gana": 2,
    "pada": "P",
    "quote": "\"तस्माच्छास्त्रं प्रमाणं ते कार्याकार्यव्यवस्थितौ।\" (श्रीमद्भगवद्गीता १६.२४) तथा च गीतायाम् २.७ — \"शिष्यस्तेऽहं शाधि मां त्वां प्रपन्नम्॥\" (पाणिनीयसूत्रे 'शास इदङ्हलोः' ६.४.३४ — शिष्टः, शिष्यः; 'शासः हौ' ६.४.३५ — शाधि; अदादिः अनिट् — शास्ति, शिष्टः, शासति; आङ्पूर्वः आशास्ते = आशिषं वदति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the supreme civilizational roots of India (Gaṇa 2P aniṭ: `शास्ति`, Loṭ 2sg `शाधि` by 6.4.35, 'teaches, instructs, governs'; with आङ् `आशास्ते` = 'blesses/wishes well'). Immortalized in Arjuna's surrender in Bhagavad Gītā 2.7 ('I am Your disciple [śiṣyaḥ]; instruct [śādhi] me!') and gives शास्त्रम् (Śāstra — literally 'that which instructs and protects'), शासनम्, अनुशासनम्, and आशीर्वादः!",
    "words": [
      [
        "शास्त्रम्",
        "sacred scripture / authoritative scientific treatise (Gītā 16.24)"
      ],
      [
        "शिष्यः",
        "disciple / student ('worthy to be instructed' — Gītā 2.7, Pāṇini 6.4.34)"
      ],
      [
        "शासनम् / अनुशासनम्",
        "governance / command / spiritual discipline (Yoga Sūtra 1.1: अथ योगानुशासनम्)"
      ],
      [
        "शिष्टः / शिष्टाचारः",
        "cultured / disciplined / etiquette of the wise"
      ],
      [
        "आशीः / आशीर्वादः",
        "sacred blessing / benediction (आङ् + शासु)"
      ]
    ]
  },
  {
    "dhatu": "शिक्ष",
    "lat": "शिक्षते",
    "gana": 1,
    "pada": "A",
    "quote": "\"अथ शिक्षां व्याख्यास्यामः।\" (तैत्तिरीयोपनिषत् १.२.१ — शिक्षावल्ली) (माधवीयधातुवृत्तौ — \"शिक्ष विद्योपादाने भ्वादिः आत्मनेपदी सेट् — शिक्षते; शिक्षतेऽनया इति शिक्षा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Taittirīya Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to learn, study diligently, or train oneself (`शिक्षते` — śikṣate, Gaṇa 1A seṭ; causative `शिक्षयति` 'teaches'). Opens the Śikṣāvallī of the Taittirīya Upaniṣad (1.2.1) and names the very first Vedāṅga: शिक्षा (the Vedic science of phonetics and pronunciation), alongside शिक्षकः (teacher).",
    "words": [
      [
        "शिक्षा",
        "education / training / Vedic science of phonetics (1st Vedāṅga, Taittirīya 1.2.1)"
      ],
      [
        "शिक्षकः / शिक्षिका",
        "teacher / instructor"
      ],
      [
        "शिक्षितः / प्रशिक्षणम्",
        "educated / trained · intensive coaching/training"
      ]
    ]
  },
  {
    "dhatu": "शिषॢ",
    "lat": "शिनष्टि",
    "gana": 7,
    "pada": "P",
    "quote": "\"अनन्तश्चास्मि नागानाम्\" / \"अवशिष्यते\" (बृहदारण्यकोपनिषदि — \"पूर्णस्य पूर्णमादाय पूर्णमेवावशिष्यते॥\") (माधवीयधातुवृत्तौ — \"शिषॢ विशेषणे रुधादिः परस्मैपदी अनिट् — शिनष्टि, शिंष्टः, शिंषन्ति; क्तप्रत्यये शिष्टः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Bṛhadāraṇyaka Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 7P (Rudhādi) root inserting śnam (`शिनष्टि` — śinaṣṭi, 'distinguishes, specifies, leaves as a remainder'; kta `शिष्टः`). Shines in the Īśāvāsya/Bṛhadāraṇyaka Śānti-mantra (`पूर्णमेवावशिष्यते` — 'Infinite Fullness alone remains [avaśiṣyate]!') and gives विशेषः (distinction/attribute), शेषः (remainder / Ādiśeṣa), and विशिष्टः (distinguished — e.g. Viśiṣṭādvaita).",
    "words": [
      [
        "विशेषः / विशेषणम्",
        "special distinction / specific attribute · adjective in Vyākaraṇa"
      ],
      [
        "शेषः / अवशेषः",
        "remainder / Lord Ādiśeṣa ('who remains after cosmic dissolution')"
      ],
      [
        "विशिष्टः / वैशिष्ट्यम्",
        "distinguished / qualified (Viśiṣṭādvaita) · uniqueness"
      ],
      [
        "अवशिष्टः / निःशेषः",
        "remaining · complete / leaving nothing behind"
      ]
    ]
  },
  {
    "dhatu": "शीङ्",
    "lat": "शेते",
    "gana": 2,
    "pada": "A",
    "quote": "\"अधिशीङ्स्थासां कर्म।\" (पाणिनीयसूत्रम् १.४.४६ — \"वैकुण्ठमधिशेते हरिः\") (पाणिनीयसूत्रे 'शीङः सार्वधातुके गुणः' ७.४.२१ + 'शीङो रुट्' ७.१.६ — शेते, शयाते, शेरते; अदादिः आत्मनेपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "A celebrated Gaṇa 2A root (`शेते`, 3rd pl. `शेरते` with `रुट्` augment by Pāṇini 7.1.6, 'lies down, reclines, sleeps'; with अधि governs Accusative by 1.4.46: `वैकुण्ठमधिशेते हरिः`). Yields शयनम् (reclining/sleeping — e.g. `अनन्तशयनः` Lord Padmanābha), शय्या (bed), आशयः (inner intention/reservoir), and पुरुषः (`पुरि शेते` — 'who abides in the body-city').",
    "words": [
      [
        "शयनम् / अनन्तशयनः",
        "sleeping / reclining · Lord Viṣṇu reclining on Ananta-Śeṣa"
      ],
      [
        "शय्या",
        "bed / couch (e.g. शरशय्या of Bhīṣma)"
      ],
      [
        "आशयः / जलाशयः",
        "inner intention / reservoir of impressions (Yoga Sūtra 1.24: कर्माशयः) · lake"
      ],
      [
        "संशयः",
        "doubt / hesitation (Gītā 4.40: संशयात्मा विनश्यति)"
      ]
    ]
  },
  {
    "dhatu": "शीक",
    "lat": "शीकते",
    "gana": 1,
    "pada": "A",
    "quote": "\"शीकते सिञ्चति\" (माधवीयधातुवृत्तौ — \"शीक सेचने भ्वादिः आत्मनेपदी सेट् — शीकते; शीकरः = सूक्ष्मजलकणः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Classical Kāvya",
    "trans": "Meaning to sprinkle fine drops, drizzle, or moisten gently (`शीकते` — śīkate, Gaṇa 1A seṭ), yielding the poetic word शीकरः / सीकरः (cooling fine spray/mist of waterfalls or ocean waves, beloved in Kālidāsa's descriptions).",
    "words": [
      [
        "शीकरः",
        "fine spray of water / cool mist / drizzle"
      ],
      [
        "शीकनम्",
        "sprinkling / drizzling"
      ]
    ]
  },
  {
    "dhatu": "शील",
    "lat": "शीलति / शीलयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"शीलमेकं महाधनम्\" (नीतिशास्त्रे / महाभारते) (माधवीयधातुवृत्तौ — \"शील समाधौ भ्वादिः शीलति; उपधारणे चुरादिः शीलयति; अनुशीलनम् = सतताभ्यासः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to meditate steadily (`शीलति` 1P) or cultivate repeatedly through disciplined habit (`शीलयति` 10P), this noble root gives शीलम् (virtuous character/conduct — celebrated across epics and Buddhist/Hindu ethics), सुशीलः (good-natured), and अनुशीलनम् (dedicated continuous study/practice, e.g. `भक्तिरसामृतसिन्धु` `आनुकूल्येन कृष्णानुशीलनम्`).",
    "words": [
      [
        "शीलम् / सुशीलः",
        "noble character / moral conduct / innate disposition · virtuous"
      ],
      [
        "अनुशीलनम्",
        "constant dedicated cultivation / scholarly study"
      ],
      [
        "शीलितः / परिशीलनम्",
        "cultivated / practiced · thorough study & examination"
      ]
    ]
  },
  {
    "dhatu": "शुच",
    "lat": "शोचति",
    "gana": 1,
    "pada": "P",
    "quote": "\"अशोच्यानन्वशोचस्त्वं प्रज्ञावादांश्च भाषसे।\" (श्रीमद्भगवद्गीता २.११) तथा च गीतायाम् १८.६६ — \"मा शुचः॥\" (माधवीयधातुवृत्तौ — \"शुच शोके भ्वादिः परस्मैपदी सेट् — शोचति; शुची पूतीभावे दिवादौ शुच्यति — शुचिः, शौचम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Carrying two interconnected meanings — 'to burn with grief/sorrow' (`शोचति` 1P) and 'to gleam with radiant purity' (`शुच्यति` 4P) — this root frames the ENTIRE Bhagavad Gītā from Lord Kṛṣṇa's opening words (2.11 `अशोच्यानन्वशोचस्त्वम्` — 'You grieve for those who should not be grieved for') to His final assurance in 18.66 (`मा शुचः` — 'Do not grieve!'). Also yields शुचिः (pure) and शौचम् (cleanliness).",
    "words": [
      [
        "शोकः / अशोच्यः",
        "grief / sorrow · not to be mourned (Gītā 2.11)"
      ],
      [
        "मा शुचः",
        "Do not grieve! (Luṅ prohibitive — Lord Kṛṣṇa's final solace, Gītā 18.66)"
      ],
      [
        "शुचिः / शुचिता",
        "spotlessly pure / radiant purity (Gītā 12.16)"
      ],
      [
        "शौचम्",
        "inner and outer cleanliness (1st Niyama in Yoga Sūtra 2.32, Gītā 16.3)"
      ],
      [
        "शुक्लः / शुक्रः",
        "bright white / pure · bright planet Venus / Sage Śukrācārya"
      ]
    ]
  },
  {
    "dhatu": "शुध",
    "lat": "शुध्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"तत्प्रसादात्परां शान्तिम्\" / \"सत्त्वसंशुद्धिः\" (श्रीमद्भगवद्गीता १६.१) तथा च गीतायाम् १८.५१ — \"बुद्ध्या विशुद्धया युक्तः\" (माधवीयधातुवृत्तौ — \"शुध शौचे दिवादिः परस्मैपदी अनिट् — शुध्यति; क्तप्रत्यये शुद्धः; णिचि शोधयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 4P root meaning to become pure, spotless, or clear (`शुध्यति` — śudhyati; kta `शुद्धः`; causative `शोधयति` 'purifies, refines, researches'). Gives शुद्धिः (purification — Gītā 16.1 `सत्त्वसंशुद्धिः`), शुद्धः / विशुद्धः (pure), शोधनम् (Āyurvedic detoxification / cleansing), and संशोधनम् (research/revision).",
    "words": [
      [
        "शुद्धिः / संशुद्धिः",
        "purification / purity of heart (Gītā 16.1)"
      ],
      [
        "शुद्धः / विशुद्धः",
        "pure / unblemished / refined (Gītā 18.51)"
      ],
      [
        "शोधनम् / संशोधनम्",
        "purifying / Āyurvedic detox · scholarly research / amendment"
      ],
      [
        "शुद्धसत्त्वम्",
        "pure unadulterated sattva / spiritual clarity"
      ]
    ]
  },
  {
    "dhatu": "शुभ",
    "lat": "शोभते",
    "gana": 1,
    "pada": "A",
    "quote": "\"न कर्मणा न प्रजया धनेन...\" / \"शुभाशुभफलैः\" (श्रीमद्भगवद्गीता ९.२८) (माधवीयधातुवृत्तौ — \"शुभ दीप्तौ भ्वादिः आत्मनेपदी सेट् — शोभते; तुदादौ शुम्भति; शुभम् = मङ्गलम्, शोभा = कान्तिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to shine brightly, look splendid, or be auspicious (`शोभते` 1A / `शुम्भति` 6P), this auspicious root gives शुभम् (auspiciousness/blessing — e.g. `शुभमस्तु`, Gītā 9.28 `शुभाशुभफलैः`), शोभा (splendor/beauty), शोभनः (handsome/admirable), and सुशोभितः (gracefully adorned).",
    "words": [
      [
        "शुभम् / शुभः",
        "auspicious / blessed / good (Gītā 9.28, 12.17)"
      ],
      [
        "शोभा",
        "splendor / beauty / radiant grace"
      ],
      [
        "शोभनः / सुशोभितः",
        "splendid / excellent · beautifully adorned"
      ],
      [
        "अशुभम्",
        "inauspicious / unfortunate (Gītā 4.16, 9.1)"
      ]
    ]
  },
  {
    "dhatu": "शुष",
    "lat": "शुष्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"न चैनं क्लेदयन्त्यापो न शोषयति मारुतः॥\" (श्रीमद्भगवद्गीता २.२३) तथा च गीतायाम् १.२९ — \"मुखं च परिशुष्यति।\" (पाणिनीयसूत्रे 'शुषः कः' ८.२.५१ — क्तप्रत्यये शुष्कः; दिवादिः अनिट् — शुष्यति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 4P root meaning to dry up, parch, or wither (`शुष्यति` — śuṣyati; irregular kta `शुष्कः` by Pāṇini 8.2.51 `शुषः कः`). Appears in both Arjuna's lament (Gītā 1.29 `मुखं च परिशुष्यति` — 'my mouth is parching dry') and Kṛṣṇa's declaration of the Self's indestructibility (Gītā 2.23 `न शोषयति मारुतः` — 'nor can the wind dry it up!').",
    "words": [
      [
        "शुष्कः",
        "dry / parched / arid (irregular kta by Pāṇini 8.2.51)"
      ],
      [
        "शोषः / शोषणम्",
        "drying up / wasting away / exploitation"
      ],
      [
        "अशोष्यः",
        "incapable of being dried up (attribute of the Ātman, Gītā 2.24)"
      ]
    ]
  },
  {
    "dhatu": "शूर",
    "lat": "शूरयते",
    "gana": 10,
    "pada": "A",
    "quote": "\"शौर्यं तेजो धृतिर्दाक्ष्यं युद्धे चाप्यपलायनम्।\" (श्रीमद्भगवद्गीता १८.४३) (माधवीयधातुवृत्तौ — \"शूर विक्रान्तौ चुरादिः आत्मनेपदी सेट् — शूरयते; शूरः = वीरः, शौर्यम् = पराक्रमः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10A (`शूरयते` — śūrayate, 'displays heroism, acts fearlessly'), this valiant root yields शूरः (hero/champion, Gītā 1.9 `बहवः शूराः`) and शौर्यम् (valor/courage — placed first among the kṣatriya virtues in Bhagavad Gītā 18.43).",
    "words": [
      [
        "शूरः / शूरवीरः",
        "valiant hero / brave warrior (Gītā 1.9)"
      ],
      [
        "शौर्यम्",
        "heroism / fearless valor (Gītā 18.43)"
      ],
      [
        "शूरसेनः",
        "ancient Mathurā kingdom / King Śūrasena (grandfather of Kṛṣṇa)"
      ]
    ]
  },
  {
    "dhatu": "शूल",
    "lat": "शूलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"शूलति रुजायां सङ्घाते च\" (माधवीयधातुवृत्तौ — \"शूल रुजायां भ्वादिः परस्मैपदी सेट् — शूलति; शूलम् = त्रिशूलं तीव्रवेदना च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Āyurveda · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to inflict sharp piercing pain (`शूलति` — śūlati, Gaṇa 1P seṭ), this root yields शूलम् (sharp spear/pike, or colicky stabbing pain in Āyurveda), त्रिशूलम् (Lord Śiva's sacred trident), and शूलपाणिः (Lord Śiva wielding the trident).",
    "words": [
      [
        "शूलम् / त्रिशूलम्",
        "lance / sharp colicky pain (Āyurveda) · Lord Śiva's trident"
      ],
      [
        "शूलपाणिः / शूली",
        "Lord Śiva ('holding the trident')"
      ]
    ]
  },
  {
    "dhatu": "शॄ",
    "lat": "शृणाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"शीर्यते इति शरीरम्\" (वेदान्त-निरुक्तिः) (पाणिनीयसूत्रे 'प्वादीनां ह्रस्वः' ७.३.८० — शृणाति; 'शॄवन्द्योश्च' ७.२.२८ + 'ऋत इद्धातोः' ७.१.१०० — शीर्णः, विशीर्णः; क्र्यादिः परस्मैपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Vedānta Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "Shortened in Gaṇa 9P by Pāṇini 7.3.80 (`शृणाति` — śṛṇāti, 'shatters, crushes, tears apart'; passive `शीर्यते` 'decays/wears away'; kta `शीर्णः`). Classic Vedānta derives शरीरम् (the physical body — `शीर्यते इति शरीरम्`, 'that which gradually wears away') and शरः (arrow) from this root!",
    "words": [
      [
        "शरीरम्",
        "physical body ('that which decays over time' — Gītā 2.22, 13.1)"
      ],
      [
        "शीर्णः / विशीर्णः",
        "shattered / decayed / withered (e.g. जीर्णशीर्णः)"
      ],
      [
        "शरः",
        "arrow / reed (Gītā 1.20)"
      ],
      [
        "शरणम् / शरणागतिः",
        "refuge / shelter / complete surrender (Gītā 18.66)"
      ]
    ]
  },
  {
    "dhatu": "शो",
    "lat": "श्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"श्यति तनूकरोति\" (पाणिनीयसूत्रे 'ओतः श्यनि' ७.३.७१ — ओकारलोपे श्यति; 'शाच्छोरन्यतरस्याम्' ७.४.४१ — क्तप्रत्यये शितः / शातः; दिवादिः परस्मैपदी अनिट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "One of the four classic ओ-ending Gaṇa 4P roots (alongside सो, दो, छो) that drop final ओ before śyan by Pāṇini 7.3.71 (`श्यति` — śyati, 'sharpens, whets, makes keen/fine'). By 7.4.41 its kta-participle has two forms: `शितः` or `शातः` ('razor-sharp', giving `निशितः` — Kaṭha Upaniṣad 1.3.14 `क्षुरस्य धारा निशिता`).",
    "words": [
      [
        "निशितः / शितः / शातः",
        "whetted / razor-sharp (Kaṭha 1.3.14: क्षुरस्य धारा निशिता)"
      ],
      [
        "निशानम् / शाणः",
        "sharpening / whetstone / touchstone"
      ]
    ]
  },
  {
    "dhatu": "श्च्युतिर्",
    "lat": "श्च्योतति",
    "gana": 1,
    "pada": "P",
    "quote": "\"श्च्योतति मधु / आश्च्योतनम्\" (माधवीयधातुवृत्तौ — \"श्च्युतिर् क्षरणे भ्वादिः परस्मैपदी सेट्; इरित्वाद् लुङि अङ् वा — अश्च्युतत् / अश्च्योतीत्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Paired with च्युतिर् in Bhvādi (`श्च्योतति` — ścyotati, 'drips, oozes, trickles, distills'), this इर्-marked root yields श्च्योतनम् (dripping/oozing) and आश्च्योतनम् (instilling medicinal eye-drops in Āyurveda).",
    "words": [
      [
        "श्च्योतनम्",
        "oozing / dripping / trickling"
      ],
      [
        "श्च्युतः",
        "dripped / distilled"
      ]
    ]
  },
  {
    "dhatu": "श्रथ",
    "lat": "श्रथ्नाति / श्रथयति",
    "gana": 9,
    "pada": "P",
    "quote": "\"विश्रथयति बन्धम्\" (माधवीयधातुवृत्तौ — \"श्रथ शैथिल्ये क्र्यादिः श्रथ्नाति; मोक्षणे/प्रस्रंसने चुरादिः श्रथयति; शिथिलः = श्लथः अलसश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to loosen, untie, slacken, or relax (`श्रथ्नाति` 9P / `श्रथयति` 10P), this root yields श्लथः / शिथिलः (loose, slack, relaxed, languid — famous in Yoga Sūtra 2.47 `प्रयत्नशैथिल्य` 'relaxation of tension in āsana') and शैथिल्यम् (looseness/relaxation).",
    "words": [
      [
        "शिथिलः / श्लथः",
        "loose / slack / relaxed"
      ],
      [
        "शैथिल्यम्",
        "relaxation of effort / looseness (Yoga Sūtra 2.47: प्रयत्नशैथिल्य)"
      ]
    ]
  },
  {
    "dhatu": "श्रमु",
    "lat": "श्राम्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"अशान्तस्य कुतः सुखम्\" / \"आश्रमः\" (पाणिनीयसूत्रे 'शमामष्टानां दीर्घः श्यनि' ७.३.७४ — श्राम्यति; क्तप्रत्यये श्रान्तः; दिवादिः परस्मैपदी सेट् — 'श्रमु तपसि खेदे च')",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "One of the eight Śamādi roots (Gaṇa 4P lengthening by Pāṇini 7.3.74 → `श्राम्यति`, 'toils earnestly, performs austerity, grows weary'; kta `श्रान्तः`). Gives श्रमः (dedicated labor), परिश्रमः (hard work), विश्रामः (rest), श्रमणः (ascetic), and आश्रमः (hermitage / the four life-stages where one practices spiritual discipline!).",
    "words": [
      [
        "श्रमः / परिश्रमः",
        "effort / diligent toil / hard work"
      ],
      [
        "आश्रमः",
        "hermitage / one of the 4 life-stages (Brahmacarya, Gārhasthya, Vānaprastha, Sannyāsa)"
      ],
      [
        "विश्रामः / विश्रान्तिः",
        "rest / repose / deep relaxation"
      ],
      [
        "श्रान्तः / अश्रान्तः",
        "weary / fatigued vs tireless / unflagging"
      ],
      [
        "श्रमणः",
        "striving ascetic / wandering monk"
      ]
    ]
  },
  {
    "dhatu": "श्रिञ्",
    "lat": "श्रयति / श्रयते",
    "gana": 1,
    "pada": "U",
    "quote": "\"मां हि पार्थ व्यपाश्रित्य येऽपि स्युः पापयोनयः।\" (श्रीमद्भगवद्गीता ९.३२) तथा च गीतायाम् १८.७८ — \"तत्र श्रीर्विजयो भूतिः\" (माधवीयधातुवृत्तौ — \"श्रिञ् सेवायां भ्वादिः उभयपदी सेट् — श्रयति, श्रयते; लुङि 'णिश्रिद्रुस्रुभ्यः कर्तरि चङ्' ३.१.४८ — अशिश्रियत्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A seṭ Gaṇa 1U root (`श्रयति/श्रयते` — 'resorts to, takes shelter in, serves, depends upon'; takes special reduplicated aorist `अशिश्रियत्` by Pāṇini 3.1.48). Shines in Bhagavad Gītā 9.32 (`मां व्यपाश्रित्य` — 'taking refuge in Me') and yields the supreme auspicious syllable श्रीः (Goddess Lakṣmī / divine majesty — 'whom all beings resort to' `श्रीयते सर्वैः`), आश्रयः (refuge), and श्रेयः (highest spiritual good).",
    "words": [
      [
        "श्रीः (श्री)",
        "Goddess Mahālakṣmī / sacred grace, beauty & splendor (Gītā 18.78)"
      ],
      [
        "आश्रयः / समाश्रयः",
        "shelter / refuge / support (Gītā 4.10, 9.32)"
      ],
      [
        "आश्रितः / अनाश्रितः",
        "sheltered in / dependent upon vs unattached (Gītā 6.1)"
      ],
      [
        "श्रेयः / श्रेष्ठः",
        "the supreme spiritual good (Kaṭha 1.2.1) · the very best (Gītā 3.21)"
      ]
    ]
  },
  {
    "dhatu": "श्रु",
    "lat": "शृणोति",
    "gana": 1,
    "pada": "P",
    "quote": "\"शृणु मे परमं वचः।\" (श्रीमद्भगवद्गीता १०.१, १८.६४) तथा च बृहदारण्यकोपनिषदि २.४.५ — \"श्रोतव्यो मन्तव्यो निदिध्यासितव्यः।\" (पाणिनीयसूत्रे 'श्रुवः शृ च' ३.१.७४ — भ्वादौ पठितोऽपि श्नुप्रत्ययेन शृणोति; लृटि श्रोष्यति; क्तप्रत्यये श्रुतः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Bṛhadāraṇyaka Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "Listed in Gaṇa 1 (Bhvādi) yet taking `शृ` + `श्नु` by Pāṇini 3.1.74 (`शृणोति` — śṛṇoti, 'hears, listens attentively, learns through oral tradition'; future `श्रोष्यति`, kta `श्रुतः`). Crowns the entire Vedic revelation as श्रुतिः ('That which was directly heard by the Ṛṣis'), श्रवणम् (1st limb of Bhakti & Vedānta), and Bhagavad Gītā 10.1 & 18.64 (`शृणु मे परमं वचः`).",
    "words": [
      [
        "श्रुतिः",
        "the revealed Vedas ('directly heard') · microtonal musical pitch"
      ],
      [
        "श्रवणम्",
        "attentive listening to scripture (1st limb of Navadhā Bhakti & Vedānta)"
      ],
      [
        "श्रोता / श्रोत्रम्",
        "listener / audience (tṛc) · the sense of hearing / ear"
      ],
      [
        "विश्रुतः / सुश्रुतः",
        "widely renowned · Ācārya Suśruta (father of surgery)"
      ],
      [
        "शुश्रूषा",
        "eager desire to hear & reverent service to a Guru (desiderative of श्रु)"
      ]
    ]
  },
  {
    "dhatu": "श्रै",
    "lat": "श्रायति",
    "gana": 1,
    "pada": "P",
    "quote": "\"श्रायति पचति / श्रपयति चरुम्\" (पाणिनीयसूत्रे 'मितां ह्रस्वः' ६.४.९२ — णिचि श्रपयति; भ्वादिः परस्मैपदी अनिट् — श्रायति; क्तप्रत्यये श्राणः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root (`श्रायति` — 'boils, cooks, sweats'; causative `श्रपयति` 'cooks ceremonial rice/oblation'; kta `श्राणः`), preserved in Vedic ritual cookery and Āyurvedic decoction preparation (`कषायश्रपणम्`).",
    "words": [
      [
        "श्रपणम् / श्रपितः",
        "boiling / cooking a Vedic oblation or Āyurvedic decoction"
      ],
      [
        "श्राणः / श्राणा",
        "cooked / boiled rice-gruel"
      ]
    ]
  },
  {
    "dhatu": "श्लिष",
    "lat": "श्लिष्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"आश्लिष्यति प्रेम्णा / श्लेषालङ्कारः\" (माधवीयधातुवृत्तौ — \"श्लिष आलिङ्गने दिवादिः परस्मैपदी अनिट् — श्लिष्यति; क्तप्रत्यये श्लिष्टः; श्लेषः = द्व्यर्थकवचनमालिङ्गनं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Alaṅkāraśāstra · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 4P root meaning to embrace tightly, cling, coalesce, or adhere (`श्लिष्यति` — śliṣyati; kta `श्लिष्टः`). Gives श्लेषः (embrace / poetic double-entendre pun in Alaṅkāraśāstra), आश्लेषः (warm embrace / Āśleṣā nakṣatra), संश्लेषणम् (synthesis), and विश्लेषणम् (analysis — literally 'un-clasping into parts').",
    "words": [
      [
        "श्लेषः / आश्लेषः",
        "embrace / poetic pun (Śleṣa-alaṅkāra) · Āśleṣā nakṣatra"
      ],
      [
        "विश्लेषणम् / संश्लेषणम्",
        "analysis (separating parts) vs synthesis (joining together)"
      ],
      [
        "श्लिष्टः / संश्लिष्टः",
        "closely united / coalesced / possessing double meaning"
      ]
    ]
  },
  {
    "dhatu": "श्लाघृ",
    "lat": "श्लाघते",
    "gana": 1,
    "pada": "A",
    "quote": "\"न श्लाघेत स्वात्मना साधुः\" (पाणिनीयसूत्रे 'श्लाघह्नुङ्स्थाशपां ज्ञीप्स्यमानः' १.४.३४ — यं बोधयितुमिच्छति तस्य चतुर्थीविभक्तिः; भ्वादिः आत्मनेपदी सेट् — श्लाघते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The lead root of Pāṇini 1.4.34 (`श्लाघह्नुङ्स्थाशपां ज्ञीप्स्यमानः` — putting the person whom one wishes to impress/inform in the Dative!), `श्लाघते` (ślāghate, Gaṇa 1A seṭ) means to praise, flatter, commend, or boast. Yields श्लाघा (praise), श्लाघनीयः (praiseworthy), and आत्मश्लाघा (self-boasting).",
    "words": [
      [
        "श्लाघा / आत्मश्लाघा",
        "praise / commendation · self-praise / boasting"
      ],
      [
        "श्लाघनीयः / श्लाघ्यः",
        "praiseworthy / admirable / commendable"
      ]
    ]
  },
  {
    "dhatu": "श्वस",
    "lat": "श्वसिति",
    "gana": 2,
    "pada": "P",
    "quote": "\"अभयं... विश्वासः / आश्वासयति\" (पाणिनीयसूत्रे 'रुदादिभ्यः सार्वधातुके' ७.२.७६ — इडागमे श्वसिति, श्वसितः, श्वसन्ति; अदादिः परस्मैपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "One of the five Rudādi Gaṇa 2P roots taking an iṭ-augment by Pāṇini 7.2.76 (`श्वसिति` — śvasiti, 'breathes, inhales, sighs, takes comfort'). Gives श्वासः (breath), उच्छ्वासः (exhalation / chapter in prose kāvya like Harṣacarita), विश्वासः ('breathing freely without fear' → deep trust/faith!), and आश्वासनम् (comforting reassurance).",
    "words": [
      [
        "श्वासः / निःश्वासः",
        "breath / inhalation · deep sigh or exhalation"
      ],
      [
        "विश्वासः / अविश्वासः",
        "trust / confidence / faith ('breathing easy') vs distrust"
      ],
      [
        "आश्वासनम् / आश्वस्तः",
        "reassurance / consolation · comforted / assured"
      ],
      [
        "उच्छ्वासः",
        "exhaling / sigh / chapter heading in Sanskrit prose romance"
      ]
    ]
  },
  {
    "dhatu": "टुओश्वि",
    "lat": "श्वयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"श्वयति वर्धते\" (पाणिनीयसूत्रे 'विभाषा श्वेः' ६.१.३० — लिटि शुषाव / शिश्विय; 'ओदितश्च' ८.२.४५ + सम्प्रसारणे क्तप्रत्यये शूनः; 'ट्वितोऽथुच्' — श्वयथुः; भ्वादिः परस्मैपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Āyurveda · Mādhavīya Dhātuvṛtti",
    "trans": "A grammatical gem carrying BOTH `टु` ([ṭu] → `श्वयथुः` 'swelling') AND `ओ` ([o] → kta `शूनः` via samprasāraṇa by 6.1.15 & 8.2.45), `टुओश्वि` (`श्वयति` — śvayati, 'swells, grows, expands') yields श्वयथुः (swelling/edema in Āyurveda) and — strikingly — शून्यम् ('hollow/swollen empty space → zero' in Indian mathematics and philosophy!).",
    "words": [
      [
        "श्वयथुः",
        "swelling / inflammation / edema in Āyurveda ([ṭu] → -अथु)"
      ],
      [
        "शूनः",
        "swollen / puffed up ([o] + samprasāraṇa)"
      ],
      [
        "शून्यम् / शून्यता",
        "zero / empty void (hollowness from swelling — Indian mathematics & philosophy)"
      ]
    ]
  },
  {
    "dhatu": "षञ्ज",
    "lat": "सजति",
    "gana": 1,
    "pada": "P",
    "quote": "\"ध्यायतो विषयान्पुंसः सङ्गस्तेषूपजायते।\" (श्रीमद्भगवद्गीता २.६२) तथा च गीतायाम् ३.१९ — \"असक्तो ह्याचरन्कर्म परमाप्नोति पूरुषः॥\" (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४ + 'दंशसञ्जस्वञ्जां शपि' ६.४.२५ — सजति; उपसर्गात् ८.३.६५ — विषजति, अनुषङ्गः; क्तप्रत्यये सक्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1P षोपदेश root: initial `ष` turns to `स` (6.1.64) and its nasal drops before śap (6.4.25 → `सजति`, 'clings, adheres, attaches'; kta `सक्तः`), reverting to `ष` after इ/उ (8.3.65 → `विषजति`, `अनुषङ्गः`). Drives the Bhagavad Gītā's diagnosis of attachment: सङ्गः (2.62), आसक्तिः, असक्तः (3.19), and असङ्गशस्त्रम् (15.3)!",
    "words": [
      [
        "सङ्गः / सत्सङ्गः",
        "attachment / association (Gītā 2.62) · company of the wise & holy"
      ],
      [
        "आसक्तिः / अनासक्तिः",
        "deep clinging attachment vs spiritual non-attachment"
      ],
      [
        "सक्तः / असक्तः",
        "attached vs detached / free (Gītā 3.19, 3.25)"
      ],
      [
        "प्रसङ्गः / अनुषङ्गः",
        "context / occasion / discourse · close logical corollary (षत्व 8.3.65)"
      ]
    ]
  },
  {
    "dhatu": "षदॢ",
    "lat": "सीदति",
    "gana": 1,
    "pada": "P",
    "quote": "\"सीदन्ति मम गात्राणि मुखं च परिशुष्यति।\" (श्रीमद्भगवद्गीता १.२९) तथा च गीतायाम् २.६४ — \"प्रसादमधिगच्छति॥\" (पाणिनीयसूत्रे 'पाघ्राध्मा... शदसदां... सीदः' ७.३.७८ — सीदति; षोपदेशाद् ८.३.६६ विषीदति, विषादः, उपनिषत्; क्तप्रत्यये सन्नः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Upaniṣads · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 7.3.78, षदॢ substitutes `सीद` in the present system (`सीदति` — 'sits, sinks, despairs, settles into calm'; after वि/नि flips back to `ष` → `विषीदति`, `निषीदति`, `उपनिषत्`!). Frames Arjuna's collapse (Gītā 1.29 `सीदन्ति मम गात्राणि`, Chapter 1 `अर्जुनविषादयोगः`), Kṛṣṇa's grace (`प्रसादः`, 2.64), and the very name उपनिषत् ('sitting closely at the Guru's feet to shatter ignorance')!",
    "words": [
      [
        "उपनिषत् (उपनिषद्)",
        "sacred Upaniṣad ('sitting reverently near the Guru' — उप + नि + षद्)"
      ],
      [
        "प्रसादः / प्रासादः",
        "divine grace / sanctified food / serenity (Gītā 2.64) · palace/temple"
      ],
      [
        "विषादः / अवसादः",
        "dejection / despondency (Gītā Ch. 1: अर्जुनविषादयोगः) · depression"
      ],
      [
        "सदनम् / संसद्",
        "abode / mansion · assembly / parliament"
      ],
      [
        "सन्नः / प्रसन्नः / विषण्णः",
        "sunk · deeply serene & cheerful · dejected"
      ]
    ]
  },
  {
    "dhatu": "षनु",
    "lat": "सनोति / सनुते",
    "gana": 8,
    "pada": "U",
    "quote": "\"सनोति ददाति लभते वा\" (पाणिनीयसूत्रे 'जनसनखनां सञ्झलोः' ६.४.४२ — क्तप्रत्यये सातः; तनादिः उभयपदी सेट् — सनोति, सनुते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "A Vedic Gaṇa 8U (Tanādi) षोपदेश root (`सनोति / सनुते` — 'gives, bestows, wins, gains'; kta `सातः` by Pāṇini 6.4.42), common in Ṛgvedic prayers for winning wealth, light, and immortality (`सनिः` = gift/boon).",
    "words": [
      [
        "सनिः / सानसिः",
        "Vedic gift / reward / winning treasure"
      ],
      [
        "सातः / सातम्",
        "bestowed / won / delight (Pāṇini 6.4.42)"
      ]
    ]
  },
  {
    "dhatu": "षह",
    "lat": "सहते",
    "gana": 1,
    "pada": "A",
    "quote": "\"शक्नोतीहैव यः सोढुं प्राक्शरीरविमोक्षणात्।\" (श्रीमद्भगवद्गीता ५.२३) तथा च गीतायाम् १८.२६ — \"धृत्युत्साहसमन्वितः\" (पाणिनीयसूत्रे 'सहो ढः' + 'ढ्रलोपे...' ६.३.१११ — तुमुन् सोढुम्, क्तप्रत्यये सोढः; भ्वादिः आत्मनेपदी सेट् — सहते; विषहते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A seṭ Gaṇa 1A षोपदेश root meaning to endure, bear patiently, withstand, or overcome (`सहते` — sahate; infinitive `सोढुम्`, kta `सोढः`; after वि → `विषहते`). Anchors Bhagavad Gītā 5.23 ('One who is able to withstand [soḍhum] the surge of desire and anger here and now is a happy yogī') and gives उत्साहः (spiritual enthusiasm, Gītā 18.26) and सहिष्णुता (forbearance).",
    "words": [
      [
        "सहनम् / सहिष्णुता",
        "endurance / patience / tolerance"
      ],
      [
        "उत्साहः",
        "enthusiasm / vibrant energy / willpower (Gītā 18.26)"
      ],
      [
        "सोढुम् / सोढः / असह्यः",
        "to endure (Gītā 5.23) · endured · unbearable"
      ],
      [
        "साहसम्",
        "daring courage / bold enterprise (also rashness)"
      ]
    ]
  },
  {
    "dhatu": "षिच",
    "lat": "सिञ्चति / सिञ्चते",
    "gana": 6,
    "pada": "U",
    "quote": "\"अभिषिञ्चति राजानं देवमपि\" (वाल्मीकिरामायणे पट्टाभिषेके / रुद्राभिषेके) (पाणिनीयसूत्रे 'शे मुचादीनाम्' ७.१.५९ — सिञ्चति, सिञ्चते; 'उपसर्गात्सुनोति... सिच...' ८.३.६५ — अभिषिञ्चति, अभिषेकः; तुदादिः अनिट्; क्तप्रत्यये सिक्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Pāṇini Aṣṭādhyāyī",
    "trans": "A mucādi Gaṇa 6U aniṭ षोपदेश root inserting a nasal before śa (`सिञ्चति/सिञ्चते`, 'sprinkles, waters, pours, anoints'; kta `सिक्तः`). After अभि/नि it reverts to `ष` by Pāṇini 8.3.65, giving the sacred ceremonial word अभिषेकः (royal coronation & temple deity-bathing ritual, e.g. `रुद्राभिषेकः`, `श्रीरामपट्टाभिषेकः`)!",
    "words": [
      [
        "अभिषेकः",
        "sacred bathing of a deity / royal coronation (षत्व by Pāṇini 8.3.65)"
      ],
      [
        "सेकः / सेचनम् / सिञ्चनम्",
        "sprinkling / irrigation / pouring sacred water"
      ],
      [
        "सिक्तः / अभिषिक्तः",
        "sprinkled / consecrated / crowned"
      ]
    ]
  },
  {
    "dhatu": "षिधु",
    "lat": "सेधति",
    "gana": 1,
    "pada": "P",
    "quote": "\"प्रतिषेधति अधर्मम्\" (पाणिनीयसूत्रे 'उपसर्गात्सुनोति... सेध...' ८.३.६५ — निषेधति, प्रतिषेधति, निषिद्धः; भ्वादिः परस्मैपदी सेट् — सेधति; 'षिधु गत्याम् / शासने माङ्गल्ये च')",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mīmāṁsā Sūtra · Mādhavīya Dhātuvṛtti",
    "trans": "Distinct from Gaṇa 4P `षिधु` (`सिध्यति` 'succeeds'), this Gaṇa 1P षोपदेश root `सेधति` (sedhati) means to ward off, forbid, restrain, or govern; after नि/प्रति it flips to `ष` by Pāṇini 8.3.65, giving the core Mīmāṁsā & Vyākaraṇa terms निषेधः (prohibition), प्रतिषेधः (negation/blocking of a rule), and निषिद्धः (forbidden).",
    "words": [
      [
        "निषेधः / प्रतिषेधः",
        "prohibition / scriptural injunction against harm / rule-blocking in Pāṇini"
      ],
      [
        "निषिद्धः",
        "prohibited / forbidden (षत्व by 8.3.65)"
      ],
      [
        "सेधनम् / अपसेधः",
        "warding off / driving away"
      ]
    ]
  },
  {
    "dhatu": "षिधु",
    "lat": "सिध्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"सिद्ध्यसिद्ध्योः समो भूत्वा समत्वं योग उच्यते॥\" (श्रीमद्भगवद्गीता २.४८) तथा च गीतायाम् १८.४५ — \"स्वे स्वे कर्मण्यभिरतः संसिद्धिं लभते नरः।\" (माधवीयधातुवृत्तौ — \"षिधु संराद्धौ दिवादिः परस्मैपदी अनिट् — सिध्यति; क्तप्रत्यये सिद्धः, क्तिन्प्रत्यये सिद्धिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 4P root meaning to succeed, be accomplished, reach spiritual perfection, or be logically proven (`सिध्यति` — sidhyati; kta `सिद्धः`, ktin `सिद्धिः`). Anchors Bhagavad Gītā 2.48 (`सिद्ध्यसिद्ध्योः समो भूत्वा`), Gītā 18.45 (`संसिद्धिम्`), and gives सिद्धान्तः (established philosophical doctrine) and प्रसिद्धः (famous).",
    "words": [
      [
        "सिद्धिः / संसिद्धिः",
        "spiritual perfection / yogic attainment / success (Gītā 2.48, 18.45)"
      ],
      [
        "सिद्धः / सिद्धपुरुषः",
        "perfected yogī / proven / realized master (Gītā 10.26: सिद्धानां कपिलो मुनिः)"
      ],
      [
        "सिद्धान्तः",
        "established philosophical conclusion / treatise (e.g. Siddhānta-kaumudī)"
      ],
      [
        "प्रसिद्धः",
        "widely renowned / well-established"
      ]
    ]
  },
  {
    "dhatu": "षिञ्",
    "lat": "सिनोति / सिनाति",
    "gana": 5,
    "pada": "U",
    "quote": "\"सेतुं बबन्ध सागरे रामः\" (वाल्मीकिरामायणे युद्धकाण्डे) (माधवीयधातुवृत्तौ — \"षिञ् बन्धने स्वादिः सिनोति/सिनुते, क्र्यादिः सिनाति/सिनीते अनिट्; सिनोति बध्नातीति सेतुः; क्तप्रत्यये सितः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ षोपदेश root in Gaṇa 5U (`सिनोति/सिनुते`) and Gaṇa 9U (`सिनाति/सिनीते`, 'binds, ties, bridges together'; kta `सितः`), famously yielding सेतुः (bridge/causeway/moral boundary — e.g. Rāma-setu, and Chāndogya Upaniṣad 8.4.1 calling the Ātman `सेतुर्विधृतिः` 'the Bridge upholding the worlds!').",
    "words": [
      [
        "सेतुः / सेतुबन्धः",
        "bridge / embankment / moral boundary (Rāma-setu; Chāndogya 8.4.1)"
      ],
      [
        "सितः / असितः",
        "bound / white or bright vs dark / black (also Sage Asita, Gītā 10.13)"
      ]
    ]
  },
  {
    "dhatu": "षिवु",
    "lat": "सीव्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"सीव्यति वस्त्रं सूच्या\" (पाणिनीयसूत्रे 'हलि च' ८.२.७७ इति दीर्घे सीव्यति; 'छ्वोः शूडनुनासिके च' ६.४.१९ क्तप्रत्यये स्यूतः; दिवादिः परस्मैपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Lengthening इ to ई before य् by Pāṇini 8.2.77 (`सीव्यति` — sīvyati, 'sews, stitches together'; kta `स्यूतः` by 6.4.19 — ancestor of Hindi 'sīnā'), this root yields सीवनम् (sewing/stitching/surgical suturing in Suśruta Saṁhitā) and स्यूतः (stitched/woven pouch).",
    "words": [
      [
        "सीवनम्",
        "sewing / stitching / surgical suturing (Suśruta Saṁhitā)"
      ],
      [
        "स्यूतः",
        "stitched / sewn / woven sack (Pāṇini 6.4.19)"
      ]
    ]
  },
  {
    "dhatu": "षुञ्",
    "lat": "सुनोति / सुनुते",
    "gana": 5,
    "pada": "U",
    "quote": "\"सुनोति सोममध्वर्युः\" (ऋग्वेदे / यजुर्वेदे) (पाणिनीयसूत्रे 'स्वादिभ्यः श्नुः' ३.१.७३ — स्वादिगणस्यादिधातुः सुनोति/सुनुते; 'उपसर्गात्सुनोति...' ८.३.६५ — अभिषुणोति, अभिषवः; अनिट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The eponymous lead root of Gaṇa 5 (Svādi-gaṇa, Ubhayapada aniṭ: `सुनोति / सुनुते`, 'presses out sacred Soma juice, distills, bathes ritually'; reverts to `ष` after अभि by 8.3.65 → `अभिषुणोति`). Directly yields सोमः (sacred Vedic Soma & the nectarous Moon — Gītā 15.13 `सोमो भूत्वा रसात्मकः`) and सवनम् (threefold Vedic Soma-pressing).",
    "words": [
      [
        "सोमः",
        "sacred Vedic Soma nectar / the Moon (Gītā 15.13) / Monday (सोमवारः)"
      ],
      [
        "सवनम् / अभिषवः",
        "ritual Soma-pressing (morning, noon, evening) · extracting juice (षत्व 8.3.65)"
      ],
      [
        "स्वादिः",
        "the 5th Pāṇinian verb class (Svādi-gaṇa)"
      ],
      [
        "सुरा",
        "fermented nectar / wine (contrasted with देव/सुर)"
      ]
    ]
  },
  {
    "dhatu": "षूङ्",
    "lat": "सूते",
    "gana": 2,
    "pada": "A",
    "quote": "\"सूते पुत्रं जननी\" (माधवीयधातुवृत्तौ — \"षूङ् प्राणिप्रसवे अदादिः आत्मनेपदी सेट् — सूते, सुवाते, सुवते; प्रसूतिः = जन्म, सूनुः = पुत्रः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A seṭ Gaṇa 2A (Adādi) root meaning to give birth, bring forth, or produce (`सूते` — sūte; kta `सूतः`), yielding प्रसूतिः (birth/childbirth — Āyurvedic obstetrics Prasūti-tantra), प्रसूनम् (blossom/flower), सूनुः (son), and सूतः (charioteer / Purāṇic narrator Sūta Gosvāmī).",
    "words": [
      [
        "प्रसूतिः / प्रसवः",
        "birth / bringing forth / Āyurvedic obstetrics"
      ],
      [
        "प्रसूनम्",
        "flower / fresh blossom ('newly brought forth')"
      ],
      [
        "सूनुः",
        "son (e.g. पाण्डुसूनुः, अञ्जनीसूनुः Hanumān)"
      ],
      [
        "सूता / सूतिका",
        "mother who has newly given birth"
      ]
    ]
  },
  {
    "dhatu": "षूङ्",
    "lat": "सूयते",
    "gana": 4,
    "pada": "A",
    "quote": "\"मयाध्यक्षेण प्रकृतिः सूयते सचराचरम्।\" (श्रीमद्भगवद्गीता ९.१०) (पाणिनीयसूत्रे 'स्वरतिसूतिसूयतिधूञूदितो वा' ७.२.४४ वेट्; दिवादिः आत्मनेपदी — सूयते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "The Veṭ Gaṇa 4A (Divādi) entry of षूङ् (`सूयते` — sūyate, 'gives birth to, brings forth the cosmos'), immortalized in Bhagavad Gītā 9.10: 'Under My supervision, Prakṛti brings forth (sūyate) the entire universe of moving and unmoving beings!'",
    "words": [
      [
        "सूयमानः",
        "bringing forth / generating (śānac participle)"
      ],
      [
        "प्रसूतः",
        "born / produced / sprung forth"
      ]
    ]
  },
  {
    "dhatu": "षू",
    "lat": "सुवति",
    "gana": 6,
    "pada": "P",
    "quote": "\"तत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि।\" (ऋग्वेदः ३.६२.१० — गायत्रीमन्त्रः) (माधवीयधातुवृत्तौ — \"षू प्रेरणे तुदादिः परस्मैपदी अनिट् — सुवति; सुवति प्रेरयति विश्वमिति सविता सूर्यः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda (Gāyatrī) · Nirukta · Mādhavīya Dhātuvṛtti",
    "trans": "Distinct from `षूङ्` (2A/4A 'gives birth'), this aniṭ Gaṇa 6P root `सुवति` (suvati) means to impel, vivify, inspire, and set in motion! Yāska's Nirukta derives सविता (Savitṛ — the Divine Solar Creator invoked in the Gāyatrī Mantra, 'He who impels and illuminates all creation') and सावित्री directly from this root.",
    "words": [
      [
        "सविता (सवितृ)",
        "the Divine Vivifier / Solar Deity of the Gāyatrī Mantra"
      ],
      [
        "सावित्री",
        "the sacred Gāyatrī Mantra / devoted Princess Sāvitrī (Mahābhārata)"
      ],
      [
        "प्रसवः / सवः",
        "impelling / Vedic consecration / Soma rite (e.g. राजसूयः)"
      ]
    ]
  },
  {
    "dhatu": "षूद",
    "lat": "सूदते / सूदयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"पूजार्हावरिसूदन।\" (श्रीमद्भगवद्गीता २.४) तथा च गीतायाम् १.३५ — \"मधुसूदन\" (माधवीयधातुवृत्तौ — \"षूद क्षरणे भ्वादिः आत्मनेपदी सेट् — सूदते; चुरादौ सूदयति = हिनस्ति; मधुं दैत्यं सूदितवानिति मधुसूदनः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to pour out, season/cook, or vanquish/slay (`सूदते` 1A / `सूदयति` 10P, seṭ), this root creates two of Arjuna's favorite addresses to Lord Kṛṣṇa in the Bhagavad Gītā: मधुसूदनः ('Slayer of the demon Madhu', Gītā 1.35, 2.1) and अरिसूदनः ('Vanquisher of foes', Gītā 2.4), plus सूदः (royal chef/cook).",
    "words": [
      [
        "मधुसूदनः",
        "Lord Kṛṣṇa / Viṣṇu ('Vanquisher of the demon Madhu' — Gītā 1.35, 2.1)"
      ],
      [
        "अरिसूदनः",
        "destroyer of enemies (Gītā 2.4)"
      ],
      [
        "सूदः / सूदशास्त्रम्",
        "master cook / classical culinary science"
      ]
    ]
  },
  {
    "dhatu": "ष्ठिवु",
    "lat": "ष्ठीवति / ष्ठीव्यति",
    "gana": 1,
    "pada": "P",
    "quote": "\"ष्ठीवति निरसने\" (पाणिनीयसूत्रे 'ष्ठिवुक्लमुचमां शिति' ७.३.७५ — दीर्घे ष्ठीवति, दिवादौ ष्ठीव्यति; 'छ्वोः शूडनुनासिके च' ६.४.१९ क्तप्रत्यये ष्ठ्यूतः, निष्ठ्यूतः; भ्वादिः परस्मैपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Lengthening इ to ई before śit suffixes by Pāṇini 7.3.75 (`ष्ठीवति` 1P / `ष्ठीव्यति` 4P, 'spits, ejects'; kta `ष्ठ्यूतः / निष्ठ्यूतः` by 6.4.19), this root is a rare Pāṇinian case that retains initial `ष्ठ` even in classical forms (as noted in Kāśikā on 6.1.64).",
    "words": [
      [
        "ष्ठीवनम् / निष्ठीवनम्",
        "spitting / expectoration"
      ],
      [
        "निष्ठ्यूतः",
        "spit out / ejected (Pāṇini 6.4.19)"
      ]
    ]
  },
  {
    "dhatu": "ष्ठा",
    "lat": "तिष्ठति",
    "gana": 1,
    "pada": "P",
    "quote": "\"ईश्वरः सर्वभूतानां हृद्देशेऽर्जुन तिष्ठति।\" (श्रीमद्भगवद्गीता १८.६१) तथा च गीतायाम् २.५४ — \"स्थितप्रज्ञस्य का भाषा\" (पाणिनीयसूत्रे 'पाघ्राध्मास्था...' ७.३.७८ शिति तिष्ठादेशः — तिष्ठति; 'समवप्रविभ्यः स्थः' १.३.२२ आत्मनेपदे प्रतिष्ठते, अवतिष्ठते; षोपदेशात् ८.३.६५ अनुतिष्ठति, अनुष्ठानम्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the grandest architectural roots of Sanskrit (`तिष्ठति` by Pāṇini 7.3.78; Ātmanepada after सम्/अव/प्र/वि by 1.3.22 → `प्रतिष्ठते`, `अवतिष्ठते`; flips back to `ष्ठ` after इ/उ by 8.3.65 → `अधिष्ठानम्`, `अनुष्ठानम्`, `प्रतिष्ठा`!). Anchors Bhagavad Gītā 2.54 (`स्थितप्रज्ञः`) and 18.61 ('The Supreme Lord abides [tiṣṭhati] in the heart of all beings!').",
    "words": [
      [
        "स्थितिः / स्थितप्रज्ञः",
        "state / stability / cosmic preservation · sage of steady wisdom (Gītā 2.54)"
      ],
      [
        "स्थानम् / संस्थानम्",
        "place / sacred abode / institution"
      ],
      [
        "प्रतिष्ठा / अधिष्ठानम्",
        "firm foundation / temple consecration (प्राणप्रतिष्ठा) · substratum (Gītā 18.14)"
      ],
      [
        "अनुष्ठानम् / प्रस्थानम्",
        "dedicated spiritual practice (षत्व 8.3.65) · setting forth (प्रस्थानत्रयी)"
      ],
      [
        "आस्था / व्यवस्था",
        "deep faith / commitment · orderly arrangement / system"
      ],
      [
        "अवस्था",
        "condition / state of consciousness (जाग्रत्, स्वप्न, सुषुप्ति)"
      ]
    ]
  },
  {
    "dhatu": "ष्णिह",
    "lat": "स्निह्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"पितरि स्निह्यति पुत्रः\" (पाणिनीयसूत्रे 'रधादिभ्यश्च' ७.२.४५ वेट् — स्नेहिता/स्नेग्धा/स्नेढा; 'वा द्रुहमुहष्णुहष्णिहाम्' ८.२.३३ — क्तप्रत्यये स्निग्धः; दिवादिः परस्मैपदी — स्निह्यति; सप्तम्यन्तं विषये)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A Radhādi Gaṇa 4P Veṭ षोपदेश root meaning to love affectionately, feel tender attachment, or be smooth/unctuous (`स्निह्यति` — snihyati, governing Locative of the beloved; kta `स्निग्धः` by Pāṇini 8.2.33). Yields स्नेहः (warm affection AND nourishing oil/ghee in Āyurveda!) and स्निग्धः (affectionate / smooth & wholesome — Gītā 17.8 on sāttvic food).",
    "words": [
      [
        "स्नेहः / सस्नेहम्",
        "warm affection / love / nourishing oil (Āyurveda) · affectionately"
      ],
      [
        "स्निग्धः",
        "affectionate / smooth / nourishing & wholesome (Gītā 17.8)"
      ],
      [
        "निस्नेहः / निःस्नेहः",
        "dry / devoid of affection (Gītā 2.57: अनभिस्नेहः)"
      ]
    ]
  },
  {
    "dhatu": "ष्मिङ्",
    "lat": "स्मयते",
    "gana": 1,
    "pada": "A",
    "quote": "\"ततः स विस्मयाविष्टो हृष्टरोमा धनञ्जयः।\" (श्रीमद्भगवद्गीता ११.१४) (माधवीयधातुवृत्तौ — \"ष्मिङ् ईषद्धसने भ्वादिः आत्मनेपदी अनिट् — स्मयते; विपूर्वः विस्मयते = आश्चर्यं गच्छति; क्तप्रत्यये स्मितः, विस्मितः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1A षोपदेश root meaning to smile gently (`स्मयते` — smayate) or marvel in awe (`विस्मयते` — vismayate). Immortalized in Bhagavad Gītā 11.14 when Arjuna beholds the Cosmic Form (`विस्मयाविष्टः` — 'filled with boundless wonder') and gives स्मितम् / मन्दस्मितम् (serene smile) and विस्मयः (the foundational bhāva of Adbhuta-rasa in Nāṭyaśāstra).",
    "words": [
      [
        "स्मितम् / मन्दस्मितम्",
        "gentle serene smile"
      ],
      [
        "विस्मयः",
        "awe / wonder / astonishment (Gītā 11.14, 18.77; Adbhuta-rasa)"
      ],
      [
        "विस्मितः",
        "amazed / filled with wonder"
      ],
      [
        "सुस्मितः / स्मेरः",
        "sweetly smiling / blooming"
      ]
    ]
  },
  {
    "dhatu": "ष्वञ्ज",
    "lat": "स्वजते",
    "gana": 1,
    "pada": "A",
    "quote": "\"परिष्वजते सखायम्\" (वाल्मीकिरामायणे भरतमिलापे) (पाणिनीयसूत्रे 'दंशसञ्जस्वञ्जां शपि' ६.४.२५ नलोपे स्वजते; 'उपसर्गात्सुनोति... स्वञ्जाम्' ८.३.६५ — परिष्वजते, परिष्वङ्गः; भ्वादिः आत्मनेपदी अनिट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1A षोपदेश root dropping its nasal before śap (Pāṇini 6.4.25 → `स्वजते`, 'embraces warmly, clasps to the heart') and reverting to `ष` after परि (8.3.65 → `परिष्वजते`, `परिष्वङ्गः`). Immortalized in the tearful reunion embrace of Śrī Rāma and Bharata in the Vālmīki Rāmāyaṇa.",
    "words": [
      [
        "परिष्वङ्गः",
        "warm heartfelt embrace (षत्व by Pāṇini 8.3.65)"
      ],
      [
        "परिष्वक्तः / स्वक्तः",
        "embraced / clasped affectionately"
      ]
    ]
  },
  {
    "dhatu": "ञिष्वप",
    "lat": "स्वपिति",
    "gana": 2,
    "pada": "P",
    "quote": "\"यत्र सुप्तो न कञ्चन कामं कामयते न कञ्चन स्वप्नं पश्यति तत्सुषुप्तम्।\" (माण्डूक्योपनिषत् ५) (पाणिनीयसूत्रे 'रुदादिभ्यः सार्वधातुके' ७.२.७६ — स्वपिति, स्वपितः, स्वपन्ति; 'वचिस्वपियजादीनां किति' ६.१.१५ सम्प्रसारणे सुप्तः, सुषुप्तिः; अदादिः अनिट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Māṇḍūkya Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the five Rudādi Gaṇa 2P roots taking iṭ by Pāṇini 7.2.76 (`स्वपिति` — svapiti, 'sleeps, slumbers') and undergoing samprasāraṇa by 6.1.15 (`सुप्तः`, `सुषुप्तिः` with `षत्व`!). Defines two of the three empirical states of consciousness in Māṇḍūkya Upaniṣad 4–5: स्वप्नः (dreaming) and सुषुप्तिः (dreamless deep sleep).",
    "words": [
      [
        "स्वप्नः",
        "dream / dreaming state of consciousness (Māṇḍūkya 4)"
      ],
      [
        "सुषुप्तिः / सुषुप्तम्",
        "deep dreamless sleep (Māṇḍūkya 5 — षत्व from ञिष्वप)"
      ],
      [
        "सुप्तः / प्रसुप्तः",
        "asleep / dormant (Gītā 6.16: नातिस्वप्नशीलस्य)"
      ],
      [
        "स्वापः / स्वापनम्",
        "sleep / lulling to sleep (e.g. प्रस्वापनास्त्रम्)"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "शक": "शकॢ",
    "शङ्क": "शकि",
    "शद": "शदॢ",
    "शम": "शमु",
    "शंस": "शंसु",
    "शास": "शासु",
    "शिष": "शिषॢ",
    "शी": "शीङ्",
    "श्च्युत": "श्च्युतिर्",
    "श्रम": "श्रमु",
    "श्रि": "श्रिञ्",
    "श्लाघ": "श्लाघृ",
    "श्वि": "टुओश्वि",
    "सञ्ज": "षञ्ज",
    "सद": "षदॢ",
    "षद": "षदॢ",
    "सनु": "षनु",
    "सन": "षनु",
    "सह": "षह",
    "सिच": "षिच",
    "सिध": "षिधु",
    "षिध": "षिधु",
    "सिव": "षिवु",
    "सुञ्": "षुञ्",
    "सूद": "षूद",
    "स्था": "ष्ठा",
    "स्निह": "ष्णिह",
    "स्मिङ्": "ष्मिङ्",
    "स्मि": "ष्मिङ्",
    "स्वञ्ज": "ष्वञ्ज",
    "स्वप": "ञिष्वप",
    "ष्वप": "ञिष्वप",
}

NO_PREFIX_STRIP = {"डुल", "टुबि"}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_23_sha_ssa.py")


def strip_it(s: str) -> str:
    """Strip Pāṇinian it-markers while keeping श distinct from ष/स and normalizing षोपदेश clusters."""
    s = (s or "").strip()
    s = ALIAS_MAP.get(s, s)
    s = re.sub(r"\s*\([^)]*\)", "", s).strip()
    if s not in NO_PREFIX_STRIP:
        s = re.sub(r"^(?:टुओ|टु|डु|ञि|ओ|ई)(?=[क-ह])", "", s)
    s = re.sub(r"(?:िर्|िङ्|ऊष्|ूष्|उष्|ुष्|ष्|ञ्|ङ्|ण्|क्|प्|ट्|ॢ)$", "", s)
    s = re.sub(r"्$", "", s)
    # Normalize Pāṇinian षोपदेश initial clusters (ष -> स, ष्ठ -> स्थ, ष्ण -> स्न) WITHOUT collapsing श!
    if s.startswith("ष्ठ"):
        s = "स्थ" + s[3:]
    elif s.startswith("ष्ण"):
        s = "स्न" + s[3:]
    elif s.startswith("ष"):
        s = "स" + s[1:]
    s = s.replace("ण", "न")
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
    (bdir / "batch_23_sha_ssa.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v23";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 23 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 23: enrich sak -> svap (52 core Dhatus with Dhatuvrtti, Sastra quotes & 172 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
