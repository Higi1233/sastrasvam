#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 21 Alphabetical Enrichment (र → लोचृ · Completing र–ल)
=========================================================================
Enriches 50 core Pāṇinian dhātus covering the entire र–ल section
(रक्ष → लोचृ, including रञ्ज, रध, रभ, रमु, राजृ, राध, रिचिर्, रुच, रुजो,
रुदिर्, रुधिर्, रुह, लक्ष, लग, लघि, ओलस्जी, डुलभष्, लष, लिख, लिप, लिह,
ली 9P & लीङ् 4A, लुपॢ, लुभ, लूञ्, लोकृ, लोचृ) with Mādhavīya Dhātuvṛtti,
Pāṇini Aṣṭādhyāyī, Bhagavad Gītā, Śrīmad Bhāgavatam, Vālmīki Rāmāyaṇa,
Mahābhārata, Upaniṣads, Yoga Sūtra, Manu Smṛti, Caraka Saṁhitā, and Ṛgveda
citations plus 184 intricate derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Homonym-safe & vowel-length-safe matching with used-ID collision guard
  (keeps ली 9P != लीङ् 4A, लुपॢ != लुभ != लूञ्, रु != रुच != रुजो != रुदिर् != रुधिर् != रुष != रुह,
  रध != राध, रट != रण != रभ != रमु != रस != रह).
- Archives batch to batches/batch_21_ra_la.json.
- Bumps sw.js cache to sastrasvam-v21.

