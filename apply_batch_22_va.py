#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 22 Alphabetical Enrichment (व → व्री · Completing व)
======================================================================
Enriches 44 core Pāṇinian dhātus covering the entire व section
(वच → व्री, including वद, वदि, वन 1P & वनु 8A, डुवप, टुवम, वश, वस 1P & 2A,
वह, वा, विजिर् 3U & ओविजी 6A, विद 2P/4A/6U/7A, विश, विषॢ, वृञ् 5U & वृङ् 9A,
वृजी, वृतु, वृधु, वृषु, वेञ्, टुवेपृ, व्यथ, व्यध, व्येञ्, व्रज, ओव्रश्चू, व्री)
with Mādhavīya Dhātuvṛtti, Pāṇini Aṣṭādhyāyī, Bhagavad Gītā, Śrīmad Bhāgavatam,
Vālmīki Rāmāyaṇa, Mahābhārata, Upaniṣads, Viṣṇu Purāṇa, Caraka & Suśruta Saṁhitā,
and Ṛgveda citations plus 149 intricate derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Homonym-safe & vowel-length-safe matching with used-ID collision guard
  (keeps वस 1P != वस 2A, विद 2P != विद 4A != विदॢ 6U != विद 7A,
  विजिर् 3U != ओविजी 6A, वृञ् 5U != वृङ् 9A, वन 1P != वनु 8A).
- Archives batch to batches/batch_22_va.json.
- Bumps sw.js cache to sastrasvam-v22.

