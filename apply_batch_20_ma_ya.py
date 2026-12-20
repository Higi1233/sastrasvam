#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 20 Alphabetical Enrichment (म → येषृ · Completing म–य)
=========================================================================
Enriches 53 core Pāṇinian dhātus covering the entire म–य section
(मत्रि → येषृ, including मदी, मदि, मन 4A & मनु 8A, मन्थ, मह & महि, मा 2P &
माङ् 3A, मान/मीमांसते, डुमिञ्, ञिमिदा, मुचॢ, मुह, टुमस्जो, मृङ्, मृजूष्,
मृद, मृश, मृष, म्ना, यज, यती, यमु 1P & 10P, या, टुयाचृ, यु 2P & 9U,
युज 4A & युजिर् 7U, युध) with Mādhavīya Dhātuvṛtti, Pāṇini Aṣṭādhyāyī,
Bhagavad Gītā, Śrīmad Bhāgavatam, Vālmīki Rāmāyaṇa, Mahābhārata, Upaniṣads,
Yoga Sūtra, Mīmāṁsā Sūtra, and Yajurveda citations plus 197 intricate
derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Homonym-safe & vowel-length-safe matching with used-ID collision guard
  (keeps मन 4A != मनु 8A != मान 1A/10P, मा 2P != माङ् 3A, मह != महि,
  मृङ् != मृजूष् != मृड != मृद != मृश != मृष, यमु 1P != यमु 10P,
  यु 2P != यु 9U, युज 4A != युजिर् 7U).
- Archives batch to batches/batch_20_ma_ya.json.
- Bumps sw.js cache to sastrasvam-v20.

