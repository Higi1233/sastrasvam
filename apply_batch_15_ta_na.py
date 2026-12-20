#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 15 Alphabetical Enrichment (ट → णेदृ · Completing ट–ठ–ड–ढ–ण)
==============================================================================
Enriches 33 core Pāṇinian dhātus covering the entire ट–ण section
(टकि → णेदृ, including all major Pāṇinian णोपदेश roots: णट, णद, णम, णश, णह,
णिजिर्, णिदि, णीञ्, णु, णुद, etc.) with Mādhavīya Dhātuvṛtti, Pāṇini Aṣṭādhyāyī,
Bhagavad Gītā, Śrīmad Bhāgavatam, Vālmīki Rāmāyaṇa, Mahābhārata, Nirukta,
Nāṭyaśāstra, and Arthaśāstra citations plus 105 intricate derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Preserves root-initial डु in डुल (never strips it as an it-marker) and separates
  homonyms cleanly (णट 1P vs 10P, डीङ् 1A vs 4A, णिजि 2A vs णिजिर् 3U, णु 2P vs णू 6P).
- Archives batch to batches/batch_15_ta_na.json.
- Bumps sw.js cache to sastrasvam-v15.

Usage (inside C:\sastrasvam):
  py .\apply_batch_15_ta_na.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "टकि",
    "lat": "टङ्कयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"शिलायां टङ्कयति शिल्पी\" (माधवीयधातुवृत्तौ — \"टकि बन्धने चुरादिः परस्मैपदी; इदित्त्वान्नुमागमः — टङ्कयति; टङ्कः = पाषाणदारणायुधं मुद्रा च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), ṭak[i] forms टङ्कयति (ṭaṅkayati — binds, chisels, stamps, or engraves); it yields टङ्कः (stonecutter's chisel, stamped coin, or peak), टङ्कणम् (engraving/typing/borax), and टङ्कशाला (mint).",
    "words": [
      [
        "टङ्कः",
        "stonecutter's chisel / stamped coin / mountain crag"
      ],
      [
        "टङ्कणम्",
        "chiseling / engraving / typing / borax in Āyurveda"
      ],
      [
        "टङ्कशाला",
        "royal mint (where coins are stamped)"
      ],
      [
        "उट्टङ्कनम्",
        "engraving / carving inscriptions onto stone"
      ]
    ]
  },
  {
    "dhatu": "टल",
    "lat": "टलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"टलति वैक्लव्ये\" (माधवीयधातुवृत्तौ — \"टल ट्वल वैक्लव्ये भ्वादिः परस्मैपदी सेट् — टलति; वैक्लव्यं चित्तचाञ्चल्यं व्याकुलता वा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to be perturbed, agitated, or bewildered (टलति — ṭalati, Gaṇa 1P seṭ), this root is preserved in the Dhātuvṛtti and survives in modern Indo-Aryan usage as अटलः (unshakeable, resolute — literally 'never wavering') and टलनम् (wavering/shifting).",
    "words": [
      [
        "टलनम्",
        "perturbation / wavering / agitation"
      ],
      [
        "अटलः",
        "unshakeable / firm / immovable (modern/later Sanskritic usage)"
      ],
      [
        "टलिता",
        "agitated / perplexed"
      ]
    ]
  },
  {
    "dhatu": "टिकृ",
    "lat": "टेकते",
    "gana": 1,
    "pada": "A",
    "quote": "\"टेकते गच्छति\" (माधवीयधातुवृत्तौ — \"टिकृ टीकृ गतौ भ्वादिः आत्मनेपदी सेट्; गुणे टेकते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking guṇa in Gaṇa 1 (टेकते — ṭekate, 'goes, moves, resorts to'), this short-इ counterpart of टीकृ is paired directly with it in Pāṇini's Bhvādi-gaṇa (`टिकृ टीकृ गतौ`).",
    "words": [
      [
        "टेकनम्",
        "moving / going / advancing"
      ],
      [
        "टिकितः",
        "gone / moved"
      ]
    ]
  },
  {
    "dhatu": "टीकृ",
    "lat": "टीकते",
    "gana": 1,
    "pada": "A",
    "quote": "\"ग्रन्थार्थं टीकते विद्वान्\" (माधवीयधातुवृत्तौ — \"टीकृ गतौ भ्वादिः आत्मनेपदी सेट् — टीकते; टीका = व्याख्याग्रन्थः, यया गूढार्थं प्रति गम्यते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Śāstra Tradition",
    "trans": "Meaning to go, approach, or move through a text to elucidate its sense (टीकते — ṭīkate, Gaṇa 1A seṭ), this root gives the celebrated scholarly term टीका (ṭīkā — sub-commentary / gloss on a Bhāṣya or Śāstra, such as Śrīdhara Svāmī's Bhāvārtha-dīpikā ṭīkā on the Bhāgavatam).",
    "words": [
      [
        "टीका",
        "scholarly sub-commentary / gloss explaining a treatise"
      ],
      [
        "टीकाकारः",
        "commentator / author of a ṭīkā"
      ],
      [
        "टीकनम्",
        "commenting / moving through"
      ]
    ]
  },
  {
    "dhatu": "डप",
    "lat": "डपयति / डम्पयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"डपयति सङ्घाते\" (माधवीयधातुवृत्तौ — \"डप डपि सङ्घाते चुरादिः — डपयति, इदिति डम्पयति; सङ्घातः राशीकरणम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10 (Curādi), डप / डपि means to heap up, collect, or gather into a mass (डपयति / डम्पयति — ḍapayati / ḍampayati), preserved in the Pāṇinian Dhātuvṛtti.",
    "words": [
      [
        "डपनम्",
        "accumulating / heaping together"
      ],
      [
        "डपितः",
        "gathered / heaped up"
      ]
    ]
  },
  {
    "dhatu": "डम",
    "lat": "डमति",
    "gana": 1,
    "pada": "P",
    "quote": "\"नृत्तावसाने नटराजराजो ननाद ढक्कां नवपञ्चवारम्।\" (नन्दिकेश्वरकाशिका १ — डमरुध्वनिः माहेश्वरसूत्राणि) (माधवीयधातुवृत्तौ — \"डम शब्दे भ्वादिः — डमति; डमरुः = शिववाद्यम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Nandikeśvara Kāśikā · Mādhavīya Dhātuvṛtti",
    "trans": "An onomatopoeic root meaning to sound or beat rhythmically like a drum (डमति — ḍamati), yielding डमरुः (Lord Śiva's hourglass hand-drum from which the 14 Māheśvara-sūtras of Pāṇini emanated), डमरः (uproar/tumult), and आडम्बरः (drumbeat, pomp, ostentation).",
    "words": [
      [
        "डमरुः",
        "Lord Śiva's hourglass hand-drum (source of the Māheśvara-sūtras)"
      ],
      [
        "आडम्बरः",
        "loud drumbeat / pomp / outward show or ostentation"
      ],
      [
        "डमरः",
        "tumult / uproar / fray"
      ],
      [
        "डिण्डिमः",
        "war-drum / kettle-drum"
      ]
    ]
  },
  {
    "dhatu": "डीङ्",
    "lat": "डयते",
    "gana": 1,
    "pada": "A",
    "quote": "\"विहायसा डयते खगः / उड्डयते\" (माधवीयधातुवृत्तौ — \"डीङ् विहायसा गतौ भ्वादिः आत्मनेपदी सेट् — डयते; दिवादौ तु डीयते; क्तप्रत्यये डीनः, उड्डीनः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "The primary Sanskrit verb for flying or soaring through the sky (डयते 1A / डीयते 4A — ḍayate / ḍīyate, seṭ); with उत् (उड्डयते — uḍḍayate, 'flies upward'), it gives उड्डयनम् (flight/aviation — modern Sanskrit for civil aviation) and उड्डीनः (flown aloft).",
    "words": [
      [
        "डयनम् / उड्डयनम्",
        "flying / soaring aloft / aviation"
      ],
      [
        "उड्डीनः / डीनः",
        "flown upward / soaring"
      ],
      [
        "समुड्डयनम्",
        "rising together into flight"
      ]
    ]
  },
  {
    "dhatu": "डीङ्",
    "lat": "डीयते",
    "gana": 4,
    "pada": "A",
    "quote": "\"उड्डीयते विहगः व्योम्नि\" (माधवीयधातुवृत्तौ — \"डीङ् विहायसा गतौ दिवादिः आत्मनेपदी सेट् — डीयते, डीयेते, डीयन्ते; भ्वादौ तु डयते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "The Gaṇa 4 (Divādi, Ātmanepada) entry of डीङ् (`डीयते` — ḍīyate, 'flies/soars through the air'), taking the śyan suffix without guṇa and forming the same past participle डीनः / उड्डीनः as its Gaṇa 1 counterpart.",
    "words": [
      [
        "उड्डीयमानः",
        "soaring upward in flight (śānac participle)"
      ],
      [
        "प्रडीनम्",
        "flying forward / swift flight of a bird"
      ],
      [
        "समुड्डीनम् / अवडीनम्",
        "swooping down in flight"
      ]
    ]
  },
  {
    "dhatu": "डुल",
    "lat": "डोलयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"डोलयति दोलायां कृष्णम्\" (माधवीयधातुवृत्तौ — \"डुल उत्क्षेपे चुरादिः परस्मैपदी सेट् — डोलयति; उत्क्षेपो दोलनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to toss upward, rock, or swing to and fro (डोलयति — ḍolayati, Gaṇa 10P seṭ), this root yields डोला / दोला (swing, palanquin, festival swing of Rādhā-Kṛṣṇa in Dolotsava) and दोलायमानः (wavering, oscillating in doubt).",
    "words": [
      [
        "डोला / दोला",
        "swing / palanquin / litter (e.g. Dola-yātrā)"
      ],
      [
        "डोलनम् / दोलनम्",
        "swinging / oscillating"
      ],
      [
        "दोलायमानः",
        "wavering / undecided / swinging back and forth"
      ]
    ]
  },
  {
    "dhatu": "ढौकृ",
    "lat": "ढौकते",
    "gana": 1,
    "pada": "A",
    "quote": "\"उपायनं राज्ञे उपढौकयति\" (काव्यप्रयोगे / माधवीयधातुवृत्तौ — \"ढौकृ गतौ भ्वादिः आत्मनेपदी सेट् — ढौकते; णिचि उपढौकयति = उपायनरूपेण समर्पयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Classical Kāvya",
    "trans": "Meaning to approach or draw near (ढौकते — ḍhaukate, Gaṇa 1A seṭ), this root is best known in its prefixed causative form उपढौकयति ('brings near as an offering/gift to a king or Guru'), giving उपढौकनम् (ceremonial gift/tribute).",
    "words": [
      [
        "उपढौकनम्",
        "ceremonial offering / gift / respectful tribute"
      ],
      [
        "ढौकनम्",
        "approaching / bringing near"
      ],
      [
        "उपढौकितः",
        "presented / offered respectfully"
      ]
    ]
  },
  {
    "dhatu": "णट",
    "lat": "नटति",
    "gana": 1,
    "pada": "P",
    "quote": "\"नृत्तावसाने नटराजराजः\" (नन्दिकेश्वरकाशिका १) (पाणिनीयसूत्रे 'णो नः' ६.१.६५ तथा 'मितां ह्रस्वः' ६.४.९२ — \"णट नृतौ भ्वादिः घटादिः — नटति; णिचि नटयति; नटतीति नटः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Encoded with initial ण in the Dhātupāṭha (becoming न by Pāṇini 6.1.65 → नटति, 'dances, mimes, acts'), this ghaṭādi root keeps a short vowel in its causative (नटयति). It gives नटः (actor/dancer), नटराजः (Lord Śiva as Cosmic Dancer), and नटी (actress).",
    "words": [
      [
        "नटः / नटी",
        "actor / classical dancer / actress"
      ],
      [
        "नटराजः",
        "Lord Śiva — Supreme King of Dance"
      ],
      [
        "नटनम्",
        "dancing / dramatic acting"
      ],
      [
        "नाट्यम् / नाटकम्",
        "dramatic art / classical Sanskrit play (Bharata's Nāṭyaśāstra)"
      ]
    ]
  },
  {
    "dhatu": "णट",
    "lat": "नाटयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"नाटयति रङ्गस्थले सूत्रधारः\" (नाट्यशास्त्रपरम्परायाम् / माधवीयधातुवृत्तौ — \"णट अवस्पन्दने चुरादिः — नाटयति; अभिनयं करोति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Nāṭyaśāstra Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "The Gaṇa 10 (Curādi) entry of णट takes vṛddhi to form नाटयति (nāṭayati — dramatizes, enacts on stage, mimics with abhinaya), appearing constantly in Sanskrit stage directions (`ततः प्रविशति ... नाटयन्`).",
    "words": [
      [
        "नाटकम् / नाटिका",
        "classical Sanskrit drama / short play"
      ],
      [
        "नाट्यशास्त्रम्",
        "Bharata Muni's foundational treatise on drama, music, and dance"
      ],
      [
        "नाटितः / अभिनाटितः",
        "enacted / mimed on stage"
      ]
    ]
  },
  {
    "dhatu": "णद",
    "lat": "नदति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तस्य सञ्जनयन्हर्षं कुरुवृद्धः पितामहः। सिंहनादं विनद्योच्चैः शङ्खं दध्मौ प्रतापवान्॥\" (श्रीमद्भगवद्गीता १.१२) (माधवीयधातुवृत्तौ — \"णद अव्यक्ते शब्दे भ्वादिः — नदति; प्रपूर्वः णत्वेन प्रणदति; नदति शब्दायते इति नदी\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Nirukta · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to resound, roar, or hum deeply (नदति — nadati; reverts to ण after प्र → प्रणदति by Pāṇini 8.4.14). In Bhagavad Gītā 1.12, Grandfather Bhīṣma roars a lion's roar (siṁhanādaṁ vinadya); Yāska's Nirukta derives नदी (river — 'she who murmurs/resounds as she flows') and नादब्रह्म (sacred primordial sound) from this root.",
    "words": [
      [
        "नादः / नादब्रह्म",
        "sacred resonant sound / primordial cosmic vibration"
      ],
      [
        "नदी / नदः",
        "flowing river (fem. नदी; large western/male river नदः like Sindhu/Brahmaputra)"
      ],
      [
        "सिंहनादः",
        "lion's roar / fearless battle-cry (Gītā 1.12)"
      ],
      [
        "निनादः / प्रणदः",
        "deep resonance / loud roar"
      ]
    ]
  },
  {
    "dhatu": "णभ",
    "lat": "नभते / नभ्यति",
    "gana": 1,
    "pada": "A",
    "quote": "\"नभःस्पृशं दीप्तमनेकवर्णम्\" (श्रीमद्भगवद्गीता ११.२४ — 'नभः' आकाशः) (माधवीयधातुवृत्तौ — \"णभ हिंसायां भ्वादौ नभते, दिवादौ नभ्यति, क्र्यादौ नभ्नाति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Conjugated across Gaṇas 1A (नभते), 4P (नभ्यति), and 9P (नभ्नाति, 'injures, bursts forth'), this root is traditionally linked to नभस् (the vast sky/firmament — Bhagavad Gītā 11.24 `नभःस्पृशम्` 'touching the sky') and नाभिः (navel / central hub of a wheel).",
    "words": [
      [
        "नभः / नभस्",
        "sky / firmament / atmosphere (Gītā 11.24)"
      ],
      [
        "नाभिः",
        "navel / central hub of a wheel (e.g. पद्मनाभः)"
      ],
      [
        "नभश्चरः",
        "sky-wanderer / bird / celestial being"
      ]
    ]
  },
  {
    "dhatu": "णम",
    "lat": "नमति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तस्मात्प्रणम्य प्रणिधाय कायं प्रसादये त्वामहमीशमीड्यम्।\" (श्रीमद्भगवद्गीता ११.४४) तथा च श्रीमद्भागवते — \"नमो भगवते वासुदेवाय।\" (पाणिनीयसूत्रे 'णो नः' ६.१.६५ तथा 'उपसर्गादसमासेऽपि णोपदेशस्य' ८.४.१४ — नमति, परन्तु प्र + णम = प्रणमति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Pāṇini Aṣṭādhyāyī",
    "trans": "The textbook illustration of Pāṇini's णोपदेश (initial-ṇa) design: bare णम becomes नमति (6.1.65), but after प्र or परि it flips back to retroflex ण by 8.4.14 (प्रणमति, प्रणामः, प्रणम्य — Bhagavad Gītā 11.44: 'Therefore, bowing low [praṇamya] and prostrating my body, I seek Your grace, O adorable Lord').",
    "words": [
      [
        "नमः / नमस्कारः",
        "reverent salutation (governing Chaturthī: नमः शिवाय)"
      ],
      [
        "प्रणामः / प्रणतिः",
        "respectful prostration / bowing low (णत्व by 8.4.14)"
      ],
      [
        "नम्रता / विनम्रता",
        "humility / modesty / gentleness"
      ],
      [
        "उन्नतिः / अवनतिः",
        "elevation / progress vs decline / downfall"
      ],
      [
        "नतः / प्रणतः",
        "bowed down / surrendered devotee"
      ]
    ]
  },
  {
    "dhatu": "णय",
    "lat": "नयते",
    "gana": 1,
    "pada": "A",
    "quote": "\"नयते गच्छति रक्षति वा\" (माधवीयधातुवृत्तौ — \"णय गतौ रक्षणे च भ्वादिः आत्मनेपदी सेट् — नयते; प्रणयते; णीञ्-धातोस्तु अनिट् उभयपदी नयति/नयते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A distinct seṭ 1st-class Ātmanepada root (नयते — nayate, 'goes, moves, protects'), carefully distinguished by grammarians from the far more famous aniṭ Ubhayapada root णीञ् (नयति/नयते — 'leads').",
    "words": [
      [
        "नयः",
        "prudent guidance / statecraft / protective policy"
      ],
      [
        "नयनम्",
        "moving / protecting (also eye/leading from णीञ्)"
      ]
    ]
  },
  {
    "dhatu": "णश",
    "lat": "नश्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"स्मृतिभ्रंशाद्बुद्धिनाशो बुद्धिनाशात्प्रणश्यति।\" (श्रीमद्भगवद्गीता २.६३) तथा च गीतायाम् ९.३१ — \"कौन्तेय प्रतिजानीहि न मे भक्तः प्रणश्यति।\" (पाणिनीयसूत्रे 'रधादिभ्यश्च' ७.२.४५ वेट् — नशिष्यति / नङ्क्ष्यति; प्रपूर्वः प्रणश्यति ८.४.१४; क्तप्रत्यये नष्टः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A Radhādi & Puṣādi Gaṇa 4P Veṭ root (नश्यति; after प्र → प्रणश्यति by 8.4.14; future नशिष्यति or नङ्क्ष्यति). Immortalized in Bhagavad Gītā 2.63 ('From loss of intelligence one perishes [praṇaśyati]') and Kṛṣṇa's supreme assurance in Gītā 9.31: 'O Kaunteya, proclaim boldly that My devotee NEVER perishes (na me bhaktaḥ praṇaśyati)!'",
    "words": [
      [
        "नाशः / विनाशः",
        "destruction / ruin / disappearance (Gītā 2.63, 4.8)"
      ],
      [
        "नष्टः",
        "lost / destroyed / vanished (Gītā 18.73: नष्टो मोहः)"
      ],
      [
        "अविनाशी",
        "imperishable / indestructible (epithet of the Ātman, Gītā 2.17)"
      ],
      [
        "प्रणाशः",
        "total ruin / utter loss"
      ]
    ]
  },
  {
    "dhatu": "णस",
    "lat": "नसते",
    "gana": 1,
    "pada": "A",
    "quote": "\"नसते कौटिल्ये\" (माधवीयधातुवृत्तौ — \"णस कौटिल्ये भ्वादिः आत्मनेपदी सेट् — नसते; नासिका = घ्राणेन्द्रियम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to bend, curve, or act crookedly (नसते — nasate, Gaṇa 1A seṭ), preserved in the Dhātuvṛtti and linked by Uṇādi etymologists to नासा / नासिका (the curved bridge of the nose).",
    "words": [
      [
        "नासा / नासिका",
        "nose (e.g. नासिकाग्रम् in Gītā 6.13)"
      ],
      [
        "नासिक्यः",
        "nasalized sound in Sanskrit phonetics"
      ]
    ]
  },
  {
    "dhatu": "णह",
    "lat": "नह्यति / नह्यते",
    "gana": 4,
    "pada": "U",
    "quote": "\"सन्नद्धः कवची खड्गी\" (महाभारते युद्धपर्वसु) (पाणिनीयसूत्रे 'नहो धः' ८.२.३४ — हकारस्य धकारे 'नद्धः', 'सन्नद्धः', 'उपानह् / उपानत्'; दिवादिः उभयपदी अनिट् — नह्यति, नह्यते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 4 Ubhayapada root meaning to tie, bind, or strap on armor (नह्यति / नह्यते). By Pāṇini 8.2.34 (naho dhaḥ), its final ह् becomes ध् before consonants, giving the iconic forms सन्नद्धः (girded in armor / fully prepared), नद्धः (bound), and उपानह् (sandal/footwear — literally 'tied under the foot').",
    "words": [
      [
        "सन्नद्धः",
        "girded in armor / fully equipped and ready for action"
      ],
      [
        "नद्धः / पिनद्धः",
        "bound / tied / fastened / adorned"
      ],
      [
        "उपानह् (उपानत्)",
        "sandal / shoe ('tied underneath the foot' — Pāṇini 8.2.34)"
      ],
      [
        "सन्नाहः",
        "armor / mail-coat / full preparation"
      ]
    ]
  },
  {
    "dhatu": "णिक्ष",
    "lat": "निक्षति",
    "gana": 1,
    "pada": "P",
    "quote": "\"निक्षति चुम्बति\" (माधवीयधातुवृत्तौ — \"णिक्ष चुम्बने भ्वादिः परस्मैपदी सेट् — निक्षति; प्रपूर्वः प्रणिक्षति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A 1st-class Parasmaipada seṭ root meaning to kiss (निक्षति — nikṣati; with प्र → प्रणिक्षति by 8.4.14), paired semantically with णिसि (2A निंस्ते) and चुबि (1P चुम्बति) in the Dhātupāṭha.",
    "words": [
      [
        "निक्षणम्",
        "kissing"
      ],
      [
        "निक्षितः",
        "kissed"
      ]
    ]
  },
  {
    "dhatu": "णिजि",
    "lat": "निङ्क्ते",
    "gana": 2,
    "pada": "A",
    "quote": "\"निङ्क्ते शुद्धौ\" (माधवीयधातुवृत्तौ — \"णिजि शुद्धौ अदादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — निङ्क्ते, निञ्जाते, निञ्जते; प्रपूर्वः प्रणिङ्क्ते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), this Gaṇa 2 (Adādi) Ātmanepada root forms निङ्क्ते (niṅkte — purifies, cleanses, washes), distinct from the Gaṇa 3 reduplicated root णिजिर् (नेनेक्ति).",
    "words": [
      [
        "निञ्जनम्",
        "cleansing / purifying"
      ],
      [
        "निङ्क्तः",
        "purified / cleansed"
      ]
    ]
  },
  {
    "dhatu": "णिजिर्",
    "lat": "नेनेक्ति / नेनिक्ते",
    "gana": 3,
    "pada": "U",
    "quote": "\"पादाववनेनिक्ते / निर्णेजकः\" (पाणिनीयसूत्रे 'निजां त्रयाणां गुणः श्लौ' ७.४.७५ — \"अभ्यासस्य गुणे नेनेक्ति, नेनिक्ते; जुहोत्यादिः उभयपदी अनिट्; क्तप्रत्यये निक्तः, निर्णीक्तः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "One of the three famous Gaṇa 3 roots (निज्, विज्, विष्) that take guṇa in their reduplicated syllable by Pāṇini 7.4.75 to form नेनेक्ति / नेनिक्ते ('washes, cleanses, nourishes'). Yields अवनेजनम् (ritual washing of hands/feet), निर्णेजकः (washerman), and निर्णीक्तः (spotlessly washed).",
    "words": [
      [
        "अवनेजनम्",
        "ritual washing of hands and feet in śrāddha / Vedic rites"
      ],
      [
        "निर्णेजकः",
        "washerman / launderer"
      ],
      [
        "निर्णिक्तः / निक्तः",
        "washed clean / spotless / purified"
      ],
      [
        "नेजनम्",
        "washing / cleansing"
      ]
    ]
  },
  {
    "dhatu": "णिदि",
    "lat": "निन्दति",
    "gana": 1,
    "pada": "P",
    "quote": "\"अवाच्यवादांश्च बहून्वदिष्यन्ति तवाहिताः। निन्दन्तस्तव सामर्थ्यं ततो दुःखतरं नु किम्॥\" (श्रीमद्भगवद्गीता २.३६) तथा च गीतायाम् १२.१९ — \"तुल्यनिन्दास्तुतिर्मौनी\" (माधवीयधातुवृत्तौ — \"णिदि कुत्सायां भ्वादिः; इदित्त्वान्नुमागमः — निन्दति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), ṇid[i] forms निन्दति (nindati — blames, criticizes, disparages). Appears in Bhagavad Gītā 2.36 ('Your enemies will speak many unseemly words, disparaging [nindantaḥ] your prowess') and Gītā 12.19 praising the devotee who treats praise and blame (nindā-stuti) equally.",
    "words": [
      [
        "निन्दा",
        "blame / censure / criticism (Gītā 12.19)"
      ],
      [
        "निन्दितः / अनिन्दितः",
        "censured vs blameless / irreproachable"
      ],
      [
        "निन्द्यः / निन्दनीयः",
        "blameworthy / reprehensible"
      ],
      [
        "निन्दकः",
        "critic / fault-finder / detractor"
      ]
    ]
  },
  {
    "dhatu": "णिदृ",
    "lat": "नेदति / नेदते",
    "gana": 1,
    "pada": "U",
    "quote": "\"नेदति नेदते वा कुत्सासन्निकर्षयोः\" (माधवीयधातुवृत्तौ — \"णेदृ (णिदृ) कुत्सासन्निकर्षयोः भ्वादिः उभयपदी सेट् — नेदति, नेदते; नेदीयः = अत्यन्तसमीपम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Listed in the Dhātupāṭha as णेदृ (with variant णिदृ), this 1st-class Ubhayapada root forms नेदति / नेदते ('censures or draws near') and is connected in lexicons with नेदीयस् / नेदिष्ठः ('nearer / nearest', the irregular comparatives of अन्तिक by Pāṇini 5.3.63).",
    "words": [
      [
        "नेदीयस् / नेदिष्ठः",
        "nearer / nearest (irregular comparative/superlative of अन्तिक)"
      ],
      [
        "नेदनम्",
        "approaching / censuring"
      ]
    ]
  },
  {
    "dhatu": "णिश",
    "lat": "नेशति",
    "gana": 1,
    "pada": "P",
    "quote": "\"या निशा सर्वभूतानां तस्यां जागर्ति संयमी।\" (श्रीमद्भगवद्गीता २.६९ — 'निशा' रात्रिः) (माधवीयधातुवृत्तौ — \"णिश समाधौ भ्वादिः परस्मैपदी सेट् — नेशति; प्रणेशति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to meditate or be absorbed in stillness (नेशति — neśati, Gaṇa 1P seṭ), this root is linked by traditional etymologists to निशा (night — the serene time when worldly activity subsides, famously used in Bhagavad Gītā 2.69) and निशीथः (midnight).",
    "words": [
      [
        "निशा",
        "night / stillness (Gītā 2.69)"
      ],
      [
        "निशीथः",
        "midnight (the sacred hour of Śrī Kṛṣṇa's birth / Śivarātri)"
      ],
      [
        "निशाकरः / निशाचरः",
        "the Moon ('night-maker') / night-prowler or rākṣasa"
      ]
    ]
  },
  {
    "dhatu": "णिसि",
    "lat": "निंस्ते",
    "gana": 2,
    "pada": "A",
    "quote": "\"निंस्ते चुम्बति\" (माधवीयधातुवृत्तौ — \"णिसि चुम्बने अदादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — निंस्ते, निंसाते, निंसते; प्रपूर्वः प्रणिंस्ते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An i-marked (idit → nasal insertion) Gaṇa 2 (Adādi) Ātmanepada root meaning to kiss or touch affectionately (निंस्ते — niṁste; with प्र → प्रणिंस्ते by 8.4.14).",
    "words": [
      [
        "निंसनम्",
        "kissing / touching gently"
      ],
      [
        "निंसितः",
        "kissed"
      ]
    ]
  },
  {
    "dhatu": "णीञ्",
    "lat": "नयति / नयते",
    "gana": 1,
    "pada": "U",
    "quote": "\"ततस्ततो नियम्यैतदात्मन्येव वशं नयेत्।\" (श्रीमद्भगवद्गीता ६.२६) तथा च गीतायाम् १८.७८ — \"ध्रुवा नीतिर्मतिर्मम।\" (पाणिनीयसूत्रे 'णो नः' ६.१.६५ + 'उपसर्गादसमासेऽपि णोपदेशस्य' ८.४.१४ — नयति/नयते, परन्तु प्र + णीञ् = प्रणयति, प्रणयः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the richest Ubhayapada roots in Sanskrit (नयति P / नयते A, 'leads, guides, carries, conducts'; switches to ण after प्र/परि → प्रणयति, परिणयति by 8.4.14). In Bhagavad Gītā 6.26: 'One should bring (nayet) the wandering mind back under the control of the Self.' Yields dozens of foundational cultural words.",
    "words": [
      [
        "नेता / नायकः",
        "leader / guide / hero (tṛc / ṇvul)"
      ],
      [
        "नीतिः",
        "moral conduct / wisdom / statesmanship (Gītā 18.78)"
      ],
      [
        "न्यायः",
        "logic / justice / Nyāya philosophy (नि + आय/णी)"
      ],
      [
        "विनयः",
        "humility / discipline / refinement (Gītā 5.18: विद्याविनयसम्पन्ने)"
      ],
      [
        "प्रणयः / परिणयः",
        "affectionate love / sacred wedding ceremony (णत्व by 8.4.14)"
      ],
      [
        "नयनम् / उपनयनम्",
        "eye ('that which leads') / sacred thread initiation ceremony"
      ],
      [
        "अभिनयः",
        "dramatic expression / acting in Nāṭyaśāstra"
      ]
    ]
  },
  {
    "dhatu": "णील",
    "lat": "नीलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"नीलोत्पलदलश्यामम्\" (ध्यानश्लोकेषु / श्रीमद्भागवते) (माधवीयधातुवृत्तौ — \"णील वर्णे भ्वादिः परस्मैपदी सेट् — नीलति; नीलः = श्यामवर्णः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to be dark blue, sapphire-hued, or to dye dark blue (नीलति — nīlati, Gaṇa 1P seṭ), this root yields नीलः (sapphire-blue / indigo), नीलकण्ठः (Lord Śiva), and नीलोत्पलम् (blue lotus — classic comparison for Lord Kṛṣṇa's & Śrī Rāma's complexion).",
    "words": [
      [
        "नीलः / नीलम्",
        "dark blue / sapphire / indigo"
      ],
      [
        "नीलकण्ठः",
        "Lord Śiva (blue-throated after drinking Hālāhala) / peacock"
      ],
      [
        "नीलोत्पलम्",
        "blue lotus"
      ],
      [
        "नीलिमा",
        "deep blueness / azure luster"
      ]
    ]
  },
  {
    "dhatu": "णीव",
    "lat": "नीवति",
    "gana": 1,
    "pada": "P",
    "quote": "\"नीवति स्थौल्ये\" (माधवीयधातुवृत्तौ — \"णीव स्थौल्ये भ्वादिः परस्मैपदी सेट् — नीवति; नीवी = वस्त्रग्रन्थिः मूलधनं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Arthaśāstra Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to grow stout, plump, or substantial (नीवति — nīvati, Gaṇa 1P seṭ), this root is associated with नीवी (nīvī — both the tucked waist-knot of a garment and, in Kauṭilya's Arthaśāstra and inscriptions, 'principal capital / permanent endowment').",
    "words": [
      [
        "नीवी",
        "capital fund / permanent endowment (Arthaśāstra) / garment waist-knot"
      ],
      [
        "नीवनम्",
        "growing stout / swelling"
      ]
    ]
  },
  {
    "dhatu": "णु",
    "lat": "नौति",
    "gana": 2,
    "pada": "P",
    "quote": "\"नौमीड्य तेऽभ्रवपुषे तडिदम्बराय।\" (श्रीमद्भागवतम् १०.१४.१ — ब्रह्मस्तुतिः) (पाणिनीयसूत्रे 'तुस्तुशम्यमः सार्वधातुके' / 'उतो वृद्धिर्लुकि हलि' ७.३.८९ — नौति, नौमि; प्रकर्षेण नूयते इति प्रणवः ॐ)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Pāṇini Aṣṭādhyāyī",
    "trans": "A Gaṇa 2 (Adādi) root taking vṛddhi in strong active forms (नौति, नौमि — 'praises, extols, hymns'). Opens Lord Brahmā's celebrated prayer in Śrīmad Bhāgavatam 10.14.1 ('O adorable Lord, I praise [naumi] You!') and is the traditional etymology of प्रणवः (Praṇava — the sacred syllable Oṁ, 'that by which the Supreme is gloriously praised').",
    "words": [
      [
        "प्रणवः",
        "the sacred syllable Oṁ (प्र + णु — Gītā 7.8: प्रणवः सर्ववेदेषु)"
      ],
      [
        "नुतिः / सन्नुतिः",
        "hymn of praise / eulogy"
      ],
      [
        "नुतः / सन्नुतः",
        "praised / extolled"
      ],
      [
        "नवनम्",
        "praising / glorifying"
      ]
    ]
  },
  {
    "dhatu": "णुद",
    "lat": "नुदति / नुदते",
    "gana": 6,
    "pada": "U",
    "quote": "\"अथ केन प्रयुक्तोऽयं पापं चरति पूरुषः\" (श्रीमद्भगवद्गीता ३.३६ संदर्भः — प्रणुदति / नुन्नः) (पाणिनीयसूत्रे 'नुदविदोन्दत्राघ्राह्रीभ्योऽन्यतरस्याम्' ८.२.५६ — क्तप्रत्यये नुन्नः / नुत्तः; तुदादिः उभयपदी अनिट् — नुदति, नुदते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 6 (Tudādi, Ubhayapada) root meaning to push, impel, drive away, or dispel (नुदति / नुदते; with प्र → प्रणुदति by 8.4.14). By Pāṇini 8.2.56, its past participle has two valid forms: नुन्नः or नुत्तः ('impelled/driven'). Gives विनोदः (amusement/driving away gloom) and प्रणोदः (impulse/motivation).",
    "words": [
      [
        "विनोदः",
        "delight / recreation / dispelling gloom (वि + णुद)"
      ],
      [
        "नोदनम् / प्रणोदनम्",
        "impelling / driving / propulsion"
      ],
      [
        "नुन्नः / नुत्तः",
        "impelled / driven / dispelled (Pāṇini 8.2.56)"
      ],
      [
        "दुःखविनोदः",
        "removal of sorrow / solace"
      ]
    ]
  },
  {
    "dhatu": "णू",
    "lat": "नुवति",
    "gana": 6,
    "pada": "P",
    "quote": "\"नुवति स्तौति परमेश्वरम्\" (माधवीयधातुवृत्तौ — \"णू स्तवने तुदादिः परस्मैपदी सेट्; उवङ् आदेशे — नुवति, नुवतः, नुवन्ति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "The long-ऊ Gaṇa 6 (Tudādi) counterpart of णु (2P नौति), taking uvaṅ-substitution (6.4.77) to form नुवति (nuvati — praises, extols in hymns).",
    "words": [
      [
        "नुवनम्",
        "praising / chanting hymns"
      ],
      [
        "नूतः / प्रणुतः",
        "praised / glorified"
      ]
    ]
  },
  {
    "dhatu": "णेदृ",
    "lat": "नेदति / नेदते",
    "gana": 1,
    "pada": "U",
    "quote": "\"नेदति सन्निकर्षे कुत्सायां च\" (माधवीयधातुवृत्तौ — \"णेदृ कुत्सासन्निकर्षयोः भ्वादिः उभयपदी सेट् — नेदति, नेदते; पाठान्तरे णिदृ\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Recorded in Pāṇini's Dhātupāṭha under णेदृ (with variant णिदृ), this 1st-class Ubhayapada seṭ root means to draw close or criticize (नेदति / नेदते — nedati / nedate).",
    "words": [
      [
        "नेदनम्",
        "drawing close / censuring"
      ],
      [
        "नेदितः",
        "approached / criticized"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "टङ्क": "टकि",
    "टिक": "टिकृ",
    "टीक": "टीकृ",
    "ढौक": "ढौकृ",
    "णट": "णट",
    "निन्द": "णिदि",
    "नी": "णीञ्",
    "नम्": "णम",
    "नश्": "णश",
    "नह्": "णह",
    "नुद्": "णुद",
}

NO_PREFIX_STRIP = {"डुल", "टुबि"}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_15_ta_na.py")


def strip_it(s: str) -> str:
    """Strip Pāṇinian it-markers while preserving internal viramas, vowel lengths, and true डुल root."""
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
    (bdir / "batch_15_ta_na.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v15";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 15 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 15: enrich ta -> na (33 core Dhatus with Dhatuvrtti, Sastra quotes & 105 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
