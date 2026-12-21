#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 26 · Sweep 2 Part 2 (य → ह High-Impact Gap-Fillers · Complete!)
==================================================================================
Enriches 55 high-impact Pāṇinian dhātus across य → ह skipped during
Sweep 1 (यक्ष, युत, युप, रगि/रङ्गति, रबि, रय, रहि/रंहति, रासृ/रासलीला,
रिगि/रिङ्गति, रुप, लबि/लम्बते, लाघृ, लाञ्छि, लुट, लुञ्च, लुड/आलोडनम्, लोष्ट,
वक्र, वट, वर 10P, वल्क, वास/वासना, वाशृ, वीर, वेणृ/वेणुः, वेवीङ्, व्यच, व्यय,
व्रीड, शट, शर्व, शान/शीशांसति, शिल, शिघि, शुन्ध, शुल्ब/शुल्बसूत्राणि,
श्यैङ्/शीतः, श्विता/श्वेतः, सम/समत्वम्, सुख, सूच, सूत्र, स्तूप, ष्टिम/स्तिमितः,
स्थग, स्थूल, स्नु, ष्णुह, ष्पश/स्पष्टः, टुस्फुर्जा, हठ/हठयोगः, हम्म, हल/हलायुधः,
हिडि/हिण्डोला, हेडृ/हेला) with Mādhavīya Dhātuvṛtti, Pāṇini Aṣṭādhyāyī, Bhagavad
Gītā, Śrīmad Bhāgavatam, Mahābhārata, Vālmīki Rāmāyaṇa, Upaniṣads, Baudhāyana
Śulbasūtra, Haṭhayogapradīpikā, Vakroktijīvita, Ṛgveda, Yajurveda, Arthaśāstra,
and Āyurveda citations plus 134 intricate derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Homonym-safe & palatal-safe matching with used-ID collision guard
  (keeps रहि 1P रंहति != रह 1P रहति, वर 10P वरयति != वृञ् 5U != वृङ् 9A,
  व्यय 1U/10P != व्येञ् 1U, रुप 4P != रूप 10P, युत 1A != यु 2P/9U,
  शिल 6P != शील 1P, सम 1P != शमु 4P, वास 10P != वस 1P/2A).
- Archives batch to batches/batch_26_sweep2_ya_ha.json.
- Bumps sw.js cache to sastrasvam-v26.

