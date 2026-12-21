#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 24 Alphabetical Enrichment (स → ह्वेञ् · Completing स–ह · FINALE)
====================================================================================
Enriches 54 core Pāṇinian dhātus completing the final स–ह stretch
of the Sanskrit alphabet (सत्र → ह्वेञ्, including साध, सृ, सृज, सृपॢ, षेवृ/सेवृ,
षो/सो, स्कन्दिर्, स्कम्भ, स्खल, स्तम्भ, ष्टुञ्/स्तुञ्, स्तृञ् & स्तॄञ्, स्तेन, स्ना,
स्पन्दि, स्पर्ध, स्पृश, स्पृह, स्फुट, स्फायी, स्फुर, स्मृ, स्यन्दू, स्रन्सु, स्रु,
ष्वद/स्वद, स्वन, ष्वृ/स्वर, ञिष्विदा/स्विद, हन, हस, ओहाक् 3P & ओहाङ् 3A, हि,
हिसि, हु, हृञ्, हृष, हेषृ, ह्नुङ्, ह्रस, ह्री, ह्लादी, ह्वृ, ह्वेञ्) with
Mādhavīya Dhātuvṛtti, Pāṇini Aṣṭādhyāyī, Bhagavad Gītā, Śrīmad Bhāgavatam,
Vālmīki Rāmāyaṇa, Mahābhārata, Upaniṣads, Yoga Sūtra, Atharvaveda, Ṛgveda,
Vākyapadīya, Spandakārikā, and Caraka Saṁhitā citations plus 177
intricate derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Preserves palatal श DISTINCT from ष/स while safely matching both षोपदेश and
  classical स spellings (षेवृ/सेवृ, षो/सो, ष्टुञ्/स्तुञ्, ष्वद/स्वद, ष्वृ/स्वर,
  ञिष्विदा/स्विद), plus homonym separation (स्तृञ् 5U != स्तॄञ् 9U, ओहाक् 3P != ओहाङ् 3A,
  सृ != सृज != सृपॢ != स्रु, हन != हस != हि != हु != हृञ् != हृष != ह्री != ह्वृ != ह्वेञ्).
- Archives batch to batches/batch_24_sa_ha.json.
- Bumps sw.js cache to sastrasvam-v24.

