#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 18 Alphabetical Enrichment (न → प्लुष · Completing न–प)
=========================================================================
Enriches 54 core Pāṇinian dhātus covering the entire न–प section
(नक्क → प्लुष, including टुनदि, डुपचष्, पा 1P & 2P, पूङ् & पूञ्, प्रीङ् & प्रीञ्,
पृङ् & पॄ 3P/9P, ओप्यायी, प्रच्छ, प्रथ, प्लुङ्) with Mādhavīya Dhātuvṛtti, Pāṇini
Aṣṭādhyāyī, Bhagavad Gītā, Śrīmad Bhāgavatam, Vālmīki Rāmāyaṇa, Mahābhārata,
Upaniṣads, Ṛgveda, Manu Smṛti, and Raghuvaṁśa citations plus 186
intricate derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Homonym-safe & vowel-length-safe matching (keeps पा 1P != पा 2P, पूङ् 1A != पूञ् 9U,
  प्रीङ् 4A != प्रीञ् 9U, पुष 4P != पुष 9P, पृङ् 6A != पॄ 3P != पॄ 9P, डुपचष् 1U != पचि 10P).
- Archives batch to batches/batch_18_na_pa.json.
- Bumps sw.js cache to sastrasvam-v18.

Usage (inside C:\sastrasvam):
  py .\apply_batch_18_na_pa.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "नक्क",
    "lat": "नक्कयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"नक्कयति नाशयति\" (माधवीयधातुवृत्तौ — \"नक्क नाशने चुरादिः परस्मैपदी सेट् — नक्कयति; नक्रः = मकरः, नक्तम् = रात्रिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 10 (Curādi) root meaning to destroy or cause to perish (नक्कयति — nakkayati), recorded in Pāṇini's Curādi-gaṇa alongside धक्क (dhakkayati).",
    "words": [
      [
        "नक्कनम्",
        "destroying / annihilating"
      ],
      [
        "नक्कितः",
        "destroyed / ruined"
      ]
    ]
  },
  {
    "dhatu": "नख",
    "lat": "नखति",
    "gana": 1,
    "pada": "P",
    "quote": "\"नखति गच्छति\" (माधवीयधातुवृत्तौ — \"नख नखि गतौ भ्वादिः परस्मैपदी सेट् — नखति, इदिति नङ्खति; नखः = कररुहः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A true dental-न Bhvādi root meaning to move or go (नखति / नङ्खति — nakhati / naṅkhati), associated in classical lexicons with नखः / नखरः (fingernail / claw, e.g. Lord Narasiṁha's thunderbolt nails).",
    "words": [
      [
        "नखः / नखरः",
        "fingernail / claw (e.g. वज्रनखः)"
      ],
      [
        "नखायुधः",
        "lion or tiger ('whose weapon is its claws')"
      ]
    ]
  },
  {
    "dhatu": "टुनदि",
    "lat": "नन्दति",
    "gana": 1,
    "pada": "P",
    "quote": "\"नन्दति आनन्दं भजते\" (ब्रह्मसंहिता ५.१ — \"ईश्वरः परमः कृष्णः सच्चिदानन्दविग्रहः\") तथा च तैत्तिरीयोपनिषदि ३.६.१ — \"आनन्दो ब्रह्मेति व्यजानात्।\" (माधवीयधातुवृत्तौ — \"टुनदि समृद्धौ भ्वादिः; इदित्त्वान्नुमागमः — नन्दति; ट्वितोऽथुच् नन्दथुः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Taittirīya Upaniṣad · Brahma Saṁhitā · Mādhavīya Dhātuvṛtti",
    "trans": "Marked with both initial टु ([ṭu] → नन्दथुः) and final इ (idit → nasal insertion), टुनदि forms नन्दति (nandati — rejoices, thrives, delights). Yields आनन्दः (transcendental Bliss — Taittirīya Upaniṣad 3.6.1 `आनन्दो ब्रह्मेति`), नन्दः (Kṛṣṇa's foster-father), नन्दनः (son/delighter), and अभिनन्दनम् (warm greeting).",
    "words": [
      [
        "आनन्दः",
        "transcendental bliss / supreme joy (Sat-Cit-Ānanda)"
      ],
      [
        "नन्दनः",
        "son / delighter / Indra's celestial garden (Nandana-vana)"
      ],
      [
        "अभिनन्दनम्",
        "felicitation / warm welcome / rejoicing"
      ],
      [
        "नन्दथुः",
        "joy / happiness ([ṭu] → -अथु, Pāṇini 3.3.89)"
      ],
      [
        "नन्दी",
        "Lord Śiva's sacred bull attendant (Nandikeśvara)"
      ]
    ]
  },
  {
    "dhatu": "नर्द",
    "lat": "नर्दति",
    "gana": 1,
    "pada": "P",
    "quote": "\"नर्दति सिंहो वने / मेघो नर्दति\" (वाल्मीकिरामायणे युद्धकाण्डे महाभारते च) (माधवीयधातुवृत्तौ — \"नर्द शब्दे भ्वादिः परस्मैपदी सेट् — नर्दति; नर्दनं सिंहगर्जनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to roar, bellow, or thunder fiercely (नर्दति — nardati, Gaṇa 1P seṭ; true dental न because of internal र्), used across epic battle scenes for the roar of lions, elephants, and mighty warriors.",
    "words": [
      [
        "नर्दनम् / नर्दितम्",
        "roaring / bellowing / battle-shout"
      ],
      [
        "विनर्दनम्",
        "loud roaring / thundering"
      ],
      [
        "नर्दत्",
        "roaring / bellowing (śatṛ participle)"
      ]
    ]
  },
  {
    "dhatu": "नाधृ",
    "lat": "नाधते",
    "gana": 1,
    "pada": "A",
    "quote": "\"नाधते याचते आशिषं वा आशास्ते\" (पाणिनीयसूत्रे 'आशिषि नाथः' २.३.५५ — \"सर्पिषो नाथते\" इति षष्ठीविभक्तिः; भ्वादिः आत्मनेपदी सेट् — नाधते / नाथते; नाथः = स्वामी रक्षकः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Paired with नाथृ (`नाधृ नाथृ याच्ञोपतापैश्वर्याशीःषु` — 'begs, blesses, has mastery, or suffers'), this Gaṇa 1A root governs the Genitive case in the sense of wishing/blessing (Pāṇini 2.3.55). Gives the beloved Sanskrit title नाथः (Lord, Master, Protector — e.g. जगन्नाथः, विश्वनाथः, बदरीनाथः) and अनाथः (helpless/orphan).",
    "words": [
      [
        "नाथः",
        "Lord / Master / Protector (e.g. जगन्नाथः, द्वारकानाथः, विश्वनाथः)"
      ],
      [
        "अनाथः / सनाथः",
        "helpless or orphaned vs protected by a Lord"
      ],
      [
        "नाधनम् / नाथनम्",
        "beseeching / seeking refuge or blessing"
      ]
    ]
  },
  {
    "dhatu": "निवास",
    "lat": "निवासयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"वासं करोति / निवासयति\" (श्रीमद्भगवद्गीता ९.१८ — \"गतिर्भर्ता प्रभुः साक्षी निवासः शरणं सुहृत्\") (माधवीयधातुवृत्तौ — \"निवास आच्छादने चुरादिः कथादिः — निवासयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Listed in the kathādi subgroup of Gaṇa 10 (`निवासयति` — 'clothes, covers, houses, causes to dwell'), closely linked to नि + वस (`निवसति`); in Bhagavad Gītā 9.18, Lord Kṛṣṇa declares Himself to be the supreme abode/dwelling (nivāsaḥ) of all beings.",
    "words": [
      [
        "निवासः",
        "abode / dwelling / residence (Gītā 9.18; श्रीनिवासः)"
      ],
      [
        "निवासी",
        "resident / dweller (e.g. वृन्दावननिवासी)"
      ],
      [
        "निवासनम्",
        "housing / clothing / sheltering"
      ]
    ]
  },
  {
    "dhatu": "नृती",
    "lat": "नृत्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"नृत्यति कृष्णो रासमण्डले\" (श्रीमद्भागवतम् १०.३३ — रासलीला) (माधवीयधातुवृत्तौ — \"नृती गात्रविक्षेपे दिवादिः परस्मैपदी सेट् — नृत्यति; लृटि नर्तिष्यति / नर्त्स्यति ७.२.५७\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to dance rhythmically or express with graceful bodily movement (नृत्यति — nṛtyati, Gaṇa 4P seṭ; optional iṭ in Lṛṭ by Pāṇini 7.2.57 → नर्तिष्यति / नर्त्स्यति). Celebrated in Lord Śiva's Tāṇḍava and Śrī Kṛṣṇa's Rāsa-nṛtya (Bhāgavatam 10.33).",
    "words": [
      [
        "नृत्यम् / नृत्तम्",
        "expressive classical dance (with abhinaya) vs pure rhythmic dance (Nāṭyaśāstra)"
      ],
      [
        "नर्तकः / नर्तकी",
        "dancer (male / female)"
      ],
      [
        "नर्तनम्",
        "dancing / graceful rhythmic motion"
      ],
      [
        "नर्तितः",
        "danced / caused to dance"
      ]
    ]
  },
  {
    "dhatu": "डुपचष्",
    "lat": "पचति / पचते",
    "gana": 1,
    "pada": "U",
    "quote": "\"अहं वैश्वानरो भूत्वा प्राणिनां देहमाश्रितः। प्राणापानसमायुक्तः पचाम्यन्नं चतुर्विधम्॥\" (श्रीमद्भगवद्गीता १५.१४) (पाणिनीयसूत्रे 'पचो वः' ८.२.५२ इति क्तप्रत्यये पक्वः; 'ड्वितः क्त्रिः' ३.३.८८ — पक्त्रिमम्; भ्वादिः उभयपदी अनिट् — पचति, पचते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A classic Pāṇinian Ubhayapada model root (पचति 'cooks for others' vs पचते 'cooks for oneself'; kta पक्वः by Pāṇini 8.2.52; [ḍu] → पक्त्रिमम् 'ripened/cooked'). Immortalized in Bhagavad Gītā 15.14: 'Becoming the digestive fire Vaiśvānara within living beings, I digest (pacāmi) the four kinds of food!'",
    "words": [
      [
        "पाकः / पाकशाला",
        "cooking / digestion / ripening / kitchen"
      ],
      [
        "पक्वः / अपक्वः",
        "cooked / ripe / spiritually mature vs raw / immature (Pāṇini 8.2.52)"
      ],
      [
        "परिपाकः / विपाकः",
        "full maturation / karmic fruition (Yoga Sūtra 2.13)"
      ],
      [
        "पचनम् / पाचनम्",
        "cooking / digestive process (Āyurveda)"
      ],
      [
        "पक्त्रिमम्",
        "cooked / artificially ripened ([ḍu] → -त्रिम, Pāṇini 3.3.88)"
      ]
    ]
  },
  {
    "dhatu": "पचि",
    "lat": "पञ्चयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"प्रपञ्चयति शास्त्रार्थम्\" (माधवीयधातुवृत्तौ — \"पचि व्यक्तीकरणे चुरादिः; इदित्त्वान्नुमागमः — पञ्चयति; प्रपूर्वः प्रपञ्चयति = विस्तारयति; प्रपञ्चः = जगत् विस्तारश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Māṇḍūkya Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), pac[i] in Gaṇa 10 forms पञ्चयति / प्रपञ्चयति ('expands, elaborates, manifests clearly'). Yields the towering Vedāntic word प्रपञ्चः (the manifested universe / fivefold cosmic expansion — Māṇḍūkya Upaniṣad 7 `प्रपञ्चोपशमम्`).",
    "words": [
      [
        "प्रपञ्चः",
        "the manifested phenomenal universe / elaborate expanse (Māṇḍūkya 7)"
      ],
      [
        "प्रपञ्चनम्",
        "detailed elaboration / exposition"
      ],
      [
        "निष्प्रपञ्चः",
        "transcending the manifested world (epithet of Brahman)"
      ]
    ]
  },
  {
    "dhatu": "पट",
    "lat": "पटति / पाटयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"पटति गच्छति / पाटयति भिनत्ति\" (माधवीयधातुवृत्तौ — \"पट गतौ भ्वादिः सेट् — पटति; चुरादौ वेष्टने पटयति / भाषार्थे पाटयति; पटः = वस्त्रम्, पटुः = निपुणः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "In Gaṇa 1P (`पटति` — 'moves, goes') and Gaṇa 10P (`पाटयति` — 'splits, tears open' / `पटयति` — 'wraps, weaves'), this root yields पटः (woven cloth/canvas, famous in Vedānta's `तन्तुपटन्यायः`), पटलम् (layer/chapter/veil), and पटुः (clever, sharp, eloquent).",
    "words": [
      [
        "पटः / पटम्",
        "woven cloth / painted canvas / screen (e.g. चित्रपटम्)"
      ],
      [
        "पटुः / पटुता",
        "clever / skillful / eloquent / sharpness"
      ],
      [
        "पटलम्",
        "layer / film / chapter of a treatise / eyelid"
      ],
      [
        "उत्पाटनम्",
        "uprooting / tearing out (from 10P पाटयति)"
      ]
    ]
  },
  {
    "dhatu": "पठ",
    "lat": "पठति",
    "gana": 1,
    "pada": "P",
    "quote": "\"पठति वेदं ब्रह्मचारी\" (माधवीयधातुवृत्तौ — \"पठ व्यक्तायां वाचि भ्वादिः परस्मैपदी सेट् — पठति; पठनम् = अध्ययनम्; पाठः = स्वाध्यायः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Educational Tradition",
    "trans": "The universal Sanskrit verb for reading aloud, reciting scripture, or studying (पठति — paṭhati, Gaṇa 1P seṭ; causative पाठयति 'teaches'). Gives पाठः (lesson / Vedic recitation), पाठशाला (school), पठनम् (reading), and पाठ्यपुस्तकम् (textbook).",
    "words": [
      [
        "पाठः / पठनम्",
        "lesson / sacred recitation (e.g. शान्तिपाठः) / reading"
      ],
      [
        "पाठशाला",
        "traditional school / Gurukula"
      ],
      [
        "पाठकः / अध्यापकः",
        "reader / reciter / teacher"
      ],
      [
        "पठितः / अपठितः",
        "read / studied vs unread"
      ]
    ]
  },
  {
    "dhatu": "पण",
    "lat": "पणायति / पणते",
    "gana": 1,
    "pada": "A",
    "quote": "\"पणते व्यवहरति / पणायति स्तौति\" (पाणिनीयसूत्रे 'गुपूधूपविच्छिपणपनिभ्य आयः' ३.१.२८ — स्तुतौ पणायति, व्यवहारे तु पणते; भ्वादिः आत्मनेपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Arthaśāstra · Mādhavīya Dhātuvṛtti",
    "trans": "A dual-sense Gaṇa 1 root: in the sense of trading/bargaining/wagering it conjugates as पणते (paṇate), while in the sense of praising it takes -आय by Pāṇini 3.1.28 (`पणायति`). Yields पणः (wager, stake, ancient silver coin, trade), विपणिः (market), and पण्यम् (merchandise/commodity).",
    "words": [
      [
        "पणः",
        "wager / stake / ancient silver currency / business transaction"
      ],
      [
        "विपणिः / आपणः",
        "marketplace / bazaar / shop"
      ],
      [
        "पण्यम्",
        "merchandise / tradable goods (Arthaśāstra: पण्याध्यक्षः)"
      ],
      [
        "विपणनम्",
        "marketing / selling / trade"
      ]
    ]
  },
  {
    "dhatu": "पतॢ",
    "lat": "पतति",
    "gana": 1,
    "pada": "P",
    "quote": "\"प्रणिपातेन परिप्रश्नेन सेवया।\" (श्रीमद्भगवद्गीता ४.३४) तथा च गीतायाम् १६.१६ — \"पतन्ति नरकेऽशुचौ।\" (पाणिनीयसूत्रे 'पतः पुम्' ७.४.१९ इति लुङि अपप्तत्; भ्वादिः परस्मैपदी सेट् — पतति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "Meaning to fall, descend, fly, or prostrate oneself (पतति — patati, Gaṇa 1P seṭ; famous irregular aorist अपप्तत् by Pāṇini 7.4.19). Shines in Bhagavad Gītā 4.34 (`प्रणिपातेन` — 'through humble prostration') and gives पतङ्गः (bird/moth/sun), पत्रम् (leaf/wing), and निपातः (grammatical indeclinable particle).",
    "words": [
      [
        "पतनम्",
        "falling / downfall / moral decline"
      ],
      [
        "प्रणिपातः / साष्टाङ्गप्रणिपातः",
        "humble prostration before a Guru or deity (Gītā 4.34)"
      ],
      [
        "पतङ्गः",
        "moth / bird / the Sun (Gītā 11.29)"
      ],
      [
        "पत्रम्",
        "leaf / petal / wing / letter (Gītā 9.26: पत्रं पुष्पं फलं तोयम्)"
      ],
      [
        "निपातः",
        "falling down / indeclinable particle in Pāṇini (1.4.56)"
      ]
    ]
  },
  {
    "dhatu": "पद",
    "lat": "पद्यते",
    "gana": 4,
    "pada": "A",
    "quote": "\"मामेव ये प्रपद्यन्ते मायामेतां तरन्ति ते।\" (श्रीमद्भगवद्गीता ७.१४) तथा च गीतायाम् ४.११ — \"ये यथा मां प्रपद्यन्ते तांस्तथैव भजाम्यहम्।\" (माधवीयधातुवृत्तौ — \"पद गतौ दिवादिः आत्मनेपदी अनिट् — पद्यते; प्रपद्यते = शरणं गच्छति; क्तप्रत्यये पन्नः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 4A root meaning to step, attain, approach, or arise (पद्यते — padyate; kta पन्नः). With prefixes it forms the backbone of Sanskrit theology and grammar: प्रपद्यते (surrenders unto the Lord — Gītā 4.11, 7.14), उत्पद्यते (arises), सम्पद्यते (succeeds/becomes), आपद्यते (falls into calamity), and पदम् (inflected word / sacred foot / supreme abode).",
    "words": [
      [
        "पदम्",
        "foot / step / inflected Sanskrit word (Pāṇini 1.4.14) / supreme abode (तद्विष्णोः परमं पदम्)"
      ],
      [
        "प्रपत्तिः / प्रपन्नः",
        "complete surrender to the Lord / surrendered devotee (Gītā 2.7, 7.14)"
      ],
      [
        "सम्पद् / आपद् / विपद्",
        "divine wealth/virtue (Gītā 16.5) vs calamity/misfortune"
      ],
      [
        "उत्पत्तिः / निष्पत्तिः",
        "origin / birth / production · accomplishment"
      ],
      [
        "पादः",
        "foot / quarter of a verse (śloka-pāda)"
      ]
    ]
  },
  {
    "dhatu": "पन",
    "lat": "पनायति / पनते",
    "gana": 1,
    "pada": "A",
    "quote": "\"पनायति स्तौति देवान्\" (पाणिनीयसूत्रे 'गुपूधूपविच्छिपणपनिभ्य आयः' ३.१.२८ — पनायति; स्तुतौ भ्वादिः सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "Taking -आय by Pāṇini 3.1.28 (`पनायति` — panāyati, 'praises, admires, marvels at'), this Vedic and Pāṇinian root appears in Ṛgvedic hymns as पनस्युः ('praiseworthy/glorious') and पनाय्यः ('admirable').",
    "words": [
      [
        "पनाय्यः / पनस्युः",
        "praiseworthy / admirable / glorious (Vedic)"
      ],
      [
        "पनायनम्",
        "praising / admiring"
      ]
    ]
  },
  {
    "dhatu": "पय",
    "lat": "पयते",
    "gana": 1,
    "pada": "A",
    "quote": "\"पयते गच्छति\" (माधवीयधातुवृत्तौ — \"पय गतौ भ्वादिः आत्मनेपदी सेट् — पयते; पयः = क्षीरं जलञ्च, यत् प्रवहति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to go, flow, or move (पयते — payate, Gaṇa 1A seṭ), this root is traditionally linked to पयः / पयस् (milk or flowing water — famous in `गां दोग्धि पयः`) and पयोदः / पयोधिः (cloud / ocean).",
    "words": [
      [
        "पयः / पयस्",
        "milk / water / vital fluid"
      ],
      [
        "पयोदः / पयोधरः",
        "rain-cloud ('water-giver')"
      ],
      [
        "पयोधिः / पयोनिधिः",
        "ocean ('storehouse of waters')"
      ]
    ]
  },
  {
    "dhatu": "पल",
    "lat": "पलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"पलति गच्छति\" (माधवीयधातुवृत्तौ — \"पल गतौ भ्वादिः परस्मैपदी सेट् — पलति; पलम् = समयमानं तोलमानं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Jyotiṣa",
    "trans": "Meaning to go or pass swiftly (पलति — palati, Gaṇa 1P seṭ), associated with पलम् (a classical unit of time = 24 seconds in Jyotiṣa, or unit of weight = 4 karṣas in Āyurveda) and पलितम् (grey hair — sign of passing time).",
    "words": [
      [
        "पलम्",
        "24-second time unit in Jyotiṣa / weight unit (4 karṣas) in Āyurveda"
      ],
      [
        "पलितम्",
        "grey hair (sign of old age)"
      ],
      [
        "पलालः",
        "straw / husk"
      ]
    ]
  },
  {
    "dhatu": "पा",
    "lat": "पिबति",
    "gana": 1,
    "pada": "P",
    "quote": "\"पिबत भागवतं रसमालयम्\" (श्रीमद्भागवतम् १.१.३) (पाणिनीयसूत्रे 'पाघ्राध्मास्थाम्ना...' ७.३.७८ शिति पिबादेशः — पिबति; क्तप्रत्यये पीतः ६.४.६६; तुमुन् पातुम्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 7.3.78, Gaṇa 1P पा ('to drink') substitutes पिब in the present system (`पिबति` — 'drinks, imbibes'), while reverting to पा in पातुम् ('to drink') and पीतः ('drunk', 6.4.66). Immortalized in Śrīmad Bhāgavatam 1.1.3: 'O rasikas, drink deeply (pibata) this nectar of the Bhāgavatam until liberation!'",
    "words": [
      [
        "पानम् / पानीयम्",
        "drinking / beverage / drinking water"
      ],
      [
        "पेयम्",
        "drinkable / nectar-beverage"
      ],
      [
        "पीतः / निपीतः",
        "drunk / imbibed (kta via 6.4.66)"
      ],
      [
        "पादपः",
        "tree ('drinking water through its roots/feet')"
      ],
      [
        "पिपासा / पिपासुः",
        "thirst / thirsty (desiderative of पा)"
      ]
    ]
  },
  {
    "dhatu": "पा",
    "lat": "पाति",
    "gana": 2,
    "pada": "P",
    "quote": "\"पाति लोकान् हरिः\" (माधवीयधातुवृत्तौ — \"पा रक्षणे अदादिः परस्मैपदी अनिट् — पाति, पातः, पान्ति; गाः पातीति गोपः, नृन् पातीति नृपः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "The Gaṇa 2 (Adādi) root पा (`पाति` — pāti, 'protects, guards, rules' — completely distinct from 1P `पिबति` 'drinks'!). Forms the final element `-पः` in royal and divine protector compounds: नृपः (king), भूपः (ruler), गोपः (protector of cows), and लोकपालः.",
    "words": [
      [
        "नृपः / भूपः / महीपः",
        "king / sovereign ('protector of citizens/earth')"
      ],
      [
        "गोपः / गोपाः",
        "protector / cowherd (Vedic & Purāṇic)"
      ],
      [
        "पाता",
        "protector / guardian (tṛc)"
      ],
      [
        "पात्रम्",
        "vessel / worthy recipient ('that which protects/holds contents')"
      ]
    ]
  },
  {
    "dhatu": "पार",
    "lat": "पारयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"अशोकवनिकायां सीता... पारयति व्रतम्\" (वाल्मीकिरामायणे / महाभारते) (माधवीयधातुवृत्तौ — \"पार तीर कर्मसमाप्तौ चुरादिः — पारयति; पारं गच्छति कर्म समापयति वा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to carry through to completion, accomplish, or break a fast duly (पारयति — pārayati, Gaṇa 10P), this root yields पारणम् / पारणा (ritual breaking of an Ekādaśī fast), पारायणम् (complete reading of a scripture from start to finish), and पारङ्गतः (one who has reached the far shore of mastery).",
    "words": [
      [
        "पारायणम्",
        "complete ceremonial recitation of a sacred text (e.g. Gītā-pārāyaṇam)"
      ],
      [
        "पारणम् / पारणा",
        "ritual conclusion/breaking of a fast (e.g. Ekādaśī pāraṇa)"
      ],
      [
        "पारङ्गतः",
        "thoroughly accomplished master ('having reached the far shore')"
      ],
      [
        "अपारः",
        "boundless / limitless / shoreless"
      ]
    ]
  },
  {
    "dhatu": "पाल",
    "lat": "पालयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"गोपालः / प्रतिपालनम्\" (श्रीमद्भागवते) (माधवीयधातुवृत्तौ — \"पाल रक्षणे चुरादिः परस्मैपदी सेट् — पालयति; गोपालः = गवां पालकः श्रीकृष्णः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10 (पालयति — pālayati, 'protects, guards, upholds a vow, governs, nourishes'), this beloved root yields गोपालः (Lord Kṛṣṇa — Protector of cows, senses, and Earth), पालनम् (nurturing/observance), and राज्यपालः (governor).",
    "words": [
      [
        "पालनम् / प्रतिपालनम्",
        "protecting / nurturing / upholding Dharma or a vow"
      ],
      [
        "पालकः / गोपालः",
        "guardian / Lord Kṛṣṇa as Gopāla"
      ],
      [
        "लोकपालः / दिक्पालः",
        "guardian deity of the worlds / cardinal directions"
      ],
      [
        "पालितः",
        "protected / cherished / observed"
      ]
    ]
  },
  {
    "dhatu": "पिजि",
    "lat": "पिङ्क्ते / पिञ्जयति",
    "gana": 2,
    "pada": "A",
    "quote": "\"पिङ्क्ते रञ्जयति\" (माधवीयधातुवृत्तौ — \"पिजि वर्णे अदादिः आत्मनेपदी; इदित्त्वान्नुमागमः — पिङ्क्ते; चुरादौ भाषायां पिञ्जयति; पिङ्गलः = कपिलवर्णः छन्दःशास्त्रप्रणेता च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Chandaḥśāstra",
    "trans": "Taking the nasal augment num because of its i-marker (idit), pij[i] forms पिङ्क्ते (2A) and पिञ्जयति (10P — 'dyes, colors tawny/golden, shines'). Gives पिङ्गलः (tawny/golden-brown, and Ācārya Piṅgala, founder of Sanskrit prosody & binary combinatorics) and पिञ्जरः (golden/cage).",
    "words": [
      [
        "पिङ्गलः / पिङ्गः",
        "tawny / golden-brown / Ācārya Piṅgala (author of Chandaḥśāstra)"
      ],
      [
        "पिञ्जरः",
        "reddish-yellow / golden / bird-cage / rib-cage"
      ],
      [
        "पिञ्जनम्",
        "coloring / carding cotton"
      ]
    ]
  },
  {
    "dhatu": "पिडि",
    "lat": "पिण्डते / पिण्डयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"पिण्डयति सङ्घाते\" (श्रीमद्भगवद्गीता १.४२ — \"लुप्तपिण्डोदकक्रियाः\") (माधवीयधातुवृत्तौ — \"पिडि सङ्घाते भ्वादिः आत्मनेपदी; इदित्त्वान्नुमागमः — पिण्डते; चुरादौ पिण्डयति; पिण्डः = गोलकः शरीरं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), piḍ[i] forms पिण्डते (1A) and पिण्डयति (10P — 'rolls into a ball, compacts, masses together'). Yields पिण्डः (sacred rice-ball offered in śrāddha — Gītā 1.42 — and the physical microcosmic body in `यत् पिण्डे तत् ब्रह्माण्डे`).",
    "words": [
      [
        "पिण्डः",
        "sacred rice-ball offering (Gītā 1.42) / physical body (microcosm)"
      ],
      [
        "पिण्डदानम्",
        "ancestral oblation rite (śrāddha)"
      ],
      [
        "पिण्डीकरणम्",
        "consolidating / rolling into one compact mass"
      ]
    ]
  },
  {
    "dhatu": "पिन्व",
    "lat": "पिन्वति",
    "gana": 1,
    "pada": "P",
    "quote": "\"पर्जन्यः पिन्वति भूमिम्\" (ऋग्वेदे / माधवीयधातुवृत्तौ — \"पिवि / पिन्व सेचने भ्वादिः परस्मैपदी सेट् — पिन्वति; सेचनं सिञ्चनं वर्धनं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "A joyful Vedic 1st-class root meaning to cause to swell, overflow, nourish, or sprinkle abundantly (पिन्वति — pinvati), frequently praising Parjanya (rain-god), Soma, and sacred rivers in the Ṛgveda.",
    "words": [
      [
        "पिन्वत्",
        "swelling / overflowing with abundance (Vedic participle)"
      ],
      [
        "पीनः",
        "plump / full / swelling (semantic kin via प्यायी)"
      ]
    ]
  },
  {
    "dhatu": "पिश",
    "lat": "पिंशति",
    "gana": 6,
    "pada": "P",
    "quote": "\"पिंशति अवयवशः विभजति भूषयति वा\" (माधवीयधातुवृत्तौ — \"पिश अवयवे तुदादिः मुचादिः; मुचादित्वात् शितो नुमागमः — पिंशति; पिशुनः = सूचकः, पैशुन्यम् = खलत्वम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "A mucādi Gaṇa 6P root inserting a nasal before śa (`पिंशति` — piṁśati, 'carves, shapes, adorns, fashions into limbs'). Yields पेशलः (delicate, graceful, charming), पेशी (muscle/sheath), and पिशुनः (tale-bearer/slanderer — whence Gītā 16.2 praises अपैशुनम्, 'aversion to fault-finding').",
    "words": [
      [
        "अपैशुनम्",
        "freedom from fault-finding / slander (divine quality, Gītā 16.2)"
      ],
      [
        "पिशुनः",
        "backbiter / slanderer / saffron"
      ],
      [
        "पेशलः",
        "graceful / delicate / charming / skillful"
      ],
      [
        "पेशी",
        "muscle / sheath / egg-shell (Āyurveda)"
      ],
      [
        "पिशाचः",
        "flesh-eating goblin / ghostly spirit (Gītā 17.4)"
      ]
    ]
  },
  {
    "dhatu": "पिषॢ",
    "lat": "पिनष्टि",
    "gana": 7,
    "pada": "P",
    "quote": "\"पिनष्टि चन्दनम्\" (पाणिनीयसूत्रे 'रुधादिभ्यः श्नम्' ३.१.७८ — पिनष्टि, पिंष्टः, पिंषन्ति; तुदादिवद् लुङि 'पुषादिद्युताद्यृदितः' अङ् — अपिषत्; क्तप्रत्यये पिष्टः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 7P (Rudhādi) root inserting śnam to form पिनष्टि (pinaṣṭi — grinds, crushes, pulverizes; kta पिष्टः). Gives पेषणम् (grinding), पेषणी (grinding millstone — Manu Smṛti 3.68), पिष्टम् (flour/paste), and the idiom पिष्टपेषणम् ('grinding already-ground flour' — wasted effort).",
    "words": [
      [
        "पेषणम् / पिष्टपेषणम्",
        "grinding / futile repetition ('grinding what is already flour')"
      ],
      [
        "पिष्टम्",
        "ground flour / paste / dough"
      ],
      [
        "पेषणी",
        "grinding stone / mill (Manu Smṛti 3.68)"
      ],
      [
        "पिष्टः / निष्पिष्टः",
        "ground / crushed"
      ]
    ]
  },
  {
    "dhatu": "पीङ्",
    "lat": "पीयते",
    "gana": 4,
    "pada": "A",
    "quote": "\"पीयते पयः\" (माधवीयधातुवृत्तौ — \"पीङ् पाने दिवादिः आत्मनेपदी अनिट् — पीयते; पीयूषम् = अमृतम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 4A root meaning to drink or imbibe (पीयते — pīyate), parallel to 1P पा (`पिबति`), and traditionally linked by Uṇādi etymologists to पीयूषम् (pīyūṣam — heavenly nectar/ambrosia, immortalizing drink).",
    "words": [
      [
        "पीयूषम्",
        "nectar / ambrosia / beestings (first milk of a cow)"
      ],
      [
        "पीतिः",
        "drinking / draught"
      ]
    ]
  },
  {
    "dhatu": "पीड",
    "lat": "पीडयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"आत्मनः पीडया\" (श्रीमद्भगवद्गीता १७.१९) तथा च महाभारते — \"परोपकारः पुण्याय पापाय परपीडनम्।\" (माधवीयधातुवृत्तौ — \"पीड अवगाहने चुरादिः परस्मैपदी सेट् — पीडयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10 (पीडयति — pīḍayati, 'presses, squeezes, pains, torments, afflicts'), this root anchors Bhagavad Gītā 17.19 (condemning tāmasic austerity performed with self-torture `आत्मनो वा पीडया`) and Vyāsa's famous summary of all 18 Purāṇas: 'Helping others is merit; hurting others (para-pīḍanam) is sin!'",
    "words": [
      [
        "पीडा / पीडनम्",
        "pain / suffering / torment / oppression (Gītā 17.19)"
      ],
      [
        "पीडितः / प्रपीडितः",
        "afflicted / pained / oppressed"
      ],
      [
        "परपीडनम्",
        "harming or tormenting others"
      ],
      [
        "निष्पीडनम्",
        "squeezing out juice / pressing"
      ]
    ]
  },
  {
    "dhatu": "पुट",
    "lat": "पुटति / पोटयति",
    "gana": 6,
    "pada": "P",
    "quote": "\"कृताञ्जलिपुटः\" (वाल्मीकिरामायणे श्रीमद्भागवते च) (माधवीयधातुवृत्तौ — \"पुट संश्लेषणे तुदादिः कुटादिः — पुटति; चुरादौ संसर्गे पुटयति / दीप्तौ पोटयति; पुटम् = सम्पुटः पर्णपुटः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "A kuṭādi Gaṇa 6P root meaning to fold together, cup, enclose, or embrace (पुटति — puṭati). Yields पुटः / पुटम् (folded cup — famous in `अञ्जलिपुटः`, palms cupped together in reverent prayer, `नेत्रपुटः` eyelid, and `सम्पुटः` casket/enclosing a mantra).",
    "words": [
      [
        "पुटः / पुटम्",
        "cupped hollow / folded leaf-cup / page (e.g. अञ्जलिपुटः)"
      ],
      [
        "सम्पुटः / सम्पुटितः",
        "jewel-casket / enclosing a mantra between two framing mantras"
      ],
      [
        "पुटपाकः",
        "Āyurvedic medicinal baking inside sealed clay/leaf cups"
      ]
    ]
  },
  {
    "dhatu": "पुण",
    "lat": "पुणति",
    "gana": 6,
    "pada": "P",
    "quote": "\"पुणति शुभकर्मणि\" (श्रीमद्भगवद्गीता ७.९ — \"पुण्यो गन्धः पृथिव्यां च\") (माधवीयधातुवृत्तौ — \"पुण कर्मणि शुभे तुदादिः परस्मैपदी सेट् — पुणति; पुण्यते शुभेन कर्मणा इति पुण्यम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to act virtuously or perform pure, auspicious deeds (पुणति — puṇati, Gaṇa 6P seṭ), this root is the direct source of पुण्यम् (spiritual merit, virtue, purity — Bhagavad Gītā 7.9 `पुण्यो गन्धः` 'pure fragrance of the earth' and Gītā 9.21 `क्षीणे पुण्ये`).",
    "words": [
      [
        "पुण्यम्",
        "spiritual merit / righteousness / sacredness (Gītā 7.9, 9.21)"
      ],
      [
        "पुण्यात्मा / पुण्यश्लोकः",
        "virtuous soul / one of sacred renown (epithet of Yudhiṣṭhira, Nala, Sītā, Kṛṣṇa)"
      ],
      [
        "पुण्यभूमिः",
        "sacred land of Dharma (Bhāratavarṣa)"
      ]
    ]
  },
  {
    "dhatu": "पुथ",
    "lat": "पुथ्यति / पोथयति",
    "gana": 4,
    "pada": "P",
    "quote": "\"पोथयति शत्रुम्\" (महाभारते भीमसेनयुद्धेषु) (माधवीयधातुवृत्तौ — \"पुथ हिंसायां दिवादौ पुथ्यति, चुरादौ पोथयति; पोतः = शिशुः नौका च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to crush, smash, or strike down (पुथ्यति 4P / पोथयति 10P — 'crushes an opponent', vivid in Bhīma's wrestling duels in the Mahābhārata); yields पोथनम् (crushing/beating).",
    "words": [
      [
        "पोथनम् / सम्पोथनम्",
        "crushing / bruising / pounding"
      ],
      [
        "पोथितः",
        "crushed / smashed"
      ]
    ]
  },
  {
    "dhatu": "पुष",
    "lat": "पुष्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"पुष्णामि चौषधीः सर्वाः सोमो भूत्वा रसात्मकः।\" (श्रीमद्भगवद्गीता १५.१३) (पाणिनीयसूत्रे 'पुषादिद्युताद्यृदितः परस्मैपदेषु' ३.१.५५ — पुषादिगणस्यादिधातुः; दिवादौ पुष्यति 'वर्धते', क्र्यादौ पुष्णाति 'वर्धयति')",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "The eponymous lead root of the puṣādi subgroup (taking aṅ aorist by Pāṇini 3.1.55 → `अपुषत्`). In Gaṇa 4P (`पुष्यति`, intransitive) it means 'thrives, flourishes, grows nourished'; its Gaṇa 9P partner (`पुष्णाति`, transitive) appears in Bhagavad Gītā 15.13 ('Becoming the nectarous moon, I nourish [puṣṇāmi] all herbs!').",
    "words": [
      [
        "पुष्टिः",
        "nourishment / vitality / divine grace (Puṣṭi-mārga)"
      ],
      [
        "पुष्टः / परिपुष्टः",
        "well-nourished / thriving / strong"
      ],
      [
        "पोषणम्",
        "nurturing / feeding / fostering"
      ],
      [
        "पोषकः",
        "nourisher / sustainer / patron"
      ],
      [
        "पुषादिः",
        "the Divādi subgroup headed by पुष (Pāṇini 3.1.55)"
      ]
    ]
  },
  {
    "dhatu": "पुष",
    "lat": "पुष्णाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"पुष्णामि चौषधीः सर्वाः सोमो भूत्वा रसात्मकः।\" (श्रीमद्भगवद्गीता १५.१३) (माधवीयधातुवृत्तौ — \"पुष पुष्टौ क्र्यादिः परस्मैपदी सेट् — पुष्णाति, पुष्णीतः, पुष्णन्ति; सकर्मकः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "The transitive Gaṇa 9 (Kryādi) entry of पुष (`पुष्णाति` — puṣṇāti, 'nourishes, supports, fosters, brings up'), directly spoken by Lord Kṛṣṇa in Bhagavad Gītā 15.13 (`पुष्णामि चौषधीः सर्वाः`) and 3.11 (`परस्परं भावयन्तः` context of sustaining).",
    "words": [
      [
        "पुष्णन्",
        "nourishing / sustaining (śatṛ of Gaṇa 9)"
      ],
      [
        "सुपोषितः",
        "well-nurtured / richly sustained"
      ],
      [
        "पुष्यः",
        "the auspicious Puṣya nakṣatra / lunar month Pauṣa"
      ]
    ]
  },
  {
    "dhatu": "पुष्प",
    "lat": "पुष्प्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"पत्रं पुष्पं फलं तोयं यो मे भक्त्या प्रयच्छति।\" (श्रीमद्भगवद्गीता ९.२६) (माधवीयधातुवृत्तौ — \"पुष्प विकसने दिवादिः परस्मैपदी सेट् — पुष्प्यति; पुष्प्यति विकसतीति पुष्पम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to bloom, flower, or open in beauty (पुष्प्यति — puṣpyati, Gaṇa 4P seṭ), this root yields पुष्पम् (flower/blossom — offered with devotion in Bhagavad Gītā 9.26), पुष्पितः (in full bloom — Gītā 2.42 `पुष्पितां वाचम्` 'flowery speech'), and पुष्पकम् (the celestial aerial chariot).",
    "words": [
      [
        "पुष्पम्",
        "flower / blossom (Gītā 9.26)"
      ],
      [
        "पुष्पितः",
        "in full bloom / flowery (Gītā 2.42: यामिमां पुष्पितां वाचम्)"
      ],
      [
        "पुष्पाञ्जलिः",
        "handful of flowers offered in reverence"
      ],
      [
        "पुष्पकम्",
        "Puṣpaka Vimāna (aerial chariot in the Rāmāyaṇa)"
      ]
    ]
  },
  {
    "dhatu": "पुस्त",
    "lat": "पुस्तयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"पुस्तयति आदरे अनादरे वा\" (माधवीयधातुवृत्तौ — \"पुस्त आदरानादरयोः चुरादिः परस्मैपदी सेट् — पुस्तयति; पुस्तकम् = ग्रन्थः लेप्यकर्म च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 10 (Curādi) root (`पुस्तयति` — 'honors/binds/covers'), associated in classical lexicons with पुस्तकम् (book / bound manuscript — held in Goddess Sarasvatī's hand) and पुस्तकालयः (library).",
    "words": [
      [
        "पुस्तकम्",
        "book / manuscript"
      ],
      [
        "पुस्तकालयः",
        "library ('abode of books')"
      ],
      [
        "पुस्तः",
        "plastered / modeled clay figure / book-binding"
      ]
    ]
  },
  {
    "dhatu": "पूङ्",
    "lat": "पवते",
    "gana": 1,
    "pada": "A",
    "quote": "\"पवनः पवतामस्मि रामः शस्त्रभृतामहम्।\" (श्रीमद्भगवद्गीता १०.३१) तथा च गीतायाम् ४.३८ — \"न हि ज्ञानेन सदृशं पवित्रमिह विद्यते।\" (माधवीयधातुवृत्तौ — \"पूङ् पवने भ्वादिः आत्मनेपदी सेट् — पवते; पवत इति पवनः, पवित्रम्, पावनः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 1A seṭ root meaning to purify, blow cleanly, or sanctify (पवते — pavate; distinct from 9U पूञ् `पुनाति`). Shines in Bhagavad Gītā 10.31 ('Of purifiers/swift movers [pavatām], I am the Wind [pavanaḥ]') and Gītā 4.38 (`पवित्रम्` — 'most purifying'). Also gives पावकः (purifying fire, Gītā 2.23) and पावनः.",
    "words": [
      [
        "पवनः",
        "wind / Vāyu ('the great purifier' — Gītā 10.31)"
      ],
      [
        "पवित्रम् / पवित्रता",
        "sacred / purifying / purity (Gītā 4.38, 10.12)"
      ],
      [
        "पावनः / पतितपावनः",
        "purifier / Savior of the fallen (epithet of Lord Hari & Gaṅgā)"
      ],
      [
        "पावकः",
        "fire / Agni ('the purifier' — Gītā 2.23, 10.23)"
      ],
      [
        "पूतः",
        "purified / sanctified (Gītā 4.10: ज्ञानतपसा पूताः)"
      ]
    ]
  },
  {
    "dhatu": "पूज",
    "lat": "पूजयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"भीष्मद्रोणौ... पूजार्हावरिसूदन।\" (श्रीमद्भगवद्गीता २.४) तथा च गीतायाम् १७.१४ — \"देवद्विजगुरुप्राज्ञपूजनम्\" (माधवीयधातुवृत्तौ — \"पूज पूजायां चुरादिः परस्मैपदी सेट् — पूजयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "The universal Sanskrit verb for worship, adoration, and honoring elders/deities (पूजयति — pūjayati, Gaṇa 10P seṭ). In Bhagavad Gītā 2.4 Arjuna calls Bhīṣma and Droṇa `पूजार्हौ` ('worthy of worship'), and Gītā 17.14 opens bodily austerity with `देवद्विजगुरुप्राज्ञपूजनम्` (reverent worship of the Divine, the wise, and Gurus).",
    "words": [
      [
        "पूजा / पूजनम्",
        "sacred worship / loving adoration (Gītā 17.14)"
      ],
      [
        "पूज्यः / पूजनीयः / पूजार्हः",
        "venerable / worthy of reverence (Gītā 2.4, 11.43)"
      ],
      [
        "पूजकः / पूजारी",
        "worshipper / temple priest"
      ],
      [
        "पूजितः",
        "worshipped / honored"
      ]
    ]
  },
  {
    "dhatu": "पूञ्",
    "lat": "पुनाति / पुनीते",
    "gana": 9,
    "pada": "U",
    "quote": "\"अद्यापि गङ्गा भुवनं पुनाति\" (पुराणपरम्परायाम्) (पाणिनीयसूत्रे 'प्वादीनां ह्रस्वः' ७.३.८० — प्वादिगणस्यादिधातुः, ह्रस्वत्वे पुनाति / पुनीते; क्र्यादिः उभयपदी सेट्; क्तप्रत्यये पूतः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Purāṇa Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "The eponymous lead root of the pvādi subgroup (Pāṇini 7.3.80 `प्वादीनां ह्रस्वः`), shortening its long ऊ before śnā to form पुनाति / पुनीते ('purifies, cleanses, sanctifies'). Used across Vedic Soma hymns and Purāṇic praises of Mother Gaṅgā (`भुवनं पुनाति` — 'sanctifies the entire world').",
    "words": [
      [
        "पूतः / परिपूतः",
        "purified / consecrated / pure (kta of पूञ्)"
      ],
      [
        "पुनानः / पावनी",
        "purifying / sacred purifier (epithet of Gaṅgā & Tulasī)"
      ],
      [
        "प्वादिः",
        "the Kryādi subgroup headed by पूञ् that shortens its vowel (Pāṇini 7.3.80)"
      ]
    ]
  },
  {
    "dhatu": "पूयी",
    "lat": "पूयते",
    "gana": 1,
    "pada": "A",
    "quote": "\"पूयते विशीर्यते दुर्गन्धं वा भजते\" (माधवीयधातुवृत्तौ — \"पूयी विशरणे दुर्गन्धे च भ्वादिः आत्मनेपदी सेट् — पूयते; क्तप्रत्यये पूतः / पूयम् = पूतिकः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Āyurveda · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to decay, split apart, or putrefy (पूयते — pūyate, Gaṇa 1A seṭ — never to be confused with पूङ् `पवते` 'purifies'!). Yields पूयः (pus in Āyurveda), पूतिः (foul-smelling/putrid — Bhagavad Gītā 17.10 `पूति पर्युषितं च यत्` describing tāmasic food), and पूतना (the demoness Pūtanā).",
    "words": [
      [
        "पूतिः",
        "putrid / stale / foul-smelling (Gītā 17.10: यातयामां गतरसं पूति)"
      ],
      [
        "पूयः",
        "pus / suppuration (Āyurvedic pathology)"
      ],
      [
        "पूतना",
        "the demoness Pūtanā liberated by baby Kṛṣṇa (Bhāgavatam 10.6)"
      ]
    ]
  },
  {
    "dhatu": "पूरी",
    "lat": "पूर्यते / पूरयति",
    "gana": 4,
    "pada": "A",
    "quote": "\"आपूर्यमाणमचलप्रतिष्ठं समुद्रमापः प्रविशन्ति यद्वत्।\" (श्रीमद्भगवद्गीता २.७०) तथा च ईशावास्यशान्तिपाठे — \"पूर्णमदः पूर्णमिदं पूर्णात्पूर्णमुदच्यते।\" (माधवीयधातुवृत्तौ — \"पूरी आप्यायने दिवादिः आत्मनेपदी — पूर्यते; चुरादौ पूरयति; क्तप्रत्यये पूर्णः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Īśāvāsya Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to become full, fill up, or satisfy completely (पूर्यते 4A / पूरयति 10P; kta पूर्णः). Shines in the supreme Śānti-mantra of the Īśāvāsya & Bṛhadāraṇyaka Upaniṣads (`पूर्णमदः पूर्णमिदम्` — 'That is Infinite Fullness; this is Infinite Fullness') and Bhagavad Gītā 2.70 (`आपूर्यमाणम्` — the ever-filling yet unmoved ocean).",
    "words": [
      [
        "पूर्णम् / पूर्णता",
        "full / complete / the Infinite Whole (Īśāvāsya Śānti-pāṭha)"
      ],
      [
        "पूर्तिः / परिपूर्तिः",
        "fulfillment / completion"
      ],
      [
        "पूरणम् / पूरकः",
        "filling / complementary / deep inhalation in Prāṇāyāma (Pūraka)"
      ],
      [
        "पूर्णचन्द्रः / पूर्णिमा",
        "full moon / full-moon night"
      ],
      [
        "सम्पूर्णः",
        "entire / wholly complete"
      ]
    ]
  },
  {
    "dhatu": "पृङ्",
    "lat": "व्याप्रियते",
    "gana": 6,
    "pada": "A",
    "quote": "\"कर्मसु व्याप्रियते जनः\" (पाणिनीयसूत्रे 'रिङ् शयग्लिङ्क्षु' ७.४.२८ — प्रियते; तुदादिः आत्मनेपदी अनिट्, नित्यं वि-आङ्पूर्वः — व्याप्रियते; व्यापारः = कर्म व्यवहारश्च)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Always preceded by वि + आङ् (`व्याप्रियते` — vyāpriyate, 'is actively engaged, occupied, operates'; undergoes रिङ्-substitution by Pāṇini 7.4.28). Yields the hugely important word व्यापारः (activity, function, trade, or verbal operation in Vyākaraṇa — `फलव्यापारयोर्धातुः`).",
    "words": [
      [
        "व्यापारः",
        "activity / function / business / trade / operation of a verb in Vyākaraṇa"
      ],
      [
        "व्यापृतः",
        "engaged / occupied / busily absorbed in work"
      ],
      [
        "व्यापारी",
        "merchant / trader"
      ]
    ]
  },
  {
    "dhatu": "पृची",
    "lat": "पृणक्ति / पृङ्क्ते",
    "gana": 7,
    "pada": "P",
    "quote": "\"वागर्थाविव सम्पृक्तौ वागर्थप्रतिपत्तये।\" (कालिदासस्य रघुवंशम् १.१) (माधवीयधातुवृत्तौ — \"पृची सम्पर्के रुधादिः — पृणक्ति; अदादौ पृङ्क्ते; क्तप्रत्यये पृक्तः, सम्पृक्तः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Raghuvaṁśa (Kālidāsa) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to unite intimately, mingle, or bring into contact (पृणक्ति 7P / पृङ्क्ते 2A; kta पृक्तः). Immortalized in the opening benediction of Kālidāsa's Raghuvaṁśa (1.1): 'I bow to Pārvatī and Parameśvara, inseparably united (sampṛktau) like Word and Meaning!' Gives सम्पर्कः (contact/association) and असम्पृक्तः (untouched/unmixed).",
    "words": [
      [
        "सम्पर्कः",
        "contact / close association / connection"
      ],
      [
        "सम्पृक्तः / असम्पृक्तः",
        "inseparably united (Raghuvaṁśa 1.1) vs unmixed / detached"
      ],
      [
        "पृथक्",
        "separate / apart (contrastive etymological pair)"
      ]
    ]
  },
  {
    "dhatu": "पॄ",
    "lat": "पिपर्ति",
    "gana": 3,
    "pada": "P",
    "quote": "\"पिपर्ति पालयति पूरयति वा\" (पाणिनीयसूत्रे 'अर्तिपिपर्त्योश्च' ७.४.७७ अभ्यासस्य इत्वम् — पिपर्ति, पिपृतः / पिपूर्तः; जुहोत्यादिः परस्मैपदी अनिट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 3 (Juhotyādi), पॄ reduplicates with इ by Pāṇini 7.4.77 (`पिपर्ति` — 'protects, rescues, fills, nourishes'), celebrated in Vedic prayers asking the deities to carry the devotee safely across difficulties (`पिपृहि नः`). Yields पुरम् / पुरी (fortified city — 'filled with inhabitants').",
    "words": [
      [
        "पुरम् / पुरी",
        "fortified city / town / the nine-gated body-city (Gītā 5.13: नवद्वारे पुरे देही)"
      ],
      [
        "पुरुषः",
        "the Indwelling Spirit / Cosmic Person ('dwelling in the body-city' — पुरि शेते)"
      ],
      [
        "पौरः",
        "citizen / townsman"
      ],
      [
        "पूर्तः / इष्टापूर्तम्",
        "public charitable works (building wells, temples, gardens)"
      ]
    ]
  },
  {
    "dhatu": "पॄ",
    "lat": "पृणाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"पृणाति पूरयति प्रीणयति च\" (पाणिनीयसूत्रे 'प्वादीनां ह्रस्वः' ७.३.८० — पृणाति, पृणीतः, पृणन्ति; क्र्यादिः परस्मैपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "The Gaṇa 9 (Kryādi) entry of पॄ, shortening its vowel by Pāṇini 7.3.80 (`पृणाति` — pṛṇāti, 'fills up, bestows bountifully, delights'), famous in the Ṛgveda's Dāna-stuti (`मोघमन्नं विन्दते अप्रचेताः... पृणाति`).",
    "words": [
      [
        "पृणत्",
        "bestowing generously / filling (Vedic participle)"
      ],
      [
        "प्रपृणः",
        "bountiful giver"
      ]
    ]
  },
  {
    "dhatu": "पेलृ",
    "lat": "पेलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"पेलति गच्छति\" (माधवीयधातुवृत्तौ — \"पेलृ गतौ भ्वादिः परस्मैपदी सेट् — पेलति; पेलवः = मृदुः सुकुमारः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to go, move gently, or sway (पेलति — pelati, Gaṇa 1P seṭ), associated in Sanskrit poetry with पेलवः (delicate, tender, slender — like lotus petals).",
    "words": [
      [
        "पेलवः",
        "delicate / tender / soft / slender (frequent in Kālidāsa)"
      ],
      [
        "पेलनम्",
        "moving gently / swaying"
      ]
    ]
  },
  {
    "dhatu": "पै",
    "lat": "पायति",
    "gana": 1,
    "pada": "P",
    "quote": "\"पायति शुष्यति\" (माधवीयधातुवृत्तौ — \"पै शोषणे भ्वादिः परस्मैपदी अनिट् — पायति; क्तप्रत्यये पातः / पानः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to dry up or wither (पायति — pāyati, paired with रै/स्त्यै/क्षै in Bhvādi), preserved in the Pāṇinian Dhātuvṛtti.",
    "words": [
      [
        "पायनम्",
        "drying up / withering"
      ]
    ]
  },
  {
    "dhatu": "ओप्यायी",
    "lat": "प्यायते",
    "gana": 1,
    "pada": "A",
    "quote": "\"आप्याययति प्राणान्\" (माधवीयधातुवृत्तौ — \"ओप्यायी वृद्धौ भ्वादिः आत्मनेपदी सेट् — प्यायते; ओदित्त्वाद् क्तप्रत्यये 'प्यायः पी' ६.१.२८ — पीनः, आपीनः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Marked with initial ओ ([o] → kta takes -न) and undergoing पी-substitution by Pāṇini 6.1.28 (`पीनः` — 'full, plump, refreshed'), ओप्यायी (`प्यायते` / `आप्यायते`) means to swell, grow full, or be deeply refreshed and revitalized.",
    "words": [
      [
        "आप्यायनम्",
        "refreshment / nourishing / revitalizing joy"
      ],
      [
        "पीनः / आपीनः",
        "full / plump / robust / refreshed (Pāṇini 6.1.28)"
      ],
      [
        "प्यायितः / आप्यायितः",
        "refreshed / delighted / nourished"
      ]
    ]
  },
  {
    "dhatu": "प्रच्छ",
    "lat": "पृच्छति",
    "gana": 6,
    "pada": "P",
    "quote": "\"पृच्छामि त्वां धर्मसम्मूढचेताः।\" (श्रीमद्भगवद्गीता २.७) तथा च गीतायाम् ४.३४ — \"तद्विद्धि प्रणिपातेन परिप्रश्नेन सेवया।\" (पाणिनीयसूत्रे 'ग्रहिज्यावयिव्यधिवष्टि... प्रच्छि...' ६.१.१६ सम्प्रसारणे पृच्छति; क्तप्रत्यये पृष्टः; लृटि प्रक्ष्यति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 6P root undergoing samprasāraṇa (र → ऋ, Pāṇini 6.1.16) to form पृच्छति (pṛcchati — asks, inquires; kta पृष्टः; future प्रक्ष्यति). Drives the entire dialogue of the Bhagavad Gītā (2.7: 'With my heart bewildered about Dharma, I ask [pṛcchāmi] You'; 4.34: 'Learn Truth by humble inquiry [paripraśnena]') and names the Praśna Upaniṣad.",
    "words": [
      [
        "प्रश्नः / परिप्रश्नः",
        "question / earnest philosophical inquiry (Gītā 4.34; Praśna Upaniṣad)"
      ],
      [
        "पृष्टः",
        "asked / questioned"
      ],
      [
        "पृच्छा / परिपृच्छा",
        "inquiry / questioning"
      ],
      [
        "आप्रच्छनम्",
        "bidding affectionate farewell (with आङ्: आपृच्छते)"
      ]
    ]
  },
  {
    "dhatu": "प्रथ",
    "lat": "प्रथते",
    "gana": 1,
    "pada": "A",
    "quote": "\"अर्चिरादिना तत्प्रथितेः।\" (ब्रह्मसूत्रम् ४.३.१) तथा च श्रीमद्भगवद्गीतायाम् १५.१८ — \"अतोऽस्मि लोके वेदे च प्रथितः पुरुषोत्तमः॥\" (माधवीयधातुवृत्तौ — \"प्रथ प्रख्याने भ्वादिः घटादिः आत्मनेपदी सेट् — प्रथते; णिचि प्रथयति; प्रथते विस्तारं यातीति पृथिवी\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Brahma Sūtra · Mādhavīya Dhātuvṛtti",
    "trans": "A ghaṭādi Gaṇa 1A seṭ root (short causative: प्रथयति) meaning to spread far and wide or become celebrated (प्रथते — prathate). In Bhagavad Gītā 15.18, Lord Kṛṣṇa declares: 'Therefore I am renowned (prathitaḥ) in the world and in the Vedas as Puruṣottama!' Yields पृथिवी / पृथ्वी (the vast wide Earth), प्रथा (custom/fame), and प्रथमः (first).",
    "words": [
      [
        "प्रथितः / सुप्रथितः",
        "renowned / celebrated / well-known (Gītā 15.18)"
      ],
      [
        "पृथिवी / पृथ्वी",
        "the wide Earth ('the vast expanse')"
      ],
      [
        "प्रथा",
        "fame / established custom / tradition"
      ],
      [
        "प्रथमः",
        "first / foremost"
      ],
      [
        "पृथुः / प्रथिमा",
        "broad / vast / Emperor Pṛthu (Bhāgavatam Canto 4)"
      ]
    ]
  },
  {
    "dhatu": "प्रीङ्",
    "lat": "प्रीयते",
    "gana": 4,
    "pada": "A",
    "quote": "\"प्रीयते भक्त्या भगवान्\" (श्रीमद्भागवते) (माधवीयधातुवृत्तौ — \"प्रीङ् प्रीतौ दिवादिः आत्मनेपदी अनिट् — प्रीयते; प्रीञ्-धातुस्तु क्र्यादिः उभयपदी सकर्मकः प्रीणयति/प्रीणाति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "The intransitive Gaṇa 4A counterpart of प्रीञ् (`प्रीयते` — prīyate, 'is delighted, feels loving joy, is gratified'), omnipresent in bhakti benedictions (`तेन प्रीयेत भगवान्` — 'May the Supreme Lord be pleased!').",
    "words": [
      [
        "प्रीयमाणः",
        "rejoicing / deeply pleased (śānac participle)"
      ],
      [
        "सम्प्रीतिः",
        "mutual affection / harmonious delight"
      ]
    ]
  },
  {
    "dhatu": "प्रीञ्",
    "lat": "प्रीणाति / प्रीणीते",
    "gana": 9,
    "pada": "U",
    "quote": "\"यो मद्भक्तः स मे प्रियः।\" (श्रीमद्भगवद्गीता १२.१४–२०) तथा च गीतायाम् १०.१ — \"प्रवक्ष्यामि हितकाम्यया... प्रीयमाणाय\" (माधवीयधातुवृत्तौ — \"प्रीञ् तर्पणे कान्तौ च क्र्यादिः उभयपदी अनिट् — प्रीणाति, प्रीणीते; णिचि प्रीणयति; क्तप्रत्यये प्रीतः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 9U transitive root meaning to gladden, gratify, cherish, or love (प्रीणाति / प्रीणीते — prīṇāti / prīṇīte; causative प्रीणयति). Gives the heart-melting refrain of Bhagavad Gītā Chapter 12 (`स मे प्रियः` — 'that devotee is dear [priyaḥ] to Me') along with प्रीतिः (deep love/delight) and प्रेयस् (the pleasant vs श्रेयस् the supreme good in Kaṭha Upaniṣad 1.2.1).",
    "words": [
      [
        "प्रीतिः",
        "loving affection / joy / delight (Gītā 10.10: प्रीतिपूर्वकम्)"
      ],
      [
        "प्रियः / प्रियतमः",
        "beloved / dear / dearest (Gītā 12.14–20, 18.69)"
      ],
      [
        "प्रीतः / सुप्रीतः",
        "delighted / deeply gratified"
      ],
      [
        "प्रीणनम्",
        "gratifying / gladdening / loving service"
      ],
      [
        "प्रेयः (प्रेयस्)",
        "the immediately pleasant (contrasted with श्रेयः in Kaṭha Upaniṣad 1.2.1)"
      ]
    ]
  },
  {
    "dhatu": "प्रुङ्",
    "lat": "प्रवते",
    "gana": 1,
    "pada": "A",
    "quote": "\"प्रवते गच्छति\" (माधवीयधातुवृत्तौ — \"प्रुङ् गतौ भ्वादिः आत्मनेपदी अनिट् — प्रवते; प्लुङ्-धातोः सहचरः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1A root meaning to spring forward, move swiftly, or leap (प्रवते — pravate), the close phonological twin of प्लुङ् (`प्लवते`, 'floats/leaps').",
    "words": [
      [
        "प्रवणः",
        "inclined toward / devoted to / sloping downward (e.g. भक्तिप्रवणः)"
      ],
      [
        "प्रुतः",
        "sprung / leaped forward"
      ]
    ]
  },
  {
    "dhatu": "प्लुङ्",
    "lat": "प्लवते",
    "gana": 1,
    "pada": "A",
    "quote": "\"अपि चेदसि पापेभ्यः सर्वेभ्यः पापकृत्तमः। सर्वं ज्ञानप्लवेनैव वृजिनं सन्तरिष्यसि॥\" (श्रीमद्भगवद्गीता ४.३६) (माधवीयधातुवृत्तौ — \"प्लुङ् गतौ भ्वादिः आत्मनेपदी अनिट् — प्लवते; प्लवः = नौका; आप्लवते = स्नाति; विप्लवः = उपद्रवः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1A root meaning to float, swim, sail, or leap across (प्लवते — plavate). Immortalized in Bhagavad Gītā 4.36 ('Even the greatest sinner shall cross over all sin on the raft/boat of knowledge [jñāna-plavenaiva]') and yields प्लवगः / प्लवङ्गमः (monkey — 'moving by leaps', epithet of Hanumān), आप्लावनम् (flooding/bathing), and प्लुतः (protracted 3-mātrā vowel in Pāṇini 1.2.27).",
    "words": [
      [
        "प्लवः",
        "raft / boat / floating vessel (Gītā 4.36: ज्ञानप्लवेन)"
      ],
      [
        "प्लवगः / प्लवङ्गमः",
        "monkey ('leaper' — Vālmīki Rāmāyaṇa)"
      ],
      [
        "प्लुतः",
        "protracted 3-mātrā vowel in Sanskrit phonetics (Pāṇini 1.2.27) / leaped"
      ],
      [
        "आप्लावनम् / विप्लवः",
        "deluge / flooding / bathing · upheaval / calamity"
      ],
      [
        "सम्प्लुतः",
        "completely flooded / immersed (Gītā 2.46: सर्वतः सम्प्लुतोदके)"
      ]
    ]
  },
  {
    "dhatu": "प्लुष",
    "lat": "प्लुष्यति / प्लोषति",
    "gana": 4,
    "pada": "P",
    "quote": "\"प्लुष्यति दहति\" (माधवीयधातुवृत्तौ — \"प्लुष दाहे भ्वादौ प्लोषति, दिवादौ प्लुष्यति, क्र्यादौ प्लुष्णाति सेट्; क्तप्रत्यये प्लुष्टः = दग्धः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Conjugated across Gaṇas 1P (`प्लोषति`), 4P (`प्लुष्यति`), and 9P (`प्लुष्णाति`), this root means to singe, scorch, or burn (kta प्लुष्टः — 'scorched/charred', as in अग्निप्लुष्टः).",
    "words": [
      [
        "प्लुष्टः / परिप्लुष्टः",
        "scorched / singed / charred by fire"
      ],
      [
        "प्लोषणम्",
        "scorching / burning"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "नदि": "टुनदि",
    "नन्द": "टुनदि",
    "नाथृ": "नाधृ",
    "नृत": "नृती",
    "पच": "डुपचष्",
    "पञ्च": "पचि",
    "पत": "पतॢ",
    "पिञ्ज": "पिजि",
    "पिण्ड": "पिडि",
    "पिवि": "पिन्व",
    "पिष": "पिषॢ",
    "पी": "पीङ्",
    "पूर": "पूरी",
    "पूय": "पूयी",
    "पृच": "पृची",
    "प्यायी": "ओप्यायी",
    "प्रछ": "प्रच्छ",
    "प्री": "प्रीञ्",
    "प्रु": "प्रुङ्",
    "प्लु": "प्लुङ्",
}

NO_PREFIX_STRIP = {"डुल", "टुबि"}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_18_na_pa.py")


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
    (bdir / "batch_18_na_pa.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v18";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 18 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 18: enrich na -> plusa (54 core Dhatus with Dhatuvrtti, Sastra quotes & 186 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
