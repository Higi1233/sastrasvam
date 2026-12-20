#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 12 Alphabetical Enrichment (ग → घ्रा · Completing ग–घ)
=========================================================================
Enriches 39 core Pāṇinian dhātus covering the ग–घ section (गण → घ्रा)
with Mādhavīya Dhātuvṛtti, Pāṇini Aṣṭādhyāyī, Bhagavad Gītā, Śrīmad Bhāgavatam,
Vālmīki Rāmāyaṇa, Mahābhārata, Upaniṣads, and Manu Smṛti citations plus
140 intricate derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Safe homonym & conjunct matching (never merges गर्ह 1A into ग्रह 9U or गृ 1P into गॄ 6P/9P).
- Archives batch to batches/batch_12_ga_gha.json.
- Bumps sw.js cache to sastrasvam-v12.

Usage (inside C:\sastrasvam):
  py .\apply_batch_12_ga_gha.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "गण",
    "lat": "गणयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"गणानां त्वा गणपतिं हवामहे।\" (ऋग्वेदः २.२३.१) तथा च श्रीमद्भागवते १०.३५ — \"अगणितगुणः\" (माधवीयधातुवृत्तौ — \"गण संख्याने चुरादिः कथादिः; अदन्तत्वाद् वृद्ध्यभावः — गणयति; संख्यानं गणनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the kathādi subgroup of Gaṇa 10 (Curādi), गण retains its short vowel (no *gāṇayati) to form गणयति (gaṇayati — counts, reckons, regards); from it come गणः (host/group), गणपतिः (Lord Gaṇeśa, Ṛgveda 2.23.1), गणना (calculation), and गणितम् (mathematics).",
    "words": [
      [
        "गणः",
        "group / host / troop of attendants / syllabic foot in Chandas"
      ],
      [
        "गणपतिः / गणेशः",
        "Lord Gaṇeśa — Leader of the Gaṇas"
      ],
      [
        "गणना / गणितम्",
        "counting / calculation / mathematics"
      ],
      [
        "अगणितः / अगण्यः",
        "innumerable / priceless / beyond reckoning"
      ],
      [
        "परिगणनम्",
        "enumeration / complete tally"
      ]
    ]
  },
  {
    "dhatu": "गड",
    "lat": "गडति",
    "gana": 1,
    "pada": "P",
    "quote": "\"गडति देवो जलम्\" (माधवीयधातुवृत्तौ — \"गड सेचने भ्वादिः परस्मैपदी सेट् — गडति; गड्यते सिच्यतेऽस्मिन्निति गडुः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to drip, distil, or sprinkle (गडति — gaḍati, Gaṇa 1P seṭ), this root is preserved mainly in grammatical commentaries and is linked in the Uṇādi tradition to गडुः (a water pitcher or hump) and गडुलः (hunchbacked).",
    "words": [
      [
        "गडुः",
        "water-pot / hump / hunchback"
      ],
      [
        "गड्डुकः",
        "small water vessel or goblet"
      ],
      [
        "गडनम्",
        "sprinkling / distilling"
      ]
    ]
  },
  {
    "dhatu": "गद",
    "lat": "गदति",
    "gana": 1,
    "pada": "P",
    "quote": "\"इदं च ते गदामि\" (श्रीमद्भागवते) तथा च पाणिनीयधातुपाठे — \"गद व्यक्तायां वाचि\" (माधवीयधातुवृत्तौ — \"भ्वादिः परस्मैपदी सेट् — गदति; निगदः = स्पष्टमुच्चारणम्; अगदः = औषधम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to speak clearly or articulate (गदति — gadati, Gaṇa 1P seṭ), this root yields गद्यम् (prose — clear speech not bound by meter), निगदः (recited Vedic formula), and गदा (mace, e.g. Lord Viṣṇu's Kaumodakī); as a homophonous stem in Āyurveda, गदः means disease and अगदः means antidote/medicine.",
    "words": [
      [
        "गद्यम्",
        "prose (clear, unmeasured speech)"
      ],
      [
        "निगदः",
        "loudly recited Vedic prose formula / speech"
      ],
      [
        "गदा",
        "mace / club (weapon of Viṣṇu and Bhīma)"
      ],
      [
        "गदः / अगदः",
        "disease / medicine or antidote (Āyurveda: Agada-tantra)"
      ],
      [
        "गदितः",
        "spoken / declared"
      ]
    ]
  },
  {
    "dhatu": "गमॢ",
    "lat": "गच्छति",
    "gana": 1,
    "pada": "P",
    "quote": "\"न हि कल्याणकृत्कश्चिद्दुर्गतिं तात गच्छति।\" (श्रीमद्भगवद्गीता ६.४०) तथा च गीतायाम् ६.३७ — \"अप्राप्य योगसंसिद्धिं कां गतिं कृष्ण गच्छति।\" (पाणिनीयसूत्रे 'इषुगमियमां छः' ७.३.७७ — गच्छति; सकारादौ आर्धधातुके 'गमेः परस्मैपदेषु' ७.२.५८ — गमिष्यति; क्तप्रत्यये 'अनुदात्तोपदेश...' ६.४.३७ — गतः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the core verbs of Sanskrit: Pāṇini 7.3.77 replaces म् with च्छ् in the present system (गच्छति), while Lṛṭ takes iṭ in Parasmaipada by 7.2.58 (गमिष्यति) and kta/ktvā/ktin drop म् by 6.4.37 (गतः, गत्वा, गतिः). In Bhagavad Gītā 6.40, Kṛṣṇa assures Arjuna: 'One who does good never goes (na gacchati) to a miserable state.'",
    "words": [
      [
        "गतिः / दुर्गतिः / सद्गतिः",
        "gait / path / spiritual destination / liberation"
      ],
      [
        "गमनम् / आगमनम्",
        "going / departure / arrival"
      ],
      [
        "आगमः",
        "arrival / authoritative scripture / grammatical augment"
      ],
      [
        "निगमः",
        "the Veda / logical conclusion in Nyāya"
      ],
      [
        "सङ्गमः",
        "confluence / union / association (e.g. Triveṇī-saṅgama)"
      ],
      [
        "गतः / गत्वा / गन्तुम्",
        "gone / having gone / in order to go"
      ]
    ]
  },
  {
    "dhatu": "गर्ज",
    "lat": "गर्जति",
    "gana": 1,
    "pada": "P",
    "quote": "\"गर्जति मेघः / सिंहो गर्जति\" (माधवीयधातुवृत्तौ — \"गर्ज शब्दे भ्वादिः परस्मैपदी सेट् — गर्जति; चुरादौ गर्जयति\") तथा च वाल्मीकिरामायणे युद्धकाण्डे महाभारते च — \"गर्जमानः / सिंहगर्जना\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to roar, thunder, or bellow loudly (गर्जति — garjati, Gaṇa 1P seṭ), this root describes thunderclouds in monsoon poetry and the fearless battle-roar of heroes and lions (siṁha-garjanā) across the Rāmāyaṇa and Mahābhārata.",
    "words": [
      [
        "गर्जनम् / गर्जना",
        "roaring / thundering / war-cry"
      ],
      [
        "गर्जितम्",
        "thunderclap / roar of an elephant or lion"
      ],
      [
        "सिंहगर्जना",
        "lion's roar / bold proclamation"
      ],
      [
        "अवगर्जनम्",
        "loud rebuke / roaring down"
      ]
    ]
  },
  {
    "dhatu": "गर्व",
    "lat": "गर्वति / गर्वयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"गर्वं त्यजति धीरः\" (नीतिशास्त्रे / माधवीयधातुवृत्तौ — \"गर्व दर्पे भ्वादिः परस्मैपदी सेट् — गर्वति; चुरादौ गर्वयति; दर्पो मानः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Classical Nīti",
    "trans": "Meaning to be proud, haughty, or arrogant (गर्वति / गर्वयति — garvati / garvayati), this root yields गर्वः (garvaḥ — pride/arrogance) and गर्वितः (proud/puffed up), contrasted with नम्रता (humility) in Dharmaśāstra and Nīti literature.",
    "words": [
      [
        "गर्वः",
        "pride / haughtiness / conceit"
      ],
      [
        "गर्वितः",
        "proud / arrogant"
      ],
      [
        "निर्गर्वः / अगर्वः",
        "free from pride / humble"
      ],
      [
        "गर्वनम्",
        "acting proudly"
      ]
    ]
  },
  {
    "dhatu": "गर्ह",
    "lat": "गर्हते / गर्हयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"विगर्हितं कर्म\" (मनुस्मृतौ धर्मशास्त्रे च बहुशः) (माधवीयधातुवृत्तौ — \"गर्ह कुत्सायां भ्वादिः आत्मनेपदी — गर्हते; चुरादौ गर्हयति; कुत्सा निन्दा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Manu Smṛti · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to blame, censure, or reproach (गर्हते / गर्हयति — garhate / garhayati), this root is common in Dharmaśāstra through its past participles गर्हितः and विगर्हितः ('censured, condemned, forbidden conduct').",
    "words": [
      [
        "गर्हा",
        "censure / reproach / blame"
      ],
      [
        "गर्हितः / विगर्हितः",
        "blamed / condemned / despicable"
      ],
      [
        "गर्हणीयः / गर्ह्यः",
        "reprehensible / blameworthy"
      ],
      [
        "अगर्हितः",
        "blameless / irreproachable"
      ]
    ]
  },
  {
    "dhatu": "गल",
    "lat": "गलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"निगमकल्पतरोर्गलितं फलं शुकमुखादमृतद्रवसंयुतम्।\" (श्रीमद्भागवतम् १.१.३) (माधवीयधातुवृत्तौ — \"गल अदने/स्रवणे भ्वादिः परस्मैपदी सेट् — गलति; गलितं परिपक्वतया पतितम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Immortalized in the opening benediction of Śrīmad Bhāgavatam 1.1.3, this 1st-class root (गलति — galati, 'trickles, melts, drops off when ripe') forms गलितम् (galitam): 'O taste this fully ripened fruit dropped (galitam) from the wish-fulfilling tree of the Vedas, sweetened by the nectar of Śukadeva's lips!'",
    "words": [
      [
        "गलितः / गलितम्",
        "dropped off (like ripe fruit) / melted / decayed / leaked"
      ],
      [
        "गलनम्",
        "melting / dripping / dissolving"
      ],
      [
        "विगलितः",
        "loosened / melted away (e.g. tears or attachments)"
      ],
      [
        "गलः",
        "throat / neck (also linked to गॄ)"
      ]
    ]
  },
  {
    "dhatu": "गल्भ",
    "lat": "गल्भते",
    "gana": 1,
    "pada": "A",
    "quote": "\"प्रगल्भते सभायां विद्वान्\" (माधवीयधातुवृत्तौ — \"गल्भ धार्ष्ट्ये भ्वादिः आत्मनेपदी सेट् — गल्भते; प्रपूर्वः — प्रगल्भते; धार्ष्ट्यं कौशलं निर्भयता वा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to be bold, confident, or eloquent (गल्भते — galbhate, especially with प्र → प्रगल्भते), this root produces प्रगल्भः (pragalbhaḥ — confident, brilliant, mature in speech/debate) and प्रागल्भ्यम् (eloquence, boldness).",
    "words": [
      [
        "प्रगल्भः",
        "bold / eloquent / confident / mature"
      ],
      [
        "प्रागल्भ्यम्",
        "eloquence / boldness / mastery in assembly"
      ],
      [
        "अप्रगल्भः",
        "shy / timid / inexperienced"
      ]
    ]
  },
  {
    "dhatu": "गवेष",
    "lat": "गवेषयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"सत्यं गवेषयति मुमुक्षुः\" (माधवीयधातुवृत्तौ — \"गवेष मार्गणे चुरादिः कथादिः — गवेषयति; गवामन्वेषणमिव मार्गणम् — अवङ् आदेशः ६.१.१२३\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the kathādi subgroup of Gaṇa 10 (no vṛddhi: गवेषयति — gaveṣayati, 'seeks, searches earnestly'), this vivid root literally comes from 'searching for lost cattle' (गो + एष — av-substitution by Pāṇini 6.1.123), and now denotes scholarly research and truth-seeking.",
    "words": [
      [
        "गवेषणा / गवेषणम्",
        "research / earnest inquiry / quest"
      ],
      [
        "गवेषकः",
        "researcher / seeker / investigator"
      ],
      [
        "गवेषितः",
        "sought / searched out / investigated"
      ]
    ]
  },
  {
    "dhatu": "गा",
    "lat": "गाति",
    "gana": 2,
    "pada": "P",
    "quote": "\"गाति स्तुतीर्विप्रः\" (वेदे / माधवीयधातुवृत्तौ — \"गा स्तुतौ अदादिः छान्दसः; लोकभाषायां तु गै — गायति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Vedic Tradition",
    "trans": "An archaic 2nd-class (Adādi) Vedic root meaning to chant or praise in hymns (गाति — gāti), distinct from the classical 1st-class गै (गायति) and 1st-class Ātmanepada गाङ् (गाते — 'goes').",
    "words": [
      [
        "गाथा",
        "sacred verse / hymn / epic ballad (e.g. Vedic gāthās)"
      ],
      [
        "गाथकः",
        "chanter / bard"
      ],
      [
        "उद्गीथः",
        "the chanting of Oṁ / Sāman hymn (with उत्)"
      ]
    ]
  },
  {
    "dhatu": "गाङ्",
    "lat": "गाते",
    "gana": 1,
    "pada": "A",
    "quote": "\"गाते पन्थानम्\" (माधवीयधातुवृत्तौ — \"गाङ् गतौ भ्वादिः आत्मनेपदी अनिट् — गाते, गान्ते; लुङि अगास्त; 'इणो गा लुङि' २.४.४५ इति तु इण्धातोरादेशः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ 1st-class Ātmanepada root meaning to go (गाते — gāte), notable in Pāṇinian grammar for its distinct aorist (अगास्त) and for contrasting with the substitute गा replacing इण् in Luṅ (Pāṇini 2.4.45: अगात्).",
    "words": [
      [
        "अगात्",
        "went (Luṅ aorist of इण् via गा-substitution, 2.4.45)"
      ],
      [
        "गाः",
        "one who goes (at the end of compounds, e.g. सुगा)"
      ]
    ]
  },
  {
    "dhatu": "गाधृ",
    "lat": "गाधते",
    "gana": 1,
    "pada": "A",
    "quote": "\"अगाधजलसञ्चारी न गर्वं याति रोहितः।\" (सुभाषितम्) (माधवीयधातुवृत्तौ — \"गाधृ प्रतिष्ठालिप्सयोर्ग्रन्थे च भ्वादिः आत्मनेपदी सेट् — गाधते; प्रतिष्ठा स्थानम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Classical Subhāṣita",
    "trans": "Meaning to stand firm, seek a footing, or fathom the depth of water (गाधते — gādhate), this 1st-class root gives गाधः (shallow ford / footing) and the famous adjective अगाधः (agādhaḥ — bottomless, unfathomable, e.g. ocean of knowledge or mercy).",
    "words": [
      [
        "अगाधः",
        "unfathomable / bottomless / profoundly deep"
      ],
      [
        "गाधः / गाधम्",
        "ford / firm footing / depth"
      ],
      [
        "अगाधता",
        "unfathomable depth"
      ]
    ]
  },
  {
    "dhatu": "गाहू",
    "lat": "गाहते",
    "gana": 1,
    "pada": "A",
    "quote": "\"अवगाहते गङ्गायां मुनिः\" (माधवीयधातुवृत्तौ — \"गाहू विलोडने भ्वादिः आत्मनेपदी; ऊदित्त्वाद् वेट् — गाहितुम् / गाढुम्; क्तप्रत्यये गाढः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Marked with long ū (ūdit → Veṭ: infinitive गाहितुम् or गाढुम्), गाहू (गाहते — gāhate) means to plunge into, bathe, dive, or immerse oneself deeply (especially with अव → अवगाहते); its past participle is गाढः (gāḍhaḥ — deep, dense, firm).",
    "words": [
      [
        "अवगाहः / अवगाहनम्",
        "plunging / bathing / deep immersion in a subject"
      ],
      [
        "गाढः",
        "deep / firm / intense (e.g. गाढनिद्रा, गाढभक्तिः)"
      ],
      [
        "विगाहनम्",
        "diving into / penetrating / pervading"
      ]
    ]
  },
  {
    "dhatu": "गुजि",
    "lat": "गुञ्जति",
    "gana": 1,
    "pada": "P",
    "quote": "\"गुञ्जन्ति मधुपाः पद्मेषु\" (काव्यप्रयोगे / श्रीमद्भागवते दशमस्कन्धे वृन्दावनवर्णने) (माधवीयधातुवृत्तौ — \"गुजि अव्यक्ते शब्दे भ्वादिः; इदित्त्वान्नुमागमः — गुञ्जति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), guj[i] forms गुञ्जति (guñjati — hums, buzzes, murmurs sweetly), evoking bees humming over blooming lotuses in Vṛndāvana.",
    "words": [
      [
        "गुञ्जनम् / गुञ्जितम्",
        "humming / buzzing of bees / soft echoing sound"
      ],
      [
        "गुञ्जा",
        "red-and-black Abrus berry (guñjā-mālā) / soft hum"
      ],
      [
        "अनुगुञ्जः",
        "echo / reverberation"
      ]
    ]
  },
  {
    "dhatu": "गुप",
    "lat": "जुगुप्सते / गोपयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"यस्तु सर्वाणि भूतान्यात्मन्येवानुपश्यति। सर्वभूतेषु चात्मानं ततो न विजुगुप्सते॥\" (ईशावास्योपनिषत् ६) (पाणिनीयसूत्रे 'गुप्तिज्किद्भ्यः सन्' ३.१.५ — निन्दायां नित्यं सन् जुगुप्सते; चुरादौ भाषायां/संवरणे गोपयति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Īśāvāsya Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 3.1.5 (guptijkidbhyaḥ san), गुप obligatorily takes the desiderative suffix san in the sense of abhorring/shrinking from to form जुगुप्सते (jugupsate — governs Ablative). In Īśāvāsya Upaniṣad 6: 'One who sees all beings in the Self and the Self in all beings no longer shrinks from or despises (na vijugupsate) anything.'",
    "words": [
      [
        "जुगुप्सा",
        "aversion / disgust / abhorrence (governing Pañcamī / Bībhatsa-rasa)"
      ],
      [
        "जुगुप्सितः",
        "despised / abhorred / censured"
      ],
      [
        "गोपनीयः / गोप्यः",
        "confidential / to be kept secret (Curādi गोपयति)"
      ],
      [
        "गोपितः",
        "hidden / concealed / kept safe"
      ]
    ]
  },
  {
    "dhatu": "गुपू",
    "lat": "गोपायति",
    "gana": 1,
    "pada": "P",
    "quote": "\"स्वधर्मं गोपायति राजा\" (माधवीयधातुवृत्तौ — \"गुपू रक्षणे भ्वादिः; 'गुपूधूपविच्छिपणपनिभ्य आयः' ३.१.२८ इति आयप्रत्ययः — गोपायति; पक्षे गोपिता/गोप्ता — वेट्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "By Pāṇini 3.1.28, गुपू takes the special present suffix -आय to form गोपायति (gopāyati — protects, guards, cherishes); from it come गोपः / गोपालः (protector/cowherd — Name of Lord Kṛṣṇa) and गुप्तिः (protection/preservation).",
    "words": [
      [
        "गोपः / गोपालः",
        "protector / cowherd / Lord Kṛṣṇa"
      ],
      [
        "गुप्तः / सुरक्षितः",
        "protected / guarded / hidden"
      ],
      [
        "गुप्तिः",
        "protection / guarding / concealment"
      ],
      [
        "गोपनम्",
        "guarding / keeping confidential"
      ]
    ]
  },
  {
    "dhatu": "गुफ",
    "lat": "गुम्फति",
    "gana": 6,
    "pada": "P",
    "quote": "\"मालां गुम्फति मालाकारः\" (माधवीयधातुवृत्तौ — \"गुफ ग्रन्थे तुदादिः मुचादिः; मुचादित्वात् शितो नुमागमः — गुम्फति; गुम्फः = ग्रन्थनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the mucādi subgroup of Gaṇa 6 (Tudādi), गुफ inserts a nasal before śa to form गुम्फति (gumphati — strings together, braids, weaves garlands or elegant prose/poetry).",
    "words": [
      [
        "गुम्फः / गुम्फनम्",
        "stringing together / weaving a garland / literary composition"
      ],
      [
        "गुम्फितः",
        "strung / braided / finely woven (e.g. शब्दगुम्फितम्)"
      ]
    ]
  },
  {
    "dhatu": "गुरी",
    "lat": "गुरते",
    "gana": 6,
    "pada": "A",
    "quote": "\"अवगुरते शत्रुम्\" (मनुस्मृतौ — \"अवगूर्य द्विजातिम्\") (माधवीयधातुवृत्तौ — \"गुरी उद्यमने तुदादिः आत्मनेपदी सेट् — गुरते; उद्यमनमुत्क्षेपणम्; क्तप्रत्यये गूर्णः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Manu Smṛti · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to raise up (a weapon) threateningly or exert oneself (गुरते — gurate, Gaṇa 6A), this root forms अवगुरते (threatens to strike) and the past participle अवगूर्णः (with raised weapon).",
    "words": [
      [
        "अवगोरणम्",
        "threatening by raising a weapon"
      ],
      [
        "अवगूर्णः",
        "threatened / having raised a weapon"
      ],
      [
        "गुरणम्",
        "exertion / effort / raising"
      ]
    ]
  },
  {
    "dhatu": "गुहू",
    "lat": "गूहति / गूहते",
    "gana": 1,
    "pada": "U",
    "quote": "\"इति ते ज्ञानमाख्यातं गुह्याद्गुह्यतरं मया।\" (श्रीमद्भगवद्गीता १८.६३) तथा च कठोपनिषदि १.२.२० — \"अणोरणीयान्महतो महीयानात्मास्य जन्तोर्निहितो गुहायाम्।\" (पाणिनीयसूत्रे 'ऊदुपधाया गोहः' ६.४.८९ — गूहति, गूहते; ऊदित्त्वाद् वेट् — गूढः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Kaṭha Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 6.4.89, the penultimate उ of गुहू lengthens to ऊ in गूहति / गूहते ('conceals, hides, keeps secret'). In Bhagavad Gītā 18.63, Kṛṣṇa shares knowledge 'more secret than all secrets' (guhyād guhyataram), and Kaṭha Upaniṣad 1.2.20 locates the Ātman within the cave of the heart (guhāyām).",
    "words": [
      [
        "गुहा",
        "cave / secret recess of the heart (guhāyām)"
      ],
      [
        "गुह्यम् / गुह्यतमम्",
        "secret / confidential / most sacred mystery"
      ],
      [
        "गूढः",
        "hidden / concealed / esoteric (e.g. गूढार्थः)"
      ],
      [
        "गुहः",
        "Lord Skanda / Kārtikeya (and Guha of Niṣāda in the Rāmāyaṇa)"
      ],
      [
        "निगूहनम्",
        "concealment"
      ]
    ]
  },
  {
    "dhatu": "गृ",
    "lat": "गरति",
    "gana": 1,
    "pada": "P",
    "quote": "\"गरति सेचने\" (माधवीयधातुवृत्तौ — \"गृ सेचने भ्वादिः परस्मैपदी; गरति; निगरण-शब्दनार्थयोस्तु दीर्घ-ॠकारान्तौ तुदादिक्र्यादी गॄधातू\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A distinct short-ऋ 1st-class root meaning to sprinkle or moisten (गरति — garati), carefully distinguished by Pāṇinian commentators from the two long-ॠ roots (गॄ 6P 'swallows' and गॄ 9P 'speaks/praises').",
    "words": [
      [
        "गरलम्",
        "poison / venom (traditionally linked to गॄ/गृ in lexicons)"
      ],
      [
        "गरः",
        "beverage / poison / dripping"
      ]
    ]
  },
  {
    "dhatu": "गृधु",
    "lat": "गृध्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"तेन त्यक्तेन भुञ्जीथा मा गृधः कस्यस्विद्धनम्।\" (ईशावास्योपनिषत् १) (माधवीयधातुवृत्तौ — \"गृधु अभिकाङ्क्षायां दिवादिः परस्मैपदी सेट् — गृध्यति; माङ्-योगे लुङ् — मा गृधः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Īśāvāsya Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "Immortalized in the very first mantra of the Īśāvāsya Upaniṣad: 'Enjoy through renunciation; do not covet (mā gṛdhaḥ — unaugmented Luṅ aorist with mā) anyone else's wealth!' From this root also comes गृध्रः (vulture — e.g. the noble Jaṭāyu).",
    "words": [
      [
        "गृध्रः",
        "vulture (also the heroic Jaṭāyu, Gṛdhrarāja, in the Rāmāyaṇa)"
      ],
      [
        "गृध्नुः",
        "greedy / covetous / eagerly desirous"
      ],
      [
        "गार्ध्यम्",
        "greed / covetousness"
      ],
      [
        "गृद्धः",
        "eagerly attached / greedy"
      ]
    ]
  },
  {
    "dhatu": "गॄ",
    "lat": "गिरति",
    "gana": 6,
    "pada": "P",
    "quote": "\"उद्गिरति / निगिरति\" (माधवीयधातुवृत्तौ — \"गॄ निगरणे तुदादिः; 'ऋत इद्धातोः' ७.१.१०० इति इत्त्वे रपरत्वे च — गिरति, पक्षे गिलति; अजं गिरतीति अजगरः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "In Gaṇa 6 (Tudādi), long ॠ becomes इर् by Pāṇini 7.1.100 to form गिरति (optionally गिलति — 'swallows, devours'); with उत् (उद्गिरति) it means 'emits, pours forth' (giving उद्गारः). Note अजगरः (python — literally 'goat-swallower').",
    "words": [
      [
        "निगरणम्",
        "swallowing / devouring"
      ],
      [
        "उद्गारः",
        "pouring forth / utterance / belch"
      ],
      [
        "अजगरः",
        "python ('goat-swallower')"
      ],
      [
        "गलः",
        "throat / neck"
      ],
      [
        "गीर्णः / निगीर्णः",
        "swallowed / absorbed"
      ]
    ]
  },
  {
    "dhatu": "गॄ",
    "lat": "गृणाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"गृणन्ति ते गुणान्मुनयः\" (श्रीमद्भागवते) (माधवीयधातुवृत्तौ — \"गॄ शब्दे क्र्यादिः परस्मैपदी; 'प्वादीनां ह्रस्वः' ७.३.८० इति ह्रस्वत्वम् — गृणाति; प्रतिगृणाति = प्रतिवक्ति, अनुमोदते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "In Gaṇa 9 (Kryādi), गॄ shortens its vowel by Pāṇini 7.3.80 to form गृणाति (gṛṇāti — proclaims, chants, praises, invokes); in the Śrīmad Bhāgavatam, sages continually chant/glorify (gṛṇanti) the Lord's qualities, and with प्रति (प्रतिगृणाति) it means to respond affirmatively in ritual/greeting.",
    "words": [
      [
        "गीः / गिर्",
        "speech / voice / Vedic hymn (Nom. Sg. गीः, Inst. गिरा)"
      ],
      [
        "गृणत्",
        "chanting / praising / proclaiming"
      ],
      [
        "प्रतिगरः",
        "ritual responsive formula"
      ],
      [
        "गीर्वाणः",
        "Deva / deity ('whose speech is divine hymn' — Sanskrit: gīrvāṇa-bhāṣā)"
      ]
    ]
  },
  {
    "dhatu": "गै",
    "lat": "गायति",
    "gana": 1,
    "pada": "P",
    "quote": "\"बृहत्साम तथा साम्नां गायत्री छन्दसामहम्।\" (श्रीमद्भगवद्गीता १०.३५) (माधवीयधातुवृत्तौ — \"गै शब्दे भ्वादिः अनिट्; 'आदेच उपदेशेऽशिति' ६.१.४५ इति आत्वम्; निष्ठायाम् 'घुमास्थागापा...' ६.४.६६ इति ईत्वम् — गीतम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "Meaning to sing or chant melodiously (गायति — gāyati), गै replaces ऐ with आ before non-śit suffixes (6.1.45 → गाता, गातुम्) and with ई in kta (6.4.66 → गीतम्), giving the timeless words गीता (Bhagavad Gītā — 'Song of the Lord') and गायत्री (Gāyatrī — 'that which protects the singer', Gītā 10.35).",
    "words": [
      [
        "गीतम् / गीता",
        "song / sacred hymn / Śrīmad Bhagavad Gītā"
      ],
      [
        "गानम् / सङ्गीतम्",
        "singing / classical music (gīta, vādya, nṛtya)"
      ],
      [
        "गायकः",
        "singer / vocalist"
      ],
      [
        "गायत्री",
        "the sacred Gāyatrī mantra & Vedic meter (Gītā 10.35)"
      ]
    ]
  },
  {
    "dhatu": "ग्रन्थ",
    "lat": "ग्रथ्नाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"भिद्यते हृदयग्रन्थिश्छिद्यन्ते सर्वसंशयाः।\" (मुण्डकोपनिषत् २.२.८) (माधवीयधातुवृत्तौ — \"ग्रन्थ सन्दर्भे क्र्यादिः — ग्रथ्नाति, ग्रथ्नीतः, ग्रथ्नन्ति; चुरादौ कथादिः ग्रन्थयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Muṇḍaka Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "In Gaṇa 9 (ग्रथ्नाति — drops its nasal before weak/consonantal endings), ग्रन्थ means to tie, string together, or compose a treatise; it yields ग्रन्थः (book/treatise — words woven together) and ग्रन्थिः (knot, immortalized in Muṇḍaka Upaniṣad 2.2.8: 'The knot of the heart [hṛdaya-granthiḥ] is pierced').",
    "words": [
      [
        "ग्रन्थः",
        "scripture / book / literary treatise"
      ],
      [
        "ग्रन्थिः",
        "knot / joint / gland (e.g. हृदयग्रन्थिः)"
      ],
      [
        "ग्रन्थकारः",
        "author / compiler of a treatise"
      ],
      [
        "ग्रथितः",
        "tied / strung together / composed"
      ]
    ]
  },
  {
    "dhatu": "ग्रसु",
    "lat": "ग्रसते",
    "gana": 1,
    "pada": "A",
    "quote": "\"लेलिह्यसे ग्रसमानः समन्ताल्लोकान्समग्रान्वदनैर्ज्वलद्भिः।\" (श्रीमद्भगवद्गीता ११.३०) (माधवीयधातुवृत्तौ — \"ग्रसु अदने भ्वादिः आत्मनेपदी सेट् — ग्रसते; क्तप्रत्यये ग्रस्तः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to swallow, engulf, or seize (ग्रसते — grasate, Gaṇa 1A), this root vividly portrays the Cosmic Form in Bhagavad Gītā 11.30: 'You are licking Your lips, devouring (grasamānaḥ) all the worlds on every side with Your blazing mouths.' Its past participle is ग्रस्तः (afflicted/seized/eclipsed).",
    "words": [
      [
        "ग्रासः",
        "morsel / mouthful / eclipse (when a planet is 'swallowed')"
      ],
      [
        "ग्रस्तः",
        "seized / afflicted / eclipsed (e.g. रोगग्रस्तः, राहुग्रस्तः)"
      ],
      [
        "ग्रसनम्",
        "swallowing / engulfing"
      ],
      [
        "उपग्रासः",
        "partial eclipse / bite"
      ]
    ]
  },
  {
    "dhatu": "ग्रह",
    "lat": "गृह्णाति / गृह्णीते",
    "gana": 9,
    "pada": "U",
    "quote": "\"वासांसि जीर्णानि यथा विहाय नवानि गृह्णाति नरोऽपराणि।\" (श्रीमद्भगवद्गीता २.२२) तथा च गीतायाम् ६.३५ — \"अभ्यासेन तु कौन्तेय वैराग्येण च गृह्यते।\" (पाणिनीयसूत्रे 'ग्रहिज्या...' ६.१.१६ इति सम्प्रसारणे गृह्णाति; 'ग्रहोऽलिटि दीर्घः' ७.२.३७ — ग्रहीतुम्, गृहीतः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the most important Gaṇa 9 (Ubhayapada) roots: samprasāraṇa (6.1.16) gives गृह्णाति/गृह्णीते, and Pāṇini 7.2.37 lengthens iṭ outside Liṭ (ग्रहीतुम्, गृहीतः, ग्रहीष्यति). In Gītā 2.22 the soul takes on (gṛhṇāti) new bodies like new clothes, and in Gītā 6.35 the restless mind is mastered (gṛhyate) by practice and detachment.",
    "words": [
      [
        "ग्रहणम्",
        "grasping / learning / acceptance / solar or lunar eclipse"
      ],
      [
        "ग्रहः",
        "planet (e.g. Navagraha) / grasp / insistence (आग्रहः)"
      ],
      [
        "अनुग्रहः",
        "divine grace / favor"
      ],
      [
        "निग्रहः / दुर्निग्रहः",
        "restraint / control / hard to control (Gītā 6.35)"
      ],
      [
        "आग्रहः / परिग्रहः",
        "earnest insistence / hoarding or possession (Yoga Sūtra)"
      ]
    ]
  },
  {
    "dhatu": "ग्लै",
    "lat": "ग्लायति",
    "gana": 1,
    "pada": "P",
    "quote": "\"यदा यदा हि धर्मस्य ग्लानिर्भवति भारत। अभ्युत्थानमधर्मस्य तदात्मानं सृजाम्यहम्॥\" (श्रीमद्भगवद्गीता ४.७) (माधवीयधातुवृत्तौ — \"ग्लै हर्षक्षये भ्वादिः अनिट् — ग्लायति; आत्वे ग्लानिः, ग्लानः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to droop, fade, or lose vitality (ग्लायति — glāyati, Gaṇa 1P aniṭ), this root powers one of the most famous verses in the Bhagavad Gītā (4.7): 'Whenever there is a decline/fading (glāniḥ) of Dharma, O Bhārata, I manifest Myself!'",
    "words": [
      [
        "ग्लानिः",
        "decline / fading / languor / exhaustion (Gītā 4.7)"
      ],
      [
        "ग्लानः",
        "weary / faded / depressed"
      ],
      [
        "अम्लानः / अग्लानः",
        "unfading / fresh / unwearied"
      ]
    ]
  },
  {
    "dhatu": "घट",
    "lat": "घटते / घटयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"घटते कार्यम् / न घटते\" (वेदान्तन्यायशास्त्रेषु बहुशः प्रयुक्तम् — \"तस्यैतत्सङ्घटते\") (माधवीयधातुवृत्तौ — \"घट चेष्टायां भ्वादिः आत्मनेपदी; घटादिः मित् — 'मितां ह्रस्वः' ६.४.९२ इति णिचि घटयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "As the lead root of the ghaṭādi subgroup (mit → Pāṇini 6.4.92), its causative keeps a short vowel (घटयति, NOT *घाटयति). In Gaṇa 1A, घटते means 'strives / occurs / is logically possible' — omnipresent in Śāstra debate (sambhavati / ghaṭate) — and gives the classic Vedāntic pot metaphor घटः (ghaṭākāśaḥ).",
    "words": [
      [
        "घटः",
        "clay pot / pitcher (Vedānta: ghaṭākāśaḥ — space inside a pot)"
      ],
      [
        "घटना",
        "event / occurrence / happening"
      ],
      [
        "सङ्घटनम्",
        "organization / union / harmonious assembly"
      ],
      [
        "विघटनम् / उद्घाटनम्",
        "dissolution / inauguration (opening)"
      ]
    ]
  },
  {
    "dhatu": "घट्ट",
    "lat": "घट्टते / घट्टयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"विघट्टयति कपाटम् / सङ्घट्टते\" (माधवीयधातुवृत्तौ — \"घट्ट चलने भ्वादिः आत्मनेपदी — घट्टते; चुरादौ घट्टयति; घट्टः = नदीतीरे सोपानमार्गः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to stir, rub against, strike, or shake (घट्टते / घट्टयति — ghaṭṭate / ghaṭṭayati), this root yields सङ्घट्टः (clash/collision/close contact), उद्घट्टनम् (striking/opening), and घट्टः (stepped river-landing — ghāṭ).",
    "words": [
      [
        "घट्टः",
        "riverbank steps / bathing ghāṭ (e.g. Daśāśvamedha-ghāṭ)"
      ],
      [
        "सङ्घट्टः",
        "collision / friction / clash"
      ],
      [
        "घट्टनम् / उद्घट्टनम्",
        "rubbing / striking / opening"
      ]
    ]
  },
  {
    "dhatu": "घुट",
    "lat": "घोटते",
    "gana": 1,
    "pada": "A",
    "quote": "\"घोटते परिवर्तते\" (माधवीयधातुवृत्तौ — \"घुट परिवर्तने भ्वादिः आत्मनेपदी — घोटते; तुदादौ घुटति प्रतिघाते; घोटकः = अश्वः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to roll, turn around, or strike back (घोटते 1A / घुटति 6P), this root is traditionally connected to घोटकः (ghoṭakaḥ — horse, 'swiftly wheeling/rebounding', ancestor of Hindi 'ghoṛā').",
    "words": [
      [
        "घोटकः / घोटकी",
        "horse / mare"
      ],
      [
        "घोटनम्",
        "rolling / turning back / rubbing down"
      ]
    ]
  },
  {
    "dhatu": "घुण",
    "lat": "घुणति / घोणते",
    "gana": 6,
    "pada": "P",
    "quote": "\"घुणाक्षरन्यायः\" (प्रसिद्धो लौकिकन्यायः) (माधवीयधातुवृत्तौ — \"घुण भ्रमणे भ्वादौ घोणते, तुदादौ घुणति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Classical Nyāya",
    "trans": "Meaning to whirl, spin, or bore in circles (घोणते 1A / घुणति 6P), this root yields घुणः (woodworm) and the beloved Sanskrit maxim घुणाक्षरन्यायः (ghuṇākṣara-nyāyaḥ — a woodworm boring into timber by sheer chance in the exact shape of a written letter, illustrating pure coincidence).",
    "words": [
      [
        "घुणः",
        "woodworm / boring insect"
      ],
      [
        "घुणाक्षरन्यायः",
        "maxim of pure accidental coincidence (woodworm-letter)"
      ],
      [
        "घोणनम्",
        "whirling / revolving"
      ]
    ]
  },
  {
    "dhatu": "घुर",
    "lat": "घुरति",
    "gana": 6,
    "pada": "P",
    "quote": "\"घुरति भीमार्थे शब्दे\" (माधवीयधातुवृत्तौ — \"घुर भीमार्थशब्दयोः तुदादिः परस्मैपदी — घुरति; घोरः = भयानकः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to make a terrifying sound, roar, or growl (घुरति — ghurati, Gaṇa 6P), this root yields घोरः (ghoraḥ — dreadful, formidable, intense, e.g. ghoraṁ tapaḥ in Gītā 17.5) and अघोरः (gentle, auspicious — Name of Lord Śiva).",
    "words": [
      [
        "घोरः",
        "terrible / formidable / intense (e.g. घोरं तपः)"
      ],
      [
        "अघोरः",
        "non-terrifying / gentle / auspicious Name of Lord Śiva"
      ],
      [
        "घुरघुरितम्",
        "snoring / deep growling sound"
      ]
    ]
  },
  {
    "dhatu": "घुषिर्",
    "lat": "घोषति",
    "gana": 1,
    "pada": "P",
    "quote": "\"स घोषो धार्तराष्ट्राणां हृदयानि व्यदारयत्।\" (श्रीमद्भगवद्गीता १.१९) (माधवीयधातुवृत्तौ — \"घुषिर् अविशब्दे भ्वादिः — घोषति; चुरादौ विशब्दे — घोषयति, उद्घोषयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to resound loudly (1P घोषति) or proclaim publicly (10P घोषयति / उद्घोषयति), this root drives Bhagavad Gītā 1.19: 'That tumultuous sound/roar (sa ghoṣaḥ) of the Pāṇḍava conches rent the hearts of Dhṛtarāṣṭra's sons.' In Sanskrit phonetics, घोषवत् denotes voiced consonants!",
    "words": [
      [
        "घोषः / निर्घोषः",
        "loud roar / sound / herdsmen's village (e.g. Vraja-ghoṣa)"
      ],
      [
        "उद्घोषः / घोषणा",
        "public proclamation / announcement"
      ],
      [
        "घोषवत्",
        "voiced consonant (in Pāṇinian phonetics / Śikṣā)"
      ],
      [
        "उद्घोषकः",
        "herald / announcer"
      ]
    ]
  },
  {
    "dhatu": "घूर्ण",
    "lat": "घूर्णति / घूर्णते",
    "gana": 6,
    "pada": "P",
    "quote": "\"घूर्णते चक्रम् / घूर्णितनयनः\" (महाभारते / काव्येषु) (माधवीयधातुवृत्तौ — \"घूर्ण भ्रमणे भ्वादौ घूर्णते, तुदादौ घूर्णति सेट्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to spin, revolve, reel, or roll (घूर्णति / घूर्णते — ghūrṇati / ghūrṇate), this root describes spinning wheels, whirling eddies, and swaying intoxicated eyes in classical Sanskrit epics and kāvya.",
    "words": [
      [
        "घूर्णनम्",
        "rotation / spinning / reeling"
      ],
      [
        "घूर्णितः / विघूर्णितः",
        "whirling / swaying / dizzy"
      ],
      [
        "घूर्णिः",
        "whirlpool / rolling motion"
      ]
    ]
  },
  {
    "dhatu": "घृ",
    "lat": "जिघर्ति",
    "gana": 3,
    "pada": "P",
    "quote": "\"अग्निं घृतेन जिघर्ति\" (वेदे / माधवीयधातुवृत्तौ — \"घृ क्षरणदीप्त्योः जुहोत्यादिः — जिघर्ति; भ्वादौ घरति; क्षरतीति घृतम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Vedic Tradition",
    "trans": "Meaning to sprinkle (melted butter), trickle, or shine (जिघर्ति 3P / घरति 1P), this ancient Vedic root yields घृतम् (ghṛtam — clarified butter/ghee poured onto the sacred fire) and घृणा (tenderness/compassion, and in later usage disgust/aversion).",
    "words": [
      [
        "घृतम्",
        "clarified butter / ghee (sacred oblation in yajña)"
      ],
      [
        "घृणा",
        "compassion / pity (classical) · disgust / aversion (later)"
      ],
      [
        "घृणी",
        "compassionate / radiant (epithet of the Sun)"
      ]
    ]
  },
  {
    "dhatu": "घृष",
    "lat": "घर्षति",
    "gana": 1,
    "pada": "P",
    "quote": "\"सङ्घर्षेण वह्निः प्रजायते\" (नीतिशास्त्रे / माधवीयधातुवृत्तौ — \"घृषु सङ्घर्षे भ्वादिः परस्मैपदी सेट् — घर्षति; घर्षणं निघर्षः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Classical Nīti",
    "trans": "Meaning to rub, grind, polish, or clash in rivalry (घर्षति — gharṣati, Gaṇa 1P seṭ), this root produces घर्षणम् (friction/grinding), सङ्घर्षः (struggle/conflict/competition), and घृष्टः (rubbed/polished).",
    "words": [
      [
        "सङ्घर्षः",
        "struggle / clash / friction / rivalry"
      ],
      [
        "घर्षणम् / निघर्षः",
        "friction / rubbing / grinding"
      ],
      [
        "घृष्टः / सुघृष्टः",
        "rubbed / worn smooth / polished"
      ]
    ]
  },
  {
    "dhatu": "घ्रा",
    "lat": "जिघ्रति",
    "gana": 1,
    "pada": "P",
    "quote": "\"पश्यञ्शृण्वन्स्पृशञ्जिघ्रन्नश्नन्गच्छन्स्वपञ्श्वसन्।\" (श्रीमद्भगवद्गीता ५.८) (पाणिनीयसूत्रे 'पाघ्राध्मास्थाम्ना...' ७.३.७८ इति जिघ्रादेशः — जिघ्रति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 7.3.78, घ्रा substitutes जिघ्र in the present system to form जिघ्रति (jighrati — smells, sniffs). In Bhagavad Gītā 5.8, the enlightened yogī knows 'I do nothing at all' even while seeing, hearing, touching, smelling (jighran), eating, moving, sleeping, and breathing.",
    "words": [
      [
        "घ्राणम्",
        "nose / sense of smell (one of the five jñānendriyas)"
      ],
      [
        "आघ्राणम्",
        "smelling / inhaling fragrance"
      ],
      [
        "आघ्रातः",
        "smelled / kissed gently on the forehead as a parental blessing (मूर्ध्नि आघ्रातः)"
      ],
      [
        "घ्रातव्यम्",
        "that which is to be smelled"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "गृधु": "गृधु",
    "गुफ": "गुफ",
    "ग्रन्थ": "ग्रन्थ",
    "ग्रसु": "ग्रसु",
    "घृष": "घृषु",
    "घृणि": "घृणि",
    "गाधृ": "गाधृ",
    "गाहू": "गाहू",
    "गुहू": "गुहू",
    "गुपू": "गुपू",
}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_12_ga_gha.py")


def strip_it(s: str) -> str:
    """Strip Pāṇinian it-markers while preserving internal viramas (keeps गर्ह != ग्रह) and vowel lengths (keeps गृ != गॄ)."""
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

    # Tier 3: it-stripped root (preserves internal virama & ृ/ॄ) + exact gana + matching lat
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

    # Tier 6: it-stripped root + exact gana (still prevents गर्ह 1A -> ग्रह 9U & गृ 1P -> गॄ 6P/9P)
    for d in dhatus:
        if strip_it(d.get("dhatu", "")) == si and d.get("gana") == entry["gana"]:
            return d

    # Tier 7: Loose normalized root + exact gana + matching lat (for spelling variants like घृष/घृषु or गुफ/गुम्फ)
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
    (bdir / "batch_12_ga_gha.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v12";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 12 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 12: enrich ga -> ghra (39 core Dhatus with Dhatuvrtti, Sastra quotes & 140 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
