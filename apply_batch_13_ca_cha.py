#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 13 Alphabetical Enrichment (च → छो · Completing च–छ)
========================================================================
Enriches 41 core Pāṇinian dhātus covering the च–छ section (चक → छो)
with Mādhavīya Dhātuvṛtti, Pāṇini Aṣṭādhyāyī, Bhagavad Gītā, Śrīmad Bhāgavatam,
Vālmīki Rāmāyaṇa, Mahābhārata, Upaniṣads, Ṛgveda, Mīmāṁsā Sūtra, Caraka Saṁhitā,
and Manu Smṛti citations plus 142 intricate derived words.

- Non-destructive merge into data/dhatus.json (zero duplicates).
- Homonym-safe & vowel-length-safe matching (keeps चिती 1P != चिति 10P,
  च्युङ् 1A != च्युतिर् 1P, छद != छदि).
- Archives batch to batches/batch_13_ca_cha.json.
- Bumps sw.js cache to sastrasvam-v13.

Usage (inside C:\sastrasvam):
  py .\apply_batch_13_ca_cha.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "dhatu": "चक",
    "lat": "चकते",
    "gana": 1,
    "pada": "A",
    "quote": "\"चकते तृप्यति शत्रुं प्रतिहन्ति वा\" (माधवीयधातुवृत्तौ — \"चक तृप्तौ प्रतिघाते च भ्वादिः आत्मनेपदी सेट् — चकते; चकितः = भीतः विस्मितो वा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to be satisfied, resist, or tremble/be startled (चकते — cakate, Gaṇa 1A seṭ), this root yields चकितः (startled, astonished, thrilled with wonder) and चकोरः (the legendary moon-gazing partridge of Sanskrit kāvya).",
    "words": [
      [
        "चकितः",
        "startled / astonished / wide-eyed with wonder"
      ],
      [
        "चकोरः",
        "the moon-drinking partridge celebrated in Sanskrit poetry"
      ],
      [
        "चकनम्",
        "satisfaction / resistance"
      ]
    ]
  },
  {
    "dhatu": "चकासृ",
    "lat": "चकास्ति",
    "gana": 2,
    "pada": "P",
    "quote": "\"चकास्ति चन्द्रः शरदि व्योम्नि\" (माधवीयधातुवृत्तौ — \"चकासृ दीप्तौ अदादिः परस्मैपदी सेट्; जक्षित्यादिः — चकास्ति, चकास्तः, चकासति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Pāṇini Aṣṭādhyāyī",
    "trans": "Belonging to the jakṣityādi subgroup of Gaṇa 2 (Adādi), चकासृ takes the reduplicated-style 3rd pl. ending -अति (चकास्ति, चकासति — 'shines brilliantly, radiates splendor'), favored in classical Mahākāvya and Vedānta commentary.",
    "words": [
      [
        "चकासत्",
        "shining brightly / radiant (present participle)"
      ],
      [
        "चकासनम्",
        "brilliant shining / splendor"
      ],
      [
        "विचकासितः",
        "resplendent / brightly illuminated"
      ]
    ]
  },
  {
    "dhatu": "चक्षिङ्",
    "lat": "चष्टे",
    "gana": 2,
    "pada": "A",
    "quote": "\"दिव्यं ददामि ते चक्षुः पश्य मे योगमैश्वरम्।\" (श्रीमद्भगवद्गीता ११.८) तथा च गीतायाम् १५.१० — \"पश्यन्ति ज्ञानचक्षुषः।\" (पाणिनीयसूत्रे 'चक्षिङः ख्याञ्' २.४.५४ — आर्धधातुके ख्याञादेशः; लटि चष्टे, चक्षाते, चक्षते; आचष्टे = कथयति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Pāṇini Aṣṭādhyāyī",
    "trans": "A flagship Gaṇa 2 Ātmanepada root (चष्टे — caṣṭe, 'speaks clearly, tells, perceives'; replaced by ख्याञ् in ārdhadhātuka by Pāṇini 2.4.54). In Bhagavad Gītā 11.8, Lord Kṛṣṇa grants Arjuna divine sight (divyaṁ cakṣuḥ), and Gītā 15.10 praises those who perceive with eyes of wisdom (jñāna-cakṣuṣaḥ).",
    "words": [
      [
        "चक्षुः / चक्षुस्",
        "eye / sight / spiritual vision (Gītā 11.8)"
      ],
      [
        "ज्ञानचक्षुः",
        "eye of transcendental knowledge (Gītā 15.10)"
      ],
      [
        "विचक्षणः",
        "discerning / wise / keen-sighted scholar"
      ],
      [
        "आचक्षाणः",
        "narrating / explaining clearly (with आङ्)"
      ],
      [
        "चक्षुष्मान्",
        "endowed with clear vision"
      ]
    ]
  },
  {
    "dhatu": "चट",
    "lat": "चटति / चाटयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"चटति भिनत्ति\" (माधवीयधातुवृत्तौ — \"चट भेदे चुरादिः — चाटयति; भ्वादौ वर्षावरणयोः — चटति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to split, pierce, or break open (चटति 1P / चाटयति 10P), this root is associated in classical lexicons with चटकः / चटका (sparrow), चटुलः (tremulous, charmingly quick), and चाटुः (flattering/sweet speech).",
    "words": [
      [
        "चटुलः",
        "tremulous / nimble / charmingly unsteady (e.g. glances)"
      ],
      [
        "चटकः / चटका",
        "sparrow"
      ],
      [
        "चाटुः / चाटूक्तिः",
        "sweet or flattering speech"
      ]
    ]
  },
  {
    "dhatu": "चडि",
    "lat": "चण्डते / चण्डयति",
    "gana": 1,
    "pada": "A",
    "quote": "\"चण्डते कुप्यति\" (माधवीयधातुवृत्तौ — \"चडि कोपे भ्वादिः आत्मनेपदी; इदित्त्वान्नुमागमः — चण्डते; चुरादौ चण्डयति\") तथा च महाभारते देवीमाहात्म्ये च — \"प्रचण्डः / चण्डिका\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), caḍ[i] forms चण्डते (1A) and चण्डयति (10P — 'is fierce, wrathful, blazing'); it yields चण्डः (fierce/intense), प्रचण्डः (mighty/terrible), and चण्डिका (Goddess Caṇḍikā, fierce vanquisher of asuras).",
    "words": [
      [
        "चण्डः",
        "fierce / fiery / intense / wrathful"
      ],
      [
        "प्रचण्डः",
        "mighty / vehement / blazing (e.g. प्रचण्डसूर्यः)"
      ],
      [
        "चण्डी / चण्डिका",
        "Goddess Durgā in Her fierce demon-slaying form"
      ],
      [
        "मार्तण्डः / चण्डांशुः",
        "the fierce-rayed Sun"
      ]
    ]
  },
  {
    "dhatu": "चण",
    "lat": "चणति",
    "gana": 1,
    "pada": "P",
    "quote": "\"चणति ददाति गच्छति वा\" (माधवीयधातुवृत्तौ — \"चण दाने गतौ च भ्वादिः परस्मैपदी सेट् — चणति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A 1st-class root meaning to give or go (चणति — caṇati), preserved in the Dhātuvṛtti and linked in lexicons to चणकः (chickpea / gram — also the father of Cāṇakya).",
    "words": [
      [
        "चणकः",
        "chickpea / Bengal gram (also Sage Caṇaka, father of Cāṇakya)"
      ],
      [
        "चणनम्",
        "giving / moving"
      ]
    ]
  },
  {
    "dhatu": "चते",
    "lat": "चतति / चतते",
    "gana": 1,
    "pada": "U",
    "quote": "\"चतति चतते वा याचते\" (माधवीयधातुवृत्तौ — \"चते याचने भ्वादिः उभयपदी सेट्; एदित्त्वाद् सिचि वृद्धिप्रतिषेधः — चतति, चतते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An edit (ए-marked) 1st-class Ubhayapada root meaning to ask, request, or beg (चतति / चतते — catati / catate); its ए it-marker blocks vṛddhi in the Luṅ aorist. Uṇādi commentators link चतुरः (clever, resourceful) to this root.",
    "words": [
      [
        "चतुरः",
        "clever / skillful / quick-witted"
      ],
      [
        "चातुर्यम्",
        "skill / cleverness / tact"
      ],
      [
        "चतनम्",
        "requesting / asking"
      ]
    ]
  },
  {
    "dhatu": "चदि",
    "lat": "चन्दति",
    "gana": 1,
    "pada": "P",
    "quote": "\"आह्लादयति दीप्यते च इति चन्द्रः\" (उणादिसूत्रे / माधवीयधातुवृत्तौ — \"चदि आह्लादने दीप्तौ च भ्वादिः; इदित्त्वान्नुमागमः — चन्दति\") तथा च श्रीमद्भगवद्गीतायाम् १०.२१ — \"नक्षत्राणामहं शशी\" / १५.१२ — \"यच्चन्द्रमसि यच्चाग्नौ\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), cad[i] forms चन्दति (candati — gladdens, delights, shines serenely); from it derive the beloved Sanskrit words चन्द्रः (the Moon — that which delights and shines), चन्द्रमाः, चन्द्रिका (moonlight), and चन्दनम् (cooling sandalwood).",
    "words": [
      [
        "चन्द्रः / चन्द्रमाः",
        "the Moon ('gladdening and luminous')"
      ],
      [
        "चन्द्रिका",
        "moonlight / title of classic commentaries"
      ],
      [
        "चन्दनम्",
        "fragrant cooling sandalwood paste"
      ],
      [
        "चन्द्रशेखरः",
        "Lord Śiva — bearing the crescent moon on His crest"
      ]
    ]
  },
  {
    "dhatu": "चप",
    "lat": "चपति / चपयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"चपति सान्त्वयति\" (माधवीयधातुवृत्तौ — \"चप सान्त्वने भ्वादिः — चपति; चुरादौ कल्कने — चपयति; चपलः = चलस्वभावः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to soothe/console (1P चपति) or grind/knead (10P चपयति), this root is linked in traditional grammar to चपलः (capalaḥ — quick, restless, flickering) and चपला (lightning / Lakṣmī as ever-moving fortune).",
    "words": [
      [
        "चपलः",
        "restless / swift / unsteady / nimble"
      ],
      [
        "चपला",
        "lightning / fickle fortune"
      ],
      [
        "चापल्यम्",
        "restlessness / rashness / agility"
      ]
    ]
  },
  {
    "dhatu": "चमु",
    "lat": "चमति / आचामति",
    "gana": 1,
    "pada": "P",
    "quote": "\"त्रिरप आचामेत्\" (मनुस्मृतिः २.६० — नित्यमाचमनविधिः) (पाणिनीयसूत्रे 'ष्ठिवुक्लमुचमां शिति' ७.३.७५ आङि चम इति वार्त्तिकेन दीर्घः — आचामति, अन्यत्र चमति)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Manu Smṛti · Pāṇini Aṣṭādhyāyī",
    "trans": "Meaning to sip or partake (चमति — camati), this 1st-class root lengthens its vowel specifically after the prefix आङ् (Pāṇini 7.3.75 vārttika → आचामति, 'sips water ritually'), giving आचमनम् (ācamanam — ritual purification by sipping water thrice before prayer, Manu Smṛti 2.60) and चमसः (Vedic Soma cup).",
    "words": [
      [
        "आचमनम्",
        "ritual sipping of water for purification before Vedic rites"
      ],
      [
        "आचमनी",
        "small ritual copper/silver spoon for ācamana"
      ],
      [
        "चमसः",
        "Vedic Soma drinking vessel / ladle"
      ],
      [
        "आचान्तः",
        "one who has performed ācamana"
      ]
    ]
  },
  {
    "dhatu": "चर",
    "lat": "चरति",
    "gana": 1,
    "pada": "P",
    "quote": "\"सत्यं वद। धर्मं चर।\" (तैत्तिरीयोपनिषत् १.११.१) तथा च श्रीमद्भगवद्गीतायाम् २.७१ — \"विहाय कामान्यः सर्वान्पुमांश्चरति निःस्पृहः।\" (माधवीयधातुवृत्तौ — \"चर गतौ भक्षणे च भ्वादिः परस्मैपदी सेट् — चरति; आचरति = अनुतिष्ठति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Taittirīya Upaniṣad · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "One of the ethical pillars of Sanskrit scripture (चरति — carati, 'walks, moves, conducts oneself, practices'): Taittirīya Upaniṣad 1.11.1 commands 'Speak truth; walk in Dharma (dharmaṁ cara),' and Bhagavad Gītā 2.71 praises the sage who moves (carati) free from longing. With आङ् (आचरति) it gives आचारः (conduct) and आचार्यः (preceptor who embodies Dharma).",
    "words": [
      [
        "आचारः / सदाचारः",
        "right conduct / ethical practice / tradition"
      ],
      [
        "आचार्यः",
        "spiritual preceptor ('one who establishes and lives right conduct')"
      ],
      [
        "चरितम् / चरित्रम्",
        "character / sacred biography (e.g. Rāmacaritam)"
      ],
      [
        "ब्रह्मचर्यम्",
        "student life of Vedic study and self-restraint"
      ],
      [
        "चराचरम्",
        "the entire universe of moving and unmoving beings"
      ],
      [
        "विचारः",
        "discriminating inquiry / reflection (vi + car)"
      ]
    ]
  },
  {
    "dhatu": "चर्च",
    "lat": "चर्चति / चर्चयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"शास्त्रं चर्चति विद्वान्\" (माधवीयधातुवृत्तौ — \"चर्च अध्ययने चुरादिः — चर्चयति; भ्वादौ परिभाषणभर्त्सनयोः — चर्चति\") तथा च श्रीमद्भागवते — \"चन्दनचर्चितः\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to discuss thoroughly, study word-by-word, or anoint/smear (चर्चति 1P / चर्चयति 10P), this root yields चर्चा (scholarly discussion / Vedic Pada-pāṭha repetition) and चर्चितः (discussed widely, or anointed as in candana-carcitaḥ — anointed with sandalwood paste).",
    "words": [
      [
        "चर्चा",
        "discussion / deliberation / repetition in Vedic recitation"
      ],
      [
        "चर्चितः",
        "discussed / renowned / anointed (e.g. चन्दनचर्चितः)"
      ],
      [
        "विचर्चा",
        "detailed investigation / reflection"
      ]
    ]
  },
  {
    "dhatu": "चर्व",
    "lat": "चर्वति / चर्वयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"चर्वितचर्वणम्\" (प्रसिद्धो न्यायः) (माधवीयधातुवृत्तौ — \"चर्व अदने भ्वादिः परस्मैपदी — चर्वति; चुरादौ चर्वयति; चर्वणम् = भक्षणम् / रसास्वादनम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Alaṅkāraśāstra",
    "trans": "Meaning to chew, masticate, or savor deeply (चर्वति 1P / चर्वयति 10P), this root is famous both for the idiom चर्वितचर्वणम् ('chewing the already chewed' — pointless repetition) and in Sanskrit aesthetics (Alaṅkāraśāstra) as रसचर्वणा (savoring aesthetic/devotional rasa).",
    "words": [
      [
        "चर्वणम् / रसचर्वणा",
        "chewing / savoring aesthetic or devotional rasa"
      ],
      [
        "चर्वितचर्वणम्",
        "pointless repetition ('chewing the chewed')"
      ],
      [
        "चर्व्यम्",
        "chewable solid food"
      ]
    ]
  },
  {
    "dhatu": "चल",
    "lat": "चलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"चञ्चलं हि मनः कृष्ण प्रमाथि बलवद्दृढम्।\" (श्रीमद्भगवद्गीता ६.३४) तथा च गीतायाम् ६.२२ — \"यस्मिन्स्थितो न दुःखेन गुरुणापि विचाल्यते।\" (माधवीयधातुवृत्तौ — \"चल कम्पने भ्वादिः परस्मैपदी सेट् — चलति; तुदादौ चलति विलसने\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to move, stir, tremble, or swerve (चलति — calati, Gaṇa 1P seṭ), this root drives Bhagavad Gītā 6.34 ('Restless [cañcalam] indeed is the mind, O Kṛṣṇa') and Gītā 6.22 ('Established in which, one is not shaken [na vicālyate] even by heavy sorrow'), while अचलः means an immovable mountain.",
    "words": [
      [
        "चलनम्",
        "movement / motion / walking"
      ],
      [
        "अचलः / निश्चलः",
        "immovable / mountain / rock-steady mind"
      ],
      [
        "चञ्चलः",
        "restless / flickering / unsteady (Gītā 6.34)"
      ],
      [
        "विचलितः",
        "shaken / deviated / perturbed"
      ],
      [
        "चलाचलम्",
        "fleeting / ever-changing world"
      ]
    ]
  },
  {
    "dhatu": "चष",
    "lat": "चषति / चषते",
    "gana": 1,
    "pada": "U",
    "quote": "\"चषति चषते वा भक्षयति\" (माधवीयधातुवृत्तौ — \"चष भक्षणे भ्वादिः उभयपदी सेट् — चषति, चषते; चष्यते पीयतेऽनेनेति चषकः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "A 1st-class Ubhayapada root meaning to eat, taste, or drink (चषति / चषते — caṣati / caṣate), yielding चषकः (goblet, drinking cup, or chalice) common in classical Sanskrit poetry.",
    "words": [
      [
        "चषकः / चषकम्",
        "goblet / drinking cup / chalice"
      ],
      [
        "चषणम्",
        "tasting / consuming"
      ]
    ]
  },
  {
    "dhatu": "चह",
    "lat": "चहति / चहयति",
    "gana": 1,
    "pada": "P",
    "quote": "\"चहति परिकल्कने\" (माधवीयधातुवृत्तौ — \"चह परिकल्कने भ्वादिः — चहति; चुरादौ चहयति; परिकल्कनं शाठ्यं दर्पो वा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to be deceitful, wicked, or proud (परिकल्कनम् — चहति 1P / चहयति 10P), preserved mainly in the Pāṇinian Dhātupāṭha and Mādhavīya Dhātuvṛtti.",
    "words": [
      [
        "चहनम्",
        "deceit / cunning"
      ],
      [
        "चहितः",
        "deceived / tricked"
      ]
    ]
  },
  {
    "dhatu": "चिञ्",
    "lat": "चिनोति / चिनुते",
    "gana": 5,
    "pada": "U",
    "quote": "\"निश्चयं शृणु मे तत्र त्यागे भरतसत्तम।\" (श्रीमद्भगवद्गीता १८.४) तथा च तैत्तिरीयसंहितायाम् — \"अग्निं चिनोति\" (माधवीयधातुवृत्तौ — \"चिञ् चयने स्वादिः उभयपदी अनिट् — चिनोति, चिनुते; निश्चयः = दृढनिर्णयः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Taittirīya Saṁhitā · Mādhavīya Dhātuvṛtti",
    "trans": "A core Gaṇa 5 Ubhayapada aniṭ root (चिनोति / चिनुते — 'gathers, piles up, selects, ascertains'), originally famous for building the Vedic fire-altar (agni-cayana). Prefixed with निस्, सम्, परि, उप, and अप it creates essential vocabulary: निश्चयः (certainty, Gītā 18.4), सञ्चयः (accumulation), परिचयः (familiarity), उपचयः (growth), and अपचयः (decline).",
    "words": [
      [
        "निश्चयः",
        "firm conviction / certainty / decision (Gītā 18.4)"
      ],
      [
        "सञ्चयः",
        "accumulation / collection / store"
      ],
      [
        "परिचयः",
        "acquaintance / familiarity / introduction"
      ],
      [
        "चयः / चयनम्",
        "gathering / selection / piling the Vedic fire-altar"
      ],
      [
        "उपचयः / अपचयः",
        "increase / growth vs decrease / decline"
      ],
      [
        "कायः",
        "physical body ('accumulation of elements' — चिनोति → कायः via Pāṇini 3.3.41)"
      ]
    ]
  },
  {
    "dhatu": "चिट",
    "lat": "चेटति",
    "gana": 1,
    "pada": "P",
    "quote": "\"चेटति परप्रेष्ये\" (माधवीयधातुवृत्तौ — \"चिट परप्रेष्ये भ्वादिः परस्मैपदी सेट् — चेटति; प्रेष्यते इति चेटः, चेटी\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to send out on errands or serve as an attendant (चेटति — ceṭati, Gaṇa 1P seṭ), this root yields चेटः / चेटकः (male attendant/servant) and चेटी / चेटिका (maidservant), common stock characters in classical Sanskrit drama.",
    "words": [
      [
        "चेटः / चेटकः",
        "attendant / servant / messenger"
      ],
      [
        "चेटी / चेटिका",
        "female attendant / maid in Sanskrit drama"
      ],
      [
        "चेटनम्",
        "sending on an errand"
      ]
    ]
  },
  {
    "dhatu": "चिती",
    "lat": "चेतति",
    "gana": 1,
    "pada": "P",
    "quote": "\"इन्द्रियाणां मनश्चास्मि भूतानामस्मि चेतना।\" (श्रीमद्भगवद्गीता १०.२२) तथा च वेदान्तशास्त्रे — \"सच्चिदानन्दः\" (माधवीयधातुवृत्तौ — \"चिती सञ्ज्ञाने भ्वादिः परस्मैपदी सेट् — चेतति; चेततीति चित्, चेतना, चित्तम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "One of the supreme philosophical roots of Vedānta (चेतति — cetati, 'perceives, is conscious, knows'): it yields चित् (pure Consciousness in Sat-Cit-Ānanda), चित्तम् (the deep mind-stuff / heart), and चेतना (living consciousness — Bhagavad Gītā 10.22: 'Of living beings, I am consciousness [cetanā]').",
    "words": [
      [
        "चित् / चितिः",
        "pure Consciousness / awareness (Sat-Cit-Ānanda)"
      ],
      [
        "चित्तम्",
        "mind-field / heart / seat of impressions (Yoga Sūtra 1.2)"
      ],
      [
        "चेतना",
        "living consciousness / sentience (Gītā 10.22)"
      ],
      [
        "सचेतः / अचेतनः",
        "conscious / sentient vs insentient / inert"
      ],
      [
        "प्रचेताः",
        "Lord Varuṇa / wise one ('of exalted awareness')"
      ]
    ]
  },
  {
    "dhatu": "चिति",
    "lat": "चिन्तयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"अनन्याश्चिन्तयन्तो मां ये जनाः पर्युपासते। तेषां नित्याभियुक्तानां योगक्षेमं वहाम्यहम्॥\" (श्रीमद्भगवद्गीता ९.२२) (माधवीयधातुवृत्तौ — \"चिति स्मृत्यां चुरादिः; इदित्त्वान्नुमागमः — चिन्तयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), cit[i] in Gaṇa 10 forms चिन्तयति (cintayati — thinks deeply, meditates upon, reflects). In Bhagavad Gītā 9.22, Lord Kṛṣṇa vows: 'To those who meditate (cintayantaḥ) on Me with undivided devotion, I personally carry what they lack and preserve what they have.'",
    "words": [
      [
        "चिन्तनम्",
        "deep reflection / contemplation / meditation"
      ],
      [
        "चिन्ता",
        "anxious thought / worry / care"
      ],
      [
        "अचिन्त्यः",
        "inconceivable / beyond material thought (Gītā 2.25, 8.9)"
      ],
      [
        "निश्चिन्तः",
        "free from worry / serene"
      ],
      [
        "चिन्तामणिः",
        "wish-fulfilling philosopher's gem"
      ]
    ]
  },
  {
    "dhatu": "चित्र",
    "lat": "चित्रयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"चित्रयति भित्तिं चित्रकारः\" (माधवीयधातुवृत्तौ — \"चित्र चित्रीकरणे कदाचिद्दर्शने च चुरादिः कथादिः — चित्रयति\") तथा च वाल्मीकिरामायणे — \"चित्रकूटः\" तथा च श्रीमद्भागवते — \"विचित्रवीर्यः / चित्रकेतुः\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the kathādi subgroup of Gaṇa 10 (चित्रयति — citrayati, 'paints, adorns with colors, beholds as marvelous'), this root yields चित्रम् (painting / picture / wondrous thing) and विचित्रः (variegated, marvelous, extraordinary).",
    "words": [
      [
        "चित्रम्",
        "painting / picture / marvel / variegated color"
      ],
      [
        "विचित्रः",
        "wonderful / variegated / astonishing"
      ],
      [
        "चित्रकारः",
        "painter / artist"
      ],
      [
        "चित्रकूटः",
        "sacred Citrakūṭa mountain where Śrī Rāma resided"
      ]
    ]
  },
  {
    "dhatu": "चीव",
    "lat": "चीवति / चीवते",
    "gana": 1,
    "pada": "U",
    "quote": "\"चीवति चीवते वा गृह्णाति संवृणोति\" (माधवीयधातुवृत्तौ — \"चीव आदानसंवरणयोः भ्वादिः उभयपदी सेट् — चीवति, चीवते; चीवरम् = संन्यासिनां वस्त्रम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to take up, cover, or wrap oneself (चीवति / चीवते — cīvati / cīvate, Gaṇa 1U seṭ), this root gives चीवरम् (cīvaram — the simple patched garment/robe worn by ascetics and monks).",
    "words": [
      [
        "चीवरम्",
        "ascetic's robe / patched monastic garment"
      ],
      [
        "चीवनम्",
        "taking up / covering"
      ]
    ]
  },
  {
    "dhatu": "चुद",
    "lat": "चोदयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"तत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि। धियो यो नः प्रचोदयात्॥\" (ऋग्वेदः ३.६२.१० — गायत्रीमन्त्रः) तथा च मीमांसासूत्रे १.१.२ — \"चोदनालक्षणोऽर्थो धर्मः।\" (माधवीयधातुवृत्तौ — \"चुद प्रेरणे चुरादिः — चोदयति, प्रचोदयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Ṛgveda (Gāyatrī) · Mīmāṁsā Sūtra · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to impel, inspire, direct, or command (चोदयति — codayati, Gaṇa 10P), this root crowns the sacred Gāyatrī Mantra (Ṛgveda 3.62.10: 'May He inspire/illuminate [pracodayāt] our intellects!') and defines Dharma in Jaimini's Mīmāṁsā Sūtra 1.1.2 (codanā-lakṣaṇo'rtho dharmaḥ — 'Dharma is that good enjoined by Vedic injunction [codanā]').",
    "words": [
      [
        "चोदना",
        "Vedic injunction / scriptural command (Mīmāṁsā Sūtra 1.1.2)"
      ],
      [
        "प्रचोदनम्",
        "inspiration / urging forward / stimulation"
      ],
      [
        "चोदितः / प्रचोदितः",
        "impelled / inspired / directed"
      ],
      [
        "परिचोदना",
        "instigation / urging"
      ]
    ]
  },
  {
    "dhatu": "चुबि",
    "lat": "चुम्बति",
    "gana": 1,
    "pada": "P",
    "quote": "\"मूर्ध्नि चुम्बति बालकम्\" (श्रीमद्भागवते दशमस्कन्धे वात्सल्यलीलासु) (माधवीयधातुवृत्तौ — \"चुबि वक्त्रसंयोगे भ्वादिः; इदित्त्वान्नुमागमः — चुम्बति; चुरादौ चुम्बयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), cub[i] forms चुम्बति (cumbati — kisses, touches gently); beyond affection (चुम्बनम्), it gives the scientific term चुम्बकः (magnet — literally 'that which kisses/draws iron').",
    "words": [
      [
        "चुम्बनम्",
        "kiss / gentle touch"
      ],
      [
        "चुम्बकः",
        "magnet / lodestone ('that which attracts/kisses iron')"
      ],
      [
        "चुम्बितः / परिचुम्बितः",
        "kissed / gently touched (e.g. sky-kissing peak: गगनचुम्बी)"
      ]
    ]
  },
  {
    "dhatu": "चुर",
    "lat": "चोरयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"चोरयति द्रव्यम्\" (माधवीयधातुवृत्तौ — \"चुर स्तेये चुरादिगणस्यादिधातुः; 'सत्यापपाश...' ३.१.२५ इति स्वार्थे णिच् — चोरयति\") तथा च भक्तिपरम्परायाम् — \"नवनीतचोरः / चित्तचोरः\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "The eponymous lead root of the 10th class (Curādi-gaṇa), taking obligatory svārthe ṇic (Pāṇini 3.1.25) to form चोरयति (corayati — steals); in Kṛṣṇa-bhakti poetry, it yields the endearing titles नवनीतचोरः (Butter-Thief) and चित्तचोरः (Stealer of Hearts).",
    "words": [
      [
        "चोरः / चौरः",
        "thief / stealer (e.g. नवनीतचोरः, चित्तचोरः)"
      ],
      [
        "चौर्यम्",
        "theft / stealing"
      ],
      [
        "चुरादिः",
        "the 10th Pāṇinian verb class (Curādi-gaṇa)"
      ],
      [
        "चोरितः",
        "stolen"
      ]
    ]
  },
  {
    "dhatu": "चुल्ल",
    "lat": "चुल्लति",
    "gana": 1,
    "pada": "P",
    "quote": "\"चुल्लति भावकरणे\" (माधवीयधातुवृत्तौ — \"चुल्ल भावकरणे भ्वादिः परस्मैपदी सेट् — चुल्लति\") तथा च मनुस्मृतौ ३.६८ — \"पञ्च सूना गृहस्थस्य चुल्ली पेषण्युपस्करः\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Manu Smṛti · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to sport, dally, or gesture playfully (चुल्लति — cullati, Gaṇa 1P seṭ), preserved in Dhātuvṛtti; the homophonous word चुल्ली (cullī — domestic hearth/fireplace, Manu Smṛti 3.68) is the direct ancestor of Hindi 'cūlhā'.",
    "words": [
      [
        "चुल्ली",
        "hearth / cooking stove (Manu Smṛti 3.68)"
      ],
      [
        "चुल्लनम्",
        "playful gesturing / sporting"
      ]
    ]
  },
  {
    "dhatu": "चूर्ण",
    "lat": "चूर्णयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"चूर्णयति शत्रून् गदया\" (महाभारते युद्धप्रसङ्गेषु) तथा च आयुर्वेदे — \"त्रिफलाचूर्णम्\" (माधवीयधातुवृत्तौ — \"चूर्ण सङ्कोचने/प्रेरणे चुरादिः — चूर्णयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Āyurveda · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10 (चूर्णयति — cūrṇayati, 'crushes to powder, shatters, pulverizes'), this root is ubiquitous both in epic mace-duels (shattering enemy chariots) and in Āyurvedic pharmacology (चूर्णम् — medicinal herbal powder such as Triphalā-cūrṇam).",
    "words": [
      [
        "चूर्णम्",
        "fine powder / medicinal herbal powder in Āyurveda"
      ],
      [
        "चूर्णितः / विचूर्णितः",
        "pulverized / shattered to dust"
      ],
      [
        "चूर्णनम्",
        "crushing / grinding into powder"
      ]
    ]
  },
  {
    "dhatu": "चूष",
    "lat": "चूषति",
    "gana": 1,
    "pada": "P",
    "quote": "\"भक्ष्यभोज्यलेह्यचोष्याणि\" (आयुर्वेदे श्रीमद्भागवते च चतुर्विधान्नप्रसङ्गे) (माधवीयधातुवृत्तौ — \"चूष पाने भ्वादिः परस्मैपदी सेट् — चूषति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to suck, sip, or draw in liquid (चूषति — cūṣati, Gaṇa 1P seṭ), this root defines one of the four traditional categories of food in Bhagavad Gītā 15.14 commentary and Śrīmad Bhāgavatam: चोष्यम् (coṣyam — foods enjoyed by sucking, such as sugarcane or mangoes).",
    "words": [
      [
        "चोष्यम्",
        "food to be sucked (one of the 4 food types: bhakṣya, bhojya, lehya, coṣya)"
      ],
      [
        "चूषणम्",
        "sucking / absorbing"
      ],
      [
        "चूषितः",
        "sucked / absorbed"
      ]
    ]
  },
  {
    "dhatu": "चृती",
    "lat": "चृतति",
    "gana": 6,
    "pada": "P",
    "quote": "\"चृतति ग्रथ्नाति हिनस्ति वा\" (माधवीयधातुवृत्तौ — \"चृती हिंसाग्रन्थनयोः तुदादिः परस्मैपदी सेट् — चृतति; लृटि चर्तिष्यति / चत्स्यति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 6 (Tudādi, चृतति — cṛtati, 'fastens, ties together, or injures'), this root is noted in Pāṇinian grammar for its optional iṭ before s-initial suffixes (Pāṇini 7.2.57 `सेऽसिचि कृतचृतच्छद...` → चर्तिष्यति / चत्स्यति).",
    "words": [
      [
        "चर्तनम्",
        "tying together / fastening"
      ],
      [
        "चृत्तः",
        "fastened / pierced"
      ]
    ]
  },
  {
    "dhatu": "चेलृ",
    "lat": "चेलति",
    "gana": 1,
    "pada": "P",
    "quote": "\"चेलति कम्पते गच्छति वा\" (माधवीयधातुवृत्तौ — \"चेलृ चलने भ्वादिः परस्मैपदी सेट् — चेलति; चेलम् = वस्त्रम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to move, wave, or flutter (चेलति — celati, Gaṇa 1P seṭ), this root is linked by lexicons to चेलम् (celam — fluttering garment/cloth, as in पीतचेलः 'wearing yellow silk' or कुचेलः 'clad in tattered rags', the famed name of Sudāmā).",
    "words": [
      [
        "चेलम्",
        "garment / cloth / silk robe"
      ],
      [
        "कुचेलः",
        "clad in ragged garments (epithet of Kṛṣṇa's friend Sudāmā)"
      ],
      [
        "चेलनम्",
        "moving / fluttering"
      ]
    ]
  },
  {
    "dhatu": "चेष्ट",
    "lat": "चेष्टते",
    "gana": 1,
    "pada": "A",
    "quote": "\"सदृशं चेष्टते स्वस्याः प्रकृतेर्ज्ञानवानपि।\" (श्रीमद्भगवद्गीता ३.३३) तथा च गीतायाम् १७.१२ — \"विचेष्टितम्\" (माधवीयधातुवृत्तौ — \"चेष्ट चेष्टायां भ्वादिः आत्मनेपदी सेट् — चेष्टते\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to act, strive, exert oneself, or move (चेष्टते — ceṣṭate, Gaṇa 1A seṭ), this root delivers a sharp psychological insight in Bhagavad Gītā 3.33: 'Even a person of knowledge acts (ceṣṭate) in accordance with his own inner nature (prakṛti).'",
    "words": [
      [
        "चेष्टा",
        "effort / endeavor / bodily gesture / activity"
      ],
      [
        "चेष्टितम् / विचेष्टितम्",
        "deed / behavior / doings"
      ],
      [
        "प्रचेष्टा",
        "earnest striving / active attempt"
      ],
      [
        "निश्चेष्टः",
        "motionless / powerless / still"
      ]
    ]
  },
  {
    "dhatu": "च्युङ्",
    "lat": "च्यवते",
    "gana": 1,
    "pada": "A",
    "quote": "\"सेनयोरुभयोर्मध्ये रथं स्थापय मेऽच्युत।\" (श्रीमद्भगवद्गीता १.२१) तथा च गीतायाम् ९.२४ — \"न तु मामभिजानन्ति तत्त्वेनातश्च्यवन्ति ते।\" (माधवीयधातुवृत्तौ — \"च्युङ् गतौ भ्वादिः आत्मनेपदी अनिट् — च्यवते; न च्यवते इति अच्युतः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ 1st-class Ātmanepada root meaning to fall, slip, deviate, or perish (च्यवते — cyavate). It gives Lord Viṣṇu/Kṛṣṇa's immortal Name अच्युतः (Acyuta — the Infallible One who never slips from His glory or forsakes His devotee, Gītā 1.21) and Gītā 9.24 ('Not knowing Me in truth, they fall [cyavanti]').",
    "words": [
      [
        "अच्युतः",
        "the Infallible Supreme Lord Viṣṇu / Kṛṣṇa (Gītā 1.21, 18.73)"
      ],
      [
        "च्युतिः",
        "falling / slipping / moral or spiritual lapse"
      ],
      [
        "च्युतः / पदच्युतः",
        "fallen / deviated / removed from office"
      ],
      [
        "च्यवनः",
        "Vedic Sage Cyavana (rejuvenated by the Aśvins — Cyavanaprāśa)"
      ]
    ]
  },
  {
    "dhatu": "च्युतिर्",
    "lat": "च्योतति",
    "gana": 1,
    "pada": "P",
    "quote": "\"च्योतति मधु वृक्षात्\" (माधवीयधातुवृत्तौ — \"च्युतिर् आसेचने भ्वादिः परस्मैपदी सेट्; इरित्वाद् लुङि अङ् वा — अच्युतत् / अच्योतीत्\") तथा च आयुर्वेदे — \"आश्च्योतनम्\"",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Āyurveda",
    "trans": "Taking guṇa to form च्योतति (cyotati — drips, trickles, oozes), this इर्-marked root allows optional aṅ in Luṅ (अच्युतत् / अच्योतीत्) and gives the Āyurvedic clinical therapy आश्च्योतनम् (āścyotanam — instilling herbal eye-drops).",
    "words": [
      [
        "च्योतनम्",
        "dripping / trickling / oozing"
      ],
      [
        "आश्च्योतनम्",
        "instilling medicinal eye-drops in Āyurveda (Śālākya-tantra)"
      ]
    ]
  },
  {
    "dhatu": "छद",
    "lat": "छादयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"नाहं प्रकाशः सर्वस्य योगमायासमावृतः\" (श्रीमद्भगवद्गीता ७.२५ संदर्भः — \"आच्छादयति\") तथा च श्रीमद्भागवते — \"आच्छादितः\" (माधवीयधातुवृत्तौ — \"छद अपवारणे/संवरणे चुरादिः — छादयति, आच्छादयति; क्तप्रत्यये छन्नः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to cover, veil, conceal, or shelter (छादयति / आच्छादयति — chādayati / ācchādayati), this root yields आच्छादनम् (covering/clothing), छत्रम् (umbrella/royal parasol), छद्म (disguise/deception), and छन्नः (covered/concealed).",
    "words": [
      [
        "आच्छादनम्",
        "covering / garment / veiling"
      ],
      [
        "छत्रम्",
        "umbrella / royal parasol (symbol of protection & sovereignty)"
      ],
      [
        "छद्म / छद्मन्",
        "disguise / pretext / deception (e.g. छद्मवेशः)"
      ],
      [
        "छन्नः / प्रच्छन्नः",
        "covered / hidden / incognito"
      ],
      [
        "छदः / परिच्छदः",
        "leaf / wing / retinue or attire"
      ]
    ]
  },
  {
    "dhatu": "छदि",
    "lat": "छन्दयति / छन्दति",
    "gana": 10,
    "pada": "P",
    "quote": "\"छन्दोभिः स्तुवन्ति देवान्\" (वेदे / निरुक्तम् ७.१२ — \"छन्दांसि छादनात्\") (माधवीयधातुवृत्तौ — \"छदि संवरणे चुरादिः युजादिः; इदित्त्वान्नुमागमः — छन्दयति, पक्षे छन्दति; प्रीणयति वा\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Nirukta · Mādhavīya Dhātuvṛtti",
    "trans": "Taking the nasal augment num because of its i-marker (idit), chad[i] forms छन्दयति (chandayati — covers, protects, pleases, invites); it gives छन्दः / छन्दस् (Vedic hymn/meter — 'that which protects/covers the reciter', Nirukta 7.12) and स्वच्छन्दः (acting by one's own free will).",
    "words": [
      [
        "छन्दः / छन्दस्",
        "Vedic meter / prosody (one of the 6 Vedāṅgas) / the Vedas"
      ],
      [
        "स्वच्छन्दः",
        "self-willed / spontaneous / independent"
      ],
      [
        "छन्दःशास्त्रम्",
        "Pingala's science of Sanskrit poetic meters"
      ]
    ]
  },
  {
    "dhatu": "छर्द",
    "lat": "छर्दयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"छर्दयति वमति\" (चरकसंहितायां चिकित्सास्थाने २० — \"छर्दिचिकित्सितम्\") (माधवीयधातुवृत्तौ — \"छर्द वमने चुरादिः परस्मैपदी सेट् — छर्दयति\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Caraka Saṁhitā · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to Gaṇa 10 (छर्दयति — chardayati, 'vomits, ejects, emits'), this root is a standard medical term in Caraka and Suśruta Saṁhitā, yielding छर्दिः (vomiting/nausea) and छर्दनम् (emetic therapy).",
    "words": [
      [
        "छर्दिः",
        "vomiting / nausea (Āyurvedic pathology)"
      ],
      [
        "छर्दनम्",
        "vomiting / emesis"
      ],
      [
        "छर्दितः",
        "vomited / ejected"
      ]
    ]
  },
  {
    "dhatu": "छल",
    "lat": "छलयति",
    "gana": 10,
    "pada": "P",
    "quote": "\"द्यूतं छलयतामस्मि\" (श्रीमद्भगवद्गीता १०.३६) (माधवीयधातुवृत्तौ — \"छल व्याजे चुरादिः कथादिः — छलयति; छलं कपटम्\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti",
    "trans": "Belonging to the kathādi subgroup of Gaṇa 10 (छलयति — chalayati, 'deceives, tricks, outwits'), this root appears in Bhagavad Gītā 10.36 ('I am the gambling of the clever/deceivers [chalayatām]') and in Jayadeva's Daśāvatāra Stotra ('छलयसि विक्रमणे बलिमद्भुतवामन').",
    "words": [
      [
        "छलम्",
        "trick / deceit / quibbling fallacy in Nyāya debate"
      ],
      [
        "निश्छलः",
        "guileless / pure-hearted / sincere"
      ],
      [
        "छलनम् / छलना",
        "deception / outwitting"
      ],
      [
        "छलितः",
        "deceived / outwitted"
      ]
    ]
  },
  {
    "dhatu": "छिदिर्",
    "lat": "छिनत्ति / छिन्त्ते",
    "gana": 7,
    "pada": "U",
    "quote": "\"नैनं छिन्दन्ति शस्त्राणि नैनं दहति पावकः।\" (श्रीमद्भगवद्गीता २.२३) तथा च गीतायाम् ४.४२ — \"छित्त्वैनं संशयं योगमातिष्ठोत्तिष्ठ भारत।\" तथा च मुण्डकोपनिषदि २.२.८ — \"छिद्यन्ते सर्वसंशयाः।\" (माधवीयधातुवृत्तौ — \"छिदिर् द्वैधीकरणे रुधादिः उभयपदी अनिट् — छिनत्ति, छिन्त्ते; क्तप्रत्यये छिन्नः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Muṇḍaka Upaniṣad · Mādhavīya Dhātuvṛtti",
    "trans": "A flagship Gaṇa 7 (Rudhādi, Ubhayapada aniṭ) root inserting śnam to form छिनत्ति / छिन्त्ते ('cuts, splits, severs'). Immortalized across Vedānta: Gītā 2.23 ('Weapons cannot cut [na chindanti] the Self'), Gītā 4.42 ('Having cut asunder [chittvā] this doubt with the sword of knowledge, arise!'), and Muṇḍaka 2.2.8 ('All doubts are severed [chidyante]').",
    "words": [
      [
        "छेदः / विच्छेदः",
        "cutting / severance / separation (e.g. सन्धिविच्छेदः)"
      ],
      [
        "छिन्नः / अच्छिन्नः",
        "cut / severed vs unbroken / continuous"
      ],
      [
        "परिच्छेदः",
        "chapter / section / exact definition or boundary"
      ],
      [
        "अच्छेद्यः",
        "indivisible / incapable of being cut (Gītā 2.24)"
      ],
      [
        "उच्छेदः",
        "total eradication / uprooting"
      ]
    ]
  },
  {
    "dhatu": "छुप",
    "lat": "छुपति",
    "gana": 6,
    "pada": "P",
    "quote": "\"छुपति स्पृशति\" (माधवीयधातुवृत्तौ — \"छुप स्पर्शे तुदादिः परस्मैपदी अनिट् — छुपति; क्तप्रत्यये छुप्तः\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "An aniṭ Gaṇa 6 (Tudādi) root meaning to touch (छुपति — chupati), the etymological ancestor of Hindi 'chūnā' (to touch); its past participle is छुप्तः (touched).",
    "words": [
      [
        "छुपनम्",
        "touching"
      ],
      [
        "छुप्तः",
        "touched"
      ]
    ]
  },
  {
    "dhatu": "छुर",
    "lat": "छुरति",
    "gana": 6,
    "pada": "P",
    "quote": "\"छुरति छिनत्ति लिम्पति वा\" (माधवीयधातुवृत्तौ — \"छुर छेदने तुदादिः परस्मैपदी सेट् — छुरति; छुरिका = क्षुरिका\")",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
    "trans": "Meaning to cut, incise, or besmear/inlay (छुरति — churati, Gaṇa 6P seṭ), this root yields छुरिका (dagger / small knife, ancestor of Hindi 'churī') and छुरितः (inlaid / smeared / streaked, common in poetry).",
    "words": [
      [
        "छुरिका",
        "knife / dagger"
      ],
      [
        "छुरितः / विच्छुरितः",
        "streaked / smeared / inlaid (e.g. rays or colors in kāvya)"
      ],
      [
        "छुरणम्",
        "cutting / smearing"
      ]
    ]
  },
  {
    "dhatu": "छो",
    "lat": "छ्यति",
    "gana": 4,
    "pada": "P",
    "quote": "\"छ्यति छिनत्ति\" (पाणिनीयसूत्रे 'ओतः श्यनि' ७.३.७१ इति ओकारलोपे छ्यति; 'शाच्छोरन्यतरस्याम्' ७.४.४१ इति क्तप्रत्यये छितः / छातः)",
    "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Pāṇini Aṣṭādhyāyī · Mādhavīya Dhātuvṛtti",
    "trans": "One of the four classic ओ-ending Gaṇa 4 roots (alongside शो, सो, दो) that drop final ओ before śyan by Pāṇini 7.3.71 to form छ्यति (chyati — cuts off, slices, trims). By Pāṇini 7.4.41, its past participle takes two valid forms: छितः or छातः ('cut off / thin / slender').",
    "words": [
      [
        "छातः / छितः",
        "cut off / pared / slender (Pāṇini 7.4.41)"
      ],
      [
        "छातोदरी",
        "slender-waisted woman (in classical kāvya)"
      ],
      [
        "अवच्छानम्",
        "cutting off / paring"
      ]
    ]
  }
]""")

ALIAS_MAP = {
    "चत": "चते",
    "चद": "चदि",
    "चम": "चमु",
    "चक्ष": "चक्षिङ्",
    "च्यु": "च्युङ्",
    "छिद": "छिदिर्",
}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_13_ca_cha.py")


def strip_it(s: str) -> str:
    """Strip Pāṇinian it-markers while preserving internal viramas and vowel lengths (keeps चिती != चिति, छद != छदि)."""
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
    (bdir / "batch_13_ca_cha.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v13";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 13 Matched           : {matched} / {len(ENTRIES)}")
    print(f"New Elaborate Quotes Added : {ex_added}")
    print(f"New Derived Words Added    : {w_added}")
    print(f"Enriched Dhātus (Before→After): {before_q} → {after_q}")
    print(f"Total Derived Words (Before→After): {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 13: enrich ca -> cho (41 core Dhatus with Dhatuvrtti, Sastra quotes & 142 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
