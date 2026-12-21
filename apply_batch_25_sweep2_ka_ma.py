#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 25 · Sweep 2 Part 1 (क → म High-Impact Gap-Fillers)
======================================================================
Enriches 51 high-impact Pāṇinian dhātus across क → म skipped
during Sweep 1 (कॄत/कीर्तयति, कूज, कुह, कुथ, क्षद, क्षिणु, क्षु, खर्व,
गन्ध, गुण, गुठि/गुण्ठयति, गुध, गुर्वी, घृणु, चायृ, चञ्चु, छृदिर्, णृ,
तुर, त्वगि, तुह, दम्भु/दभ्नोति, दाशृ, दृभ/सन्दर्भः, द्राघृ, द्राक्षि,
द्यु, ध्वज, ध्वृ/अध्वरः, पत 4A/पत्यते, पथ, पर्व, पुंस्, प्रुष, प्सा,
बर्ह, बिल, बृह 6P, भ्लाशृ, भ्रेषृ, मठ, मडि/मण्डयति, मल्ल, मश, मिश्र,
मुट, मुर, मृक्ष, मेधृ, म्रद, म्लेच्छ) with Mādhavīya Dhātuvṛtti, Pāṇini
Aṣṭādhyāyī, Bhagavad Gītā, Śrīmad Bhāgavatam, Mahābhārata, Vālmīki Rāmāyaṇa,
Patañjali Mahābhāṣya, Ṛgveda, Yajurveda, and Āyurveda citations plus
130 intricate derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Homonym-safe & vowel-length-safe matching with used-ID collision guard
  (keeps पत 4A पत्यते != पतॢ 1P पतति, बृह 6P != बृहि 1P, क्षिणु 8U != क्षि 1P/5P,
  कॄत 10P != कृती 6P != कॄ 6P).
- Archives batch to batches/batch_25_sweep2_ka_ma.json.
- Bumps sw.js cache to sastrasvam-v25.