Usage (inside C:\sastrasvam):
  py .\apply_batch_24_sa_ha.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "सत्र",
    "lat": "सत्रयते",
    "gana": 10,
    "pada": "A",
    "quote": "\"सत्रमासते ऋषयः नैमिषारण्ये\" (श्रीमद्भागवतम् १.१.४ — नैमिषारण्यसत्रम्) (माधवीयधातुवृत्तौ — \"सत्र सन्तानक्रियायां चुरादिः आत्मनेपदी कथादिः — सत्रयते; सत्रम् = दीर्घकालिकयज्ञः सदाव्रतं च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the kathādi subgroup of Gaṇa 10A (`सत्रयते` — satrayate, 'performs an extended sacrificial session, sustains continuously'), this root names the sacred multi-year Vedic assembly `सत्रम्` (such as Śaunaka's thousand-year Naimiṣāraṇya Sattra where the Śrīmad Bhāgavatam was narrated, 1.1.4) and modern academic sessions.",
    "words": [
      [
        "सत्रम्",
        "prolonged Vedic sacrificial assembly (Bhāgavatam 1.1.4) / session / charitable feeding house"
      ],
      [
        "सत्रशाला",
        "charitable alms-house / sacrificial hall"
      ],
      [
        "सत्री (सत्रिन्)",
        "sage participating in a Vedic sattra"
      ]
    ]
  },
  {
    "dhatu": "सभाज",
    "lat": "सभाजयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"अतिथिं सभाजयति गृहस्थः\" (वाल्मीकिरामायणे / महाभारते) (माधवीयधातुवृत्तौ — \"सभाज प्रीतिदर्शनयोः चुरादिः परस्मैपदी सेट् — सभाजयति; सभाजनम् = आदरपूर्वकं स्वागतम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10P (`सभाजयति` — sabhājayati, 'greets warmly, honors, congratulates, pays court to'), this refined verb yields सभाजनम् (warm respectful reception/homage) and is closely tied to सभा (council hall / learned assembly).",
    "words": [
      [
        "सभाजनम्",
        "respectful greeting / warm hospitality / congratulation"
      ],
      [
        "सभा / सभासद्",
        "assembly / royal council / learned gathering · council member"
      ],
      [
        "सभापतिः",
        "president / chairperson of an assembly"
      ]
    ]
  },
  {
    "dhatu": "साध",
    "lat": "साध्नोति",
    "gana": 5,
    "pada": "P",
    "quote": "\"परित्राणाय साधूनां विनाशाय च दुष्कृताम्।\" (श्रीमद्भगवद्गीता ४.८) (माधवीयधातुवृत्तौ — \"साध संसिद्धौ स्वादिः परस्मैपदी अनिट् — साध्नोति, साध्नुतः, साध्नुवन्ति; णिचि साधयति; साध्नोति परार्थमिति साधुः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 5P root meaning to accomplish, perfect, achieve, or practice spiritual discipline (`साध्नोति` — sādhnoti; causative `साधयति` 'accomplishes/proves'). Shines in Bhagavad Gītā 4.8 (`परित्राणाय साधूनाम्` — 'For the protection of the virtuous [sādhūnām]') and gives साधना (spiritual practice), साधकः (aspirant), साधनम् (means), and साध्यम् (goal).",
    "words": [
      [
        "साधना / साधनम्",
        "dedicated spiritual discipline · instrument / means"
      ],
      [
        "साधुः / साध्वी",
        "virtuous saint / holy person (Gītā 4.8) · virtuous woman"
      ],
      [
        "साधकः",
        "spiritual aspirant / practitioner"
      ],
      [
        "साध्यम् / असाध्यम्",
        "achievable goal / thesis to be proven in Nyāya vs incurable / impossible"
      ],
      [
        "प्रसाधनम्",
        "adornment / toilet / furnishing"
      ]
    ]
  },
  {
    "dhatu": "सान्त्व",
    "lat": "सान्त्वयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"सान्त्वयति शोकार्तं मित्रम्\" (वाल्मीकिरामायणे / महाभारते) (माधवीयधातुवृत्तौ — \"सान्त्व सामप्रयोगे चुरादिः परस्मैपदी सेट् — सान्त्वयति; सान्त्वना = आश्वासनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10P (`सान्त्वयति` — sāntvayati, 'consoles, comforts tenderly, pacifies with gentle words'), this compassionate root yields सान्त्वना (consolation/comfort) and सान्त्वनम् (conciliatory soothing speech).",
    "words": [
      [
        "सान्त्वना / सान्त्वनम्",
        "consolation / comforting reassurance / gentle conciliation"
      ],
      [
        "सान्त्वितः",
        "consoled / comforted / pacified"
      ]
    ]
  },
  {
    "dhatu": "साम",
    "lat": "सामयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"वेदानां सामवेदोऽस्मि\" (श्रीमद्भगवद्गीता १०.२२) तथा च गीतायाम् १०.३५ — \"बृहत्साम तथा साम्नाम्\" (माधवीयधातुवृत्तौ — \"साम सान्त्वप्रयोगे चुरादिः — सामयति; साम = मधुरगानं सान्त्वनोपायश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10P (`सामयति` — sāmayati, 'conciliates, harmonizes, appeases gently'), this root is associated with साम / सामन् (sacred melodic Vedic chant — Bhagavad Gītā 10.22 `वेदानां सामवेदोऽस्मि`, 'Among the Vedas I am the Sāmaveda!') and the first diplomatic strategy of statecraft (`साम-दान-भेद-दण्ड`).",
    "words": [
      [
        "साम / सामवेदः",
        "sacred melodic chant / the Sāmaveda (Gītā 10.22) / gentle conciliation"
      ],
      [
        "बृहत्साम",
        "the grand Bṛhat-sāma hymn (Gītā 10.35)"
      ],
      [
        "सामनम्",
        "appeasing / harmonizing"
      ]
    ]
  },
  {
    "dhatu": "सृ",
    "lat": "सरति / सिसर्ति",
    "gana": 1,
    "pada": "P",
    "quote": "\"संसारः / सरस्वती\" (पाणिनीयसूत्रे 'पाघ्राध्मा... सर्ति...' ७.३.७८ शिति धावादेशो गतौ; भ्वादिः अनिट् — सरति; जुहोत्यादौ सिसर्ति; सरति प्रवहति इति सरित्, संसरति अस्मिन् इति संसारः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ root in Gaṇa 1P (`सरति` — 'flows, glides, moves swiftly'; replaces with `धाव` for swift running by Pāṇini 7.3.78) and Gaṇa 3P (`सिसर्ति`). Generates an extraordinary family: संसारः ('the ever-flowing cycle of worldly existence'), सरित् (river), सरः (lake), सरस्वती (Goddess of flowing wisdom & sacred river), प्रसारः (expansion), and अवसरः (opportunity).",
    "words": [
      [
        "संसारः",
        "the flowing cycle of birth and death (सम् + सृ)"
      ],
      [
        "सरस्वती",
        "Goddess of Learning & Music / sacred Vedic river ('abounding in flowing waters')"
      ],
      [
        "सरित् / सरः / सरोवरः",
        "flowing river · lake / lotus pond"
      ],
      [
        "प्रसारः / अनुसरणम्",
        "spreading / broadcasting · following faithfully"
      ],
      [
        "अवसरः / सारः",
        "timely opportunity · essence / core marrow"
      ]
    ]
  },
  {
    "dhatu": "सृज",
    "lat": "सृजति",
    "gana": 6,
    "pada": "P",
    "quote": "\"यदा यदा हि धर्मस्य ग्लानिर्भवति भारत। अभ्युत्थानमधर्मस्य तदात्मानं सृजाम्यहम्॥\" (श्रीमद्भगवद्गीता ४.७) (पाणिनीयसूत्रे 'सृजिदृशोर्झल्यमकिति' ६.१.५८ — लृटि स्रक्ष्यति, तुमुन् स्रष्टुम्; क्तप्रत्यये सृष्टः; तुदादिः अनिट् — सृजति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 6P root (`सृजति` — sṛjati, 'creates, manifests, emits, releases'; future `स्रक्ष्यति` & infinitive `स्रष्टुम्` by Pāṇini 6.1.58; kta `सृष्टः`). Immortalized in Bhagavad Gītā 4.7 ('Whenever Dharma declines, I manifest [sṛjāmi] Myself!') and yields सृष्टिः (cosmic creation), सर्गः (canto/creation), विसर्गः (Sanskrit visarga `ः` / offering), and उत्सर्गः (dedication/general rule).",
    "words": [
      [
        "सृष्टिः / सृजनम्",
        "cosmic creation / creative manifestation"
      ],
      [
        "सर्गः / विसर्गः",
        "creation / canto of an epic (e.g. Rāmāyaṇa) · Sanskrit visarga (`ः`) / relinquishing"
      ],
      [
        "स्रष्टा (स्रष्टृ)",
        "the Creator (Pāṇini 6.1.58)"
      ],
      [
        "उत्सर्गः / संसर्गः",
        "offering / general grammatical rule (paired with अपवाद) · close association"
      ],
      [
        "सृष्टः / उत्सृष्टः",
        "created / released / cast forth"
      ]
    ]
  },
  {
    "dhatu": "सृपॢ",
    "lat": "सर्पति",
    "gana": 1,
    "pada": "P",
    "quote": "\"सर्पति भुजगः / उपसर्पति गुरुम्\" (पाणिनीयसूत्रे 'अनुदात्तस्य चर्दुपधस्यान्यतरस्याम्' ६.१.५९ — लृटि स्रप्स्यति / सर्प्स्यति; भ्वादिः अनिट् — सर्पति; सर्पति गच्छतीति सर्पः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to glide, creep, crawl, or move gently (`सर्पति` — sarpati; future `स्रप्स्यति / सर्प्स्यति` by Pāṇini 6.1.59). Yields सर्पः (serpent — Bhagavad Gītā 10.28 `सर्पाणामस्मि वासुकिः`), सर्पिः (clarified ghee — 'flowing smoothly'), and उपसर्पणम् (approaching respectfully).",
    "words": [
      [
        "सर्पः",
        "serpent / snake ('the glider' — Gītā 10.28)"
      ],
      [
        "सर्पिः (सर्पिस्)",
        "clarified butter / sacred Vedic ghee"
      ],
      [
        "विसर्पणम् / परिसर्पणम्",
        "spreading gradually / creeping around"
      ]
    ]
  },
  {
    "dhatu": "षेवृ",
    "lat": "सेवते",
    "gana": 1,
    "pada": "A",
    "quote": "\"मां च योऽव्यभिचारेण भक्तियोगेन सेवते।\" (श्रीमद्भगवद्गीता १४.२६) तथा च गीतायाम् ४.३४ — \"प्रणिपातेन परिप्रश्नेन सेवया।\" (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४ + 'उपसर्गात्सुनोति... सेव...' ८.३.६५ — निषेवते, परिषेवते; भ्वादिः आत्मनेपदी सेट् — सेवते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A seṭ Gaṇa 1A षोपदेश root meaning to serve lovingly, honor, cultivate, or resort to (`सेवते` — sevate; flips to `ष` after नि/परि by Pāṇini 8.3.65 → `निषेवते`, `निषेवणम्`). Shines in Bhagavad Gītā 4.34 (`सेवया` — learning Truth through humble service to the Guru) and Gītā 14.26 (`भक्तियोगेन सेवते` — transcending the three guṇas through unwavering devotional service!).",
    "words": [
      [
        "सेवा / सेवनम्",
        "selfless service / loving devotion / partaking (Gītā 4.34)"
      ],
      [
        "सेवकः",
        "humble servant / devotee"
      ],
      [
        "सेव्यः / सेवनीयः",
        "worthy of service and adoration"
      ],
      [
        "निषेवणम् / आसेवनम्",
        "habitual practice / resorting to (षत्व 8.3.65)"
      ]
    ]
  },
  {
    "dhatu": "षो",
    "lat": "स्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"व्यवसायात्मिका बुद्धिरेकेह कुरुनन्दन।\" (श्रीमद्भगवद्गीता २.४१) (पाणिनीयसूत्रे 'ओतः श्यनि' ७.३.७१ — ओकारलोपे स्यति; 'दो दद् घोः' / क्तप्रत्यये सितः; दिवादिः परस्मैपदी अनिट् — 'षो अन्तकर्मणि')",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the four classic ओ-ending Gaṇa 4P roots (dropping final ओ before śyan by Pāṇini 7.3.71 → `स्यति`, 'brings to an end, completes, determines'; kta `सितः`). Prefixed with वि + अव it produces the towering Gītā term व्यवसायः (one-pointed firm resolve — Gītā 2.41 `व्यवसायात्मिका बुद्धिः`, 9.30 `सम्यग्व्यवसितो हि सः`) alongside अवसानम् (conclusion/termination).",
    "words": [
      [
        "व्यवसायः / व्यवसितः",
        "firm resolute determination (Gītā 2.41, 9.30) / enterprise or profession"
      ],
      [
        "अवसानम्",
        "end / culmination / pause at the end of an utterance (Pāṇini 1.4.110)"
      ],
      [
        "अध्यवसायः",
        "persevering ascertainment / decisive willpower"
      ]
    ]
  },
  {
    "dhatu": "स्कन्दिर्",
    "lat": "स्कन्दति",
    "gana": 1,
    "pada": "P",
    "quote": "\"सेनानीनामहं स्कन्दः सरसामस्मि सागरः॥\" (श्रीमद्भगवद्गीता १०.२४) (माधवीयधातुवृत्तौ — \"स्कन्दिर् गतिशोषणयोः भ्वादिः परस्मैपदी अनिट् — स्कन्दति; क्तप्रत्यये स्कन्नः; स्कन्दति अरीन् इति स्कन्दः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to leap, spring forth, ascend, spill, or vanquish (`स्कन्दति` — skandati; kta `स्कन्नः`). Yields स्कन्दः (Lord Kārttikeya / Murugan — hailed in Bhagavad Gītā 10.24: 'Among commanders, I am Skanda!') and स्कन्धः (shoulder / mighty branch / Canto of the Śrīmad Bhāgavatam).",
    "words": [
      [
        "स्कन्दः",
        "Lord Kārttikeya / Subrahmaṇya — celestial commander (Gītā 10.24)"
      ],
      [
        "स्कन्धः",
        "shoulder / tree trunk / major Canto (e.g. Daśama-skandha of Bhāgavatam)"
      ],
      [
        "स्कन्नः / अवस्कन्दः",
        "spilled / leaped · sudden assault or attack"
      ]
    ]
  },
  {
    "dhatu": "स्कम्भ",
    "lat": "स्कभ्नाति / स्कभ्नोति",
    "gana": 9,
    "pada": "P",
    "quote": "\"स्कम्भो दाधार द्यावापृथिवी उभे इमे।\" (अथर्ववेदः १०.७.३५ — स्कम्भसूक्तम्) (पाणिनीयसूत्रे 'स्तम्भुस्तुम्भुस्कम्भुस्कुम्भुस्कुभ्यः श्नुश्च' ३.१.८२ — क्र्यादौ स्कभ्नाति, स्वादौ स्कभ्नोति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Atharvaveda · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 3.1.82, स्कम्भ takes both Gaṇa 9 (`स्कभ्नाति`) and Gaṇa 5 (`स्कभ्नोति`, 'props up, pillars, sustains'). Celebrated in the majestic Skambha-sūkta of the Atharvaveda (10.7: 'The Cosmic Pillar [Skambhaḥ] alone upholds both heaven and earth!') and yields विष्कम्भः (prop / dramatic interlude `विष्कम्भकः` in Nāṭyaśāstra).",
    "words": [
      [
        "स्कम्भः",
        "the Cosmic Axis / Pillar upholding heaven and earth (Atharvaveda 10.7)"
      ],
      [
        "विष्कम्भः / विष्कम्भकः",
        "supporting bar / introductory interlude scene in Sanskrit drama"
      ]
    ]
  },
  {
    "dhatu": "स्खल",
    "lat": "स्खलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"अस्खलितगतिः\" (काव्येषु / महाभारते) (माधवीयधातुवृत्तौ — \"स्खल सञ्चलने भ्वादिः परस्मैपदी सेट् — स्खलति; स्खलनं पादभ्रंशः दोषो वा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to stumble, trip, falter, or err in speech/conduct (`स्खलति` — skhalati, Gaṇa 1P seṭ), this root gives स्खलनम् (slipping/stumbling/lapse), स्खलितः (faltered), and अस्खलितः (unwavering, fluent, sure-footed).",
    "words": [
      [
        "स्खलनम् / प्रस्खलनम्",
        "stumbling / slipping / moral or verbal lapse"
      ],
      [
        "अस्खलितः",
        "unfaltering / fluent / steady and sure"
      ],
      [
        "स्खलितम्",
        "error / slip / stumbling step"
      ]
    ]
  },
  {
    "dhatu": "स्तन",
    "lat": "स्तनति / स्तनयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"स्तनयति मेघो नभसि\" (माधवीयधातुवृत्तौ — \"स्तन शब्दे भ्वादौ स्तनति, चुरादौ स्तनयति; स्तनयित्नुः = गर्जन् मेघः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to thunder, rumble deeply, or resound (`स्तनति` 1P / `स्तनयति` 10P, cognate with English 'thunder'!), yielding स्तनयित्नुः (thundering rain-cloud in Vedic & classical poetry) and स्तनितम् (roll of thunder).",
    "words": [
      [
        "स्तनयित्नुः",
        "thunder / thundering monsoon cloud"
      ],
      [
        "स्तनितम्",
        "deep rumbling of thunder / roaring"
      ]
    ]
  },
  {
    "dhatu": "स्तम्भ",
    "lat": "स्तभ्नाति / स्तभ्नोति",
    "gana": 9,
    "pada": "P",
    "quote": "\"अयुक्तः प्राकृतः स्तब्धः शठो नैष्कृतिकोऽलसः।\" (श्रीमद्भगवद्गीता १८.२८) तथा च गीतायाम् १६.१७ — \"आत्मसम्भाविताः स्तब्धाः\" (पाणिनीयसूत्रे ३.१.८२ — स्तभ्नाति/स्तभ्नोति; क्तप्रत्यये स्तब्धः; स्तम्भः = आधारस्तम्भः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "Taking both Gaṇa 9 (`स्तभ्नाति`) and Gaṇa 5 (`स्तभ्नोति`) by Pāṇini 3.1.82 (`स्तम्भ` — 'props firmly, checks, arrests, stiffens'; kta `स्तब्धः`). Gives स्तम्भः (pillar/column — e.g. the pillar from which Lord Narasiṁha emerged!), स्तब्धः (stubborn/rigid in Gītā 16.17 & 18.28, or awestruck silent), and स्तम्भनम् (checking/immobilizing).",
    "words": [
      [
        "स्तम्भः",
        "pillar / column / support (also stiffness)"
      ],
      [
        "स्तब्धः",
        "rigid / stubborn (Gītā 16.17, 18.28) / stunned speechless in awe"
      ],
      [
        "स्तम्भनम् / अवष्टम्भः",
        "arresting / checking · leaning upon / firm support (Gītā 9.8: अवष्टभ्य)"
      ]
    ]
  },
  {
    "dhatu": "ष्टुञ्",
    "lat": "स्तौति / स्तुते",
    "gana": 2,
    "pada": "U",
    "quote": "\"स्तुवन्ति स्तुतिभिः पुष्कलाभिः॥\" (श्रीमद्भगवद्गीता ११.२१) तथा च गीतायाम् १२.१९ — \"तुल्यनिन्दास्तुतिर्मौनी\" (पाणिनीयसूत्रे 'तुस्तुशम्यमः सार्वधातुके' ७.३.८९ — ईडागमे स्तवीति / स्तौति, स्तुते; अदादिः अनिट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 2U षोपदेश root (`स्तौति / स्तवीति` P, `स्तुते` A by Pāṇini 7.3.89, 'praises, glorifies, chants sacred hymns'). Shines in Bhagavad Gītā 11.21 (sages praising the Cosmic Form with radiant hymns `स्तुवन्ति स्तुतिभिः`) and yields स्तोत्रम् (devotional hymn), स्तुतिः (praise), स्तवः, and प्रस्तावना (dramatic prologue).",
    "words": [
      [
        "स्तुतिः / स्तोत्रम्",
        "hymn of praise / devotional stotra (Gītā 11.21, 12.19)"
      ],
      [
        "स्तवः / स्तवनम्",
        "eulogy / chanting hymns (e.g. Viṣṇu-sahasranāma-stotra)"
      ],
      [
        "प्रस्तावः / प्रस्तावना",
        "proposal / introduction / prologue of a Sanskrit play"
      ],
      [
        "प्रस्तुतः / स्तुत्यः",
        "presented / topic at hand · praiseworthy"
      ]
    ]
  },
  {
    "dhatu": "स्तृञ्",
    "lat": "स्तृणोति / स्तृणुते",
    "gana": 5,
    "pada": "U",
    "quote": "\"कुशान्स्तृणोति यज्ञे\" (माधवीयधातुवृत्तौ — \"स्तृञ् आच्छादने स्वादिः उभयपदी अनिट् — स्तृणोति, स्तृणुते; क्तप्रत्यये स्तृतः, विस्तृतः; विस्तारः = प्रपञ्चनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 5U root (`स्तृणोति / स्तृणुते` — 'spreads out, strews kuśa grass, covers, expands'; kta `स्तृतः`, `विस्तृतः`). Yields विस्तारः (elaborate expanse — Bhagavad Gītā 10.18 `विस्तरेण जनार्दन` 'tell me in detail!', 11.2), विस्तृतः (vast/extensive), स्तरः (layer/level), and प्रस्तरः (stone slab/couch).",
    "words": [
      [
        "विस्तारः / विस्तरः",
        "expansion / detailed exposition (Gītā 10.18, 10.40)"
      ],
      [
        "विस्तृतः",
        "vast / extensive / widespread"
      ],
      [
        "स्तरः",
        "layer / stratum / level"
      ],
      [
        "प्रस्तरः",
        "stone / slab / spread-out bed of leaves"
      ]
    ]
  },
  {
    "dhatu": "स्तॄञ्",
    "lat": "स्तृणाति / स्तृणीते",
    "gana": 9,
    "pada": "U",
    "quote": "\"विस्तीर्णं गगनम् / आस्तरणम्\" (पाणिनीयसूत्रे 'प्वादीनां ह्रस्वः' ७.३.८० — स्तृणाति, स्तृणीते; क्तप्रत्यये स्तीर्णः, विस्तीर्णः; क्र्यादिः उभयपदी सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The long-ॠ Gaṇa 9U (Kryādi) partner of स्तृञ्, shortened by Pāṇini 7.3.80 (`स्तृणाति / स्तृणीते`, 'spreads wide, scatters, covers over') with kta `स्तीर्णः` (via `ऋत इद्धातोः` 7.1.100). Gives विस्तीर्णः (wide/expansive), आस्तरणम् (carpet/bed-spread), and संस्तरः (couch of grass/flowers).",
    "words": [
      [
        "विस्तीर्णः / स्तीर्णः",
        "wide / expansive / strewn across"
      ],
      [
        "आस्तरणम्",
        "carpet / mat / spread-out cloth or seat"
      ],
      [
        "संस्तरः",
        "bed / couch of kuśa grass or petals"
      ]
    ]
  },
  {
    "dhatu": "स्तेन",
    "lat": "स्तेनयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"तैर्दत्तानप्रदायैभ्यो यो भुङ्क्ते स्तेन एव सः॥\" (श्रीमद्भगवद्गीता ३.१२) तथा च योगसूत्रे २.३० — \"अहिंसासत्यास्तेयब्रह्मचर्यापरिग्रहा यमाः।\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Yoga Sūtra · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10P (`स्तेनयति` — stenayati, 'steals, takes what is not given'), this root gives Bhagavad Gītā 3.12's famous ecological & spiritual ethic ('One who enjoys nature's gifts without giving back in yajña is indeed a thief [stena eva saḥ]!') and Patañjali's 3rd Yama: अस्तेयम् (non-stealing / integrity).",
    "words": [
      [
        "अस्तेयम्",
        "non-stealing / honesty (3rd Yama in Yoga Sūtra 2.30)"
      ],
      [
        "स्तेनः",
        "thief / stealer (Gītā 3.12)"
      ],
      [
        "स्तेयम्",
        "theft / misappropriation"
      ]
    ]
  },
  {
    "dhatu": "स्त्यै",
    "lat": "स्त्यायति",
    "gana": 1,
    "pada": "P",
    "quote": "\"स्त्यायति सङ्घाते शब्दे च\" (पाणिनीयसूत्रे 'स्त्यायः प्रपूर्वस्य' ६.१.२३ — प्रपूर्वः प्रस्तीतः / प्रस्तीमः; अन्यत्र स्त्यानः; भ्वादिः अनिट् — स्त्यायति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Yoga Sūtra · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to condense, stiffen into a mass, or grow sluggish (`स्त्यायति` — styāyati; kta `स्त्यानः`). Yields स्त्यानम् (mental sloth/dullness — listed by Patañjali in Yoga Sūtra 1.30 as one of the nine antarāyas or obstacles to Yoga!).",
    "words": [
      [
        "स्त्यानम्",
        "mental sluggishness / apathy / obstacle to Yoga (Yoga Sūtra 1.30)"
      ],
      [
        "संस्त्यानः",
        "condensed / congealed / crowded together"
      ]
    ]
  },
  {
    "dhatu": "स्ना",
    "lat": "स्नाति",
    "gana": 2,
    "pada": "P",
    "quote": "\"गङ्गायां स्नाति मुनिः\" (माधवीयधातुवृत्तौ — \"स्ना शौचे अदादिः परस्मैपदी अनिट् — स्नाति, स्नातः, स्नान्ति; क्तप्रत्यये स्नातः; स्नातको ब्रह्मचारी\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Manu Smṛti · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 2P root meaning to bathe, perform ritual ablution, or purify oneself (`स्नाति` — snāti; kta `स्नातः`). Yields स्नानम् (sacred bath — e.g. Māgha-snānam, Kumbha-snānam) and स्नातकः (a Vedic graduate who has taken the ceremonial bath of Samāvartana upon completing Gurukula study!).",
    "words": [
      [
        "स्नानम्",
        "bathing / sacred river ablution"
      ],
      [
        "स्नातकः",
        "Vedic graduate (having completed Gurukula & Samāvartana bath)"
      ],
      [
        "स्नातः / सुस्नातः",
        "bathed / purified"
      ]
    ]
  },
  {
    "dhatu": "स्पन्दि",
    "lat": "स्पन्दते",
    "gana": 1,
    "pada": "A",
    "quote": "\"स्पन्दते प्राणः\" (कश्मीरशैवदर्शने — स्पन्दकारिका) (माधवीयधातुवृत्तौ — \"स्पदि किञ्चिच्चलने भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — स्पन्दते; स्पन्दः = जीवनस्फुरणम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Spandakārikā · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), spad[i] forms `स्पन्दते` (spandate — throbs gently, vibrates, pulses with living energy). Gives स्पन्दः / स्पन्दनम् (heartbeat / dynamic creative pulse of Consciousness — the cornerstone of Kashmir Śaivism's Spandakārikā) and निःस्पन्दः (motionless).",
    "words": [
      [
        "स्पन्दः / स्पन्दनम्",
        "vibration / pulse / heartbeat / dynamic throb of Consciousness"
      ],
      [
        "निःस्पन्दः",
        "utterly still / motionless / tranquil"
      ],
      [
        "परिस्पन्दः",
        "vibratory movement / cosmic pulsation"
      ]
    ]
  },
  {
    "dhatu": "स्पर्ध",
    "lat": "स्पर्धते",
    "gana": 1,
    "pada": "A",
    "quote": "\"स्पर्धते वीरेण वीरः\" (महाभारते / नीतिशास्त्रे) (माधवीयधातुवृत्तौ — \"स्पर्ध सङ्घर्षे भ्वादिः आत्मनेपदी सेट् — स्पर्धते; स्पर्धा = परस्परातिशयितुमिच्छा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to compete, rival, emulate eagerly, or vie with (`स्पर्धते` — spardhate, Gaṇa 1A seṭ), this vigorous root yields स्पर्धा (competition/emulation), प्रतिस्पर्धा (rivalry/contest), and प्रतिस्पर्धी (competitor/rival).",
    "words": [
      [
        "स्पर्धा / प्रतिस्पर्धा",
        "competition / rivalry / emulation"
      ],
      [
        "स्पर्धी / प्रतिस्पर्धी",
        "competitor / challenger / rival"
      ],
      [
        "निःस्पर्धः",
        "free from jealousy or rivalry"
      ]
    ]
  },
  {
    "dhatu": "स्पृश",
    "lat": "स्पृशति",
    "gana": 6,
    "pada": "P",
    "quote": "\"मात्रास्पर्शास्तु कौन्तेय शीतोष्णसुखदुःखदाः।\" (श्रीमद्भगवद्गीता २.१४) तथा च गीतायाम् ५.२७ — \"स्पर्शान्कृत्वा बहिर्बाह्यान्\" (पाणिनीयसूत्रे 'अनुदात्तस्य चर्दुपधस्यान्यतरस्याम्' ६.१.५९ — लृटि स्प्रक्ष्यति/स्पर्क्ष्यति; तुदादिः अनिट् — स्पृशति; क्तप्रत्यये स्पृष्टः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 6P root meaning to touch, come into sensory contact with, or attain (`स्पृशति` — spṛśati; kta `स्पृष्टः`; future `स्प्रक्ष्यति/स्पर्क्ष्यति`). Central to Bhagavad Gītā 2.14 (`मात्रास्पर्शाः` — contact of senses with objects), 11.24 (`नभःस्पृशम्` — 'touching the sky'), and Sanskrit phonetics (`स्पर्शवर्णाः` — the 25 stop consonants from क् to म्).",
    "words": [
      [
        "स्पर्शः / संस्पर्शः",
        "touch / sensory contact (Gītā 2.14, 5.22) · the 25 stop consonants (क्–म्)"
      ],
      [
        "स्पृष्टः / अस्पृष्टः",
        "touched / contacted vs untouched / pristine"
      ],
      [
        "नभःस्पृक् / मर्मस्पर्शी",
        "touching the sky (Gītā 11.24) · deeply heart-touching"
      ],
      [
        "उपस्पर्शनम्",
        "ritual sipping/touching of water for purification"
      ]
    ]
  },
  {
    "dhatu": "स्पृह",
    "lat": "स्पृहयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"न मां कर्माणि लिम्पन्ति न मे कर्मफले स्पृहा।\" (श्रीमद्भगवद्गीता ४.१४) तथा च गीतायाम् २.७१ — \"पुमांश्चरति निःस्पृहः॥\" (पाणिनीयसूत्रे 'स्पृहेरीप्सितः' १.४.३६ — ईप्सितस्य चतुर्थीविभक्तिः: \"पुष्पेभ्यः स्पृहयति\"; चुरादिः कथादिः — स्पृहयति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "The textbook model for Pāṇini 1.4.36 (`स्पृहेरीप्सितः` — putting the desired object in the Dative: `पुष्पेभ्यः स्पृहयति` 'longs for flowers'!). Belonging to Gaṇa 10P kathādi (`स्पृहयति`), it shines in Bhagavad Gītā 4.14 ('I have no craving [na spṛhā] for the fruits of action') and 2.71 praising the sage who walks `निःस्पृहः` (free from all longing).",
    "words": [
      [
        "स्पृहा",
        "longing / eager desire / craving (Gītā 4.14)"
      ],
      [
        "निःस्पृहः",
        "free from all selfish desire (Gītā 2.71, 6.18)"
      ],
      [
        "स्पृहणीयः",
        "enviable / admirable / worthy of aspiration"
      ]
    ]
  },
  {
    "dhatu": "स्फुट",
    "lat": "स्फुटति",
    "gana": 6,
    "pada": "P",
    "quote": "\"स्फुटति कमलम् / स्फोटवादः\" (भर्तृहरेर्वाक्यपदीयम् — शब्दब्रह्मस्फोटः) (माधवीयधातुवृत्तौ — \"स्फुट विकसने तुदादिः कुटादिः सेट् — स्फुटति; भ्वादौ स्फोटति, चुरादौ स्फोटयति; स्फुटति अर्थोऽस्मादिति स्फोटः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vākyapadīya (Bhartṛhari) · Mādhavīya Dhātuvṛtti",
    "trans": "A kuṭādi Gaṇa 6P seṭ root meaning to burst open, blossom, crack, or flash into clear meaning (`स्फुटति` — sphuṭati). Gives one of the most profound concepts in Indian philosophy of language: स्फोटः (Sphoṭa — the unitary burst of meaning flashing in consciousness, expounded by Bhartṛhari in Vākyapadīya!), plus स्फुटः (crystal-clear) and विस्फोटः (explosion).",
    "words": [
      [
        "स्फोटः / स्फोटवादः",
        "unitary flash of linguistic meaning (Bhartṛhari's Vākyapadīya) / bursting open"
      ],
      [
        "स्फुटः / प्रस्फुटितः",
        "distinct / clear / manifest · freshly blossomed"
      ],
      [
        "विस्फोटः",
        "explosion / burst / boil in Āyurveda"
      ],
      [
        "स्फटिकः",
        "pure transparent quartz crystal (semantic kin)"
      ]
    ]
  },
  {
    "dhatu": "स्फायी",
    "lat": "स्फायते",
    "gana": 1,
    "pada": "A",
    "quote": "\"स्फायते वर्धते समृद्ध्या\" (पाणिनीयसूत्रे 'स्फायः स्फी निष्ठायाम्' ६.१.२२ — क्तप्रत्यये स्फीतः; भ्वादिः आत्मनेपदी सेट् — स्फायते; णिचि स्फावयति ७.३.४१)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to swell, expand, flourish, or grow abundant (`स्फायते` — sphāyate, Gaṇa 1A seṭ; irregular kta `स्फीतः` by Pāṇini 6.1.22 and causative `स्फावयति` by 7.3.41). Yields स्फीतः (prosperous, abundant, flourishing — e.g. `स्फीतं राज्यम्`) and स्फीतिः (expansion / economic inflation in modern Sanskrit).",
    "words": [
      [
        "स्फीतः",
        "prosperous / abundant / swelling / flourishing (Pāṇini 6.1.22)"
      ],
      [
        "स्फीतिः / मुद्रास्फीतिः",
        "expansion / abundance · monetary inflation (modern Sanskrit)"
      ]
    ]
  },
  {
    "dhatu": "स्फुर",
    "lat": "स्फुरति",
    "gana": 6,
    "pada": "P",
    "quote": "\"हृदि स्फुरति ज्ञानदीपः\" (वेदान्त-काव्यपरम्परायाम्) (माधवीयधातुवृत्तौ — \"स्फुर स्फुल सञ्चलने तुदादिः कुटादिः सेट् — स्फुरति; णिचि स्फारयति/स्फोरयति; स्फूर्तिः = चैतन्यप्रकाशनमुत्साहश्च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vedānta & Kāvya Tradition · Mādhavīya Dhātuvṛtti",
    "trans": "A kuṭādi Gaṇa 6P seṭ root meaning to flash, sparkle, throb with vitality, or dawn spontaneously in the mind (`स्फुरति` — sphurati). Gives स्फूर्तिः (lively inspiration, freshness, vigor), स्फुरणम् (intuitive flash of truth or creative insight), and विस्फुरितः (gleaming/sparkling).",
    "words": [
      [
        "स्फूर्तिः",
        "vibrant energy / inspiration / quickness / radiant manifestation"
      ],
      [
        "स्फुरणम् / प्रस्फुरणम्",
        "intuitive flashing of insight / throbbing / sparkling"
      ],
      [
        "विस्फुरितः",
        "flashing / trembling with light / gleaming"
      ]
    ]
  },
  {
    "dhatu": "स्मृ",
    "lat": "स्मरति",
    "gana": 1,
    "pada": "P",
    "quote": "\"अन्तकाले च मामेव स्मरन्मुक्त्वा कलेवरम्।\" (श्रीमद्भगवद्गीता ८.५) तथा च गीतायाम् ८.१४ — \"अनन्यचेताः सततं यो मां स्मरति नित्यशः।\" (माधवीयधातुवृत्तौ — \"स्मृ चिन्तायां भ्वादिः परस्मैपदी अनिट् — स्मरति; क्तप्रत्यये स्मृतः; स्मर्यते इति स्मृतिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to remember, recollect lovingly, meditate upon, or record traditional law (`स्मरति` — smarati; kta `स्मृतः`). Anchors Bhagavad Gītā 8.5 & 8.14 ('To one who constantly remembers [smarati] Me with undivided mind, I am easily attained!') and defines the entire स्मृतिः corpus (Bhagavad Gītā, Itihāsas, Purāṇas, Dharmaśāstras — 'that which is remembered from Veda').",
    "words": [
      [
        "स्मृतिः",
        "memory / spiritual recollection (Gītā 18.73) · Smṛti scriptures (Manu, Gītā, Purāṇas)"
      ],
      [
        "स्मरणम् / अनुस्मरणम्",
        "loving remembrance of the Divine (3rd limb of Navadhā Bhakti; Gītā 8.7)"
      ],
      [
        "विस्मरणम् / विस्मृतिः",
        "forgetfulness / oblivion"
      ],
      [
        "स्मारकम् / संस्मरणम्",
        "memorial / monument · memoir / reminiscence"
      ],
      [
        "स्मरः",
        "Kāmadeva ('memory/longing')"
      ]
    ]
  },
  {
    "dhatu": "स्यन्दू",
    "lat": "स्यन्दते",
    "gana": 1,
    "pada": "A",
    "quote": "\"ततः श्वेतैर्हयैर्युक्ते महति स्यन्दने स्थितौ।\" (श्रीमद्भगवद्गीता १.१४) (माधवीयधातुवृत्तौ — \"स्यन्दू प्रस्रवणे भ्वादिः आत्मनेपदी; ऊदित्त्वाद् वेट् — स्यन्दिता/स्यन्ता; क्तप्रत्यये स्यन्नः; स्यन्दते वेगं गच्छतीति स्यन्दनः रथः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Marked with long ū (ūdit → Veṭ), `स्यन्दू` (`स्यन्दते` — syandate, 'streams swiftly, oozes, glides, races smoothly') yields स्यन्दनः (a swift chariot — Bhagavad Gītā 1.14 `महति स्यन्दने स्थितौ`, describing Kṛṣṇa and Arjuna standing in their grand white-horsed chariot!), निष्यन्दः (trickling nectar), and अभिष्यन्दः (excessive secretion in Āyurveda).",
    "words": [
      [
        "स्यन्दनः",
        "swift chariot (Gītā 1.14: महति स्यन्दने स्थितौ) / flowing"
      ],
      [
        "निष्यन्दः / स्यन्दः",
        "oozing nectar / streaming flow"
      ],
      [
        "स्यन्नः",
        "streamed / trickled / flowed"
      ]
    ]
  },
  {
    "dhatu": "स्रन्सु",
    "lat": "स्रंसते",
    "gana": 1,
    "pada": "A",
    "quote": "\"गाण्डीवं स्रंसते हस्तात्त्वक्चैव परिदह्यते।\" (श्रीमद्भगवद्गीता १.३०) (पाणिनीयसूत्रे 'अनिदितां हल उपधायाः क्ङिति' ६.४.२४ — क्तप्रत्यये स्रस्तः; भ्वादिः आत्मनेपदी सेट् — स्रंसते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A seṭ Gaṇa 1A root meaning to slip down, drop from one's grasp, or fall loose (`स्रंसते` — sraṁsate; drops its nasal in kta by Pāṇini 6.4.24 → `स्रस्तः`). Immortalized in Arjuna's dramatic collapse in Bhagavad Gītā 1.30: 'My Gāṇḍīva bow slips (sraṁsate) from my hand and my skin burns all over!'",
    "words": [
      [
        "स्रस्तः / विस्रस्तः",
        "slipped down / loosened / drooping (Pāṇini 6.4.24)"
      ],
      [
        "स्रंसनम् / विस्रंसनम्",
        "slipping / dropping / gentle laxative action in Āyurveda"
      ]
    ]
  },
  {
    "dhatu": "स्रु",
    "lat": "स्रवति",
    "gana": 1,
    "pada": "P",
    "quote": "\"स्रोतसामस्मि जाह्नवी॥\" (श्रीमद्भगवद्गीता १०.३१) (पाणिनीयसूत्रे 'णिश्रिद्रुस्रुभ्यः कर्तरि चङ्' ३.१.४८ — लुङि असुस्रुवत्; भ्वादिः परस्मैपदी अनिट् — स्रवति; स्रवतीति स्रोतः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 1P root meaning to flow, stream, gush, or trickle (`स्रवति` — sravati; special reduplicated aorist `असुस्रुवत्` by Pāṇini 3.1.48). Yields स्रोतस् (flowing river/current/bodily channel in Āyurveda — Bhagavad Gītā 10.31: 'Among flowing rivers [srotasām], I am the Gaṅgā!'), स्रावः (flow/secretion), and प्रस्रवणम् (mountain spring).",
    "words": [
      [
        "स्रोतः (स्रोतस्)",
        "flowing river / stream / source / Āyurvedic body-channel (Gītā 10.31)"
      ],
      [
        "स्रावः / स्रवणम्",
        "flowing / oozing / secretion"
      ],
      [
        "प्रस्रवणम्",
        "mountain waterfall / gushing spring"
      ],
      [
        "परिस्रुतः",
        "overflowing / streaming"
      ]
    ]
  },
  {
    "dhatu": "ष्वद",
    "lat": "स्वदते / स्वादयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"अमृतरसमास्वादयति\" (माधवीयधातुवृत्तौ — \"ष्वद आस्वादने भ्वादिः आत्मनेपदी सेट् — स्वदते; चुरादौ स्वादयति; स्वादः = रसः, स्वादुः = मधुरः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to taste sweet/delicious (`स्वदते` 1A) or to savor and relish deeply (`स्वादयति / आस्वादयति` 10P), this savory root yields स्वादः (taste/flavor), आस्वादनम् (relishing food or aesthetic/devotional rasa), and स्वादुः / सुस्वादुः (sweet/delicious).",
    "words": [
      [
        "स्वादः / आस्वादनम्",
        "flavor / taste · relishing food or poetic/devotional rasa"
      ],
      [
        "स्वादुः / सुस्वादुः",
        "delicious / sweet / palatable"
      ],
      [
        "आस्वादितः",
        "tasted / savored / relished"
      ]
    ]
  },
  {
    "dhatu": "स्वन",
    "lat": "स्वनति",
    "gana": 1,
    "pada": "P",
    "quote": "\"स्वनति मेघो वीणा वा\" (माधवीयधातुवृत्तौ — \"स्वन शब्दे भ्वादिः घटादिः परस्मैपदी सेट् — स्वनति; णिचि स्वनयति; स्वनः = ध्वनिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A ghaṭādi Gaṇa 1P seṭ root (short causative `स्वनयति`, 'sounds, hums, resonates, sings'), yielding स्वनः (sound/tone) and निःस्वनः (deep resonance/roar — cognate with Latin sonus and English 'sound'!).",
    "words": [
      [
        "स्वनः / निःस्वनः",
        "sound / musical tone / deep resonance"
      ],
      [
        "प्रस्वनः",
        "loud roaring or ringing sound"
      ]
    ]
  },
  {
    "dhatu": "ष्वृ",
    "lat": "स्वरति",
    "gana": 1,
    "pada": "P",
    "quote": "\"मन्त्रो हीनः स्वरतो वर्णतो वा\" (पाणिनीयशिक्षा ५२) (पाणिनीयसूत्रे 'स्वरतिसूतिसूयतिधूञूदितो वा' ७.२.४४ वेट्; भ्वादिः परस्मैपदी — स्वरति; स्वरः = अच्, उदात्तादिः, सप्तस्वराश्च)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇinīya Śikṣā · Pāṇini Aṣṭādhyāyī",
    "trans": "The lead root of Pāṇini 7.2.44 (Veṭ: `स्वरति` — svarati, 'sounds, chants in Vedic pitch, praises'), giving the foundational Sanskrit word स्वरः (vowel `अच्`, the three Vedic pitch accents उदात्त/अनुदात्त/स्वरित, and the seven musical notes `सा-रे-ग-म-प-ध-नि` of Indian classical music!).",
    "words": [
      [
        "स्वरः",
        "vowel / musical note (sapta-svara) / Vedic pitch-accent (Pāṇinīya Śikṣā)"
      ],
      [
        "स्वरितः",
        "circumflex Vedic accent combining udātta and anudātta (Pāṇini 1.2.31)"
      ],
      [
        "सुस्वरः / निःस्वरः",
        "melodious / sweet-voiced vs silent / voiceless"
      ]
    ]
  },
  {
    "dhatu": "ञिष्विदा",
    "lat": "स्विद्यति / स्वेदते",
    "gana": 4,
    "pada": "P",
    "quote": "\"स्विद्यति गात्रम्\" (चरकसंहितायां सूत्रस्थाने १४ — \"स्वेदाध्यायः\") (पाणिनीयसूत्रे 'ञीतः क्तः' ३.२.१८७ — वर्तमाने स्विन्नः; दिवादिः अनिट् स्विद्यति; भ्वादौ स्वेदते सेट्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Caraka Saṁhitā · Pāṇini Aṣṭādhyāyī",
    "trans": "Marked with initial ञि (ñit → present-tense kta `स्विन्नः` 'perspiring right now', Pāṇini 3.2.187), this root conjugates in Gaṇa 4P (`स्विद्यति`) and Gaṇa 1A (`स्वेदते`, 'sweats, perspires, steams' — cognate with English 'sweat'). Central to Āyurveda as स्वेदनम् (herbal steam sudation therapy before Pañcakarma) and स्वेदजः (one of the 4 classical life-origins).",
    "words": [
      [
        "स्वेदः",
        "perspiration / sweat (one of the 8 Sāttvika-bhāvas in Nāṭyaśāstra)"
      ],
      [
        "स्वेदनम्",
        "herbal steam / sudation therapy in Āyurveda (Caraka Saṁhitā)"
      ],
      [
        "स्विन्नः",
        "perspiring / steamed (present-tense kta via ञि-marker)"
      ],
      [
        "स्वेदजः",
        "born of warmth and moisture (one of 4 biological classes)"
      ]
    ]
  },
  {
    "dhatu": "हन",
    "lat": "हन्ति",
    "gana": 2,
    "pada": "P",
    "quote": "\"य एनं वेत्ति हन्तारं यश्चैनं मन्यते हतम्। उभौ तौ न विजानीतो नायं हन्ति न हन्यते॥\" (श्रीमद्भगवद्गीता २.१९) (पाणिनीयसूत्रे 'हो हन्तेर्ञ्णिन्नेषु' ७.३.५४ — 3rd Pl. घ्नन्ति, णिचि घातयति; क्तप्रत्यये हतः; अदादिः अनिट् — हन्ति, हतः, घ्नन्ति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the most dramatic Gaṇa 2P aniṭ roots (`हन्ति`, dual `हतः`, pl. `घ्नन्ति` by Pāṇini 7.3.54, causative `घातयति`, kta `हतः`, 'strikes, slays, destroys, overcomes'). Immortalized in Bhagavad Gītā 2.19 & Kaṭha Upaniṣad 1.2.19: 'Neither does the Self slay (na hanti) nor is It ever slain (na hanyate)!'",
    "words": [
      [
        "हन्ता / हत्या",
        "slayer (Gītā 2.19) · slaying / killing"
      ],
      [
        "घातः / आघातः / प्रतिघातः",
        "blow / stroke (Pāṇini 7.3.54) · impact / trauma · counter-blow"
      ],
      [
        "हतः / निहतः / संहतिः",
        "slain / struck · compactness / solid union (सम् + हन्)"
      ],
      [
        "विघ्नः / कृतघ्नः",
        "obstacle (वि + हन्) · ungrateful person ('destroyer of kindness')"
      ],
      [
        "व्याघातः",
        "logical contradiction / obstruction"
      ]
    ]
  },
  {
    "dhatu": "हर्य",
    "lat": "हर्यति",
    "gana": 1,
    "pada": "P",
    "quote": "\"हर्यति कामयते गच्छति वा\" (ऋग्वेदे — \"हर्यश्वः इन्द्रः\") (माधवीयधातुवृत्तौ — \"हर्य गतिकान्त्योः भ्वादिः परस्मैपदी सेट् — हर्यति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Mādhavīya Dhātuvṛtti",
    "trans": "A joyful Vedic Gaṇa 1P seṭ root meaning to yearn for, delight in, or move eagerly (`हर्यति` — haryati), famous in Ṛgvedic hymns to Indra (`हर्यश्वः` — 'Lord of the golden bay steeds').",
    "words": [
      [
        "हर्यश्वः",
        "Lord Indra ('having gleaming bay steeds' in the Ṛgveda)"
      ],
      [
        "हर्यणम्",
        "delighting in / desiring"
      ]
    ]
  },
  {
    "dhatu": "हस",
    "lat": "हसति",
    "gana": 1,
    "pada": "P",
    "quote": "\"तमुवाच हृषीकेशः प्रहसन्निव भारत।\" (श्रीमद्भगवद्गीता २.१०) (माधवीयधातुवृत्तौ — \"हस हसने भ्वादिः परस्मैपदी सेट् — हसति; प्रहसति = सस्मितं हसति, उपहसति = परिहसति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Nāṭyaśāstra · Mādhavīya Dhātuvṛtti",
    "trans": "The universal Sanskrit verb for laughing, smiling radiantly, or jesting (`हसति` — hasati, Gaṇa 1P seṭ). Opens Lord Kṛṣṇa's teaching in Bhagavad Gītā 2.10 (`प्रहसन्निव` — 'as if smiling gently amid both armies') and yields हास्यम् (the comic Rasa in Nāṭyaśāstra), उपहासः (mockery), and अट्टहासः (boisterous laughter).",
    "words": [
      [
        "हासः / हास्यम्",
        "laughter / humor / the comic Rasa in Nāṭyaśāstra"
      ],
      [
        "प्रहसनम् / परिहासः",
        "farce / comic one-act play · playful jest"
      ],
      [
        "उपहासः",
        "ridicule / mockery"
      ],
      [
        "अट्टहासः",
        "loud thunderous laughter (e.g. of Lord Śiva or heroes)"
      ]
    ]
  },
  {
    "dhatu": "ओहाक्",
    "lat": "जहाति",
    "gana": 3,
    "pada": "P",
    "quote": "\"बुद्धियुक्तो जहातीह उभे सुकृतदुष्कृते।\" (श्रीमद्भगवद्गीता २.५०) तथा च गीतायाम् २.५५ — \"प्रजहाति यदा कामान्सर्वान्पार्थ मनोगतान्।\" (पाणिनीयसूत्रे 'जहातेश्च' ६.४.११६ — जहाति, जहितः/जहीतः, जहति; क्तप्रत्यये हीनः ८.२.४५; क्त्वा हित्वा ७.४.४३)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 3P root marked with ओ (`जहाति`, 3rd pl. `जहति`, kta `हीनः`, ktvā `हित्वा`, lyap `विहाय` — 'abandons, forsakes, transcends'). Shines across Bhagavad Gītā Chapter 2: 2.22 (`विहाय` 'casting off'), 2.50 ('Endowed with Buddhi-yoga, one leaves behind [jahāti] both merit and demerit'), and 2.55 (`प्रजहाति यदा कामान्`).",
    "words": [
      [
        "हानिः",
        "loss / abandonment / harm"
      ],
      [
        "हीनः / विहीनः",
        "devoid of / inferior / abandoned (Pāṇini 8.2.45)"
      ],
      [
        "विहाय / हित्वा",
        "having cast aside / abandoning (Gītā 2.22, 2.71)"
      ],
      [
        "प्रहाणम् / हेयः",
        "complete renunciation · fit to be rejected (Yoga Sūtra 2.16: हेयं दुःखमनागतम्)"
      ]
    ]
  },
  {
    "dhatu": "ओहाङ्",
    "lat": "जिहीते",
    "gana": 3,
    "pada": "A",
    "quote": "\"जिहीते गच्छति उत्पतति वा\" (माधवीयधातुवृत्तौ — \"ओहाङ् गतौ जुहोत्यादिः आत्मनेपदी अनिट् — जिहीते, जिहाते, जिहते; क्तप्रत्यये हानः; ओहाक्-धातोस्तु परस्मैपदी जहाति 'त्यागे'\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Carefully distinguished by Pāṇini from 3P `ओहाक्` (`जहाति` 'abandons'), this Gaṇa 3A aniṭ root `जिहीते` (jihīte; kta `हानः`) means to go, move swiftly, depart, or spring aloft (`उज्जिहीते` — 'rises upward').",
    "words": [
      [
        "जिहानः",
        "moving swiftly / rising / departing (śānac participle)"
      ],
      [
        "उज्जिहीते",
        "springs upward / arises"
      ]
    ]
  },
  {
    "dhatu": "हि",
    "lat": "हिनोति",
    "gana": 5,
    "pada": "P",
    "quote": "\"प्रहिणोति दूतं राजा\" (पाणिनीयसूत्रे 'हेश्च' ७.३.५६ — लिटि जिघाय; 'उपसर्गादसमासेऽपि...' ८.४.१५ प्रहिणोति; स्वादिः परस्मैपदी अनिट् — हिनोति; हिनोति प्रेरयतीति हेतुः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Nyāya Sūtra · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 5P root (`हिनोति` — hinoti, 'impels, dispatches, sends forth, promotes'; with प्र → `प्रहिणोति` by Pāṇini 8.4.15; Liṭ `जिघाय` by 7.3.56). Yields the foundational logical & philosophical term हेतुः (cause, reason, inferential middle term in Nyāya — Bhagavad Gītā 2.47 `मा कर्मफलहेतुर्भूः`) and हेतिः (missile/flame).",
    "words": [
      [
        "हेतुः",
        "cause / motive / logical reason in Nyāya (Gītā 2.47, 13.20)"
      ],
      [
        "हेत्वाभासः",
        "logical fallacy ('semblance of a valid reason' in Nyāya)"
      ],
      [
        "प्रहितः",
        "dispatched / sent forth (as a messenger or arrow)"
      ],
      [
        "हेतिः",
        "weapon / missile / ray of fire"
      ]
    ]
  },
  {
    "dhatu": "हिसि",
    "lat": "हिनस्ति / हिंसयति",
    "gana": 7,
    "pada": "P",
    "quote": "\"अहिंसा परमो धर्मः।\" (महाभारतम् अनुशासनपर्व ११६.३८) तथा च श्रीमद्भगवद्गीतायाम् १६.२ — \"अहिंसा सत्यमक्रोधः\" (माधवीयधातुवृत्तौ — \"हिसि हिंसायां रुधादिः हिनस्ति, चुरादिः हिंसयति सेट्; न हिनस्तीति अहिंसा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Śrīmad Bhagavad Gītā · Yoga Sūtra",
    "trans": "Conjugated in Gaṇa 7P (`हिनस्ति` — hinasti) and Gaṇa 10P (`हिंसयति` — hiṁsayati, 'harms, hurts, kills'), this root defines the highest ethical pillar of Indian civilization in its negated form: अहिंसा (non-violence in thought, word, and deed — Mahābhārata `अहिंसा परमो धर्मः`, Yoga Sūtra 2.30, and Gītā 10.5, 13.7, 16.2).",
    "words": [
      [
        "अहिंसा",
        "non-violence / universal harmlessness (1st Yama, Mahābhārata, Gītā 16.2)"
      ],
      [
        "हिंसा",
        "violence / injury / harm (Gītā 18.25)"
      ],
      [
        "हिंस्रः / हिंसकः",
        "fierce / predatory / harmful"
      ],
      [
        "अहिंसकः",
        "gentle / non-violent"
      ]
    ]
  },
  {
    "dhatu": "हु",
    "lat": "जुहोति",
    "gana": 3,
    "pada": "P",
    "quote": "\"श्रोत्रादीनीन्द्रियाण्यन्ये संयमाग्निषु जुह्वति।\" (श्रीमद्भगवद्गीता ४.२६) (पाणिनीयसूत्रे 'जुहोत्यादिभ्यः श्लुः' २.४.७५ — जुहोत्यादिगणस्यादिधातुः अनिट् — जुहोति, जुहुतः, जुह्वति; लिटि जुहाव / जुहवाञ्चकार ३.१.३९)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī · Ṛgveda",
    "trans": "The eponymous lead root of Gaṇa 3 (Juhotyādi-gaṇa, Pāṇini 2.4.75: `जुहोति`, 3rd pl. `जुह्वति`, 'offers sacred oblations into the fire'). Opens the very first verse of the Ṛgveda (`अग्निमीळे पुरोहितं... होतारम्`) and Bhagavad Gītā 4.26–30 (`जुह्वति` — offering the senses into the fire of self-restraint!). Yields होमः, आहुतिः, हविः, and हुताशनः (Agni).",
    "words": [
      [
        "होमः / हवनम्",
        "sacred fire-oblation ritual"
      ],
      [
        "आहुतिः",
        "sacred offering poured into the sacrificial fire"
      ],
      [
        "होता (होतृ)",
        "chief Ṛgvedic priest invoking the Devas (Ṛgveda 1.1.1)"
      ],
      [
        "हविः / हव्यम्",
        "sacrificial oblation of ghee or grain (Gītā 4.24)"
      ],
      [
        "हुताशनः / हुतभुक्",
        "Fire / Agni ('eater of oblations')"
      ],
      [
        "जुहोत्यादिः",
        "the 3rd Pāṇinian verb class (Juhotyādi-gaṇa)"
      ]
    ]
  },
  {
    "dhatu": "हूर्छा",
    "lat": "हूर्छति",
    "gana": 1,
    "pada": "P",
    "quote": "\"हूर्छति कौटिल्ये\" (माधवीयधातुवृत्तौ — \"हूर्छा कौटिल्ये भ्वादिः परस्मैपदी सेट् — हूर्छति; क्तप्रत्यये हूर्णः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A Gaṇa 1P seṭ root paired alongside मुर्छा (`हूर्छति` — hūrchati, 'moves crookedly, deceives, falters'; kta `हूर्णः`), preserved in Pāṇini's Bhvādi-gaṇa.",
    "words": [
      [
        "हूर्छनम्",
        "crookedness / deceitful behavior"
      ],
      [
        "हूर्णः",
        "crooked / faltered"
      ]
    ]
  },
  {
    "dhatu": "हृञ्",
    "lat": "हरति / हरते",
    "gana": 1,
    "pada": "U",
    "quote": "\"इन्द्रियाणि प्रमाथीनि हरन्ति प्रसभं मनः॥\" (श्रीमद्भगवद्गीता २.६०) तथा च श्रीमद्भागवते — \"हरति पापानि इति हरिः\" (माधवीयधातुवृत्तौ — \"हृञ् हरणे भ्वादिः उभयपदी अनिट् — हरति, हरते; क्तप्रत्यये हृतः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "One of the richest prefix-combining verbs in all of Sanskrit (Gaṇa 1U aniṭ: `हरति / हरते`, 'takes away, carries, captivates, removes'). Yields the beloved Name हरिः (Lord Viṣṇu/Kṛṣṇa — 'He who takes away all sins and sorrows and steals the devotee's heart'), आहारः (food), विहारः (joyful stroll), व्यवहारः (conduct/commerce), संहारः (dissolution), उदाहरणम् (example), and प्रत्याहारः (5th limb of Yoga).",
    "words": [
      [
        "हरिः / मनोहरः",
        "Lord Hari ('Remover of sorrow & Stealer of hearts') · enchanting"
      ],
      [
        "आहारः / विहारः",
        "food / nourishment (Gītā 17.7) · joyful roaming / monastery"
      ],
      [
        "व्यवहारः",
        "everyday conduct / worldly transaction / legal practice"
      ],
      [
        "संहारः / प्रहारः",
        "cosmic dissolution / withdrawal · sharp blow or strike"
      ],
      [
        "उदाहरणम् / प्रत्याहारः",
        "example / illustration · withdrawal of the senses (5th limb of Yoga)"
      ],
      [
        "उपहारः / परिहारः",
        "gift / offering · remedy / refutation / removal of an objection"
      ]
    ]
  },
  {
    "dhatu": "हृष",
    "lat": "हृष्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"तच्च संस्मृत्य संस्मृत्य रूपमत्यद्भुतं हरेः। विस्मयो मे महान्राजन्हृष्यामि च पुनः पुनः॥\" (श्रीमद्भगवद्गीता १८.७७) (माधवीयधातुवृत्तौ — \"हृष तुष्टौ दिवादिः परस्मैपदी सेट् — हृष्यति; भ्वादौ अलीके हर्षति; क्तप्रत्यये हृष्टः / हृषितः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to thrill with joy, rejoice deeply, or have one's hairs stand on end in ecstasy (`हृष्यति` — hṛṣyati, Gaṇa 4P seṭ; kta `हृष्टः` / `हृषितः`). Closes the Bhagavad Gītā in Sañjaya's ecstatic recollection (18.76–77: 'Remembering again and again that wondrous Form of Hari, I rejoice [hṛṣyāmi] again and again!').",
    "words": [
      [
        "हर्षः / प्रहर्षः",
        "deep joy / delight / elation (Gītā 1.12, 12.15)"
      ],
      [
        "रोमहर्षः",
        "thrill / horripilation (Gītā 1.29, 11.14: हृष्टरोमा)"
      ],
      [
        "हृष्टः / प्रहृष्टः / हृषितः",
        "thrilled / overjoyed / delighted (Gītā 11.45)"
      ]
    ]
  },
  {
    "dhatu": "हेषृ",
    "lat": "हेषते",
    "gana": 1,
    "pada": "A",
    "quote": "\"हेषते वाजी रणे\" (महाभारते युद्धपर्वसु) (माधवीयधातुवृत्तौ — \"हेषृ ह्रेषृ अव्यक्ते शब्दे भ्वादिः आत्मनेपदी सेट् — हेषते, ह्रेषते; हेषा = अश्वध्वनिः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Paired with ह्रेषृ in Bhvādi (`हेषते / ह्रेषते` — heṣate / hreṣate, Gaṇa 1A seṭ), this vivid root denotes the spirited neighing or whinnying of noble war-horses (`हेषा` / `हेषितम्`).",
    "words": [
      [
        "हेषा / ह्रेषा",
        "spirited neighing of a horse"
      ],
      [
        "हेषितम्",
        "neighing / whinnying"
      ]
    ]
  },
  {
    "dhatu": "ह्नुङ्",
    "lat": "ह्नुते",
    "gana": 2,
    "pada": "A",
    "quote": "\"न अपह्नुते सत्यम्\" (पाणिनीयसूत्रे 'श्लाघह्नुङ्स्थाशपां ज्ञीप्स्यमानः' १.४.३४ — चतुर्थी; अदादिः आत्मनेपदी अनिट् — ह्नुते, ह्नुवाते, ह्नुवते; अपह्नुतिः = गोपनमलङ्कारश्च)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Alaṅkāraśāstra · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 2A root cited in Pāṇini 1.4.34 (`ह्नुते` / `अपह्नुते` — 'conceals, hides, denies', putting the person from whom something is hidden in the Dative). Yields अपह्नुतिः (concealment / the celebrated poetic figure of speech Apahnuti-alaṅkāra, where the real thing is playfully denied to affirm a metaphor!).",
    "words": [
      [
        "अपह्नुतिः",
        "concealment / denial / Apahnuti figure of speech in Alaṅkāraśāstra"
      ],
      [
        "निह्नुतः / अपह्नुतः",
        "concealed / denied / hidden"
      ]
    ]
  },
  {
    "dhatu": "ह्रस",
    "lat": "ह्रसति",
    "gana": 1,
    "pada": "P",
    "quote": "\"ऊकालोऽज्झ्रस्वदीर्घप्लुतः।\" (पाणिनीयसूत्रम् १.२.२७) (माधवीयधातुवृत्तौ — \"ह्रस शब्दे भ्वादिः परस्मैपदी सेट् — ह्रसति; ह्रस्वः = एकमात्रः स्वरः, ह्रासः = क्षयः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to become short, diminish, wane, or sound (`ह्रसति` — hrasati, Gaṇa 1P seṭ), this root yields two indispensable Sanskrit words: ह्रस्वः (short 1-mātrā vowel defined in Pāṇini 1.2.27 alongside dīrgha and pluta) and ह्रासः (decline, decrease, depreciation).",
    "words": [
      [
        "ह्रस्वः",
        "short 1-mātrā vowel (Pāṇini 1.2.27) / short in stature"
      ],
      [
        "ह्रासः",
        "decline / decrease / waning / depreciation"
      ],
      [
        "ह्रसिष्ठः",
        "shortest / smallest (superlative of ह्रस्व)"
      ]
    ]
  },
  {
    "dhatu": "ह्री",
    "lat": "जिह्रेति",
    "gana": 3,
    "pada": "P",
    "quote": "\"अहिंसा सत्यमक्रोधस्त्यागः शान्तिरपैशुनम्। दया भूतेष्वलोलुप्त्वं मार्दवं ह्रीरचापलम्॥\" (श्रीमद्भगवद्गीता १६.२) (माधवीयधातुवृत्तौ — \"ह्री लज्जायां जुहोत्यादिः परस्मैपदी अनिट् — जिह्रेति, जिह्रीतः, जिह्रियति; क्तप्रत्यये ह्रीणः / ह्रीतः ८.२.५६\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "An aniṭ Gaṇa 3P root (`जिह्रेति` — jihreti, 'feels noble modesty, conscience, or bashfulness'; kta `ह्रीणः` or `ह्रीतः` by Pāṇini 8.2.56). Celebrated in Bhagavad Gītā 16.2 listing ह्रीः (moral conscience and humble modesty that recoils from wrongdoing) among the supreme divine qualities (daivī sampat)!",
    "words": [
      [
        "ह्रीः",
        "noble modesty / moral conscience restraining one from adharma (Gītā 16.2)"
      ],
      [
        "ह्रीमान्",
        "modest / conscientious / dignified"
      ],
      [
        "ह्रीणः / ह्रीतः",
        "bashful / abashed (Pāṇini 8.2.56)"
      ]
    ]
  },
  {
    "dhatu": "ह्लादी",
    "lat": "ह्लादते",
    "gana": 1,
    "pada": "A",
    "quote": "\"प्रह्लादश्चास्मि दैत्यानाम्\" (श्रीमद्भगवद्गीता १०.३०) (माधवीयधातुवृत्तौ — \"ह्लादी अव्यक्ते शब्दे सुखे च भ्वादिः आत्मनेपदी सेट् — ह्लादते; क्तप्रत्यये ह्लन्नः / ह्लादितः; आह्लादः = परमसुखम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to feel cool, refreshing spiritual delight or resound joyfully (`ह्लादते` — hlādate, Gaṇa 1A seṭ; causative `आह्लादयति` 'gladdens deeply'). Yields आह्लादः (exquisite joy), प्रह्लादः (the immortal child-bhakta Prahlāda — hailed by Lord Kṛṣṇa in Bhagavad Gītā 10.30!), and ह्लादिनी शक्तिः (the Lord's eternal Bliss-potency in Vaiṣṇava Vedānta).",
    "words": [
      [
        "आह्लादः / प्रह्लादः",
        "exquisite refreshing joy · immortal devotee Prahlāda (Gītā 10.30)"
      ],
      [
        "ह्लादिनी (ह्लादिनी शक्तिः)",
        "the Supreme Lord's internal potency of pure spiritual Bliss (Viṣṇu Purāṇa 1.12.69)"
      ],
      [
        "आह्लादितः / प्रह्लादितः",
        "deeply gladdened / thrilled with cool bliss"
      ]
    ]
  },
  {
    "dhatu": "ह्वृ",
    "lat": "ह्वरति",
    "gana": 1,
    "pada": "P",
    "quote": "\"ह्वरति कौटिल्ये\" (माधवीयधातुवृत्तौ — \"ह्वृ कौटिल्ये भ्वादिः परस्मैपदी अनिट् — ह्वरति; लुङि अह्वार्षीत्; विह्वलः = व्याकुलः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 1P root meaning to bend, deviate, go astray, or falter (`ह्वरति` — hvarati; Vedic `अह्वरत्` — 'may we never stumble from the straight path of Ṛta'), related in classical usage to विह्वलः (overwhelmed/agitated with emotion).",
    "words": [
      [
        "ह्वरणम् / ह्वरितः",
        "deviating / bending / faltering"
      ],
      [
        "विह्वलः",
        "overwhelmed with emotion or distress (semantic kin)"
      ]
    ]
  },
  {
    "dhatu": "ह्वेञ्",
    "lat": "ह्वयति / ह्वयते",
    "gana": 1,
    "pada": "U",
    "quote": "\"आह्वयति देवान् यज्ञे\" (पाणिनीयसूत्रे 'स्पर्द्धायामाङः' १.३.३१ — स्पर्धायां आङ्पूर्वे आत्मनेपदम् आह्वयते; 'वचिस्वपियजादीनां किति' ६.१.१५ सम्प्रसारणे हूतः, आहूतः; भ्वादिः उभयपदी अनिट् — ह्वयति, ह्वयते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "The grand closing verb of the Sanskrit alphabet (Gaṇa 1U aniṭ: `ह्वयति / ह्वयते` — 'calls, invokes, summons, challenges'; switches to Ātmanepada `आह्वयते` when challenging a rival by Pāṇini 1.3.31; kta `हूतः` via samprasāraṇa 6.1.15). Gives आह्वानम् (sacred invocation/call/challenge), आह्वयः (name/appellation), and समाह्वानम् (summons).",
    "words": [
      [
        "आह्वानम् / आवाहनम्",
        "sacred invocation of a deity / call / heroic challenge"
      ],
      [
        "आहूतः / अनाहूतः",
        "invited / summoned vs uninvited"
      ],
      [
        "आह्वयः / समाह्वयः",
        "name / appellation (e.g. पार्थसमाह्वयः) · challenge to combat"
      ],
      [
        "हूतिः",
        "calling / Vedic invocation"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "सृप": "सृपॢ",
    "सेवृ": "षेवृ",
    "सेव": "षेवृ",
    "सो": "षो",
    "स्कन्द": "स्कन्दिर्",
    "ष्टभि": "स्तम्भ",
    "स्तभ": "स्तम्भ",
    "स्तुञ्": "ष्टुञ्",
    "स्तु": "ष्टुञ्",
    "स्पदि": "स्पन्दि",
    "स्पन्द": "स्पन्दि",
    "स्फाय": "स्फायी",
    "स्यन्द": "स्यन्दू",
    "स्रंसु": "स्रन्सु",
    "स्रंस": "स्रन्सु",
    "स्वद": "ष्वद",
    "स्वर": "ष्वृ",
    "स्विद": "ञिष्विदा",
    "ष्विदा": "ञिष्विदा",
    "हिंस": "हिसि",
    "हृ": "हृञ्",
    "हेष": "हेषृ",
    "ह्रेषृ": "हेषृ",
    "ह्नु": "ह्नुङ्",
    "ह्लाद": "ह्लादी",
    "ह्वे": "ह्वेञ्",
}

NO_PREFIX_STRIP = {"डुल", "टुबि"}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_24_sa_ha.py")


def strip_it(s: str) -> str:
    """Strip Pāṇinian it-markers while keeping श distinct from ष/स and normalizing षोपदेश clusters."""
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
    (bdir / "batch_24_sa_ha.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v24";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 24 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 24 (Finale): enrich satra -> hve (54 core Dhatus with Dhatuvrtti, Sastra quotes & 177 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