Usage (inside C:\sastrasvam):
  py .\apply_batch_21_ra_la.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "रक्ष",
    "lat": "रक्षति",
    "gana": 1,
    "pada": "P",
    "quote": "\"धर्मो रक्षति रक्षितः।\" (मनुस्मृतिः ८.१५) तथा च वाल्मीकिरामायणे — \"रक्षति लोकान् राघवः\" (माधवीयधातुवृत्तौ — \"रक्ष पालने भ्वादिः परस्मैपदी सेट् — रक्षति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Manu Smṛti · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "The universal Sanskrit verb for protecting, guarding, and preserving (`रक्षति` — rakṣati, Gaṇa 1P seṭ), immortalized in the timeless maxim of Manu Smṛti 8.15: 'Dharma protects (rakṣati) those who protect (rakṣitaḥ) Dharma!' Yields रक्षा, रक्षकः, संरक्षणम्, and रक्षाबन्धनम्.",
    "words": [
      [
        "रक्षा / रक्षणम्",
        "protection / guarding / sacred protective thread (रक्षाबन्धनम्)"
      ],
      [
        "रक्षकः",
        "protector / savior / guardian"
      ],
      [
        "संरक्षणम्",
        "conservation / safeguarding / preservation"
      ],
      [
        "रक्षितः / सुरक्षितः",
        "protected / safe / well-guarded"
      ],
      [
        "राक्षसः",
        "demon / night-prowling rākṣasa (Gītā 17.4)"
      ]
    ]
  },
  {
    "dhatu": "रच",
    "lat": "रचयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"काव्यं रचयति कविः\" (माधवीयधातुवृत्तौ — \"रच प्रतियत्ने चुरादिः कथादिः परस्मैपदी सेट् — रचयति; प्रतियत्नः संस्करणं निर्माणं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Kāvya Tradition",
    "trans": "Belonging to the kathādi subgroup of Gaṇa 10 (no vṛddhi: `रचयति` — racayati, 'composes, arranges, fashions artfully'), this root is the standard colophon verb across Sanskrit literature (`श्रीव्यासविरचितम्`, `कालिदासविरचितम्`), yielding रचना (composition/creation) and संरचना (structure).",
    "words": [
      [
        "रचना",
        "composition / literary creation / artistic arrangement"
      ],
      [
        "विरचितः / रचितः",
        "composed / authored / crafted (standard colophon term)"
      ],
      [
        "संरचना",
        "structure / architecture / design"
      ],
      [
        "रचयिता",
        "author / creator / composer"
      ]
    ]
  },
  {
    "dhatu": "रञ्ज",
    "lat": "रजति / रज्यते",
    "gana": 1,
    "pada": "U",
    "quote": "\"इन्द्रियस्येन्द्रियस्यार्थे रागद्वेषौ व्यवस्थितौ।\" (श्रीमद्भगवद्गीता ३.३४) तथा च गीतायाम् ६.३५ — \"अभ्यासेन तु कौन्तेय वैराग्येण च गृह्यते।\" (पाणिनीयसूत्रे 'दंशसञ्जस्वञ्जां शपि' / 'रञ्जेश्च' ६.४.२६ — नलोपे रजति, दिवादौ रज्यति; क्तप्रत्यये रक्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "Dropping its nasal before śap/śyan by Pāṇini 6.4.26 (`रजति / रज्यते` — 'colors, dyes, delights, grows attached'; kta रक्तः), this root gives रागः (both musical rāga 'that which colors the mind with beauty' and worldly passion/attachment, Gītā 3.34), अनुरागः (deep devotional love), and वैराग्यम् (detachment, Gītā 6.35).",
    "words": [
      [
        "रागः",
        "attachment / passion (Gītā 3.34) · classical Indian musical rāga"
      ],
      [
        "अनुरागः",
        "deep affectionate devotion / love"
      ],
      [
        "वैराग्यम्",
        "dispassion / spiritual detachment (Gītā 6.35, Yoga Sūtra 1.12)"
      ],
      [
        "रञ्जनम् / मनोरञ्जनम्",
        "delighting / coloring / entertainment"
      ],
      [
        "रक्तः / अनुरक्तः",
        "red / colored / deeply devoted"
      ]
    ]
  },
  {
    "dhatu": "रट",
    "lat": "रटति",
    "gana": 1,
    "pada": "P",
    "quote": "\"हरिनाम रटति भक्तः\" (भक्तिपरम्परायाम् / माधवीयधातुवृत्तौ — \"रट परिभाषणे भ्वादिः परस्मैपदी सेट् — रटति; परिभाषणमुच्चैरुच्चारणम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to call out loudly, resound, or chant repeatedly (`रटति` — raṭati, Gaṇa 1P seṭ), this root yields रटनम् (loud recitation / repeated chanting — ancestor of Hindi 'raṭnā') and आराटः (loud cry/proclamation).",
    "words": [
      [
        "रटनम् / रटितम्",
        "loud chanting / repeated recitation / resounding"
      ],
      [
        "आराटः",
        "loud cry / shout"
      ]
    ]
  },
  {
    "dhatu": "रण",
    "lat": "रणति",
    "gana": 1,
    "pada": "P",
    "quote": "\"हत्वा वा प्राप्स्यसि स्वर्गं जित्वा वा भोक्ष्यसे महीम्\" / \"रणे\" (श्रीमद्भगवद्गीता १.३५, २.३५) (माधवीयधातुवृत्तौ — \"रण शब्दे भ्वादिः परस्मैपदी सेट् — रणति; रणः = सङ्ग्रामः शब्दश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to sound, ring, or clash loudly (`रणति` — raṇati, Gaṇa 1P seṭ), this root yields रणः / रणम् (battle, war-field — 'where weapons ring and clash', Bhagavad Gītā 2.35 `भयाद्रणादुपरतम्`), रणभूमिः (battlefield), and रणत् (ringing/tinkling).",
    "words": [
      [
        "रणः / रणम्",
        "battle / combat / clashing sound (Gītā 2.35)"
      ],
      [
        "रणभूमिः / रणक्षेत्रम्",
        "battlefield"
      ],
      [
        "रणधीरः / रणवीरः",
        "steadfast hero in battle"
      ]
    ]
  },
  {
    "dhatu": "रध",
    "lat": "रध्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"रध्यति हिनस्ति पचति वा\" (पाणिनीयसूत्रे 'रधादिभ्यश्च' ७.२.४५ — रधादिगणस्यादिधातुः वेट्, रधिता/रद्धा; 'रधिजभोरचि' ७.१.६१ अजादौ नुमागमः — रन्धयति, रन्ध्रम्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The eponymous lead root of the 8-root Radhādi subgroup (Pāṇini 7.2.45, optional iṭ → Veṭ) and cited in 7.1.61 for inserting a nasal before vowel-initial suffixes (`रन्धयति` — 'cooks, prepares, subdues, injures'). Gives रन्ध्रम् (opening/aperture/weak point, as in `छिद्रान्वेषणम्`/`रन्ध्रान्वेषी`).",
    "words": [
      [
        "रन्ध्रम्",
        "aperture / cavity / loophole / flaw"
      ],
      [
        "रन्धनम्",
        "cooking / preparing food / subduing"
      ],
      [
        "रधादिः",
        "the 8-root Divādi Veṭ subgroup headed by रध (Pāṇini 7.2.45)"
      ]
    ]
  },
  {
    "dhatu": "रभ",
    "lat": "रभते",
    "gana": 1,
    "pada": "A",
    "quote": "\"न कर्मणामनारम्भान्नैष्कर्म्यं पुरुषोऽश्नुते।\" (श्रीमद्भगवद्गीता ३.४) (पाणिनीयसूत्रे 'रभेरशब्लिटोः' ७.१.६३ नुमागमः — आरम्भः, आरम्भते; क्तप्रत्यये आरब्धः, प्रारब्धम्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1A root (`रभते` — 'undertakes eagerly, begins'; inserts nasal before vowel suffixes outside śap/Liṭ by Pāṇini 7.1.63 → `आरम्भः`, kta `आरब्धः`). Anchors Bhagavad Gītā 3.4 ('Not by abstaining from action [anārambhāt] does one reach freedom from karma') and Vedānta's crucial doctrine of प्रारब्धकर्म (karma already set in motion for this life).",
    "words": [
      [
        "आरम्भः / प्रारम्भः",
        "beginning / commencement / undertaking (Gītā 3.4, 14.12)"
      ],
      [
        "प्रारब्धम् (प्रारब्धकर्म)",
        "activated karma bearing fruit in the present life (Vedānta)"
      ],
      [
        "संरम्भः",
        "vehement energy / agitation / wrathful zeal"
      ],
      [
        "रभसः",
        "impetuous speed / joy / eagerness"
      ]
    ]
  },
  {
    "dhatu": "रमु",
    "lat": "रमते",
    "gana": 1,
    "pada": "A",
    "quote": "\"रमन्ते योगिनोऽनन्ते नित्यानन्दे चिदात्मनि। इति रामपदेनासौ परं ब्रह्माभिधीयते॥\" (पद्मपुराणम्) तथा च श्रीमद्भगवद्गीतायाम् १०.९ — \"तुष्यन्ति च रमन्ति च।\" (पाणिनीयसूत्रे 'व्याङ्परिभ्यो रमः' १.३.८३ — वि-आङ्-परिपूर्वे परस्मैपदम् विरमति; क्तप्रत्यये रतः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Padma Purāṇa · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the most sacred roots in Indian culture (`रमते` — ramate, 'delights in, sports joyfully'; switches to Parasmaipada after वि/आङ्/परि by Pāṇini 1.3.83 → `विरमति` 'ceases/rests'). Padma Purāṇa derives the supreme Name रामः (Śrī Rāma) directly from रमु: 'He in whom the yogīs eternally delight (ramante)!'",
    "words": [
      [
        "रामः",
        "Lord Śrī Rāma — the Supreme Delight of yogīs and devotees (Padma Purāṇa)"
      ],
      [
        "रतिः / आत्मरतिः",
        "delight / loving attachment / delighting in the Self (Gītā 3.17)"
      ],
      [
        "विरामः / विरतिः",
        "pause / cessation / peaceful detachment (वि + रमु)"
      ],
      [
        "आरामः",
        "pleasure-garden / grove / restful comfort"
      ],
      [
        "रमणीयः / रम्यः",
        "charming / delightful / enchanting"
      ]
    ]
  },
  {
    "dhatu": "रस",
    "lat": "रसति / रसयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"रसो वै सः। रसं ह्येवायं लब्ध्वानन्दी भवति।\" (तैत्तिरीयोपनिषत् २.७.१) तथा च श्रीमद्भगवद्गीतायाम् ७.८ — \"रसोऽहमप्सु कौन्तेय\" (माधवीयधातुवृत्तौ — \"रस शब्दे भ्वादिः रसति; आस्वादनस्नेहनयोः चुरादिः कथादिः — रसयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Taittirīya Upaniṣad · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "In Gaṇa 1P (`रसति` — 'resounds, roars') and Gaṇa 10P kathādi (`रसयति` — 'tastes, savors, relishes'), this root crowns both Vedānta (Taittirīya Upaniṣad 2.7.1: 'He indeed is pure Rasa [raso vai saḥ]; attaining this Rasa, one becomes blissful!') and Indian aesthetics (Bharata's Rasa-śāstra & Bhakti-rasa).",
    "words": [
      [
        "रसः",
        "essence / spiritual nectar / taste / aesthetic Rasa (Taittirīya 2.7.1, Gītā 7.8)"
      ],
      [
        "रसिकः / सरसः",
        "connoisseur of Rasa (Bhāgavatam 1.1.3) · juicy / eloquent / soulful"
      ],
      [
        "रसना",
        "tongue / faculty of taste"
      ],
      [
        "रसायनम्",
        "rejuvenating Āyurvedic elixir / chemistry"
      ],
      [
        "नीरसः",
        "dry / flavorless / lacking aesthetic sensitivity"
      ]
    ]
  },
  {
    "dhatu": "रह",
    "lat": "रहति / रहयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"योगी युञ्जीत सततमात्मानं रहसि स्थितः।\" (श्रीमद्भगवद्गीता ६.१०) (माधवीयधातुवृत्तौ — \"रह त्यागे भ्वादिः — रहति; चुरादौ कथादिः रहयति; रहसि = एकान्ते, रहितः = वियुक्तः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to leave behind, forsake, or withdraw into solitude (`रहति` 1P / `रहयति` 10P), this root yields रहसि ('in quiet solitude' — Bhagavad Gītā 6.10), रहस्यम् (sacred mystery/secret — Gītā 4.3 `रहस्यं ह्येतदुत्तमम्`), विरहः (loving separation), and रहितः (free from / devoid of).",
    "words": [
      [
        "रहस्यम्",
        "sacred mystery / esoteric secret (Gītā 4.3)"
      ],
      [
        "रहः / रहसि",
        "solitude / in a secluded place (Gītā 6.10)"
      ],
      [
        "विरहः",
        "separation from the beloved (central to Bhakti-rasa)"
      ],
      [
        "रहितः",
        "devoid of / free from (e.g. दोषरहितः)"
      ]
    ]
  },
  {
    "dhatu": "रा",
    "lat": "राति",
    "gana": 2,
    "pada": "P",
    "quote": "\"राति ददाति धनम्\" (ऋग्वेदे बहुशः — \"रास्व नः\") (माधवीयधातुवृत्तौ — \"रा दाने अदादिः परस्मैपदी अनिट् — राति, रातः, रान्ति; रातिः = दानं मित्रं च, रत्नम् = मणिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "An ancient aniṭ Gaṇa 2P Vedic root meaning to grant, bestow generously, or yield (`राति` — rāti), heard across the Ṛgveda (`रास्व` — 'bestow upon us!'); yields रातिः (gift/generosity), अरातिः (enemy — 'non-giver/withholder'), and रयः / रायः (wealth/treasure).",
    "words": [
      [
        "रातिः",
        "gift / generosity / friend"
      ],
      [
        "अरातिः",
        "adversary / foe ('one who withholds goodwill')"
      ],
      [
        "रैः (रयिः)",
        "wealth / treasure (Praśna Upaniṣad 1.4: रयिं च प्राणं च)"
      ]
    ]
  },
  {
    "dhatu": "राजृ",
    "lat": "राजति / राजते",
    "gana": 1,
    "pada": "U",
    "quote": "\"राजविद्या राजगुह्यं पवित्रमिदमुत्तमम्।\" (श्रीमद्भगवद्गीता ९.२) (माधवीयधातुवृत्तौ — \"राजृ दीप्तौ भ्वादिः उभयपदी सेट् — राजति, राजते; लिटि विकल्पे रेजे / रराज ६.४.१२५; राजते दीप्यते इति राजा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "A seṭ Gaṇa 1U root meaning to shine forth regally, excel, or rule (`राजति / राजते`; Liṭ `रेजे / रराज` by Pāṇini 6.4.125). Gives राजा (king — 'he who shines with Dharma and delights citizens'), राज्यम् (kingdom), राजविद्या (sovereign wisdom, Gītā 9.2), विराजते (shines gloriously), and स्वराज्यम् (self-mastery).",
    "words": [
      [
        "राजा (राजन्) / महाराजः",
        "king / sovereign / emperor"
      ],
      [
        "राज्यम् / स्वराज्यम्",
        "kingdom / sovereignty / spiritual self-rule"
      ],
      [
        "राजर्षिः",
        "royal sage (e.g. Janaka, Viśvāmitra — Gītā 4.2, 9.33)"
      ],
      [
        "विराजमानः / विराजितः",
        "shining forth splendidly / presiding gloriously"
      ],
      [
        "विराट्",
        "the Cosmic Form / universal manifestation (वि + राजृ)"
      ]
    ]
  },
  {
    "dhatu": "राध",
    "lat": "राध्यति / राध्नोति",
    "gana": 4,
    "pada": "P",
    "quote": "\"आराधनानां सर्वेषां विष्णोराराधनं परम्।\" (पद्मपुराणम्) तथा च देवीभागवते — \"आराधिता श्रीकृष्णेन इति राधा\" (माधवीयधातुवृत्तौ — \"राध संसिद्धौ स्वादिः राध्नोति, दिवादिः राध्यति अनिट्; 'अपराध्यति' = दोषं करोति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Padma Purāṇa · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ root in Gaṇa 4P (`राध्यति`) and Gaṇa 5P (`राध्नोति`, 'accomplishes, succeeds, propitiates, worships deeply'; governs Dative in astrology/propitiation by Pāṇini 1.4.39 `राधीक्ष्योर्यस्य विप्रश्नः`). Gives आराधना (devotional worship), श्रीराधा (the supreme personification of devotion), and अपराधः (offense/missing the mark).",
    "words": [
      [
        "आराधना / आराधनम्",
        "devotional worship / propitiation"
      ],
      [
        "राधा",
        "Śrī Rādhā — supreme embodiment of selfless devotion (आराधिका)"
      ],
      [
        "अपराधः",
        "offense / transgression / fault (अप + राध)"
      ],
      [
        "राद्धान्तः",
        "established philosophical conclusion (synonym of सिद्धान्तः)"
      ]
    ]
  },
  {
    "dhatu": "रिचिर्",
    "lat": "रिणक्ति / रिङ्क्ते",
    "gana": 7,
    "pada": "U",
    "quote": "\"रिणक्ति / अतिरिच्यते\" (माधवीयधातुवृत्तौ — \"रिचिर् विरेचने रुधादिः उभयपदी अनिट् — रिणक्ति, रिङ्क्ते; क्तप्रत्यये रिक्तः; अतिरिच्यते = अधिको भवति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Yoga & Āyurveda · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 7U (Rudhādi) root inserting śnam (`रिणक्ति / रिङ्क्ते` — 'empties, purges, leaves behind, surpasses'; kta रिक्तः). Gives रिक्तः (empty), अतिरिक्तः (additional/surpassing), रेचकः (exhalation in Prāṇāyāma), विरेचनम् (purgation therapy in Pañcakarma), and रिक्थम् (inherited estate).",
    "words": [
      [
        "रिक्तः / रिक्तहस्तः",
        "empty / vacant / empty-handed"
      ],
      [
        "अतिरिक्तः",
        "additional / extra / surpassing"
      ],
      [
        "रेचकः",
        "controlled exhalation in Prāṇāyāma (paired with पूरक & कुम्भक)"
      ],
      [
        "विरेचनम्",
        "therapeutic purgation (one of the 5 Pañcakarma therapies in Āyurveda)"
      ],
      [
        "रिक्थम्",
        "inherited property / legacy (Dharmaśāstra)"
      ]
    ]
  },
  {
    "dhatu": "रिफ",
    "lat": "रिफति",
    "gana": 6,
    "pada": "P",
    "quote": "\"रिफति कत्थने युद्धे निन्दायां च\" (माधवीयधातुवृत्तौ — \"रिफ कत्थनयुद्धनिन्दाहिंसादानेषु तुदादिः परस्मैपदी सेट् — रिफति; रेफः = रकारः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇinian Vyākaraṇa · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 6P seṭ root (`रिफति` — riphati, 'snarls, boasts, fights, censures'), famous throughout Sanskrit grammar and phonetics as the source of रेफः (rephaḥ — the unique traditional name for the consonant `र्`, since `र्` is never called *रकार by Kātyāyana's vārttika `रादिफः`).",
    "words": [
      [
        "रेफः",
        "the consonant sound 'r' (र्) in Pāṇinian Vyākaraṇa and Śikṣā"
      ],
      [
        "रेफितः",
        "containing a repha (र्)"
      ]
    ]
  },
  {
    "dhatu": "रिष",
    "lat": "रिष्यति / रेषति",
    "gana": 4,
    "pada": "P",
    "quote": "\"मा नस्तोके तनये मा न आयुषि... रीरिषः।\" (ऋग्वेदः १.११४.८ — रुद्रसूक्तम्) (माधवीयधातुवृत्तौ — \"रिष हिंसायां दिवादौ रिष्यति, भ्वादौ रेषति सेट्; अरिष्टः = अकल्याणम् / सुरक्षितश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to suffer harm or injure (`रिष्यति` 4P / `रेषति` 1P), echoed in the ancient Ṛgvedic Rudra prayer (`मा रीरिषः` — 'Do not harm our children or lifespan!'). Yields अरिष्टः (unharmed/safe, also ill omen, soapberry tree, and fermented Āyurvedic tonic like Aśokāriṣṭa).",
    "words": [
      [
        "अरिष्टम् / अरिष्टः",
        "uninjured / misfortune or omen / fermented Āyurvedic herbal wine"
      ],
      [
        "रिष्टिः",
        "injury / double-edged sword"
      ]
    ]
  },
  {
    "dhatu": "रीङ्",
    "lat": "रीयते / रिणाति",
    "gana": 4,
    "pada": "A",
    "quote": "\"रीतिरात्मा काव्यस्य।\" (वामनस्य काव्यालङ्कारसूत्रम् १.२.६) (माधवीयधातुवृत्तौ — \"रीङ् स्रवणे दिवादिः आत्मनेपदी अनिट् — रीयते; क्र्यादौ री गतिरेषणयोः — रिणाति; रीतिः = मार्गः शैली च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Kāvyālaṅkāra Sūtra (Vāmana) · Mādhavīya Dhātuvṛtti",
    "trans": "In Gaṇa 4A (`रीयते` — 'flows, drips, oozes') and Gaṇa 9P (`रिणाति` — 'flows/moves'), this root gives the celebrated Sanskrit word रीतिः (method, custom, flowing literary style — immortalized by Ācārya Vāmana as `रीतिरात्मा काव्यस्य`, 'Style is the soul of poetry!').",
    "words": [
      [
        "रीतिः",
        "custom / method / flowing poetic style (Vāmana's Rīti school)"
      ],
      [
        "रीतिरिवाजः / सुरीतिः",
        "established tradition / noble way of conduct"
      ]
    ]
  },
  {
    "dhatu": "रु",
    "lat": "रौति / रवीति",
    "gana": 2,
    "pada": "P",
    "quote": "\"रौति कोकिलो वसन्ते\" (पाणिनीयसूत्रे 'तुस्तुशम्यमः सार्वधातुके' ७.३.८९ — ईडागमे रवीति, पक्षे रौति; अदादिः परस्मैपदी सेट्; रवः = ध्वनिः, रावणः = लोकरावणः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 2P seṭ root taking vṛddhi (`रौति`) or optional ईट्-augment (`रवीति`, Pāṇini 7.3.89) in the sense of crying aloud, humming, roaring, or singing. Yields रवः (sound/song of birds), भैरवः, and रावणः ('he who made the worlds cry out', Rāmāyaṇa Uttarakāṇḍa).",
    "words": [
      [
        "रवः / आरवः",
        "cry / sweet song of birds / roar / resonant sound"
      ],
      [
        "रावणः",
        "Rāvaṇa ('causing the worlds to cry out' — causative of रु)"
      ],
      [
        "विरावः / संरावः",
        "clamor / loud outcry"
      ]
    ]
  },
  {
    "dhatu": "रुच",
    "lat": "रोचते",
    "gana": 1,
    "pada": "A",
    "quote": "\"भक्ताय भक्तिर्हरये रोचते\" (पाणिनीयसूत्रे 'रुच्यर्थानां प्रीयमाणः' १.४.३३ — यः प्रीयते तस्य चतुर्थीविभक्तिः: \"हरये रोचते भक्तिः\") (माधवीयधातुवृत्तौ — \"रुच दीप्तावभिप्रीतौ च भ्वादिः आत्मनेपदी सेट् — रोचते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The textbook model for Pāṇini 1.4.33 (`रुच्यर्थानां प्रीयमाणः`): `रोचते` ('shines brightly, pleases, appeals to') puts the pleased person in the Dative (`हरये रोचते भक्तिः` — 'Devotion pleases Lord Hari'). Yields रुचिः (taste/interest/luster), रुचिरः (charming/radiant), and रोचकः (engaging/appetizing).",
    "words": [
      [
        "रुचिः / सुरुचिः",
        "taste / spiritual relish / interest / radiance"
      ],
      [
        "रुचिरः",
        "charming / handsome / luminous"
      ],
      [
        "रोचनम् / गोरोचना",
        "brightening / pleasing / sacred yellow pigment"
      ],
      [
        "रोचकः / रोचिष्णुः",
        "interesting / appetizing · ever-shining"
      ]
    ]
  },
  {
    "dhatu": "रुजो",
    "lat": "रुजति",
    "gana": 6,
    "pada": "P",
    "quote": "\"रोगः / आरोग्यम्\" (चरकसंहितायां सूत्रस्थाने १ — \"धर्मार्थकाममोक्षाणामारोग्यं मूलमुत्तमम्\") (पाणिनीयसूत्रे 'ओदितश्च' ८.२.४५ क्तप्रत्यये रुग्णः; तुदादिः परस्मैपदी अनिट् — रुजति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Caraka Saṁhitā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 6P root marked with ओ ([o] → kta `रुग्णः` by Pāṇini 8.2.45), meaning to break down, afflict, or cause bodily pain (`रुजति` — rujati). Gives रोगः (disease — 'that which breaks down vitality'), रुग्णः (ill/broken), रुजा (pain), and आरोग्यम् (vibrant health — praised in Caraka Saṁhitā as the root of all four Puruṣārthas!).",
    "words": [
      [
        "रोगः / रोगी",
        "disease / ailment · sick person"
      ],
      [
        "आरोग्यम्",
        "vibrant health / freedom from disease (Caraka Saṁhitā)"
      ],
      [
        "रुजा / रुक्",
        "pain / affliction / sickness"
      ],
      [
        "रुग्णः",
        "diseased / broken / ailing ([o] → -न, Pāṇini 8.2.45)"
      ]
    ]
  },
  {
    "dhatu": "रुदिर्",
    "lat": "रोदिति",
    "gana": 2,
    "pada": "P",
    "quote": "\"रोदिति शोकेन\" (पाणिनीयसूत्रे 'रुदादिभ्यः सार्वधातुके' ७.२.७६ — रुदादिपञ्चधातुषु इडागमः: रोदिति, रुदितः, रुदन्ति; अदादिः परस्मैपदी सेट्; रुद्रः = दुःखं द्रावयति रोदयति वा)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Yajurveda · Mādhavīya Dhātuvṛtti",
    "trans": "The eponymous lead root of the 5-root Rudādi subgroup in Gaṇa 2 (taking an iṭ-augment before consonant-initial endings by Pāṇini 7.2.76 → `रोदिति`, 'weeps, cries, laments'). Traditional nirukti links रुद्रः (Lord Śiva as Rudra — 'He who dispels sorrow or makes the wicked weep') to this root.",
    "words": [
      [
        "रोदनम् / रुदितम्",
        "weeping / lamentation / crying"
      ],
      [
        "रुद्रः / रुद्राक्षः",
        "Lord Śiva as Rudra (Gītā 10.23) / sacred Rudrākṣa bead ('tears of Rudra')"
      ],
      [
        "रुदादिः",
        "the 5-root Adādi subgroup (रुद्, स्वप्, श्वस्, अन्, जक्ष्) taking iṭ (7.2.76)"
      ]
    ]
  },
  {
    "dhatu": "रुधिर्",
    "lat": "रुणद्धि / रुन्धे",
    "gana": 7,
    "pada": "U",
    "quote": "\"योगश्चित्तवृत्तिनिरोधः।\" (योगसूत्रम् १.२) तथा च श्रीमद्भगवद्गीतायाम् ६.२० — \"यत्रोपरमते चित्तं निरुद्धं योगसेवया।\" (माधवीयधातुवृत्तौ — \"रुधिर् आवरणे रुधादिगणस्यादिधातुः उभयपदी अनिट् — रुणद्धि, रुन्धे; क्तप्रत्यये रुद्धः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Yoga Sūtra · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "The eponymous lead root of Gaṇa 7 (Rudhādi-gaṇa, Ubhayapada aniṭ: `रुणद्धि / रुन्धे`, 'obstructs, checks, restrains, besieges'; kta रुद्धः). Crowns the single most famous definition of Yoga in history (Patañjali Yoga Sūtra 1.2: `योगश्चित्तवृत्तिनिरोधः` — 'Yoga is the stilling/restraint [nirodhaḥ] of the modifications of the mind!').",
    "words": [
      [
        "निरोधः / निरुद्धः",
        "restraint / stilling of mind-waves (Yoga Sūtra 1.2, Gītā 6.20)"
      ],
      [
        "अवरोधः / विरोधः",
        "obstruction / blockade · opposition / contradiction"
      ],
      [
        "अनुरोधः",
        "earnest request / compliance / conformity"
      ],
      [
        "अनिरुद्धः",
        "Unobstructed — Lord Viṣṇu's Caturvyūha form & Kṛṣṇa's grandson"
      ],
      [
        "रुधादिः",
        "the 7th Pāṇinian verb class (Rudhādi-gaṇa)"
      ]
    ]
  },
  {
    "dhatu": "रुष",
    "lat": "रोषति / रुष्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"रोषेण रुष्टः\" (वाल्मीकिरामायणे / महाभारते) (माधवीयधातुवृत्तौ — \"रुष रोषे दिवादौ रुष्यति, भ्वादौ हिंसायां रोषति; क्तप्रत्यये 'रुषाम...' ७.२.२८ विकल्पे रुष्टः / रुषितः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to be vexed, indignant, or enraged (`रुष्यति` 4P / `रोषति` 1P; kta `रुष्टः` or `रुषितः` by Pāṇini 7.2.28), this root gives रोषः (wrath/indignation) and रुष्टः (angered/offended).",
    "words": [
      [
        "रोषः / सरोषम्",
        "wrath / indignation / anger · wrathfully"
      ],
      [
        "रुष्टः / रुषितः",
        "angered / displeased / offended (Pāṇini 7.2.28)"
      ],
      [
        "रोषणः",
        "irascible / quick to anger"
      ]
    ]
  },
  {
    "dhatu": "रुह",
    "lat": "रोहति",
    "gana": 1,
    "pada": "P",
    "quote": "\"आरुरुक्षोर्मुनेर्योगं कर्म कारणमुच्यते। योगारूढस्य तस्यैव शमः कारणमुच्यते॥\" (श्रीमद्भगवद्गीता ६.३) (पाणिनीयसूत्रे 'रुहः पोऽन्यतरस्याम्' ७.३.४३ — णिचि रोपयति / रोहयति; भ्वादिः अनिट् — रोहति; क्तप्रत्यये रूढः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1P root meaning to grow, sprout, rise, or ascend (`रोहति` — rohati; kta `रूढः`; causative `रोपयति` 'plants/establishes' by Pāṇini 7.3.43). Anchors Bhagavad Gītā 6.3 (`आरुरुक्षुः` 'aspiring to climb Yoga' vs `योगारूढः` 'already ascended to the peak of Yoga') and gives आरोहणम्, अवरोहणम्, and रूढिः (conventional word-meaning).",
    "words": [
      [
        "आरोहणम् / अवरोहणम्",
        "ascending / climbing · descending (also musical scales Āroha/Avaroha)"
      ],
      [
        "योगारूढः",
        "one who has ascended to the summit of Yoga (Gītā 6.3–4)"
      ],
      [
        "महीरुहः / सरोरुहम्",
        "tree ('growing from earth') · lotus ('growing in a lake')"
      ],
      [
        "रोपणम् / आरोपणम्",
        "planting / installing · attribution or accusation (7.3.43)"
      ],
      [
        "रूढिः",
        "conventional established usage of a word (contrasted with योगः etymology)"
      ]
    ]
  },
  {
    "dhatu": "रूप",
    "lat": "रूपयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"पश्य मे पार्थ रूपाणि शतशोऽथ सहस्रशः।\" (श्रीमद्भगवद्गीता ११.५) (माधवीयधातुवृत्तौ — \"रूप रूपक्रियायां चुरादिः परस्मैपदी सेट् — रूपयति; निरूपयति = विचार्य स्थापयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Nāṭyaśāstra · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10P (`रूपयति` — rūpayati, 'beholds closely, enacts on stage, shapes, investigates'), this root yields रूपम् (form/beauty — Gītā 11.5 `विश्वरूपम्`), स्वरूपम् (true essential nature), निरूपणम् (philosophical exposition), and रूपकम् (drama / poetic metaphor).",
    "words": [
      [
        "रूपम् / विश्वरूपम्",
        "form / beauty / Lord Kṛṣṇa's Cosmic Form (Gītā Ch. 11)"
      ],
      [
        "स्वरूपम्",
        "one's own true essential nature (Yoga Sūtra 1.3)"
      ],
      [
        "निरूपणम्",
        "detailed philosophical exposition / ascertainment"
      ],
      [
        "रूपकम्",
        "classical Sanskrit drama (10 Rūpakas) / metaphor (Alaṅkāra)"
      ],
      [
        "अनुरूपः / प्रतिरूपम्",
        "conforming to / suitable · reflection / replica"
      ]
    ]
  },
  {
    "dhatu": "रेभृ",
    "lat": "रेभते",
    "gana": 1,
    "pada": "A",
    "quote": "\"रेभते शब्दायते स्तौति वा\" (ऋग्वेदे — \"रेभः\") (माधवीयधातुवृत्तौ — \"रेभृ शब्दे भ्वादिः आत्मनेपदी सेट् — रेभते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 1A seṭ root meaning to sound, sing aloud, or chant Vedic praises (`रेभते` — rebhate), attested in the Ṛgveda where रेभः denotes a sacred bard/singer rescued by the Aśvins.",
    "words": [
      [
        "रेभः",
        "Vedic singer / chanter / sage Rebha"
      ],
      [
        "रेभणम्",
        "resounding / chanting"
      ]
    ]
  },
  {
    "dhatu": "रै",
    "lat": "रायति",
    "gana": 1,
    "pada": "P",
    "quote": "\"रायति शब्दे\" (माधवीयधातुवृत्तौ — \"रै शब्दे भ्वादिः परस्मैपदी अनिट् — रायति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to sound or bark (`रायति` — rāyati), paired alongside कै, गै, and ग्लै in the Pāṇinian Bhvādi-gaṇa.",
    "words": [
      [
        "रायणम्",
        "sounding / barking"
      ]
    ]
  },
  {
    "dhatu": "लक्ष",
    "lat": "लक्षयति / लक्षयते",
    "gana": 10,
    "pada": "P",
    "quote": "\"लक्षयति पश्यति चिह्नयति च\" (श्रीमद्भागवते वेदान्ते च — \"जहदजहल्लक्षणा\") (माधवीयधातुवृत्तौ — \"लक्ष दर्शनाङ्कनयोः चुरादिः — लक्षयति; आलोकने आत्मनेपदे लक्षते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vedāntasāra · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to perceive, mark, characterize, or aim at (`लक्षयति` 10P / `लक्षते` 1A), this powerhouse root gives लक्ष्यम् (target/goal), लक्षणम् (defining characteristic/auspicious mark), लक्षणा (secondary/implied meaning in Vedānta & Alaṅkāraśāstra), लक्ष्मीः (Goddess of Fortune), and लक्ष्मणः (Śrī Rāma's devoted brother).",
    "words": [
      [
        "लक्ष्यम्",
        "aim / target / spiritual goal (Muṇḍaka Upaniṣad 2.2.4: ब्रह्म तल्लक्ष्यमुच्यते)"
      ],
      [
        "लक्षणम् / सुलक्षणम्",
        "defining characteristic / auspicious sign"
      ],
      [
        "लक्ष्मीः",
        "Goddess Mahālakṣmī — Fortune, Grace, and Spiritual Wealth"
      ],
      [
        "लक्षणा / उपलक्षणम्",
        "implied secondary meaning (Vedānta) · synecdoche / elliptical indicator"
      ],
      [
        "लक्ष्मणः",
        "Śrī Lakṣmaṇa ('endowed with all auspicious marks')"
      ]
    ]
  },
  {
    "dhatu": "लग",
    "lat": "लगति",
    "gana": 1,
    "pada": "P",
    "quote": "\"लगति सङ्गमे / संलग्नः\" (माधवीयधातुवृत्तौ — \"लग सङ्गे भ्वादिः परस्मैपदी सेट् — लगति; क्तप्रत्यये लग्नः; लग्नम् = शुभमुहूर्तः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Jyotiṣa · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to adhere, cling, attach, or join closely (`लगति` — lagati, Gaṇa 1P seṭ; kta `लग्नः` — direct ancestor of Hindi 'lagnā'), this root yields लग्नम् (the rising ascendant zodiac sign / auspicious moment in Jyotiṣa) and संलग्नः (deeply attached/engaged).",
    "words": [
      [
        "लग्नम्",
        "rising ascendant in Vedic astrology (Jyotiṣa) / auspicious wedding moment"
      ],
      [
        "लग्नः / संलग्नः",
        "attached / adhering / diligently engaged"
      ],
      [
        "विलग्नम्",
        "slender waist (in classical poetry) / clinging"
      ]
    ]
  },
  {
    "dhatu": "लघि",
    "lat": "लङ्घते / लङ्घयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"समुद्रं लङ्घयति हनुमान्\" (वाल्मीकिरामायणे सुन्दरकाण्डे १ — लङ्घयामास सागरम्) (माधवीयधातुवृत्तौ — \"लघि गत्यर्थे भ्वादिः आत्मनेपदी; इदित्त्वान्नुमागमः — लङ्घते; चुरादौ लङ्घयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Caraka Saṁhitā · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), lagh[i] forms `लङ्घते` / `लङ्घयति` ('leaps across, transcends, transgresses, or fasts therapeutically'). Immortalized in Hanumān's mighty leap across the ocean in the Sundarakāṇḍa, and in Āyurveda (`लङ्घनं परमौषधम्` — 'therapeutic fasting is the supreme medicine').",
    "words": [
      [
        "लङ्घनम्",
        "leaping across / therapeutic fasting in Āyurveda"
      ],
      [
        "उल्लङ्घनम्",
        "transgressing / crossing over a boundary or rule"
      ],
      [
        "लघुः / लाघवम्",
        "light / swift / short syllable in Chandas · brevity & parsimony in Śāstra"
      ],
      [
        "लघिमा",
        "yogic siddhi of weightlessness"
      ]
    ]
  },
  {
    "dhatu": "ओलस्जी",
    "lat": "लज्जते",
    "gana": 6,
    "pada": "A",
    "quote": "\"लज्जते साधुः अपकारे\" (माधवीयधातुवृत्तौ — \"ओलस्जी व्रीडायां तुदादिः आत्मनेपदी सेट्; ओदित्त्वाद् क्तप्रत्यये लग्नः / लज्जितः; लज्जा = ह्रीः व्रीडा च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Recorded in Pāṇini's Tudādi-gaṇa as `ओलस्जी` (`लज्जते` — lajjate, 'feels modest, shy, or ashamed'; assimilation of `स्ज् → ज्ज्`), this root yields लज्जा (modesty, bashfulness, dignity — praised in Devī Māhātmya `या देवी सर्वभूतेषु लज्जारूपेण संस्थिता`) and निर्लज्जः (shameless).",
    "words": [
      [
        "लज्जा",
        "modesty / bashfulness / sense of honor"
      ],
      [
        "लज्जितः / सलज्जः",
        "ashamed / abashed · modest"
      ],
      [
        "निर्लज्जः",
        "shameless / brazen"
      ]
    ]
  },
  {
    "dhatu": "लड",
    "lat": "लडति / लाडयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"लाडयति शिशुं माता\" (माधवीयधातुवृत्तौ — \"लड विलासे भ्वादिः परस्मैपदी — लडति; चुरादौ उपसेवायां लाडयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to sport playfully (`लडति` 1P) or fondle affectionately (`लाडयति` 10P — ancestor of Hindi 'lāḍ-pyār'), this root describes tender parental affection and playful grace.",
    "words": [
      [
        "लाडनम्",
        "fondling / cherishing affectionately"
      ],
      [
        "लडनम्",
        "sporting / swaying playfully"
      ]
    ]
  },
  {
    "dhatu": "लप",
    "lat": "लपति",
    "gana": 1,
    "pada": "P",
    "quote": "\"सल्लापः / विलापः\" (वाल्मीकिरामायणे / श्रीमद्भागवते) (माधवीयधातुवृत्तौ — \"लप व्यक्तायां वाचि भ्वादिः परस्मैपदी सेट् — लपति; आलपति = भाषते, विलपति = शोचति, प्रलपति = असम्बद्धं वदति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "A wonderfully expressive Gaṇa 1P seṭ verb of speech (`लपति` — lapati) whose prefixes transform its entire mood: आलापः (conversation / melodic rāga improvisation), सल्लापः (warm dialogue), विलापः (sorrowful lamentation), and प्रलापः (delirious/incoherent chatter).",
    "words": [
      [
        "आलापः",
        "conversation / melodic rāga unfolding in Indian classical music"
      ],
      [
        "विलापः",
        "lamentation / grieving cry"
      ],
      [
        "सल्लापः / संलापः",
        "cordial dialogue / friendly discourse"
      ],
      [
        "प्रलापः",
        "incoherent chatter / rambling talk"
      ]
    ]
  },
  {
    "dhatu": "डुलभष्",
    "lat": "लभते",
    "gana": 1,
    "pada": "A",
    "quote": "\"श्रद्धावाँल्लभते ज्ञानं तत्परः संयतेन्द्रियः।\" (श्रीमद्भगवद्गीता ४.३९) तथा च गीतायाम् १८.७३ — \"नष्टो मोहः स्मृतिर्लब्धा\" (पाणिनीयसूत्रे 'लभेश्च' ७.१.६४ नुमागमः — लम्भः, प्रलम्भः; भ्वादिः आत्मनेपदी अनिट् — लभते, लब्धः, लप्स्यते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1A root (`लभते` — labhate, 'attains, gains, acquires'; kta `लब्धः`, future `लप्स्यते`). Anchors Bhagavad Gītā 4.39 ('The faithful, self-controlled seeker attains [labhate] wisdom'), Gītā 18.73 (`स्मृतिर्लब्धा`), and gives लाभः (gain), उपलब्धिः (attainment), सुलभः (easy to attain), and दुर्लभः (rare/precious).",
    "words": [
      [
        "लाभः / अलाभः",
        "gain / spiritual attainment vs loss (Gītā 2.38: लाभालाभौ)"
      ],
      [
        "लब्धिः / उपलब्धिः",
        "attainment / realization / quotient in math"
      ],
      [
        "दुर्लभः / सुलभः",
        "rare / hard to obtain (Gītā 7.19: सुदुर्लभः) vs easily accessible (Gītā 8.14)"
      ],
      [
        "लब्धः / उपलभ्यः",
        "obtained / regained (Gītā 18.73)"
      ],
      [
        "आलम्भनम् / प्रलम्भः",
        "grasping / touching · deception"
      ]
    ]
  },
  {
    "dhatu": "लल",
    "lat": "ललति / लालयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"लालयति बालं जननी\" (माधवीयधातुवृत्तौ — \"लल विलासे भ्वादिः ललति; ईप्सायां चुरादिः — लालयति; ललितः = मनोहरः, ललिता = भगवती त्रिपुरसुन्दरी\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Lalitā Sahasranāma · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to play gracefully (`ललति` 1P) or cherish, fondle, and nurture tenderly (`लालयति` 10P), this graceful root yields ललितः (charming, delicate, artistic — `ललितकला` fine arts), श्रीललिता (Goddess Lalitā Tripurasundarī), लालनम् (nurturing/fondling), and ललना (graceful woman).",
    "words": [
      [
        "ललितः / ललिता",
        "graceful / charming / Goddess Lalitā Mahātripurasundarī"
      ],
      [
        "लालनम् / लालनपालनम्",
        "affectionate cherishing / nurturing a child"
      ],
      [
        "ललना",
        "graceful woman"
      ],
      [
        "लालित्यम्",
        "artistic grace / elegance of style (पदलालित्यम्)"
      ]
    ]
  },
  {
    "dhatu": "लष",
    "lat": "लषति / लष्यति",
    "gana": 1,
    "pada": "U",
    "quote": "\"अभिलषति मोक्षम्\" (पाणिनीयसूत्रे 'वा भ्राशभ्लाश... लषः' ३.१.७० — भ्वादौ लषति/लषते, दिवादौ लष्यति/लष्यते सेट्; अभिलाषा = कामना)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The final root of Pāṇini 3.1.70 (conjugating optionally in Gaṇa 1 `लषति/लषते` and Gaṇa 4 `लष्यति/लष्यते`, 'desires, longs for, yearns'), giving the everyday words अभिलाषा (aspiration/wish), अभिलषितः (cherished desire), and लालसा (intense longing — intensive of लष!).",
    "words": [
      [
        "अभिलाषा / अभिलाषः",
        "heartfelt desire / aspiration / wish"
      ],
      [
        "अभिलषितः",
        "desired / longed for"
      ],
      [
        "लालसा",
        "intense yearning / ardent longing (yaṅ-intensive of लष)"
      ]
    ]
  },
  {
    "dhatu": "लस",
    "lat": "लसति",
    "gana": 1,
    "pada": "P",
    "quote": "\"उल्लसति मनः आनन्देन\" (काव्येषु भक्तिस्तोत्रेषु च) (माधवीयधातुवृत्तौ — \"लस श्लेषणक्रीडनयोः भ्वादिः परस्मैपदी सेट् — लसति; विलासः = लीला, उल्लासः = हर्षः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Kāvya & Bhakti Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to shine, gleam, flash, or play joyfully (`लसति` — lasati, Gaṇa 1P seṭ), this luminous root yields विलासः (graceful play/divine līlā, e.g. `हरिभक्तिविलासः`), उल्लासः (exuberant joy/chapter of a kāvya treatise like Kāvyaprakāśa), and लसत् (gleaming/shining).",
    "words": [
      [
        "उल्लासः",
        "exuberant joy / delight / chapter heading in poetic treatises"
      ],
      [
        "विलासः",
        "graceful sport / divine pastime / splendor"
      ],
      [
        "लसितः / उल्लसितः",
        "gleaming / thrilled with joy / radiant"
      ],
      [
        "लासः / लास्यम्",
        "graceful feminine classical dance (paired with Tāṇḍava)"
      ]
    ]
  },
  {
    "dhatu": "ला",
    "lat": "लाति",
    "gana": 2,
    "pada": "P",
    "quote": "\"लाति गृह्णाति ददाति वा\" (माधवीयधातुवृत्तौ — \"ला आदाने अदादिः परस्मैपदी अनिट् — लाति, लातः, लान्ति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 2P root meaning to take, receive, or give (`लाति` — lāti, paired with रा 'to give' in Adādi), preserved in Pāṇinian Dhātuvṛtti and classical kāvya.",
    "words": [
      [
        "लानम्",
        "taking / receiving / giving"
      ],
      [
        "उल्लाघः",
        "recovered / agile (semantically associated in lexicons)"
      ]
    ]
  },
  {
    "dhatu": "लिख",
    "lat": "लिखति",
    "gana": 6,
    "pada": "P",
    "quote": "\"लिखति ग्रन्थं लेखकः\" (माधवीयधातुवृत्तौ — \"लिख अक्षरविन्यासे तुदादिः परस्मैपदी सेट् — लिखति; लेखः = पत्रम्, लिखितम् = लिपिबद्धम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "The standard Sanskrit verb for writing, inscribing, sketching, or painting (`लिखति` — likhati, Gaṇa 6P seṭ; literally 'inscribing syllables on palm-leaf/stone'). Gives लेखः (article/inscription), लेखकः (author/scribe), लेखनी (pen/stylus), आलेखः (drawing/portrait), and अभिलेखः (royal stone inscription).",
    "words": [
      [
        "लेखः / लेखनम्",
        "writing / essay / written document"
      ],
      [
        "लेखकः / लेखनी",
        "writer / author / scribe · pen or stylus"
      ],
      [
        "लिखितः / लिखितम्",
        "written / inscribed / recorded"
      ],
      [
        "अभिलेखः / आलेखः",
        "stone inscription / archive · sketch or painting"
      ],
      [
        "उल्लेखः",
        "mention / explicit citation / reference"
      ]
    ]
  },
  {
    "dhatu": "लिगि",
    "lat": "लिङ्गति / लिङ्गयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"आलिङ्गति सखायं स्नेहेन\" (वाल्मीकिरामायणे श्रीमद्भागवते च) (माधवीयधातुवृत्तौ — \"लिगि गतौ भ्वादिः; इदित्त्वान्नुमागमः — लिङ्गति; चुरादौ चित्रीकरणे लिङ्गयति; आलिङ्गति = परिष्वजते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Śrīmad Bhāgavatam · Nyāya Sūtra · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), lig[i] forms `लिङ्गति` / `आलिङ्गति` ('embraces warmly, goes, signifies, paints'). Yields आलिङ्गनम् (affectionate embrace) and लिङ्गम् (inferential mark/sign in Nyāya, grammatical gender in Vyākaraṇa, subtle body `लिङ्गशरीरम्`, and sacred Śivaliṅgam).",
    "words": [
      [
        "आलिङ्गनम्",
        "warm embrace / hug"
      ],
      [
        "लिङ्गम्",
        "identifying sign/mark (Gītā 14.21: कैर्लिङ्गैः) / grammatical gender / Śivaliṅgam"
      ],
      [
        "लिङ्गशरीरम्",
        "the subtle body (sūkṣma-śarīra in Vedānta & Sāṅkhya)"
      ],
      [
        "लिङ्गी",
        "one bearing an inferential mark / ascetic"
      ]
    ]
  },
  {
    "dhatu": "लिप",
    "lat": "लिम्पति / लिम्पते",
    "gana": 6,
    "pada": "U",
    "quote": "\"न मां कर्माणि लिम्पन्ति न मे कर्मफले स्पृहा।\" (श्रीमद्भगवद्गीता ४.१४) तथा च ईशावास्योपनिषदि २ — \"न कर्म लिप्यते नरे।\" (पाणिनीयसूत्रे 'शे मुचादीनाम्' ७.१.५९ — लिम्पति, लिम्पते; तुदादिः उभयपदी अनिट्; क्तप्रत्यये लिप्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Īśāvāsya Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "A mucādi Gaṇa 6U aniṭ root inserting a nasal before śa by Pāṇini 7.1.59 (`लिम्पति / लिम्पते`, 'smears, anoints, stains, taints'; kta `लिप्तः`). Anchors the core principle of Karma Yoga in Bhagavad Gītā 4.14 ('Actions do not taint [na limpanti] Me') and Īśāvāsya Upaniṣad 2 (`न कर्म लिप्यते नरे`). Also yields लिपिः (script/writing system).",
    "words": [
      [
        "लिप्तः / निर्लिप्तः",
        "smeared / entangled vs utterly untainted / detached (Gītā 5.7: न लिप्यते)"
      ],
      [
        "लेपः / प्रलेपः",
        "ointment / herbal poultice / plastering (Āyurveda)"
      ],
      [
        "लिपिः",
        "script / alphabet system (e.g. देवनागरी लिपिः)"
      ],
      [
        "अनुलिप्तः",
        "anointed with fragrant sandalwood paste"
      ]
    ]
  },
  {
    "dhatu": "लिह",
    "lat": "लेढि / लीढे",
    "gana": 2,
    "pada": "U",
    "quote": "\"लेलिह्यसे ग्रसमानः समन्ताल्लोकान्समग्रान्वदनैर्ज्वलद्भिः।\" (श्रीमद्भगवद्गीता ११.३० — यङन्तम् 'लेलिह्यसे') (पाणिनीयसूत्रे 'हो ढः' ८.२.३१ + 'ढ्रलोपे पूर्वस्य दीर्घोऽणः' ६.३.१११ — लेढि, लीढः, लिहन्ति / लीढे)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 2U root showcasing classic Pāṇinian phonology (`ह् → ढ्`, lengthening before elided `ढ्` → `लेढि / लीढे`, kta `लीढः`, 'licks, tastes, laps up'). Its intensive form `लेलिह्यसे` ('You repeatedly lick Your lips') paints the awesome Cosmic Form in Bhagavad Gītā 11.30; gives लेह्यम् (lickable food) and अवलेहः (Āyurvedic herbal jam like Cyavanaprāśa).",
    "words": [
      [
        "लेहनम् / लेह्यम्",
        "licking / food enjoyed by licking (one of 4 food types)"
      ],
      [
        "अवलेहः",
        "Āyurvedic medicinal herbal confection/jam (e.g. Cyavanaprāśa)"
      ],
      [
        "लीढः",
        "licked / tasted / engulfed (e.g. संसारदावानललीढलोक)"
      ],
      [
        "मधुलिह्",
        "honeybee ('nectar-licker')"
      ]
    ]
  },
  {
    "dhatu": "ली",
    "lat": "लिनाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"लिनाति श्लेषणे\" (पाणिनीयसूत्रे 'प्वादीनां ह्रस्वः' ७.३.८० — लिनाति; 'विभाषा लीयतेः' ६.१.५१ विकल्पे आत्वम् — लातुम् / लेतुम्; क्र्यादिः परस्मैपदी अनिट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The Gaṇa 9P (Kryādi) entry of ली, shortened by Pāṇini 7.3.80 (`लिनाति` — lināti, 'adheres, clings, melts, dissolves') and taking optional आत्व in ārdhadhātuka by 6.1.51 (`लातुम् / लेतुम्`).",
    "words": [
      [
        "विलीनः",
        "melted / dissolved / vanished completely"
      ],
      [
        "लिननम्",
        "clinging / dissolving"
      ]
    ]
  },
  {
    "dhatu": "लीङ्",
    "lat": "लीयते",
    "gana": 4,
    "pada": "A",
    "quote": "\"प्रभवः प्रलयः स्थानं निधानं बीजमव्ययम्।\" (श्रीमद्भगवद्गीता ९.१८) (माधवीयधातुवृत्तौ — \"लीङ् श्लेषणे दिवादिः आत्मनेपदी अनिट् — लीयते; क्तप्रत्यये लीनः; लयः = विलयः सङ्गीततालसाम्यं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 4A root meaning to merge into, dissolve, adhere, or nestle deeply (`लीयते` — līyate; kta `लीनः`). Yields लयः (cosmic dissolution / rhythmic tempo in classical music), प्रलयः (universal dissolution, Gītā 9.18), तल्लीनः (totally absorbed in meditation/work), and आलयः (abode — `हिमालयः`, `देवालयः`).",
    "words": [
      [
        "लयः / प्रलयः",
        "merging / cosmic dissolution (Gītā 9.18) · rhythmic tempo in music"
      ],
      [
        "लीनः / तल्लीनः",
        "merged / deeply absorbed / engrossed"
      ],
      [
        "आलयः / हिमालयः / देवालयः",
        "abode / home ('abode of snow', 'temple of God')"
      ],
      [
        "विलयः",
        "complete dissolution / disappearance"
      ]
    ]
  },
  {
    "dhatu": "लुठ",
    "lat": "लुठति / लोठते",
    "gana": 6,
    "pada": "P",
    "quote": "\"भूमौ लुठति / लुण्ठति\" (माधवीयधातुवृत्तौ — \"लुठ संश्लेषणे तुदादिः लुठति; प्रतिघाते भ्वादिः लोठते; लुठि स्तेये लुण्ठति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to roll on the ground, wallow, or sway (`लुठति` 6P / `लोठते` 1A; with i-marker `लुठि → लुण्ठति` 'plunders/robs' — ancestor of Hindi 'lūṭnā' and English 'loot'!), used in bhakti texts for devotees rolling in the dust of Vṛndāvana.",
    "words": [
      [
        "लुठनम् / विलुठनम्",
        "rolling on the ground / wallowing"
      ],
      [
        "लुण्ठनम्",
        "plundering / looting (from लुठि)"
      ],
      [
        "लुठितः",
        "rolled / tumbled"
      ]
    ]
  },
  {
    "dhatu": "लुपॢ",
    "lat": "लुम्पति / लुम्पते",
    "gana": 6,
    "pada": "U",
    "quote": "\"अदर्शनं लोपः।\" (पाणिनीयसूत्रम् १.१.६०) तथा च श्रीमद्भगवद्गीतायाम् १.४२ — \"लुप्तपिण्डोदकक्रियाः\" (पाणिनीयसूत्रे 'शे मुचादीनाम्' ७.१.५९ — लुम्पति, लुम्पते; तुदादिः उभयपदी अनिट्; क्तप्रत्यये लुप्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Śrīmad Bhagavad Gītā",
    "trans": "A mucādi Gaṇa 6U aniṭ root inserting a nasal before śa (`लुम्पति / लुम्पते` — 'breaks, elides, vanishes, plunders'; kta `लुप्तः`). Immortalized in Pāṇini's foundational technical definition of grammatical zero/elision (1.1.60 `अदर्शनं लोपः` — 'Non-appearance is called Lopa!'), and in Gītā 1.42 (`लुप्तपिण्डोदकक्रियाः`).",
    "words": [
      [
        "लोपः",
        "grammatical elision / zero-deletion (Pāṇini 1.1.60) / disappearance"
      ],
      [
        "लुप्तः / विलुप्तः",
        "elided / vanished / extinct / interrupted (Gītā 1.42)"
      ],
      [
        "अलोपः",
        "non-elision / preservation"
      ],
      [
        "लोलुपः",
        "greedily coveting (intensive-flavored kin with लुभ)"
      ]
    ]
  },
  {
    "dhatu": "लुभ",
    "lat": "लुभ्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"त्रिविधं नरकस्येदं द्वारं नाशनमात्मनः। कामः क्रोधस्तथा लोभस्तस्मादेतत्त्रयं त्यजेत्॥\" (श्रीमद्भगवद्गीता १६.२१) (पाणिनीयसूत्रे 'रधादिभ्यश्च' ७.२.४५ वेट् — लोभिता/लोब्धा; दिवादिः — लुभ्यति; क्तप्रत्यये लुब्धः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A Radhādi Gaṇa 4P Veṭ root meaning to covet greedily or be lured/enticed (`लुभ्यति` — lubhyati; kta `लुब्धः`; 6P `लुभति` 'bewilders'). Featured in Bhagavad Gītā 16.21 naming greed (`लोभः`) alongside lust and anger as the three gates to self-destruction, and Gītā 16.2 praising `अलोलुप्त्वम्` (freedom from covetousness).",
    "words": [
      [
        "लोभः",
        "greed / avarice (one of the 3 gates to ruin, Gītā 16.21)"
      ],
      [
        "लुब्धः / लुब्धकः",
        "greedy / covetous · hunter (who lures game)"
      ],
      [
        "प्रलोभनम्",
        "temptation / allurement / enticement"
      ],
      [
        "अलोलुप्त्वम्",
        "freedom from greed/covetousness (divine virtue, Gītā 16.2)"
      ]
    ]
  },
  {
    "dhatu": "लूञ्",
    "lat": "लुनाति / लुनीते",
    "gana": 9,
    "pada": "U",
    "quote": "\"दात्रेण लुनाति सस्यम्\" (पाणिनीयसूत्रे 'प्वादीनां ह्रस्वः' ७.३.८० — लुनाति, लुनीते; 'ल्वादिभ्यः' ८.२.४४ क्तप्रत्यये नत्वम् — लूनः; क्र्यादिः उभयपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The lead root of the lvādi subgroup (Pāṇini 8.2.44 `ल्वादिभ्यः` → kta takes `-न`: `लूनः` 'cut/reaped') and shortened in Gaṇa 9U by 7.3.80 (`लुनाति / लुनीते`, 'cuts, mows, harvests'). Gives लवः (a tiny cut/fragment/moment, and Śrī Rāma's son Lava), लवनम् (harvesting), and लवित्रम् (sickle).",
    "words": [
      [
        "लवः",
        "tiny particle / split-second moment (Bhāgavatam 1.18.13) / Prince Lava"
      ],
      [
        "लवनम्",
        "reaping / harvesting / cutting"
      ],
      [
        "लूनः",
        "cut / reaped / severed (Pāṇini 8.2.44)"
      ],
      [
        "लवित्रम्",
        "sickle / reaping-hook"
      ]
    ]
  },
  {
    "dhatu": "लोकृ",
    "lat": "लोकते / लोकयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"लोकसङ्ग्रहमेवापि सम्पश्यन्कर्तुमर्हसि।\" (श्रीमद्भगवद्गीता ३.२०) (माधवीयधातुवृत्तौ — \"लोकृ दर्शने भ्वादिः आत्मनेपदी सेट् — लोकते; चुरादौ लोकयति, अवलोकयति; लोक्यते दृश्यते इति लोकः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to behold, look upon, or perceive (`लोकते` 1A / `लोकयति` 10P, seṭ), this root yields लोकः (the world/cosmos/people — literally 'that which is beheld/experienced', as in Gītā 3.20 `लोकसङ्ग्रहम्` 'welfare of the world'), अवलोकनम् (observing/surveying), आलोकः (radiant light), and त्रैलोक्यम् (the three worlds).",
    "words": [
      [
        "लोकः / लोकसङ्ग्रहः",
        "world / realm / humanity · upholding the welfare of the world (Gītā 3.20)"
      ],
      [
        "अवलोकनम् / विलोकनम्",
        "observing / surveying / gracious glance"
      ],
      [
        "आलोकः",
        "light / radiance / clarity (e.g. Dhvanyāloka)"
      ],
      [
        "अलौकिकः / लौकिकः",
        "transcendental / extraordinary vs worldly / everyday"
      ],
      [
        "त्रैलोक्यम्",
        "the three worlds (bhūḥ, bhuvaḥ, svaḥ)"
      ]
    ]
  },
  {
    "dhatu": "लोचृ",
    "lat": "लोचते / लोचयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"पर्यालोचयति तत्त्वम्\" (माधवीयधातुवृत्तौ — \"लोचृ दर्शने भ्वादिः आत्मनेपदी सेट् — लोचते; चुरादौ भाषायां/दर्शने लोचयति; लोचते पश्यत्यनेनेति लोचनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "Paired with लोकृ in Bhvādi (`लोचते` 1A / `लोचयति` 10P, 'sees, perceives, examines thoughtfully'), this root yields लोचनम् (eye — famed in `राजीवलोचनः` 'lotus-eyed Śrī Rāma'), आलोचना (critical reflection/review), and पर्यालोचनम् (thorough deliberation).",
    "words": [
      [
        "लोचनम्",
        "eye (e.g. राजीवलोचनः, त्रिलोचनः Lord Śiva)"
      ],
      [
        "आलोचना / समालोचना",
        "critical analysis / thoughtful review"
      ],
      [
        "पर्यालोचनम्",
        "deep all-around deliberation"
      ],
      [
        "सुलोचना",
        "lovely-eyed woman"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "रम": "रमु",
    "राज": "राजृ",
    "रिच": "रिचिर्",
    "री": "रीङ्",
    "रुज": "रुजो",
    "रुद": "रुदिर्",
    "रुध": "रुधिर्",
    "रेभ": "रेभृ",
    "लङ्घ": "लघि",
    "लज्ज": "ओलस्जी",
    "लस्जी": "ओलस्जी",
    "लभ": "डुलभष्",
    "लभष्": "डुलभष्",
    "लिङ्ग": "लिगि",
    "लुप": "लुपॢ",
    "लू": "लूञ्",
    "लोक": "लोकृ",
    "लोच": "लोचृ",
}

NO_PREFIX_STRIP = {"डुल", "टुबि"}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_21_ra_la.py")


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
    (bdir / "batch_21_ra_la.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v21";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 21 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 21: enrich ra -> locr (50 core Dhatus with Dhatuvrtti, Sastra quotes & 184 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
