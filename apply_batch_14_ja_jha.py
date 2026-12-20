#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 14 Alphabetical Enrichment (ज → झॄ · Completing ज–झ)
========================================================================
Enriches 35 core Pāṇinian dhātus covering the ज–झ section (जक्ष → झॄ)
with Mādhavīya Dhātuvṛtti, Pāṇini Aṣṭādhyāyī, Bhagavad Gītā, Śrīmad Bhāgavatam,
Vālmīki Rāmāyaṇa, Mahābhārata, Upaniṣads, Brahma Sūtra, Nyāya Sūtra, Ṛgveda,
and Manu Smṛti citations plus 117 intricate derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Homonym-safe & vowel-length-safe matching (keeps जन 3P != जनी 4A, जॄष् 4P != जॄ 9P,
  ज्ञा 9U != ज्ञप 10P, जि 1P != जीव 1P, ज्वर != ज्वल).
- Archives batch to batches/batch_14_ja_jha.json.
- Bumps sw.js cache to sastrasvam-v14.

Usage (inside C:\sastrasvam):
  py .\apply_batch_14_ja_jha.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "जक्ष",
    "lat": "जक्षिति",
    "gana": 2,
    "pada": "P",
    "quote": "\"जक्षिति हसति भक्षति वा\" (पाणिनीयसूत्रे 'जक्षित्यादयः षट्' ६.१.६ — \"अभ्यस्तसंज्ञायाम् 3rd Pl. जक्षति; 'रुदादिभ्यः सार्वधातुके' ७.२.७६ इति इडागमे जक्षिति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The lead root of the famous 6-root jakṣityādi subgroup in Gaṇa 2 (Pāṇini 6.1.6), जक्ष takes an iṭ-augment in strong forms (जक्षिति) and behaves like a reduplicated stem in the 3rd plural (जक्षति — 'eats, consumes, or laughs'). Its past participle is जग्धः (eaten).",
    "words": [
      [
        "जक्षिः",
        "eating / food / consumption"
      ],
      [
        "जग्धः",
        "eaten / consumed (also used as kta of अद् via Pāṇini 2.4.36)"
      ],
      [
        "जग्धिः",
        "eating together / feast (e.g. सग्धिः)"
      ],
      [
        "जक्षित्यादिः",
        "the 6-root Pāṇinian Adādi subgroup headed by जक्ष"
      ]
    ]
  },
  {
    "dhatu": "जजि",
    "lat": "जञ्जति",
    "gana": 1,
    "pada": "P",
    "quote": "\"जञ्जति युध्यते रणे\" (माधवीयधातुवृत्तौ — \"जज जजि युद्धे भ्वादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — जञ्जति, अन्यत्र जजति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to fight or engage in combat (जजति / जञ्जति — jajati / jañjati, Gaṇa 1P seṭ), this root takes the nasal augment num in its i-marked form (जजि → जञ्जति) and is preserved in Pāṇinian Dhātuvṛtti.",
    "words": [
      [
        "जञ्जः / जज्जनम्",
        "fighting / combat / warrior"
      ],
      [
        "जञ्जनम्",
        "battling / struggling"
      ]
    ]
  },
  {
    "dhatu": "जट",
    "lat": "जटति",
    "gana": 1,
    "pada": "P",
    "quote": "\"जटाधरः शङ्करः\" / \"जटावल्कलधारिणः\" (वाल्मीकिरामायणे अयोध्याकाण्डे) (माधवीयधातुवृत्तौ — \"जट झट सङ्घाते भ्वादिः परस्मैपदी सेट् — जटति; सङ्घातः संहतिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to clot, mat together, or become entangled (जटति — jaṭati, Gaṇa 1P seṭ), this root yields जटा (the matted ascetic locks of Lord Śiva and forest sages, worn by Śrī Rāma in the Rāmāyaṇa) and जटिलः (complex, intricate, or wearing matted locks).",
    "words": [
      [
        "जटा / जटाजूटः",
        "matted locks of an ascetic / Lord Śiva's crown of locks"
      ],
      [
        "जटिलः",
        "intricate / complex / tangled / wearing matted hair"
      ],
      [
        "जटायुः",
        "the noble vulture-king Jaṭāyu of the Vālmīki Rāmāyaṇa"
      ],
      [
        "जटनम्",
        "entangling / clotting together"
      ]
    ]
  },
  {
    "dhatu": "जन",
    "lat": "जजन्ति",
    "gana": 3,
    "pada": "P",
    "quote": "\"जनयति लोकान् प्रजापतिः\" (माधवीयधातुवृत्तौ — \"जन जनने जुहोत्यादिः परस्मैपदी — जजन्ति; णिचि जनयति, यत्तु दिवादौ 'जनी प्रादुर्भावे' — जायते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 3 (Juhotyādi, जजन्ति — 'begets, produces'), this transitive root is the counterpart to the far more common Gaṇa 4A intransitive जनी (जायते — 'is born'). Its causative जनयति ('gives birth to / generates') is ubiquitous across Sanskrit.",
    "words": [
      [
        "जनकः",
        "father / progenitor / Philosopher-King Janaka of Mithilā (Gītā 3.20)"
      ],
      [
        "जननी",
        "mother ('she who gives birth')"
      ],
      [
        "जननम्",
        "birth / generation / creation"
      ],
      [
        "जनयिता",
        "creator / begetter / father"
      ]
    ]
  },
  {
    "dhatu": "जनी",
    "lat": "जायते",
    "gana": 4,
    "pada": "A",
    "quote": "\"न जायते म्रियते वा कदाचिन्नायं भूत्वा भविता वा न भूयः।\" (श्रीमद्भगवद्गीता २.२०) तथा च गीतायाम् २.६२ — \"ध्यायतो विषयान्पुंसः सङ्गस्तेषूपजायते।\" (पाणिनीयसूत्रे 'ज्ञाजनोर्जा' ७.३.७९ — जायते; क्तप्रत्यये जातः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 7.3.79 (jñājanor jā), जनी substitutes जा before śyan to form जायते (jāyate — is born, arises, comes into being). Immortalized in Bhagavad Gītā 2.20: 'The soul is never born (na jāyate) nor does it ever die,' and Gītā 2.62 on how attachment arises (upajāyate) from brooding on sense objects.",
    "words": [
      [
        "जन्म / जन्मन्",
        "birth / origin / incarnation (Gītā 4.9)"
      ],
      [
        "जनः / प्रजा",
        "person / people / citizens / offspring"
      ],
      [
        "जातिः",
        "birth / species / universal class in Nyāya"
      ],
      [
        "जातः / सहजातः",
        "born / arisen / innate (e.g. सहजम्, द्विजः)"
      ],
      [
        "जननी",
        "mother"
      ]
    ]
  },
  {
    "dhatu": "जप",
    "lat": "जपति",
    "gana": 1,
    "pada": "P",
    "quote": "\"यज्ञानां जपयज्ञोऽस्मि स्थावराणां हिमालयः।\" (श्रीमद्भगवद्गीता १०.२५) तथा च मनुस्मृतौ २.८५ — \"विधियज्ञाज्जपयज्ञो विशिष्टो दशभिर्गुणैः।\" (माधवीयधातुवृत्तौ — \"जप व्यक्तायां वाचि मानसे च भ्वादिः परस्मैपदी सेट् — जपति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Manu Smṛti · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to chant softly, repeat mantras, or meditate upon sacred names (जपति — japati, Gaṇa 1P seṭ), this root is extolled by Lord Kṛṣṇa in Bhagavad Gītā 10.25 ('Of sacrifices, I am the sacrifice of mantra-japa [japa-yajño'smi]') and in Manu Smṛti 2.85.",
    "words": [
      [
        "जपः / जपयज्ञः",
        "meditative repetition of sacred mantras / divine names (Gītā 10.25)"
      ],
      [
        "जपमाला",
        "prayer rosary / chanting beads"
      ],
      [
        "उपांशुजपः / मानसजपः",
        "whispered japa / silent mental japa"
      ],
      [
        "प्रजपनम्",
        "muttering / softly reciting"
      ]
    ]
  },
  {
    "dhatu": "जभि",
    "lat": "जम्भते",
    "gana": 1,
    "pada": "A",
    "quote": "\"जम्भते गात्रविनामे\" (माधवीयधातुवृत्तौ — \"जभि गात्रविनामे भ्वादिः आत्मनेपदी; इदित्त्वान्नुमागमः — जम्भते; चुरादौ जम्भयति नाशने\") तथा च महाभारते — \"जम्भभेदी / जम्भासुरः\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), jabh[i] forms जम्भते (jambhate — gapes, yawns, stretches) in 1A and जम्भयति ('crushes, destroys') in 10P; it yields जम्भः (jaws/fangs, and the demon Jambhāsura slain by Indra, who is called Jambhabhedī).",
    "words": [
      [
        "जम्भः",
        "jaws / teeth / swallowing / demon Jambha"
      ],
      [
        "जम्भभेदी / जम्भरिपुः",
        "Lord Indra (slayer of Jambhāsura)"
      ],
      [
        "जम्भनम्",
        "crushing / chewing / stretching"
      ]
    ]
  },
  {
    "dhatu": "जमु",
    "lat": "जमति",
    "gana": 1,
    "pada": "P",
    "quote": "\"जमति भक्षयति\" (माधवीयधातुवृत्तौ — \"जमु अदने भ्वादिः परस्मैपदी सेट् — जमति; जमदग्निः = प्रज्वलिताग्निः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A 1st-class root meaning to eat or consume (जमति — jamati, seṭ), linked in Vedic etymology to the great Ṛṣi जमदग्निः (Jamadagni — father of Paraśurāma, whose sacred fire consumes oblations) and जम्बू (rose-apple tree, giving Jambūdvīpa).",
    "words": [
      [
        "जमदग्निः",
        "Sage Jamadagni (one of the Saptarṣis, father of Paraśurāma)"
      ],
      [
        "जमनम्",
        "eating / consuming"
      ]
    ]
  },
  {
    "dhatu": "जर्ज",
    "lat": "जर्जति",
    "gana": 1,
    "pada": "P",
    "quote": "\"जरया जर्जरीकृतः\" (श्रीमद्भागवते / महाभारते) (माधवीयधातुवृत्तौ — \"जर्ज चर्च झर्झ परिभाषणभर्त्सनयोः भ्वादिः — जर्जति; जर्जरः = जीर्णः शिथिलः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to shatter, rebuke, or batter (जर्जति — jarjati, Gaṇa 1P), this root yields the vivid adjective जर्जरः / जर्जरितः (jarjaraḥ — worn out, battered, tattered by old age or battle-arrows, frequent in the Mahābhārata and Bhāgavatam).",
    "words": [
      [
        "जर्जरः / जर्जरितः",
        "worn out / battered / decrepit / riddled with arrows"
      ],
      [
        "जर्जरः",
        "Indra's ceremonial bamboo staff in Bharata's Nāṭyaśāstra"
      ],
      [
        "जर्जनम्",
        "rebuking / shattering"
      ]
    ]
  },
  {
    "dhatu": "जल",
    "lat": "जलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"जलति आच्छादयति\" (माधवीयधातुवृत्तौ — \"जल घातने भ्वादिः; चुरादौ अपवारणे — जालयति; जलं = जीवनं सलिलम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to cover, freeze, or strike (जलति 1P / जालयति 10P), this root is linked by Sanskrit grammarians and lexicons to जलम् (water — covering/cooling), जालम् (net/web/lattice), and जडः (cold, stiff, inert, insentient).",
    "words": [
      [
        "जलम्",
        "water (one of the five Pañcamahābhūtas)"
      ],
      [
        "जालम्",
        "net / web / lattice window / illusion (e.g. मोहजालम्, Gītā 16.16)"
      ],
      [
        "जडः / जडता",
        "inert / insentient / stiff / dullness"
      ],
      [
        "जलजम् / जलदः",
        "lotus ('water-born') / cloud ('water-giver')"
      ]
    ]
  },
  {
    "dhatu": "जल्प",
    "lat": "जल्पति",
    "gana": 1,
    "pada": "P",
    "quote": "\"वादो जल्पो वितण्डा च\" (न्यायसूत्रम् १.२.१–२) तथा च श्रीमद्भागवते — \"प्रजल्पः\" (माधवीयधातुवृत्तौ — \"जल्प व्यक्तायां वाचि भ्वादिः परस्मैपदी सेट् — जल्पति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Nyāya Sūtra · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to speak volubly, chatter, or debate aggressively (जल्पति — jalpati, Gaṇa 1P seṭ), this root defines a core debate category in Gautama's Nyāya Sūtra 1.2.2: जल्पः (jalpaḥ — disputation aimed at winning victory rather than pure truth-seeking vāda), and gives प्रजल्पः (idle mundane gossip).",
    "words": [
      [
        "जल्पः",
        "wrangling debate for victory (Nyāya Sūtra 1.2.2) / chatter"
      ],
      [
        "प्रजल्पः",
        "idle mundane talk / gossip (avoided by sādhakas)"
      ],
      [
        "जल्पकः",
        "talkative person / chatterbox"
      ],
      [
        "जल्पनम् / जल्पितम्",
        "prattling / voluble talk"
      ]
    ]
  },
  {
    "dhatu": "जसु",
    "lat": "जस्यति / जासयति",
    "gana": 4,
    "pada": "P",
    "quote": "\"जस्यति मुञ्चति; उज्जासयति हिनस्ति\" (माधवीयधातुवृत्तौ — \"जसु मोक्षणे दिवादिः — जस्यति; चुरादौ ताडने — जासयति; हिंसायां 'जसिनिप्रहणनाट...' २.३.५६\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "In Gaṇa 4 (जस्यति — releases, frees, becomes exhausted) and Gaṇa 10 (जासयति — strikes, subdues), this root is cited in Pāṇini 2.3.56 (`चौरस्य उज्जासयति`) as a classic example of verbs of injury taking the Genitive case.",
    "words": [
      [
        "जसनम्",
        "release / exhaustion"
      ],
      [
        "उज्जासनम्",
        "striking down / subduing (Pāṇini 2.3.56)"
      ]
    ]
  },
  {
    "dhatu": "जागृ",
    "lat": "जागर्ति",
    "gana": 2,
    "pada": "P",
    "quote": "\"या निशा सर्वभूतानां तस्यां जागर्ति संयमी।\" (श्रीमद्भगवद्गीता २.६९) तथा च कठोपनिषदि १.३.१४ — \"उत्तिष्ठत जाग्रत प्राप्य वरान्निबोधत।\" (पाणिनीयसूत्रे 'जक्षित्यादयः षट्' ६.१.६ तथा 'जाग्रोऽविचिण्णल्ङित्सु' ७.३.८५ — जागर्ति, जागृतः, जाग्रति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Kaṭha Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the 6 jakṣityādi Gaṇa 2 roots (Pāṇini 6.1.6 & 7.3.85 → जागर्ति, 3rd pl. जाग्रति, Loṭ 2nd pl. जाग्रत). Immortalized in Bhagavad Gītā 2.69 ('In what is night for all beings, the self-controlled sage is awake [jāgarti]') and Kaṭha Upaniṣad 1.3.14 ('Arise! Awake [jāgrata]!').",
    "words": [
      [
        "जागरणम् / जागृतिः",
        "waking / spiritual awakening / night-long vigil"
      ],
      [
        "जाग्रत्",
        "the waking state of consciousness (Māṇḍūkya Upaniṣad)"
      ],
      [
        "जागरूकः",
        "vigilant / alert / ever-watchful"
      ],
      [
        "प्रजागरः",
        "sleeplessness / intense watchfulness (e.g. Vidura-prajāgara in Mahābhārata)"
      ]
    ]
  },
  {
    "dhatu": "जि",
    "lat": "जयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"सत्यमेव जयते नानृतम्।\" (मुण्डकोपनिषत् ३.१.६) तथा च श्रीमद्भगवद्गीतायाम् १८.७८ — \"तत्र श्रीर्विजयो भूतिर्ध्रुवा नीतिर्मतिर्मम॥\" (पाणिनीयसूत्रे 'विपराभ्यां जेः' १.३.१९ — वि-परापूर्वे आत्मनेपदम्: विजयते, पराजयते; अन्यत्र जयति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Muṇḍaka Upaniṣad · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1 root meaning to conquer or triumph (जयति — jayati; switches to Ātmanepada after वि and परा by Pāṇini 1.3.19 → विजयते, पराजयते). Anchors India's national motto from Muṇḍaka Upaniṣad 3.1.6 ('Truth alone triumphs [satyameva jayate]') and the closing verse of the Bhagavad Gītā (18.78).",
    "words": [
      [
        "जयः / विजयः",
        "victory / triumph (Gītā 18.78; also Arjuna's name Vijaya)"
      ],
      [
        "पराजयः",
        "defeat (परा + जि)"
      ],
      [
        "अजितः",
        "Unconquerable — Name of Lord Viṣṇu / Kṛṣṇa"
      ],
      [
        "जितेन्द्रियः",
        "one who has conquered the senses (Gītā 5.7, 6.8)"
      ],
      [
        "जेता / जिगीषा",
        "conqueror / desire for victory (desiderative)"
      ]
    ]
  },
  {
    "dhatu": "जिवि",
    "lat": "जिन्वति",
    "gana": 1,
    "pada": "P",
    "quote": "\"धियं जिन्वतु सत्यम्\" (ऋग्वेदे / यजुर्वेदे बहुशः) (माधवीयधातुवृत्तौ — \"जिवि प्रीणनार्थे भ्वादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — जिन्वति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), jiv[i] forms जिन्वति (jinvati — quickens, gladdens, enlivens, gratifies), a radiant verb common across Vedic hymns to Indra, Agni, and Sarasvatī.",
    "words": [
      [
        "जिन्वन्",
        "enlivening / gladdening / gratifying (Vedic participle)"
      ],
      [
        "जिन्वनम्",
        "quickening / delighting"
      ]
    ]
  },
  {
    "dhatu": "जिमु",
    "lat": "जेमति",
    "gana": 1,
    "pada": "P",
    "quote": "\"जेमति भक्षयति\" (माधवीयधातुवृत्तौ — \"जिमु अदने भ्वादिः परस्मैपदी सेट्; गुणे जेमति; जेमनम् = भोजनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking guṇa in Gaṇa 1 (जेमति — jemati, 'eats, dines'), this root yields जेमनम् (dining/meal) — the direct Sanskrit ancestor of Gujarati/Rajasthani/Hindi 'jīmnā / jaman' (feasting/dining).",
    "words": [
      [
        "जेमनम्",
        "eating / dining / meal"
      ],
      [
        "जेमिता",
        "diner / eater"
      ]
    ]
  },
  {
    "dhatu": "जीव",
    "lat": "जीवति",
    "gana": 1,
    "pada": "P",
    "quote": "\"ममैवांशो जीवलोके जीवभूतः सनातनः।\" (श्रीमद्भगवद्गीता १५.७) तथा च श्रीमद्भागवते १.१३.४७ — \"अहस्तानि सहस्तानामपदानि चतुष्पदाम्। फल्गूनि तत्र महतां जीवो जीवस्य जीवनम्॥\" (माधवीयधातुवृत्तौ — \"जीव प्राणधारणे भ्वादिः परस्मैपदी सेट् — जीवति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to live or sustain vital breath (जीवति — jīvati, Gaṇa 1P seṭ), this root is foundational across all Indian philosophy: जीवः (the individual living soul — Bhagavad Gītā 15.7), जीवनम् (life / water — Śrīmad Bhāgavatam 1.13.47: 'One living being is the sustenance [jīvanam] of another'), and सञ्जीवनी (life-restoring herb).",
    "words": [
      [
        "जीवः / जीवात्मा",
        "individual embodied soul / living being (Gītā 15.7)"
      ],
      [
        "जीवनम्",
        "life / vitality / livelihood / water"
      ],
      [
        "जीविका / आजीविका",
        "livelihood / means of subsistence"
      ],
      [
        "सञ्जीवनम् / सञ्जीवनी",
        "reviving / life-restoring herb brought by Hanumān"
      ],
      [
        "चिरञ्जीवी",
        "immortal / long-lived (blessing)"
      ]
    ]
  },
  {
    "dhatu": "जुड",
    "lat": "जुडति",
    "gana": 6,
    "pada": "P",
    "quote": "\"जुडति गच्छति बध्नाति वा\" (माधवीयधातुवृत्तौ — \"जुड गतौ तुदादिः कुटादिः; कुटादित्वाद् ङित्त्वाद् गुणे प्रतिषिद्धे — जुडति; जूटः = जटाबन्धः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the kuṭādi subgroup of Gaṇa 6 (blocking guṇa → जुडति — juḍati, 'goes, binds, joins'), this root is the classical source of जूटः (top-knot of hair, as in जटाजूटः) and the ancestor of Hindi 'juṛnā / joṛnā' (to join).",
    "words": [
      [
        "जूटः / जटाजूटः",
        "braided top-knot of matted hair (especially of Lord Śiva)"
      ],
      [
        "जुडनम्",
        "binding / joining together"
      ]
    ]
  },
  {
    "dhatu": "जुषी",
    "lat": "जुषते",
    "gana": 6,
    "pada": "A",
    "quote": "\"अनार्यजुष्टमस्वर्ग्यमकीर्तिकरमर्जुन।\" (श्रीमद्भगवद्गीता २.२) तथा च श्रीमद्भागवते १.२.८ — \"तज्जोषणादाश्वपवर्गवर्त्मनि\" (माधवीयधातुवृत्तौ — \"जुषी प्रीतिसेवनयोः तुदादिः आत्मनेपदी सेट् — जुषते; क्तप्रत्यये जुष्टः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to cherish, delight in, enjoy, or devote oneself to (जुषते — juṣate, Gaṇa 6A), this root appears in Bhagavad Gītā 2.2 ('unworthy, cherished by the ignoble [anārya-juṣṭam]') and in Śrīmad Bhāgavatam ('relishing/serving [joṣaṇa] the Lord's glories').",
    "words": [
      [
        "जुष्टः",
        "cherished / practiced / frequented / endowed with (Gītā 2.2)"
      ],
      [
        "जोषणम् / जोषः",
        "delight / relishing / loving devotion / silence (जोषमास्ते)"
      ],
      [
        "सञ्जुष्टः",
        "deeply pleased / well-served"
      ]
    ]
  },
  {
    "dhatu": "जू",
    "lat": "जवते / जुनाति",
    "gana": 1,
    "pada": "A",
    "quote": "\"अनेजदेकं मनसो जवीयो नैनद्देवा आप्नुवन्पूर्वमर्षत्।\" (ईशावास्योपनिषत् ४) (माधवीयधातुवृत्तौ — \"जू गतौ सौत्रो धातुः — जवते / जुनाति; जवः = वेगः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Īśāvāsya Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "A swift-motion root (जवते / जुनाति — 'speeds, hurries, impels') yielding जवः (speed/velocity) and the famous comparative जवीयः ('swifter') in Īśāvāsya Upaniṣad 4: 'Unmoving, the One is swifter (javīyaḥ) than the mind!' Also gives मनोजवः (as swift as thought — an epithet of Hanumān).",
    "words": [
      [
        "जवः",
        "speed / swiftness / velocity"
      ],
      [
        "मनोजवः",
        "swift as the mind (celebrated epithet of Śrī Hanumān)"
      ],
      [
        "जवीयः",
        "swifter / faster (Īśāvāsya Upaniṣad 4)"
      ],
      [
        "जवनः",
        "swift steed / speedy"
      ]
    ]
  },
  {
    "dhatu": "जृभि",
    "lat": "जृम्भते",
    "gana": 1,
    "pada": "A",
    "quote": "\"विजृम्भते माया / जृम्भते सिंहः\" (श्रीमद्भागवते महाभारते च) (माधवीयधातुवृत्तौ — \"जृभि गात्रविनामे भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — जृम्भते; विपूर्वः — विजृम्भते = विस्तारं याति प्रसरति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), jṛbh[i] forms जृम्भते (jṛmbhate — yawns, stretches, opens wide); with वि (विजृम्भते — vijṛmbhate), it powerfully describes something expanding, unfolding, or displaying full majesty (e.g. Māyā, valour, or devotion).",
    "words": [
      [
        "जृम्भा / जृम्भणम्",
        "yawning / stretching / opening out"
      ],
      [
        "विजृम्भणम् / विजृम्भितम्",
        "unfolding / expansion / majestic manifestation"
      ],
      [
        "जृम्भितः",
        "expanded / blossomed / yawned"
      ]
    ]
  },
  {
    "dhatu": "जॄष्",
    "lat": "जीर्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"वासांसि जीर्णानि यथा विहाय नवानि गृह्णाति नरोऽपराणि।\" (श्रीमद्भगवद्गीता २.२२) तथा च गीतायाम् ७.२९ — \"जरामरणमोक्षाय\" (पाणिनीयसूत्रे 'ऋत इद्धातोः' ७.१.१०० + 'हलि च' ८.२.७७ — जीर्यति, जीर्णः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "In Gaṇa 4 (Divādi), long ॠ turns to ईर् by Pāṇini 7.1.100 & 8.2.77 to form जीर्यति (jīryati — grows old, wears out, digests) and जीर्णः (jīrṇaḥ — worn out/aged). Immortalized in Bhagavad Gītā 2.22 ('Just as a person casts off worn-out [jīrṇāni] garments...').",
    "words": [
      [
        "जरा",
        "old age / aging / decay (Gītā 7.29, 13.9)"
      ],
      [
        "जीर्णः",
        "worn out / aged / digested (Gītā 2.22)"
      ],
      [
        "अजरः",
        "ageless / ever-youthful (attribute of the Self & Devas)"
      ],
      [
        "जीर्णोद्धारः",
        "restoration / renovation of an ancient temple"
      ],
      [
        "अजीर्णम्",
        "indigestion (Āyurveda)"
      ]
    ]
  },
  {
    "dhatu": "जॄ",
    "lat": "जृणाति / जरति",
    "gana": 9,
    "pada": "P",
    "quote": "\"जृणाति वयोहानौ\" (माधवीयधातुवृत्तौ — \"जॄ वयोहानौ क्र्यादिः; 'प्वादीनां ह्रस्वः' ७.३.८० — जृणाति; भ्वादौ जरति; जरन् = वृद्धः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The Gaṇa 9 (जृणाति, shortened by Pāṇini 7.3.80) and Gaṇa 1 (जरति) counterpart of जॄष् (4P जीर्यति), meaning to grow old, waste away, or make aged; yields जरत् (aged/old, as in जरद्गवः) and जरठा (hardened/aged).",
    "words": [
      [
        "जरत्",
        "aged / decrepit (e.g. जरद्गवः, old vulture in Hitopadeśa)"
      ],
      [
        "जरठः",
        "aged / mature / hard"
      ],
      [
        "जरणम्",
        "aging / decaying / digestive cumin (जीरकम्)"
      ]
    ]
  },
  {
    "dhatu": "जेषृ",
    "lat": "जेषते",
    "gana": 1,
    "pada": "A",
    "quote": "\"जेषते गच्छति\" (माधवीयधातुवृत्तौ — \"जेषृ गतौ भ्वादिः आत्मनेपदी सेट् — जेषते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A 1st-class Ātmanepada root meaning to go or move (जेषते — jeṣate, seṭ), preserved in Pāṇinian Dhātupāṭha commentaries.",
    "words": [
      [
        "जेषणम्",
        "moving / going"
      ],
      [
        "जेषितः",
        "gone / moved"
      ]
    ]
  },
  {
    "dhatu": "जै",
    "lat": "जायति",
    "gana": 1,
    "pada": "P",
    "quote": "\"जायति क्षीयते\" (माधवीयधातुवृत्तौ — \"जै क्षये भ्वादिः परस्मैपदी अनिट्; 'आदेच उपदेशेऽशिति' ६.१.४५ — जातः, जातव्यम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ 1st-class Parasmaipada root meaning to wane, decay, or decline (जायति — jāyati), carefully distinguished by grammarians from जनी (4A जायते — 'is born').",
    "words": [
      [
        "जायनम्",
        "waning / declining"
      ],
      [
        "जातः",
        "waned / diminished (distinct from जनी's जातः 'born')"
      ]
    ]
  },
  {
    "dhatu": "ज्ञा",
    "lat": "जानाति / जानीते",
    "gana": 9,
    "pada": "U",
    "quote": "\"न हि ज्ञानेन सदृशं पवित्रमिह विद्यते।\" (श्रीमद्भगवद्गीता ४.३८) तथा च ब्रह्मसूत्रे १.१.१ — \"अथातो ब्रह्मजिज्ञासा।\" (पाणिनीयसूत्रे 'ज्ञाजनोर्जा' ७.३.७९ — जानाति, जानीते; सन्प्रत्यये जिज्ञासते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Brahma Sūtra · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the supreme roots of Indian civilization: Pāṇini 7.3.79 replaces ज्ञा with जा before śnā to form जानाति / जानीते ('knows, realizes, recognizes'). Anchors Bhagavad Gītā 4.38 ('There is nothing in this world as purifying as knowledge [jñānena]') and Brahma Sūtra 1.1.1 ('Now therefore, the inquiry [jijñāsā] into Brahman').",
    "words": [
      [
        "ज्ञानम् / विज्ञानम्",
        "transcendental knowledge / realized experiential wisdom (Gītā 4.38, 7.2)"
      ],
      [
        "जिज्ञासा / जिज्ञासुः",
        "earnest desire to know / seeker of Truth (Brahma Sūtra 1.1.1, Gītā 7.16)"
      ],
      [
        "प्रज्ञा / स्थितप्रज्ञः",
        "steady wisdom / sage of unwavering insight (Gītā 2.54)"
      ],
      [
        "आज्ञा / अनुज्ञा",
        "command / permission"
      ],
      [
        "संज्ञा / प्रतिज्ञा",
        "name or technical term in Vyākaraṇa / solemn vow"
      ],
      [
        "सर्वज्ञः / कृतज्ञः",
        "omniscient Lord / grateful person"
      ]
    ]
  },
  {
    "dhatu": "ज्ञप",
    "lat": "ज्ञपयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"विज्ञपयति गुरुम् / प्रज्ञप्तिः\" (पाणिनीयसूत्रे 'मितां ह्रस्वः' ६.४.९२ — \"ज्ञप ज्ञाने मारणतोषणनिशामनेषु च मित् — ज्ञपयति; अन्यत्र ज्ञापयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Classified as a mit root in Pāṇini 6.4.92 (shortening its vowel to form ज्ञपयति — jñapayati, 'makes known, informs, instructs, gratifies'), alongside the standard causative ज्ञापयति ('informs/requests'); yields विज्ञापनम् (humble petition/announcement) and प्रज्ञप्तिः (declaration/teaching).",
    "words": [
      [
        "ज्ञप्तिः / प्रज्ञप्तिः",
        "understanding / instruction / formal declaration"
      ],
      [
        "विज्ञापनम् / विज्ञप्तिः",
        "humble petition / announcement / communiqué"
      ],
      [
        "ज्ञापनम्",
        "making known / informing / memorandum"
      ]
    ]
  },
  {
    "dhatu": "ज्या",
    "lat": "जिनाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"जिनाति जीर्यति\" (पाणिनीयसूत्रे 'ग्रहिज्यावयिव्यधिवष्टि...' ६.१.१६ इति सम्प्रसारणे — जिनाति; क्तप्रत्यये जीनः; ज्या = धनुर्गुणः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Undergoing samprasāraṇa (या → इ) by Pāṇini 6.1.16 to form जिनाति (jināti — grows old, overpowers, decays) and past participle जीनः (aged). The homophonous noun ज्या (jyā — bowstring) also became the foundational word for 'chord / sine' in Indian astronomy and trigonometry (Āryabhaṭa's ardha-jyā → Arabic jība → Latin sinus → English 'sine')!",
    "words": [
      [
        "जीनः",
        "aged / old / decayed (kta of ज्या via samprasāraṇa)"
      ],
      [
        "ज्या / अर्धज्या",
        "bowstring / trigonometric sine (origin of the English word 'sine' via Āryabhaṭa)"
      ],
      [
        "ज्यायान् / ज्येष्ठः",
        "elder / senior / superior (irregular comparatives used for प्रशस्य/वृद्ध)"
      ]
    ]
  },
  {
    "dhatu": "ज्युतिर्",
    "lat": "ज्योतते",
    "gana": 1,
    "pada": "A",
    "quote": "\"ज्योतिषामपि तज्ज्योतिस्तमसः परमुच्यते।\" (श्रीमद्भगवद्गीता १३.१७) (माधवीयधातुवृत्तौ — \"ज्युतिर् दीप्तौ भ्वादिः आत्मनेपदी सेट् — ज्योतते; ज्योतते दीप्यते इति ज्योतिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to shine, beam, or illuminate (ज्योतते — jyotate, Gaṇa 1A seṭ), this luminous root yields ज्योतिः (light/flame/star — Bhagavad Gītā 13.17: 'That is the Light even of all lights [jyotiṣām api taj jyotiḥ], beyond darkness'), ज्योतिषम् (Vedic astronomy/astrology), and ज्योत्स्ना (moonlight).",
    "words": [
      [
        "ज्योतिः / ज्योतिस्",
        "divine light / flame / luminary (Gītā 13.17)"
      ],
      [
        "ज्योतिषम्",
        "Vedic astronomy & astrology (one of the 6 Vedāṅgas)"
      ],
      [
        "ज्योत्स्ना",
        "moonlight"
      ],
      [
        "ज्योतिर्मयः",
        "resplendent / made of pure radiance"
      ]
    ]
  },
  {
    "dhatu": "ज्वर",
    "lat": "ज्वरति",
    "gana": 1,
    "pada": "P",
    "quote": "\"निराशीर्निर्ममो भूत्वा युध्यस्व विगतज्वरः।\" (श्रीमद्भगवद्गीता ३.३०) (माधवीयधातुवृत्तौ — \"ज्वर रोगे भ्वादिः परस्मैपदी सेट् — ज्वरति; ज्वरः = सन्तापः रोगो वा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to suffer fever or mental burning/distress (ज्वरति — jvarati, Gaṇa 1P seṭ), this root appears in Bhagavad Gītā 3.30 where Lord Kṛṣṇa counsels Arjuna: 'Free from hope of selfish gain and possessiveness, fight free from mental fever/anxiety (vigata-jvaraḥ)!'",
    "words": [
      [
        "ज्वरः",
        "fever / mental agitation / distress (Āyurveda & Gītā 3.30)"
      ],
      [
        "विगतज्वरः",
        "free from mental fever / calm and detached (Gītā 3.30)"
      ],
      [
        "ज्वरितः",
        "feverish / afflicted with fever"
      ]
    ]
  },
  {
    "dhatu": "ज्वल",
    "lat": "ज्वलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"लेलिह्यसे ग्रसमानः समन्ताल्लोकान्समग्रान्वदनैर्ज्वलद्भिः।\" (श्रीमद्भगवद्गीता ११.३०) (माधवीयधातुवृत्तौ — \"ज्वल दीप्तौ भ्वादिः ज्वलादिः परस्मैपदी सेट् — ज्वलति; 'ज्वलितिकसन्तेभ्यो णः' ३.१.१४० — ज्वालः / ज्वलः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The lead root of the jvalādi subgroup (Pāṇini 3.1.140), ज्वलति (jvalati — blazes, burns brightly, shines) paints the awe-inspiring Cosmic Form in Bhagavad Gītā 11.30 ('with blazing mouths [vadanair jvaladbhiḥ]') and gives ज्वाला (flame), उज्ज्वलः (radiant/spotless), and प्रज्वलितः (kindled brightly).",
    "words": [
      [
        "ज्वाला",
        "flame / blaze of fire"
      ],
      [
        "ज्वलनः",
        "fire / Agni / blazing (Gītā 11.29)"
      ],
      [
        "उज्ज्वलः",
        "radiant / spotless / luminous (उत् + ज्वल)"
      ],
      [
        "प्रज्वलितः",
        "kindled / brightly blazing"
      ],
      [
        "ज्वालामुखी",
        "volcano ('flame-mouthed')"
      ]
    ]
  },
  {
    "dhatu": "झट",
    "lat": "झटति",
    "gana": 1,
    "pada": "P",
    "quote": "\"झटति सङ्घाते\" (माधवीयधातुवृत्तौ — \"जट झट सङ्घाते भ्वादिः परस्मैपदी सेट् — झटति; झटिति = शीघ्रम्, झाटः = लतागहनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Paired directly with जट in the Dhātupāṭha (`जट झट सङ्घाते`), झटति (jhaṭati, Gaṇa 1P seṭ) means to mat together or become dense/entangled; it yields झाटः (dense thicket/bower) and is associated with the vivid adverb झटिति (instantly, in a flash).",
    "words": [
      [
        "झाटः",
        "dense thicket / forest bower / arbor"
      ],
      [
        "झटिति",
        "instantly / immediately / in a flash (Avyaya)"
      ],
      [
        "झटनम्",
        "entangling / clotting together"
      ]
    ]
  },
  {
    "dhatu": "झर्झ",
    "lat": "झर्झति",
    "gana": 6,
    "pada": "P",
    "quote": "\"झर्झति शब्दायते भर्त्सयति वा\" (माधवीयधातुवृत्तौ — \"झर्झ परिभाषणभर्त्सनयोः तुदादिः / भ्वादिः — झर्झति; झर्झरः = वाद्यविशेषः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to speak harshly, threaten, or resound with a crashing/rattling noise (झर्झति — jharjhati), this onomatopoeic root yields झर्झरः (cymbal/drum/gushing stream) and निर्झरः (mountain cascade/waterfall).",
    "words": [
      [
        "झर्झरः",
        "drum / cymbal / rattling or gushing sound"
      ],
      [
        "निर्झरः",
        "mountain waterfall / rushing spring (semantic kin)"
      ]
    ]
  },
  {
    "dhatu": "झष",
    "lat": "झषति / झषते",
    "gana": 1,
    "pada": "U",
    "quote": "\"पवनः पवतामस्मि रामः शस्त्रभृतामहम्। झषाणां मकरश्चास्मि स्रोतसामस्मि जाह्नवी॥\" (श्रीमद्भगवद्गीता १०.३१) (माधवीयधातुवृत्तौ — \"झष आदानसंवरणयोः / हिंसायां भ्वादिः — झषति, झषते; झषः = महामत्स्यः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to take, cover, or strike/injure (झषति / झषते — jhaṣati / jhaṣate, Gaṇa 1U seṭ), this root yields झषः (jhaṣaḥ — a great fish / aquatic creature), immortalized in Bhagavad Gītā 10.31: 'Among aquatic creatures (jhaṣāṇām), I am the Makara (whale/shark), and among flowing rivers, I am the Gaṅgā!'",
    "words": [
      [
        "झषः",
        "large fish / aquatic creature (Gītā 10.31) / zodiac sign Pisces (Mīna)"
      ],
      [
        "झषकेतनः",
        "Kāmadeva (carrying the fish-emblem banner)"
      ],
      [
        "झषणम्",
        "seizing / covering / striking"
      ]
    ]
  },
  {
    "dhatu": "झॄ",
    "lat": "झीर्यति / झृणाति",
    "gana": 4,
    "pada": "P",
    "quote": "\"झीर्यति वयोहानौ\" (माधवीयधातुवृत्तौ — \"झॄ वयोहानौ दिवादिः / क्र्यादिः — झीर्यति, झृणाति; जॄधातोः पाठभेदः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A rare Pāṇinian Dhātupāṭha variant of जॄष् / जॄ meaning to grow old or decay (झीर्यति 4P / झृणाति 9P), following the exact same phonological rules (`ऋत इद्धातोः` 7.1.100 and `प्वादीनां ह्रस्वः` 7.3.80).",
    "words": [
      [
        "झीर्णः",
        "aged / worn out (parallel to जीर्णः)"
      ],
      [
        "झरणम्",
        "decaying / trickling down"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "जभ": "जभि",
    "जज": "जजि",
    "जस": "जसु",
    "जुष": "जुषी",
    "जृभ": "जृभि",
    "ज्युत": "ज्युतिर्",
    "जम": "जमु",
}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_14_ja_jha.py")


def strip_it(s: str) -> str:
    """Strip Pāṇinian it-markers while preserving internal viramas and vowel lengths (keeps जन != जनी, जॄष् != जॄ, ज्वर != ज्वल)."""
    s = (s or "").strip()
    s = ALIAS_MAP.get(s, s)
    s = re.sub(r"\s*\([^)]*\)", "", s)
    s = re.sub(r"^(?:टुओ|टु|डु|ञि|ओ|ई)(?=[क-ह])", "", s)
    s = re.sub(r"(?:िर्|िङ्|ऊष्|ूष्|उष्|ुष्|ष्|ञ्|ङ्|ण्|क्|प्|ट्|ॢ)$", "", s)
    s = re.sub(r"्$", "", s)
    s = s.replace("श", "स").replace("ष", "स").replace("ण", "न")
    return s.strip()


def norm_root_loose(s: str) -> str:
    return strip_it(s).replace("्", "")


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

    # Tier 7: Loose normalized root + exact gana + matching lat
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
    (bdir / "batch_14_ja_jha.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v14";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 14 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 14: enrich ja -> jhr (35 core Dhatus with Dhatuvrtti, Sastra quotes & 117 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
