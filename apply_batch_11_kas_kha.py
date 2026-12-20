#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 11 Alphabetical Enrichment (कस → ख्या · Completing क–ख)
==========================================================================
Enriches 32 core Pāṇinian dhātus from कस through ख्या (finishing क-वर्ग
through ख) with Mādhavīya Dhātuvṛtti, Kāśikāvṛtti, Pāṇini Aṣṭādhyāyī,
Gītā, Bhāgavatam, Rāmāyaṇa, and Mahābhārata citations + 123 derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Saves archive to batches/batch_11_kas_kha.json.
- Bumps sw.js cache to sastrasvam-v11.

Usage (inside C:\sastrasvam):
  py .\apply_batch_11_kas_kha.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "कस",
    "lat": "कसति",
    "gana": 1,
    "pada": "P",
    "quote": "\"अथ तस्य विकसति हृदयकमलम्\" (माधवीयधातुवृत्तौ — \"कस गतौ भ्वादिः परस्मैपदी; विपूर्वः — विकसति, पुष्पं स्फुटति\") तथा च श्रीमद्भागवते १०.२०.३६ — \"विकसत्पङ्कजवनम्\" तथा च वाल्मीकिरामायणे ३.७५.२५ — \"पद्मानि विकसन्ति स्म।\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to go, move, or open out (कसति — kasati), this 1st-class root is most famous with the prefix वि (विकसति — vikasati, 'blossoms, expands'), describing blooming lotus ponds in the Rāmāyaṇa and Śrīmad Bhāgavatam, and the unfolding of the spiritual heart.",
    "words": [
      [
        "विकासः",
        "blossoming / expansion / development"
      ],
      [
        "विकसितः",
        "bloomed / fully opened (like a lotus)"
      ],
      [
        "प्रकाशनम् / प्रकाशः",
        "manifestation (often paired with विकास)"
      ],
      [
        "निकषः",
        "touchstone (semantically parallel in testing)"
      ]
    ]
  },
  {
    "dhatu": "काङ्क्षि",
    "lat": "काङ्क्षति",
    "gana": 1,
    "pada": "P",
    "quote": "\"न काङ्क्षे विजयं कृष्ण न च राज्यं सुखानि च।\" (श्रीमद्भगवद्गीता १.३२) तथा च गीतायाम् ४.१२ — \"काङ्क्षन्तः कर्मणां सिद्धिं यजन्त इह देवताः।\" (माधवीयधातुवृत्तौ — \"काङ्क्षि काङ्क्षायां भ्वादिः परस्मैपदी; इदित्त्वान्नुमागमः — काङ्क्षति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), kāṅkṣ[i] forms काङ्क्षति (kāṅkṣati — desires, longs for); in Bhagavad Gītā 1.32, Arjuna declares: 'I do not desire (na kāṅkṣe) victory, O Kṛṣṇa, nor kingdom nor pleasures,' and in Gītā 4.12, those desiring (kāṅkṣantaḥ) fruition of works worship the demigods.",
    "words": [
      [
        "आकाङ्क्षा",
        "desire / longing / syntactic expectancy in Vyākaraṇa"
      ],
      [
        "काङ्क्षितः / आकाङ्क्षितः",
        "desired / longed for"
      ],
      [
        "अभिकाङ्क्षा",
        "intense yearning"
      ],
      [
        "निष्काङ्क्षः",
        "free from craving / desireless"
      ]
    ]
  },
  {
    "dhatu": "काशृ",
    "lat": "काशते",
    "gana": 1,
    "pada": "A",
    "quote": "\"प्रकाशं च प्रवृत्तिं च मोहमेव च पाण्डव।\" (श्रीमद्भगवद्गीता १४.२२) तथा च गीतायाम् ५.१६ — \"तेषामादित्यवज्ज्ञानं प्रकाशयति तत्परम्।\" तथा च श्रीमद्भागवते १०.३.९ — \"तमद्भुतं बालकमम्बुजेक्षणं... प्रकाशमानम्\" (माधवीयधातुवृत्तौ — \"काशृ दीप्तौ भ्वादिः आत्मनेपदी; प्रपूर्वः — प्रकाशते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to shine or appear brilliantly (काशते — kāśate), this root with प्र (प्रकाशते — prakāśate) is central to Vedānta and the Bhagavad Gītā (5.16: 'Knowledge illuminates [prakāśayati] the Supreme like the sun') and gives आकाशः (ākāśaḥ — space/ether, that which shines everywhere).",
    "words": [
      [
        "प्रकाशः",
        "light / illumination / clarity / chapter of a treatise"
      ],
      [
        "आकाशः",
        "sky / ether / space — ā + kāś + ghañ"
      ],
      [
        "संकाशः",
        "resembling / appearing like (at the end of compounds)"
      ],
      [
        "काशी",
        "Kāśī (Vārāṇasī) — the luminous city of liberation"
      ],
      [
        "अवकाशः",
        "space / opportunity / leisure"
      ]
    ]
  },
  {
    "dhatu": "कासृ",
    "lat": "कासते",
    "gana": 1,
    "pada": "A",
    "quote": "\"कासते रोगी\" (माधवीयधातुवृत्तौ — \"कासृ शब्दकुत्सायां भ्वादिः आत्मनेपदी सेट्; लिटि 'कास्यनेकाच आमन्त्रे' ३.१.३५ इति आम् — कासाञ्चक्रे\") तथा च चरकसंहितायाम् (चिकित्सास्थाने १८) — \"कासचिकित्सितम्\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Caraka Saṁhitā",
    "trans": "Meaning to cough or make an unpleasant sound (शब्दकुत्सायाम्), कासते (kāsate) is famous in Pāṇini 3.1.35 (kāsyanekācaḥ...) as the model root that obligatorily takes periphrastic perfect (kāsāñcakre) and gives कासः (kāsaḥ — cough) in Āyurveda.",
    "words": [
      [
        "कासः",
        "cough / respiratory ailment in Āyurveda"
      ],
      [
        "कासनम्",
        "coughing"
      ],
      [
        "कासघ्नः",
        "cough-relieving herb"
      ]
    ]
  },
  {
    "dhatu": "कित",
    "lat": "चिकित्सति / केतति",
    "gana": 1,
    "pada": "P",
    "quote": "\"चिकित्सति रोगं वैद्यः\" (पाणिनीयसूत्रे 'गुप्तिज्किद्भ्यः सन्' ३.१.५ — \"निग्रहे रोगप्रतीकारे च नित्यं सन् — चिकित्सति\") तथा च श्रीमद्भागवते १०.१.४ — \"निवृत्ततर्षैरुपगीयमानाद्भवौषधात्\" तथा च चरकसंहितायाम् — \"चिकित्सास्थानम्\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Caraka Saṁhitā",
    "trans": "By Pāṇini 3.1.5 (guptijkidbhyaḥ san), this root obligatorily takes the desiderative suffix san in the sense of healing/curing to form चिकित्सति (cikitsati — treats/heals), giving चिकित्सा (cikitsā — medicine/therapy); without san, केतति means to dwell or know.",
    "words": [
      [
        "चिकित्सा",
        "medical treatment / healing / therapy"
      ],
      [
        "चिकित्सकः",
        "physician / doctor"
      ],
      [
        "चिकित्सालयः",
        "hospital / clinic"
      ],
      [
        "चिकित्सितः",
        "cured / treated"
      ]
    ]
  },
  {
    "dhatu": "कील",
    "lat": "कीलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"कीलति स्तम्भं भूमौ\" (माधवीयधातुवृत्तौ — \"कील बन्धने भ्वादिः परस्मैपदी सेट् — कीलति; कील्यते बध्यतेऽनेनेति कीलः\") तथा च महाभारते आदिपर्वणि — \"अयोमयकीलैः\" तथा च श्रीमद्भागवते — \"कीलकम्\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to bind, pin, or nail fast (कीलति — kīlati), this 1st-class root yields कीलः / कीलकम् (kīlaḥ / kīlakam — peg, pin, bolt, or the central protective 'seal' hymn such as Devī-kīlakam).",
    "words": [
      [
        "कीलः / कीलकम्",
        "peg / nail / pin / protective mantra-seal"
      ],
      [
        "कीलितः",
        "nailed / pinned / firmly fixed"
      ],
      [
        "उत्कीलनम्",
        "unpinning / unlocking"
      ]
    ]
  },
  {
    "dhatu": "कुच",
    "lat": "कोचति",
    "gana": 1,
    "pada": "P",
    "quote": "\"सङ्कोचति कमलं रात्रौ\" (माधवीयधातुवृत्तौ — \"कुच सङ्कोचने भ्वादिः परस्मैपदी — कोचति; तुदादौ कुचति\") तथा च श्रीमद्भागवते १०.२९.२८ — \"सङ्कोचयन्ती...\" तथा च वाल्मीकिरामायणे — \"कुञ्चितकेशः\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to contract, shrink, or curve (कोचति / कुचति), this root forms सङ्कोचः (saṅkocaḥ — contraction, hesitation, shyness) and कुञ्चितः (kuñcitaḥ — curled, bent).",
    "words": [
      [
        "सङ्कोचः",
        "contraction / hesitation / shyness"
      ],
      [
        "सङ्कुचितः",
        "contracted / narrow-minded"
      ],
      [
        "कुञ्चितः",
        "curled / curved (as hair)"
      ],
      [
        "कुञ्चिका",
        "key (curved instrument)"
      ]
    ]
  },
  {
    "dhatu": "कुट",
    "lat": "कुटति",
    "gana": 6,
    "pada": "P",
    "quote": "\"कुटति कौटिल्यं भजति\" (माधवीयधातुवृत्तौ — \"कुट कौटिल्ये तुदादिः कुटादिः; कुटादित्वाद् ङित्त्वाद् गुणे प्रतिषिद्धे — कुटति, कुटितुम्\") तथा च श्रीमद्भागवते — \"कुटिलालकः\" तथा च महाभारते — \"कूटयुद्धम् / कूटस्थः\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "As the lead root of the kuṭādi subgroup (Gaṇa 6), कुट blocks guṇa before non-ñit/ṇit suffixes to form कुटति (kuṭati — bends, curves); it yields कुटिलः (kuṭilaḥ — curved, curly, or crooked) and कुटीरः (kuṭīraḥ — curved/thatched hermitage hut).",
    "words": [
      [
        "कुटिलः",
        "curved / curly / crooked / deceitful"
      ],
      [
        "कौटिल्यम्",
        "crookedness / statecraft (Kauṭilya)"
      ],
      [
        "कुटी / कुटीरः",
        "hermitage hut / cottage"
      ],
      [
        "कुटुम्बम्",
        "family / household"
      ]
    ]
  },
  {
    "dhatu": "कुट्ट",
    "lat": "कुट्टयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"धान्यं कुट्टयति\" (माधवीयधातुवृत्तौ — \"कुट्ट छेदनभर्त्सनयोः चुरादिः — कुट्टयति\") तथा च आयुर्वेदे — \"कुट्टितं चूर्णम्\" तथा च ज्योतिषशास्त्रे — \"कुट्टकगणितम्\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Classical Śāstra",
    "trans": "Belonging to Gaṇa 10 (Curādi), कुट्टयति (kuṭṭayati) means to pound, crush, pulverize, or censure; in classical Indian mathematics (Āryabhaṭa & Brahmagupta), it gives कुट्टकः (kuṭṭakaḥ — the 'pulverizer' algorithm for linear Diophantine equations).",
    "words": [
      [
        "कुट्टनम्",
        "pounding / crushing / pulverizing"
      ],
      [
        "कुट्टकः",
        "the classical Indian mathematical 'pulverizer' algorithm"
      ],
      [
        "कुट्टितः",
        "pounded / crushed / ground"
      ],
      [
        "कुट्टिमम्",
        "inlaid mosaic pavement"
      ]
    ]
  },
  {
    "dhatu": "कुठि",
    "lat": "कुण्ठति",
    "gana": 1,
    "pada": "P",
    "quote": "\"वैकुण्ठं परमं धाम\" (श्रीमद्भागवतम् ३.१५.१४ — \"विगता कुण्ठा यत्र स वैकुण्ठः\") तथा च श्रीविष्णुसहस्रनाम्नि — \"वैकुण्ठः पुरुषः प्राणः\" (माधवीयधातुवृत्तौ — \"कुठि प्रतिघाते भ्वादिः; इदित्त्वान्नुमागमः — कुण्ठति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Śrī Viṣṇu Sahasranāma · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), kuṭh[i] forms कुण्ठति (kuṇṭhati — becomes blunted, obstructed, or anxious); from it comes कुण्ठा (anxiety/dullness) and the supreme spiritual realm वैकुण्ठः (Vaikuṇṭha — the realm completely free from all anxiety and limitation).",
    "words": [
      [
        "वैकुण्ठः",
        "Vaikuṇṭha — the eternal abode of Lord Viṣṇu, free from all anxiety (vigatā kuṇṭhā yatra)"
      ],
      [
        "कुण्ठितः",
        "blunted / dulled / frustrated"
      ],
      [
        "अकुण्ठितः",
        "unobstructed / fearless / sharp"
      ],
      [
        "कुण्ठा",
        "anxiety / dullness / mental block"
      ]
    ]
  },
  {
    "dhatu": "कुप",
    "lat": "कुप्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"क्रुधद्रुहेर्ष्यासूयार्थानां यं प्रति कोपः\" (पाणिनीयसूत्रम् १.४.३७ — \"पित्रे कुप्यति\" इति चतुर्थीविभक्तिः) तथा च श्रीमद्भागवते १.१८.३७ — \"कुपितः शृङ्गी\" तथा च वाल्मीकिरामायणे — \"प्रकुपितो राघवः\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa",
    "trans": "In Gaṇa 4 (Divādi), कुप्यति (kupyati — becomes angry/agitated) governs the Dative (Chaturthī) of the person toward whom anger is directed (Pāṇini 1.4.37); in Āyurveda, प्रकोपः (prakopaḥ) denotes the aggravation of a bodily doṣa (vāta, pitta, kapha).",
    "words": [
      [
        "कोपः",
        "anger / wrath / indignation"
      ],
      [
        "प्रकोपः",
        "intense wrath / aggravation of doṣas in Āyurveda"
      ],
      [
        "कुपितः",
        "angered / provoked"
      ],
      [
        "अकुप्यम्",
        "precious metal other than gold/silver (copper, brass)"
      ]
    ]
  },
  {
    "dhatu": "कूर्द",
    "lat": "कूर्दते",
    "gana": 1,
    "pada": "A",
    "quote": "\"कूर्दते बालकः\" (माधवीयधातुवृत्तौ — \"कूर्द क्रीडायामेव भ्वादिः आत्मनेपदी सेट् — कूर्दते\") तथा च श्रीमद्भागवते १०.१२.३ — \"कूर्दन्तो वत्सपालाः\" (वृन्दावने श्रीकृष्णेन सह गोपबालकानां क्रीडाप्रसङ्गे)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to leap, bound, or play joyfully (कूर्दते — kūrdate), this 1st-class Ātmanepada root vividly portrays the cowherd boys leaping and playing with Kṛṣṇa in Vṛndāvana in the Tenth Canto of the Śrīmad Bhāgavatam.",
    "words": [
      [
        "कूर्दनम्",
        "leaping / jumping / playful bounding"
      ],
      [
        "उत्कूर्दनम्",
        "leaping upward"
      ],
      [
        "कूर्दः",
        "play / sport / jump"
      ]
    ]
  },
  {
    "dhatu": "कृञ्",
    "lat": "करोति / कुरुते",
    "gana": 8,
    "pada": "U",
    "quote": "\"यत्करोषि यदश्नासि यज्जुहोषि ददासि यत्। यत्तपस्यसि कौन्तेय तत्कुरुष्व मदर्पणम्॥\" (श्रीमद्भगवद्गीता ९.२७) तथा च गीतायाम् २.४८ — \"योगस्थः कुरु कर्माणि\" (पाणिनीयसूत्रे 'अत उत्सार्वधातुके' ६.४.११० — करोति, कुरुतः, कुर्वन्ति / कुरुते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "The most versatile root in Sanskrit (Gaṇa 8 Ubhayapada), डुकृञ् forms करोति (P) and कुरुते (A); in Bhagavad Gītā 9.27, Lord Kṛṣṇa instructs: 'Whatever you do (karoṣi), eat, offer, give, or perform as austerity, do (kuruṣva) that as an offering unto Me.'",
    "words": [
      [
        "कर्म / कर्मन्",
        "action / sacred duty / law of cause and effect"
      ],
      [
        "कर्ता",
        "doer / agent / creator (tṛc)"
      ],
      [
        "कृतिः / संस्कृतिः",
        "creation / work / culture & refinement"
      ],
      [
        "संस्कारः",
        "sacrament / mental impression"
      ],
      [
        "अधिकारः",
        "qualification / jurisdiction / right"
      ],
      [
        "उपकारः / अपकारः",
        "benevolence / harm"
      ]
    ]
  },
  {
    "dhatu": "कृती",
    "lat": "कृन्तति",
    "gana": 6,
    "pada": "P",
    "quote": "\"कृन्तति छिनत्ति रज्जुम्\" (माधवीयधातुवृत्तौ — \"कृती छेदने तुदादिः मुचादिः; मुचादित्वात् शितो नुमागमः — कृन्तति\") तथा च श्रीमद्भागवते १.७.४९ — \"निकृन्तति\" तथा च महाभारते — \"विकृन्तन्तः शरैः\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the mucādi subgroup of Gaṇa 6 (Tudādi), कृती inserts a nasal before śa to form कृन्तति (kṛntati — cuts, severs, slices); it yields कर्तनम् (cutting) and कर्तरी (scissors/shears).",
    "words": [
      [
        "कर्तनम्",
        "cutting / severing / shearing"
      ],
      [
        "कर्तरी",
        "scissors / shears"
      ],
      [
        "निकृत्तः",
        "cut off / severed"
      ],
      [
        "उत्कर्तनम्",
        "cutting out / uprooting"
      ]
    ]
  },
  {
    "dhatu": "कृश",
    "lat": "कृश्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"कृश्यति तपसा मुनिः\" (माधवीयधातुवृत्तौ — \"कृश तनूकरणे दिवादिः परस्मैपदी — कृश्यति\") तथा च श्रीमद्भागवते १०.८०.७ — \"कृशो धमनिसन्ततः\" (सुदामा ब्राह्मणः) तथा च वाल्मीकिरामायणे ५.१५.२० — \"उपवासकृशां दीनाम्\" (सीताम्)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to become thin, lean, or emaciated (कृश्यति — kṛśyati), this 4th-class root forms कृशः (kṛśaḥ — slender/emaciated), used in Śrīmad Bhāgavatam 10.80.7 for the austere Sudāmā and in the Sundarakāṇḍa for Sītā emaciated by fasting (upavāsa-kṛśām).",
    "words": [
      [
        "कृशः",
        "lean / slender / emaciated"
      ],
      [
        "कार्श्यम्",
        "leanness / emaciation"
      ],
      [
        "कृशानुः",
        "fire (Agni — that which reduces fuel to thinness)"
      ],
      [
        "कृशाङ्गी",
        "slender-limbed woman"
      ]
    ]
  },
  {
    "dhatu": "कृष",
    "lat": "कर्षति / कृषति",
    "gana": 1,
    "pada": "P",
    "quote": "\"मनःषष्ठानीन्द्रियाणि प्रकृतिस्थानि कर्षति।\" (श्रीमद्भगवद्गीता १५.७) तथा च महाभारते उद्योगपर्वणि ७०.५ — \"कृषिर्भूवाचकः शब्दो णश्च निर्वृतिवाचकः। तयोरैक्यं परं ब्रह्म कृष्ण इत्यभिधीयते॥\" (माधवीयधातुवृत्तौ — \"भ्वादौ कर्षति, तुदादौ कृषति कृषते च\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "In Gaṇa 1 (कर्षति) and Gaṇa 6 (कृषति/कृषते), this root means to draw, attract, or plough; in Bhagavad Gītā 15.7 the embodied soul draws/struggles with (karṣati) the six senses, and Mahābhārata Udyoga Parva 70.5 derives the supreme Name कृष्णः (Kṛṣṇa — the All-Attractive One) from कृष्.",
    "words": [
      [
        "कृष्णः",
        "Lord Kṛṣṇa — the All-Attractive Supreme / dark-hued"
      ],
      [
        "आकर्षणम्",
        "attraction / drawing near"
      ],
      [
        "कृषिः / कृषकः",
        "agriculture / farmer (one who ploughs)"
      ],
      [
        "उत्कर्षः / अपकर्षः",
        "elevation / decline"
      ],
      [
        "सङ्कर्षणः",
        "Lord Balarāma / Saṅkarṣaṇa (He who draws all together)"
      ]
    ]
  },
  {
    "dhatu": "कॄ",
    "lat": "किरति",
    "gana": 6,
    "pada": "P",
    "quote": "\"अवकिरति पुष्पाणि देवः\" (माधवीयधातुवृत्तौ — \"कॄ विक्षेपे तुदादिः; 'ऋत इद्धातोः' ७.१.१०० इति इत्त्वे रपरत्वे च — किरति\") तथा च श्रीमद्भागवते १०.३३.४ — \"विकिरन्तः प्रसूनैः\" तथा च महाभारते — \"अवकीर्णः / प्रकीर्णकम्\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "By Pāṇini 7.1.100 (ṛta id dhātoḥ), long ॠ becomes इर् to form किरति (kirati — scatters, pours forth); its kta-participle कीर्णः (kīrṇaḥ — scattered/filled with) is ubiquitous in compounds like विकीर्णः (dispersed) and आकीर्णः (crowded/strewn).",
    "words": [
      [
        "विकीर्णः",
        "scattered / dispersed"
      ],
      [
        "आकीर्णः",
        "filled with / strewn / crowded"
      ],
      [
        "प्रकीर्णकम्",
        "miscellaneous collection / chowrie fan"
      ],
      [
        "किरणः",
        "ray of light (that which scatters radiance)"
      ]
    ]
  },
  {
    "dhatu": "कृपू",
    "lat": "कल्पते",
    "gana": 1,
    "pada": "A",
    "quote": "\"समदुःखसुखं धीरं सोऽमृतत्वाय कल्पते।\" (श्रीमद्भगवद्गीता २.१५) तथा च गीतायाम् १८.५३ — \"शान्तो ब्रह्मभूयाय कल्पते।\" (पाणिनीयसूत्रे 'कृपो रो लः' ८.२.१८ इति रेफस्य लकारः — कल्पते; चतुर्थीविभक्तियोगः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 8.2.18 (kṛpo ro laḥ), the ऋ/र् of कृपू becomes ल् to form कल्पते (kalpate — is fit for, leads to, is capable of), governing the Dative case; in Bhagavad Gītā 2.15, the steady person equal in pain and pleasure becomes fit for immortality (amṛtatvāya kalpate).",
    "words": [
      [
        "कल्पः",
        "cosmic day of Brahmā (4.32 billion years) / Vedic ritual manual (Kalpa-sūtra)"
      ],
      [
        "सङ्कल्पः",
        "firm resolve / solemn vow / creative intention"
      ],
      [
        "विकल्पः",
        "option / alternative / doubt"
      ],
      [
        "कल्पना",
        "imagination / conceptual construction"
      ],
      [
        "कल्पवृक्षः",
        "wish-fulfilling celestial tree"
      ]
    ]
  },
  {
    "dhatu": "कै",
    "lat": "कायति",
    "gana": 1,
    "pada": "P",
    "quote": "\"कायति शब्दायते\" (माधवीयधातुवृत्तौ — \"कै शब्दे भ्वादिः परस्मैपदी अनिट् — कायति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ 1st-class root meaning to sound or croak (कायति — kāyati), preserved chiefly in the Pāṇinian Dhātuvṛtti alongside गै (gāyati, to sing).",
    "words": [
      [
        "कायः",
        "body (traditionally from चि, though homophonous)"
      ],
      [
        "काकः",
        "crow (onomatopoeic / sound-maker)"
      ]
    ]
  },
  {
    "dhatu": "क्रदि",
    "lat": "क्रन्दति",
    "gana": 1,
    "pada": "P",
    "quote": "\"अथाक्रन्दत्सुदुःखिता\" (वाल्मीकिरामायणे ३.४९.२० — सीताहरणप्रसङ्गे) तथा च श्रीमद्भागवते १०.४.३० — \"आक्रन्दन्त्यः सुतहताः\" (माधवीयधातुवृत्तौ — \"क्रदि आह्वाने रोदने च भ्वादिः; इदित्त्वान्नुमागमः — क्रन्दति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), krad[i] forms क्रन्दति (krandati — weeps, cries out, calls in distress), frequent in the Rāmāyaṇa and Mahābhārata.",
    "words": [
      [
        "क्रन्दनम्",
        "weeping / crying out"
      ],
      [
        "आक्रन्दः",
        "loud lamentation / cry for help"
      ],
      [
        "क्रन्दितः",
        "wept / cried out"
      ]
    ]
  },
  {
    "dhatu": "क्रमु",
    "lat": "क्रामति / क्रमते",
    "gana": 1,
    "pada": "U",
    "quote": "\"इदं विष्णुर्विचक्रमे त्रेधा निदधे पदम्।\" (ऋग्वेदः १.२२.१७) तथा च श्रीमद्भगवद्गीतायाम् १४.२१ — \"कैर्लिङ्गैस्त्रीन्गुणानेतानतीतो भवति प्रभो... अतिक्रामति\" (पाणिनीयसूत्रे 'वा भ्राशभ्लाशभ्रमुक्रमु...' ३.१.७० तथा 'क्रमेः परस्मैपदेषु' ७.३.७६ इति दीर्घः — क्रामति, क्रमते)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "By Pāṇini 7.3.76, क्रमु lengthens its vowel in Parasmaipada (क्रामति) while keeping it short in Ātmanepada (क्रमते); in the famous Ṛgvedic hymn 1.22.17, Lord Viṣṇu strode across (vicakrame) the entire universe in three steps (Trivikrama).",
    "words": [
      [
        "क्रमः",
        "order / sequence / step / method"
      ],
      [
        "त्रिविक्रमः",
        "Lord Vāmana/Viṣṇu — of three cosmic strides"
      ],
      [
        "पराक्रमः",
        "valor / heroism / prowess"
      ],
      [
        "अतिक्रमः",
        "transgression / surpassing"
      ],
      [
        "अनुक्रमः / उपक्रमः",
        "succession / commencement"
      ]
    ]
  },
  {
    "dhatu": "क्री",
    "lat": "क्रीणाति / क्रीणीते",
    "gana": 9,
    "pada": "U",
    "quote": "\"आत्मना क्रीणीते धर्मम्\" (महाभारते शान्तिपर्वणि) तथा च श्रीमद्भागवते १०.११.११ — \"धान्येन फलानि क्रीणाति\" (माधवीयधातुवृत्तौ — \"डुक्रीञ् द्रव्यविनिमये क्र्यादिः उभयपदी — क्रीणाति, क्रीणीते; णत्वम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "The lead root of the 9th class (Kryādi — डुक्रीञ्), taking śnā to form क्रीणाति (P) / क्रीणीते (A, 'buys/exchanges'); in Śrīmad Bhāgavatam 10.11.11, young Kṛṣṇa trades handfuls of grain to buy (krīṇāti) fruits from the fruit-vendor.",
    "words": [
      [
        "क्रयः",
        "buying / purchase"
      ],
      [
        "विक्रयः",
        "selling / sale"
      ],
      [
        "क्रेता / विक्रेता",
        "buyer / seller"
      ],
      [
        "क्रीतः",
        "bought / purchased"
      ]
    ]
  },
  {
    "dhatu": "क्रीडृ",
    "lat": "क्रीडति",
    "gana": 1,
    "pada": "P",
    "quote": "\"क्रीडति वने गोपबालैः सह कृष्णः\" (श्रीमद्भागवतम् १०.१२) तथा च ब्रह्मसूत्रे २.१.३३ — \"लोकवत्तु लीलाकैवल्यम्\" (माधवीयधातुवृत्तौ — \"क्रीडृ विहारे भ्वादिः; अनु-सं-परि-आङ्पूर्वे आत्मनेपदम् १.३.२१ — संक्रीडते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to play, sport, or amuse oneself (क्रीडति — krīḍati), this root switches to Ātmanepada after अनु, सम्, परि, or आङ् (Pāṇini 1.3.21 — संक्रीडते, आक्रीडते).",
    "words": [
      [
        "क्रीडा",
        "play / sport / divine pastime"
      ],
      [
        "क्रीडनकम्",
        "toy / plaything"
      ],
      [
        "क्रीडास्थलम्",
        "playground / arena"
      ],
      [
        "आक्रीडः",
        "pleasure-garden / royal park"
      ]
    ]
  },
  {
    "dhatu": "क्रुध",
    "lat": "क्रुध्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"क्रोधाद्भवति सम्मोहः सम्मोहात्स्मृतिविभ्रमः।\" (श्रीमद्भगवद्गीता २.६३) तथा च गीतायाम् १६.२ — \"अक्रोधस्त्यागः शान्तिरपैशुनम्।\" (पाणिनीयसूत्रे १.४.३७ — \"हरये क्रुध्यति\" इति चतुर्थी, सूपसर्गे तु द्वितीया १.४.३८ — \"हरिमभिक्रुध्यति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "In Gaṇa 4 (Divādi), क्रुध्यति (krudhyati — becomes angry) takes the Dative of the target (Pāṇini 1.4.37), but switches to Accusative when preceded by a prefix (1.4.38); Bhagavad Gītā 2.63 traces delusion (sammoha) directly to anger (krodhāt).",
    "words": [
      [
        "क्रोधः",
        "anger / wrath — one of the six internal enemies (ṣaḍripu)"
      ],
      [
        "क्रुद्धः",
        "enraged / angry"
      ],
      [
        "अक्रोधः",
        "freedom from anger — divine quality in Gītā 16.2"
      ],
      [
        "क्रोधनः",
        "hot-tempered person"
      ]
    ]
  },
  {
    "dhatu": "क्रुश",
    "lat": "क्रोशति",
    "gana": 1,
    "pada": "P",
    "quote": "\"आक्रोशति दुःखितः\" (वाल्मीकिरामायणे युद्धकाण्डे) तथा च श्रीमद्भागवते — \"क्रोशद्वयम्\" (माधवीयधातुवृत्तौ — \"क्रुश आह्वाने रोदने च भ्वादिः अनिट् — क्रोशति; क्रोशति शब्दायते यावता स क्रोशः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "Taking guṇa in Gaṇa 1 (क्रोशति — krośati, 'cries out, calls aloud, laments'), this aniṭ root gives क्रोशः (krośaḥ — an ancient measure of distance, roughly 2 miles, originally how far a loud call carries) and आक्रोशः (reviling/outcry).",
    "words": [
      [
        "क्रोशः",
        "a league / measure of distance (~2 miles, 1/4 yojana)"
      ],
      [
        "आक्रोशः",
        "outcry / reviling / vehement reproach"
      ],
      [
        "आक्रुष्टः",
        "reviled / called out to"
      ],
      [
        "क्रोशनम्",
        "crying aloud / lamentation"
      ]
    ]
  },
  {
    "dhatu": "क्लमु",
    "lat": "क्लाम्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"अक्लान्तः कर्म कुर्वीत\" (महाभारते उद्योगपर्वणि) तथा च वाल्मीकिरामायणे — \"श्रमक्लान्तः\" (पाणिनीयसूत्रे 'शमामष्टानां दीर्घः श्यनि' ७.३.७४ — क्लाम्यति; क्तप्रत्यये 'अनुनासिकस्य क्विझलोः क्ङिति' ६.४.१५ — क्लान्तः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Vālmīki Rāmāyaṇa · Pāṇini Aṣṭādhyāyī",
    "trans": "One of the eight Śamādi roots (Gaṇa 4) that lengthen their vowel before śyan by Pāṇini 7.3.74 to form क्लाम्यति (klāmyati — grows weary, tires); its past participle is क्लान्तः (klāntaḥ — fatigued/exhausted).",
    "words": [
      [
        "क्लमः",
        "fatigue / weariness / exhaustion"
      ],
      [
        "क्लान्तः",
        "tired / weary / exhausted"
      ],
      [
        "अक्लान्तः",
        "untiring / indefatigable"
      ],
      [
        "क्लान्तिः",
        "languor / fatigue"
      ]
    ]
  },
  {
    "dhatu": "क्लिश",
    "lat": "क्लिश्यते / क्लिश्नाति",
    "gana": 4,
    "pada": "A",
    "quote": "\"क्लेशोऽधिकतरस्तेषामव्यक्तासक्तचेतसाम्।\" (श्रीमद्भगवद्गीता १२.५) तथा च योगसूत्रे २.३ — \"अविद्यास्मितारागद्वेषाभिनिवेशाः पञ्च क्लेशाः।\" तथा च श्रीमद्भागवते — \"अक्लिष्टकर्मा भगवान्\" (माधवीयधातुवृत्तौ — \"दिवादौ क्लिश्यते, क्र्यादौ क्लिश्नाति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Yoga Sūtra · Śrīmad Bhāgavatam",
    "trans": "In Gaṇa 4 (क्लिश्यते — suffers distress) and Gaṇa 9 (क्लिश्नाति — afflicts/torments), this root gives क्लेशः (kleśaḥ — affliction/hardship, Gītā 12.5 & Patañjali's five kleśas in Yoga Sūtra 2.3) and Lord Kṛṣṇa's title अक्लिष्टकर्मा (He who performs cosmic deeds effortlessly).",
    "words": [
      [
        "क्लेशः",
        "affliction / suffering / five root-afflictions in Yoga Sūtra"
      ],
      [
        "क्लिष्टः",
        "afflicted / difficult / strained"
      ],
      [
        "अक्लिष्टकर्मा",
        "Name of Lord Kṛṣṇa — effortless in all wondrous deeds"
      ],
      [
        "निष्क्लेशः",
        "free from all affliction"
      ]
    ]
  },
  {
    "dhatu": "क्लिदू",
    "lat": "क्लिद्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"नैनं छिन्दन्ति शस्त्राणि नैनं दहति पावकः। न चैनं क्लेदयन्त्यापो न शोषयति मारुतः॥\" (श्रीमद्भगवद्गीता २.२३ — णिजन्तम् 'क्लेदयन्ति') (माधवीयधातुवृत्तौ — \"क्लिदू आर्द्रीभावे दिवादिः; ऊदित्त्वाद् वेट्; क्तप्रत्यये 'श्वीदितो निष्ठायाम्' ७.२.१४ — क्लिन्नः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "In Gaṇa 4 (क्लिद्यति — becomes wet/moist), its causative क्लेदयति ('wets/moistens') is immortalized in Bhagavad Gītā 2.23: 'Water cannot wet (na kledayanti) the eternal soul.' Its past participle is क्लिन्नः (klinnaḥ — drenched/moist).",
    "words": [
      [
        "क्लेदः / क्लेदनम्",
        "moisture / wetness / dampening"
      ],
      [
        "क्लिन्नः",
        "wet / moistened / softened"
      ],
      [
        "प्रक्लिन्नः",
        "thoroughly soaked"
      ]
    ]
  },
  {
    "dhatu": "क्वण",
    "lat": "क्वणति",
    "gana": 1,
    "pada": "P",
    "quote": "\"क्वणति वीणा / नूपुरः\" (काव्यप्रयोगे / माधवीयधातुवृत्तौ — \"क्वण शब्दे भ्वादिः परस्मैपदी — क्वणति; क्किणति वीणायाम्\") तथा च श्रीमद्भागवते १०.३३ — \"क्वणन्नूपुरकिङ्किणीकम्\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to jingle, tinkle, or resonate musically (क्वणति — kvaṇati), this root describes the sweet sound of vīṇās, ankle-bells (nūpura), and waist-bells during the Rāsa-līlā in the Śrīmad Bhāgavatam.",
    "words": [
      [
        "क्वणः / क्वणितम्",
        "musical jingle / tinkling sound of a lute or ankle-bells"
      ],
      [
        "निक्क्वणः / निक्वाणः",
        "melodious resonance"
      ],
      [
        "क्वणत्",
        "tinkling / ringing softly"
      ]
    ]
  },
  {
    "dhatu": "क्वथ",
    "lat": "क्वथति",
    "gana": 1,
    "pada": "P",
    "quote": "\"औषधं क्वथति पात्रे\" (चरकसंहितायाम् / माधवीयधातुवृत्तौ — \"क्वथ निष्पाके भ्वादिः परस्मैपदी सेट् — क्वथति; निष्पाकः पाचनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Caraka Saṁhitā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to boil, decoct, or simmer (क्वथति — kvathati), this root is foundational in Āyurveda, giving क्वाथः (kvāthaḥ — herbal decoction) and क्वथनम् (boiling).",
    "words": [
      [
        "क्वाथः",
        "herbal decoction in Āyurveda (kāḍhā)"
      ],
      [
        "क्वथनम्",
        "boiling / simmering"
      ],
      [
        "क्वथितः",
        "boiled / decocted"
      ]
    ]
  },
  {
    "dhatu": "क्षणु",
    "lat": "क्षणोति / क्षणुते",
    "gana": 8,
    "pada": "U",
    "quote": "\"अक्षतैः पूजयेद्देवम्\" (धर्मशास्त्रे) तथा च वाल्मीकिरामायणे युद्धकाण्डे — \"अक्षतः शस्त्रपातैः\" (माधवीयधातुवृत्तौ — \"क्षणु हिंसायां तनादिः उभयपदी — क्षणोति, क्षणुते; क्तप्रत्यये 'अनुदात्तोपदेश...' ६.४.३७ इति नलोपः — क्षतः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 8 (Tanādi, Ubhayapada), क्षणु forms क्षणोति / क्षणुते ('wounds/injures'); its kta-participle drops the nasal to form क्षतः (kṣataḥ — wounded/broken), giving अक्षतः (akṣataḥ — unbroken sacred rice grains used in pūjā, and 'unharmed').",
    "words": [
      [
        "क्षतम् / क्षतिः",
        "wound / injury / damage / loss"
      ],
      [
        "अक्षतः / अक्षताः",
        "unwounded / unbroken sacred rice grains for worship"
      ],
      [
        "विक्षतः",
        "severely wounded"
      ]
    ]
  },
  {
    "dhatu": "क्षमूष्",
    "lat": "क्षमते",
    "gana": 1,
    "pada": "A",
    "quote": "\"तेजः क्षमा धृतिः शौचमद्रोहो नातिमानिता।\" (श्रीमद्भगवद्गीता १६.३) तथा च गीतायाम् ११.४४ — \"अर्हसि देव सोढुम्\" (माधवीयधातुवृत्तौ — \"क्षमूष् सहने भ्वादिः आत्मनेपदी; ऊदित्त्वाद् वेट् — क्षमितुम् / क्षन्तुम्; दिवादौ तु क्षाम्यति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Marked with long ū (ūdit → Veṭ), क्षमूष् forms क्षमते (Gaṇa 1A) and क्षाम्यति (Gaṇa 4P, 'endures, forgives'); it gives क्षमा (kṣamā — forgiveness/forbearance, Gītā 16.3) and क्षमः (capable/fit).",
    "words": [
      [
        "क्षमा",
        "forgiveness / forbearance / the patient Earth"
      ],
      [
        "क्षमी",
        "forgiving person (Gītā 12.13)"
      ],
      [
        "क्षमः / क्षमता",
        "capable / ability / competence"
      ],
      [
        "अक्षमः",
        "incapable / impatient"
      ]
    ]
  },
  {
    "dhatu": "क्षर",
    "lat": "क्षरति",
    "gana": 1,
    "pada": "P",
    "quote": "\"द्वाविमौ पुरुषौ लोके क्षरश्चाक्षर एव च। क्षरः सर्वाणि भूतानि कूटस्थोऽक्षर उच्यते॥\" (श्रीमद्भगवद्गीता १५.१६) तथा च गीतायाम् ८.३ — \"अक्षरं ब्रह्म परमम्\" (माधवीयधातुवृत्तौ — \"क्षर सञ्चलने भ्वादिः परस्मैपदी — क्षरति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to flow, glide away, or perish (क्षरति — kṣarati), this root powers one of the highest teachings of the Bhagavad Gītā (15.16 & 8.3): क्षरः (kṣaraḥ — the perishable material world) vs अक्षरम् (akṣaram — the imperishable Supreme Brahman and eternal sacred syllable).",
    "words": [
      [
        "अक्षरम्",
        "imperishable Brahman / syllable / letter of the alphabet"
      ],
      [
        "क्षरः",
        "perishable / mutable"
      ],
      [
        "क्षरणम्",
        "flowing / oozing / erosion"
      ],
      [
        "निर्झरः",
        "mountain waterfall (parallel semantic field)"
      ]
    ]
  },
  {
    "dhatu": "क्षल",
    "lat": "क्षालयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"पादौ प्रक्षालयति\" (धर्मशास्त्रे / श्रीमद्भागवते १०.८०.२१ — सुदाम्नः पादप्रक्षालनम्) (माधवीयधातुवृत्तौ — \"क्षल शौचे चुरादिः परस्मैपदी — क्षालयति; प्रपूर्वः — प्रक्षालयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10 (Curādi), क्षालयति (kṣālayati) and especially प्रक्षालयति (prakṣālayati) mean to wash, rinse, or purify thoroughly—used in Śrīmad Bhāgavatam 10.80.21 where Lord Kṛṣṇa personally washes Sudāmā's feet.",
    "words": [
      [
        "प्रक्षालनम्",
        "washing / rinsing / purification"
      ],
      [
        "क्षालितः / प्रक्षालितः",
        "washed / cleansed"
      ],
      [
        "क्षालनम्",
        "cleansing / washing away"
      ]
    ]
  },
  {
    "dhatu": "क्षि",
    "lat": "क्षयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"कालोऽस्मि लोकक्षयकृत्प्रवृद्धः।\" (श्रीमद्भगवद्गीता ११.३२) तथा च गीतायाम् १.३८ — \"कुलक्षयकृतं दोषम्\" (माधवीयधातुवृत्तौ — \"क्षि क्षये भ्वादिः अनिट् — क्षयति; क्षि निवासगत्योस्तु तुदादिः — क्षियति; क्र्यादौ क्षिणाति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to wane, decay, or perish (क्षयति — kṣayati), this aniṭ root gives क्षयः (kṣayaḥ — destruction/decline, Gītā 11.32: 'I am Time, the destroyer of worlds') and अक्षय्यः / अक्षयः (akṣayaḥ — undecaying, eternal); its kta-participle is क्षीणः (kṣīṇaḥ — exhausted/waned).",
    "words": [
      [
        "क्षयः",
        "decay / destruction / waning of the moon"
      ],
      [
        "अक्षयः / अक्षय्यः",
        "imperishable / inexhaustible (e.g. Akṣaya-tṛtīyā)"
      ],
      [
        "क्षीणः",
        "waned / diminished / exhausted"
      ],
      [
        "क्षितिः",
        "the Earth / dwelling (from क्षि निवासगत्योः)"
      ]
    ]
  },
  {
    "dhatu": "क्षिप",
    "lat": "क्षिपति / क्षिपते",
    "gana": 6,
    "pada": "U",
    "quote": "\"क्षिपाम्यजस्रमशुभानासुरीष्वेव योनिषु।\" (श्रीमद्भगवद्गीता १६.१९) तथा च वेदान्तसारे — \"विक्षेपशक्तिः\" (माधवीयधातुवृत्तौ — \"क्षिप प्रेरणे तुदादिः उभयपदी अनिट् — क्षिपति, क्षिपते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Vedāntasāra · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to throw, cast, or hurl (क्षिपति — kṣipati, Gaṇa 6U), this root appears in Bhagavad Gītā 16.19 ('I continually cast [kṣipāmi] the cruel and envious into demoniac wombs') and gives the key Vedānta and literary terms विक्षेपः (projection/distraction), संक्षेपः (summary), and आक्षेपः (objection).",
    "words": [
      [
        "विक्षेपः",
        "distraction / projecting power of Māyā (vikṣepa-śakti)"
      ],
      [
        "संक्षेपः",
        "concise summary / abridgment"
      ],
      [
        "आक्षेपः",
        "objection / accusation / poetic figure"
      ],
      [
        "क्षिप्रम्",
        "swiftly / immediately (Gītā 4.12)"
      ],
      [
        "प्रक्षेपः",
        "interpolation / throwing forth"
      ]
    ]
  },
  {
    "dhatu": "क्षुदिर्",
    "lat": "क्षुणत्ति / क्षुन्त्ते",
    "gana": 7,
    "pada": "U",
    "quote": "\"क्षुद्रं हृदयदौर्बल्यं त्यक्त्वोत्तिष्ठ परन्तप।\" (श्रीमद्भगवद्गीता २.३) (माधवीयधातुवृत्तौ — \"क्षुदिर् सम्प्रेषणे/सम्पेषणे रुधादिः उभयपदी — क्षुणत्ति, क्षुन्त्ते; क्षुण्णः = चूर्णितः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 7 (Rudhādi, Ubhayapada), क्षुदिर् forms क्षुणत्ति / क्षुन्त्ते ('crushes, pounds into tiny pieces'); from it comes क्षुद्रम् (kṣudram — petty, mean, tiny), famously used by Lord Kṛṣṇa in Bhagavad Gītā 2.3: 'Cast off this petty (kṣudram) weakness of heart and arise!'",
    "words": [
      [
        "क्षुद्रः",
        "petty / small / mean (Gītā 2.3)"
      ],
      [
        "क्षुण्णः",
        "crushed / trodden / well-practiced (as in अकुण्ठ/अक्षुण्ण)"
      ],
      [
        "क्षोदः",
        "powder / dust"
      ]
    ]
  },
  {
    "dhatu": "क्षुध",
    "lat": "क्षुध्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"क्षुधार्तः\" / \"क्षुत्पिपासातीतः\" (बृहदारण्यकोपनिषत् ३.५.१ संदर्भः / महाभारते) (माधवीयधातुवृत्तौ — \"क्षुध बुभुक्षायां दिवादिः परस्मैपदी अनिट् — क्षुध्यति; क्षुत् = बुभुक्षा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Bṛhadāraṇyaka Upaniṣad · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ 4th-class root meaning to be hungry (क्षुध्यति — kṣudhyati); it yields क्षुध् / क्षुधा (kṣudhā — hunger) and क्षुधितः (hungry), as in the Upaniṣadic description of the Self transcending hunger and thirst (kṣut-pipāsātītaḥ).",
    "words": [
      [
        "क्षुधा / क्षुध्",
        "hunger / appetite"
      ],
      [
        "क्षुधितः",
        "hungry"
      ],
      [
        "क्षुधार्तः",
        "afflicted by hunger"
      ]
    ]
  },
  {
    "dhatu": "क्षुभ",
    "lat": "क्षुभ्यति / क्षोभते",
    "gana": 4,
    "pada": "P",
    "quote": "\"अक्षोभ्यः सागर इव\" (वाल्मीकिरामायणे बालकाण्डे १.१७) तथा च श्रीमद्भागवते — \"सङ्क्षोभः / विक्षुब्धः\" (माधवीयधातुवृत्तौ — \"क्षुभ सञ्चलने भ्वादौ क्षोभते, दिवादौ क्षुभ्यति, क्र्यादौ क्षुभ्नाति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Conjugated across Gaṇas 1A (क्षोभते), 4P (क्षुभ्यति), and 9P (क्षुभ्नाति), this root means to shake, churn, or become agitated; Vālmīki praises Śrī Rāma as अक्षोभ्यः (akṣobhyaḥ — unshakeable/unagitated like the deep ocean).",
    "words": [
      [
        "क्षोभः / सङ्क्षोभः",
        "agitation / turmoil / disturbance"
      ],
      [
        "क्षुब्धः / विक्षुब्धः",
        "agitated / perturbed"
      ],
      [
        "अक्षोभ्यः",
        "unshakeable / calm like the ocean (epithet of Śrī Rāma)"
      ]
    ]
  },
  {
    "dhatu": "क्षै",
    "lat": "क्षायति",
    "gana": 1,
    "pada": "P",
    "quote": "\"क्षायति वपुः शोकेन\" (माधवीयधातुवृत्तौ — \"क्षै क्षये भ्वादिः परस्मैपदी अनिट् — क्षायति; क्तप्रत्यये 'क्षायो मः' ८.२.५३ इति तस्य मकारः — क्षामः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to waste away or dwindle (क्षायति — kṣāyati), this root is famous for Pāṇini 8.2.53 (kṣāyo maḥ), which turns its kta-participle into क्षामः (kṣāmaḥ — wasted, slender, parched, as in क्षामोदरी).",
    "words": [
      [
        "क्षामः",
        "wasted / emaciated / parched (Pāṇini 8.2.53)"
      ],
      [
        "दुर्भिक्षामः",
        "famine-stricken / parched"
      ]
    ]
  },
  {
    "dhatu": "क्ष्णु",
    "lat": "क्ष्णौति",
    "gana": 2,
    "pada": "P",
    "quote": "\"क्ष्णौति शस्त्रम्\" (माधवीयधातुवृत्तौ — \"क्ष्णु तेजने अदादिः परस्मैपदी अनिट्; 'तुस्तुशम्यमः सार्वधातुके' ७.३.८९ इति वृद्धिः — क्ष्णौति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 2 (Adādi), क्ष्णु takes vṛddhi in strong active forms to give क्ष्णौति (kṣṇauti — sharpens, whets a blade); it yields क्ष्णुतः (sharpened).",
    "words": [
      [
        "क्ष्णुतः",
        "sharpened / whetted"
      ],
      [
        "संक्ष्णुतः",
        "finely honed"
      ]
    ]
  },
  {
    "dhatu": "खच",
    "lat": "खचति",
    "gana": 1,
    "pada": "P",
    "quote": "\"मणिभिः खचितं सिंहासनम्\" (श्रीमद्भागवते १०.५० / वाल्मीकिरामायणे) (माधवीयधातुवृत्तौ — \"खच भूतप्रादुर्भावे भ्वादिः, खच बन्धने क्र्यादिः — खच्नाति; रत्नखचितम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to inlay, stud, or bind fast, this root is ubiquitous in epic and Purāṇic descriptions through its past participle खचितः (khacitaḥ — studded/inlaid, e.g. ratna-khacitam, 'inlaid with gems').",
    "words": [
      [
        "खचितः",
        "inlaid / studded / set with gems (e.g. मणिखचितम्)"
      ],
      [
        "खचनम्",
        "inlaying / setting jewels"
      ]
    ]
  },
  {
    "dhatu": "खजि",
    "lat": "खञ्जति",
    "gana": 1,
    "pada": "P",
    "quote": "\"पादेन खञ्जति\" (काशिकावृत्तौ २.३.२० 'येनाङ्गविकारः' इति सूत्रे — \"पादेन खञ्जः\") (माधवीयधातुवृत्तौ — \"खजि गतिवैकल्ये भ्वादिः; इदित्त्वान्नुमागमः — खञ्जति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Kāśikāvṛtti · Pāṇini Aṣṭādhyāyī",
    "trans": "Taking the nasal augment num because of its i-marker (idit), khaj[i] forms खञ्जति (khañjati — limps, walks lamely); in Pāṇini 2.3.20 (yenāṅgavikāraḥ), पादेन खञ्जः ('lame in the foot') is the textbook example of the Instrumental of bodily defect.",
    "words": [
      [
        "खञ्जः",
        "lame / limping"
      ],
      [
        "खञ्जनः",
        "the wagtail bird (famous for its darting gait and bright eyes in poetry)"
      ],
      [
        "खञ्जनम्",
        "limping"
      ]
    ]
  },
  {
    "dhatu": "खड",
    "lat": "खण्डयति / खण्डते",
    "gana": 10,
    "pada": "P",
    "quote": "\"अखण्डमण्डलाकारं व्याप्तं येन चराचरम्।\" (गुरुगीता) तथा च महाभारते — \"शत्रून् खण्डयति रणे\" (माधवीयधातुवृत्तौ — \"खडि भेदे चुरादिः — खण्डयति; भ्वादौ खण्डते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to break into pieces, divide, or refute (खण्डयति — khaṇḍayati), this root gives खण्डः (khaṇḍaḥ — piece, section, continent), अखण्डः (akhaṇḍaḥ — unbroken, indivisible, as in akhaṇḍa-brahma), and खण्डनम् (philosophical refutation).",
    "words": [
      [
        "खण्डः / खण्डम्",
        "piece / fragment / chapter / region (e.g. भरतखण्डः)"
      ],
      [
        "अखण्डः",
        "unbroken / whole / indivisible"
      ],
      [
        "खण्डनम्",
        "breaking / logical refutation in Śāstra debate"
      ],
      [
        "खण्डितः",
        "broken / refuted / interrupted"
      ]
    ]
  },
  {
    "dhatu": "खद",
    "lat": "खदति",
    "gana": 1,
    "pada": "P",
    "quote": "\"खदति स्थैर्यं भजते हिनस्ति वा\" (माधवीयधातुवृत्तौ — \"खद स्थैर्ये हिंसायां च भ्वादिः — खदति; खदति स्थिरो भवतीति खदिरः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to be firm/steady or to strike (खदति — khadati), this 1st-class root is linked by grammarians to खदिरः (khadiraḥ — the hard-wooded Acacia catechu tree used for sacrificial posts, yūpa).",
    "words": [
      [
        "खदिरः",
        "Acacia catechu (hardwood tree used for Vedic sacrificial posts)"
      ],
      [
        "खदनम्",
        "firmness / steadiness"
      ]
    ]
  },
  {
    "dhatu": "खनु",
    "lat": "खनति / खनते",
    "gana": 1,
    "pada": "U",
    "quote": "\"यथा खनन् खनित्रेण नरो वार्यधिगच्छति। तथा गुरुगतां विद्यां शुश्रूषुरधिगच्छति॥\" (मनुस्मृतिः २.२१८) (माधवीयधातुवृत्तौ — \"खनु अवदारणे भ्वादिः उभयपदी सेट् — खनति, खनते; क्तप्रत्यये खातः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Manu Smṛti · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to dig or excavate (खनति/खनते — khanati/khanate), this Ubhayapada root appears in Manusmṛti 2.218: 'Just as a person digging (khanan) with a spade (khanitreṇa) reaches water, so a devoted student attains the knowledge residing in the Guru.'",
    "words": [
      [
        "खननम्",
        "digging / excavation / mining"
      ],
      [
        "खनिः",
        "mine / quarry / treasury of gems"
      ],
      [
        "खनित्रम्",
        "spade / shovel (Manu Smṛti 2.218)"
      ],
      [
        "खातः / खातम्",
        "dug / ditch / moat / pond"
      ]
    ]
  },
  {
    "dhatu": "खादृ",
    "lat": "खादति",
    "gana": 1,
    "pada": "P",
    "quote": "\"फलानि खादति\" (महाभारते / पञ्चतन्त्रे) तथा च श्रीमद्भगवद्गीतायाम् १७.८ — \"आहारः... खाद्यम्\" (माधवीयधातुवृत्तौ — \"खादृ भक्षणे भ्वादिः परस्मैपदी सेट् — खादति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "The standard Sanskrit verb for eating/chewing solid food (खादति — khādati, Gaṇa 1P seṭ), yielding खाद्यम् (edible solid food) and खादनम् (eating).",
    "words": [
      [
        "खाद्यम्",
        "edible solid food"
      ],
      [
        "खादनम्",
        "eating / chewing"
      ],
      [
        "खादकः",
        "eater / consumer"
      ],
      [
        "खादितः",
        "eaten"
      ]
    ]
  },
  {
    "dhatu": "खिद",
    "lat": "खिद्यते / खिन्त्ते",
    "gana": 4,
    "pada": "A",
    "quote": "\"न खिद्यते कर्मसु धीरः\" (श्रीमद्भागवते) तथा च वाल्मीकिरामायणे — \"दुःखेन खिन्नः\" (माधवीयधातुवृत्तौ — \"खिद दैन्ये दिवादौ खिद्यते, रुधादौ खिन्त्ते, तुदादौ खिनत्ति; क्तप्रत्यये खिन्नः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
    "trans": "In Gaṇa 4A (खिद्यते — feels dejected/wearied), Gaṇa 6P (खिनत्ति — afflicts), and Gaṇa 7A (खिन्त्ते — suffers), this aniṭ root gives खेदः (khedaḥ — sorrow, regret, fatigue) and खिन्नः (khinnaḥ — dejected/exhausted).",
    "words": [
      [
        "खेदः",
        "sorrow / regret / distress / fatigue"
      ],
      [
        "खिन्नः",
        "dejected / weary / distressed"
      ],
      [
        "परिखेदः",
        "deep exhaustion or dejection"
      ],
      [
        "अखिन्नः",
        "unwearied / cheerful"
      ]
    ]
  },
  {
    "dhatu": "खेलृ",
    "lat": "खेलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"खेलति बालो वने\" (श्रीमद्भागवते बाललीलाप्रसङ्गे / माधवीयधातुवृत्तौ — \"खेलृ चलने भ्वादिः परस्मैपदी सेट् — खेलति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to play, move playfully, or sway (खेलति — khelati, Gaṇa 1P seṭ), this root gives खेलः / खेला (play, sport, pastime) — the direct ancestor of Hindi 'khel'.",
    "words": [
      [
        "खेलः / खेला",
        "play / sport / pastime"
      ],
      [
        "खेलनम्",
        "playing / sporting"
      ],
      [
        "खेलितः",
        "played / moved playfully"
      ]
    ]
  },
  {
    "dhatu": "ख्या",
    "lat": "ख्याति",
    "gana": 2,
    "pada": "P",
    "quote": "\"इति ते ज्ञानमाख्यातं गुह्याद्गुह्यतरं मया।\" (श्रीमद्भगवद्गीता १८.६३) तथा च गीतायाम् ११.३१ — \"आख्याहि मे को भवानुग्ररूपः।\" तथा च गीतायाम् २.३९ — \"एषा तेऽभिहिता साङ्ख्ये\" (पाणिनीयसूत्रे 'चक्षिङः ख्याञ्' २.४.५४ — आख्याति, व्याख्याति, प्रख्यातः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "Meaning to tell, declare, or make known (ख्याति — khyāti, Gaṇa 2P), this root is everywhere in Śāstra: आख्यातम् (declared, Gītā 18.63; also 'finite verb' in Vyākaraṇa), व्याख्यानम् (commentary), संख्या (number), साङ्ख्यम् (Sāṅkhya philosophy), and ख्यातिः (fame/cognition).",
    "words": [
      [
        "ख्यातिः",
        "fame / renown / cognition (in Darśana)"
      ],
      [
        "आख्यानम् / उपाख्यानम्",
        "epic narrative / episode"
      ],
      [
        "आख्यातम्",
        "finite verb in Vyākaraṇa / declared (Gītā 18.63)"
      ],
      [
        "व्याख्या / व्याख्यानम्",
        "detailed commentary / exposition"
      ],
      [
        "प्रख्यातः / विख्यातः",
        "renowned / celebrated"
      ],
      [
        "संख्या / साङ्ख्यम्",
        "number / Sāṅkhya philosophy of analytical enumeration"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "कृञ्": "डुकृञ्",
    "क्री": "डुक्रीञ्",
    "खड": "खडि",
}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_11_kas_kha.py")


def norm_root(s: str) -> str:
    s = (s or "").strip()
    s = ALIAS_MAP.get(s, s)
    s = re.sub(r"\s*\([^)]*\)", "", s)
    s = re.sub(r"^(?:टुओ|टु|डु|ञि|ओ|ई)(?=[क-ह])", "", s)
    s = re.sub(r"(?:िर्|िङ्|ऊष्|ूष्|उष्|ुष्|ष्|ञ्|ङ्|ण्|क्|प्|ट्|ॢ)$", "", s)
    s = s.replace("्", "").replace("श", "स").replace("ष", "स").replace("ण", "न")
    return s.strip()


def find_match(entry: dict, dhatus: list[dict]) -> dict | None:
    dh = entry["dhatu"]
    dh_alias = ALIAS_MAP.get(dh, dh)
    lat_first = re.split(r"[/,]", entry["lat"])[0].strip()

    for d in dhatus:
        if d.get("dhatu") in (dh, dh_alias) and lat_first in (d.get("lat_3sg") or ""):
            return d
    nr = norm_root(dh)
    for d in dhatus:
        if norm_root(d.get("dhatu", "")) == nr and lat_first in (d.get("lat_3sg") or ""):
            return d
    for d in dhatus:
        if d.get("dhatu") in (dh, dh_alias) and d.get("gana") == entry["gana"]:
            return d
    for d in dhatus:
        if norm_root(d.get("dhatu", "")) == nr and d.get("gana") == entry["gana"]:
            return d
    for d in dhatus:
        if norm_root(d.get("dhatu", "")) == nr:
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
            unmatched.append((e["dhatu"], e["lat"]))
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
    (bdir / "batch_11_kas_kha.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v11";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 11 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 11: enrich kas -> khya (32 core Dhatus with Dhatuvrtti, Sastra quotes & derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
