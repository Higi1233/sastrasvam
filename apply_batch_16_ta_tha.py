#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 16 Alphabetical Enrichment (त → थुर्वी · Completing त–थ)
==========================================================================
Enriches 47 core Pāṇinian dhātus covering the entire त–थ section
(तक → थुर्वी, including ञितृषा & ञित्वरा) with Mādhavīya Dhātuvṛtti, Pāṇini
Aṣṭādhyāyī, Bhagavad Gītā, Śrīmad Bhāgavatam, Vālmīki Rāmāyaṇa, Mahābhārata,
Upaniṣads, Brahma Sūtra, Yoga Sūtra, and Ṛgveda citations plus 148
intricate derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Homonym-safe & vowel-length-safe matching (keeps तप 1P != तप 4A, तनु 8U != तनु 10P,
  तृप 4P != तृप 5P/6P, तॄ 1P != तर/त्वर).
- Archives batch to batches/batch_16_ta_tha.json.
- Bumps sw.js cache to sastrasvam-v16.

Usage (inside C:\sastrasvam):
  py .\apply_batch_16_ta_tha.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "तक",
    "lat": "तकति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तकति हसति सहते वा\" (माधवीयधातुवृत्तौ — \"तक हसने भ्वादिः परस्मैपदी सेट् — तकति; तकि कृच्छ्रजीवने — तङ्कति; तक्रम् = मथितं दधि\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to laugh, bear up, or endure hardship (तकति — takati, Gaṇa 1P seṭ; with i-marker तकि → तङ्कति, 'lives in distress'), this root is linked by Āyurvedic and Uṇādi lexicons to तक्रम् (buttermilk — churned curd) and आतङ्कः (dread, terror, affliction).",
    "words": [
      [
        "आतङ्कः",
        "terror / dread / affliction / disease (आ + तकि)"
      ],
      [
        "तक्रम्",
        "buttermilk (praised in Āyurveda as digestive nectar)"
      ],
      [
        "तकनम्",
        "laughing / enduring"
      ]
    ]
  },
  {
    "dhatu": "तक्षू",
    "lat": "तक्षति / तक्ष्णोति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तक्षति काष्ठं तक्षा\" (माधवीयधातुवृत्तौ — \"तक्षू त्वचने भ्वादिः तक्षति; तनूकरणे स्वादिः तक्ष्णोति; ऊदित्त्वाद् वेट् — तक्षितुम् / तष्टुम्; तक्षा = वर्धकिः विश्वकर्मा च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Marked with long ū (ūdit → Veṭ: तक्षितुम् / तष्टुम्), तक्षू means to hew, carve, chisel, or shape wood/stone (तक्षति 1P / तक्ष्णोति 5P). Yields तक्षा / तक्षन् (carpenter/architect — epithet of Viśvakarmā), तक्षकः (the serpent-king Takṣaka), and तक्षशिला (ancient university city of Takṣaśilā).",
    "words": [
      [
        "तक्षा / तक्षन्",
        "carpenter / master wood-carver / divine architect Viśvakarmā"
      ],
      [
        "तक्षशिला",
        "ancient Taxila — famed center of Vedic & Pāṇinian learning"
      ],
      [
        "तक्षकः",
        "carpenter / the Nāga king Takṣaka in the Mahābhārata & Bhāgavatam"
      ],
      [
        "तष्टः / तक्षणम्",
        "carved / fashioned / chiseling"
      ]
    ]
  },
  {
    "dhatu": "तञ्चु",
    "lat": "तनक्ति",
    "gana": 7,
    "pada": "P",
    "quote": "\"तनक्ति सङ्कोचयति क्षीरम्\" (माधवीयधातुवृत्तौ — \"तञ्चु सङ्कोचने रुधादिः परस्मैपदी वेट् — तनक्ति, तङ्क्तः, तञ्जन्ति; आतञ्चनम् = क्षीरसङ्कोचकं दधिबीजम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 7 (Rudhādi), तञ्चु inserts śnam to form तनक्ति (tanakti — contracts, curdles, coagulates); with आङ् it yields आतञ्चनम् (ātañcanam — starter curd/rennet used to curdle milk into yogurt, and swiftness/velocity).",
    "words": [
      [
        "आतञ्चनम्",
        "starter culture used to curdle milk into yogurt / coagulating"
      ],
      [
        "तङ्कनम् / तक्तः",
        "contracting / curdled"
      ]
    ]
  },
  {
    "dhatu": "तट",
    "lat": "तटति",
    "gana": 1,
    "pada": "P",
    "quote": "\"गङ्गातटे वसति मुनिः\" (माधवीयधातुवृत्तौ — \"तट उच्छ्राये भ्वादिः परस्मैपदी सेट् — तटति; उच्छ्रायः उन्नतिः; तटः = तीरं सानुश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to rise up or stand elevated (तटति — taṭati, Gaṇa 1P seṭ), this root yields तटः / तटम् (riverbank, shore, or mountain slope), तटिनी (river — 'having banks'), and तटस्थः (neutral, impartial, standing calmly on the bank watching the stream).",
    "words": [
      [
        "तटः / तटम्",
        "riverbank / shore / mountain slope"
      ],
      [
        "तटस्थः",
        "impartial / neutral / detached observer ('standing on the bank')"
      ],
      [
        "तटिनी",
        "river ('endowed with banks')"
      ],
      [
        "तटस्थ-लक्षणम्",
        "accidental/indicative definition in Vedānta (vs स्वरूपलक्षणम्)"
      ]
    ]
  },
  {
    "dhatu": "तड",
    "lat": "ताडयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"ताडयति दुन्दुभिम्\" (वाल्मीकिरामायणे युद्धकाण्डे / महाभारते) (माधवीयधातुवृत्तौ — \"तड आघाते चुरादिः परस्मैपदी सेट् — ताडयति; ताडयति हिनस्तीति तडित्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10 (ताडयति — tāḍayati, 'strikes, beats, pounds, chastises'), this root yields ताडनम् (striking/beating a drum or punishing) and तडित् (lightning — 'that which strikes suddenly', echoed in Śrīmad Bhāgavatam 10.14.1 `तडिदम्बराय`).",
    "words": [
      [
        "ताडनम्",
        "striking / beating / chastisement"
      ],
      [
        "तडित्",
        "lightning bolt (e.g. तडिदम्बरः in Bhāgavatam 10.14.1)"
      ],
      [
        "ताडितः",
        "struck / beaten"
      ]
    ]
  },
  {
    "dhatu": "तडि",
    "lat": "तण्डते",
    "gana": 1,
    "pada": "A",
    "quote": "\"तण्डते ताडने\" (माधवीयधातुवृत्तौ — \"तडि ताडने भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — तण्डते; तण्डुलः = निस्तुषो धान्यकणः; ताण्डवम् = शिवनृत्यम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Nāṭyaśāstra",
    "trans": "Taking the nasal augment num because of its i-marker (idit), taḍ[i] forms तण्डते (taṇḍate — beats, strikes, pounds); connected in traditional lexicons to तण्डुलः (husked rice grain — pounded free of chaff) and ताण्डवम् (Lord Śiva's vigorous cosmic dance taught via Sage Taṇḍu).",
    "words": [
      [
        "तण्डुलः",
        "husked rice grain"
      ],
      [
        "ताण्डवम्",
        "Lord Śiva's powerful cosmic dance (transmitted by Taṇḍu Muni)"
      ],
      [
        "तण्डनम्",
        "beating / pounding"
      ]
    ]
  },
  {
    "dhatu": "तनु",
    "lat": "तनोति / तनुते",
    "gana": 8,
    "pada": "U",
    "quote": "\"येन सर्वमिदं ततम्\" (श्रीमद्भगवद्गीता २.१७) तथा च श्वेताश्वतरोपनिषदि ६.१० — \"यस्तन्तुनाभ इव तन्तुभिः\" (माधवीयधातुवृत्तौ — \"तनु विस्तारे तनादिगणस्यादिधातुः उभयपदी सेट् — तनोति, तनुते; क्तप्रत्यये नलोपे ततः, विततः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śvetāśvatara Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "The eponymous lead root of Gaṇa 8 (Tanādi, Ubhayapada: तनोति / तनुते, 'stretches, spreads, extends, weaves, performs a rite'). Its kta-participle drops न् by Pāṇini 6.4.37 to form ततम् ('pervaded' — Bhagavad Gītā 2.17: 'Know That to be indestructible by which all this universe is pervaded [tatam]').",
    "words": [
      [
        "ततम् / विततम्",
        "pervaded / spread out / extended (Gītā 2.17, 9.4)"
      ],
      [
        "तनुः / तनूः",
        "slender body / physical form (Gītā 7.21)"
      ],
      [
        "तन्तुः / तन्त्रम्",
        "thread / loom / philosophical system or Tantra scripture"
      ],
      [
        "सन्तानः / सन्ततिः",
        "unbroken lineage / offspring / continuity"
      ],
      [
        "तनयः / तनया",
        "son / daughter ('continuing the family line')"
      ],
      [
        "तनादिः",
        "the 8th Pāṇinian verb class (Tanādi-gaṇa)"
      ]
    ]
  },
  {
    "dhatu": "तनु",
    "lat": "तानयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"तानयति श्रद्धया सेवते\" (माधवीयधातुवृत्तौ — \"तनु श्रद्धोपकरणयोः चुरादिः परस्मैपदी — तानयति; श्रद्धोपकरणे सहकारित्वे वा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "The Gaṇa 10 (Curādi) entry of तनु (`तानयति` — tānayati, 'assists, supports with faith, or stretches a musical tone'), linked with तानः (extended musical note/melodic phrase in Indian classical music) and तानपुरा (drone instrument).",
    "words": [
      [
        "तानः",
        "extended musical phrase / keynote in classical Indian music"
      ],
      [
        "वितानम्",
        "canopy / pavilion / expansion / Vedic sacrifice"
      ],
      [
        "ताननम्",
        "extending / assisting"
      ]
    ]
  },
  {
    "dhatu": "तत्रि",
    "lat": "तन्त्रयते",
    "gana": 10,
    "pada": "A",
    "quote": "\"कुटुम्बं तन्त्रयते गृहस्थः\" (माधवीयधातुवृत्तौ — \"तत्रि कुटुम्बधारणे चुरादिः आत्मनेपदी; इदित्त्वान्नुमागमः — तन्त्रयते; स्वतन्त्रः = स्वाधीनः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), tatr[i] in Gaṇa 10A forms तन्त्रयते (tantrayate — governs, maintains a household/realm, administers systematically). Yields स्वतन्त्रः (independent/sovereign, Pāṇini 1.4.54 `स्वतन्त्रः कर्ता`), परतन्त्रः (dependent), and तन्त्रम् (governance/system).",
    "words": [
      [
        "स्वतन्त्रः / स्वतन्त्रता",
        "independent / free / autonomous (Pāṇini 1.4.54: स्वतन्त्रः कर्ता)"
      ],
      [
        "परतन्त्रः",
        "dependent / subservient to another"
      ],
      [
        "तन्त्रम्",
        "system / governance / treatise / sacred Tantra"
      ],
      [
        "मन्त्रतन्त्रम्",
        "mystical formula and ritual technique"
      ]
    ]
  },
  {
    "dhatu": "तप",
    "lat": "तपति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तपाम्यहमहं वर्षं निगृह्णाम्युत्सृजामि च।\" (श्रीमद्भगवद्गीता ९.१९) तथा च कठोपनिषदि २.३.३ — \"भयादस्याग्निस्तपति भयात्तपति सूर्यः।\" (माधवीयधातुवृत्तौ — \"तप सन्तापे भ्वादिः अनिट् — तपति; अनुतापे दिवादौ तप्यते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Kaṭha Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to shine with heat, burn, or radiate warmth (तपति — tapati). In Bhagavad Gītā 9.19, Lord Kṛṣṇa says: 'I give heat (tapāmi); I withhold and send forth the rain,' and Kaṭha Upaniṣad 2.3.3 declares: 'Out of awe of Brahman, fire burns (tapati) and the sun shines (tapati).'",
    "words": [
      [
        "तपः / तपस्या",
        "spiritual austerity / burning discipline (Gītā 17.14–16)"
      ],
      [
        "तपस्वी",
        "ascetic / one devoted to austerity"
      ],
      [
        "तापः / सन्तापः",
        "heat / burning distress / the three miseries (तापत्रयम्)"
      ],
      [
        "तप्तः",
        "heated / purified by fire (e.g. तप्तकाञ्चनम्)"
      ],
      [
        "प्रतापः",
        "majesty / fiery valor / glory"
      ]
    ]
  },
  {
    "dhatu": "तप",
    "lat": "तप्यते",
    "gana": 4,
    "pada": "A",
    "quote": "\"स तपोऽतप्यत। स तपस्तप्त्वा इदं सर्वमसृजत।\" (तैत्तिरीयोपनिषत् २.६.१) (पाणिनीयसूत्रे 'तपस्तपःकर्मकस्यैव' ३.१.८८ — तपः कर्मणि आत्मनेपदम् तप्यते; दिवादौ ऐश्वर्ये/सन्तापे च तप्यते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Taittirīya Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "The Gaṇa 4 Ātmanepada entry of तप (`तप्यते` — tapyate, 'performs deep austerity, feels remorse, or exercises sovereign power'), celebrated in Taittirīya Upaniṣad 2.6.1 ('He performed intense austerity [atapyata]; having performed austerity, He created all this') and Bhagavad Gītā 17.5 (`तप्यन्ते ये तपो जनाः`).",
    "words": [
      [
        "अनुतापः / पश्चात्तापः",
        "remorse / repentance"
      ],
      [
        "तपोवनम्",
        "sacred hermitage grove for austerity"
      ],
      [
        "तप्तमानसः",
        "afflicted or fervent in heart"
      ]
    ]
  },
  {
    "dhatu": "तमु",
    "lat": "ताम्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"असतो मा सद्गमय। तमसो मा ज्योतिर्गमय।\" (बृहदारण्यकोपनिषत् १.३.२८) (पाणिनीयसूत्रे 'शमामष्टानां दीर्घः श्यनि' ७.३.७४ — ताम्यति; क्तप्रत्यये तान्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Bṛhadāraṇyaka Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the eight Śamādi roots (Gaṇa 4P) that lengthen their vowel before śyan by Pāṇini 7.3.74 to form ताम्यति (tāmyati — gasps, grows faint, pines with desire, or grows dark). Yields तमः / तमस् (darkness, inertia — one of the three guṇas, immortalized in `तमसो मा ज्योतिर्गमय`, Bṛhadāraṇyaka 1.3.28).",
    "words": [
      [
        "तमः / तमस्",
        "darkness / ignorance / the guṇa of inertia (Gītā 14.8, Bṛhadāraṇyaka 1.3.28)"
      ],
      [
        "तामसः / तामसिकः",
        "pertaining to tamas / dark / slothful"
      ],
      [
        "तामिस्रम्",
        "pitch darkness / gloomy realm"
      ],
      [
        "तान्तः",
        "exhausted / fainting / distressed (kta of तमु)"
      ]
    ]
  },
  {
    "dhatu": "तर्ज",
    "lat": "तर्जति / तर्जयते",
    "gana": 1,
    "pada": "P",
    "quote": "\"सन्तर्जयन्तः समरे\" (वाल्मीकिरामायणे युद्धकाण्डे / महाभारते) (माधवीयधातुवृत्तौ — \"तर्ज भर्त्सने भ्वादिः परस्मैपदी — तर्जति; चुरादौ गर्व्यादिः आत्मनेपदी — तर्जयते; तर्जनी = अङ्गुलीविशेषः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to threaten, scold, or menace fiercely (तर्जति 1P / तर्जयते 10A), this root gives तर्जनम् (threatening/rebuke) and तर्जनी (the index finger — literally 'the warning/scolding finger' pointed when admonishing).",
    "words": [
      [
        "तर्जनी",
        "the index / forefinger ('the admonishing finger')"
      ],
      [
        "तर्जनम् / सन्तर्जनम्",
        "threatening / scolding / fierce rebuke"
      ],
      [
        "तर्जितः",
        "threatened / intimidated / scolded"
      ]
    ]
  },
  {
    "dhatu": "तर्द",
    "lat": "तर्दति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तर्दति हिनस्ति\" (माधवीयधातुवृत्तौ — \"तर्द हिंसायां भ्वादिः परस्मैपदी सेट् — तर्दति; अतर्दत्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A 1st-class Parasmaipada seṭ root meaning to strike, pierce, or injure (तर्दति — tardati), preserved in Vedic hymns (where Indra cleaves open the waters) and Pāṇinian Dhātuvṛtti.",
    "words": [
      [
        "तर्दनम्",
        "striking / piercing / injuring"
      ],
      [
        "अतर्दितः",
        "uninjured / unbroken"
      ]
    ]
  },
  {
    "dhatu": "तर्क",
    "lat": "तर्कयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"नैषा तर्केण मतिरापनेया।\" (कठोपनिषत् १.२.९) तथा च ब्रह्मसूत्रे २.१.११ — \"तर्काप्रतिष्ठानात्।\" (माधवीयधातुवृत्तौ — \"तर्क भाषार्थे / वितर्के चुरादिः — तर्कयति; तर्कः = ऊहः न्यायशास्त्रं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Kaṭha Upaniṣad · Brahma Sūtra · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to reason, conjecture, infer, or examine logically (तर्कयति — tarkayati, Gaṇa 10P), this root yields तर्कः (logical reasoning / Nyāya-Vaiśeṣika science of logic), famous in Kaṭha Upaniṣad 1.2.9 ('This wisdom of the Self is not attained by dry speculation [na tarkeṇa]') and Brahma Sūtra 2.1.11 (`तर्काप्रतिष्ठानात्`).",
    "words": [
      [
        "तर्कः / तर्कशास्त्रम्",
        "logical reasoning / debate / Nyāya logic (e.g. Tarka-saṅgraha)"
      ],
      [
        "वितर्कः",
        "deliberation / counter-argument / negative thought (Yoga Sūtra 2.33)"
      ],
      [
        "अतर्क्यः",
        "beyond mere dry logic / inconceivable"
      ],
      [
        "तार्किकः",
        "logician / Nyāya philosopher"
      ]
    ]
  },
  {
    "dhatu": "तल",
    "lat": "तालयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"तालयति प्रतिष्ठापयति\" (माधवीयधातुवृत्तौ — \"तल प्रतिष्ठायां चुरादिः परस्मैपदी — तालयति; तलम् = आधारः, करपृष्ठम्, पातालम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to establish firmly, fix a base, or complete (तालयति — tālayati, Gaṇa 10P), this root gives तलम् (surface, foundation, palm of hand, sole of foot, or planetary realm — e.g. भूतलम्, करतलम्, पातालम्) and तालः (rhythmic musical beat / palmyra palm).",
    "words": [
      [
        "तलम्",
        "surface / base / palm (करतलम्) / seven lower realms (अतल, वितल... पातालम्)"
      ],
      [
        "तालः",
        "musical rhythm / time-measure / clapping / palmyra tree"
      ],
      [
        "तल्पः",
        "couch / bed / upper chamber"
      ]
    ]
  },
  {
    "dhatu": "तसु",
    "lat": "तस्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"तस्यति क्षीयते / उत्तस्यति\" (माधवीयधातुवृत्तौ — \"तसु उपक्षये दिवादिः परस्मैपदी सेट् — तस्यति; उपक्षयः ह्रासः विक्षेपो वा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to fade, dwindle, become exhausted, or toss/cast away (तस्यति — tasyati, Gaṇa 4P seṭ), preserved in Pāṇini's Divādi-gaṇa and Mādhavīya Dhātuvṛtti.",
    "words": [
      [
        "तसनम्",
        "fading / dwindling / throwing up"
      ],
      [
        "उत्तस्तः",
        "tossed upward / cast"
      ]
    ]
  },
  {
    "dhatu": "तायृ",
    "lat": "तायते",
    "gana": 1,
    "pada": "A",
    "quote": "\"तायते यज्ञः / तायते वंशः\" (माधवीयधातुवृत्तौ — \"तायृ सन्तानपालनयोः भ्वादिः आत्मनेपदी सेट् — तायते; सन्तानः विस्तारः प्रबन्धश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to spread continuously, extend, or protect/preserve (तायते — tāyate, Gaṇa 1A seṭ), closely related to तनु; used in Vedic and classical ritual prose (`तायते यज्ञः` — 'the sacrifice is carried forward/extended').",
    "words": [
      [
        "तायनम्",
        "extending / spreading continuously / protecting"
      ],
      [
        "तायितः",
        "spread / protected"
      ]
    ]
  },
  {
    "dhatu": "तिज",
    "lat": "तितिक्षते / तेजयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"मात्रास्पर्शास्तु कौन्तेय शीतोष्णसुखदुःखदाः। आगमापायिनोऽनित्यास्तांस्तितिक्षस्व भारत॥\" (श्रीमद्भगवद्गीता २.१४) (पाणिनीयसूत्रे 'गुप्तिज्किद्भ्यः सन्' ३.१.५ — क्षमायां नित्यं सन् तितिक्षते; निशाने तु तेजयति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 3.1.5 (guptijkidbhyaḥ san), तिज obligatorily takes the desiderative suffix san in the sense of forbearance to form तितिक्षते (titikṣate — endures calmly without complaint), immortalized in Bhagavad Gītā 2.14: 'Endure them patiently (tāṁs titikṣasva), O Bhārata!' Without san (or in 10P तेजयति), it means to sharpen and gives तेजस् (radiant splendor/fire) and तीक्ष्णः (razor-sharp).",
    "words": [
      [
        "तितिक्षा",
        "calm forbearance / patient endurance of dualities (Gītā 2.14 & Vedānta Ṣaṭ-sampatti)"
      ],
      [
        "तितिक्षुः",
        "forbearing / patient sage"
      ],
      [
        "तेजः / तेजस्",
        "radiant splendor / spiritual luster / fire (Gītā 7.10, 10.36)"
      ],
      [
        "तेजस्वी",
        "radiant / brilliant / vigorous (Śānti-pāṭha: तेजस्वि नावधीतमस्तु)"
      ],
      [
        "तीक्ष्णः",
        "sharp / keen / pungent / intense"
      ]
    ]
  },
  {
    "dhatu": "तिपृ",
    "lat": "तेपते",
    "gana": 1,
    "pada": "A",
    "quote": "\"तेपते क्षरति जलं मेघात्\" (माधवीयधातुवृत्तौ — \"तिपृ क्षरणार्थे भ्वादिः आत्मनेपदी अनिट् — तेपते; क्षरणं स्रवणम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ 1st-class Ātmanepada root meaning to drip, ooze, or trickle (तेपते — tepate), paired in the Bhvādi-gaṇa with स्तिपृ and ष्टेपृ.",
    "words": [
      [
        "तेपनम्",
        "dripping / trickling"
      ],
      [
        "तिप्तः",
        "dripped / oozed"
      ]
    ]
  },
  {
    "dhatu": "तिम",
    "lat": "तिम्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"तिम्यति आर्द्रीभवति\" (माधवीयधातुवृत्तौ — \"तिम आर्द्रीभावे दिवादिः परस्मैपदी सेट् — तिम्यति; तिमिरम् = अन्धकारः, तिमिः = महामत्स्यः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to become damp, wet, or still (तिम्यति — timyati, Gaṇa 4P seṭ), this root is associated in traditional etymology with तिमिरम् (deep darkness / cataract of the eye in Āyurveda — famously in `अज्ञानतिमिरान्धस्य`) and तिमिः / तिमिङ्गिलः (huge ocean whale).",
    "words": [
      [
        "तिमिरम्",
        "deep darkness / blindness of ignorance (अज्ञानतिमिरान्धस्य)"
      ],
      [
        "तिमिः / तिमिङ्गिलः",
        "great whale / leviathan of the ocean"
      ],
      [
        "तिमितः / स्तिमितः",
        "damp / wet / motionless / tranquil"
      ]
    ]
  },
  {
    "dhatu": "तिल",
    "lat": "तिलति",
    "gana": 6,
    "pada": "P",
    "quote": "\"तिलति स्निह्यति\" (माधवीयधातुवृत्तौ — \"तिल स्नेहने तुदादिः — तिलति; चुरादौ तेलयति; तिलः = धान्यविशेषः, तस्माद् तैलम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to be oily, unctuous, or glossy (तिलति 6P / तेलयति 10P), this root yields तिलः (sesame seed — sacred in śrāddha and offerings), तैलम् (oil — literally 'derived from tila' via aṇ), and तिलकम् (auspicious forehead mark shaped like a sesame seed).",
    "words": [
      [
        "तिलः",
        "sesame seed"
      ],
      [
        "तैलम्",
        "oil (originally sesame oil — तिल + अण्)"
      ],
      [
        "तिलकः / तिलकम्",
        "auspicious forehead mark / jewel or ornament of a lineage (e.g. रघुकुलतिलकः)"
      ],
      [
        "तिलोत्तमा",
        "celestial apsaras ('composed of the finest particles')"
      ]
    ]
  },
  {
    "dhatu": "तु",
    "lat": "तौति",
    "gana": 2,
    "pada": "P",
    "quote": "\"तौति गच्छति वर्धते वा\" (पाणिनीयसूत्रे 'तुस्तुशम्यमः सार्वधातुके' ७.३.८९ — \"हलादौ पिति ईडागमे तवीति / तौति; अदादिः छान्दसः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 2 (Adādi) Vedic root meaning to be strong, prevail, grow, or move (तौति / तवीति by Pāṇini 7.3.89); it is the Vedic root behind तुवि- ('mighty/abundant') and तवस् ('strength/vigor').",
    "words": [
      [
        "तवस्",
        "Vedic strength / power / vigor"
      ],
      [
        "तुवि-",
        "mighty / abundant (Vedic prefix, e.g. तुविजात)"
      ]
    ]
  },
  {
    "dhatu": "तुजि",
    "lat": "तुञ्जति / तुञ्जयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तुञ्जति बलादाने पालने वा\" (माधवीयधातुवृत्तौ — \"तुजि पालने भ्वादिः — तुञ्जति; चुरादौ भाषायां/हिंसाबलादाननिकेतनेषु तुञ्जयति; तुङ्गः = उन्नतः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), tuj[i] forms तुञ्जति (1P — 'protects, guards, strikes') and तुञ्जयति (10P); semantically linked in lexicons with तुङ्गः (lofty, towering, e.g. तुङ्गभद्रा river).",
    "words": [
      [
        "तुङ्गः",
        "lofty / towering / eminent (e.g. तुङ्गशिखरम्, तुङ्गभद्रा)"
      ],
      [
        "तुञ्जनम्",
        "protecting / striking / urging"
      ]
    ]
  },
  {
    "dhatu": "तुद",
    "lat": "तुदति / तुदते",
    "gana": 6,
    "pada": "U",
    "quote": "\"वाक्शल्यैस्तुदन्ति\" (महाभारते) (माधवीयधातुवृत्तौ — \"तुद व्यथने तुदादिगणस्यादिधातुः उभयपदी अनिट् — तुदति, तुदते; क्तप्रत्यये तुन्नः, प्रतोदः = कशादण्डः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "The eponymous lead root of Gaṇa 6 (Tudādi-gaṇa, Ubhayapada aniṭ: तुदति / तुदते, 'pricks, goads, pierces, pains'). Yields प्रतोदः (charioteer's goad/whip — famous in the Gītā iconography of Pārthasārathi), तोदः (sharp piercing pain in Āyurveda), and तुन्नः (pricked/wounded).",
    "words": [
      [
        "तुदादिः",
        "the 6th Pāṇinian verb class (Tudādi-gaṇa)"
      ],
      [
        "प्रतोदः",
        "charioteer's goad / whip"
      ],
      [
        "तोदः / तोदनम्",
        "piercing pain / pricking / goading"
      ],
      [
        "तुन्नः / वितुन्नः",
        "pierced / pricked / wounded"
      ]
    ]
  },
  {
    "dhatu": "तुबि",
    "lat": "तुम्बति / तुम्बयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तुम्बति अर्दने\" (माधवीयधातुवृत्तौ — \"तुबि अर्दने भ्वादिः — तुम्बति; चुरादौ तुम्बयति; तुम्बी = अलाबूः वीणापात्रं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), tub[i] forms तुम्बति (1P) / तुम्बयति (10P — 'crushes, hurts'); linked in lexicons to तुम्बी / तुम्बः (bottle-gourd used as the resonator of a vīṇā/tānpurā) and तुम्बुरुः (the celestial Gandharva musician).",
    "words": [
      [
        "तुम्बी / तुम्बः",
        "bottle-gourd / acoustic resonator of a vīṇā or sitār"
      ],
      [
        "तुम्बुरुः",
        "celestial Gandharva singer devoted to Lord Viṣṇu"
      ]
    ]
  },
  {
    "dhatu": "तुर्वी",
    "lat": "तूर्वति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तूर्वति हिनस्ति शत्रून्\" (ऋग्वेदे / माधवीयधातुवृत्तौ — \"तुर्वी हिंसार्थे भ्वादिः परस्मैपदी सेट्; 'र्वोरुपधाया दीर्घ इकः' ८.२.७७ इति दीर्घे — तूर्वति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "By Pāṇini 8.2.77 (hali ca / rvor upadhāyā dīrgha ikaḥ), the vowel उ lengthens before र्व् to form तूर्वति (tūrvati — overcomes, overpowers, strikes down foes), prominent in Vedic hymns to Indra.",
    "words": [
      [
        "तूर्वणम्",
        "overpowering / subduing foes"
      ],
      [
        "तूर्णम्",
        "swiftly / quickly (Vedic/classical adverb from त्वर्)"
      ]
    ]
  },
  {
    "dhatu": "तुल",
    "lat": "तोलयति / तुलयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"तुलयाम लवेनापि न स्वर्गं नापुनर्भवम्। भगवत्सङ्गिसङ्गस्य मर्त्यानां किमुताशिषः॥\" (श्रीमद्भागवतम् १.१८.१३) (माधवीयधातुवृत्तौ — \"तुल उन्माने चुरादिः; कचित् कथादिपक्षे तुलयति, अन्यत्र तोलयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to weigh on a balance, compare, or value (तोलयति / तुलयति — tolayati / tulayati, Gaṇa 10P), immortalized in Śrīmad Bhāgavatam 1.18.13: 'We do not compare (na tulayāma) even a single moment of association with the Lord's devotees to heaven or liberation!' Yields तुल्यः (equal, Gītā 12.19) and अतुल्यः (incomparable).",
    "words": [
      [
        "तुला",
        "weighing balance / scale / zodiac sign Libra"
      ],
      [
        "तुलना",
        "comparison / weighing"
      ],
      [
        "तुल्यः",
        "equal / comparable (Gītā 12.19: तुल्यनिन्दास्तुतिः)"
      ],
      [
        "अतुलः / अतुल्यः",
        "incomparable / peerless (e.g. अतुलितबलधामम् for Hanumān)"
      ],
      [
        "तुलसी",
        "sacred Tulasī plant ('beyond compare' — devotional nirukti)"
      ]
    ]
  },
  {
    "dhatu": "तुष",
    "lat": "तुष्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"कथयन्तश्च मां नित्यं तुष्यन्ति च रमन्ति च।\" (श्रीमद्भगवद्गीता १०.९) तथा च गीतायाम् १२.१४ — \"सन्तुष्टः सततं योगी\" (माधवीयधातुवृत्तौ — \"तुष प्रीतौ दिवादिः परस्मैपदी अनिट् — तुष्यति; क्तप्रत्यये तुष्टः, सन्तुष्टः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Yoga Sūtra · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 4P root meaning to be deeply pleased, content, or satisfied (तुष्यति — tuṣyati; kta तुष्टः). Shines in Bhagavad Gītā 10.9 ('Constantly conversing about Me, devotees remain delighted [tuṣyanti] and blissful') and Yoga Sūtra 2.42 (`सन्तोषादनुत्तमः सुखलाभः` — 'From contentment [santoṣa] comes supreme happiness').",
    "words": [
      [
        "तुष्टिः / सन्तोषः",
        "contentment / inner joy / Niyama in Patañjali Yoga Sūtra"
      ],
      [
        "तुष्टः / सन्तुष्टः",
        "pleased / ever-contented (Gītā 12.14)"
      ],
      [
        "तोषणम् / परितोषः",
        "gratifying / complete satisfaction"
      ],
      [
        "आशुतोषः",
        "Lord Śiva ('swiftly pleased')"
      ]
    ]
  },
  {
    "dhatu": "तुस",
    "lat": "तोसति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तोसति शब्दे\" (माधवीयधातुवृत्तौ — \"तुस ह्रस ह्लस रसा शब्दे भ्वादिः परस्मैपदी सेट् — तोसति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A 1st-class Parasmaipada seṭ root meaning to sound or resound (तोसति — tosati), recorded in Pāṇini's Bhvādi-gaṇa.",
    "words": [
      [
        "तोसनम्",
        "sounding / resonating"
      ]
    ]
  },
  {
    "dhatu": "तृण्हू",
    "lat": "तृंहति / तृणेढि",
    "gana": 6,
    "pada": "P",
    "quote": "\"तृणेढि हिनस्ति शत्रुम्\" (पाणिनीयसूत्रे 'तृणह इम्' ७.३.९२ — \"रुधादौ हलादौ पिति इमागमः — तृणेढि, तृण्ढः, तृंहन्ति; तुदादौ तु तृंहति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "A famous test-case in Pāṇinian morphology: in Gaṇa 7 (Rudhādi), Pāṇini 7.3.92 (`तृणह इम्`) inserts इम् before consonant-initial strong endings to produce the extraordinary form तृणेढि (tṛṇeḍhi — crushes, shatters), while Gaṇa 6 gives तृंहति.",
    "words": [
      [
        "तृंहणम्",
        "crushing / bruising / destroying"
      ],
      [
        "तृढः",
        "crushed / shattered"
      ]
    ]
  },
  {
    "dhatu": "तृप",
    "lat": "तृप्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"भूयः कथय तृप्तिर्हि शृण्वतो नास्ति मेऽमृतम्।\" (श्रीमद्भगवद्गीता १०.१८) तथा च गीतायाम् ३.१७ — \"आत्मन्येव च सन्तुष्टः... आत्मरतिरेव... तृप्तः\" (पाणिनीयसूत्रे 'रधादिभ्यश्च' ७.२.४५ वेट् — तर्पिता/तर्प्ता/त्रप्ता; दिवादिः — तृप्यति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A Radhādi Gaṇa 4P Veṭ root meaning to be fully satisfied, nourished, or satiated (तृप्यति — tṛpyati; kta तृप्तः). In Bhagavad Gītā 10.18, Arjuna exclaims: 'There is no satiation (na tṛptiḥ) for me in drinking the nectar of Your words!' Its causative तर्पयति yields तर्पणम् (ritual water-offering to devas, ṛṣis, and pitṛs).",
    "words": [
      [
        "तृप्तिः / अतृप्तिः",
        "deep satisfaction / satiation (Gītā 10.18)"
      ],
      [
        "तृप्तः / आत्मतृप्तः",
        "satisfied / self-fulfilled sage (Gītā 3.17, 6.8)"
      ],
      [
        "तर्पणम्",
        "sacred water-offering gratifying deities, sages, and ancestors"
      ],
      [
        "सन्तर्पणम्",
        "nourishing / full gratification"
      ]
    ]
  },
  {
    "dhatu": "तृप",
    "lat": "तृप्नोति / तृम्पति",
    "gana": 5,
    "pada": "P",
    "quote": "\"तृम्पति / तृप्नोति प्रीणने\" (माधवीयधातुवृत्तौ — \"तृप प्रीणने स्वादिः तृप्नोति; तुदादिः तृप तृम्पति; चुरादौ सन्दीपने तर्पयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Alongside its primary Gaṇa 4P entry (`तृप्यति`), Pāṇini also lists तृप in Gaṇa 5P (`तृप्नोति`), Gaṇa 6P (`तृम्पति` — with nasal infix), and Gaṇa 10P (`तर्पयति` — 'kindles, gratifies'), attested in Vedic usage.",
    "words": [
      [
        "तर्पकः",
        "nourishing / gratifying (e.g. Tarpaka Kapha in Āyurveda)"
      ],
      [
        "तृम्पत्",
        "becoming satisfied (Vedic participle)"
      ]
    ]
  },
  {
    "dhatu": "तृफ",
    "lat": "तृफति / तृम्फति",
    "gana": 6,
    "pada": "P",
    "quote": "\"तृफति तृम्फति वा तृप्तौ\" (माधवीयधातुवृत्तौ — \"तृप तृफ तृप्तौ तुदादिः शेफादिः — तृफति, नुमा तृम्फति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Paired with तृप in Gaṇa 6 (Tudādi), तृफ / तृम्फ forms तृफति or तृम्फति ('is satisfied, delights'), preserved in Pāṇinian Dhātupāṭha commentaries.",
    "words": [
      [
        "तर्पणम् / तर्फणम्",
        "gratifying / satisfaction"
      ]
    ]
  },
  {
    "dhatu": "ञितृषा",
    "lat": "तृष्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"तृष्णासङ्गसमुद्भवम्\" (श्रीमद्भगवद्गीता १४.७) तथा च श्रीमद्भागवते १०.१.४ — \"निवृत्ततर्षैरुपगीयमानात्\" (पाणिनीयसूत्रे 'ञीतः क्तः' ३.२.१८७ — वर्तमाने क्तः तृषितः = पिपासितः; दिवादिः सेट् — तृष्यति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Pāṇini Aṣṭādhyāyī",
    "trans": "Because this root begins with the it-marker ञि (ñit), Pāṇini 3.2.187 gives its past participle तृषितः a present-tense sense ('is thirsty right now'). It yields तृष्णा (craving/thirst — Bhagavad Gītā 14.7 on rajas springing from tṛṣṇā and attachment) and निवृत्ततर्षः ('whose worldly thirst has ceased', Śrīmad Bhāgavatam 10.1.4).",
    "words": [
      [
        "तृष्णा",
        "thirst / intense worldly craving (Gītā 14.7)"
      ],
      [
        "तृषा / तृट्",
        "physical thirst"
      ],
      [
        "तृषितः",
        "thirsty (present-tense kta via ञि-marker, Pāṇini 3.2.187)"
      ],
      [
        "वितृष्णः / निवृत्ततर्षः",
        "free from craving / tranquil sage"
      ]
    ]
  },
  {
    "dhatu": "तॄ",
    "lat": "तरति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तरति शोकमात्मवित्।\" (छान्दोग्योपनिषत् ७.१.३) तथा च श्रीमद्भगवद्गीतायाम् ७.१४ — \"मामेव ये प्रपद्यन्ते मायामेतां तरन्ति ते॥\" (पाणिनीयसूत्रे 'तॄफलभजत्रपश्च' ६.४.१२२ तथा 'ऋत इद्धातोः' ७.१.१०० — तरति, तीर्णः, तारयति, अवतारः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Chāndogya Upaniṣad · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the grandest liberation roots in Indian spirituality (तरति — tarati, 'crosses over, sails across, transcends'). Chāndogya Upaniṣad 7.1.3 declares: 'The knower of the Self crosses beyond (tarati) sorrow,' and Bhagavad Gītā 7.14 promises: 'Those who surrender unto Me alone easily cross over (taranti) this Māyā!' With अव (अव + तॄ) it gives अवतारः ('divine descent').",
    "words": [
      [
        "अवतारः",
        "divine incarnation / descent (अव + तॄ + घञ्)"
      ],
      [
        "तीर्थम्",
        "sacred ford / holy pilgrimage site / spiritual crossing-place"
      ],
      [
        "तरणम् / निस्तारः",
        "crossing over / deliverance from saṁsāra"
      ],
      [
        "उत्तरम् / उत्तीर्णः",
        "north / answer / higher / passed across"
      ],
      [
        "तारकः",
        "deliverer / savior (e.g. Tāraka-mantra Rāma-nāma)"
      ],
      [
        "दुस्तरः",
        "extremely difficult to cross (Gītā 7.14: माया दुरत्यया / दुस्तरा)"
      ]
    ]
  },
  {
    "dhatu": "त्यज",
    "lat": "त्यजति",
    "gana": 1,
    "pada": "P",
    "quote": "\"सर्वधर्मान्परित्यज्य मामेकं शरणं व्रज।\" (श्रीमद्भगवद्गीता १८.६६) तथा च गीतायाम् २.४८ — \"सङ्गं त्यक्त्वा धनञ्जय।\" (माधवीयधातुवृत्तौ — \"त्यज हानौ भ्वादिः परस्मैपदी अनिट् — त्यजति; क्तप्रत्यये त्यक्तः, क्त्वा त्यक्त्वा, ल्यपि परित्यज्य\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to renounce, relinquish, or forsake (त्यजति — tyajati; kta त्यक्तः, ktvā त्यक्त्वा, lyap परित्यज्य). Anchors the culminating verse of the Bhagavad Gītā (18.66: 'Abandoning [parityajya] all varieties of dharma, surrender unto Me alone') and the entire 18th chapter's discourse on त्यागः (true renunciation).",
    "words": [
      [
        "त्यागः / परित्यागः",
        "renunciation / selfless sacrifice (Gītā 18.2–12)"
      ],
      [
        "त्यागी",
        "renunciant / selfless giver"
      ],
      [
        "त्यक्तः / त्यक्त्वा",
        "abandoned / having renounced (Gītā 2.48)"
      ],
      [
        "त्याज्यम्",
        "that which ought to be given up (Gītā 18.3)"
      ]
    ]
  },
  {
    "dhatu": "त्रपूष्",
    "lat": "त्रपते",
    "gana": 1,
    "pada": "A",
    "quote": "\"न त्रपते साधुः सत्यं वक्तुम्\" (वाल्मीकिरामायणे महाभारते च — \"त्रपा / त्रपितः\") (माधवीयधातुवृत्तौ — \"त्रपूष् लज्जायां भ्वादिः आत्मनेपदी; ऊदित्त्वाद् वेट् — त्रपितुम् / त्रप्तुम्; 'तॄफलभजत्रपश्च' ६.४.१२२ इति लिटि त्रेपे\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Marked with long ū (ūdit → Veṭ), त्रपूष् forms त्रपते (trapate — feels bashful, modest, or ashamed) and takes एत्व in Liṭ by Pāṇini 6.4.122 (त्रेपे). Yields त्रपा (modesty, bashfulness, sense of shame) and अपत्रपा (restraint from wrongdoing).",
    "words": [
      [
        "त्रपा / अपत्रपा",
        "modesty / bashfulness / healthy sense of shame"
      ],
      [
        "त्रपितः / त्रस्तः",
        "ashamed / abashed"
      ],
      [
        "निर्लज्जः / व्रीडितः / व्यपत्रपः",
        "shameless vs modest"
      ]
    ]
  },
  {
    "dhatu": "त्रसी",
    "lat": "त्रस्यति / त्रसति",
    "gana": 4,
    "pada": "P",
    "quote": "\"अत्रस्तः समरे शूरः\" (वाल्मीकिरामायणे युद्धकाण्डे / महाभारते) (पाणिनीयसूत्रे 'वा भ्राशभ्लाशभ्रमुक्रमुक्लमुत्रसित्रुटिलषः' ३.१.७० — दिवादौ त्रस्यति, भ्वादौ त्रसति; क्तप्रत्यये त्रस्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "One of the eight optional śyan/śap roots listed in Pāṇini 3.1.70 (conjugating both as त्रस्यति 4P and त्रसति 1P, 'trembles with fear, is terrified, dreads'). Yields त्रासः / सन्त्रासः (terror/alarm) and त्रस्तः (frightened/panicked).",
    "words": [
      [
        "त्रासः / सन्त्रासः",
        "terror / dread / alarm"
      ],
      [
        "त्रस्तः / सन्त्रासितः",
        "frightened / terrified / panicked"
      ],
      [
        "अत्रस्तः",
        "fearless / undaunted"
      ]
    ]
  },
  {
    "dhatu": "त्रुट",
    "lat": "त्रुट्यति / त्रुटति",
    "gana": 6,
    "pada": "P",
    "quote": "\"अटति यद्भवानह्नि काननं त्रुटिर्युगायते त्वामपश्यताम्।\" (श्रीमद्भागवतम् १०.३१.१५ — गोपीगीतम्) (पाणिनीयसूत्रे ३.१.७० — तुदादौ त्रुटति, दिवादौ त्रुट्यति; छेदने = त्रोटयति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Pāṇini Aṣṭādhyāyī",
    "trans": "Meaning to snap, break, or split into tiny fragments (त्रुटति 6P / त्रुट्यति 4P by Pāṇini 3.1.70; causative त्रोटयति 'breaks/plucks'), this root gives त्रुटिः (a split-second atomic unit of time, or a flaw/error) — immortalized in the Gopī-gīta (Bhāgavatam 10.31.15: 'A single fraction of a second [truṭiḥ] feels like an age without seeing You').",
    "words": [
      [
        "त्रुटिः",
        "tiny fraction of a second (Bhāgavatam 10.31.15) / flaw / defect"
      ],
      [
        "त्रुटितः",
        "snapped / broken / severed"
      ],
      [
        "त्रोटनम्",
        "breaking / plucking / tearing apart"
      ]
    ]
  },
  {
    "dhatu": "त्रैङ्",
    "lat": "त्रायते",
    "gana": 1,
    "pada": "A",
    "quote": "\"स्वल्पमप्यस्य धर्मस्य त्रायते महतो भयात्।\" (श्रीमद्भगवद्गीता २.४०) तथा च गीतायाम् ४.८ — \"परित्राणाय साधूनां विनाशाय च दुष्कृताम्।\" (माधवीयधातुवृत्तौ — \"त्रैङ् पालने भ्वादिः आत्मनेपदी अनिट् — त्रायते; क्तप्रत्यये त्रातः / त्राणः ८.२.५६\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1A root meaning to protect, rescue, or deliver from peril (त्रायते — trāyate, governs Ablative of the danger). Shines in Bhagavad Gītā 2.40 ('Even a little of this Karma-yoga protects [trāyate] one from great fear') and Gītā 4.8 ('For the protection [paritrāṇāya] of the virtuous...'), and is the root behind मन्त्रः ('मननात् त्रायते इति मन्त्रः' — that which protects the mind through contemplation).",
    "words": [
      [
        "त्राणम् / परित्राणम्",
        "protection / rescue / deliverance (Gītā 4.8)"
      ],
      [
        "त्राता",
        "protector / savior (tṛc)"
      ],
      [
        "मन्त्रः",
        "sacred chant ('that which protects through reflection' — मननात् त्रायते)"
      ],
      [
        "शिरस्त्राणम् / अङ्गत्राणम्",
        "helmet / body-armor"
      ]
    ]
  },
  {
    "dhatu": "त्वक्षू",
    "lat": "त्वक्षति",
    "gana": 1,
    "pada": "P",
    "quote": "\"त्वक्षति तनूकरोति\" (माधवीयधातुवृत्तौ — \"त्वक्षू तनूकरणे भ्वादिः परस्मैपदी; ऊदित्त्वाद् वेट् — त्वक्षति; त्वष्टा = देवशिल्पी विश्वकर्मा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "A close Vedic kin of तक्षू (marked with ū → Veṭ), त्वक्षति (tvakṣati — fashions, carves, pares thin) is the Vedic root behind त्वष्टा (Tvaṣṭā — the divine cosmic artisan who shaped Indra's Vajra and the forms of living beings in the Ṛgveda).",
    "words": [
      [
        "त्वष्टा (त्वष्टृ)",
        "the Vedic divine artisan & architect of forms (father of Viśvarūpa)"
      ],
      [
        "त्वक्षणम्",
        "fashioning / paring / carving"
      ]
    ]
  },
  {
    "dhatu": "त्वच",
    "lat": "त्वचति",
    "gana": 6,
    "pada": "P",
    "quote": "\"त्वचति संवृणोति शरीरम्\" (माधवीयधातुवृत्तौ — \"त्वच संवरणे तुदादिः परस्मैपदी सेट् — त्वचति; त्वक् = चर्म वल्कलं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Āyurveda",
    "trans": "Meaning to cover, envelop, or wrap (त्वचति — tvacati, Gaṇa 6P seṭ), this root yields त्वच् / त्वक् (skin, bark, cinnamon — literally 'that which covers the body', central to Āyurvedic anatomy and sensory perception).",
    "words": [
      [
        "त्वक् / त्वचा",
        "skin / bark / sense organ of touch"
      ],
      [
        "त्वक्सारः",
        "bamboo / essence of bark"
      ],
      [
        "त्वचिसारः / त्वक्पत्रम्",
        "cinnamon bark (Āyurvedic spice)"
      ]
    ]
  },
  {
    "dhatu": "ञित्वरा",
    "lat": "त्वरते",
    "gana": 1,
    "pada": "A",
    "quote": "\"त्वरमाणा विशन्ति\" (श्रीमद्भगवद्गीता ११.२७) (पाणिनीयसूत्रे 'ञीतः क्तः' ३.२.१८७ — वर्तमाने त्वरितः; भ्वादिः आत्मनेपदी सेट्, घटादिः मित् — त्वरते, णिचि त्वरयति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A ghaṭādi (short-causative: त्वरयति) and ञि-marked (present-tense kta: त्वरितः 'hurrying') Gaṇa 1A root meaning to hasten or rush (त्वरते — tvarate). Appears in Bhagavad Gītā 11.27 describing warriors rushing swiftly (tvaramāṇāḥ) into the Cosmic Form's mouths.",
    "words": [
      [
        "त्वरा",
        "haste / swiftness / urgency"
      ],
      [
        "त्वरितम् / तूर्णम्",
        "quickly / swiftly / promptly"
      ],
      [
        "त्वरितः",
        "hastening / rapid (present-tense kta via ञि-marker)"
      ],
      [
        "त्वरणम्",
        "acceleration / speeding up (modern Sanskrit physics)"
      ]
    ]
  },
  {
    "dhatu": "त्विष",
    "lat": "त्वेषति / त्वेषते",
    "gana": 1,
    "pada": "U",
    "quote": "\"त्वेषति दीप्यते सूर्यः\" (माधवीयधातुवृत्तौ — \"त्विष दीप्तौ भ्वादिः उभयपदी अनिट् — त्वेषति, त्वेषते; त्विट् = कान्तिः तेजः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1 Ubhayapada root meaning to sparkle, gleam, or blaze with brilliance (त्वेषति / त्वेषते — tveṣati / tveṣate), yielding त्विष् (Nom. Sg. त्विट् — light, luster, radiance) and त्विषाम्पतिः (the Sun — 'Lord of Radiance').",
    "words": [
      [
        "त्विट् (त्विष्)",
        "radiance / brilliance / splendor / beauty"
      ],
      [
        "त्विषाम्पतिः / त्विषामीशः",
        "the Sun ('Lord of rays/splendor')"
      ],
      [
        "त्वेषः",
        "glittering / dazzling / impetuous (Vedic)"
      ]
    ]
  },
  {
    "dhatu": "त्सर",
    "lat": "त्सरति",
    "gana": 1,
    "pada": "P",
    "quote": "\"त्सरति छद्मना गच्छति व्याधः\" (माधवीयधातुवृत्तौ — \"त्सर छद्मगतौ भ्वादिः परस्मैपदी सेट् — त्सरति; त्सरुः = खड्गमुष्टिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to creep stealthily, stalk, or move covertly (त्सरति — tsarati, Gaṇa 1P seṭ), this rare initial-cluster root gives त्सरुः (sword-hilt / handle of a weapon) and त्सरणम् (stealthy creeping).",
    "words": [
      [
        "त्सरुः",
        "hilt or handle of a sword"
      ],
      [
        "त्सरणम्",
        "creeping stealthily / stalking"
      ]
    ]
  },
  {
    "dhatu": "थुर्वी",
    "lat": "थूर्वति",
    "gana": 1,
    "pada": "P",
    "quote": "\"थूर्वति हिनस्ति\" (माधवीयधातुवृत्तौ — \"थुर्वी हिंसार्थे भ्वादिः परस्मैपदी सेट्; 'र्वोरुपधाया दीर्घ इकः' ८.२.७७ इति दीर्घे — थूर्वति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "One of the very few Pāṇinian roots beginning with थ (`थुर्वी` — lengthens उ to ऊ by Pāṇini 8.2.77 → थूर्वति, 'strikes, hurts, overpowers'), grouped in Bhvādi right alongside तुर्वी, दुर्व, धुर्वी, and गुर्वी.",
    "words": [
      [
        "थूर्वणम्",
        "striking / overpowering"
      ],
      [
        "थूर्णः",
        "struck / injured"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "तक्ष": "तक्षू",
    "तन्त्र": "तत्रि",
    "तन्": "तनु",
    "ताय": "तायृ",
    "तिप": "तिपृ",
    "तृष": "ञितृषा",
    "त्रप": "त्रपूष्",
    "त्रस": "त्रसी",
    "त्रै": "त्रैङ्",
    "त्वक्ष": "त्वक्षू",
    "त्वर": "ञित्वरा",
    "थुर्व": "थुर्वी",
    "तुर्व": "तुर्वी",
}

NO_PREFIX_STRIP = {"डुल", "टुबि"}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_16_ta_tha.py")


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
    (bdir / "batch_16_ta_tha.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v16";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 16 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 16: enrich ta -> thurvi (47 core Dhatus with Dhatuvrtti, Sastra quotes & 148 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