Usage (inside C:\sastrasvam):
  py .\apply_batch_20_ma_ya.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "मत्रि",
    "lat": "मन्त्रयते",
    "gana": 10,
    "pada": "A",
    "quote": "\"मन्त्रयते राज्ञा सह मन्त्री\" (महाभारते शान्तिपर्वणि / अर्थशास्त्रे) (माधवीयधातुवृत्तौ — \"मत्रि गुप्तपरिभाषणे चुरादिः आत्मनेपदी; इदित्त्वान्नुमागमः — मन्त्रयते; आमन्त्रयते = आह्वयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Arthaśāstra · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), matr[i] in Gaṇa 10A forms मन्त्रयते (mantrayate — counsels privately, deliberates, advises). Yields मन्त्री (royal counselor/minister), मन्त्रणा (strategic counsel), आमन्त्रणम् (invitation), and निमन्त्रणम् (formal summons).",
    "words": [
      [
        "मन्त्रणा",
        "secret counsel / strategic deliberation"
      ],
      [
        "मन्त्री (मन्त्रिन्)",
        "minister / royal counselor (Arthaśāstra)"
      ],
      [
        "आमन्त्रणम् / निमन्त्रणम्",
        "friendly invitation / formal ritual summons"
      ],
      [
        "अभिमन्त्रितः",
        "consecrated with sacred mantras"
      ]
    ]
  },
  {
    "dhatu": "मदी",
    "lat": "माद्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"प्रमादालस्यनिद्राभिस्तन्निबध्नाति भारत।\" (श्रीमद्भगवद्गीता १४.८) तथा च कठोपनिषदि २.३.११ — \"अप्रमत्तस्तदा भवति\" (पाणिनीयसूत्रे 'शमामष्टानां दीर्घः श्यनि' ७.३.७४ — माद्यति; क्तप्रत्यये मत्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Kaṭha Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the eight Śamādi roots (Gaṇa 4P) lengthening its vowel before śyan by Pāṇini 7.3.74 (`माद्यति` — 'revels, becomes intoxicated, grows heedless'; kta मत्तः). Anchors Bhagavad Gītā 14.8 (`प्रमादः` — spiritual heedlessness born of tamas) and Kaṭha Upaniṣad 2.3.11 (`अप्रमत्तः` — ever-vigilant yogī).",
    "words": [
      [
        "मदः",
        "intoxication / pride / arrogance (one of the 6 internal enemies, ṣaḍripu)"
      ],
      [
        "प्रमादः / अप्रमादः",
        "heedlessness / negligence (Gītā 14.8) vs spiritual vigilance"
      ],
      [
        "उन्मादः",
        "madness / ecstatic frenzy"
      ],
      [
        "मत्तः / प्रमत्तः",
        "intoxicated / careless / heedless (kta of मदी)"
      ],
      [
        "मदिरा / मादकः",
        "intoxicating drink / maddening"
      ]
    ]
  },
  {
    "dhatu": "मदि",
    "lat": "मन्दते",
    "gana": 1,
    "pada": "A",
    "quote": "\"मन्दते मोदते दीप्यते वा\" (माधवीयधातुवृत्तौ — \"मदि स्तुतिमोदमदस्वप्नकान्तिगतिषु भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — मन्दते; मन्दः = शनैश्चरः, मन्दिरम् = देवालयः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), mad[i] forms मन्दते (mandate — rejoices, praises, shines gently, moves slowly). Yields मन्दः (gentle, slow — e.g. मन्दस्मितम् 'soft smile'), मन्दिरम् (sacred temple / dwelling), मन्दारः (celestial coral tree), and मन्दाकिनी (the heavenly Gaṅgā).",
    "words": [
      [
        "मन्दिरम्",
        "sacred temple / abode / palace"
      ],
      [
        "मन्दः / मन्दस्मितम्",
        "gentle / slow / soft serene smile"
      ],
      [
        "मन्दाकिनी",
        "the celestial Gaṅgā / sacred river at Citrakūṭa"
      ],
      [
        "मन्दराचलः",
        "Mount Mandara (used as the churning rod in Samudra-manthana)"
      ]
    ]
  },
  {
    "dhatu": "मन",
    "lat": "मन्यते",
    "gana": 4,
    "pada": "A",
    "quote": "\"मन्मना भव मद्भक्तो मद्याजी मां नमस्कुरु।\" (श्रीमद्भगवद्गीता १८.६५) तथा च बृहदारण्यकोपनिषदि २.४.५ — \"आत्मा वा अरे द्रष्टव्यः श्रोतव्यो मन्तव्यो निदिध्यासितव्यः।\" (माधवीयधातुवृत्तौ — \"मन ज्ञाने दिवादिः आत्मनेपदी अनिट् — मन्यते; क्तप्रत्यये मतः, क्तिन्प्रत्यये मतिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Bṛhadāraṇyaka Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 4A root meaning to think, reflect, regard, or know deeply (मन्यते — manyate; kta मतः, ktin मतिः). Powers Bṛhadāraṇyaka Upaniṣad 2.4.5 (`मन्तव्यः` — deep rational reflection, manana) and Bhagavad Gītā 18.65 (`मन्मना भव` — 'Fix your mind on Me'), giving मनस् (mind), मतिः (wisdom/opinion), and मतम् (doctrine).",
    "words": [
      [
        "मनः / मनस्",
        "mind / faculty of thought and emotion (Gītā 6.34, 18.65)"
      ],
      [
        "मतिः / सुमतिः",
        "intellect / wisdom / conviction (Gītā 18.78: नीतिर्मतिर्मम)"
      ],
      [
        "मननम्",
        "deep philosophical reflection (2nd stage of Vedāntic inquiry)"
      ],
      [
        "मतम् / सम्मतिः",
        "philosophical doctrine / view (Gītā 3.31) · consent / approval"
      ],
      [
        "मानसम् / मानसरोवरः",
        "mental / spiritual (e.g. Rāmacaritamānasa, Mānasa-sarovara)"
      ]
    ]
  },
  {
    "dhatu": "मनु",
    "lat": "मनुते",
    "gana": 8,
    "pada": "A",
    "quote": "\"इमं विवस्वते योगं प्रोक्तवानहमव्ययम्। विवस्वान्मनवे प्राह मनुरिक्ष्वाकवेऽब्रवीत्॥\" (श्रीमद्भगवद्गीता ४.१) (माधवीयधातुवृत्तौ — \"मनु अवबोधने तनादिः आत्मनेपदी सेट् — मनुते; मनुते इति मनुः, मनोः अपत्यं मानवः / मनुष्यः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Manu Smṛti · Mādhavīya Dhātuvṛtti",
    "trans": "The seṭ Gaṇa 8A (Tanādi) counterpart of मन (`मनुते` — manute, 'comprehends, reflects, meditates'). Gives मनुः (the primal lawgiver and progenitor of humanity — Bhagavad Gītā 4.1, 10.6), मनुष्यः / मानवः (human being — literally 'the thinking being / descendant of Manu'), and मन्वन्तरम् (a cosmic epoch of Manu).",
    "words": [
      [
        "मनुः",
        "progenitor of humanity & Dharma-lawgiver (Gītā 4.1, 10.6)"
      ],
      [
        "मनुष्यः / मानवः",
        "human being ('offspring of Manu / reflective being')"
      ],
      [
        "मन्वन्तरम्",
        "vast cosmic epoch presided over by one Manu (71 Mahāyugas)"
      ],
      [
        "मनुस्मृतिः",
        "classical Dharmaśāstra treatise attributed to Manu"
      ]
    ]
  },
  {
    "dhatu": "मन्थ",
    "lat": "मन्थति / मथ्नाति",
    "gana": 1,
    "pada": "P",
    "quote": "\"चञ्चलं हि मनः कृष्ण प्रमाथि बलवद्दृढम्।\" (श्रीमद्भगवद्गीता ६.३४) तथा च श्रीमद्भागवते ८.७ — \"ममन्थुः क्षीरसागरम्\" (माधवीयधातुवृत्तौ — \"मन्थ विलोडने भ्वादौ मन्थति, क्र्यादौ मथ्नाति; क्तप्रत्यये मथितः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to churn, stir vigorously, or agitate (मन्थति 1P / मथ्नाति 9P; kta मथितः). Immortalized in the cosmic Churning of the Ocean of Milk (`समुद्रमन्थनम्`, Bhāgavatam Canto 8) and Bhagavad Gītā 6.34 where Arjuna calls the restless mind `प्रमाथि` ('turbulently churning/agitating the senses').",
    "words": [
      [
        "मन्थनम् / समुद्रमन्थनम्",
        "churning / Churning of the Ocean of Milk for Amṛta"
      ],
      [
        "प्रमाथी (प्रमाथिन्)",
        "turbulent / violently agitating (Gītā 6.34)"
      ],
      [
        "मथितम्",
        "churned buttermilk / stirred"
      ],
      [
        "मन्थः / मन्थानः",
        "churning-stick (Mount Mandara in Samudra-manthana)"
      ],
      [
        "उन्मथनम्",
        "uprooting / shaking violently"
      ]
    ]
  },
  {
    "dhatu": "मह",
    "lat": "महति / महयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"महति पूजयति देवान्\" (माधवीयधातुवृत्तौ — \"मह पूजायां भ्वादिः परस्मैपदी सेट् — महति; चुरादौ महयति; महः = उत्सवः तेजश्च, महान् = पूज्यः श्रेष्ठः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to revere, honor, celebrate, or exalt (महति 1P / महयति 10P, seṭ), this majestic root yields महत् / महान् (great, noble, supreme — e.g. महात्मा, महाभारतम्), महः (festival / radiant light), and महितः (revered/worshipped).",
    "words": [
      [
        "महत् / महान्",
        "great / vast / cosmic Mahat-tattva in Sāṅkhya"
      ],
      [
        "महात्मा",
        "great-souled sage (Gītā 7.19: स महात्मा सुदुर्लभः)"
      ],
      [
        "महः / महोत्सवः",
        "radiant festival / grand celebration"
      ],
      [
        "महितः / सुमहत्",
        "honored / revered · exceedingly great"
      ]
    ]
  },
  {
    "dhatu": "महि",
    "lat": "मंहते",
    "gana": 1,
    "pada": "A",
    "quote": "\"मंहते वर्धते पूजयति वा\" (माधवीयधातुवृत्तौ — \"महि वृद्धौ भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — मंहते; महिमा = गौरवमैश्वर्यं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Śiva Mahimna Stotra",
    "trans": "Taking the nasal augment num because of its i-marker (idit), mah[i] forms मंहते (maṁhate — expands in greatness, bestows bountifully, magnifies). Yields महिमा (majesty, glory, and the yogic siddhi of expanding infinitely — famed in Puṣpadanta's Śiva-mahimna Stotra) and मही (the vast Earth).",
    "words": [
      [
        "महिमा (महिमन्)",
        "greatness / divine glory / yogic siddhi of expansion"
      ],
      [
        "मही / महीपतिः",
        "the vast Earth / sovereign king"
      ],
      [
        "महिषी",
        "consecrated Chief Queen (also buffalo)"
      ]
    ]
  },
  {
    "dhatu": "मा",
    "lat": "माति",
    "gana": 2,
    "pada": "P",
    "quote": "\"तस्माच्छास्त्रं प्रमाणं ते कार्याकार्यव्यवस्थितौ।\" (श्रीमद्भगवद्गीता १६.२४) (माधवीयधातुवृत्तौ — \"मा माने अदादिः परस्मैपदी अनिट् — माति, मातः, मान्ति; प्रमीयतेऽनेनेति प्रमाणम्, क्तप्रत्यये मितः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Nyāya-Vedānta · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 2P root meaning to measure, gauge, or span (माति — māti; kta मितः). Forms the entire epistemology (Pramāṇa-śāstra) of Indian philosophy: प्रमाणम् (valid means of knowledge — Gītā 16.24: 'Let scripture be your authority [pramāṇam]'), प्रमेयम् (object of knowledge), प्रमाता (knower), उपमा (simile), and मात्रा (measure/syllabic meter).",
    "words": [
      [
        "प्रमाणम्",
        "valid means of knowledge / scriptural authority (Gītā 16.24)"
      ],
      [
        "मानम् / परिमाणम्",
        "measure / dimension / standard / estimation"
      ],
      [
        "प्रमेयः / अप्रमेयः",
        "measurable / knowable vs immeasurable Infinite (Gītā 2.18)"
      ],
      [
        "उपमा",
        "comparison / poetic simile (famed in Kālidāsa: उपमा कालिदासस्य)"
      ],
      [
        "मात्रा",
        "measure / syllabic time-unit / sensory contact (Gītā 2.14: मात्रास्पर्शाः)"
      ]
    ]
  },
  {
    "dhatu": "माङ्",
    "lat": "मिमीते / मायते",
    "gana": 3,
    "pada": "A",
    "quote": "\"दैवी ह्येषा गुणमयी मम माया दुरत्यया।\" (श्रीमद्भगवद्गीता ७.१४) (माधवीयधातुवृत्तौ — \"माङ् माने शब्दे च जुहोत्यादौ मिमीते, दिवादौ मायते अनिट्; मिमीते विश्वं यया सा माया; निर्माति = रचयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Conjugated in Gaṇa 3A (`मिमीते` — mimīte) and Gaṇa 4A (`मायते` — māyate, 'measures out, fashions, constructs'), this root yields निर्माणम् (creation/construction), निर्मितः (fashioned), and माया (Māyā — the Lord's creative measuring-power that projects finite forms out of the Infinite, Gītā 7.14).",
    "words": [
      [
        "माया",
        "creative measuring power / cosmic illusion (Gītā 7.14, 18.61)"
      ],
      [
        "निर्माणम् / निर्माता",
        "creation / building / architect or creator"
      ],
      [
        "मितः / परिमितः / अपरिमितः",
        "measured / limited vs boundless / infinite"
      ],
      [
        "निर्मितः",
        "constructed / crafted / composed"
      ]
    ]
  },
  {
    "dhatu": "मान",
    "lat": "मीमांसते / मानयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"मानापमानयोस्तुल्यः\" (श्रीमद्भगवद्गीता १४.२५) तथा च ब्रह्मसूत्रे — \"उत्तरमीमांसा\" (पाणिनीयसूत्रे 'मान्बधदान्शान्भ्यो दीर्घश्चाभ्यासस्य' ३.१.६ — पूजायां/विचारे नित्यं सन् मीमांसते; चुरादौ मानयति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī · Mīmāṁsā Sūtra",
    "trans": "By Pāṇini 3.1.6, मान obligatorily takes desiderative san with lengthened reduplicate (`मीमांसते` — 'inquires deeply, examines reverently'), naming two of the six orthodox Darśanas: Pūrva-Mīmāṁsā and Uttara-Mīmāṁsā (Vedānta)! In Gaṇa 10P (`मानयति`) it means to honor/respect, giving मानः, सम्मानः, अपमानः, and अभिमानः.",
    "words": [
      [
        "मीमांसा",
        "profound scriptural inquiry (Pūrva-Mīmāṁsā & Vedānta Uttara-Mīmāṁsā)"
      ],
      [
        "मानः / सम्मानः",
        "honor / respect / dignity (Gītā 14.25)"
      ],
      [
        "अपमानः",
        "dishonor / insult"
      ],
      [
        "अभिमानः",
        "egoistic pride / self-identification (Gītā 16.4)"
      ],
      [
        "माननीयः / मान्यः",
        "honorable / worthy of esteem"
      ]
    ]
  },
  {
    "dhatu": "मार्ग",
    "lat": "मार्गयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"अन्वेषणे मार्गयति\" (श्रीमद्भगवद्गीता १६.२१ — \"त्रिविधं नरकस्येदं द्वारम्\" / महाभारते — \"महाजनो येन गतः स पन्थाः\") (माधवीयधातुवृत्तौ — \"मार्ग अन्वेषणे चुरादिः — मार्गयति; मार्गः = पन्थाः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10 (मार्गयति — mārgayati, 'seeks, traces, follows a path, investigates'), closely allied with मृग (`मृगयते`), this root yields मार्गः (path, spiritual way — e.g. भक्तिमार्गः, ज्ञानमार्गः, कर्ममार्गः), मार्गदर्शनम् (guidance), and मार्गशीर्षः (the sacred month praised by Kṛṣṇa in Gītā 10.35).",
    "words": [
      [
        "मार्गः",
        "path / road / spiritual discipline (Bhakti-mārga, Jñāna-mārga)"
      ],
      [
        "मार्गदर्शनम् / मार्गदर्शकः",
        "guidance / guide or mentor"
      ],
      [
        "मार्गणम्",
        "searching / seeking / arrow"
      ],
      [
        "मार्गशीर्षः",
        "auspicious lunar month Mārgaśīrṣa (Gītā 10.35: मासानां मार्गशीर्षोऽहम्)"
      ]
    ]
  },
  {
    "dhatu": "डुमिञ्",
    "lat": "मिनोति / मिनुते",
    "gana": 5,
    "pada": "U",
    "quote": "\"निमित्तमात्रं भव सव्यसाचिन्।\" (श्रीमद्भगवद्गीता ११.३३) (माधवीयधातुवृत्तौ — \"डुमिञ् प्रक्षेपणे स्वादिः उभयपदी अनिट् — मिनोति, मिनुते; निमिनोति = स्थापयति, निमित्तम् = कारणम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 5U root (`मिनोति / मिनुते` — 'casts, plants firmly in the earth, establishes, measures'). Gives निमित्तम् (instrumental cause/omen — immortalized in Bhagavad Gītā 11.33: 'Be merely an instrument [nimitta-mātraṁ bhava], O Arjuna!') and निमित्तकारणम् (efficient cause in Vedānta).",
    "words": [
      [
        "निमित्तम्",
        "instrument / efficient cause / auspicious omen (Gītā 1.31, 11.33)"
      ],
      [
        "निमित्तकारणम्",
        "efficient/intelligent cause (paired with उपादानकारणम् in Vedānta)"
      ],
      [
        "मितः / विमितः",
        "fixed / planted / established"
      ]
    ]
  },
  {
    "dhatu": "ञिमिदा",
    "lat": "मेद्यति / मेदते",
    "gana": 4,
    "pada": "P",
    "quote": "\"मेद्यति स्निह्यति\" (पाणिनीयसूत्रे 'मिदेर्गुणः' ७.३.८२ इति शिति गुणे मेद्यति; 'ञीतः क्तः' ३.२.१८७ — वर्तमाने मिन्नः; दिवादिः परस्मैपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Famous for Pāṇini 7.3.82 (`मिदेर्गुणः`), which uniquely forces guṇa before Gaṇa 4 śyan to produce मेद्यति (medyati — becomes unctuous, soft, affectionate, or melts; present-tense kta मिन्नः via ञि-marker). Yields मेदः (adipose/fat dhātu in Āyurveda) and मेदिनी (the fertile Earth).",
    "words": [
      [
        "मेदः / मेदस्",
        "nourishing fat tissue (one of the 7 dhātus in Āyurveda)"
      ],
      [
        "मेदिनी",
        "the fertile Earth"
      ],
      [
        "मिन्नः",
        "unctuous / softened / affectionate (via ञि-marker)"
      ]
    ]
  },
  {
    "dhatu": "मिल",
    "lat": "मिलति / मिलते",
    "gana": 6,
    "pada": "U",
    "quote": "\"मिलन्ति सज्जनाः सत्सङ्गे\" (माधवीयधातुवृत्तौ — \"मिल सङ्गमे तुदादिः उभयपदी सेट् — मिलति, मिलते; सम्मिलति = एकीभवति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "The warm, everyday Gaṇa 6U seṭ root meaning to meet, unite, assemble, or blend harmoniously (मिलति / मिलते — milati / milate; direct ancestor of Hindi 'milnā'), yielding मिलनम् (meeting/union), सम्मेलनम् (conference/assembly), and मिलितः (united/blended).",
    "words": [
      [
        "मिलनम् / सम्मिलनम्",
        "meeting / union / coming together"
      ],
      [
        "सम्मेलनम् / मेलकः",
        "assembly / conference / sacred festival fair (e.g. Kumbha-melā)"
      ],
      [
        "मिलितः / सम्मिलितः",
        "united / joined / mingled"
      ]
    ]
  },
  {
    "dhatu": "मिष",
    "lat": "मिषति",
    "gana": 6,
    "pada": "P",
    "quote": "\"उन्मिषन्निमिषन्नपि\" (श्रीमद्भगवद्गीता ५.९) (माधवीयधातुवृत्तौ — \"मिष स्पर्धायां तुदादिः परस्मैपदी सेट् — मिषति; उन्मिषति = नेत्रमुद्घाटयति, निमिषति = मीलयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to open the eyes, blink, gaze, or vie (मिषति — miṣati, Gaṇa 6P seṭ). Immortalized in Bhagavad Gītā 5.9 (`उन्मिषन्निमिषन्नपि` — 'even while opening and closing the eyelids, the yogī knows only the senses move among sense-objects'), giving निमेषः (blink of an eye), उन्मेषः (awakening/blooming), and अनिमिषः (the unwinking Devas).",
    "words": [
      [
        "निमेषः",
        "blink of an eye / split-second instant (Gītā 5.9)"
      ],
      [
        "उन्मेषः",
        "opening of the eyes / flash of insight or creative awakening"
      ],
      [
        "अनिमिषः / अनिमेषः",
        "unwinking / steadfast gaze / celestial Devas"
      ],
      [
        "मिषम्",
        "pretext / disguise (e.g. व्याजमिषेण)"
      ]
    ]
  },
  {
    "dhatu": "मिह",
    "lat": "मेहति",
    "gana": 1,
    "pada": "P",
    "quote": "\"मेघो वर्षति / मेहति भूमिम्\" (माधवीयधातुवृत्तौ — \"मिह सेचने भ्वादिः परस्मैपदी अनिट् — मेहति; मेहति सिञ्चतीति मेघः; आयुर्वेदे प्रमेहः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Kālidāsa Meghadūta · Caraka Saṁhitā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to sprinkle, shower, or pour down fluid (मेहति — mehati). Yields मेघः (rain-cloud — 'that which showers the earth', hero of Kālidāsa's Meghadūta), मेघनादः (Indrajit), and the Āyurvedic clinical category प्रमेहः (urinary/metabolic disorders).",
    "words": [
      [
        "मेघः",
        "rain-cloud (Kālidāsa's Meghadūtam)"
      ],
      [
        "मेघश्यामः",
        "dark-cloud-hued (beloved epithet of Śrī Kṛṣṇa and Śrī Rāma)"
      ],
      [
        "प्रमेहः",
        "urinary/metabolic disorder in Āyurveda (Caraka Saṁhitā)"
      ],
      [
        "मेहनम्",
        "sprinkling / pouring"
      ]
    ]
  },
  {
    "dhatu": "मीञ्",
    "lat": "मीनाति / मीनीते",
    "gana": 9,
    "pada": "U",
    "quote": "\"प्रमीतः\" (मनुस्मृतौ / महाभारते — दिवङ्गतः) (पाणिनीयसूत्रे 'मीनातिमिनोतिदीङां ल्यपि च' ६.१.५० — ल्यपि प्रमाय, तुमुन् मातुम्; क्र्यादिः उभयपदी अनिट् — मीनाति, मीनीते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Manu Smṛti · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 9U root (`मीनाति / मीनीते` — 'injures, diminishes, causes to vanish'; substitutes आ before non-śit suffixes by Pāṇini 6.1.50 → प्रमाय). Gives प्रमीतः ('departed/deceased') and प्रमीतिः ('dissolution/passing').",
    "words": [
      [
        "प्रमीतः",
        "departed / passed away / deceased"
      ],
      [
        "प्रमीतिः",
        "passing away / dissolution"
      ]
    ]
  },
  {
    "dhatu": "मील",
    "lat": "मीलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"निमीलितनयनो ध्यायति योगी\" (श्रीमद्भागवते / काव्येषु) (माधवीयधातुवृत्तौ — \"मील निमेषणे भ्वादिः परस्मैपदी सेट् — मीलति; निपूर्वः निमीलति = संवृणोति, उत्पूर्वः उन्मीलति = विकसति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to close the eyes or fold petals shut (`मीलति` / `निमीलति` — Gaṇa 1P seṭ), and with उत् (`उन्मीलति`) to open wide or blossom forth — vividly used for both meditative stillness (`निमीलितनेत्रः`) and spiritual/poetic awakening (`उन्मीलनम्`).",
    "words": [
      [
        "निमीलनम् / निमीलितः",
        "closing the eyes in meditation / folded shut"
      ],
      [
        "उन्मीलनम् / उन्मीलितः",
        "opening wide / blossoming / awakening"
      ],
      [
        "समीलनम्",
        "completely closing"
      ]
    ]
  },
  {
    "dhatu": "मुचॢ",
    "lat": "मुञ्चति / मुञ्चते",
    "gana": 6,
    "pada": "U",
    "quote": "\"अन्तकाले च मामेव स्मरन्मुक्त्वा कलेवरम्।\" (श्रीमद्भगवद्गीता ८.५) तथा च कठोपनिषदि २.३.१४ — \"यदा सर्वे प्रमुच्यन्ते कामा येऽस्य हृदि श्रिताः। अथ मर्त्योऽमृतो भवति॥\" (पाणिनीयसूत्रे 'शे मुचादीनाम्' ७.१.५९ — मुचादिगणस्यादिधातुः; मुञ्चति, मुञ्चते; क्तप्रत्यये मुक्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Kaṭha Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "The eponymous lead root of the mucādi subgroup (Gaṇa 6U aniṭ: inserts nasal before śa by Pāṇini 7.1.59 → `मुञ्चति / मुञ्चते`, 'releases, lets go, liberates'; kta मुक्तः, ktvā मुक्त्वा). Anchors the ultimate goal of Indian spirituality: मोक्षः & मुक्तिः (liberation — Kaṭha 2.3.14 & Gītā 8.5).",
    "words": [
      [
        "मोक्षः / मुक्तिः",
        "final spiritual liberation from saṁsāra (4th Puruṣārtha)"
      ],
      [
        "मुक्तः / जीवन्मुक्तः",
        "liberated soul / liberated while living"
      ],
      [
        "विमोचनम् / मोचनम्",
        "setting free / deliverance / release"
      ],
      [
        "मुमुक्षुः",
        "earnest seeker of liberation (desiderative of मुचॢ — Gītā 4.15)"
      ],
      [
        "मुचादिः",
        "the Tudādi subgroup headed by मुचॢ that inserts a nasal (7.1.59)"
      ]
    ]
  },
  {
    "dhatu": "मुडि",
    "lat": "मुण्डति / मुण्डयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"मुण्डति खण्डयति क्षुरेण\" (माधवीयधातुवृत्तौ — \"मुडि खण्डने भ्वादिः; इदित्त्वान्नुमागमः — मुण्डति; मुण्डकोपनिषत् = सर्वक्लेशमुण्डिका उपनिषत्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Muṇḍaka Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), muḍ[i] forms मुण्डति / मुण्डयति ('shaves, shears off, cleanses'). Yields मुण्डनम् (the sacred childhood tonsure saṁskāra, Cūḍākaraṇa) and मुण्डकोपनिषत् (Muṇḍaka Upaniṣad — glossed by Śaṅkarācārya as that which shaves away all ignorance!).",
    "words": [
      [
        "मुण्डनम्",
        "ritual tonsure / shaving the head (saṁskāra or sannyāsa)"
      ],
      [
        "मुण्डकोपनिषत्",
        "Muṇḍaka Upaniṣad ('shaving away all ignorance' — source of सत्यमेव जयते)"
      ],
      [
        "मुण्डः / मुण्डितः",
        "shaved / tonsured ascetic / head"
      ]
    ]
  },
  {
    "dhatu": "मुद",
    "lat": "मोदते",
    "gana": 1,
    "pada": "A",
    "quote": "\"अथ मोदते सद्भिः सह\" (वाल्मीकिरामायणे / नीतिशास्त्रे) (माधवीयधातुवृत्तौ — \"मुद हर्षे भ्वादिः आत्मनेपदी सेट् — मोदते; मोदतेऽनेनेति मोदकः, अनुमोदते = सम्मन्यते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to rejoice, be glad, or delight wholeheartedly (मोदते — modate, Gaṇa 1A seṭ), this joyful root yields मुद् / मोदः (delight), प्रमोदः (intense joy), आमोदः (fragrance/cheer), अनुमोदनम् (warm approval), and मोदकः (Lord Gaṇeśa's favorite sweet — 'that which brings joy').",
    "words": [
      [
        "मुद् / मोदः / प्रमोदः",
        "joy / gladness / great delight"
      ],
      [
        "आमोदः",
        "cheerfulness / sweet fragrance"
      ],
      [
        "अनुमोदनम्",
        "approval / endorsement / rejoicing in another's virtue"
      ],
      [
        "मोदकः",
        "sacred sweet dumpling offered to Lord Gaṇeśa ('joy-giver')"
      ],
      [
        "मुदितः / मुदिता",
        "delighted / sympathetic joy (one of the 4 Brahma-vihāras, Yoga Sūtra 1.33)"
      ]
    ]
  },
  {
    "dhatu": "मुष",
    "lat": "मुष्णाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"मुष्णाति चित्तं भक्तस्य भगवान्\" (काव्येषु / माधवीयधातुवृत्तौ — \"मुष स्तेये क्र्यादिः परस्मैपदी सेट् — मुष्णाति, मुष्णीतः, मुष्णन्ति; क्तप्रत्यये मुषितः; मुष्णाति धान्यमिति मूषिकः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Classical Kāvya",
    "trans": "Belonging to Gaṇa 9P (`मुष्णाति` — muṣṇāti, 'steals, robs, eclipses, captivates the heart'), this root gives मोषणम् (stealing/captivating), मुषितः (robbed/enchanted), and मूषिकः (mouse — 'the little grain-stealer', sacred vāhana of Lord Gaṇeśa).",
    "words": [
      [
        "मोषणम् / परिमोषणम्",
        "stealing / plundering / captivating"
      ],
      [
        "मूषिकः / मूषकः",
        "mouse / rat (vāhana of Lord Gaṇeśa)"
      ],
      [
        "मुषितः",
        "robbed / deprived / captivated"
      ]
    ]
  },
  {
    "dhatu": "मुह",
    "lat": "मुह्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"नष्टो मोहः स्मृतिर्लब्धा त्वत्प्रसादान्मयाच्युत।\" (श्रीमद्भगवद्गीता १८.७३) तथा च गीतायाम् २.१३ — \"धीरस्तत्र न मुह्यति।\" (पाणिनीयसूत्रे 'रधादिभ्यश्च' ७.२.४५ वेट् + 'वा द्रुहमुह...' ८.२.३३ — क्तप्रत्यये मूढः / मुग्धः; दिवादिः — मुह्यति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A Radhādi Gaṇa 4P Veṭ root (`मुह्यति` — 'is bewildered, deluded, enchanted') with two famous kta-participles by Pāṇini 8.2.33: मूढः ('deluded/foolish') and मुग्धः ('innocently charmed/spellbound'). Frames the entire Bhagavad Gītā from 2.13 ('The wise one is not bewildered [na muhyati]') to Arjuna's final triumph in 18.73 (`नष्टो मोहः` — 'My delusion is destroyed!').",
    "words": [
      [
        "मोहः / सम्मोहः",
        "delusion / infatuation / bewilderment (Gītā 2.63, 18.73)"
      ],
      [
        "मूढः / विमूढः",
        "deluded / bewildered (Gītā 3.6, 7.15)"
      ],
      [
        "मुग्धः / विमुग्धः",
        "enchanted / innocent / spellbound (Pāṇini 8.2.33)"
      ],
      [
        "मोहनः / जगन्मोहनः",
        "Enchanter of the universe (beloved Name of Lord Kṛṣṇa)"
      ]
    ]
  },
  {
    "dhatu": "मुर्छा",
    "lat": "मूर्छति",
    "gana": 1,
    "pada": "P",
    "quote": "\"मूर्छति प्रसरति / संमूर्छितः\" (पाणिनीयसूत्रे 'हलि च' ८.२.७७ इति दीर्घे मूर्छति; क्तप्रत्यये 'मूर्छा मोहे' — मूर्तः / मूर्छितः; भ्वादिः परस्मैपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Bṛhadāraṇyaka Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "Lengthening उ to ऊ by Pāṇini 8.2.77 (`मूर्छति` — mūrchati, 'faints, thickens, coagulates into tangible form, intensifies in sound/music'), this root yields both मूर्छा (fainting / musical modulation `मूर्छना`) and the towering Upaniṣadic word मूर्तिः (tangible embodied form — Bṛhadāraṇyaka 2.3.1 `मूर्तं चैवामूर्तं च`).",
    "words": [
      [
        "मूर्तिः / मूर्तः / अमूर्तः",
        "embodied form / sacred deity image · tangible vs formless"
      ],
      [
        "मूर्छा / मूर्छितः",
        "fainting / swoon / unconscious"
      ],
      [
        "मूर्छना",
        "melodic scale-modulation in Indian classical music (Saṅgīta-śāstra)"
      ]
    ]
  },
  {
    "dhatu": "मूल",
    "lat": "मूलति / मूलयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"ऊर्ध्वमूलमधःशाखमश्वत्थं प्राहुरव्ययम्।\" (श्रीमद्भगवद्गीता १५.१) (माधवीयधातुवृत्तौ — \"मूल प्रतिष्ठायां भ्वादिः — मूलति; चुरादौ रोपणे मूलयति; उन्मूलयति = समूलमुद्धरति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to stand firmly rooted (`मूलति` 1P) or plant/uproot (`मूलयति` / `उन्मूलयति` 10P), this root yields मूलम् (root, origin, primary text — Bhagavad Gītā 15.1 `ऊर्ध्वमूलम्` 'whose roots are above'), उन्मूलनम् (total uprooting), and मूल्यम् (value/price).",
    "words": [
      [
        "मूलम्",
        "root / origin / foundation / original Sūtra text (Gītā 15.1)"
      ],
      [
        "उन्मूलनम्",
        "uprooting / complete eradication"
      ],
      [
        "मूल्यम् / अमूल्यः",
        "value / price vs priceless / invaluable"
      ],
      [
        "मौलिकः",
        "original / fundamental"
      ]
    ]
  },
  {
    "dhatu": "मृग",
    "lat": "मृगयते",
    "gana": 10,
    "pada": "A",
    "quote": "\"सत्यं मृगयते धीरः\" (माधवीयधातुवृत्तौ — \"मृग अन्वेषणे चुरादिः आत्मनेपदी कथादिः — मृगयते; अन्वेषणं गवेषणम्; मृगः = हरिणः वन्यपशुश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the kathādi subgroup of Gaṇa 10A (`मृगयते` — mṛgayate, 'tracks, searches earnestly, hunts'), this root yields मृगः (deer/forest animal — e.g. the golden deer in the Rāmāyaṇa), मृगया (royal hunt), मृगणा (earnest quest), and मृगतृष्णा (mirage — classic Vedānta metaphor for worldly illusion).",
    "words": [
      [
        "मृगः / मृगेन्द्रः",
        "deer / forest animal · lion ('king of forest beasts' — Gītā 10.30)"
      ],
      [
        "मृगया",
        "hunting / chase"
      ],
      [
        "मृगणा",
        "earnest search / inquiry"
      ],
      [
        "मृगतृष्णा / मृगमरीचिका",
        "desert mirage (Vedānta analogy for illusion)"
      ]
    ]
  },
  {
    "dhatu": "मृङ्",
    "lat": "म्रियते",
    "gana": 6,
    "pada": "A",
    "quote": "\"न जायते म्रियते वा कदाचिन्नायं भूत्वा भविता वा न भूयः।\" (श्रीमद्भगवद्गीता २.२०) तथा च बृहदारण्यकोपनिषदि १.३.२८ — \"मृत्योर्मा अमृतं गमय।\" (पाणिनीयसूत्रे 'म्रियतेर्लुङ्लिङोश्च' १.३.६१ + 'रिङ् शयग्लिङ्क्षु' ७.४.२८ — म्रियते, लृटि मरिष्यति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Bṛhadāraṇyaka Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "Undergoing रिङ्-substitution by Pāṇini 7.4.28 (`म्रियते` — mriyate, 'dies'; switches to Parasmaipada in Future `मरिष्यति` and Liṭ `ममार` by 1.3.61). Anchors Bhagavad Gītā 2.20 ('The soul is never born nor does it ever die [na mriyate]') and the Vedic prayer `मृत्योर्मा अमृतं गमय` ('Lead me from death [mṛtyoḥ] to immortality [amṛtam]').",
    "words": [
      [
        "मृत्युः / मरणम्",
        "death / passing away (Gītā 2.27, 10.34)"
      ],
      [
        "अमृतम्",
        "immortality / nectar of eternity (Bṛhadāraṇyaka 1.3.28)"
      ],
      [
        "मर्त्यः / अमर्त्यः",
        "mortal human being vs immortal Deva"
      ],
      [
        "मृतः / मृत्युञ्जयः",
        "deceased · Lord Śiva ('Conqueror of Death' — Mahāmṛtyuñjaya Mantra)"
      ]
    ]
  },
  {
    "dhatu": "मृजूष्",
    "lat": "मार्ष्टि",
    "gana": 2,
    "pada": "P",
    "quote": "\"मार्ष्टि कलुषम् / परिमार्जनम्\" (पाणिनीयसूत्रे 'मृजेर्वृद्धिः' ७.२.११४ — गुणे प्राप्ते वृद्धिः मार्ष्टि, मृष्टः, मार्जन्ति; ऊदित्त्वाद् वेट् — मार्जितुम् / मार्ष्टुम्; क्तप्रत्यये मृष्टः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Famous for Pāṇini 7.2.114 (`मृजेर्वृद्धिः`), which applies vṛddhi instead of guṇa (`मार्ष्टि` — mārṣṭi, 'wipes clean, polishes, purifies, refines'; kta मृष्टः). Yields मार्जनम् (cleansing/ritual sprinkling), परिमार्जनम् (refining/polishing), मिष्टान्नम्/मृष्टान्नम् (pure savory delicacy), and मार्जारः (cat — 'the ever-grooming animal').",
    "words": [
      [
        "मार्जनम् / परिमार्जनम्",
        "cleansing / purification / refining and polishing"
      ],
      [
        "मृष्टः / परिमृष्टः",
        "wiped clean / polished / pure & savory (मृष्टान्नम्)"
      ],
      [
        "अपामार्गः",
        "sacred purifying herb Achyranthes aspera"
      ],
      [
        "मार्जारः",
        "cat ('constantly grooming/cleaning itself')"
      ]
    ]
  },
  {
    "dhatu": "मृड",
    "lat": "मृडति",
    "gana": 6,
    "pada": "P",
    "quote": "\"मृडति सुखयति भक्तं मृडः\" (यजुर्वेदे शतरुद्रीये — \"मृडया नः\") (माधवीयधातुवृत्तौ — \"मृड सुखने तुदादिः परस्मैपदी सेट् — मृडति; मृडति सुखयतीति मृडः शिवः, तस्य पत्नी मृडानी\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Yajurveda (Śatarudrīya) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to be gracious, pardon, and bestow deep joy (`मृडति` — mṛḍati, Gaṇa 6P seṭ; Vedic `मृळति`), this tender root echoes throughout the Vedic Śatarudrīya hymns and gives the beloved Names मृडः (Lord Śiva — 'the Gracious Bestower of Happiness') and मृडानी (Goddess Pārvatī).",
    "words": [
      [
        "मृडः",
        "Lord Śiva ('the Gracious Giver of Joy')"
      ],
      [
        "मृडानी",
        "Goddess Pārvatī (consort of Mṛḍa)"
      ],
      [
        "मृडनम्",
        "being gracious / gladdening / pardoning"
      ]
    ]
  },
  {
    "dhatu": "मृद",
    "lat": "मृद्नाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"अमानित्वमदम्भित्वम्... मार्दवम्\" (श्रीमद्भगवद्गीता १६.२) (माधवीयधातुवृत्तौ — \"मृद क्षोदे क्र्यादिः परस्मैपदी सेट् — मृद्नाति; मृदुः = कोमलः, मर्दनम् = पीडनं संवाहनं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "In Gaṇa 9P (`मृद्नाति` — mṛdnāti, 'crushes, tramples, kneads, massages softly'), this root yields both fierce epic compounds (`अरिमर्दनः` 'crusher of foes', `महिषासुरमर्दिनी`) and gentle virtues: मृदुः (soft/tender), मार्दवम् (gentleness — Gītā 16.2), and मृदङ्गः (the sweet classical drum).",
    "words": [
      [
        "मर्दनम् / प्रमर्दनम्",
        "crushing / trampling / therapeutic Āyurvedic massage"
      ],
      [
        "मृदुः / मार्दवम्",
        "soft / gentle / tenderness (divine quality, Gītā 16.2)"
      ],
      [
        "मृदङ्गः",
        "classical double-headed South Indian / devotional drum"
      ],
      [
        "मृदा / मृत्तिका",
        "soft clay / fertile earth"
      ]
    ]
  },
  {
    "dhatu": "मृश",
    "lat": "मृशति",
    "gana": 6,
    "pada": "P",
    "quote": "\"विमृश्यैतदशेषेण यथेच्छसि तथा कुरु।\" (श्रीमद्भगवद्गीता १८.६३) (माधवीयधातुवृत्तौ — \"मृश आमर्शने तुदादिः परस्मैपदी अनिट् — मृशति; विमृशति = विचारयति; क्तप्रत्यये मृष्टः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 6P root meaning to touch gently, examine, or ponder deeply (`मृशति` — mṛśati). Immortalized in Bhagavad Gītā 18.63, where Lord Kṛṣṇa respects Arjuna's free will: 'Reflect upon this completely (vimṛśyaitad aśeṣeṇa), and then act as you wish!' Gives विमर्शः (critical reflection) and परामर्शः (counsel/consideration).",
    "words": [
      [
        "विमर्शः",
        "deep reflective inquiry / critical review (Gītā 18.63: विमृश्य)"
      ],
      [
        "परामर्शः",
        "counsel / consultation / logical subsumption in Nyāya"
      ],
      [
        "आमर्शः",
        "touching / deliberation"
      ],
      [
        "अविमृश्यकारी",
        "one who acts rashly without reflection"
      ]
    ]
  },
  {
    "dhatu": "मृष",
    "lat": "मृष्यति / मृष्यते",
    "gana": 4,
    "pada": "U",
    "quote": "\"अमर्षः\" (श्रीमद्भगवद्गीता १६.१८ संदर्भः / महाभारते) (माधवीयधातुवृत्तौ — \"मृष तितिक्षायां दिवादिः उभयपदी सेट् — मृष्यति, मृष्यते; तितिक्षा सहनम्; मृषा = मिथ्या\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "A seṭ Gaṇa 4U root meaning to endure patiently, forgive, or overlook (`मृष्यति / मृष्यते` — mṛṣyati / mṛṣyate). Yields मर्षणम् (forbearance), अमर्षः (impatience/indignation — a classic vyabhicāri-bhāva in Rasa theory), and the indeclinable मृषा (falsely, in vain).",
    "words": [
      [
        "मर्षणम्",
        "patient endurance / forgiveness"
      ],
      [
        "अमर्षः",
        "impatience / righteous indignation / intolerance"
      ],
      [
        "मृषा / मृषावादः",
        "falsely / in vain (Avyaya) · false speech"
      ]
    ]
  },
  {
    "dhatu": "टुमस्जो",
    "lat": "मज्जति",
    "gana": 6,
    "pada": "P",
    "quote": "\"आनन्दसागरे निमज्जति भक्तः\" (श्रीमद्भागवते) (पाणिनीयसूत्रे 'मस्जिनशोर्झलि' ७.१.६० + 'ओदितश्च' ८.२.४५ — तुदादिः अनिट् — मज्जति; लृटि मङ्क्ष्यति; क्तप्रत्यये मग्नः; ट्वितोऽथुच् मज्जथुः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 6P root marked with both टु ([ṭu]) and ओ ([o] → kta `मग्नः` by Pāṇini 8.2.45; future `मङ्क्ष्यति` by 7.1.60), meaning to dive, plunge, bathe, or be deeply absorbed (`मज्जति` — majjati). Gives मज्जनम् (sacred immersion), मग्नः / निमग्नः (deeply immersed in devotion or work), and मज्जा (bone-marrow).",
    "words": [
      [
        "मज्जनम् / निमज्जनम्",
        "plunging / sacred bath / deep immersion"
      ],
      [
        "मग्नः / निमग्नः",
        "immersed / deeply absorbed (e.g. ध्यानमग्नः — Pāṇini 8.2.45)"
      ],
      [
        "मज्जा",
        "bone-marrow (one of the 7 Āyurvedic dhātus)"
      ],
      [
        "उन्मज्जनम्",
        "emerging upward from water"
      ]
    ]
  },
  {
    "dhatu": "मेङ्",
    "lat": "मयते",
    "gana": 1,
    "pada": "A",
    "quote": "\"विनिमयते द्रव्यम्\" (पाणिनीयसूत्रे 'मयतेरित्' ७.४.५४ — मयते; लिटि मिम्ये; 'निमयः / विनिमयः' = परस्परपरिवर्तनम्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1A root meaning to barter, exchange, or reciprocate (`मयते` — mayate), yielding the exact classical Sanskrit word for trade/exchange: विनिमयः (barter, currency exchange, mutual reciprocity — famous in `द्रव्यविनिमये` defining डुक्रीञ्!).",
    "words": [
      [
        "विनिमयः / निमयः",
        "exchange / barter / mutual trade"
      ],
      [
        "मयः",
        "made of / abounding in (homophonous taddhita suffix -मयट्)"
      ]
    ]
  },
  {
    "dhatu": "मोक्ष",
    "lat": "मोक्षयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"अहं त्वा सर्वपापेभ्यो मोक्षयिष्यामि मा शुचः॥\" (श्रीमद्भगवद्गीता १८.६६) (माधवीयधातुवृत्तौ — \"मोक्ष असने/मोचने चुरादिः परस्मैपदी सेट् — मोक्षयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "A dedicated Gaṇa 10P root (`मोक्षयति` — mokṣayati, 'liberates, sets completely free, releases'; cognate with desiderative-flavored मुचॢ), spoken in Lord Kṛṣṇa's crowning Carama-śloka in Bhagavad Gītā 18.66: 'I shall liberate (mokṣayiṣyāmi) you from all sins; do not grieve!'",
    "words": [
      [
        "मोक्षः",
        "final liberation / eternal freedom (Gītā 18.66)"
      ],
      [
        "मोक्षणम् / विमोक्षणम्",
        "liberating / releasing / unfastening"
      ],
      [
        "मोक्षदः",
        "Bestower of Liberation (e.g. Mokṣadā Ekādaśī)"
      ]
    ]
  },
  {
    "dhatu": "म्ना",
    "lat": "मनति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तत्तु समन्वयात्\" / \"आम्नायस्य क्रियार्थत्वात्\" (मीमांसासूत्रम् १.२.१) (पाणिनीयसूत्रे 'पाघ्राध्मास्थाम्ना...' ७.३.७८ शिति मनादेशः — मनति; अभ्यासे आम्नाति; आम्नायः = वेदपरम्परा)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mīmāṁsā Sūtra · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 7.3.78, म्ना substitutes मन in the present system (`मनति` — 'studies by heart, repeats, hands down faithfully'), while returning to म्ना in आम्नातः ('handed down in sacred tradition'). Yields आम्नायः (the sacred Vedic corpus handed down orally) and समाम्नायः (the Māheśvara-sūtra alphabet-tradition).",
    "words": [
      [
        "आम्नायः",
        "sacred Vedic tradition handed down orally (Mīmāṁsā Sūtra 1.2.1)"
      ],
      [
        "समाम्नायः",
        "authoritative traditional enumeration (e.g. अक्षरसमाम्नायः)"
      ],
      [
        "आम्नातः",
        "handed down / declared in scripture"
      ]
    ]
  },
  {
    "dhatu": "म्लै",
    "lat": "म्लायति",
    "gana": 1,
    "pada": "P",
    "quote": "\"अम्लानपङ्कजमाला\" (श्रीमद्भागवते / काव्येषु) (माधवीयधातुवृत्तौ — \"म्लै हर्षक्षये भ्वादिः परस्मैपदी अनिट् — म्लायति; क्तप्रत्यये म्लानः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to wilt, fade, wither, or lose cheer (`म्लायति` — mlāyati; kta म्लानः), paired with ग्लै in Bhvādi; gives म्लानः (faded/withered) and अम्लानः (ever-fresh, unfading — like the celestial garlands of Vaikuṇṭha).",
    "words": [
      [
        "म्लानः / परिम्लानः",
        "withered / faded / downcast"
      ],
      [
        "अम्लानः",
        "unfading / ever-fresh (e.g. अम्लानपुष्पमाला)"
      ],
      [
        "म्लानिः",
        "fading / wilting / languor"
      ]
    ]
  },
  {
    "dhatu": "यज",
    "lat": "यजति / यजते",
    "gana": 1,
    "pada": "U",
    "quote": "\"सहयज्ञाः प्रजाः सृष्ट्वा पुरोवाच प्रजापतिः।\" (श्रीमद्भगवद्गीता ३.१०) तथा च गीतायाम् १८.६५ — \"मद्याजी मां नमस्कुरु।\" (पाणिनीयसूत्रे 'वचिस्वपियजादीनां किति' ६.१.१५ सम्प्रसारणे इष्टः, इज्या; भ्वादिः उभयपदी अनिट् — यजति, यजते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the twin ritual pillars of the Veda (Gaṇa 1U aniṭ: `यजति` 'officiates a sacrifice for another' vs `यजते` 'performs a sacrifice for oneself'; samprasāraṇa by Pāṇini 6.1.15 → kta `इष्टः`, noun `इज्या`). Powers Bhagavad Gītā 3.10–15 (`यज्ञः` — selfless sacred offering sustaining the cosmos) and 18.65 (`मद्याजी`).",
    "words": [
      [
        "यज्ञः",
        "sacred Vedic sacrifice / selfless offering (Gītā 3.10, 4.24–33)"
      ],
      [
        "यजमानः",
        "patron / householder performing a sacrifice"
      ],
      [
        "यागः / याजी",
        "sacrificial rite / devoted worshipper (Gītā 18.65: मद्याजी)"
      ],
      [
        "यजुः / यजुर्वेदः",
        "sacrificial prose mantra / the Yajurveda"
      ],
      [
        "इष्टः / इज्या",
        "worshipped / sacred offering (samprasāraṇa by 6.1.15)"
      ]
    ]
  },
  {
    "dhatu": "यती",
    "lat": "यतते",
    "gana": 1,
    "pada": "A",
    "quote": "\"यततो ह्यपि कौन्तेय पुरुषस्य विपश्चितः। इन्द्रियाणि प्रमाथीनि हरन्ति प्रसभं मनः॥\" (श्रीमद्भगवद्गीता २.६०) तथा च गीतायाम् ७.३ — \"मनुष्याणां सहस्रेषु कश्चिद्यतति सिद्धये।\" (माधवीयधातुवृत्तौ — \"यती प्रयत्ने भ्वादिः आत्मनेपदी सेट् — यतते; यतते इति यतिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to strive earnestly, exert spiritual effort, or discipline oneself (`यतते` — yatate, Gaṇa 1A seṭ). Resonates across the Bhagavad Gītā (2.60 `यततः`, 7.3 `यतति सिद्धये` — 'Among thousands of people, scarcely one strives for perfection!'), yielding यत्नः / प्रयत्नः (diligent effort) and यतिः (self-controlled sannyāsī).",
    "words": [
      [
        "यत्नः / प्रयत्नः",
        "earnest effort / perseverance / phonetic articulation effort in Pāṇini"
      ],
      [
        "यतिः",
        "self-controlled renunciant / sannyāsī (Gītā 4.28, 5.26) · metrical pause (caesura)"
      ],
      [
        "आयतनम्",
        "sacred sanctuary / abode / foundation"
      ],
      [
        "यतचित्तः / यतात्मा",
        "one of controlled mind and disciplined self (Gītā 6.10)"
      ]
    ]
  },
  {
    "dhatu": "यत्रि",
    "lat": "यन्त्रयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"भ्रामयन्सर्वभूतानि यन्त्रारूढानि मायया।\" (श्रीमद्भगवद्गीता १८.६१) (माधवीयधातुवृत्तौ — \"यत्रि सङ्कोचे चुरादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — यन्त्रयति; यन्त्र्यते नियम्यतेऽनेनेति यन्त्रम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), yatr[i] in Gaṇa 10P forms यन्त्रयति (yantrayati — restrains, regulates, harnesses, governs). Yields यन्त्रम् (machine, mechanical device, or sacred geometric diagram — Bhagavad Gītā 18.61 `यन्त्रारूढानि`) and नियन्त्रणम् (control/regulation).",
    "words": [
      [
        "यन्त्रम्",
        "machine / instrument / sacred geometric meditation diagram (Gītā 18.61)"
      ],
      [
        "नियन्त्रणम् / नियन्त्रकः",
        "control / regulation / controller"
      ],
      [
        "यन्त्रितः / नियन्त्रितः",
        "restrained / regulated / harnessed"
      ],
      [
        "यन्त्रणा",
        "restraint / torment / strict confinement"
      ]
    ]
  },
  {
    "dhatu": "यमु",
    "lat": "यच्छति",
    "gana": 1,
    "pada": "P",
    "quote": "\"या निशा सर्वभूतानां तस्यां जागर्ति संयमी।\" (श्रीमद्भगवद्गीता २.६९) तथा च योगसूत्रे २.२९ — \"यमनियमासनप्राणायाम...\" (पाणिनीयसूत्रे 'इषुगमियमां छः' ७.३.७७ — यच्छति; क्तप्रत्यये यतः ६.४.३७)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Yoga Sūtra · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 7.3.77 (`इषुगमियमां छः`), यमु replaces म् with च्छ् in the present system (`यच्छति` — 'restrains, checks, controls, holds up'; kta यतः by 6.4.37). Forms the entire foundation of Patañjali's Aṣṭāṅga Yoga: यमः (ethical restraint), नियमः (observance), प्राणायामः (breath regulation), संयमः (integrated mastery), and उद्यमः (enterprise).",
    "words": [
      [
        "यमः / नियमः",
        "ethical restraint (1st limb) & personal observance (2nd limb) of Yoga · Lord Yama"
      ],
      [
        "संयमः / संयमी",
        "self-mastery / integrated Yoga (Dhāraṇā-Dhyāna-Samādhi) · self-controlled sage (Gītā 2.69)"
      ],
      [
        "प्राणायामः",
        "vital breath regulation (4th limb of Aṣṭāṅga Yoga)"
      ],
      [
        "उद्यमः / व्यायामः",
        "diligent enterprise / effort · physical exercise"
      ],
      [
        "नियतः / संयतात्मा",
        "regulated / disciplined (Gītā 3.8: नियतं कुरु कर्म त्वम्)"
      ]
    ]
  },
  {
    "dhatu": "यमु",
    "lat": "यमयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"यमयति परिवेषणे नियमने च\" (माधवीयधातुवृत्तौ — \"यमु परिवेषणे चुरादिः कथादिः / घटादिः मित् — यमयति; नियमनम् = संयमनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "The Gaṇa 10P entry of यमु (`यमयति` — yamayati, short vowel as a mit root: 'serves food attentively, checks, regulates'), yielding नियमनम् (systematic regulation) and यमना (curbing/guiding).",
    "words": [
      [
        "नियमनम् / संयमनम्",
        "regulating / restraining / governing"
      ],
      [
        "यमिका / यमितः",
        "restrained / checked / regulated"
      ]
    ]
  },
  {
    "dhatu": "यसु",
    "lat": "यस्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"अनायासेन मरणं विना दैन्येन जीवनम्।\" (प्रसिद्धा प्रार्थना) (माधवीयधातुवृत्तौ — \"यसु प्रयत्ने दिवादिः परस्मैपदी सेट् — यस्यति; प्रयासः = महान् यत्नः, आयासः = श्रमः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Classical Subhāṣita",
    "trans": "Meaning to exert oneself, strive, or labor (`यस्यति` — yasyati, Gaṇa 4P seṭ), this root creates the high-frequency trio प्रयासः (earnest endeavor), आयासः (exertion/fatigue), and अनायासः (effortless ease — famously prayed for in `अनायासेन मरणम्` 'an effortless departure').",
    "words": [
      [
        "प्रयासः",
        "earnest attempt / endeavor / striving"
      ],
      [
        "आयासः",
        "exertion / toil / fatigue"
      ],
      [
        "अनायासः / अनायासेन",
        "effortlessness / effortlessly / with ease"
      ],
      [
        "सन्न्यासः",
        "(note: सन्न्यास is from अस्, distinct from आयास from यसु)"
      ]
    ]
  },
  {
    "dhatu": "या",
    "lat": "याति",
    "gana": 2,
    "pada": "P",
    "quote": "\"मद्भक्ता यान्ति मामपि।\" (श्रीमद्भगवद्गीता ७.२३) तथा च गीतायाम् ८.५ — \"स मद्भावं याति नास्त्यत्र संशयः॥\" (माधवीयधातुवृत्तौ — \"या प्रापणे अदादिः परस्मैपदी अनिट् — याति, यातः, यान्ति; क्तप्रत्यये यातः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 2P root meaning to go, journey, attain, or reach a state (`याति` — yāti; kta यातः). Echoes throughout the Bhagavad Gītā (7.23 `मद्भक्ता यान्ति मामपि` — 'My devotees attain Me alone', 8.5, 8.13 `याति परमां गतिम्`) and gives यात्रा (pilgrimage/journey), यानम् (vehicle), and प्रयाणम् (departure at death, Gītā 7.30).",
    "words": [
      [
        "यात्रा / यात्री",
        "pilgrimage / journey / life-voyage · traveler or pilgrim"
      ],
      [
        "यानम्",
        "vehicle / chariot / ship / spiritual path (e.g. देवयानम्, पितृयानम्)"
      ],
      [
        "प्रयाणम्",
        "setting forth / final departure from the body (Gītā 7.30: प्रयाणकाले)"
      ],
      [
        "आयातम् / निर्यातम्",
        "arrived / import · departed / export"
      ],
      [
        "यातयामम्",
        "stale / having lost its freshness (Gītā 17.10)"
      ]
    ]
  },
  {
    "dhatu": "टुयाचृ",
    "lat": "याचति / याचते",
    "gana": 1,
    "pada": "U",
    "quote": "\"बलिं याचते वसुधाम्\" (पाणिनीयसूत्रे 'अकथितं च' १.४.५१ — द्विकर्मकधातुः) तथा च महाभारते — \"याच्ञा मोघा वरमधिगुणे नाधमे लब्धकामा\" (मेघदूतम् ६) (माधवीयधातुवृत्तौ — \"टुयाचृ याच्ञायां भ्वादिः उभयपदी सेट् — याचति, याचते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Kālidāsa Meghadūta · Mādhavīya Dhātuvṛtti",
    "trans": "The second of Pāṇini's 16 ditransitive (dvikarmaka) verbs (1.4.51 `बलिं याचते वसुधाम्` — 'Vāmana asks Bali for the earth', governing two Accusatives!). Kālidāsa writes in Meghadūta 6: 'Even an unfulfilled request (yācñā) to a noble soul is better than a granted wish from a mean one.'",
    "words": [
      [
        "याचना / याच्ञा",
        "request / petition / humble entreaty (Meghadūta 6)"
      ],
      [
        "याचकः",
        "petitioner / supplicant / beggar"
      ],
      [
        "अयाचितम्",
        "unsolicited / received without asking (Gītā 4.22 ideal: यदृच्छालाभसन्तुष्टः)"
      ],
      [
        "याचितः",
        "requested / besought"
      ]
    ]
  },
  {
    "dhatu": "यु",
    "lat": "यौति",
    "gana": 2,
    "pada": "P",
    "quote": "\"यौति मिश्रयति अमिश्रयति वा\" (पाणिनीयसूत्रे 'उतो वृद्धिर्लुकि हलि' ७.३.८९ — यौति, युतः, युवन्ति; अदादिः परस्मैपदी सेट्; क्तप्रत्यये युतः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 2P seṭ root taking vṛddhi in strong active forms (`यौति` — yauti, 'unites, mingles, joins, or keeps separate/wards off'). Gives युतः / संयुतः (endowed with / joined with — Bhāgavatam 1.1.3 `अमृतद्रवसंयुतम्`), आयुतम् / अयुतम् (ten thousand), and युतम् (pair/combined).",
    "words": [
      [
        "युतः / संयुतः",
        "joined / endowed with (Bhāgavatam 1.1.3: अमृतद्रवसंयुतम्)"
      ],
      [
        "अयुतम्",
        "ten thousand (10,000 — Vedic/classical numeral)"
      ],
      [
        "यवनम् / यावः",
        "mingling / joining / barley-gruel"
      ]
    ]
  },
  {
    "dhatu": "यु",
    "lat": "युनाति / युनीते",
    "gana": 9,
    "pada": "U",
    "quote": "\"युनाति युनीते वा बध्नाति\" (माधवीयधातुवृत्तौ — \"यु बन्धने क्र्यादिः उभयपदी सेट् — युनाति, युनीते; यूपः = यज्ञस्तम्भः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Vedic Ritual",
    "trans": "The Gaṇa 9U (Kryādi) entry of यु (`युनाति / युनीते` — yunāti / yunīte, 'binds, fastens, tethers'), traditionally linked to यूपः (the sacred wooden sacrificial post in Vedic Śrauta rituals).",
    "words": [
      [
        "यूपः",
        "sacred Vedic sacrificial post"
      ],
      [
        "युतः",
        "fastened / tethered"
      ]
    ]
  },
  {
    "dhatu": "युज",
    "lat": "युज्यते",
    "gana": 4,
    "pada": "A",
    "quote": "\"योगः कर्मसु कौशलम्।\" (श्रीमद्भगवद्गीता २.५०) तथा च योगसूत्रे १.२ — \"योगश्चित्तवृत्तिनिरोधः।\" (माधवीयधातुवृत्तौ — \"युज समाधौ दिवादिः आत्मनेपदी अनिट् — युज्यते; क्तप्रत्यये युक्तः = समाहितः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Yoga Sūtra · Mādhavīya Dhātuvṛtti",
    "trans": "The specific Gaṇa 4A root (`युज समाधौ` — `युज्यते`, 'is absorbed in meditative stillness / samādhi') distinguished by Vyāsa's Yoga-bhāṣya from Gaṇa 7U `युजिर् योगे` ('yokes/joins')! Defines योगः as deep spiritual equanimity and absorption (Yoga Sūtra 1.2 & Gītā 2.48 `समत्वं योग उच्यते`).",
    "words": [
      [
        "योगः",
        "meditative absorption / spiritual equanimity (Yoga Sūtra 1.2, Gītā 2.48)"
      ],
      [
        "योगी (योगिन्)",
        "master of Yoga / contemplative sage (Gītā Ch. 6)"
      ],
      [
        "युक्तः / अभियुक्तः",
        "harmonized in Yoga / steadily devoted (Gītā 6.8, 9.22)"
      ],
      [
        "योगक्षेमम्",
        "attainment of what is lacking and preservation of what is attained (Gītā 9.22)"
      ]
    ]
  },
  {
    "dhatu": "युजिर्",
    "lat": "युनक्ति / युङ्क्ते",
    "gana": 7,
    "pada": "U",
    "quote": "\"योगस्थः कुरु कर्माणि\" (श्रीमद्भगवद्गीता २.४८) तथा च गीतायाम् ६.१० — \"योगी युञ्जीत सततमात्मानं रहसि स्थितः।\" (माधवीयधातुवृत्तौ — \"युजिर् योगे रुधादिः उभयपदी अनिट् — युनक्ति, युङ्क्ते; क्तप्रत्यये युक्तः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 7U (Rudhādi) root inserting śnam (`युनक्ति / युङ्क्ते` — 'yokes, unites, harnesses, applies, employs'; kta युक्तः). Shines in Bhagavad Gītā 6.10 ('Let the yogī constantly unite [yuñjīta] his mind in solitude') and yields संयोगः (conjunction), वियोगः (separation), युक्तिः (reason/skillful means), युगम् (cosmic age), and प्रयोगः (application).",
    "words": [
      [
        "संयोगः / वियोगः",
        "union / conjunction vs separation (Gītā 6.23: दुःखसंयोगवियोगम्)"
      ],
      [
        "युक्तिः",
        "logical reasoning / skillful device / appropriateness"
      ],
      [
        "प्रयोगः / उपयोगः",
        "application / linguistic usage / experiment · utility"
      ],
      [
        "युगम् / युगलम्",
        "cosmic age (Satya, Tretā, Dvāpara, Kali) · sacred pair (Yugala-kiśora)"
      ],
      [
        "नियुक्तः / प्रयुक्तः",
        "appointed / impelled (Gītā 3.36)"
      ]
    ]
  },
  {
    "dhatu": "युध",
    "lat": "युध्यते",
    "gana": 4,
    "pada": "A",
    "quote": "\"तस्मात्सर्वेषु कालेषु मामनुस्मर युध्य च।\" (श्रीमद्भगवद्गीता ८.७) तथा च गीतायाम् २.१८ — \"तस्माद्युध्यस्व भारत।\" (माधवीयधातुवृत्तौ — \"युध सम्प्रहारे दिवादिः आत्मनेपदी अनिट् — युध्यते; क्तप्रत्यये युद्धः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 4A root meaning to fight, battle, or struggle heroically (`युध्यते` — yudhyate; kta युद्धः). Echoes throughout the Bhagavad Gītā (2.18 `तस्माद्युध्यस्व भारत`, 8.7 'Remember Me at all times and fight [yudhya ca]!') and gives युद्धम् (war/battle), योद्धा (warrior), युधिष्ठिरः ('steadfast in battle'), and अयोध्या ('the unconquerable holy city of Śrī Rāma').",
    "words": [
      [
        "युद्धम्",
        "battle / war / dharma-yuddha (Gītā 2.31)"
      ],
      [
        "योद्धा (योद्धृ)",
        "warrior / valiant fighter (tṛc)"
      ],
      [
        "अयोध्या",
        "Śrī Rāma's sacred capital ('invincible, cannot be conquered in war')"
      ],
      [
        "युधिष्ठिरः",
        "Eldest Pāṇḍava Dharmarāja ('steady even in the midst of battle')"
      ],
      [
        "आयुधम्",
        "weapon / divine emblem-weapon"
      ]
    ]
  },
  {
    "dhatu": "युष",
    "lat": "योषति",
    "gana": 1,
    "pada": "P",
    "quote": "\"योषति हिनस्ति सेवते वा\" (माधवीयधातुवृत्तौ — \"युष हिंसायां भ्वादिः परस्मैपदी सेट् — योषति; यूषः = मुद्गादिरसः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Āyurveda · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 1P seṭ root (`योषति` — yoṣati, 'injures, or serves'), associated in Āyurvedic dietetics with यूषः (yūṣaḥ — nourishing spiced lentil/mung-bean broth prescribed for vitality and recovery) and योषित् / योषा (woman).",
    "words": [
      [
        "यूषः",
        "nourishing lentil/mung-bean soup in Āyurveda (e.g. मुद्गयूषः)"
      ],
      [
        "योषा / योषित्",
        "woman / maiden"
      ]
    ]
  },
  {
    "dhatu": "येषृ",
    "lat": "येषते",
    "gana": 1,
    "pada": "A",
    "quote": "\"येषते प्रयते\" (माधवीयधातुवृत्तौ — \"येषृ प्रयत्ने भ्वादिः आत्मनेपदी सेट् — येषते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 1A seṭ root meaning to strive, attempt, or exert oneself (`येषते` — yeṣate), recorded in Pāṇini's Bhvādi-gaṇa alongside जेषृ and एषृ.",
    "words": [
      [
        "येषणम्",
        "striving / endeavoring"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "मन्त्र": "मत्रि",
    "मद": "मदी",
    "मन्द": "मदि",
    "मिञ्": "डुमिञ्",
    "मिद": "ञिमिदा",
    "मी": "मीञ्",
    "मुच": "मुचॢ",
    "मुण्ड": "मुडि",
    "मूर्छा": "मुर्छा",
    "मृ": "मृङ्",
    "मृज": "मृजूष्",
    "मस्ज": "टुमस्जो",
    "मे": "मेङ्",
    "यत": "यती",
    "यन्त्र": "यत्रि",
    "यम": "यमु",
    "यस": "यसु",
    "याच": "टुयाचृ",
    "याचृ": "टुयाचृ",
    "येष": "येषृ",
}

NO_PREFIX_STRIP = {"डुल", "टुबि"}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_20_ma_ya.py")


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
    (bdir / "batch_20_ma_ya.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v20";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 20 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 20: enrich ma -> yesr (53 core Dhatus with Dhatuvrtti, Sastra quotes & 197 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