Usage (inside C:\sastrasvam):
  py .\apply_batch_26_sweep2_ya_ha.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "यक्ष",
    "lat": "यक्षयते",
    "gana": 10,
    "pada": "A",
    "quote": "\"वित्तेशो यक्षरक्षसाम्\" (श्रीमद्भगवद्गीता १०.२३) तथा च केनोपनिषदि ३.२ — \"किमिदं यक्षमिति\" (माधवीयधातुवृत्तौ — \"यक्ष पूजायां चुरादिः आत्मनेपदी सेट् — यक्षयते; यक्षः = पूज्यो देवयोनिविशेषः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Kena Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10A (`यक्षयते` — yakṣayate, 'worships, reveres, marvels at'), this root yields यक्षः (a wondrous celestial being — used in Kena Upaniṣad 3.2 when the Devas wonder at the mysterious apparition of Brahman `किमिदं यक्षम्`, in Bhagavad Gītā 10.23, and in the Mahābhārata's immortal Yakṣa-praśna dialogue!).",
    "words": [
      [
        "यक्षः / यक्षिणी",
        "wondrous celestial spirit / guardian of Kubera's treasures (Gītā 10.23, Kena 3.2)"
      ],
      [
        "यक्षप्रश्नः",
        "the celebrated Dharma-dialogue between Yudhiṣṭhira and the Yakṣa (Mahābhārata)"
      ],
      [
        "यक्षणम्",
        "worshipping / honoring with reverence"
      ]
    ]
  },
  {
    "dhatu": "युत",
    "lat": "योतते",
    "gana": 1,
    "pada": "A",
    "quote": "\"योतते दीप्यते\" (माधवीयधातुवृत्तौ — \"युत भासने भ्वादिः आत्मनेपदी सेट् — योतते; द्युतधातोः सहचरः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A luminous Gaṇa 1A seṭ root meaning to shine, gleam, or radiate light (`योतते` — yotate), paired semantically with `द्युत` (`द्योतते`) in Pāṇini's Bhvādi-gaṇa.",
    "words": [
      [
        "योतनम्",
        "shining / radiating light"
      ],
      [
        "युतितः",
        "illuminated / radiant"
      ]
    ]
  },
  {
    "dhatu": "युप",
    "lat": "युप्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"युप्यति विमोहने\" (माधवीयधातुवृत्तौ — \"युप विमोहने दिवादिः परस्मैपदी सेट् — युप्यति; विमोहनं व्याकुलता आवरणं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to efface, obscure, confuse, or smooth over tracks (`युप्यति` — yupyati, Gaṇa 4P seṭ), attested in Vedic hymns (`मृत्योः पदं योपयन्तः` — 'effacing the footprints of Death', Ṛgveda 10.18.2!).",
    "words": [
      [
        "योपनम्",
        "effacing / smoothing over / bewildering (Ṛgveda 10.18.2)"
      ],
      [
        "युपितः",
        "obscured / effaced / perplexed"
      ]
    ]
  },
  {
    "dhatu": "रगि",
    "lat": "रङ्गति",
    "gana": 1,
    "pada": "P",
    "quote": "\"रङ्गति गच्छति नृत्यति वा\" (नाट्यशास्त्रे — \"रङ्गमञ्चः\") तथा च श्रीवैष्णवपरम्परायाम् — \"श्रीरङ्गनाथः\" (माधवीयधातुवृत्तौ — \"रगि गतौ भ्वादिः; इदित्त्वान्नुमागमः — रङ्गति; रङ्गः = नाट्यस्थानं वर्णश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Nāṭyaśāstra · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), rag[i] forms `रङ्गति` (raṅgati — 'moves gracefully, sways, dances'). Linked across Indian culture with रङ्गः (theater stage, vibrant color, festive delight), रङ्गभूमिः (stage/arena), and श्रीरङ्गम् (sacred Śrīraṅgam temple of Lord Raṅganātha).",
    "words": [
      [
        "रङ्गः / रङ्गमञ्चः",
        "theater stage / vibrant hue / festive joy (Nāṭyaśāstra)"
      ],
      [
        "श्रीरङ्गम् / रङ्गनाथः",
        "sacred island-temple of Śrīraṅgam · Lord Viṣṇu as Raṅganātha"
      ],
      [
        "रङ्गभूमिः",
        "stage / amphitheater / arena of action"
      ]
    ]
  },
  {
    "dhatu": "रबि",
    "lat": "रम्बते",
    "gana": 1,
    "pada": "A",
    "quote": "\"रम्बते शब्दायते\" (माधवीयधातुवृत्तौ — \"रबि शब्दे भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — रम्बते; रम्भा = कदली अप्सराश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), rab[i] forms `रम्बते` (rambate — 'sounds, hums, hangs/sways'), associated in lexicons with रम्भा (the graceful banana/plantain tree and the celestial apsaras Rambhā).",
    "words": [
      [
        "रम्भा",
        "plantain/banana tree / celestial apsaras Rambhā"
      ],
      [
        "रम्बनम्",
        "sounding / humming / swaying"
      ]
    ]
  },
  {
    "dhatu": "रय",
    "lat": "रयते",
    "gana": 1,
    "pada": "A",
    "quote": "\"रयते वेगेन गच्छति\" (माधवीयधातुवृत्तौ — \"रय गतौ भ्वादिः आत्मनेपदी सेट् — रयते; रयः = प्रवाहवेगः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Classical Kāvya · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to rush swiftly, stream rapidly, or race forward (`रयते` — rayate, Gaṇa 1A seṭ), yielding रयः (impetuous speed, swift current of a river or chariot — cherished in classical Mahākāvya).",
    "words": [
      [
        "रयः",
        "swift current / impetuous velocity / rushing speed"
      ],
      [
        "रयणम्",
        "rushing swiftly"
      ]
    ]
  },
  {
    "dhatu": "रहि",
    "lat": "रंहति",
    "gana": 1,
    "pada": "P",
    "quote": "\"रंहति शीघ्रं गच्छति\" (माधवीयधातुवृत्तौ — \"रहि गतौ भ्वादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — रंहति; रंहः = महावेगः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), rah[i] forms `रंहति` (raṁhati — 'speeds rapidly, rushes forth', distinct from `रह त्यागे`!), yielding रंहः / रंहस् (swiftness, surging speed of wind, arrows, or Garuḍa in the epics).",
    "words": [
      [
        "रंहः (रंहस्)",
        "impetuous velocity / surging swiftness"
      ],
      [
        "रंहणम्",
        "rushing / speeding forth"
      ]
    ]
  },
  {
    "dhatu": "रासृ",
    "lat": "रासते",
    "gana": 1,
    "pada": "A",
    "quote": "\"भगवानपि ता रात्रीः शरदोत्फुल्लमल्लिकाः। वीक्ष्य रन्तुं मनश्चक्रे योगमायामुपाश्रितः॥\" (श्रीमद्भागवतम् १०.२९.१ — रासपञ्चाध्यायी) (माधवीयधातुवृत्तौ — \"रासृ शब्दे भ्वादिः आत्मनेपदी सेट् — रासते; रासः = कृष्णगोपीनृत्योत्सवः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to resound musically, celebrate with joyful song, or dance in a festive ring (`रासते` — rāsate, Gaṇa 1A seṭ), this enchanting root names रासः / रासलीला (Śrī Kṛṣṇa's transcendental autumn circle-dance celebrated in the five Rāsa-pañcādhyāyī chapters of Śrīmad Bhāgavatam 10.29–33!).",
    "words": [
      [
        "रासः / रासलीला",
        "Śrī Kṛṣṇa's sacred circle-dance of divine love (Bhāgavatam 10.29–33)"
      ],
      [
        "रासमण्डलम्",
        "the sacred circular arena of the Rāsa dance"
      ],
      [
        "रासनम्",
        "resounding musically / joyful festive clamour"
      ]
    ]
  },
  {
    "dhatu": "रिगि",
    "lat": "रिङ्गति",
    "gana": 1,
    "pada": "P",
    "quote": "\"रिङ्गति बालको भूमौ\" (श्रीमद्भागवते दशमस्कन्धे बाललीलासु — जानुभ्यां रिङ्गमाणः) (माधवीयधातुवृत्तौ — \"रिगि / रिखि गतौ भ्वादिः; इदित्त्वान्नुमागमः — रिङ्गति / रिङ्खति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), rig[i] forms `रिङ्गति` (riṅgati — 'creeps, crawls on hands and knees', paired with `रिखि → रिङ्खति`), lovingly immortalized in descriptions of infant Śrī Kṛṣṇa and Śrī Rāma crawling across the courtyard (`रिङ्गणम्` — ancestor of Hindi 'reṅgnā').",
    "words": [
      [
        "रिङ्गणम् / रिङ्खणम्",
        "crawling on hands and knees (beloved motif of Kṛṣṇa-bālalīlā)"
      ],
      [
        "रिङ्गत्",
        "crawling / creeping softly"
      ]
    ]
  },
  {
    "dhatu": "रुप",
    "lat": "रुप्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"रुप्यति विमोहने\" (माधवीयधातुवृत्तौ — \"रुप विमोहने दिवादिः परस्मैपदी सेट् — रुप्यति; रूप्यम् = रजतं मुद्रा च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Arthaśāstra · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 4P seṭ root (`रुप्यति` — rupyati, 'confuses, disturbs, causes piercing ache'), distinct from `रूप` (10P `रूपयति`), and linked in lexicons with रूप्यम् / रौप्यम् (stamped silver coin — the ancient Sanskrit origin of the word 'Rupee' / रुपया, Kauṭilya's Arthaśāstra `रूप्यरूपाणि`!).",
    "words": [
      [
        "रूप्यम् / रौप्यम्",
        "stamped silver / silver coin (origin of the Indian Rupee)"
      ],
      [
        "रोपणम् / रुपितः",
        "confusing / perplexed (distinct from रोपणम् 'planting' from रुह)"
      ]
    ]
  },
  {
    "dhatu": "लबि",
    "lat": "लम्बते",
    "gana": 1,
    "pada": "A",
    "quote": "\"अवलम्बते धर्मम् / लम्बोदरः\" (माधवीयधातुवृत्तौ — \"लबि अवस्रंसने भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — लम्बते; अवलम्बते = आश्रयति, विलम्बते = कालक्षेपं करोति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Classical Śāstra & Stotra Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), lab[i] forms `लम्बते` (lambate — 'hangs down, depends upon, tarries'). Generates vital everyday and spiritual vocabulary: अवलम्बनम् (support/refuge), विलम्बः (delay), निरालम्बः (self-supporting Absolute), and लम्बोदरः (Lord Gaṇeśa, containing the universe in His belly!).",
    "words": [
      [
        "अवलम्बनम् / आलम्बनम्",
        "support / leaning upon / meditative focal support (Yoga Sūtra)"
      ],
      [
        "विलम्बः / अविलम्बम्",
        "delay / tardiness vs promptly / without delay"
      ],
      [
        "लम्बोदरः",
        "Lord Gaṇeśa ('the benevolent large-bellied Lord holding all worlds')"
      ],
      [
        "निरालम्बः / स्वावलम्बनम्",
        "independent / self-existent Brahman · self-reliance"
      ],
      [
        "लम्बः / लम्बितः",
        "long / perpendicular in geometry · hanging / pending"
      ]
    ]
  },
  {
    "dhatu": "लाघृ",
    "lat": "लाघते",
    "gana": 1,
    "pada": "A",
    "quote": "\"लाघते समर्थो भवति\" (माधवीयधातुवृत्तौ — \"लाघृ सामर्थ्ये भ्वादिः आत्मनेपदी सेट् — लाघते; लाघवम् = अल्पाक्षरत्वं सामर्थ्यं च, यथालाघवम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇinian Vyākaraṇa · Mādhavīya Dhātuvṛtti",
    "trans": "Paired with `द्राघृ` in Bhvādi (`लाघते` — lāghate, 'is capable, agile, equal to a task'), closely aligned with Pāṇinian Vyākaraṇa's highest design ideal: लाघवम् (extreme parsimony and elegance — `अर्धमात्रालाघवेन पुत्रोत्सवं मन्यन्ते वैयाकरणाः`, 'grammarians rejoice over saving half a mora as at the birth of a son!').",
    "words": [
      [
        "लाघवम्",
        "parsimony / brevity / agile dexterity (core ideal of Pāṇinian Vyākaraṇa)"
      ],
      [
        "लाघनम्",
        "being capable / matching in ability"
      ]
    ]
  },
  {
    "dhatu": "लाञ्छि",
    "lat": "लाञ्छति",
    "gana": 1,
    "pada": "P",
    "quote": "\"श्रीवत्सलाञ्छनः विष्णुः\" (श्रीमद्भागवते / स्तोत्रेषु) (माधवीयधातुवृत्तौ — \"लाञ्छि लक्षणे भ्वादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — लाञ्छति; लाञ्छनम् = चिह्नं कलङ्कश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to mark, distinguish with an emblem, or stain (`लाञ्छति` — lāñchati, Gaṇa 1P seṭ), yielding लाञ्छनम् (distinguishing mark/emblem — famously in `श्रीवत्सलाञ्छनः` for Lord Viṣṇu and `शशलाञ्छनः` for the Moon — as well as blemish/stigma in `लाञ्छितः`).",
    "words": [
      [
        "लाञ्छनम्",
        "identifying mark / sacred emblem (श्रीवत्सलाञ्छनः) / stigma"
      ],
      [
        "लाञ्छितः / निष्कलङ्कलाञ्छनः",
        "marked / characterized / branded"
      ]
    ]
  },
  {
    "dhatu": "लुट",
    "lat": "लोटति / लुट्यति",
    "gana": 1,
    "pada": "P",
    "quote": "\"लोटति / लुट्यति विलोडने\" (माधवीयधातुवृत्तौ — \"लुट विलोडने भ्वादौ लोटति, दिवादौ लुट्यति, चुरादौ भासायां लोटयति सेट्; लोटनम् = लुण्ठनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Conjugated across Gaṇas 1P (`लोटति`), 4P (`लुट्यति`), and 10P (`लोटयति`, 'rolls about, wallows, stirs up, shines'), close twin of `लुठ` and ancestor of Hindi 'loṭnā' (to roll over).",
    "words": [
      [
        "लोटनम्",
        "rolling about / tossing / wallowing"
      ],
      [
        "लुटितः",
        "rolled / stirred up"
      ]
    ]
  },
  {
    "dhatu": "लुञ्च",
    "lat": "लुञ्चति",
    "gana": 1,
    "pada": "P",
    "quote": "\"लुञ्चति अपनयति\" (माधवीयधातुवृत्तौ — \"लुञ्च अपनयने भ्वादिः परस्मैपदी सेट् — लुञ्चति; लुञ्चनम् = उत्पाटनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to pluck out, peel, pare, or pull away (`लुञ्चति` — luñcati, Gaṇa 1P seṭ), yielding लुञ्चनम् (plucking/peeling — e.g. `केशलुञ्चनम्`, ascetic plucking of hair in Jain monasticism) and लुञ्चितः (plucked/peeled).",
    "words": [
      [
        "लुञ्चनम्",
        "plucking out / peeling / pulling off"
      ],
      [
        "लुञ्चितः",
        "plucked / peeled"
      ]
    ]
  },
  {
    "dhatu": "लुड",
    "lat": "लुडति / लोडयति",
    "gana": 6,
    "pada": "P",
    "quote": "\"शास्त्रमालोडयति विद्वान्\" (माधवीयधातुवृत्तौ — \"लुड संवरणे तुदादिः लुडति; विलोडने भ्वादिः लोडति, चुरादिः लोडयति; आलोडनम् = सम्यक् मन्थनम् अध्ययनं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śāstra Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to stir up, churn thoroughly, or immerse oneself deeply (`लुडति` 6P / `लोडयति` 10P, seṭ). In classical scholarship, `आलोडयति` (`आलोडनम्`) means 'churning/mastering a scripture thoroughly from cover to cover' (`सर्वशास्त्राणि आलोद्य`)!",
    "words": [
      [
        "आलोडनम् / विलोडनम्",
        "thorough study/churning of texts · stirring up / agitating"
      ],
      [
        "आलोडितः / विलोडितः",
        "thoroughly examined / churned / stirred"
      ]
    ]
  },
  {
    "dhatu": "लोष्ट",
    "lat": "लोष्टते",
    "gana": 1,
    "pada": "A",
    "quote": "\"समलोष्टाश्मकाञ्चनः॥\" (श्रीमद्भगवद्गीता ६.८, १४.२४) (माधवीयधातुवृत्तौ — \"लोष्ट सङ्घाते भ्वादिः आत्मनेपदी सेट् — लोष्टते; लोष्टः = मृत्पिण्डः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to lump together or heap into clods (`लोष्टते` — loṣṭate, Gaṇa 1A seṭ), immortalized in Bhagavad Gītā 6.8 & 14.24 describing the realized sage as `समलोष्टाश्मकाञ्चनः` ('one to whom a clod of earth [loṣṭa], a stone, and gold are all equal!').",
    "words": [
      [
        "लोष्टः / लोष्टम्",
        "clod / lump of earth (Gītā 6.8, 14.24: समलोष्टाश्मकाञ्चनः)"
      ],
      [
        "लोष्टनम्",
        "heaping together into clods"
      ]
    ]
  },
  {
    "dhatu": "वक्र",
    "lat": "वक्रते",
    "gana": 1,
    "pada": "A",
    "quote": "\"वक्रतुण्ड महाकाय सूर्यकोटिसमप्रभ।\" (श्रीगणेशप्रार्थना) तथा च कुन्तकस्य वक्रोक्तिजीविते १.७ — \"वक्रोक्तिः काव्यजीवितम्\" (माधवीयधातुवृत्तौ — \"वकि कौटिल्ये भ्वादिः वङ्कते; वक्रः = कुटिलः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vakroktijīvita (Kuntaka) · Stotra Tradition",
    "trans": "Associated with `वकि कौटिल्ये` (`वङ्कते` / `वक्रते` — 'curves, bends, moves obliquely'), this expressive root yields वक्रः (curved/oblique/retrograde planet in Jyotiṣa), वक्रतुण्डः (Lord Gaṇeśa of the curved trunk!), and वक्रोक्तिः (artful oblique poetic turn — hailed by Ācārya Kuntaka as the very life of poetry).",
    "words": [
      [
        "वक्रः / वक्रता",
        "curved / crooked / retrograde planetary motion (Jyotiṣa)"
      ],
      [
        "वक्रतुण्डः",
        "Lord Gaṇeśa ('of the auspicious curved trunk')"
      ],
      [
        "वक्रोक्तिः",
        "artful oblique expression (Kuntaka's Vakroktijīvita)"
      ]
    ]
  },
  {
    "dhatu": "वट",
    "lat": "वटति",
    "gana": 1,
    "pada": "P",
    "quote": "\"वटस्य पत्रस्य पुटे शयानं बालं मुकुन्दं मनसा स्मरामि॥\" (बालमुकुन्दाष्टकम्) (माधवीयधातुवृत्तौ — \"वट वेष्टने भ्वादिः परस्मैपदी सेट् — वटति; वटः = न्यग्रोधवृक्षः, वटुः = ब्रह्मचारी\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Bālamukundāṣṭakam · Āyurveda · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to surround, encircle, or tie round (`वटति` — vaṭati, Gaṇa 1P seṭ), this root yields वटः (the sacred spreading Banyan tree — e.g. Akṣayavaṭa at Prayāga & Baby Kṛṣṇa resting on a banyan leaf `वटपत्रशायी`), वटी / वटिका (Āyurvedic herbal tablet/pill), and वटुः (young Vedic student).",
    "words": [
      [
        "वटः / वटवृक्षः",
        "sacred Banyan tree (e.g. वटपत्रशायी, अक्षयवटः)"
      ],
      [
        "वटी / वटिका",
        "Āyurvedic herbal pill/tablet · garden enclosure (वाटिका)"
      ],
      [
        "वटुः / वटुकः",
        "young brahmacārī student (e.g. वटुकभैरवः)"
      ]
    ]
  },
  {
    "dhatu": "वर",
    "lat": "वरयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"रामं वरयामास सीता स्वयम्बरे\" (वाल्मीकिरामायणे बालकाण्डे) (माधवीयधातुवृत्तौ — \"वर ईप्सायां चुरादिः कथादिः परस्मैपदी सेट् — वरयति; वरणं प्रार्थनं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the kathādi subgroup of Gaṇa 10P (`वरयति` — varayati, 'chooses as spouse, seeks eagerly, solicits a boon'; distinct from 5U `वृञ्` & 9A `वृङ्`), celebrated in epic svayaṁvara scenes (`वरयामास` — 'chose her groom').",
    "words": [
      [
        "वरयात्रा",
        "wedding procession of the bridegroom"
      ],
      [
        "वरितः / वरयिता",
        "chosen / suitor / wooer"
      ]
    ]
  },
  {
    "dhatu": "वल्क",
    "lat": "वल्कयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"जटावल्कलधारिणः\" (वाल्मीकिरामायणे अयोध्याकाण्डे) (माधवीयधातुवृत्तौ — \"वल्क परिभाषणे चुरादिः परस्मैपदी सेट् — वल्कयति; वल्कः / वल्कलम् = वृक्षत्वक्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10P (`वल्कयति` — valkayati, 'speaks, addresses'), and closely linked to वल्कः / वल्कलम् (tree-bark garment worn by forest ascetics, Śrī Rāma, Sītā, and Śakuntalā in Kālidāsa's drama).",
    "words": [
      [
        "वल्कः / वल्कलम्",
        "tree-bark / ascetic bark garment (Rāmāyaṇa & Abhijñānaśākuntalam)"
      ],
      [
        "वल्कनम्",
        "speaking / addressing"
      ]
    ]
  },
  {
    "dhatu": "वास",
    "lat": "वासयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"पुष्पगन्धेन वासयति वनम्\" (योगवासिष्ठे / वेदान्ते — \"वासनाक्षयः\") (माधवीयधातुवृत्तौ — \"वास उपसेवायां / गन्धने चुरादिः परस्मैपदी सेट् — वासयति; वासना = सूक्ष्मसंस्कारः सुगन्धश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Yoga Vāsiṣṭha · Vedānta Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10P (`वासयति` — vāsayati, 'perfumes, infuses with lingering fragrance, honors/serves'), this root yields one of the deepest psychological concepts of Yoga & Vedānta: वासना (vāsanā — literally the lingering subtle 'fragrance/imprint' of past desires and habits stored in the subconscious mind, `वासनाक्षयः`!).",
    "words": [
      [
        "वासना",
        "subtle subconscious impression/tendency ('lingering scent of past karmas')"
      ],
      [
        "सुवासः / सुवासितः",
        "sweet fragrance / pleasantly perfumed"
      ],
      [
        "अधिवासः / अधिवासनम्",
        "perfuming / preliminary sacred consecration rite before a temple festival"
      ]
    ]
  },
  {
    "dhatu": "वाशृ",
    "lat": "वाश्यते",
    "gana": 4,
    "pada": "A",
    "quote": "\"वाश्यते खगः प्रभाते\" (वाल्मीकिरामायणे / महाभारते) (माधवीयधातुवृत्तौ — \"वाशृ शब्दे दिवादिः आत्मनेपदी सेट् — वाश्यते; वाशितम् = पक्षिणां मधुरः शब्दः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 4A seṭ root meaning to cry, sing, low, or call out (of birds and animals: `वाश्यते` — vāśyate), yielding वाशितम् (the distinctive cry or song of birds) and वाशिता (female elephant / woman).",
    "words": [
      [
        "वाशितम्",
        "song or cry of birds and woodland creatures"
      ],
      [
        "वाशिता",
        "female elephant / beloved woman"
      ]
    ]
  },
  {
    "dhatu": "वीर",
    "lat": "वीरयते",
    "gana": 10,
    "pada": "A",
    "quote": "\"वीर्यं तेजः क्षमा धृतिः\" (श्रीमद्भगवद्गीता ११.४० — \"अनन्तवीर्यामितविक्रमस्त्वम्\") (माधवीयधातुवृत्तौ — \"वीर विक्रान्तौ चुरादिः आत्मनेपदी सेट् — वीरयते; वीरः = शूरः, वीर्यम् = सामर्थ्यं पराक्रमश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Nāṭyaśāstra · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10A (`वीरयते` — vīrayate, 'displays heroic valor, acts fearlessly'), this inspiring root gives वीरः (hero, warrior, and the Heroic Vīra-rasa in Nāṭyaśāstra), महावीरः (epithet of Hanumān and Tīrthaṅkara Mahāvīra), and वीर्यम् (vigor, potency, spiritual energy — Bhagavad Gītā 11.40 `अनन्तवीर्यः` & Śānti-mantra `सह वीर्यं करवावहै`!).",
    "words": [
      [
        "वीरः / महावीरः",
        "valiant hero / Vīra-rasa · Great Hero (Hanumān & Lord Mahāvīra)"
      ],
      [
        "वीर्यम्",
        "heroic vigor / spiritual potency (Gītā 11.40; सह वीर्यं करवावहै)"
      ],
      [
        "वीरत्वम् / वीरगतिः",
        "heroism · glorious martyrdom of a righteous warrior"
      ]
    ]
  },
  {
    "dhatu": "वेणृ",
    "lat": "वेणति / वेणते",
    "gana": 1,
    "pada": "U",
    "quote": "\"वेणुगीतम्\" (श्रीमद्भागवतम् १०.२१ — \"गोप्यः किमाचरदयं कुशलं स्म वेणुः\") (माधवीयधातुवृत्तौ — \"वेणृ गतिज्ञानचिन्तानिशामनवादित्रग्रहणेषु भ्वादिः उभयपदी सेट् — वेणति, वेणते; वेणुः = वंशी\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "A multifaceted Gaṇa 1U seṭ root meaning to play a musical instrument, perceive, reflect, or move (`वेणति / वेणते` — veṇati / veṇate), immortalized through वेणुः (bamboo flute — Śrī Kṛṣṇa's enchanting flute in Bhāgavatam 10.21 `वेणुगीतम्`), वेणुगोपालः, and वेणी (braided hair / sacred confluence `त्रिवेणी`).",
    "words": [
      [
        "वेणुः / वेणुगोपालः",
        "bamboo flute · Lord Kṛṣṇa playing the flute (Bhāgavatam 10.21)"
      ],
      [
        "वेणी / त्रिवेणी",
        "braided tress / stream · sacred triple river-confluence at Prayāgarāja (Gaṅgā-Yamunā-Sarasvatī)"
      ]
    ]
  },
  {
    "dhatu": "वेवीङ्",
    "lat": "वेवीते",
    "gana": 2,
    "pada": "A",
    "quote": "\"दीधीवेवीटाम्।\" (पाणिनीयसूत्रम् १.१.६ — \"दीधीङ्-वेवीङ्-धात्वोर्गुणवृद्धिनिषेधः; अदादिः छान्दसः आत्मनेपदी — वेवीते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The Vedic twin of `दीधीङ्` immortalized in Pāṇini's opening chapter (`दीधीवेवीटाम्` 1.1.6, blocking guṇa/vṛddhi: `वेवीते` — vevīte, 'moves swiftly, pervades, obtains, shines', originally intensive of `वी`), essential for every student of Aṣṭādhyāyī Adhyāya 1!",
    "words": [
      [
        "वेवीते",
        "pervades / speeds / shines (Vedic Adādi root cited in Pāṇini 1.1.6)"
      ],
      [
        "दीधीवेवीटाम्",
        "famous Pāṇinian sūtra (1.1.6) barring guṇa/vṛddhi for दीधीङ्, वेवीङ्, and इट्"
      ]
    ]
  },
  {
    "dhatu": "व्यच",
    "lat": "विचति",
    "gana": 6,
    "pada": "P",
    "quote": "\"विचति व्याजीकरणे / व्यचस्\" (पाणिनीयसूत्रे 'ग्रहिज्यावयिव्यधिवष्टिविचति...' ६.१.१६ सम्प्रसारणे विचति; तुदादिः परस्मैपदी सेट् — 'व्यच व्याजीकरणे')",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "Cited directly in Pāṇini 6.1.16 for undergoing samprasāraṇa (`य → इ` → `विचति`, 'deceives, encompasses, extends wide'; kta `विचितः`), attested in the Ṛgveda as व्यचस् (vast cosmic expanse) and उरुव्यचाः ('wide-expanding').",
    "words": [
      [
        "व्यचस् / उरुव्यचाः",
        "vast expanse / wide-encompassing (Vedic)"
      ],
      [
        "विचितः",
        "encompassed / deceived (samprasāraṇa by Pāṇini 6.1.16)"
      ]
    ]
  },
  {
    "dhatu": "व्यय",
    "lat": "व्ययति / व्यययति",
    "gana": 1,
    "pada": "U",
    "quote": "\"अविनाशि तु तद्विद्धि येन सर्वमिदं ततम्। विनाशमव्ययस्यास्य न कश्चित्कर्तुमर्हति॥\" (श्रीमद्भगवद्गीता २.१७) (माधवीयधातुवृत्तौ — \"व्यय गतौ भ्वादिः व्ययति/व्ययते; वित्तसमुत्सर्गे चुरादिः व्यययति; न व्येति इति अव्ययम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to spend, expend, dwindle, or pass away (`व्ययति/व्ययते` 1U, `व्यययति` 10P, seṭ). Gives व्ययः (expenditure/decay) and its glorious negation अव्ययः / अव्ययम् — both the Imperishable Self/Lord (Bhagavad Gītā 2.17, 4.1 `इमं... अव्ययम्`) AND Pāṇini's indeclinable Avyaya (`सदृशं त्रिषु लिङ्गेषु... यन्न व्येति तदव्ययम्`)!",
    "words": [
      [
        "अव्ययः / अव्ययम्",
        "imperishable / immutable Self (Gītā 2.17, 4.1) · indeclinable Sanskrit Avyaya"
      ],
      [
        "व्ययः / अपव्ययः",
        "expenditure / passing away · wasteful extravagance"
      ],
      [
        "व्ययितः / मितव्ययः",
        "spent / expended · frugal / wise moderation"
      ]
    ]
  },
  {
    "dhatu": "व्रीड",
    "lat": "व्रीड्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"व्रीड्यति लज्जते\" (माधवीयधातुवृत्तौ — \"व्रीड चोदने/लज्जायां दिवादिः परस्मैपदी सेट् — व्रीड्यति; व्रीडा = लज्जा ह्रीश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 4P seṭ root meaning to feel bashful, modest, or ashamed (`व्रीड्यति` — vrīḍyati), yielding व्रीडा (modesty, shyness, listed as a key vyabhicāri-bhāva in Bharata's Nāṭyaśāstra) and व्रीडितः (abashed/shy).",
    "words": [
      [
        "व्रीडा",
        "modesty / bashfulness / shyness (Nāṭyaśāstra bhāva)"
      ],
      [
        "व्रीडितः / निर्व्रीडः",
        "abashed / shy vs shameless"
      ]
    ]
  },
  {
    "dhatu": "शट",
    "lat": "शटति",
    "gana": 1,
    "pada": "P",
    "quote": "\"शटति रुजाविशरणगत्यवसादनेषु\" (माधवीयधातुवृत्तौ — \"शट रुजाविशरणगत्यवसादनेषु भ्वादिः परस्मैपदी सेट् — शटति; शाटः / शाटी = वस्त्रविशेषः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 1P seṭ root (`शटति` — śaṭati, 'splits, wears thin, moves, grows weary'), preserved in Pāṇinian lexicons alongside शाटः / शाटी / शाटिका (draped cloth garment — the direct Sanskrit ancestor of the Indian 'Sari' / साड़ी!).",
    "words": [
      [
        "शाटी / शाटिका",
        "draped garment / ancient Sanskrit ancestor of the 'Sari'"
      ],
      [
        "शटनम्",
        "splitting / wearing thin / growing weary"
      ]
    ]
  },
  {
    "dhatu": "शर्व",
    "lat": "शर्वति",
    "gana": 1,
    "pada": "P",
    "quote": "\"नमो भवाय च शर्वाय च\" (यजुर्वेदः श्रीरुद्रम्) (माधवीयधातुवृत्तौ — \"शर्व हिंसायां भ्वादिः परस्मैपदी सेट् — शर्वति; शर्वः = संहारकर्ता शिवः, शर्वाणी = पार्वती, शर्वरी = रात्रिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Yajurveda (Śrī Rudram) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to strike down evil or dissolve (`शर्वति` — śarvati, Gaṇa 1P seṭ), this sacred root yields शर्वः (one of the 8 Aṣṭamūrti Names of Lord Śiva revered in Śrī Rudram), शर्वाणी (Goddess Pārvatī), and शर्वरी (starlit night).",
    "words": [
      [
        "शर्वः",
        "Lord Śiva (one of the 8 Vedic Aṣṭamūrti Names in Śrī Rudram)"
      ],
      [
        "शर्वाणी",
        "Goddess Pārvatī (consort of Śarva)"
      ],
      [
        "शर्वरी",
        "night / starlit evening"
      ]
    ]
  },
  {
    "dhatu": "शान",
    "lat": "शीशांसति / शीशांसते",
    "gana": 1,
    "pada": "U",
    "quote": "\"शीशांसति शस्त्रम्\" (पाणिनीयसूत्रे 'मान्बधदान्शान्भ्यो दीर्घश्चाभ्यासस्य' ३.१.६ — तेजने नित्यं सन् दीर्घश्चाभ्यासस्य — शीशांसति, शीशांसते; भ्वादिः उभयपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "One of the four elite roots of Pāṇini 3.1.6 (alongside `मान/मीमांसते`, `बध/बीभत्सते`, and `दान/दीदांसते`) that obligatorily take desiderative san with a lengthened reduplicate: `शीशांसति` ('sharpens, whets, hones a blade or intellect'), yielding शाणः (whetstone / touchstone).",
    "words": [
      [
        "शीशांसति",
        "whets / sharpens finely (obligatory desiderative, Pāṇini 3.1.6)"
      ],
      [
        "शाणः / शाणोपलः",
        "whetstone / goldsmith's touchstone"
      ]
    ]
  },
  {
    "dhatu": "शिल",
    "lat": "शिलति",
    "gana": 6,
    "pada": "P",
    "quote": "\"शिलोञ्छवृत्तिः मुनीनाम्\" (महाभारते शान्तिपर्वणि / मनुस्मृतौ ४.५) (माधवीयधातुवृत्तौ — \"शिल उञ्छे तुदादिः परस्मैपदी सेट् — शिलति; शिलम् = कणिशसङ्ग्रहः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Manu Smṛti · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to glean single fallen ears of grain after harvest (`शिलति` — śilati, Gaṇa 6P seṭ), this austere root names शिलवृत्तिः / शिलोञ्छः (the purest, completely non-acquisitive livelihood of Vedic sages celebrated in Manu Smṛti 4.5 and the Mahābhārata's Mudgala-upākhyāna!).",
    "words": [
      [
        "शिलम् / शिलोञ्छवृत्तिः",
        "gleaning single fallen ears of grain (noblest sage livelihood, Manu 4.5)"
      ],
      [
        "शिला / शिलालेखः",
        "stone / rock slab · rock inscription (semantic kin)"
      ]
    ]
  },
  {
    "dhatu": "शिघि",
    "lat": "शिङ्घति",
    "gana": 1,
    "pada": "P",
    "quote": "\"पुष्पं शिङ्घति / उपशिङ्घति\" (माधवीयधातुवृत्तौ — \"शिघि आघ्राणे भ्वादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — शिङ्घति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), śigh[i] forms `शिङ्घति` (śiṅghati — 'smells, sniffs, inhales a fragrance'), the direct Sanskrit ancestor of Hindi 'sūṅghnā' (to smell)!",
    "words": [
      [
        "शिङ्घनम्",
        "smelling / sniffing a scent"
      ],
      [
        "शिङ्घितः",
        "smelled / sniffed"
      ]
    ]
  },
  {
    "dhatu": "शुन्ध",
    "lat": "शुन्धति / शुन्ध्यति",
    "gana": 1,
    "pada": "P",
    "quote": "\"शुन्धध्वं दैव्याय कर्मणे\" (यजुर्वेदे — शुद्धिप्रार्थना) (माधवीयधातुवृत्तौ — \"शुन्ध शुद्धौ भ्वादिः शुन्धति, दिवादिः शुन्ध्यति सेट्; शुन्धनं प्रक्षालनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Yajurveda · Mādhavīya Dhātuvṛtti",
    "trans": "A nasalized Vedic kin of `शुध` meaning to cleanse, purify, or become ritually spotless (`शुन्धति` 1P / `शुन्ध्यति` 4P), resounding in the Yajurvedic consecration mantra `शुन्धध्वं दैव्याय कर्मणे` ('Be purified for the divine rite!').",
    "words": [
      [
        "शुन्धनम्",
        "ritual purification / cleansing"
      ],
      [
        "शुन्ध्युः",
        "pure / bright / purifying fire or water (Vedic)"
      ]
    ]
  },
  {
    "dhatu": "शुल्ब",
    "lat": "शुल्बयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"दीर्घचतुरस्रस्याक्ष्णया रज्जुः पार्श्वमानी तिर्यङ्मानी च यत्पृथग्भूते कुरुतस्तदुभयं करोति।\" (बौधायनशुल्बसूत्रम् १.४८) (माधवीयधातुवृत्तौ — \"शुल्ब माने चुरादिः — शुल्बयति; शुल्बम् = मापनरज्जुः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Baudhāyana Śulbasūtra · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10P (`शुल्बयति` — śulbayati, 'measures precisely with a cord'), this scientific root gives शुल्बम् (measuring rope/cord) and names the शुल्बसूत्राणि (Śulbasūtras of Baudhāyana, Āpastamba, and Kātyāyana — ancient India's foundational treatises on geometry, altar architecture, and the diagonal theorem centuries before Pythagoras!).",
    "words": [
      [
        "शुल्बम्",
        "measuring cord / rope (also copper in Rasāyana)"
      ],
      [
        "शुल्बसूत्राणि",
        "ancient Vedic treatises of geometry & altar construction (Baudhāyana, Āpastamba)"
      ]
    ]
  },
  {
    "dhatu": "श्यैङ्",
    "lat": "श्यायते",
    "gana": 1,
    "pada": "A",
    "quote": "\"शीतोष्णसुखदुःखदाः\" (श्रीमद्भगवद्गीता २.१४) (पाणिनीयसूत्रे 'द्रवमूर्तिस्पर्शयोः श्यः' ६.१.२४ — स्पर्शे क्तप्रत्यये शीतः, मूर्तौ शीनः; भ्वादिः आत्मनेपदी अनिट् — श्यायते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1A root meaning to freeze, congeal, grow cool, or move (`श्यायते` — śyāyate). By Pāṇini 6.1.24, its kta-participle takes two classic forms: `शीतः` ('cold/cool to the touch' — Bhagavad Gītā 2.14 `शीतोष्णसुखदुःखदाः`) and `शीनः` ('congealed/frozen', e.g. `शीनं घृतम्`), yielding शीतलः (soothingly cool) and शैत्यम्.",
    "words": [
      [
        "शीतः / शीतलः",
        "cold / soothingly cool (Gītā 2.14, 6.7; Pāṇini 6.1.24)"
      ],
      [
        "शैत्यम् / शिशिरः",
        "coolness / winter chill · late-winter season (Śiśira)"
      ],
      [
        "शीनः",
        "congealed / frozen solid (Pāṇini 6.1.24)"
      ],
      [
        "शीतांशुः",
        "the cool-rayed Moon"
      ]
    ]
  },
  {
    "dhatu": "श्विता",
    "lat": "श्वेतते",
    "gana": 1,
    "pada": "A",
    "quote": "\"ततः श्वेतैर्हयैर्युक्ते महति स्यन्दने स्थितौ।\" (श्रीमद्भगवद्गीता १.१४) (माधवीयधातुवृत्तौ — \"श्विता वर्णे भ्वादिः आत्मनेपदी अनिट् — श्वेतते; 'पुषादिद्युताद्यृदितः' लुङि अश्वितत्; श्वेतः = शुक्लवर्णः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śvetāśvatara Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "A dyutādi Gaṇa 1A aniṭ root (`श्वेतते` — śvetate, 'is dazzling white, gleams brightly'; aṅ aorist `अश्वितत्`), yielding श्वेतः (pure radiant white — Bhagavad Gītā 1.14 `श्वेतैर्हयैः` Arjuna's white steeds), श्वेताश्वतरोपनिषत् (Śvetāśvatara Upaniṣad), and श्वेतद्वीपः (the transcendental White Island of Lord Nārāyaṇa).",
    "words": [
      [
        "श्वेतः / श्वेताम्बरः",
        "pure radiant white (Gītā 1.14) · clad in white"
      ],
      [
        "श्वेताश्वतरोपनिषत्",
        "major Upaniṣad bridging Sāṅkhya, Yoga, and Devotional Vedānta"
      ],
      [
        "श्वेतद्वीपः / श्वेतकमलम्",
        "transcendental White Island of Viṣṇu · white lotus (seat of Sarasvatī)"
      ]
    ]
  },
  {
    "dhatu": "सम",
    "lat": "समति / सामयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"समत्वं योग उच्यते॥\" (श्रीमद्भगवद्गीता २.४८) तथा च गीतायाम् ५.१८ — \"पण्डिताः समदर्शिनः॥\" (माधवीयधातुवृत्तौ — \"सम अवैकल्याम् भ्वादिः समति; चुरादौ वैकल्ये सामयति; समः = तुल्यः निर्विकारः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to be even, unperturbed, balanced, and free from confusion (`समति` 1P), this root anchors the signature definition of Karma Yoga in Bhagavad Gītā 2.48 (`समत्वं योग उच्यते` — 'Equanimity [samatvam] is called Yoga!') and Gītā 5.18 (`पण्डिताः समदर्शिनः` — 'The truly wise see the same Divine equally in all beings!').",
    "words": [
      [
        "समः / समत्वम्",
        "equal / balanced / equanimity (Gītā 2.48: समत्वं योग उच्यते)"
      ],
      [
        "समता / साम्यम्",
        "equality / equilibrium / harmony (Gītā 5.19: साम्ये स्थितं मनः)"
      ],
      [
        "समदर्शी",
        "sage beholding the Supreme equally in all beings (Gītā 5.18, 6.29)"
      ],
      [
        "समन्वयः",
        "harmonious synthesis (Brahma Sūtra 1.1.4: तत्तु समन्वयात्)"
      ]
    ]
  },
  {
    "dhatu": "सुख",
    "lat": "सुखयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"समदुःखसुखं धीरं सोऽमृतत्वाय कल्पते॥\" (श्रीमद्भगवद्गीता २.१५) तथा च उपनिषदि — \"सर्वे भवन्तु सुखिनः\" (माधवीयधातुवृत्तौ — \"सुख तत्क्रियायां चुरादिः कथादिः परस्मैपदी सेट् — सुखयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Universal Śānti Prayer · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the kathādi subgroup of Gaṇa 10P (`सुखयति` — sukhayati, 'makes happy, delights, comforts'), this root crowns India's universal benediction (`सर्वे भवन्तु सुखिनः` — 'May all beings be happy!') and Bhagavad Gītā 18.37 distinguishing fleeting pleasure from enduring sāttvic happiness (`सुखम्`).",
    "words": [
      [
        "सुखम्",
        "happiness / bliss / ease (Gītā 2.15, 18.37)"
      ],
      [
        "सुखी (सुखिन्)",
        "happy / joyful / contented (`सर्वे भवन्तु सुखिनः`)"
      ],
      [
        "सुखदः / सुखकरः",
        "bestowing happiness / pleasant / comforting"
      ]
    ]
  },
  {
    "dhatu": "सूच",
    "lat": "सूचयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"तत्त्वं सूचयति गुरुः\" (माधवीयधातुवृत्तौ — \"सूच पैशुन्ये / ज्ञापने चुरादिः परस्मैपदी सेट् — सूचयति; सूचना = निदर्शनं वृत्तान्तश्च, सूची = सीवनी अनुक्रमणिका च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10P (`सूचयति` — sūcayati, 'points out, indicates, reveals subtly, informs'), this clear verb yields सूचना (information/indication/notice), सूची (index/list/needle), सूचकः (indicator), and सूचितः (indicated/hinted).",
    "words": [
      [
        "सूचना",
        "information / indication / notification / subtle hint"
      ],
      [
        "सूची / विषयसूची",
        "index / catalog / table of contents / sewing needle"
      ],
      [
        "सूचकः / सूचितः",
        "indicator / signifier · indicated / suggested"
      ]
    ]
  },
  {
    "dhatu": "सूत्र",
    "lat": "सूत्रयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"अल्पाक्षरमसन्दिग्धं सारवद्विश्वतोमुखम्। अस्तोभमनवद्यं च सूत्रं सूत्रविदो विदुः॥\" (वायु/पद्मपुराणे सूत्रलक्षणम्) (माधवीयधातुवृत्तौ — \"सूत्र वेष्टने ग्रन्थने च चुरादिः कथादिः — सूत्रयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śāstra Tradition · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10P (`सूत्रयति` — sūtrayati, 'threads together, formulates concisely in aphorisms, orchestrates'), this root defines India's signature intellectual genre: सूत्रम् (an ultra-concise, crystal-clear aphorism — Pāṇini's Aṣṭādhyāyī, Brahma Sūtra, Yoga Sūtra) and सूत्रधारः (stage-director / Cosmic Orchestrator).",
    "words": [
      [
        "सूत्रम्",
        "concise philosophical/grammatical aphorism / thread (Gītā 7.7: सूत्रे मणिगणा इव)"
      ],
      [
        "सूत्रधारः",
        "stage director in Sanskrit drama / supreme Orchestrator"
      ],
      [
        "सूत्रकारः",
        "master composer of a Sūtra work (Pāṇini, Vyāsa, Patañjali, Gautama)"
      ]
    ]
  },
  {
    "dhatu": "स्तूप",
    "lat": "स्तूपयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"स्तूपयति समुच्छ्राये\" (माधवीयधातुवृत्तौ — \"स्तूप समुच्छ्राये चुरादिः परस्मैपदी सेट् — स्तूपयति; स्तूपः = शिखरं चैत्यं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Indian Architecture",
    "trans": "Belonging to Gaṇa 10P (`स्तूपयति` — stūpayati, 'piles high, erects a lofty mound or dome'), this root names स्तूपः (a sacred monumental dome/stūpa, e.g. Sāñcī Stūpa — also a Vedic top-knot/crest of fire in the Ṛgveda!).",
    "words": [
      [
        "स्तूपः",
        "sacred dome-shaped monument (Stūpa) / lofty pile / crest"
      ],
      [
        "स्तूपीकृतः",
        "heaped high into a mound"
      ]
    ]
  },
  {
    "dhatu": "ष्टिम",
    "lat": "स्तिम्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"स्तिमितनयनः\" (काव्येषु / नाटकेषु) (माधवीयधातुवृत्तौ — \"ष्टिम ष्टीम आर्द्रीभावे दिवादिः परस्मैपदी सेट् — स्तिम्यति; स्तिमितः = निश्चलः आर्द्रश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Classical Kāvya · Mādhavīya Dhātuvṛtti",
    "trans": "A षोपदेश Gaṇa 4P seṭ root meaning to become moist, still, calm, or entranced (`स्तिम्यति` — stimyati, paired with `तिम`!). Beloved in Kālidāsa and Bhavabhūti through स्तिमितः (still, motionless, hushed with wonder, or dewy-eyed).",
    "words": [
      [
        "स्तिमितः",
        "still / calm / hushed / fixed in wonder / moist"
      ],
      [
        "स्तैमित्यम्",
        "stillness / calm / stiffness or heaviness (Āyurveda)"
      ]
    ]
  },
  {
    "dhatu": "स्थग",
    "lat": "स्थगति / स्थगयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"स्थगयति संवृणोति\" (माधवीयधातुवृत्तौ — \"स्थग संवरणे भ्वादिः परस्मैपदी सेट् — स्थगति; णिचि स्थगयति; स्थगितः = संवृतः निवृत्तः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to cover over, conceal, halt, or suspend (`स्थगति` 1P / `स्थगयति` 10P, seṭ), yielding स्थगनम् (halting/postponement/adjournment) and स्थगितः (suspended/postponed/covered).",
    "words": [
      [
        "स्थगनम्",
        "halting / postponement / suspension / covering"
      ],
      [
        "स्थगितः",
        "suspended / halted / postponed / concealed"
      ]
    ]
  },
  {
    "dhatu": "स्थूल",
    "lat": "स्थूलयते",
    "gana": 10,
    "pada": "A",
    "quote": "\"स्थूलशरीरम् / स्थूलदृष्टिः\" (वेदान्तसारे — \"स्थूलसूक्ष्मकारणशरीराणि\") (माधवीयधातुवृत्तौ — \"स्थूल परिबृंहणे चुरादिः आत्मनेपदी सेट् — स्थूलयते; स्थूलः = विशालः प्रकटश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vedāntasāra · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10A (`स्थूलयते` — sthūlayate, 'grows large, stout, tangible, or gross'), this root provides the core Vedānta & Sāṅkhya contrast between स्थूलः (gross, physical, visible — `स्थूलशरीरम्`) and सूक्ष्मः (subtle, invisible — `सूक्ष्मशरीरम्`).",
    "words": [
      [
        "स्थूलः / स्थूलशरीरम्",
        "gross / tangible / bulky · the gross physical body (Vedānta)"
      ],
      [
        "स्थौल्यम् / स्थूलता",
        "bulkiness / obesity (Āyurveda) / grossness"
      ],
      [
        "स्थविष्ठः / स्थवीयान्",
        "stoutest / grosser (superlative/comparative of स्थूल, Pāṇini 6.4.156)"
      ]
    ]
  },
  {
    "dhatu": "स्नु",
    "lat": "स्नौति / प्रस्नुते",
    "gana": 2,
    "pada": "P",
    "quote": "\"पुत्रस्नेहेन प्रस्नुतपयोधरा\" (श्रीमद्भागवतम् १०.१३ — वात्सल्यलीला) (माधवीयधातुवृत्तौ — \"स्नु प्रस्रवणे अदादिः परस्मैपदी अनिट् — स्नौति, स्नुतः, स्नुवन्ति; प्रस्नवः = स्नेहात् क्षीरस्रावः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 2P root meaning to drip, trickle, or overflow tenderly (`स्नौति` — snauti; `प्रस्नुते`), celebrated across the Śrīmad Bhāgavatam and Rāmāyaṇa for maternal vātsalya-love (`प्रस्नवः` — milk overflowing spontaneously from a mother's heart upon seeing her child!).",
    "words": [
      [
        "प्रस्नवः / स्नवः",
        "tender overflowing (especially of maternal milk out of love)"
      ],
      [
        "प्रस्नुतः",
        "overflowing / streaming tenderly (Bhāgavatam 10.13)"
      ]
    ]
  },
  {
    "dhatu": "ष्णुह",
    "lat": "स्नुह्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"स्नुह्यति उद्गिरणे\" (पाणिनीयसूत्रे 'रधादिभ्यश्च' ७.२.४५ वेट् + 'वा द्रुहमुहष्णुहष्णिहाम्' ८.२.३३ — क्तप्रत्यये स्नुग्धः / स्नूढः; दिवादिः परस्मैपदी — स्नुह्यति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "One of the four famous roots cited together in Pāṇini 8.2.33 (`वा द्रुहमुहष्णुहष्णिहाम्`, giving dual kta forms `स्नुग्धः / स्नूढः`) and a Radhādi Veṭ root (7.2.45): `स्नुह्यति` (snuhyati — 'emits, disgorges, secretes sap'), naming the medicinal Āyurvedic latex plant स्नुही (Euphorbia neriifolia).",
    "words": [
      [
        "स्नुग्धः / स्नूढः",
        "disgorged / emitted (dual kta by Pāṇini 8.2.33)"
      ],
      [
        "स्नुही",
        "medicinal milky-sap shrub in Āyurveda (Caraka Saṁhitā)"
      ]
    ]
  },
  {
    "dhatu": "ष्पश",
    "lat": "स्पशति / स्पशते",
    "gana": 1,
    "pada": "U",
    "quote": "\"स्पष्टं वदति / स्पशः\" (अर्थशास्त्रे ऋग्वेदे च — \"वरुणस्य स्पशः\") (माधवीयधातुवृत्तौ — \"ष्पश बाधनस्पर्शनयोः भ्वादिः उभयपदी अनिट् — स्पशति, स्पशते; स्पष्टः = व्यक्तः सुबोधः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Arthaśāstra · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1U षोपदेश root (`स्पशति / स्पशते` — 'beholds keenly, spies, checks, grasps', cognate with Latin specere and English 'inspect'!). Yields the indispensable word स्पष्टः (crystal-clear, evident, unmistakable) and स्पशः (all-seeing Vedic watchman of Varuṇa / royal intelligence agent in Kauṭilya's Arthaśāstra).",
    "words": [
      [
        "स्पष्टः / सुस्पष्टः / स्पष्टीकरणम्",
        "crystal-clear / evident / lucid · clarification"
      ],
      [
        "अस्पष्टः",
        "vague / indistinct / obscure"
      ],
      [
        "स्पशः",
        "watchman / celestial observer of Varuṇa (Ṛgveda) / royal spy (Arthaśāstra)"
      ]
    ]
  },
  {
    "dhatu": "टुस्फुर्जा",
    "lat": "स्फूर्जति",
    "gana": 1,
    "pada": "P",
    "quote": "\"स्फूर्जति मेघो वज्रनिर्घोषेण\" (पाणिनीयसूत्रे 'ट्वितोऽथुच्' ३.३.८९ — स्फूर्जथुः; भ्वादिः परस्मैपदी सेट् — स्फूर्जति; विस्फूर्जितम् = महाप्रभावः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Marked with initial टु ([ṭu] → `स्फूर्जथुः` 'thunderclap'), this dynamic Gaṇa 1P seṭ root `स्फूर्जति` (sphūrjati — 'booms like thunder, bursts forth mightily, blazes with energy') gives विस्फूर्जितम् (mighty surging display of power or genius) and विस्फूर्जत् (thundering/flashing forth).",
    "words": [
      [
        "स्फूर्जथुः",
        "thunderclap / crashing roar ([ṭu] → -अथु, Pāṇini 3.3.89)"
      ],
      [
        "विस्फूर्जितम्",
        "mighty bursting forth / majestic display of prowess or brilliance"
      ]
    ]
  },
  {
    "dhatu": "हठ",
    "lat": "हठति",
    "gana": 1,
    "pada": "P",
    "quote": "\"हठयोगप्रदीपिका\" (स्वात्मारामः १.१ — \"केवलं राजयोगाय हठविद्योपदिश्यते\") (माधवीयधातुवृत्तौ — \"हठ प्लुतिशठत्वयोः बलात्कारे च भ्वादिः परस्मैपदी सेट् — हठति; हठः = दृढनिग्रहः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Haṭhayogapradīpikā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to act with resolute force, persist steadfastly, or leap (`हठति` — haṭhati, Gaṇa 1P seṭ), this root names हठयोगः (Haṭha Yoga — the forceful, disciplined mastery of prāṇa and body preparing the ladder to Rāja Yoga, Haṭhayogapradīpikā 1.1; also esoteric `ह` sun + `ठ` moon) and हठात् (suddenly/forcibly).",
    "words": [
      [
        "हठयोगः",
        "Haṭha Yoga — disciplined mastery of body and prāṇa (Haṭhayogapradīpikā)"
      ],
      [
        "हठः / हठी",
        "resolute persistence / obstinate insistence · determined or stubborn"
      ],
      [
        "हठात्",
        "forcibly / suddenly / unexpectedly (Avyaya)"
      ]
    ]
  },
  {
    "dhatu": "हम्म",
    "lat": "हम्मति",
    "gana": 1,
    "pada": "P",
    "quote": "\"हम्मति गच्छति\" (माधवीयधातुवृत्तौ — \"हम्म गतौ भ्वादिः परस्मैपदी सेट् — हम्मति; हर्म्यम् = प्रासादः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇinian Vyākaraṇa · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 1P seṭ motion root (`हम्मति` — hammati, 'goes, walks, marches'), frequently cited in Pāṇinian commentary (`अनिदिताम्` / nasal retention rules) because its double `म्म` stays intact across conjugations.",
    "words": [
      [
        "हम्मनम्",
        "going / walking / marching"
      ],
      [
        "हम्मितः",
        "gone / traversed"
      ]
    ]
  },
  {
    "dhatu": "हल",
    "lat": "हलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"हलति कृषति भूमिम्\" (श्रीमद्भागवते — \"हलधरः / हलायुधः बलरामः\") (माधवीयधातुवृत्तौ — \"हल विलेखने भ्वादिः परस्मैपदी सेट् — हलति; हलम् = लाङ्गलम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to plough or furrow the fertile earth (`हलति` — halati, Gaṇa 1P seṭ), this agricultural root yields हलम् (plough), हलायुधः / हलधरः (Lord Balarāma, wielding the sacred plough!), and हली (farmer/ploughman).",
    "words": [
      [
        "हलम् / हलः",
        "plough / furrow"
      ],
      [
        "हलधरः / हलायुधः",
        "Lord Balarāma ('Bearer of the Plough')"
      ],
      [
        "हली (हलिन्)",
        "ploughman / cultivator / Lord Balarāma"
      ]
    ]
  },
  {
    "dhatu": "हिडि",
    "lat": "हिण्डते",
    "gana": 1,
    "pada": "A",
    "quote": "\"हिण्डते भ्रमति वने\" (माधवीयधातुवृत्तौ — \"हिडि गत्यनादरयोः भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — हिण्डते; हिण्डोला = दोला रागविशेषश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Classical Music & Kāvya · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), hiḍ[i] forms `हिण्डते` (hiṇḍate — 'roams freely, wanders about, disregards'), yielding हिण्डनम् (wandering) and हिण्डोलः / हिण्डोला (ornate swing & the celebrated Indian classical Rāga Hiṇḍola!).",
    "words": [
      [
        "हिण्डोलः / हिण्डोला",
        "festive swing · celebrated classical Indian Rāga Hiṇḍola"
      ],
      [
        "हिण्डनम्",
        "roaming freely / wandering about"
      ]
    ]
  },
  {
    "dhatu": "हेडृ",
    "lat": "हेडते",
    "gana": 1,
    "pada": "A",
    "quote": "\"हेलया तरति सागरम्\" (काव्येषु / स्तोत्रेषु) (माधवीयधातुवृत्तौ — \"हेडृ अनादरे भ्वादिः आत्मनेपदी सेट् — हेडते; पाठान्तरे होडृ / हेलृ; हेला = अनायासः लीला च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Classical Kāvya & Stotra Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to treat lightly, sport effortlessly, or disregard (`हेडते` — heḍate, Gaṇa 1A seṭ, also `हेलते`), giving the radiant classical word हेला (effortless grace, playful ease — famously in `हेलया` 'effortlessly, as if in mere play' and `अवहेलना` 'disregard/contempt').",
    "words": [
      [
        "हेला / हेलया",
        "effortless grace / playful ease · effortlessly / with utter ease"
      ],
      [
        "अवहेलना / अवहेलनम्",
        "disregard / slighting / contempt"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "रङ्ग": "रगि",
    "रम्ब": "रबि",
    "रंह": "रहि",
    "रास": "रासृ",
    "रिङ्ग": "रिगि",
    "रिखि": "रिगि",
    "लम्ब": "लबि",
    "लाघ": "लाघृ",
    "लाञ्छ": "लाञ्छि",
    "वकि": "वक्र",
    "वाश": "वाशृ",
    "वेण": "वेणृ",
    "वेवी": "वेवीङ्",
    "शिङ्घ": "शिघि",
    "श्यै": "श्यैङ्",
    "श्वित": "श्विता",
    "श्वेत": "श्विता",
    "स्तिम": "ष्टिम",
    "स्नुह": "ष्णुह",
    "स्पश": "ष्पश",
    "स्फुर्ज": "टुस्फुर्जा",
    "स्फूर्ज": "टुस्फुर्जा",
    "हिण्ड": "हिडि",
    "हेड": "हेडृ",
    "हेलृ": "हेडृ",
}

NO_PREFIX_STRIP = {"डुल", "टुबि"}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_26_sweep2_ya_ha.py")


def strip_it(s: str) -> str:
    """Strip Pāṇinian it-markers while preserving internal viramas, palatal श, and vowel lengths."""
    s = (s or "").strip()
    s = ALIAS_MAP.get(s, s)
    s = re.sub(r"\s*\([^)]*\)", "", s).strip()
    if s not in NO_PREFIX_STRIP:
        s = re.sub(r"^(?:टुओ|टु|डु|ञि|ओ|ई)(?=[क-ह])", "", s)
    s = re.sub(r"(?:िर्|िङ्|ऊष्|ूष्|उष्|ुष्|ष्|ञ्|ङ्|ण्|क्|प्|ट्|ॢ)$", "", s)
    s = re.sub(r"्$", "", s)
    if s.startswith("ष्ठ"):
        s = "स्थ" + s[3:]
    elif s.startswith("ष्ट"):
        s = "स्त" + s[3:]
    elif s.startswith("ष्ण"):
        s = "स्न" + s[3:]
    elif s.startswith("ष्प"):
        s = "स्प" + s[3:]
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
    (bdir / "batch_26_sweep2_ya_ha.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v26";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 26 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 26 (Sweep 2 · ya -> ha): enrich 55 high-impact Dhatus with Dhatuvrtti, Sastra quotes & 134 derived words"')
    print("  git push")


if __name__ == "__main__":
    main()