Usage (inside C:\sastrasvam):
  py .\apply_batch_22_va.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "वच",
    "lat": "वक्ति",
    "gana": 2,
    "pada": "P",
    "quote": "\"तस्मात्सत्यं वदेत् / उवाच\" (श्रीमद्भगवद्गीता २.२ — \"श्रीभगवानुवाच\") (पाणिनीयसूत्रे 'ब्रुवो वचिः' २.४.५३ + 'वचिस्वपियजादीनां किति' ६.१.१५ सम्प्रसारणे उक्तः, उक्त्वा; अदादिः परस्मैपदी अनिट् — वक्ति, वक्तः, ब्रुवन्ति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 2P root (`वक्ति` — vakti, 'speaks, declares, recites'; Liṭ `उवाच`, kta `उक्तः` via samprasāraṇa by Pāṇini 6.1.15; also supplies all ārdhadhātuka forms of ब्रूञ् by 2.4.53). Opens every discourse of Lord Kṛṣṇa in the Bhagavad Gītā (`श्रीभगवानुवाच`) and gives वाक् (sacred speech), वाक्यम् (sentence), वचनम् (word/number), and वक्ता (speaker).",
    "words": [
      [
        "वाक् (वाच्)",
        "sacred speech / Goddess Sarasvatī / voice (Gītā 10.34)"
      ],
      [
        "वाक्यम् / महावाक्यम्",
        "sentence / supreme Upaniṣadic declaration (e.g. तत्त्वमसि)"
      ],
      [
        "वचनम्",
        "utterance / promise / grammatical number (ekavacana, bahuvacana)"
      ],
      [
        "वक्ता / प्रवक्ता",
        "eloquent speaker / expositor (tṛc)"
      ],
      [
        "उक्तम् / सूक्तिः",
        "spoken / well-spoken aphorism (सु + उक्तिः)"
      ]
    ]
  },
  {
    "dhatu": "वञ्चु",
    "lat": "वञ्चति / वञ्चयते",
    "gana": 1,
    "pada": "P",
    "quote": "\"न वञ्चयेत् कञ्चित्\" (नीतिशास्त्रे / महाभारते) (माधवीयधातुवृत्तौ — \"वञ्चु गतौ भ्वादिः वञ्चति; प्रलम्भने चुरादिः आत्मनेपदी — वञ्चयते; प्रलम्भनं कपटेन वञ्चनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "In Gaṇa 1P (`वञ्चति` — 'moves crookedly/wanders') and especially Gaṇa 10A (`वञ्चयते` — 'deceives, cheats, deprives'), this root yields वञ्चना (deception/fraud), वञ्चकः (cheater/jackal), and वञ्चितः (cheated or deprived of something precious).",
    "words": [
      [
        "वञ्चना",
        "deception / fraud / trickery"
      ],
      [
        "वञ्चकः",
        "deceiver / cheat / cunning jackal"
      ],
      [
        "वञ्चितः / प्रवञ्चितः",
        "deceived / deprived of"
      ]
    ]
  },
  {
    "dhatu": "वद",
    "lat": "वदति",
    "gana": 1,
    "pada": "P",
    "quote": "\"सत्यं वद। धर्मं चर।\" (तैत्तिरीयोपनिषत् १.११.१) तथा च श्रीमद्भगवद्गीतायाम् २.११ — \"प्रज्ञावादांश्च भाषसे।\" (पाणिनीयसूत्रे 'वचिस्वपियजादीनां किति' ६.१.१५ सम्प्रसारणे उदितः; भ्वादिः परस्मैपदी सेट् — वदति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Taittirīya Upaniṣad · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "The universal Sanskrit verb for speaking truthfully or conversing (`वदति` — vadati, Gaṇa 1P seṭ; kta `उदितः` via samprasāraṇa 6.1.15). Anchors the timeless convocation command of Taittirīya Upaniṣad 1.11.1 (`सत्यं वद` — 'Speak the truth!') and yields वादः (philosophical dialogue), संवादः (sacred conversation — Gītā 18.70), विवादः (dispute), and अनुवादः (translation/restatement).",
    "words": [
      [
        "वादः / संवादः",
        "truth-seeking debate (Nyāya Sūtra 1.2.1) · sacred dialogue (Gītā 18.70)"
      ],
      [
        "विवादः / अपवादः",
        "dispute / quarrel · exception to a grammatical rule / censure"
      ],
      [
        "अनुवादः",
        "translation / restatement / explanatory repetition"
      ],
      [
        "वदनम्",
        "face / mouth / speaking (Gītā 11.30)"
      ],
      [
        "वाद्यम्",
        "musical instrument ('that which is made to sound')"
      ]
    ]
  },
  {
    "dhatu": "वदि",
    "lat": "वन्दते",
    "gana": 1,
    "pada": "A",
    "quote": "\"वन्दे गुरुणां चरणारविन्दे\" / \"वन्दे मातरम्\" (माधवीयधातुवृत्तौ — \"वदि अभिवादनस्तुत्योः भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — वन्दते; वन्दनीयः = पूज्यः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Bhakti & Stotra Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), vad[i] forms `वन्दते` (vandate — salutes reverently, bows in adoration, praises). Opens countless Sanskrit stotras (`वन्दे` — 'I bow in reverence!') and yields वन्दनम् (adoration), अभिवादनम् (respectful greeting), and वन्दनीयः (venerable).",
    "words": [
      [
        "वन्दनम् / वन्दना",
        "reverent salutation / devotional prayer (one of 9 bhakti limbs)"
      ],
      [
        "अभिवादनम्",
        "respectful greeting to elders and teachers"
      ],
      [
        "वन्द्यः / वन्दनीयः",
        "adorable / venerable / worthy of salutation"
      ],
      [
        "वन्दे",
        "I bow in reverence (1st sg. Ātmanepada, e.g. वन्दे मातरम्)"
      ]
    ]
  },
  {
    "dhatu": "वन",
    "lat": "वनति",
    "gana": 1,
    "pada": "P",
    "quote": "\"वनति शब्दायते सेवते वा\" (माधवीयधातुवृत्तौ — \"वन शब्दे भ्वादिः परस्मैपदी सेट् — वनति; वनम् = अरण्यं जलञ्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 1P seṭ root (`वनति` — vanati, 'sounds, honors, wins, or loves'), distinct from Gaṇa 8A वनु (`वनुते` — 'begs/requests'); traditionally linked to वनम् (sacred forest/grove — e.g. वृन्दावनम्, तपोवनम्, वनवासः) and वनमाली (Lord Kṛṣṇa wearing a forest-flower garland).",
    "words": [
      [
        "वनम् / उपवनम्",
        "forest / sacred grove / garden (e.g. वृन्दावनम्)"
      ],
      [
        "वनवासः / वानप्रस्थः",
        "forest dwelling / 3rd stage of life (āśrama)"
      ],
      [
        "वनमाली",
        "Lord Kṛṣṇa adorned with a garland of forest flowers"
      ]
    ]
  },
  {
    "dhatu": "वनु",
    "lat": "वनुते",
    "gana": 8,
    "pada": "A",
    "quote": "\"वनुते याचते / संवननम्\" (माधवीयधातुवृत्तौ — \"वनु याचने तनादिः आत्मनेपदी सेट् — वनुते; वनिता = प्रिया स्त्री\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 8 (Tanādi, Ātmanepada: `वनुते` — vanute, 'requests, desires, honors, wins affection'), this root yields वनिता (beloved woman/wife) and संवननम् (winning hearts / harmony).",
    "words": [
      [
        "वनिता",
        "beloved woman / wife"
      ],
      [
        "संवननम्",
        "winning affection / harmony"
      ]
    ]
  },
  {
    "dhatu": "डुवप",
    "lat": "वपति / वपते",
    "gana": 1,
    "pada": "U",
    "quote": "\"क्षेत्रे बीजं वपति कृषकः\" (पाणिनीयसूत्रे 'वचिस्वपियजादीनां किति' ६.१.१५ सम्प्रसारणे उप्तः; भ्वादिः उभयपदी अनिट् — वपति, वपते; वपनम् = बीजारोपणं केशमुण्डनं च)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1U root (`वपति / वपते` — 'sows seeds, scatters, shaves/shears'; kta `उप्तः` via samprasāraṇa 6.1.15). Yields वपनम् (sowing seeds / ritual shaving), वापः (sowing), वापी (step-well/reservoir), and उप्तः (sown).",
    "words": [
      [
        "वपनम् / बीजवपनम्",
        "sowing seeds / ritual tonsure"
      ],
      [
        "उप्तः / उप्तिः",
        "sown / planted (samprasāraṇa by 6.1.15)"
      ],
      [
        "वापी",
        "step-well / lotus-pond / tank"
      ]
    ]
  },
  {
    "dhatu": "टुवम",
    "lat": "वमति",
    "gana": 1,
    "pada": "P",
    "quote": "\"वमति उद्गिरति\" (चरकसंहितायां कल्पस्थाने — \"वमनम्\") (पाणिनीयसूत्रे 'एदित्त्वाद्' / 'ट्वितोऽथुच्' — वमथुः; भ्वादिः परस्मैपदी सेट् — वमति; क्तप्रत्यये वान्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Caraka Saṁhitā · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 1P seṭ root marked with initial टु ([ṭu] → `वमथुः`), meaning to emit, eject, or vomit (`वमति` — vamati; kta `वान्तः`). Central to Āyurvedic Pañcakarma as वमनम् (therapeutic emesis for Kapha detox).",
    "words": [
      [
        "वमनम्",
        "therapeutic emesis (one of the 5 Pañcakarma cleanses in Āyurveda)"
      ],
      [
        "वान्तः / वमथुः",
        "vomited / emitted ([ṭu] → -अथु)"
      ],
      [
        "उद्वमनम्",
        "spouting forth / ejecting"
      ]
    ]
  },
  {
    "dhatu": "वर्ण",
    "lat": "वर्णयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"चातुर्वर्ण्यं मया सृष्टं गुणकर्मविभागशः।\" (श्रीमद्भगवद्गीता ४.१३) (माधवीयधातुवृत्तौ — \"वर्ण वर्णक्रियाविस्तारगुणवचनेषु चुरादिः — वर्णयति; वर्णः = अक्षरं रङ्गः स्तुतिश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10P (`वर्णयति` — varṇayati, 'describes vividly, paints, praises, illuminates'), this root yields वर्णनम् (vivid poetic description), वर्णः (phoneme/letter of the alphabet, color/hue, and social vocation in Gītā 4.13), वर्णमाला (Sanskrit alphabet), and सुवर्णम् (radiant gold).",
    "words": [
      [
        "वर्णनम् / वर्णना",
        "vivid description / narration"
      ],
      [
        "वर्णः / वर्णमाला",
        "color / letter-phoneme / vocation (Gītā 4.13) · alphabet"
      ],
      [
        "सुवर्णम्",
        "gold ('of beautiful luster')"
      ],
      [
        "अनिर्वचनीयः / अवर्णनीयः",
        "indescribable / beyond words"
      ]
    ]
  },
  {
    "dhatu": "वल",
    "lat": "वलते",
    "gana": 1,
    "pada": "A",
    "quote": "\"वलते संवरणे सञ्चलने च\" (माधवीयधातुवृत्तौ — \"वल संवरणे सञ्चलने च भ्वादिः आत्मनेपदी सेट् — वलते; वलयम् = कङ्कणम्, वल्ली = लता, वल्कः = वृक्षत्वक्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to turn round, wind, enclose, or move gracefully (`वलते` — valate, Gaṇa 1A seṭ), this root yields वलयम् (bracelet/ring/circle), वली / वलिः (graceful fold/ripple), संवलितः (blended/intertwined), and वल्कम् / वल्कलम् (bark-garment worn by forest sages).",
    "words": [
      [
        "वलयम्",
        "bracelet / bangle / ring / circular enclosure"
      ],
      [
        "संवलितः",
        "blended / intertwined / accompanied by"
      ],
      [
        "वल्कलम्",
        "ascetic bark-garment (worn by Śrī Rāma & Sītā in exile)"
      ],
      [
        "आवलिः / दीपावली",
        "row / continuous line (e.g. दीपावली 'row of lamps')"
      ]
    ]
  },
  {
    "dhatu": "वल्ग",
    "lat": "वल्गति",
    "gana": 1,
    "pada": "P",
    "quote": "\"वल्गति तुरगः / वल्गु वचनम्\" (वाल्मीकिरामायणे महाभारते च) (माधवीयधातुवृत्तौ — \"वल्ग गतौ भ्वादिः परस्मैपदी सेट् — वल्गति; वल्गनम् = प्लुतगतिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to bound, prance, gallop gracefully, or leap with joy (`वल्गति` — valgati, Gaṇa 1P seṭ), vivid in epic descriptions of royal steeds and dancing warriors; linked with वल्गु (lovely, charming, sweet-sounding).",
    "words": [
      [
        "वल्गनम् / वल्गितम्",
        "galloping / prancing / bounding joyfully"
      ],
      [
        "वल्गु",
        "lovely / charming / sweet (e.g. वल्गुवाक्)"
      ]
    ]
  },
  {
    "dhatu": "वश",
    "lat": "वष्टि",
    "gana": 2,
    "pada": "P",
    "quote": "\"तानि सर्वाणि संयम्य युक्त आसीत मत्परः। वशे हि यस्येन्द्रियाणि तस्य प्रज्ञा प्रतिष्ठिता॥\" (श्रीमद्भगवद्गीता २.६१) (पाणिनीयसूत्रे 'ग्रहिज्यावयिव्यधिवष्टि...' ६.१.१६ सम्प्रसारणे उश्मः, उशन्ति; अदादिः अनिट् — वष्टि)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 2P root undergoing samprasāraṇa in weak forms by Pāṇini 6.1.16 (`वष्टि`, dual `उष्टः`, pl. `उशन्ति` — 'wills, desires, commands, controls'). Anchors Bhagavad Gītā 2.61 ('One whose senses are under complete mastery [vaśe] has steady wisdom') and gives वशः (control), वश्यः (subdued/obedient), and वशिष्ठः (Sage Vasiṣṭha — 'supreme master of the senses').",
    "words": [
      [
        "वशः / वश्यः",
        "mastery / self-control / obedient (Gītā 2.61, 6.36: वश्यात्मना)"
      ],
      [
        "वशीकरणम्",
        "bringing under mastery / subduing"
      ],
      [
        "अवशः",
        "helpless / driven against one's will (Gītā 3.5, 9.8)"
      ],
      [
        "वसिष्ठः / वशिष्ठः",
        "Great Ṛṣi Vasiṣṭha (preceptor of the Raghu dynasty)"
      ]
    ]
  },
  {
    "dhatu": "वस",
    "lat": "वसति",
    "gana": 1,
    "pada": "P",
    "quote": "\"वासं करोति / निवसति\" (श्रीमद्भगवद्गीता १२.८ — \"निवसिष्यसि मय्येव अत ऊर्ध्वं न संशयः॥\") (पाणिनीयसूत्रे 'वचिस्वपियजादीनां किति' ६.१.१५ सम्प्रसारणे उषितः; भ्वादिः परस्मैपदी अनिट् — वसति; लृटि वत्स्यति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1P root meaning to dwell, reside, or abide (`वसति` — vasati; kta `उषितः` via samprasāraṇa 6.1.15; future `वत्स्यति` / `निवसिष्यति`). Immortalized in Lord Kṛṣṇa's promise in Bhagavad Gītā 12.8: 'Thereafter you shall dwell (nivasiṣyasi) in Me alone—of this there is no doubt!' Note also Pāṇini 1.4.48 (`उपान्वाध्याङ्वसः` — governing Accusative with उप/अनु/अधि/आङ्).",
    "words": [
      [
        "वासः / निवासः / आवासः",
        "dwelling / residence / abode (Gītā 9.18)"
      ],
      [
        "वसतिः / वासुदेवः",
        "dwelling / Lord Vāsudeva ('dwelling in all beings & son of Vasudeva')"
      ],
      [
        "उषितः / पर्युषितम्",
        "dwelt / stayed overnight / stale food (Gītā 17.10)"
      ],
      [
        "वस्तु / वास्तु",
        "real substance/thing · sacred architecture (Vāstu-śāstra)"
      ]
    ]
  },
  {
    "dhatu": "वस",
    "lat": "वस्ते",
    "gana": 2,
    "pada": "A",
    "quote": "\"वासांसि जीर्णानि यथा विहाय नवानि गृह्णाति नरोऽपराणि।\" (श्रीमद्भगवद्गीता २.२२) (माधवीयधातुवृत्तौ — \"वस आच्छादने अदादिः आत्मनेपदी सेट् — वस्ते, वसाते, वसते; वस्ते आच्छादयति इति वस्त्रम्, वसनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Completely distinct from 1P `वसति` ('dwells'), this seṭ Gaṇa 2A root `वस्ते` (vaste) means to wear, put on garments, or clothe oneself! Immortalized in Bhagavad Gītā 2.22 (`वासांसि जीर्णानि` — 'worn-out garments') and gives वस्त्रम् (cloth/garment), वसनम् (raiment), and पीतवासाः (Lord Viṣṇu clad in yellow silk).",
    "words": [
      [
        "वस्त्रम् / वसनम्",
        "garment / cloth / attire"
      ],
      [
        "वासः (वासस्)",
        "garment / robe (Gītā 2.22: वासांसि जीर्णानि)"
      ],
      [
        "पीतवासाः / दिगम्बरः",
        "Lord Viṣṇu/Kṛṣṇa clad in golden yellow silk (पीतवासाः)"
      ]
    ]
  },
  {
    "dhatu": "वह",
    "lat": "वहति / वहते",
    "gana": 1,
    "pada": "U",
    "quote": "\"तेषां नित्याभियुक्तानां योगक्षेमं वहाम्यहम्॥\" (श्रीमद्भगवद्गीता ९.२२) (पाणिनीयसूत्रे 'वचिस्वपियजादीनां किति' ६.१.१५ + 'वहो ढः' — क्तप्रत्यये ऊढः; लृटि वक्ष्यति; भ्वादिः उभयपदी अनिट् — वहति, वहते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1U root meaning to carry, bear, flow, blow, or wed (`वहति / वहते`; kta `ऊढः` via samprasāraṇa + `ढ`-elision; future `वक्ष्यति`). Anchors Lord Kṛṣṇa's beloved vow in Bhagavad Gītā 9.22: 'I personally carry (vahāmi) the welfare and security of My steadfast devotees!' Also gives विवाहः (sacred marriage), प्रवाहः (flowing stream), and वाहनम् (vehicle).",
    "words": [
      [
        "वहनम् / वाहनम्",
        "carrying / bearing · vehicle or divine mount (vāhana)"
      ],
      [
        "प्रवाहः / निर्वाहः",
        "flowing current / stream · carrying through / livelihood"
      ],
      [
        "विवाहः / उद्वहनम्",
        "sacred marriage ceremony ('leading the bride home')"
      ],
      [
        "ऊढः / व्यूढः / प्रौढः",
        "carried / married · arrayed · mature (प्र + ऊढः → प्रौढः)"
      ],
      [
        "वह्निः",
        "sacred fire Agni ('carrier of oblations to the Devas')"
      ]
    ]
  },
  {
    "dhatu": "वा",
    "lat": "वाति",
    "gana": 2,
    "pada": "P",
    "quote": "\"यथा दीपो निवातस्थो नेङ्गते सोपमा स्मृता।\" (श्रीमद्भगवद्गीता ६.१९) तथा च गीतायाम् २.७२ — \"ब्रह्मनिर्वाणमृच्छति॥\" (माधवीयधातुवृत्तौ — \"वा गतिगन्धनयोः अदादिः परस्मैपदी अनिट् — वाति, वातः, वान्ति; वातीति वायुः, वातः; निर्वाणम् = शान्तिः मोक्षश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 2P root meaning to blow (as the wind) or emit fragrance (`वाति` — vāti). Gives वायुः / वातः (wind / vital air / Āyurvedic Vāta-doṣa), निवातः (windless sheltered calm, Gītā 6.19), and the supreme spiritual term निर्वाणम् ('blown out / extinguished of all craving — supreme peace in Brahman', Gītā 2.72 `ब्रह्मनिर्वाणम्`).",
    "words": [
      [
        "वायुः / वातः",
        "wind / life-breath / Vāta-doṣa in Āyurveda"
      ],
      [
        "निर्वाणम् / ब्रह्मनिर्वाणम्",
        "supreme peace / liberation in Brahman (Gītā 2.72, 5.24)"
      ],
      [
        "निवातः",
        "windless / sheltered from gusts (Gītā 6.19)"
      ],
      [
        "वातावरणम् / वातायनम्",
        "atmosphere / environment · window ('wind-passage')"
      ]
    ]
  },
  {
    "dhatu": "वाञ्छि",
    "lat": "वाञ्छति",
    "gana": 1,
    "pada": "P",
    "quote": "\"वाञ्छति श्रेयो जनः\" (माधवीयधातुवृत्तौ — \"वाञ्छि इच्छायां भ्वादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — वाञ्छति; वाञ्छा = कामना\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), vāch[i] forms `वाञ्छति` (vāñchati — wishes, desires, longs for), yielding वाञ्छा (wish/desire), वाञ्छितः (desired), and कल्पतरु-epithet `वाञ्छाकल्पतरुभ्यश्च` (one who fulfills all pure spiritual wishes).",
    "words": [
      [
        "वाञ्छा",
        "desire / wish / longing"
      ],
      [
        "वाञ्छितः / अवाञ्छितः",
        "desired / wished for vs unwanted"
      ],
      [
        "वाञ्छनीयः",
        "desirable / worthy of wishing for"
      ]
    ]
  },
  {
    "dhatu": "विच्छ",
    "lat": "विच्छायति",
    "gana": 6,
    "pada": "P",
    "quote": "\"विच्छायति गच्छति\" (पाणिनीयसूत्रे 'गुपूधूपविच्छिपणपनिभ्य आयः' ३.१.२८ — आयप्रत्यये विच्छायति; तुदादिः परस्मैपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "One of the five roots in Pāṇini 3.1.28 that take the special -आय suffix in the present system (`विच्छायति` — vicchāyati, 'goes, approaches, shines'), alongside गुपू (`गोपायति`) and धूप (`धूपायति`).",
    "words": [
      [
        "विच्छायनम्",
        "approaching / moving / shining"
      ]
    ]
  },
  {
    "dhatu": "विजिर्",
    "lat": "वेवेक्ति / वेविक्ते",
    "gana": 3,
    "pada": "U",
    "quote": "\"विवेकः / विविक्तदेशसेवित्वम्\" (श्रीमद्भगवद्गीता १३.१०) (पाणिनीयसूत्रे 'निजां त्रयाणां गुणः श्लौ' ७.४.७५ — अभ्यासस्य गुणे वेवेक्ति, वेविक्ते; जुहोत्यादिः उभयपदी अनिट्; क्तप्रत्यये विक्तः, विविक्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the three Gaṇa 3U roots taking guṇa in their reduplicate by Pāṇini 7.4.75 (`वेवेक्ति / वेविक्ते` — 'separates, sifts, discriminates clearly'; kta `विक्तः` / `विविक्तः`). Yields the cornerstone of Vedānta: विवेकः (spiritual discrimination between the eternal and the transient), विविक्तः (solitary/pure — Gītā 13.10, 18.52), and विवेचनम् (analytical inquiry).",
    "words": [
      [
        "विवेकः",
        "spiritual discrimination between Real and unreal (1st pillar of Sādhana-catuṣṭaya)"
      ],
      [
        "विविक्तः",
        "solitary / pure / distinct (Gītā 13.10: विविक्तदेशसेवित्वम्, 18.52)"
      ],
      [
        "विवेचनम्",
        "analytical examination / discernment"
      ],
      [
        "विवेकी / अविवेकी",
        "discerning sage vs indiscriminate person"
      ]
    ]
  },
  {
    "dhatu": "ओविजी",
    "lat": "विजते",
    "gana": 6,
    "pada": "A",
    "quote": "\"यस्मान्नोद्विजते लोको लोकान्नोद्विजते च यः।\" (श्रीमद्भगवद्गीता १२.१५) तथा च गीतायाम् २.५६ — \"दुःखेष्वनुद्विग्नमनाः\" (पाणिनीयसूत्रे 'विज इट्' १.२.२ + 'ओदितश्च' ८.२.४५ क्तप्रत्यये विग्नः, उद्विग्नः; तुदादिः आत्मनेपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "Marked with initial ओ ([o] → kta `विग्नः` / `उद्विग्नः` by 8.2.45), this Gaṇa 6A root (`विजते` / `उद्विजते` — 'trembles, shrinks in anxiety, is agitated') shines in Bhagavad Gītā 12.15 ('By whom the world is not agitated [nodvijate], and who is not agitated by the world') and Gītā 2.56 (`अनुद्विग्नमनाः` — unperturbed in sorrow).",
    "words": [
      [
        "उद्वेगः / उद्विग्नः",
        "anxiety / agitation / distress (Gītā 12.15)"
      ],
      [
        "अनुद्विग्नः",
        "unperturbed / calm amidst adversity (Gītā 2.56)"
      ],
      [
        "निर्विग्नः",
        "free from all tremor or worry"
      ]
    ]
  },
  {
    "dhatu": "विद",
    "lat": "वेत्ति",
    "gana": 2,
    "pada": "P",
    "quote": "\"सत्यं ज्ञानमनन्तं ब्रह्म। यो वेद निहितं गुहायाम्...\" (तैत्तिरीयोपनिषत् २.१.१) तथा च श्रीमद्भगवद्गीतायाम् ४.९ — \"जन्म कर्म च मे दिव्यमेवं यो वेत्ति तत्त्वतः।\" (पाणिनीयसूत्रे 'विदो लटो वा' ३.४.८३ — वेत्ति/वेद, वित्तः/विदतुः, विदन्ति/विदुः; अदादिः परस्मैपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Taittirīya Upaniṣad · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "The supreme knowledge root of Sanātana Dharma (`वेत्ति` or `वेद` in Laṭ by Pāṇini 3.4.83, pl. `विदन्ति` or `विदुः`, 'knows, realizes directly'). Gives वेदः (the eternal Vedas), विद्या (sacred knowledge), वेदान्तः (culmination of the Vedas), विद्वान् (learned sage), and Bhagavad Gītā 4.9 ('He who knows [vetti] My divine birth and deeds in truth...').",
    "words": [
      [
        "वेदः / वेदान्तः",
        "the eternal Vedas / Upaniṣadic philosophy ('end/essence of the Veda')"
      ],
      [
        "विद्या / अविद्या",
        "sacred liberating knowledge vs spiritual ignorance"
      ],
      [
        "विद्वान् (विद्वस्)",
        "learned scholar / realized knower (Gītā 3.25)"
      ],
      [
        "वेत्ता / आत्मवित्",
        "knower (Gītā 11.38: वेत्तासि वेद्यं च) · knower of the Self"
      ],
      [
        "निवेदनम् / संवेदना",
        "humble offering/report (आत्मनिवेदनम्) · deep sensitivity"
      ]
    ]
  },
  {
    "dhatu": "विद",
    "lat": "विद्यते",
    "gana": 4,
    "pada": "A",
    "quote": "\"नासतो विद्यते भावो नाभावो विद्यते सतः।\" (श्रीमद्भगवद्गीता २.१६) तथा च गीतायाम् ४.३८ — \"न हि ज्ञानेन सदृशं पवित्रमिह विद्यते।\" (माधवीयधातुवृत्तौ — \"विद सत्तायां दिवादिः आत्मनेपदी अनिट् — विद्यते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "The aniṭ Gaṇa 4A root meaning to exist, be present, or be found (`विद्यते` — vidyate; distinct from 2P `वेत्ति` 'knows'!). Crowns Bhagavad Gītā 2.16 ('The unreal has no enduring existence [na vidyate], and the Real never ceases to exist [na abhāvo vidyate]') and Gītā 4.38.",
    "words": [
      [
        "विद्यमानः",
        "existing / presently manifest (śānac participle)"
      ],
      [
        "अविद्यमानः",
        "non-existent / absent"
      ]
    ]
  },
  {
    "dhatu": "विदॢ",
    "lat": "विन्दति / विन्दते",
    "gana": 6,
    "pada": "U",
    "quote": "\"विद्यया विन्दतेऽमृतम्।\" (केनोपनिषत् २.४) तथा च श्रीमद्भगवद्गीतायाम् ५.२१ — \"स ब्रह्मयोगयुक्तात्मा सुखमक्षयमश्नुते\" / ५.२४ — \"योऽन्तःसुखोऽन्तरारामः...\" (पाणिनीयसूत्रे 'शे मुचादीनाम्' ७.१.५९ — विन्दति, विन्दते; तुदादिः उभयपदी अनिट्; क्तप्रत्यये वित्तः / विन्नः ८.२.५६)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Kena Upaniṣad · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A mucādi Gaṇa 6U aniṭ root inserting a nasal before śa (`विन्दति / विन्दते` — 'finds, obtains, gains, experiences'; kta `वित्तः` or `विन्नः` by 8.2.56). Immortalized in Kena Upaniṣad 2.4 ('Through spiritual knowledge one attains [vindate] immortality!') and yields गोविन्दः (Lord Kṛṣṇa — 'He who is found/known through the Vedas and delights the cows/senses'), अरविन्दम् (lotus), and वित्तम् (wealth).",
    "words": [
      [
        "गोविन्दः",
        "Lord Kṛṣṇa ('known through the Vedas / giver of joy to cows & senses')"
      ],
      [
        "अरविन्दम्",
        "lotus ('having spoked petals')"
      ],
      [
        "वित्तम्",
        "wealth / acquired fortune (Pāṇini 8.2.56: वित्तः)"
      ],
      [
        "विन्दुः / बिन्दुः",
        "drop / sacred center-point"
      ]
    ]
  },
  {
    "dhatu": "विद",
    "lat": "विन्ते",
    "gana": 7,
    "pada": "A",
    "quote": "\"विन्ते विचारयति\" (माधवीयधातुवृत्तौ — \"विद विचारणे रुधादिः आत्मनेपदी अनिट् — विन्ते, विन्दाते, विन्दते; विचारणं तत्त्वान्वेषणम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "The fourth distinct Pāṇinian विद root (Gaṇa 7A Rudhādi: `विन्ते` — vinte, 'examines, deliberates, ponders carefully'), completing the famous grammatical quartet: `वेत्ति` (2P knows), `विद्यते` (4A exists), `विन्दति` (6U finds), and `विन्ते` (7A reflects).",
    "words": [
      [
        "विन्ते",
        "examines / reflects upon (7A present 3sg)"
      ],
      [
        "संवित्तिः",
        "deep reflective awareness / cognition"
      ]
    ]
  },
  {
    "dhatu": "विश",
    "lat": "विशति",
    "gana": 6,
    "pada": "P",
    "quote": "\"ततो मां तत्त्वतो ज्ञात्वा विशते तदनन्तरम्॥\" (श्रीमद्भगवद्गीता १८.५५) तथा च गीतायाम् ११.२८ — \"समुद्रमेवाभिमुखा द्रवन्ति... विशन्ति\" (पाणिनीयसूत्रे 'नेर्विशः' १.३.१७ — निपूर्वः आत्मनेपदम् निविशते; तुदादिः अनिट् — विशति; क्तप्रत्यये विष्टः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 6P root meaning to enter, penetrate, or settle into (`विशति` — viśati; switches to Ātmanepada after नि by Pāṇini 1.3.17 → `निविशते`; kta `विष्टः`). Crowns Bhagavad Gītā 18.55 ('Knowing Me in truth through devotion, one enters [viśate] into Me') and gives प्रवेशः (entrance), वेशः (attire), निविष्टः (absorbed), and विश्वम् (the universe — pervaded by Viṣṇu).",
    "words": [
      [
        "प्रवेशः / आवेशः",
        "entering / admission · deep spiritual absorption or inspiration"
      ],
      [
        "वेशः / वेषः",
        "attire / costume / outward guise"
      ],
      [
        "निविष्टः / उपविष्टः",
        "deeply absorbed (Gītā 12.8: निवेशय) · seated"
      ],
      [
        "विश्वम् / विश्वरूपम्",
        "the entire universe (Gītā Ch. 11)"
      ],
      [
        "विश् / वैश्यः",
        "citizen / community / merchant-agriculturist vocation"
      ]
    ]
  },
  {
    "dhatu": "विषॢ",
    "lat": "वेवेष्टि / वेविष्टे",
    "gana": 3,
    "pada": "U",
    "quote": "\"वेवेष्टि व्याप्नोति विश्वमिति विष्णुः।\" (निरुक्तम् / विष्णुपुराणम् ३.१.४५ — \"यस्माद्विष्टमिदं सर्वं तस्य शक्त्या महात्मनः। तस्मादेवोच्यते विष्णुर्विशेर्धातोः प्रवेशनात्॥\") (पाणिनीयसूत्रे 'निजां त्रयाणां गुणः श्लौ' ७.४.७५ — वेवेष्टि, वेविष्टे; जुहोत्यादिः अनिट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Viṣṇu Purāṇa · Nirukta · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the three Gaṇa 3U roots taking guṇa in their reduplicate by Pāṇini 7.4.75 (`वेवेष्टि / वेविष्टे` — 'pervades all, encompasses, serves food'). Directly yields the supreme Name विष्णुः (Lord Viṣṇu — the All-Pervading One!), विषम् (poison — that which rapidly pervades the body), and परिवेषणम् (serving food attentively).",
    "words": [
      [
        "विष्णुः",
        "Lord Viṣṇu — the All-Pervading Supreme Lord (वेवेष्टि व्याप्नोति इति विष्णुः)"
      ],
      [
        "विषम् / विषधरः",
        "poison / venom · serpent"
      ],
      [
        "परिवेषणम्",
        "serving food lovingly at a meal"
      ],
      [
        "विष्टः / परिविष्टः",
        "pervaded / surrounded / served"
      ]
    ]
  },
  {
    "dhatu": "वी",
    "lat": "वेति",
    "gana": 2,
    "pada": "P",
    "quote": "\"वेति गच्छति व्याप्नोति वा\" (माधवीयधातुवृत्तौ — \"वी गतिव्याप्तिप्रजनकान्त्यसनखादनेषु अदादिः परस्मैपदी अनिट् — वेति, वीतः, वियन्ति; वीतिहोत्रः = अग्निः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "An ancient aniṭ Gaṇa 2P Vedic root (`वेति` — veti, 'moves swiftly, pervades, desires, accepts oblations, shines'), common in the Ṛgveda when inviting Agni and Indra to accept Soma offerings (`वीहि सोमम्`). Yields वीतिहोत्रः (Agni) and वीथिः / वीथी (avenue/row).",
    "words": [
      [
        "वीतिहोत्रः",
        "Fire / Agni ('who enjoys sacrificial oblations')"
      ],
      [
        "वीथिः / वीथी",
        "road / avenue / row / one-act drama in Nāṭyaśāstra"
      ]
    ]
  },
  {
    "dhatu": "वृञ्",
    "lat": "वृणोति / वृणुते",
    "gana": 5,
    "pada": "U",
    "quote": "\"अज्ञानेनावृतं ज्ञानं तेन मुह्यन्ति जन्तवः॥\" (श्रीमद्भगवद्गीता ५.१५) तथा च कठोपनिषदि १.२.२३ — \"यमेवैष वृणुते तेन लभ्यः।\" (माधवीयधातुवृत्तौ — \"वृञ् वरणे स्वादिः उभयपदी सेट् — वृणोति, वृणुते; आवरणम् = आच्छादनम्, वरः = श्रेष्ठः आशीर्वादश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Kaṭha Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "A seṭ Gaṇa 5U root meaning both 'to choose/select' (`वृणुते` — Kaṭha Upaniṣad 1.2.23: 'Whomsoever the Self chooses [vṛṇute], by him alone is It attained!') and 'to cover/envelop/surround' (`आवृणोति` — Gītā 5.15: 'Wisdom is veiled [āvṛtam] by ignorance'). Yields वरः (boon/bridegroom/best), आवरणम् (veil), and परिवारः (family/retinue).",
    "words": [
      [
        "वरणम् / स्वयम्बरः",
        "choosing / selecting / ancient royal bride's self-choice"
      ],
      [
        "आवरणम् / पर्यावरणम्",
        "covering / veiling power of Māyā · environment (परि + आवरणम्)"
      ],
      [
        "वरः / वरदानम्",
        "boon / blessing / bridegroom / supreme or best"
      ],
      [
        "परिवारः",
        "family / surrounding retinue"
      ],
      [
        "आवृतः / संवृतः / विवृतः",
        "veiled (Gītā 5.15) · closed · uncovered / open (phonetic effort)"
      ]
    ]
  },
  {
    "dhatu": "वृङ्",
    "lat": "वृणीते",
    "gana": 9,
    "pada": "A",
    "quote": "\"वृणीते गुरुं शिष्यः\" (माधवीयधातुवृत्तौ — \"वृङ् सम्भक्तौ क्र्यादिः आत्मनेपदी सेट् — वृणीते, वृणाते, वृणते; सम्भक्तिः सेवनं वरणं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "The Gaṇa 9A (Kryādi) partner of वृञ् (`वृणीते` — vṛṇīte, 'chooses with devotion, serves, courts'), used across epic svayaṁvara scenes and Vedic prayers for choosing the supreme good.",
    "words": [
      [
        "वृणानः",
        "choosing / serving devotedly (śānac participle)"
      ],
      [
        "वरेण्यः",
        "most adorable / supreme to be chosen (Gāyatrī: तत्सवितुर्वरेण्यम्)"
      ]
    ]
  },
  {
    "dhatu": "वृजी",
    "lat": "वृणक्ति / वर्जयति",
    "gana": 7,
    "pada": "P",
    "quote": "\"कामरागविवर्जितम्\" (श्रीमद्भगवद्गीता ७.११) (माधवीयधातुवृत्तौ — \"वृजी वर्जने रुधादिः वृणक्ति; अदादौ वृङ्क्ते; चुरादौ वर्जयति; अपवर्गः = मोक्षः, वर्गः = समूहः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Conjugated in Gaṇa 7P (`वृणक्ति`), Gaṇa 2A (`वृङ्क्ते`), and Gaṇa 10P (`वर्जयति` — 'avoids, gives up, excludes, turns away'). Yields वर्जितः / विवर्जितः ('completely free from', Gītā 7.11), वर्जनम् (avoidance), वर्गः (class/group of consonants), and अपवर्गः (final liberation — turning completely away from suffering, Nyāya Sūtra 1.1.22).",
    "words": [
      [
        "वर्जनम् / वर्जितः",
        "avoiding / renouncing · devoid of / free from (Gītā 7.11)"
      ],
      [
        "अपवर्गः",
        "final liberation from all sorrow (Nyāya Sūtra 1.1.22, Bhāgavatam 1.2.8)"
      ],
      [
        "वर्गः",
        "class / consonant-group (कवर्ग, चवर्ग...) / square in math"
      ]
    ]
  },
  {
    "dhatu": "वृतु",
    "lat": "वर्तते",
    "gana": 1,
    "pada": "A",
    "quote": "\"न मे पार्थास्ति कर्तव्यं त्रिषु लोकेषु किञ्चन... वर्त एव च कर्मणि॥\" (श्रीमद्भगवद्गीता ३.२२) (माधवीयधातुवृत्तौ — \"वृतु वर्तने भ्वादिः आत्मनेपदी सेट् — वर्तते; लृटि वर्तिष्यते / वत्स्यति; वृत्तिः = चित्तवृत्तिः आजीविका च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Yoga Sūtra · Mādhavīya Dhātuvṛtti",
    "trans": "One of the most versatile Gaṇa 1A seṭ roots (`वर्तते` — vartate, 'turns, exists, abides, behaves, occurs'). Anchors Bhagavad Gītā 3.22 ('I have no duty left in the three worlds, yet I remain engaged [varta eva] in action!') and creates an immense family: वृत्तिः (mind-wave/commentary/livelihood), प्रवृत्तिः vs निवृत्तिः (active engagement vs inward withdrawal), वर्तमानः (present tense), and आवृत्तिः (repetition).",
    "words": [
      [
        "वृत्तिः / चित्तवृत्तिः",
        "mental modification (Yoga Sūtra 1.2) / grammatical gloss (Dhātuvṛtti) / livelihood"
      ],
      [
        "प्रवृत्तिः / निवृत्तिः",
        "outward activity vs inward renunciation (Gītā 16.7)"
      ],
      [
        "वर्तमानः",
        "present time / present tense (Laṭ)"
      ],
      [
        "आवृत्तिः / परिवर्तनम्",
        "repetition / frequency · transformation / change"
      ],
      [
        "वर्तनम् / अनुवर्तनम्",
        "conduct / behavior · following faithfully (Gītā 3.23)"
      ]
    ]
  },
  {
    "dhatu": "वृधु",
    "lat": "वर्धते",
    "gana": 1,
    "pada": "A",
    "quote": "\"एतेन वर्धते धर्मः\" (वाल्मीकिरामायणे / श्रीमद्भागवते) (माधवीयधातुवृत्तौ — \"वृधु वृद्धौ भ्वादिः आत्मनेपदी सेट् — वर्धते; क्तप्रत्यये वृद्धः, क्तिन्प्रत्यये वृद्धिः; वर्धयति = पोषयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to grow, prosper, thrive, or increase (`वर्धते` — vardhate, Gaṇa 1A seṭ; causative `वर्धयति` 'causes to grow / congratulates'). Gives वृद्धिः (growth, prosperity, and the highest vowel-grade in Pāṇini's very first sūtra 1.1.1 `वृद्धिरादैच्`!), वृद्धः (elder/grown), and वर्धमानः (ever-increasing).",
    "words": [
      [
        "वृद्धिः",
        "growth / prosperity / highest vowel grade (Pāṇini 1.1.1: वृद्धिरादैच्)"
      ],
      [
        "वृद्धः / वयोवृद्धः",
        "aged / elder / wise senior (Gītā 1.12: कुरुवृद्धः)"
      ],
      [
        "संवर्धनम् / वर्धनम्",
        "fostering / nourishing / increasing"
      ],
      [
        "वर्धमानः",
        "ever-growing / prospering (also name of Lord Mahāvīra)"
      ]
    ]
  },
  {
    "dhatu": "वृषु",
    "lat": "वर्षति",
    "gana": 1,
    "pada": "P",
    "quote": "\"अन्नाद्भवन्ति भूतानि पर्जन्यादन्नसम्भवः।\" (श्रीमद्भगवद्गीता ३.१४) तथा च गीतायाम् ९.१९ — \"अहं वर्षं निगृह्णाम्युत्सृजामि च।\" (माधवीयधातुवृत्तौ — \"वृषु सेचने भ्वादिः परस्मैपदी सेट् — वर्षति; वर्षतीति वर्षम्, वृषभः = धर्मः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to rain, shower down abundantly, or sprinkle (`वर्षति` — varṣati, Gaṇa 1P seṭ), this root yields वर्षम् (rain, monsoon, a full year, and a continent — e.g. भारतवर्षम्), वृष्टिः (rainfall / shower of flowers `पुष्पवृष्टिः`), and वृषः / वृषभः (bull — the classical symbol of Dharma in Bhāgavatam 1.17).",
    "words": [
      [
        "वर्षम् / वर्षा",
        "rain / year / continent (भारतवर्षम्) · monsoon season"
      ],
      [
        "वृष्टिः / पुष्पवृष्टिः",
        "rainfall / celestial shower of flowers"
      ],
      [
        "वृषः / वृषभः",
        "bull / personified Dharma (Bhāgavatam 1.17) / zodiac sign Taurus"
      ],
      [
        "वार्षिकः",
        "annual / yearly"
      ]
    ]
  },
  {
    "dhatu": "वेञ्",
    "lat": "वयति / वयते",
    "gana": 1,
    "pada": "U",
    "quote": "\"मयि सर्वमिदं प्रोतं सूत्रे मणिगणा इव॥\" (श्रीमद्भगवद्गीता ७.७) तथा च बृहदारण्यकोपनिषदि ३.८.७ — \"कस्मिन्खल्वाकाश ओतश्च प्रोतश्चेति।\" (पाणिनीयसूत्रे 'वेञः' ६.१.१५ सम्प्रसारणे उतः, प्रोतः; भ्वादिः उभयपदी अनिट् — वयति, वयते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Bṛhadāraṇyaka Upaniṣad · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1U root meaning to weave or string together (`वयति / वयते`; kta `उतः` via samprasāraṇa). Powers two of the grandest unity metaphors in Vedānta: Bhagavad Gītā 7.7 ('All this is strung [protam] upon Me like pearls on a thread') and Bṛhadāraṇyaka 3.8.7 (`ओतप्रोतः` — woven warp and woof into the Imperishable).",
    "words": [
      [
        "ओतप्रोतः",
        "interwoven warp and woof / thoroughly pervaded (Bṛhadāraṇyaka 3.8.7)"
      ],
      [
        "प्रोतम् / उतम्",
        "strung / woven (Gītā 7.7: सूत्रे मणिगणा इव)"
      ],
      [
        "वायनम् / वयनम्",
        "weaving cloth"
      ],
      [
        "तन्तुवायः",
        "weaver"
      ]
    ]
  },
  {
    "dhatu": "टुवेपृ",
    "lat": "वेपते",
    "gana": 1,
    "pada": "A",
    "quote": "\"वेपथुश्च शरीरे मे रोमहर्षश्च जायते।\" (श्रीमद्भगवद्गीता १.२९) (पाणिनीयसूत्रे 'ट्वितोऽथुच्' ३.३.८९ — वेपथुः; भ्वादिः आत्मनेपदी सेट् — वेपते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "Marked with initial टु ([ṭu] → `-अथु` by Pāṇini 3.3.89, yielding `वेपथुः` 'trembling/shivering'), this Gaṇa 1A seṭ root (`वेपते` — vepate, 'trembles, quakes') captures Arjuna's visceral crisis on the battlefield in Bhagavad Gītā 1.29: 'Trembling (vepathuḥ) seizes my body and my hair stands on end!'",
    "words": [
      [
        "वेपथुः",
        "trembling / quivering of the body (Gītā 1.29; [ṭu] → -अथु)"
      ],
      [
        "वेपनम्",
        "shaking / trembling"
      ],
      [
        "वेपितः / प्रवेपितः",
        "shaken / trembling"
      ]
    ]
  },
  {
    "dhatu": "वेल्ल",
    "lat": "वेल्लति",
    "gana": 1,
    "pada": "P",
    "quote": "\"वेल्लति लता पवनवेगेन\" (काव्येषु / माधवीयधातुवृत्तौ — \"वेल्ल चलने भ्वादिः परस्मैपदी सेट् — वेल्लति; वेल्लितः = कम्पितः कुटिलो वा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Classical Kāvya",
    "trans": "Meaning to sway, wave, roll, or tremble gently (`वेल्लति` — vellati, Gaṇa 1P seṭ), favored in classical Sanskrit poetry for swaying vines, curling waves, and rolling glances (`उद्वेल्लितः`).",
    "words": [
      [
        "वेल्लनम् / वेल्लितः",
        "swaying / rolling / gently waving"
      ],
      [
        "उद्वेल्लितः",
        "surging / tossed upward / overflowing"
      ]
    ]
  },
  {
    "dhatu": "वेष्ट",
    "lat": "वेष्टते",
    "gana": 1,
    "pada": "A",
    "quote": "\"परिवेष्टितः\" (वाल्मीकिरामायणे महाभारते च) (माधवीयधातुवृत्तौ — \"वेष्ट वेष्टने भ्वादिः आत्मनेपदी सेट् — वेष्टते; परिवेष्टयति = परितो वृणोति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to surround, wrap around, wind, or besiege (`वेष्टते` — veṣṭate, Gaṇa 1A seṭ), yielding वेष्टनम् (wrapping/turban `शिरोवेष्टनम्`), परिवेष्टितः (surrounded/encircled), and अवगुण्ठन/परिवेष्टनम्.",
    "words": [
      [
        "वेष्टनम् / परिवेष्टनम्",
        "wrapping / encircling / surrounding"
      ],
      [
        "वेष्टितः / परिवेष्टितः",
        "wrapped / surrounded / encircled"
      ],
      [
        "उद्वेष्टनम्",
        "unwrapping / unwinding"
      ]
    ]
  },
  {
    "dhatu": "व्यथ",
    "lat": "व्यथते",
    "gana": 1,
    "pada": "A",
    "quote": "\"यं हि न व्यथयन्त्येते पुरुषं पुरुषर्षभ। समदुःखसुखं धीरं सोऽमृतत्वाय कल्पते॥\" (श्रीमद्भगवद्गीता २.१५) तथा च गीतायाम् १२.१६ — \"गतव्यथः\" (माधवीयधातुवृत्तौ — \"व्यथ भयसञ्चलनयोः भ्वादिः घटादिः आत्मनेपदी सेट् — व्यथते; णिचि व्यथयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "A ghaṭādi Gaṇa 1A seṭ root (short causative `व्यथयति`, 'distresses, pains, agitates'). Immortalized in Bhagavad Gītā 2.15 ('The steadfast person whom these dualities do not distress [na vyathayanti] is fit for immortality') and Gītā 12.16 praising the devotee who is `गतव्यथः` ('free from all anguish').",
    "words": [
      [
        "व्यथा",
        "pain / anguish / mental distress"
      ],
      [
        "अव्यथः / गतव्यथः",
        "untroubled / free from all sorrow (Gītā 12.16)"
      ],
      [
        "व्यथितः",
        "pained / distressed / agitated"
      ]
    ]
  },
  {
    "dhatu": "व्यध",
    "lat": "विध्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"बाणेन विध्यति लक्ष्यम्\" (मुण्डकोपनिषत् २.२.३ — \"विद्धि तदेव सोम्य\") (पाणिनीयसूत्रे 'ग्रहिज्यावयिव्यधिवष्टि...' ६.१.१६ सम्प्रसारणे विध्यति; क्तप्रत्यये विद्धः; लृटि वेत्स्यति; दिवादिः अनिट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Muṇḍaka Upaniṣad · Mahābhārata · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 4P root undergoing samprasāraṇa (`य → इ`) by Pāṇini 6.1.16 (`विध्यति` — vidhyati, 'pierces, shoots through a target'; kta `विद्धः`, future `वेत्स्यति`). Famous in epic archery (`शरविद्धः`), Muṇḍaka Upaniṣad's bow-and-arrow meditation, and Jyotiṣa (`वेधः` — astronomical observation/eclipse-penetration).",
    "words": [
      [
        "वेधः / वेधनम्",
        "piercing / shooting a target / astronomical observation (Jyotiṣa)"
      ],
      [
        "विद्धः / शरविद्धः",
        "pierced / struck by an arrow"
      ],
      [
        "व्याधः",
        "hunter ('one who pierces game' — e.g. Dharma-vyādha in Mahābhārata)"
      ],
      [
        "वेधशाला",
        "astronomical observatory (e.g. Jantar Mantar)"
      ]
    ]
  },
  {
    "dhatu": "व्येञ्",
    "lat": "व्ययति / व्ययते",
    "gana": 1,
    "pada": "U",
    "quote": "\"संव्ययति वस्त्रम्\" (पाणिनीयसूत्रे 'ग्रहिज्यावयिव्यधिवष्टि... व्येञ्...' ६.१.१५–१६ सम्प्रसारणे वीतः; भ्वादिः उभयपदी अनिट् — व्ययति, व्ययते; संवीतः = यज्ञोपवीतम्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1U root meaning to cover, wrap, or drape (`व्ययति / व्ययते`; kta `वीतः` via samprasāraṇa). Gives the sacred Vedic term यज्ञोपवीतम् (yajñopavītam — the sacred thread draped over the left shoulder during Upanayana) and संवीतः (draped/clad).",
    "words": [
      [
        "यज्ञोपवीतम् / उपवीतम्",
        "the sacred thread worn during Vedic initiation (Upanayana)"
      ],
      [
        "संवीतः",
        "draped / covered / clad"
      ],
      [
        "प्राचीनावीतम्",
        "draping the sacred thread over the right shoulder during pitṛ-tarpaṇa"
      ]
    ]
  },
  {
    "dhatu": "व्रज",
    "lat": "व्रजति",
    "gana": 1,
    "pada": "P",
    "quote": "\"सर्वधर्मान्परित्यज्य मामेकं शरणं व्रज।\" (श्रीमद्भगवद्गीता १८.६६) तथा च गीतायाम् २.५४ — \"किमासीत व्रजेत किम्॥\" (माधवीयधातुवृत्तौ — \"व्रज गतौ भ्वादिः परस्मैपदी सेट् — व्रजति; व्रजः = गोष्ठं वृन्दावनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to walk, go forth, proceed, or take refuge (`व्रजति` — vrajati, Gaṇa 1P seṭ). Immortalized in Lord Kṛṣṇa's ultimate call of surrender in Bhagavad Gītā 18.66 (`मामेकं शरणं व्रज` — 'Take refuge [vraja] in Me alone!'), and gives व्रजः (sacred Vraja-bhūmi where Kṛṣṇa tended cows), परिव्राजकः (wandering sannyāsī), and प्रव्रज्या (monastic renunciation).",
    "words": [
      [
        "व्रजः / व्रजभूमिः",
        "sacred pastoral land of Vraja / Vṛndāvana"
      ],
      [
        "परिव्राजकः",
        "wandering renunciant monk (sannyāsī)"
      ],
      [
        "प्रव्रज्या",
        "going forth into monastic life / renunciation"
      ],
      [
        "अव्रजत् / व्रजेत",
        "walked / should walk (Gītā 2.54)"
      ]
    ]
  },
  {
    "dhatu": "व्रण",
    "lat": "व्रणति / व्रणयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"व्रणचिकित्सा\" (सुश्रुतसंहितायाम् — शल्यतन्त्रम्) (माधवीयधातुवृत्तौ — \"व्रण गात्रविचूर्णने चुरादिः व्रणयति; भ्वादौ शब्दे व्रणति; व्रणः = क्षतम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Suśruta Saṁhitā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to wound, injure, or bruise (`व्रणयति` 10P / `व्रणति` 1P), this root is central to Suśruta Saṁhitā (classical Indian surgery, Śalya-tantra), yielding व्रणः (wound, ulcer, scar) and व्रणितः (wounded).",
    "words": [
      [
        "व्रणः",
        "wound / ulcer / scar (central topic of Suśruta Saṁhitā)"
      ],
      [
        "व्रणितः / अव्रणः",
        "wounded / injured vs unblemished / scarless"
      ]
    ]
  },
  {
    "dhatu": "ओव्रश्चू",
    "lat": "वृश्चति",
    "gana": 6,
    "pada": "P",
    "quote": "\"वृश्चति छिनत्ति\" (पाणिनीयसूत्रे 'ग्रहिज्यावयिव्यधिवष्टि... व्रश्च...' ६.१.१६ सम्प्रसारणे वृश्चति; 'ओदितश्च' ८.२.४५ क्तप्रत्यये वृक्णः; तुदादिः परस्मैपदी वेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 6P Veṭ root marked with ओ ([o] → kta `वृक्णः` by 8.2.45) and undergoing samprasāraṇa (`र → ऋ`, 6.1.16 → `वृश्चति`, 'cuts, hews down, cleaves'). Yields वृश्चिकः (scorpion / zodiac sign Scorpio — 'that which stings/cuts') and वृक्षः (tree — traditionally linked to felling/hewing in Uṇādi).",
    "words": [
      [
        "वृश्चिकः",
        "scorpion / zodiac sign Scorpio"
      ],
      [
        "वृक्णः",
        "cut down / severed ([o] → -न, Pāṇini 8.2.45)"
      ],
      [
        "वृक्षः",
        "tree (Uṇādi traditional derivation from व्रश्च्)"
      ]
    ]
  },
  {
    "dhatu": "व्री",
    "lat": "व्रीणाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"व्रीणाति वृणोति\" (माधवीयधातुवृत्तौ — \"व्री वरणे क्र्यादिः परस्मैपदी सेट् — व्रीणाति, व्रीणीतः, व्रीणन्ति; व्रीडा = लज्जा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 9P seṭ root (`व्रीणाति` — vrīṇāti, 'chooses, selects, covers'), paired with व्रीड (`व्रीडते` — 'feels modest/bashful'), giving व्रीडा (modesty/bashfulness) and व्रीहिः (paddy/rice grain).",
    "words": [
      [
        "व्रीडा / व्रीडितः",
        "modesty / bashfulness / abashed"
      ],
      [
        "व्रीहिः",
        "rice / paddy grain (Vedic staple)"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "वञ्च": "वञ्चु",
    "वन्द": "वदि",
    "वप": "डुवप",
    "वम": "टुवम",
    "वाञ्छ": "वाञ्छि",
    "विज": "ओविजी",
    "विष": "विषॢ",
    "वृज": "वृजी",
    "वृत": "वृतु",
    "वृध": "वृधु",
    "वृष": "वृषु",
    "वे": "वेञ्",
    "वेप": "टुवेपृ",
    "वेपृ": "टुवेपृ",
    "व्ये": "व्येञ्",
    "व्रश्च": "ओव्रश्चू",
    "व्रश्चू": "ओव्रश्चू",
}

NO_PREFIX_STRIP = {"डुल", "टुबि"}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_22_va.py")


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
    (bdir / "batch_22_va.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v22";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 22 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 22: enrich vac -> vri (44 core Dhatus with Dhatuvrtti, Sastra quotes & 149 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