Usage (inside C:\sastrasvam):
  py .\apply_batch_25_sweep2_ka_ma.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "कॄत",
    "lat": "कीर्तयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"सततं कीर्तयन्तो मां यतन्तश्च दृढव्रताः।\" (श्रीमद्भगवद्गीता ९.१४) (पाणिनीयसूत्रे 'ऋत इद्धातोः' ७.१.१०० + 'हलि च' ८.२.७७ — कीर्तयति; चुरादिः परस्मैपदी सेट् — 'कॄत संशाब्दने')",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 7.1.100 & 8.2.77, long ॠ turns to ईर् before त् to form `कीर्तयति` (kīrtayati — 'glorifies, chants aloud, proclaims the fame of'). Immortalized in Bhagavad Gītā 9.14 ('Ever glorifying [kīrtayantaḥ] Me with firm vow') and anchors कीर्तनम् / संकीर्तनम् (2nd limb of Navadhā Bhakti) and कीर्तिः (enduring fame, Gītā 10.34).",
    "words": [
      [
        "कीर्तिः / सुकीर्तिः",
        "glory / spotless renown (Gītā 2.33, 10.34)"
      ],
      [
        "कीर्तनम् / संकीर्तनम्",
        "devotional chanting of the Lord's Names (2nd limb of Navadhā Bhakti)"
      ],
      [
        "कीर्तितः / परिकीर्तितः",
        "celebrated / declared / glorified (Gītā 18.7)"
      ],
      [
        "अकीर्तिः",
        "infamy / dishonor (Gītā 2.34)"
      ]
    ]
  },
  {
    "dhatu": "कूज",
    "lat": "कूजति",
    "gana": 1,
    "pada": "P",
    "quote": "\"कूजन्तं रामरामेति मधुरं मधुराक्षरम्। आरुह्य कविताशाखां वन्दे वाल्मीकिकोकिलम्॥\" (वाल्मीकिरामायणध्यानश्लोकः) (माधवीयधातुवृत्तौ — \"कूज अव्यक्ते शब्दे भ्वादिः परस्मैपदी सेट् — कूजति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to coo melodiously, warble, or sing sweetly like a cuckoo (`कूजति` — kūjati, Gaṇa 1P seṭ), immortalized in the beloved invocation to Ādikavi Vālmīki: 'I bow to the Vālmīki-cuckoo perched on the branch of poetry, sweetly warbling (kūjantam) Rāma, Rāma!'",
    "words": [
      [
        "कूजनम् / कूजितम्",
        "sweet warbling / melodious cooing of birds"
      ],
      [
        "निकूजनम्",
        "soft humming / chirping in a forest grove"
      ]
    ]
  },
  {
    "dhatu": "कुह",
    "lat": "कुहयते",
    "gana": 10,
    "pada": "A",
    "quote": "\"कुहयते विस्मयमुत्पादयति\" (माधवीयधातुवृत्तौ — \"कुह विस्मापने चुरादिः आत्मनेपदी सेट् — कुहयति / कुहयते; कुहकः = इन्द्रजालिकः वञ्चकश्च, कुहूः = अमावास्या\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10A (`कुहयते` — kuhayate, 'astonishes, conjures wonders, tricks'), this root yields कुहकः (magician/juggler/deceiver), कुहना (hypocritical trickery), and कुहूः (the dark new-moon night / sweet call of the koel).",
    "words": [
      [
        "कुहकः / कुहकविद्या",
        "magician / conjurer / art of illusion"
      ],
      [
        "कुहना",
        "feigned sanctity / trickery"
      ],
      [
        "कुहूः",
        "new-moon night (Amāvāsyā) / call of the Indian cuckoo"
      ]
    ]
  },
  {
    "dhatu": "कुथ",
    "lat": "कुथ्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"कुथ्यति पूतीभवति\" (माधवीयधातुवृत्तौ — \"कुथ पूतीभावे दिवादिः परस्मैपदी सेट् — कुथ्यति; कोथः = पूतीभावः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Suśruta Saṁhitā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to decay, ferment, or putrefy (`कुथ्यति` — kuthyati, Gaṇa 4P seṭ), this root is a standard clinical term in Suśruta Saṁhitā (`कोथः` — tissue necrosis/putrefaction, `कुथितः` — decayed).",
    "words": [
      [
        "कोथः",
        "putrefaction / gangrene / decay in Āyurveda"
      ],
      [
        "कुथितः / अकुथितः",
        "decayed / fetid vs fresh / uncorrupted"
      ]
    ]
  },
  {
    "dhatu": "क्षद",
    "lat": "क्षदते",
    "gana": 1,
    "pada": "A",
    "quote": "\"क्षत्ता विदुरः\" (महाभारते उद्योगपर्वणि — विदुरनीतिः) (माधवीयधातुवृत्तौ — \"क्षद संवरणे भ्वादिः आत्मनेपदी सेट् — क्षदते; क्षत्ता = द्वारपालः सारथिः विदुरश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "A Vedic and Bhvādi Gaṇa 1A root meaning to carve, divide out portions, protect, or cover (`क्षदते` — kṣadate), famed in the Mahābhārata through the noble title क्षत्ता (Kṣattā — royal chamberlain/counselor, the celebrated name of Mahatma Vidura!).",
    "words": [
      [
        "क्षत्ता (क्षत्तृ)",
        "royal chamberlain / doorkeeper / title of Mahatma Vidura in the Mahābhārata"
      ],
      [
        "क्षदनम्",
        "carving / protecting / portioning out"
      ]
    ]
  },
  {
    "dhatu": "क्षिणु",
    "lat": "क्षिणोति / क्षिणुते",
    "gana": 8,
    "pada": "U",
    "quote": "\"क्षिणोति हिनस्ति\" (माधवीयधातुवृत्तौ — \"क्षिणु हिंसायां तनादिः उभयपदी सेट् — क्षिणोति, क्षिणुते; क्तप्रत्यये क्षितः; णोपदेशाद् णत्वम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 8 (Tanādi, Ubhayapada: `क्षिणोति / क्षिणुते`, 'injures, wounds, diminishes, wastes away'), paired with `क्षणु` in Tanādi and distinct from Gaṇa 1P/5P `क्षि` (`क्षयति / क्षिणोति`).",
    "words": [
      [
        "क्षिण्वन्",
        "wasting / diminishing / injuring"
      ],
      [
        "क्षितः",
        "diminished / wasted / injured (kta of क्षिणु)"
      ]
    ]
  },
  {
    "dhatu": "क्षु",
    "lat": "क्षौति",
    "gana": 2,
    "pada": "P",
    "quote": "\"क्षौति क्षवथुं करोति\" (माधवीयधातुवृत्तौ — \"क्षु शब्दे अदादिः परस्मैपदी सेट् — क्षौति, क्षुतः, क्षुवन्ति; क्षवथुः / क्षुतम् = छिक्का\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Caraka Saṁhitā · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 2P seṭ root taking vṛddhi (`क्षौति` — kṣauti, 'sneezes, utters a sharp sound'), yielding क्षवथुः and क्षुतम् (sneezing — listed among the 13 natural urges `अधारणीयवेगाः` never to be suppressed in Caraka Saṁhitā!).",
    "words": [
      [
        "क्षवथुः / क्षुतम्",
        "sneezing (one of the 13 non-suppressible natural urges in Āyurveda)"
      ],
      [
        "क्षवः",
        "sneeze / sharp cough"
      ]
    ]
  },
  {
    "dhatu": "खर्व",
    "lat": "खर्वति",
    "gana": 1,
    "pada": "P",
    "quote": "\"खर्वति दर्पे\" (माधवीयधातुवृत्तौ — \"खर्व दर्पे भ्वादिः परस्मैपदी सेट् — खर्वति; खर्वः = वामनः दशार्बुदसङ्ख्या च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Gaṇita Tradition",
    "trans": "Meaning to act haughtily or diminish (`खर्वति` — kharvati, Gaṇa 1P seṭ), yielding खर्वः (both 'short/dwarfish', as in `खर्वीकृतगर्वः` 'whose pride was humbled/dwarfed', and the classical Indian numeral for ten billion, $10^{10}$!).",
    "words": [
      [
        "खर्वः / खर्वम्",
        "short / humbled in pride · classical numeral 10,000,000,000 (10 billion)"
      ],
      [
        "खर्वीकरणम्",
        "humbling / cutting down to size"
      ]
    ]
  },
  {
    "dhatu": "गन्ध",
    "lat": "गन्धयते",
    "gana": 10,
    "pada": "A",
    "quote": "\"पुण्यो गन्धः पृथिव्यां च तेजश्चास्मि विभावसौ।\" (श्रीमद्भगवद्गीता ७.९) (माधवीयधातुवृत्तौ — \"गन्ध अर्दने चुरादिः आत्मनेपदी सेट् — गन्धयते; गन्धः = सौरभं तन्मात्रं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10A (`गन्धयते` — gandhayate, 'scents, perfumes, injures, requests'), this root yields गन्धः (fragrance / the subtle tanmātra of earth — Bhagavad Gītā 7.9: 'I am the pure fragrance [puṇyo gandhaḥ] of the Earth!'), सुगन्धः (sweet scent), गन्धर्वः (celestial musician), and गान्धारः (the musical note Ga).",
    "words": [
      [
        "गन्धः / सुगन्धः / दुर्गन्धः",
        "fragrance (Gītā 7.9) · sweet perfume · foul odor"
      ],
      [
        "गन्धर्वः",
        "celestial musician (Gītā 10.26: गन्धर्वाणां चित्ररथः)"
      ],
      [
        "गन्धद्रव्यम्",
        "fragrant incense, sandalwood, or aromatic spice"
      ],
      [
        "गन्धकः",
        "sulfur (used in Āyurvedic Rasāyana)"
      ]
    ]
  },
  {
    "dhatu": "गुण",
    "lat": "गुणयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"सत्त्वं रजस्तम इति गुणाः प्रकृतिसम्भवाः।\" (श्रीमद्भगवद्गीता १४.५) (माधवीयधातुवृत्तौ — \"गुण आमन्त्रणे चुरादिः कथादिः परस्मैपदी सेट् — गुणयति; गुणः = सत्त्वादिः, सौजन्यं, गुणनं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the kathādi subgroup of Gaṇa 10P (`गुणयति` — guṇayati, 'multiplies, invites, advises, analyzes qualities'), this towering root yields गुणः (the three cosmic guṇas of Sāṅkhya & Gītā Ch. 14, noble virtue, bowstring, grammatical guṇa-grade `अदेङ् गुणः` 1.1.2) and गुणनम् (multiplication in mathematics).",
    "words": [
      [
        "गुणः / गुणातीतः",
        "cosmic strand (Sattva/Rajas/Tamas, Gītā Ch. 14) · transcending the three guṇas"
      ],
      [
        "निर्गुणः / सगुणः",
        "beyond material attributes vs endowed with auspicious divine attributes"
      ],
      [
        "गुणनम् / गुणितः",
        "multiplication in mathematics · multiplied"
      ],
      [
        "सद्गुणः / गुणी",
        "noble virtue · virtuous / meritorious person"
      ]
    ]
  },
  {
    "dhatu": "गुठि",
    "lat": "गुण्ठयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"अवगुण्ठितवदना\" (काव्येषु / नाटकेषु) (माधवीयधातुवृत्तौ — \"गुठि वेष्टने रक्षणे च चुरादिः; इदित्त्वान्नुमागमः — गुण्ठयति; अवगुण्ठनम् = वस्त्रावरणम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Classical Kāvya · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), guṭh[i] forms `गुण्ठयति` (guṇṭhayati — 'envelops, veils, wraps, protects'), yielding अवगुण्ठनम् (veil/mantle covering the face or concealing a secret) and अवगुण्ठितः (veiled/shrouded).",
    "words": [
      [
        "अवगुण्ठनम्",
        "veil / mantle / covering (ancestor of Hindi 'ghūṅghaṭ')"
      ],
      [
        "अवगुण्ठितः / गुण्ठितः",
        "veiled / shrouded / coated (e.g. भस्मगुण्ठितः)"
      ]
    ]
  },
  {
    "dhatu": "गुध",
    "lat": "गुध्यति / गुध्नाति",
    "gana": 4,
    "pada": "P",
    "quote": "\"गुध्यति परिवेष्टने रोषे क्रीडायां च\" (माधवीयधातुवृत्तौ — \"गुध परिवेष्टने दिवादिः गुध्यति, रोषे क्र्यादिः गुध्नाति, क्रीडायां भ्वादिः गोधते; गोधा = बाहुत्राणम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Conjugated across Gaṇas 4P (`गुध्यति` 'wraps'), 9P (`गुध्नाति` 'is angry'), and 1A (`गोधते` 'sports'), this root gives गोधा (the protective leather armguard worn by archers against bowstring-slap, worn by Arjuna in the Mahābhārata!).",
    "words": [
      [
        "गोधा / गोधाङ्गुलित्रः",
        "archer's leather armguard (Mahābhārata)"
      ],
      [
        "गोधनम्",
        "wrapping / enveloping"
      ]
    ]
  },
  {
    "dhatu": "गुर्वी",
    "lat": "गूर्वति",
    "gana": 1,
    "pada": "P",
    "quote": "\"गूर्वति उद्यमं करोति\" (पाणिनीयसूत्रे 'र्वोरुपधाया दीर्घ इकः' ८.२.७७ इति दीर्घे गूर्वति; भ्वादिः परस्मैपदी सेट् — 'गुर्वी उद्यमने')",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Lengthening उ to ऊ before र्व् by Pāṇini 8.2.77 (`गूर्वति` — gūrvati, 'strives energetically, exerts oneself, uplifts'), paired phonologically with तुर्वी, थुर्वी, दुर्व, and धुर्वी in Bhvādi.",
    "words": [
      [
        "गूर्वणम्",
        "earnest exertion / uplifting effort"
      ],
      [
        "गूर्णः",
        "exerted / lifted"
      ]
    ]
  },
  {
    "dhatu": "घृणु",
    "lat": "घृणोति / घृणुते",
    "gana": 8,
    "pada": "U",
    "quote": "\"घृणोति दीप्यते / घृणा\" (माधवीयधातुवृत्तौ — \"घृणु दीप्तौ तनादिः उभयपदी सेट् — घृणोति, घृणुते; घृणिः = सूर्यकिरणः, घृणा = करुणा जुगुप्सा च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 8U (Tanādi) root (`घृणोति / घृणुते` — 'glows fiercely, shines warmly, feels deep emotion'), giving घृणिः (fiery ray of the Sun — famous in `घृणिः सूर्य आदित्योम्`!) and घृणा (remarkably meaning BOTH tender compassion in older Sanskrit/epics AND intense disgust/aversion!).",
    "words": [
      [
        "घृणिः",
        "radiant solar ray / the Sun (`घृणिः सूर्य आदित्यः`)"
      ],
      [
        "घृणा",
        "compassion (in older epics) · disgust / revulsion / hatred"
      ],
      [
        "घृणितः / घृण्यः",
        "despicable / loathsome"
      ]
    ]
  },
  {
    "dhatu": "चायृ",
    "lat": "चायति / चायते",
    "gana": 1,
    "pada": "U",
    "quote": "\"अपचायति गुरुं शिष्यः\" (माधवीयधातुवृत्तौ — \"चायृ पूजानिशामनयोः भ्वादिः उभयपदी सेट् — चायति, चायते; अपचायति = पूजयति, अपचितिः = पूजा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "A refined Gaṇa 1U seṭ root meaning to revere, worship, honor, or observe attentively (`चायति / चायते` — cāyati / cāyate; especially with अप → `अपचायति` 'pays deep reverence', Pāṇini 3.3.41). Yields अपचितिः (reverent homage/worship — distinct from अपचयः 'decline' from चिञ्!).",
    "words": [
      [
        "अपचितिः",
        "reverent worship / honoring a deity or Guru (अप + चायृ)"
      ],
      [
        "अपचायितः",
        "honored / revered"
      ],
      [
        "चायनम्",
        "observing attentively / honoring"
      ]
    ]
  },
  {
    "dhatu": "चञ्चु",
    "lat": "चञ्चति",
    "gana": 1,
    "pada": "P",
    "quote": "\"चञ्चति गच्छति\" (माधवीयधातुवृत्तौ — \"चञ्चु गत्यर्थे भ्वादिः परस्मैपदी सेट् — चञ्चति; चञ्चुः = पक्षिमुखं प्रवीणश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to leap, move lightly, or dance (`चञ्चति` — cañcati, Gaṇa 1P seṭ), yielding चञ्चुः (a bird's beak, and the suffix `-चञ्चुः` denoting someone celebrated/renowned in a field, Pāṇini 5.2.26 `तेन वित्तश्चुञ्चुप्-चणपौ`!) and चञ्चरीकः (bumblebee).",
    "words": [
      [
        "चञ्चुः",
        "bird's beak / renowned expert (e.g. विद्याचञ्चुः)"
      ],
      [
        "चञ्चरीकः",
        "hovering bumblebee (in Sanskrit kāvya)"
      ]
    ]
  },
  {
    "dhatu": "छृदिर्",
    "lat": "छृणत्ति / छृन्त्ते",
    "gana": 7,
    "pada": "U",
    "quote": "\"छृणत्ति दीप्यते क्रीडति वा\" (पाणिनीयसूत्रे 'सेऽसिचि कृतचृतच्छदतृदनृतः' ७.२.५७ — लृटि छर्दिष्यति / छर्त्स्यति; रुधादिः उभयपदी सेट् — छृणत्ति, छृन्त्ते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Cited directly in Pāṇini 7.2.57 (`सेऽसिचि कृतचृतच्छदतृदनृतः` — allowing optional iṭ in Lṛṭ: `छर्दिष्यति / छर्त्स्यति`), this Gaṇa 7U (Rudhādi) root `छृणत्ति / छृन्त्ते` means to shine brightly, kindle, or play joyfully.",
    "words": [
      [
        "छर्दनम्",
        "shining / kindling / sporting"
      ],
      [
        "छृण्णः",
        "kindled / shone"
      ]
    ]
  },
  {
    "dhatu": "णृ",
    "lat": "नृणाति",
    "gana": 9,
    "pada": "P",
    "quote": "\"नारायणं नमस्कृत्य नरं चैव नरोत्तमम्।\" (महाभारतम् १.१.१ — मङ्गलाचरणम्) (माधवीयधातुवृत्तौ — \"णृ नये क्र्यादिः परस्मैपदी सेट् — नृणाति; नयति कर्मफलं लोकं वा इति नृ / नरः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 9P णोपदेश root meaning to guide or lead (`नृणाति` — nṛṇāti), traditionally connected to नृ / नरः (human being / the primeval sage Nara — opening verse of the Mahābhārata!), नारी (woman), नृपः (king), and नारायणः (Lord Nārāyaṇa — 'refuge of all beings').",
    "words": [
      [
        "नृ / नरः",
        "human being / hero / Sage Nara (Mahābhārata 1.1.1)"
      ],
      [
        "नारी",
        "woman / feminine strength"
      ],
      [
        "नारायणः",
        "Lord Nārāyaṇa — the Supreme Cosmic Refuge"
      ],
      [
        "नरोत्तमः / नृसिंहः",
        "foremost among men · Lord Narasiṁha (Man-Lion incarnation)"
      ]
    ]
  },
  {
    "dhatu": "तुर",
    "lat": "तुतोर्ति",
    "gana": 3,
    "pada": "P",
    "quote": "\"तुतोर्ति त्वरते\" (माधवीयधातुवृत्तौ — \"तुर त्वरणे जुहोत्यादिः परस्मैपदी सेट् — तुतोर्ति; तुरगः / तुरङ्गमः = अश्वः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "A Vedic Gaṇa 3P (Juhotyādi) root meaning to hasten, speed forth, or rush (`तुतोर्ति` — tutorti), yielding the poetic Sanskrit names for a swift steed: तुरगः and तुरङ्गमः ('moving with rushing speed').",
    "words": [
      [
        "तुरगः / तुरङ्गमः",
        "swift horse / war-steed ('going speedily')"
      ],
      [
        "तुरीयः / तुर्यम्",
        "the fourth state of pure Consciousness (Māṇḍūkya Upaniṣad 7)"
      ]
    ]
  },
  {
    "dhatu": "त्वगि",
    "lat": "त्वङ्गति",
    "gana": 1,
    "pada": "P",
    "quote": "\"त्वङ्गति कम्पते प्लवते वा\" (माधवीयधातुवृत्तौ — \"त्वगि कम्पने गतौ च भ्वादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — त्वङ्गति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), tvag[i] forms `त्वङ्गति` (tvaṅgati — 'leaps, bounds, quivers, gallops briskly'), descriptive of swift chargers and quivering flames in classical kāvya.",
    "words": [
      [
        "त्वङ्गनम्",
        "galloping / leaping / quivering"
      ],
      [
        "त्वङ्गितः",
        "bounded / quivered"
      ]
    ]
  },
  {
    "dhatu": "तुह",
    "lat": "तोहति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तोहति अर्दने\" (माधवीयधातुवृत्तौ — \"तुह अर्दने भ्वादिः परस्मैपदी सेट् — तोहति; तुहिनम् = हिमं नीहारश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Classical Kāvya",
    "trans": "Meaning to hurt, pierce, or bite sharply like frost (`तोहति` — tohati, Gaṇa 1P seṭ), associated in Uṇādi lexicons with तुहिनम् (snow, frost, cool dew) and तुहिनकिरणः (the cool-rayed Moon).",
    "words": [
      [
        "तुहिनम्",
        "snow / frost / cool winter dew"
      ],
      [
        "तुहिनगिरिः / तुहिनकिरणः",
        "the snowy Himālayas · the cool-rayed Moon"
      ]
    ]
  },
  {
    "dhatu": "दम्भु",
    "lat": "दभ्नोति",
    "gana": 5,
    "pada": "P",
    "quote": "\"दम्भो दर्पोऽभिमानश्च क्रोधः पारुष्यमेव च।\" (श्रीमद्भगवद्गीता १६.४) तथा च गीतायाम् १३.७ — \"अमानित्वमदम्भित्वम्\" (पाणिनीयसूत्रे 'दम्भ इच्च' ७.४.५६ सन्प्रत्यये धिप्सति / धीप्सति / दिदम्भिषति; स्वादिः अनिट् — दभ्नोति; क्तप्रत्यये दब्धः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A famous Gaṇa 5P root (`दभ्नोति` — dabhnoti, 'deceives, puts on a hypocritical show, harms'; famous triple desiderative `धिप्सति / धीप्सति / दिदम्भिषति` by Pāṇini 7.4.56!). Gives दम्भः (ostentatious hypocrisy — heading the demoniac list in Gītā 16.4!) and अदम्भित्वम् (sincere unpretentiousness, Gītā 13.7).",
    "words": [
      [
        "दम्भः / दम्भी",
        "hypocrisy / pompous show of piety (Gītā 16.4, 17.5) · hypocrite"
      ],
      [
        "अदम्भित्वम्",
        "unpretentiousness / humility without show (Gītā 13.7)"
      ],
      [
        "दब्धः / अदब्धः",
        "deceived / harmed vs infallible / undeceived (Vedic)"
      ]
    ]
  },
  {
    "dhatu": "दाशृ",
    "lat": "दाशति / दाश्नाति",
    "gana": 1,
    "pada": "U",
    "quote": "\"दाशति ददाति देवाय हविः\" (ऋग्वेदे बहुशः — \"दाशुषे मर्त्याय\") (माधवीयधातुवृत्तौ — \"दाशृ दाने भ्वादिः उभयपदी सेट् — दाशति, दाशते; स्वादौ हिंसायां दाश्नोति, क्र्यादौ दाश्नाति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "A major Ṛgvedic root meaning to offer reverently, serve the gods, or give generously (`दाशति / दाशते` 1U, `दाश्नाति` 9P), immortalized in the very first hymn of the Ṛgveda (`अग्ने दाशुषे` — 'O Agni, to the generous worshipper [dāśuṣe]!'). Also gives दाशः (fisherman/boatman, e.g. Satyavatī's father Dāśarāja).",
    "words": [
      [
        "दाश्वान् (दाश्वस्)",
        "generous pious worshipper offering oblations (Ṛgveda 1.1.6)"
      ],
      [
        "दाशः",
        "generous giver / boatman / fisherman"
      ]
    ]
  },
  {
    "dhatu": "दृभ",
    "lat": "दृभति / दर्भयति",
    "gana": 6,
    "pada": "P",
    "quote": "\"ग्रन्थं दृभति / सन्दर्भः\" (माधवीयधातुवृत्तौ — \"दृभ ग्रन्थे तुदादिः परस्मैपदी सेट् — दृभति; चुरादौ सन्दर्भे दर्भयति; सन्दर्भः = ग्रन्थरचना प्रसङ्गश्च, दर्भः = कुशः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Bhakti & Śāstra Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to string together, weave into a coherent treatise, or tie in tufts (`दृभति` 6P / `दर्भयति` 10P, seṭ), this scholarly root yields सन्दर्भः (context, well-woven composition — e.g. Jīva Gosvāmī's monumental Ṣaṭ-Sandarbha!) and दर्भः (sacred kuśa grass used in Vedic rituals and meditation seats).",
    "words": [
      [
        "सन्दर्भः",
        "context / reference / woven philosophical treatise (e.g. Ṣaṭ-Sandarbha)"
      ],
      [
        "दर्भः",
        "sacred kuśa grass (Desmostachya bipinnata, used in Vedic rites)"
      ],
      [
        "दृब्धः / सन्दृब्धः",
        "strung together / composed coherently"
      ]
    ]
  },
  {
    "dhatu": "द्राघृ",
    "lat": "द्राघते",
    "gana": 1,
    "pada": "A",
    "quote": "\"द्राघते सामर्थ्ये आयामे च\" (माधवीयधातुवृत्तौ — \"द्राघृ सामर्थ्ये भ्वादिः आत्मनेपदी सेट् — द्राघते; दीर्घः = आयतः, द्राघीयान् / द्राघिष्ठः ६.४.१५७\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to lengthen, stretch far, be able, or endure (`द्राघते` — drāghate, Gaṇa 1A seṭ), directly supplying the comparative and superlative of दीर्घः ('long') by Pāṇini 6.4.157 (`द्राघीयान्` 'longer', `द्राघिष्ठः` 'longest') and द्राघिमा (length/longitude).",
    "words": [
      [
        "दीर्घः / दीर्घायुः",
        "long / 2-mātrā long vowel (Pāṇini 1.2.27) · blessed with long life"
      ],
      [
        "द्राघीयान् / द्राघिष्ठः",
        "longer / longest (Pāṇini 6.4.157)"
      ],
      [
        "द्राघिमा",
        "length / great duration / longitude"
      ]
    ]
  },
  {
    "dhatu": "द्राक्षि",
    "lat": "द्राङ्क्षति",
    "gana": 1,
    "pada": "P",
    "quote": "\"द्राङ्क्षति वाश्यते काङ्क्षति वा\" (माधवीयधातुवृत्तौ — \"द्राक्षि घोरवाशिते च भ्वादिः; इदित्त्वान्नुमागमः — द्राङ्क्षति; ध्वाङ्क्षः = काकः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), drākṣ[i] forms `द्राङ्क्षति` (drāṅkṣati — 'caws loudly like a crow, desires eagerly'), paired with ध्वाक्षि (`ध्वाङ्क्षति`, giving `ध्वाङ्क्षः` crow/crane).",
    "words": [
      [
        "द्राङ्क्षणम्",
        "loud cawing / eager desiring"
      ],
      [
        "ध्वाङ्क्षः",
        "crow / heron (parallel from ध्वाक्षि)"
      ]
    ]
  },
  {
    "dhatu": "द्यु",
    "lat": "द्यौति",
    "gana": 2,
    "pada": "P",
    "quote": "\"द्यौति अभिगच्छति\" (माधवीयधातुवृत्तौ — \"द्यु अभिगमने अदादिः परस्मैपदी अनिट् — द्यौति, द्युतः, द्युवन्ति; अभिगमने आक्रमणे च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 2P root taking vṛddhi (`द्यौति` — dyauti, 'advances swiftly against, attacks, approaches'), preserved in Pāṇini's Adādi-gaṇa and distinct from Gaṇa 1A `द्युत` (`द्योतते` 'shines').",
    "words": [
      [
        "द्यवनम्",
        "advancing swiftly / assailing"
      ],
      [
        "द्युतः",
        "advanced / assailed"
      ]
    ]
  },
  {
    "dhatu": "ध्वज",
    "lat": "ध्वजति",
    "gana": 1,
    "pada": "P",
    "quote": "\"अथ व्यवस्थितान्दृष्ट्वा धार्तराष्ट्रान्कपिध्वजः।\" (श्रीमद्भगवद्गीता १.२०) (माधवीयधातुवृत्तौ — \"ध्वज ध्वजि गतौ भ्वादिः परस्मैपदी सेट् — ध्वजति, इदिति ध्वञ्जति; ध्वजः = पताका चिह्नं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to move proudly or display a standard (`ध्वजति` — dhvajati, Gaṇa 1P seṭ), yielding the iconic epic word ध्वजः (banner, flag, royal emblem — famous in Bhagavad Gītā 1.20 `कपिध्वजः`, Arjuna whose chariot banner bears Lord Hanumān, and `गरुडध्वजः`, Lord Viṣṇu!).",
    "words": [
      [
        "ध्वजः",
        "flag / royal banner / standard / emblem"
      ],
      [
        "कपिध्वजः / गरुडध्वजः",
        "Arjuna (with Hanumān on his banner, Gītā 1.20) · Lord Viṣṇu (with Garuḍa)"
      ],
      [
        "ध्वजारोहणम्",
        "ceremonial hoisting of the sacred flag at a temple festival"
      ]
    ]
  },
  {
    "dhatu": "ध्वृ",
    "lat": "ध्वरति",
    "gana": 1,
    "pada": "P",
    "quote": "\"अध्वर्युः / अध्वरः\" (यजुर्वेदे — \"न ध्वर्यते हिंस्यते इति अध्वरः यज्ञः\") (माधवीयधातुवृत्तौ — \"ध्वृ हूर्छने भ्वादिः परस्मैपदी अनिट् — ध्वरति; हूर्छनं कौटिल्यं हिंसा च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Yajurveda · Nirukta · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to bend crookedly, harm, or injure (`ध्वरति` — dhvarati). Yāska's Nirukta and the Yajurveda derive the supreme Vedic word अध्वरः ('that which is utterly free from crookedness or violence' → sacred Vedic sacrifice!) and अध्वर्युः (the Yajurvedic priest officiating the sacrifice) directly from `अ + ध्वृ`!",
    "words": [
      [
        "अध्वरः",
        "sacred non-violent Vedic sacrifice (`न ध्वर्यते इति अध्वरः`, Nirukta)"
      ],
      [
        "अध्वर्युः",
        "chief Yajurvedic priest performing the sacred ritual actions"
      ],
      [
        "ध्वरः",
        "injury / crookedness / deceiver"
      ]
    ]
  },
  {
    "dhatu": "पत",
    "lat": "पत्यते",
    "gana": 4,
    "pada": "A",
    "quote": "\"प्रजापतिः / बृहस्पतिः\" (माधवीयधातुवृत्तौ — \"पत ऐश्वर्ये दिवादिः आत्मनेपदी सेट् — पत्यते; ऐश्वर्यं स्वामित्वम्; पत्यते ईष्टे इति पतिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Veda & Dharmaśāstra · Mādhavīya Dhātuvṛtti",
    "trans": "Distinct from Gaṇa 1P `पतॢ` (`पतति` 'falls'), this Gaṇa 4A root `पत्यते` (patyate) means to rule, hold sovereignty, or be master of! It is the root behind पतिः (lord, master, husband, protector — e.g. `प्रजापतिः`, `बृहस्पतिः`, `पशुपतिः`, `रघुपतिः`) and पत्नी (wife/co-partner in yajña, Pāṇini 4.1.33).",
    "words": [
      [
        "पतिः / भूपतिः / प्रजापतिः",
        "lord / master / husband / Creator Prajāpati (Gītā 3.10)"
      ],
      [
        "पत्नी",
        "wife / spiritual partner in Vedic sacrifice (Pāṇini 4.1.33)"
      ],
      [
        "आधिपत्यम् / स्वामित्वम्",
        "sovereignty / supreme lordship (Gītā 2.8: सुराणामपि चाधिपत्यम्)"
      ]
    ]
  },
  {
    "dhatu": "पथ",
    "lat": "पथति / पाथयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"महाजनो येन गतः स पन्थाः।\" (महाभारतम् वनपर्व ३१३.११७ — यक्षप्रश्नः) (माधवीयधातुवृत्तौ — \"पथ गतौ भ्वादौ पथति; प्रक्षेपे चुरादौ पाथयति; पन्थाः = मार्गः, पथ्यम् = हितकरमाहारम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Āyurveda · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to tread a path or journey (`पथति` 1P / `पाथयति` 10P), this foundational root yields पथिन् (Nom. `पन्थाः` — immortalized in Yudhiṣṭhira's Yakṣa-praśna answer: 'The true path [panthāḥ] is the one walked by the great sages!'), पथिकः (traveler), पाथेयम् (provisions for a journey), and पथ्यम् (wholesome healing diet in Āyurveda).",
    "words": [
      [
        "पन्थाः (पथिन्) / पथः",
        "path / righteous way (Mahābhārata: महाजनो येन गतः स पन्थाः)"
      ],
      [
        "पथिकः",
        "wayfarer / traveler"
      ],
      [
        "पथ्यम् / अपथ्यम्",
        "wholesome diet/regimen in Āyurveda vs unwholesome"
      ],
      [
        "पाथेयम्",
        "provisions for a journey (also spiritual sustenance)"
      ]
    ]
  },
  {
    "dhatu": "पर्व",
    "lat": "पर्वति",
    "gana": 1,
    "pada": "P",
    "quote": "\"पर्वति पूरयति\" (माधवीयधातुवृत्तौ — \"पर्व पूरणे भ्वादिः परस्मैपदी सेट् — पर्वति; पर्व = उत्सवः ग्रन्थिः महाभारतभागश्च, पर्वतः = गिरिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to fill, complete, or form a joint/node (`पर्वति` — parvati, Gaṇa 1P seṭ), this root yields पर्व / पर्वन् (a sacred festival day, full/new moon juncture, and each of the 18 grand Books of the Mahābhārata!), पर्वतः (mountain — 'having ridges/joints'), and पार्वती (Goddess Pārvatī, Daughter of the Mountain).",
    "words": [
      [
        "पर्व / पर्वन्",
        "sacred festival / lunar juncture / Book of the Mahābhārata (18 Parvas)"
      ],
      [
        "पर्वतः",
        "mountain ('possessing ridges/joints')"
      ],
      [
        "पार्वती",
        "Goddess Pārvatī ('Daughter of the Himālaya Mountain')"
      ]
    ]
  },
  {
    "dhatu": "पुंस्",
    "lat": "पुंसयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"ध्यायतो विषयान्पुंसः सङ्गस्तेषूपजायते।\" (श्रीमद्भगवद्गीता २.६२) (माधवीयधातुवृत्तौ — \"पुंस् अभिवर्धने चुरादिः परस्मैपदी सेट् — पुंसयति; पुमान् = पुरुषः, पुंसवनम् = संस्कारविशेषः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10P (`पुंसयति` — puṁsayati, 'thrives, crushes, acts with manly vigor'), closely linked to the classical stem पुंस् (Nom. `पुमान्`, Gen. `पुंसः` — Bhagavad Gītā 2.62 & 2.71 `पुमांश्चरति निःस्पृहः`), पुल्लिङ्गम् (masculine gender in Vyākaraṇa), and पुंसवनम् (one of the 16 Vedic saṁskāras).",
    "words": [
      [
        "पुमान् (पुंस्)",
        "person / man / conscious spirit (Gītā 2.62, 2.71)"
      ],
      [
        "पुल्लिङ्गम्",
        "masculine grammatical gender in Sanskrit"
      ],
      [
        "पौरुषम् / पुंस्त्वम्",
        "valorous human endeavor / strength"
      ]
    ]
  },
  {
    "dhatu": "प्रुष",
    "lat": "प्रोषति / प्रुष्णाति",
    "gana": 1,
    "pada": "P",
    "quote": "\"प्रोषति दहति / प्रुष्णाति सिञ्चति\" (माधवीयधातुवृत्तौ — \"प्रुष दाहे भ्वादिः प्रोषति; स्नेहनसेचनपूरणेषु क्र्यादिः प्रुष्णाति; प्रुष्वः = सूर्यः जलकणश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "In Gaṇa 1P (`प्रोषति` — 'burns/heats') and Gaṇa 9P (`प्रुष्णाति` — 'sprinkles, bedews, fills'), attested in Vedic poetry where प्रुष्वः denotes sparkling drops of dew/rain or the radiant Sun.",
    "words": [
      [
        "प्रुष्वः / प्रुष्वा",
        "sparkling drop of rain or dew / the Sun (Vedic)"
      ],
      [
        "प्रोषणम्",
        "heating / sprinkling"
      ]
    ]
  },
  {
    "dhatu": "प्सा",
    "lat": "प्साति",
    "gana": 2,
    "pada": "P",
    "quote": "\"प्साति भक्षयति\" (पाणिनीयसूत्रे 'अत्सिप्साति...' / माधवीयधातुवृत्तौ — \"प्सा भक्षणे अदादिः परस्मैपदी अनिट् — प्साति, प्सातः, प्सान्ति; प्सानम् = भोजनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 2P root meaning to chew, devour, or consume food (`प्साति` — psāti; historically reduced zero-grade of `भस्` `बभस्ति`!), yielding प्सानम् (eating/food) and अप्सराः (in traditional nirukti, celestial nymph emerging from the waters).",
    "words": [
      [
        "प्सानम् / प्सातः",
        "eating / devoured / food"
      ],
      [
        "अप्सु-प्साः",
        "consuming / feeding (Vedic compound)"
      ]
    ]
  },
  {
    "dhatu": "बर्ह",
    "lat": "बर्हते",
    "gana": 1,
    "pada": "A",
    "quote": "\"बर्हापीडं नटवरवपुः कर्णयोः कर्णिकारम्।\" (श्रीमद्भागवतम् १०.२१.५ — वेणुगीतम्) (माधवीयधातुवृत्तौ — \"बर्ह प्राधान्ये वधे च भ्वादिः आत्मनेपदी सेट् — बर्हते; बर्हः = मयूरपिच्छं, बर्हिः = कुशः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to excel, tower in splendor, spread out, or speak (`बर्हते` — barhate, Gaṇa 1A seṭ), this beautiful root yields बर्हः (the iridescent peacock feather crowning Lord Kṛṣṇa's head in Śrīmad Bhāgavatam 10.21.5 `बर्हापीडम्`), बर्ही (peacock), and बर्हिः (sacred kuśa-grass bed spread for the Devas in the Ṛgveda).",
    "words": [
      [
        "बर्हः / बर्हम्",
        "peacock tail-feather (Bhāgavatam 10.21.5: बर्हापीडम्)"
      ],
      [
        "बर्ही (बर्हिन्)",
        "peacock ('adorned with a glorious crest/tail')"
      ],
      [
        "बर्हिः (बर्हिस्)",
        "sacred kuśa grass spread on the Vedic altar / fire"
      ]
    ]
  },
  {
    "dhatu": "बिल",
    "lat": "बिलति / बेलयति",
    "gana": 6,
    "pada": "P",
    "quote": "\"बिलति भिनत्ति\" (माधवीयधातुवृत्तौ — \"बिल भेदने तुदादिः बिलति, चुरादिः बेलयति सेट्; बिलम् = विवरं गुहा च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to split, cleave, or burrow (`बिलति` 6P / `बेलयति` 10P, seṭ), yielding बिलम् (cave, cavern, hollow, or burrow — e.g. `बिलस्वर्गः` subterranean paradise in the Purāṇas).",
    "words": [
      [
        "बिलम्",
        "cave / cavern / hollow / burrow"
      ],
      [
        "बिलनम्",
        "splitting / burrowing"
      ]
    ]
  },
  {
    "dhatu": "बृह",
    "lat": "बृहति",
    "gana": 6,
    "pada": "P",
    "quote": "\"बृहति उद्यमने वर्धने च\" (माधवीयधातुवृत्तौ — \"बृह उद्यमने तुदादिः परस्मैपदी सेट् — बृहति; बृंहति इति तु भ्वादिः बृहिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "The Gaṇa 6P (Tudādi) partner of Gaṇa 1P `बृहि` (`बृंहति`), forming `बृहति` (bṛhati — 'strives mightily, lifts up, expands, roars'), closely connected to the Vedic meter बृहती (36-syllable stanza).",
    "words": [
      [
        "बृहती",
        "major Vedic poetic meter (36 syllables) / speech / herb Solanum indicum"
      ],
      [
        "बृहणम्",
        "striving / expanding / roaring"
      ]
    ]
  },
  {
    "dhatu": "भ्लाशृ",
    "lat": "भ्लाशते / भ्लाश्यते",
    "gana": 1,
    "pada": "A",
    "quote": "\"भ्लाशते भ्लाश्यते वा दीप्यते\" (पाणिनीयसूत्रे 'वा भ्राशभ्लाशभ्रमुक्रमुक्लमुत्रसित्रुटिलषः' ३.१.७० — भ्वादौ भ्लाशते, दिवादौ भ्लाश्यते सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The second root of Pāṇini 3.1.70 (`वा भ्राशभ्लाश...`), optionally taking śap (`भ्लाशते` 1A) or śyan (`भ्लाश्यते` 4A) in the sense of gleaming, flashing, or shining radiantly — twin of `टुभ्राशृ`.",
    "words": [
      [
        "भ्लाशनम्",
        "gleaming / shining brightly"
      ],
      [
        "भ्लाशितः",
        "illuminated / radiant"
      ]
    ]
  },
  {
    "dhatu": "भ्रेषृ",
    "lat": "भ्रेषति / भ्रेषते",
    "gana": 1,
    "pada": "U",
    "quote": "\"भ्रेषति गच्छति स्खलति वा\" (माधवीयधातुवृत्तौ — \"भ्रेषृ गतौ भ्वादिः उभयपदी सेट् — भ्रेषति, भ्रेषते; भ्रेषः = स्खलनं भ्रंशश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to totter, slip, deviate, or move unsteadily (`भ्रेषति / भ्रेषते` — bhreṣati / bhreṣate, Gaṇa 1U seṭ), yielding भ्रेषः (faltering, error, deviation from Vedic ritual or duty) and अभ्रेषः (unerring precision).",
    "words": [
      [
        "भ्रेषः / अभ्रेषः",
        "faltering / deviation / loss vs unerring correctness"
      ],
      [
        "भ्रेषणम्",
        "tottering / slipping"
      ]
    ]
  },
  {
    "dhatu": "मठ",
    "lat": "मठति",
    "gana": 1,
    "pada": "P",
    "quote": "\"मठति निवसति यतिः\" (माधवीयधातुवृत्तौ — \"मठ मदनिवासयोः भ्वादिः परस्मैपदी सेट् — मठति; मठः = यतिनिवासः विद्यापीठं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Advaita & Monastic Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to dwell quietly in contemplation (`मठति` — maṭhati, Gaṇa 1P seṭ), this root names the sacred institution मठः (monastery / monastic seat of Vedic learning — such as Ādi Śaṅkarācārya's four cardinal Āmnāya Maṭhas at Śṛṅgerī, Dvārakā, Purī, and Jyotirmaṭha!).",
    "words": [
      [
        "मठः / मठिका",
        "monastery / monastic seat of Śāstra learning / small hermitage"
      ],
      [
        "मठाधीशः",
        "abbot / head Pontiff of a sacred Maṭha"
      ]
    ]
  },
  {
    "dhatu": "मडि",
    "lat": "मण्डति / मण्डयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"मण्डयति सभाम् / मण्डनम्\" (माधवीयधातुवृत्तौ — \"मडि भूषायां भ्वादिः मण्डते; विभागे/भूषायां चुरादिः मण्डयति; इदित्त्वान्नुमागमः; मण्डलम् = वृत्तम्, मण्डपः = सभास्थानम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śāstra & Temple Architecture · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), maḍ[i] forms `मण्डते / मण्डयति` ('adorns, embellishes, establishes in debate, encircles'). Generates an iconic cultural family: मण्डलम् (sacred geometric Maṇḍala / Ṛgvedic Book / orbit), मण्डपः (pillared temple hall), and मण्डनम् (adornment / establishing a thesis, paired with खण्डनम् refutation; also Mīmāṁsā master Maṇḍana Miśra!).",
    "words": [
      [
        "मण्डलम्",
        "sacred circular diagram (Maṇḍala) / 10 Maṇḍalas of the Ṛgveda / realm or sphere"
      ],
      [
        "मण्डपः",
        "pillared temple hall / ceremonial pavilion"
      ],
      [
        "मण्डनम् / मण्डितः",
        "adorning / substantiating a thesis (vs खण्डनम्) · adorned / graced"
      ],
      [
        "मण्डः",
        "nourishing creamy rice-broth (Āyurveda) / scum or essence"
      ]
    ]
  },
  {
    "dhatu": "मल्ल",
    "lat": "मल्लते",
    "gana": 1,
    "pada": "A",
    "quote": "\"मल्लते धारयति युध्यते वा\" (श्रीमद्भागवतम् १०.४४ — चाणूरमुष्टिकमल्लयुद्धम्) (माधवीयधातुवृत्तौ — \"मल्ल धारणे भ्वादिः आत्मनेपदी सेट् — मल्लते; मल्लः = बाहुयोद्धा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to hold fast, grapple, or possess great physical strength (`मल्लते` — mallate, Gaṇa 1A seṭ), this vigorous root yields मल्लः (champion wrestler — e.g. Kṛṣṇa & Balarāma's arena bout in Bhāgavatam 10.44 and Bhīma's duels), मल्लयुद्धम् (classical wrestling), and मल्लिका (fragrant jasmine).",
    "words": [
      [
        "मल्लः / महामल्लः",
        "wrestler / strongman / champion athlete"
      ],
      [
        "मल्लयुद्धम् / मल्लशाला",
        "classical Indian wrestling / wrestling arena (akhāḍā)"
      ],
      [
        "मल्लिका",
        "fragrant white jasmine flower"
      ]
    ]
  },
  {
    "dhatu": "मश",
    "lat": "मशति",
    "gana": 1,
    "pada": "P",
    "quote": "\"मशति शब्दे रोषे च\" (माधवीयधातुवृत्तौ — \"मश शब्दे रोषे च भ्वादिः परस्मैपदी सेट् — मशति; मशकः = दंशः क्षुद्रकीटः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An onomatopoeic Gaṇa 1P seṭ root meaning to hum, buzz, or grow angry (`मशति` — maśati), giving मशकः (mosquito / gnat — 'the buzzing insect').",
    "words": [
      [
        "मशकः",
        "mosquito / buzzing gnat"
      ],
      [
        "मशनम्",
        "humming / buzzing"
      ]
    ]
  },
  {
    "dhatu": "मिश्र",
    "lat": "मिश्रयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"मिश्रयति संयोजयति\" (श्रीमद्भगवद्गीता १८.१२ — \"अनिष्टमिष्टं मिश्रं च त्रिविधं कर्मणः फलम्।\") (माधवीयधातुवृत्तौ — \"मिश्र सम्पर्के चुरादिः कथादिः परस्मैपदी सेट् — मिश्रयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the kathādi subgroup of Gaṇa 10P (`मिश्रयति` — miśrayati, 'mixes, blends, combines together'), this root appears in Bhagavad Gītā 18.12 (`मिश्रम्` — mixed karmic fruit), yields मिश्रणम् (mixture/blending), and is an honored scholarly title of polymathic erudition (`मिश्रः` — e.g. Vācaspati Miśra, Maṇḍana Miśra, Pārthasārathi Miśra).",
    "words": [
      [
        "मिश्रः / मिश्रितः",
        "mixed / blended (Gītā 18.12) · honored title of a learned Śāstra master"
      ],
      [
        "मिश्रणम् / सम्मिश्रणम्",
        "mixing / blending / synthesis"
      ],
      [
        "अमिश्रितः",
        "pure / unmixed / unadulterated"
      ]
    ]
  },
  {
    "dhatu": "मुट",
    "lat": "मुटति / मोटयति",
    "gana": 6,
    "pada": "P",
    "quote": "\"मुटति आक्षेपे प्रमर्दने च\" (माधवीयधातुवृत्तौ — \"मुट आक्षेपप्रमर्दनयोः तुदादिः कुटादिः मुटति, भ्वादिः मोटति, चुरादिः मोटयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A kuṭādi Gaṇa 6P root (`मुटति` 6P / `मोटयति` 10P, 'crushes, breaks, twists, grinds'), yielding मोटनम् (crushing/snapping/cracking the knuckles) and त्रोटन-मोटन compounds.",
    "words": [
      [
        "मोटनम् / विमोटनम्",
        "crushing / breaking / snapping"
      ],
      [
        "मोटितः",
        "crushed / broken"
      ]
    ]
  },
  {
    "dhatu": "मुर",
    "lat": "मुरति",
    "gana": 6,
    "pada": "P",
    "quote": "\"मुरति संवेष्टने\" (श्रीमद्भागवतम् १०.५९ — मुरदैत्यवधः, मुरारिः) (माधवीयधातुवृत्तौ — \"मुर संवेष्टने तुदादिः कुटादिः परस्मैपदी सेट् — मुरति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "A kuṭādi Gaṇa 6P seṭ root meaning to encircle, entwine, or bind round (`मुरति` — murati), associated with मुरः (the five-headed demon Mura guarding Prāgjyotiṣapura, slain by Lord Kṛṣṇa → `मुरारिः` 'Foe of Mura', Bhāgavatam 10.59) and मुरली (Śrī Kṛṣṇa's enchanting bamboo flute!).",
    "words": [
      [
        "मुरारिः / मुररिपुः",
        "Lord Kṛṣṇa ('Vanquisher of the demon Mura', Bhāgavatam 10.59)"
      ],
      [
        "मुरली / मुरलीधरः",
        "bamboo flute · Lord Kṛṣṇa holding the flute"
      ]
    ]
  },
  {
    "dhatu": "मृक्ष",
    "lat": "म्रक्षति / म्रक्षयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"म्रक्षति सङ्घाते / म्रक्षयति लिम्पति\" (माधवीयधातुवृत्तौ — \"मृक्ष सङ्घाते भ्वादिः म्रक्षति; म्रक्ष म्लेच्छने/म्रक्षणे चुरादिः म्रक्षयति; म्रक्षणम् = अभ्यङ्गः लेपनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Āyurveda · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to smear with oil, rub gently, or heap together (`म्रक्षति` 1P / `म्रक्षयति` 10P), this root yields म्रक्षणम् (anointing/oiling — e.g. Āyurvedic oil application) and is the source of the Sanskrit word for butter, `म्रक्षणम्` → Prakrit/Hindi 'makkhan'!",
    "words": [
      [
        "म्रक्षणम् / अभिम्रक्षणम्",
        "anointing / oiling / rubbing gently (ancestor of 'makkhan')"
      ],
      [
        "म्रक्षितः",
        "anointed / smeared with oil or balm"
      ]
    ]
  },
  {
    "dhatu": "मेधृ",
    "lat": "मेधति / मेधते",
    "gana": 1,
    "pada": "U",
    "quote": "\"मेधावी छिन्नसंशयः।\" (श्रीमद्भगवद्गीता १८.१०) तथा च गीतायाम् १०.३४ — \"कीर्तिः श्रीर्वाक्च नारीणां स्मृतिर्मेधा धृतिः क्षमा॥\" (माधवीयधातुवृत्तौ — \"मेधृ मेधाहिंसनयोः सङ्गमे च भ्वादिः उभयपदी सेट् — मेधति, मेधते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Taittirīya Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "A radiant Gaṇa 1U seṭ root meaning to grasp swiftly with keen intelligence, unite, or consecrate (`मेधति / मेधते` — medhati / medhate). Gives मेधा (brilliant retentive intellect — hailed by Lord Kṛṣṇa in Bhagavad Gītā 10.34 and prayed for in Taittirīya Upaniṣad 1.4.1 `मा मेधया स्पृणोतु`), मेधावी (brilliant sage, Gītā 18.10), मेध्यः (pure/sacred), and अश्वमेधः (imperial horse-sacrifice).",
    "words": [
      [
        "मेधा",
        "luminous retentive intelligence / brilliance (Gītā 10.34; Medhā-sūkta)"
      ],
      [
        "मेधावी (मेधाविन्)",
        "brilliant / incisively intelligent sage (Gītā 18.10)"
      ],
      [
        "मेध्यः",
        "pure / sacred / fit for sacrifice (e.g. सुमेधाः)"
      ],
      [
        "अश्वमेधः / नरमेधः",
        "grand Vedic Aśvamedha sacrifice"
      ]
    ]
  },
  {
    "dhatu": "म्रद",
    "lat": "म्रदते",
    "gana": 1,
    "pada": "A",
    "quote": "\"म्रदते मर्दने\" (माधवीयधातुवृत्तौ — \"म्रद मर्दने भ्वादिः आत्मनेपदी सेट् — म्रदते; मृदुः = कोमलः, म्रदीयान् / म्रदिष्ठः ६.४.१६१\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to crush, rub soft, or knead gently (`म्रदते` — mradate, Gaṇa 1A seṭ), directly forming the comparative/superlative of मृदुः (`म्रदीयान्` 'softer', `म्रदिष्ठः` 'softest' by Pāṇini 6.4.161) and म्रदिमा (tender softness).",
    "words": [
      [
        "म्रदिमा (म्रदिमन्)",
        "delicate softness / tenderness"
      ],
      [
        "म्रदीयान् / म्रदिष्ठः",
        "softer / softest (Pāṇini 6.4.161)"
      ]
    ]
  },
  {
    "dhatu": "म्लेच्छ",
    "lat": "म्लेच्छति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तस्माद्ब्राह्मणेन न म्लेच्छितवै नापभाषितवै। म्लेच्छो ह वा एष यदपशब्दः। म्लेच्छा मा भूमेत्यध्येयं व्याकरणम्॥\" (पतञ्जलिमहाभाष्यम् पस्पशाह्निकम्) (माधवीयधातुवृत्तौ — \"म्लेच्छ अव्यक्तायां वाचि भ्वादिः परस्मैपदी सेट् — म्लेच्छति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Patañjali Mahābhāṣya · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to speak indistinctly or corruptly (`म्लेच्छति` — mlecchati, Gaṇa 1P seṭ; kta `म्लिष्टः`). Immortalized in the opening Paspaśāhnika of Patañjali's Mahābhāṣya explaining why one must study Vyākaraṇa: 'Corrupt speech itself is mleccha; so that we may never utter corrupted speech, Vyākaraṇa must be studied!'",
    "words": [
      [
        "म्लेच्छः",
        "indistinct/corrupt speech (Patañjali Mahābhāṣya) / non-Vedic outsider"
      ],
      [
        "म्लिष्टः",
        "indistinctly pronounced / garbled (kta of म्लेच्छ)"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "कीर्त": "कॄत",
    "गुण्ठ": "गुठि",
    "गुर्व": "गुर्वी",
    "घृण": "घृणु",
    "चाय": "चायृ",
    "चञ्च": "चञ्चु",
    "छृद": "छृदिर्",
    "त्वङ्ग": "त्वगि",
    "दम्भ": "दम्भु",
    "दाश": "दाशृ",
    "द्राघ": "द्राघृ",
    "द्राङ्क्ष": "द्राक्षि",
    "भ्लाश": "भ्लाशृ",
    "भ्रेष": "भ्रेषृ",
    "मण्ड": "मडि",
    "म्रक्ष": "मृक्ष",
    "मेध": "मेधृ",
}

NO_PREFIX_STRIP = {"डुल", "टुबि"}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_25_sweep2_ka_ma.py")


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
    (bdir / "batch_25_sweep2_ka_ma.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v25";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 25 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 25 (Sweep 2 · ka -> ma): enrich 51 high-impact Dhatus with Dhatuvrtti, Sastra quotes & 130 derived words"')
    print("  git push")


if __name__ == "__main__":
    main()
