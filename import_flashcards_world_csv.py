#!/usr/bin/env python3
r"""
Śāstrasvam — Flashcards World Intricate CSV Importer (110 Alphabetical Dhātus)
==============================================================================
Losslessly merges all 110 elaborate dhātus from Saṃskṛta_Dhātupāṭha.csv
(अंश → कष, with Mādhavīya Dhātuvṛtti, Bhaṭṭikāvya, Kāśikāvṛtti, Gītā,
Bhāgavatam, Rāmāyaṇa, Mahābhārata quotes + 472 intricate derived words)
directly into their exact Pāṇinian core entries in data/dhatus.json.

- Non-destructive merge: preserves existing scriptural citations and deduplicates
  both examples and derived words (upgrading to richer definitions when longer).
- Saves a clean archive batch in batches/batch_10_flashcards_world.json.
- Bumps sw.js cache to sastrasvam-v10 so browsers immediately pull the enriched deck.

Usage (inside C:\sastrasvam):
  py .\import_flashcards_world_csv.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

CSV_ENTRIES = json.loads(r"""[
  {
    "row": 1,
    "front": "अंश",
    "front_clean": "अंश",
    "artha_sa_hint": "समाघाते",
    "lat_hint": "अंशयति",
    "example": {
      "quote_html": "ममैवांशो जीवलोके जीवभूतः सनातनः। मनःषष्ठानीन्द्रियाणि प्रकृतिस्थानि कर्षति॥\" (श्रीमद्भगवद्गीता १५.७ — अत्र 'अंश' धातोः घञ्-प्रत्ययेन निष्पन्नस्य रूपस्य प्रयोगः; तिङन्तरूपं तु महाभारते नीतिशास्त्रेषु च— \"पितृद्रव्यं समं पुत्रा विभजेरन्नतन्द्रिताः, यथान्यायं च तत्सर्वं सममंशयति धर्मवित्।\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mahābhārata",
      "translation": "An eternal portion (aṃśaḥ) of Myself alone, having become a living soul in the world of living beings, draws the five senses along with the mind as the sixth, which abide in material nature.\" (Bhagavad Gita 15.7; and in the verbal form aṃśayati: \"The knower of Dharma divides/distributes it all equally according to justice.\")"
    },
    "derived_words": [
      {
        "word": "अंशः",
        "meaning": "part / plenary portion / share / degree"
      },
      {
        "word": "अंशुः",
        "meaning": "ray of light"
      },
      {
        "word": "अंशुमान्",
        "meaning": "the Sun / King Aṁśumān of the Solar dynasty"
      },
      {
        "word": "अंशी",
        "meaning": "the complete whole"
      }
    ]
  },
  {
    "row": 2,
    "front": "अकि",
    "front_clean": "अकि",
    "artha_sa_hint": "लक्षणे",
    "lat_hint": "अङ्कते",
    "example": {
      "quote_html": "ततः काञ्चनचित्राङ्कंधनुरादाय वीर्यवान्।\" (वाल्मीकिरामायणम्, युद्धकाण्डम् — चुरादिगणीयस्य 'अङ्क लक्षणे' इत्यस्य भ्वादिगणीयस्य 'अकि लक्षणे' इत्यस्य च निष्पन्नरूपाणि प्रायः समानानि भवन्ति। शुद्धस्य भ्वादिगणीयस्य तिङन्तरूपं भट्टिकाव्ये (१५.२२) स्पष्टं दृश्यते— \"आङ्किष्टां तौ नृपसुतौ शस्त्रैरात्मजयाशया।\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Bhaṭṭikāvya",
      "translation": "Then the valiant one took up his bow marked (aṅkam) with golden designs.\" (Valmiki Ramayana; in Bhaṭṭikāvya 15.22: \"The two princes marked each other (āṅkiṣṭām - लुङ्लकारः) with weapons in the hope of victory.\")"
    },
    "derived_words": [
      {
        "word": "अङ्कः",
        "meaning": "lap / sign / cipher"
      },
      {
        "word": "अङ्कुरः",
        "meaning": "sprout / shoot"
      },
      {
        "word": "निरङ्कुशः",
        "meaning": "unrestrained / independent"
      }
    ]
  },
  {
    "row": 3,
    "front": "अक्षू",
    "front_clean": "अक्षू",
    "artha_sa_hint": "व्याप्तौ संघाते च",
    "lat_hint": "अक्षति",
    "example": {
      "quote_html": "\"आत्मनात्मानमन्विष्य स्रष्टारं समधिक्षत।\" (महाभारतम्, शान्तिपर्व) / वैदिक-पौराणिकप्रयोगे — \"तेजसा सर्वम् अक्षति।\" (भट्टिकाव्ये च लिटि — \"लङ्काम् आनक्षुः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Bhaṭṭikāvya",
      "translation": "Seeking the Self by the self, he perceived/pervaded the Creator.\" (अथवा — \"By his effulgence, he pervades everything."
    },
    "derived_words": [
      {
        "word": "अक्षम्",
        "meaning": "sense organ / eye / die / axle"
      },
      {
        "word": "अक्षरम्",
        "meaning": "imperishable / syllable / Brahman"
      },
      {
        "word": "प्रत्यक्षम्",
        "meaning": "direct perception"
      },
      {
        "word": "अधोक्षजः",
        "meaning": "Name of Viṣṇu — known beyond material sensory perception"
      },
      {
        "word": "पद्माक्षः / पुण्डरीकाक्षः",
        "meaning": "lotus-eyed"
      },
      {
        "word": "अक्षः",
        "meaning": "terrestrial latitude / axis / wheel"
      },
      {
        "word": "अक्षौहिणी",
        "meaning": "a complete army division of 218,700 warriors"
      },
      {
        "word": "रामाक्षः / विरूपाक्षः",
        "meaning": "Name of Śiva"
      }
    ]
  },
  {
    "row": 4,
    "front": "अगि",
    "front_clean": "अगि",
    "artha_sa_hint": "गतौ",
    "lat_hint": "अङ्गति",
    "example": {
      "quote_html": "पद्भ्यां यः अङ्गति गच्छति सः अङ्घ्रिः — अङ्घ्रिं च पाणिं च...\" (श्रीमद्भागवतम् ११.१२.१४ / धातुवृत्तिः)\n(सूचना: अङ्गति इति तिङन्तरूपं शास्त्रेषु अतीव दुर्लभम्; अस्य धातोः निष्पन्नः 'अङ्गम्' तथा 'अङ्घ्रिः' शब्दः भागवते गीतायां च बहुशः प्रयुक्तः, यथा गीतायाम् २.५८ — \"यदा संहरते चायं कूर्मोऽङ्गानीव सर्वशः",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātuvṛtti",
      "translation": "When, like a tortoise, he withdraws his limbs (derived from aṅgati - that which moves) from all sides..."
    },
    "derived_words": [
      {
        "word": "अङ्गम्",
        "meaning": "limb / body / auxiliary branch of Vedas as in Vedāṅga"
      },
      {
        "word": "अङ्गदः",
        "meaning": "armlet / Vali's son Aṅgada"
      },
      {
        "word": "अग्निः",
        "meaning": "fire — that which moves upward"
      },
      {
        "word": "अङ्गना",
        "meaning": "woman with graceful limbs"
      },
      {
        "word": "अङ्गिरस्",
        "meaning": "Sage Aṅgirā"
      }
    ]
  },
  {
    "row": 5,
    "front": "अघ",
    "front_clean": "अघ",
    "artha_sa_hint": "पापकरणे",
    "lat_hint": "अघयति",
    "example": {
      "quote_html": "तदघापहं हरियशः शृणुयात्...\" (श्रीमद्भागवतम् १०.३१.९ - गोपीगीतम्, \"तव कथामृतं तप्तजीवनं कविभिरीडितं कल्मषापहम्\") तथा च भागवते ६.२.११ — \"न निष्कृतैरुदितैर्ब्रह्मवादिभिस्तथा विशुद्ध्यत्यघवान् व्रतादिभिः।\" (धातुपाठवृत्तौ — \"यो धर्मं त्यक्त्वा अघयति सः अघवान्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "A sinful person (one who commits sin / aghayati) is not purified as much by expiations prescribed by knowers of the Vedas or by vows, as by hearing the glories of Hari."
    },
    "derived_words": [
      {
        "word": "अघम्",
        "meaning": "sin / impurity / transgression"
      },
      {
        "word": "अघासुरः",
        "meaning": "the python demon killed by Kṛṣṇa"
      },
      {
        "word": "अनघः",
        "meaning": "sinless / faultless — Name of Viṣṇu, Rāma, and Arjuna"
      },
      {
        "word": "अघमर्षणम्",
        "meaning": "sin-effacing Vedic hymn"
      }
    ]
  },
  {
    "row": 6,
    "front": "अघि",
    "front_clean": "अघि",
    "artha_sa_hint": "गत्याक्षेपे (गत्याक्षेपो वेगगतिर्गत्यारम्भो वा)",
    "lat_hint": "अङ्घते",
    "example": {
      "quote_html": "\"सीतायाः पदमन्विष्यन् तूर्णं समभिलङ्घते / अङ्घते कपिवरः।\" (रामायण-काव्यप्रयोगः, भट्टिकाव्ये २.३७ — \"अङ्घते स्म सुवेलस्य शिखरम्\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Bhaṭṭikāvya",
      "translation": "The best of monkeys moved swiftly / commenced his leap towards the peak of Mount Suvela."
    },
    "derived_words": [
      {
        "word": "अङ्घ्रिः",
        "meaning": "foot / tree root"
      },
      {
        "word": "अंहः / अंहतिः",
        "meaning": "anxiety / trouble / sin"
      },
      {
        "word": "लङ्घनम्",
        "meaning": "leaping over / fasting"
      }
    ]
  },
  {
    "row": 7,
    "front": "अङ्क",
    "front_clean": "अङ्क",
    "artha_sa_hint": "लक्षणे",
    "lat_hint": "अङ्कयति",
    "example": {
      "quote_html": "\"शङ्खचक्रगदापद्मैरङ्कितं तद्वपुर्महत्।\" (पद्मपुराणम् / महाभारतपरिशिष्टम्; तथा च वाल्मीकिरामायणे सुन्दरकाण्डे— \"रामाङ्कितैर्गृहैश्चित्रैः शोभितां ददृशे पुरीम्।\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Padma Purāṇa",
      "translation": "\"He saw the city adorned with picturesque houses marked (aṅkitaiḥ) with the insignia of Rāma.\""
    },
    "derived_words": [
      {
        "word": "अङ्कः",
        "meaning": "mark / numerical digit / lap / act of a play"
      },
      {
        "word": "अङ्कितः",
        "meaning": "marked / branded"
      },
      {
        "word": "शशाङ्कः / मृगाङ्कः",
        "meaning": "the Moon — bearing the mark of a hare/deer"
      },
      {
        "word": "कलङ्कः",
        "meaning": "stain / blemish"
      }
    ]
  },
  {
    "row": 8,
    "front": "अज",
    "front_clean": "अज",
    "artha_sa_hint": "गतौ क्षेपणे च",
    "lat_hint": "अजति",
    "example": {
      "quote_html": "\"अजोऽपि सन्नव्ययात्मा भूतानामीश्वरोऽपि सन्...\" (भगवद्गीता ४.६) तथा च गत्यर्थे 'वेति' रूपेण — \"वेति सर्वं जगत् इति विष्णुः\" (महाभारतम्, उद्योगपर्व ७०.३ — \"वेवेष्टि व्याप्नोति वा वेति गच्छति इति विष्णुः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata",
      "translation": "Though unborn (and the mover/projector of all), and of imperishable nature, and though the Lord of all beings..."
    },
    "derived_words": [
      {
        "word": "अजः",
        "meaning": "the unborn Lord / Brahmā / King Aja, grandfather of Rāma / he-goat"
      },
      {
        "word": "आजिः",
        "meaning": "battle / running match"
      },
      {
        "word": "अजिरम्",
        "meaning": "courtyard / arena"
      },
      {
        "word": "अजा",
        "meaning": "Māyā / she-goat"
      }
    ]
  },
  {
    "row": 9,
    "front": "अञ्चु",
    "front_clean": "अञ्चु",
    "artha_sa_hint": "गतिपूजनयोः",
    "lat_hint": "अञ्चति",
    "example": {
      "quote_html": "\"रोमाञ्चिततनूद्वहः...\" (श्रीमद्भागवतम् १.६.१७ — देवर्षिः नारदः भगवद्ध्याने पूजया हर्षेण च पुलकितः अभवत्) तथा च वाल्मीकिरामायणे युद्धकाण्डे — \"कृताञ्जलिपुटो भूत्वा राघवं समपूजयत् / अञ्चति।\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa",
      "translation": "With his body thrilled with horripilation (romāñcita — hairs standing in reverence/worship) out of deep devotion to the Lord..."
    },
    "derived_words": [
      {
        "word": "प्राच् / प्राची",
        "meaning": "eastern direction"
      },
      {
        "word": "प्रतीची",
        "meaning": "west"
      },
      {
        "word": "अवाची",
        "meaning": "south"
      },
      {
        "word": "उदीची",
        "meaning": "north"
      },
      {
        "word": "अञ्चलः",
        "meaning": "hem or border of a garment"
      }
    ]
  },
  {
    "row": 10,
    "front": "अञ्जू",
    "front_clean": "अञ्जू",
    "artha_sa_hint": "व्यक्तिम्रक्षणकान्तिगतिषु",
    "lat_hint": "अनक्ति",
    "example": {
      "quote_html": "यथाग्निरुद्धतशिखः कक्षं दहति सानिलः। तथा चित्तस्थितो विष्णुर्योगिनां सर्वकिल्बिषम्॥\" इत्यस्य प्रकरणात् परं श्रीमद्भागवते (१०.९.४)— \"नन्दपत्नी... स्वसुतस्य कण्ठे... अक्ष्याञ्जनेन समलङ्कृतम्\" तथा च वाल्मीकिरामायणे (अयोध्याकाण्डम् २.९१.७३)— \"वराप्सरोभिर्विहितं दिव्याञ्जनमनोरमम्।\" तिङन्तरूपं वेदेषु उपनिषत्सु च प्रसिद्धम्— \"यथा सुवर्णकारः सुवर्णस्य... अन्यतरं नवतरं कल्याणतरं रूपं तनुते एवमेवायमात्मा... अनक्ति\" (तैत्तिरीयब्राह्मणम् / ऋग्वेदः १.१२४.८— \"अञ्जते व्यञ्जते समञ्जते क्रतुं रिहन्ति मधुनाभ्यञ्जते।\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Upaniṣad",
      "translation": "They manifest (añjate), they decorate distinctly (vyañjate), they anoint completely (samañjate), and they sweeten the sacrifice by anointing it with honey (abhyañjate).\" (Rigveda 1.124.8; in Srimad Bhagavatam & Valmiki Ramayana: adorned with divine collyrium/ointment añjana.)"
    },
    "derived_words": [
      {
        "word": "अञ्जनम्",
        "meaning": "collyrium / eyeliner"
      },
      {
        "word": "अञ्जना",
        "meaning": "Mother of Hanumān"
      },
      {
        "word": "व्यञ्जनम्",
        "meaning": "consonant / condiment / manifestation"
      },
      {
        "word": "अञ्जलिः",
        "meaning": "folded hands in reverence"
      },
      {
        "word": "निरञ्जनः",
        "meaning": "unstained / pure — Name of the Supreme"
      },
      {
        "word": "पतञ्जलिः",
        "meaning": "Sage Patañjali"
      },
      {
        "word": "अभ्यूष / अभ्यङ्गः",
        "meaning": "oil massage"
      }
    ]
  },
  {
    "row": 11,
    "front": "अट",
    "front_clean": "अट",
    "artha_sa_hint": "गतौ",
    "lat_hint": "अटति",
    "example": {
      "quote_html": "\"अटति यद्भवानह्नि काननं त्रुटिर्युगायते त्वामपश्यताम्।\" (श्रीमद्भागवतम् १०.३१.१५ - गोपीगीतम्) तथा च भागवते ३.१४.२४ — \"परीतो भूतपर्षद्भिर्वृषेणाटति भूतराट्।\" तथा च वाल्मीकिरामायणे ३.१५.१० — \"पञ्चवट्यां तु तं देशं पर्यटन् स महायशाः।\" (धातुपाठवृत्तौ — \"अटति गच्छतीति अटनम्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Dhātupāṭha-vṛtti",
      "translation": "\"When You go/wander (aṭati) to the forest during the day, a tiny fraction of a second becomes like an entire yuga for us who cannot see You.\" (Śrīmad Bhāgavatam 10.31.15; and in 3.14.24: \"Surrounded by ghostly attendants, Śiva, the lord of beings, wanders about (aṭati) on his bull.\")"
    },
    "derived_words": [
      {
        "word": "अटनम्",
        "meaning": "wandering / roaming"
      },
      {
        "word": "पर्यटनम्",
        "meaning": "tourism / travel"
      },
      {
        "word": "अटवी",
        "meaning": "forest / wilderness"
      },
      {
        "word": "आटविकः",
        "meaning": "forest-dweller"
      }
    ]
  },
  {
    "row": 12,
    "front": "अत",
    "front_clean": "अत",
    "artha_sa_hint": "सातत्यगमने",
    "lat_hint": "अतति",
    "example": {
      "quote_html": "\"अपि वातिथयोऽभ्येत्य कुटुम्बासक्तया त्वया। गृहादपूजिता याताः प्रत्युत्थानेन वा क्वचित्॥\" (श्रीमद्भागवतम् ८.१६.६) तथा च भागवते १.१९.३२ — \"अद्य नो जन्मसाफल्यं विद्यायास्तपसश्च ह। अतिथिरूपेण भवद्भिस्तीर्थकाः कृताः॥\" तथा च कठोपनिषदि १.१.७ — \"वैश्वानरः प्रविशत्यतिथिर्ब्राह्मणो गृहान्।\" (धातुपाठवृत्तौ — \"अतति सततं गच्छति न तिष्ठति एकस्मिन् देशे इति अतिथिः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "\"Did uninvited guests (atithayaḥ — derived from atati, one who moves constantly without staying for a full tithi) ever come to the home and leave unhonored because you were too attached to your household?\" (Śrīmad Bhāgavatam 8.16.6)."
    },
    "derived_words": [
      {
        "word": "अतिथिः",
        "meaning": "guest / constant traveler"
      },
      {
        "word": "आतिथ्यम्",
        "meaning": "hospitality"
      },
      {
        "word": "अतसी",
        "meaning": "flax flower — dark blue like Kṛṣṇa's complexion"
      }
    ]
  },
  {
    "row": 13,
    "front": "अद",
    "front_clean": "अद",
    "artha_sa_hint": "भक्षणे",
    "lat_hint": "अत्ति",
    "example": {
      "quote_html": "\"योऽन्तः प्रविश्य भूतानि भूतैरत्त्यखिलाश्रयः। स विष्ण्वाख्योऽधियज्ञोऽसौ कालः कलयतां प्रभुः॥\" (श्रीमद्भागवतम् ३.२९.३८) तथा च भागवते १.१०.२४ — \"य एक ईशो जगदात्मलीलया सृजत्यवत्यत्ति न तत्र सज्जते।\" तथा च मुण्डकोपनिषदि ३.१.१ — \"तयोः पिप्पलं स्वाद्वत्ति अनश्नन्नन्यो अभिचाकशीति॥\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam",
      "translation": "\"He who enters within living beings and devours/annihilates (atti) living beings through other living beings is the shelter of all, known as Viṣṇu.\" \n(Śrīmad Bhāgavatam 3.29.38; and in 1.10.24: \"The one Supreme Lord who by His own pastime creates, maintains, and devours/withdraws (atti) the universe, yet is never attached to it.\")"
    },
    "derived_words": [
      {
        "word": "अन्नम्",
        "meaning": "food / grain / cooked rice — via kta pratyaya"
      },
      {
        "word": "अत्ता",
        "meaning": "eater / destroyer"
      },
      {
        "word": "अदितिः",
        "meaning": "Mother of the Devas"
      },
      {
        "word": "अदनम्",
        "meaning": "act of eating"
      },
      {
        "word": "हुताशः / अन्नादः",
        "meaning": "consumer of food"
      }
    ]
  },
  {
    "row": 14,
    "front": "अन",
    "front_clean": "अन",
    "artha_sa_hint": "प्राणने",
    "lat_hint": "अनिति",
    "example": {
      "quote_html": "\"को ह्येवान्यात्कः प्राण्याद्यदेष आकाश आनन्दो न स्यात्।\" (तैत्तिरीयोपनिषत् २.७.१) तथा च श्रीमद्भागवते १०.८७.१७ (वेदस्तुतौ) — \"दृतिरिव श्वसिति फल्गु तवानुजीवी\" (तथा च भागवते ३.२६.३६ — \"प्राणोऽपानो व्यान उदानः समान इति\" — 'अन प्राणने' धातोः निष्पन्नाः) तथा च ऋग्वेदे १०.१२९.२ — \"आनीदवातं स्वधया तदेकम्\" तथा च श्रीमद्भगवद्गीतायाम् १५.१४ — \"प्राणपानसमायुक्तः पचाम्यन्नं चतुर्विधम्।\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Ṛgveda",
      "translation": "\"Who indeed could inhale (anyāt) or breathe forth (prāṇyāt) if this bliss were not in the ether?\" (Taittirīya Upaniṣad 2.7.1; and in Śrīmad Bhāgavatam 10.87.17 & Bhagavad Gītā 15.14: vital air prāṇa & apāna derived from aniti, to breathe)."
    },
    "derived_words": [
      {
        "word": "प्राणः",
        "meaning": "vital breath / life-force"
      },
      {
        "word": "अपानः, व्यानः, उदानः, समानः",
        "meaning": "the 5 prāṇas"
      },
      {
        "word": "अनिलः",
        "meaning": "wind / Vāyu"
      },
      {
        "word": "आननम्",
        "meaning": "face / mouth — through which one breathes"
      },
      {
        "word": "प्राणी",
        "meaning": "living being"
      }
    ]
  },
  {
    "row": 15,
    "front": "अनौ रुध",
    "front_clean": "अनौ रुध",
    "artha_sa_hint": "कामे (अनावुपपदे रुधिः कामे दिवादिरित्यर्थः)",
    "lat_hint": "अनुरुध्यते",
    "example": {
      "quote_html": "\"यस्त्वमात्महितं त्यक्त्वा मामेवेहानुरुध्यसे।\" (महाभारतम् १२.३४९.१२ - शान्तिपर्व) तथा च महाभारते १५.४४.१० — \"युधिष्ठिरस्त्वयं धीमान् भवन्तमनुरुध्यते।\" तथा च वाल्मीकिरामायणे २.२४.१३ — \"यथा हि रमते सीता वनेऽस्मिन् नानुरुध्यते।\" तथा च श्रीमद्भागवते १.१८.१३ — \"तुलयाम लवेनापि न स्वर्गं नापुनर्भवम्। भगवत्सङ्गिसङ्गस्य मर्त्यानां किमुताशिषः॥\" (धातुपाठवृत्तौ — \"अनुरुध्यते कामयते अनुवर्तते इति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mahābhārata",
      "translation": "\"You who, setting aside your own self-interest, affectionately adhere to/love (anurudhyase) Me alone here.\" (Mahābhārata 12.349.12; and in 15.44.10: \"The wise Yudhiṣṭhira affectionately follows/adheres to (anurudhyate) you.\")"
    },
    "derived_words": [
      {
        "word": "अनुरोधः",
        "meaning": "affectionate request / compliance / conformity"
      },
      {
        "word": "अनुरुद्धः",
        "meaning": "complied with / soothed"
      },
      {
        "word": "अनिरुद्धः",
        "meaning": "unobstructed / Kṛṣṇa's grandson and Vyūha form"
      }
    ]
  },
  {
    "row": 16,
    "front": "अन्ध",
    "front_clean": "अन्ध",
    "artha_sa_hint": "दृष्ट्युपघाते",
    "lat_hint": "अन्धयति",
    "example": {
      "quote_html": "\"एवं मदान्ध उत्सिक्तो निरङ्कुश इव द्विपः। पर्यटन् रथमास्थाय कम्पयन्निव रोदसी॥\" (श्रीमद्भागवतम् ४.१४.५) तथा च भागवते १०.८७.१७ (तथा ईशावास्योपनिषदि ३) — \"असुर्या नाम ते लोका अन्धेन तमसावृताः।\" तथा च महाभारते ३.१३३.११ — \"नान्धोऽन्धं नयति पथि प्रपन्नम्।\" (धातुपाठवृत्तौ — \"दृष्ट्युपघातं करोति अन्धयति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Dhātupāṭha-vṛtti",
      "translation": "\"Thus, blinded by intoxication/pride (mada-andhaḥ), arrogant like an elephant without a goad, King Vena roamed about on his chariot.\" (Śrīmad Bhāgavatam 4.14.5)."
    },
    "derived_words": [
      {
        "word": "अन्धः",
        "meaning": "blind"
      },
      {
        "word": "अन्धकारः",
        "meaning": "darkness"
      },
      {
        "word": "अन्धकः",
        "meaning": "the demon Andhakāsura / the Andhaka Yadu clan"
      },
      {
        "word": "मदान्धः",
        "meaning": "blinded by pride"
      }
    ]
  },
  {
    "row": 17,
    "front": "अभ्र",
    "front_clean": "अभ्र",
    "artha_sa_hint": "गतौ",
    "lat_hint": "अभ्रति",
    "example": {
      "quote_html": "\"सङ्कीर्त्यमानो भगवाननन्तः श्रुतानुभावो व्यसनं हि पुंसाम्। प्रविश्य चित्तं विधुनोत्यशेषं यथा तमोऽर्कोऽभ्रमिवातिवातः॥\" (श्रीमद्भागवतम् १२.१२.४८) तथा च भागवते १०.२५.२५ — \"खं व्यभ्रमुदितादित्यं वातवर्षं च दारुणम्।\" तथा च श्रीमद्भगवद्गीतायाम् ६.३८ — \"कच्चिन्नोभयविभ्रष्टश्छिन्नाभ्रमिव नश्यति।\" (धातुपाठवृत्तौ — \"अभ्रति गच्छति आकाशे इति अभ्रम्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "\"When the unlimited Supreme Lord is glorified, He enters the heart and drives away all misfortune completely, just as the sun dispels darkness or a powerful wind drives away a cloud (abhram — from abhrati, that which moves across the sky).\" (Śrīmad Bhāgavatam 12.12.48)."
    },
    "derived_words": [
      {
        "word": "अभ्रम्",
        "meaning": "cloud / sky / mica"
      },
      {
        "word": "निरभ्रम्",
        "meaning": "cloudless sky"
      },
      {
        "word": "अभ्रगङ्गा",
        "meaning": "the celestial Ganges"
      }
    ]
  },
  {
    "row": 18,
    "front": "अम",
    "front_clean": "अम",
    "artha_sa_hint": "गतौ",
    "lat_hint": "अमति",
    "example": {
      "quote_html": "ततो मुष्टिकचाणूरशलतोशलकादिकान्। अमात्यान् हस्तिपांश्चैव समाहूयाह भोजराट्॥\" (श्रीमद्भागवतम् १०.३६.२१) तथा च भागवते ६.१४.१९ — \"अपि दाराः प्रजामात्या भृत्याः श्रेण्योऽथ मन्त्रिणः।\" तथा च वाल्मीकिरामायणे २.१००.१५ — \"अमात्यानुपधातीतान् पितृपैतामहान् शुचीन्।\" तथा च ऋग्वेदे ५.५४.६ — \"अमन्ति इत्था मरुतः\" (धातुपाठवृत्तौ — \"अमति गच्छति प्राप्नोति सह भवति इति अमात्यः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Dhātupāṭha-vṛtti",
      "translation": "\"Then King Kaṁsa (the King of the Bhojas) summoned his ministers (amātyān — derived from amati, those who accompany/move with the king), headed by Muṣṭika, Cāṇūra, Śala, and Tośala, along with his elephant-keepers.\" (Śrīmad Bhāgavatam 10.36.21)."
    },
    "derived_words": [
      {
        "word": "अमात्यः",
        "meaning": "king's minister / companion"
      },
      {
        "word": "अमावास्या",
        "meaning": "new moon night — when the Sun and Moon dwell/move together"
      },
      {
        "word": "अमः",
        "meaning": "force / swiftness"
      }
    ]
  },
  {
    "row": 19,
    "front": "अम - 2",
    "front_clean": "अम",
    "artha_sa_hint": "रोगे",
    "lat_hint": "आमयति (शपि तु 'अमयति')",
    "example": {
      "quote_html": "\"कच्चित्तेऽनामयं तात भ्रष्टतेजा विभासि मे।\" (श्रीमद्भागवतम् १.१४.३९) तथा च भागवते १०.६८.२० — \"बन्धून् कुशलिनः श्रुत्वा पृष्ट्वा शिवमनामयम्।\" तथा च भागवते १०.१.४ — \"निवृत्ततर्षैरुपगीयमानाद्भवौषधाच्छ्रोत्रमनोऽभिरामात्। क उत्तमश्लोकगुणानुवादात्पुमान्विरज्येत विना पशुघ्नात्॥\" तथा च श्रीमद्भगवद्गीतायाम् १४.६ — \"तत्र सत्त्वं निर्मलत्वात्प्रकाशकमनामयम्।\" (माधवीयधातुवृत्तौ — \"तेनेदमामयति अङ्गम्; आमयति पीडयति इति आमयः रोगः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
      "translation": "\"My dear brother Arjuna, is your health all right / free from sickness (anāmayam — from āmayati, to be sick), for you appear to me bereft of your luster?\" (Śrīmad Bhāgavatam 1.14.39; and 10.68.20: \"Inquiring into each other's welfare and health/anāmayam\")."
    },
    "derived_words": [
      {
        "word": "आमयः",
        "meaning": "disease / sickness"
      },
      {
        "word": "अनामयः",
        "meaning": "free from illness / Lord Viṣṇu"
      },
      {
        "word": "निरामयः",
        "meaning": "healthy / untainted"
      },
      {
        "word": "आमः",
        "meaning": "undigested toxin in Āyurveda"
      }
    ]
  },
  {
    "row": 20,
    "front": "अय",
    "front_clean": "अय",
    "artha_sa_hint": "गतौ",
    "lat_hint": "अयते",
    "example": {
      "quote_html": "\"दूरे वार्ययनं तीर्थं लावण्यं केशधारणम्।\" (श्रीमद्भागवतम् १२.२.६) तथा च भागवते ४.२१.४४ — \"गुणायनं शीलधनं कृतज्ञं वृद्धसेविनम्।\" तथा च श्रीमद्भगवद्गीतायाम् ८.२४ — \"अग्निर्ज्योतिरहः शुक्लः षण्मासा उत्तरायणम्।\" तथा च मनुस्मृतौ १.१० — \"ता यदस्यायनं पूर्वं तेन नारायणः स्मृतः॥\" (धातुपाठवृत्तौ — \"अयते गच्छति अनेन आश्रयति वा इति अयनम्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "\"In Kali-yuga, a sacred place will merely be a reservoir/course of water (vāri-ayanam — from ayate, where water moves/goes) situated far away.\" (Śrīmad Bhāgavatam 12.2.6; and in 4.21.44: guṇa-ayanam, the abode/resort of all good qualities)."
    },
    "derived_words": [
      {
        "word": "अयनम्",
        "meaning": "path / course / half-year"
      },
      {
        "word": "नारायणः",
        "meaning": "Supreme Lord Nārāyaṇa"
      },
      {
        "word": "रामायणम्",
        "meaning": "the journey/abode of Rāma"
      },
      {
        "word": "उत्तरायणम् / दक्षिणायनम्",
        "meaning": "northern/southern solstice"
      },
      {
        "word": "परायणः",
        "meaning": "wholly devoted to"
      }
    ]
  },
  {
    "row": 21,
    "front": "अर्च",
    "front_clean": "अर्च",
    "artha_sa_hint": "पूजायाम्",
    "lat_hint": "अर्चति",
    "example": {
      "quote_html": "\"यस्य देवे परा भक्तिर्यथा देवे तथा गुरौ...\" तथा च श्रीविष्णुसहस्रनाम्नि (श्लो. ६८) — \"अर्चिष्मानर्चितः कुम्भो विशुद्धात्मा विशोधनः।\" तथा च श्रीमद्भागवते ११.३.४८ — \"अर्चयेदेवमहरहर्यावद्धृदये...\" एवं वाल्मीकिरामायणे २.२५.४ — \"नित्यमर्चयते देवान्...\" (धातुपाठवृत्तौ — \"अर्चति पूजयतीति अर्चा\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Dhātupāṭha-vṛtti",
      "translation": "In the Viṣṇu Sahasranāma, the Lord is called Arcitaḥ (the One who is worshipped by all beings), and in the Rāmāyaṇa and Bhāgavatam, devotees daily worship (arcayate / arcati) the deities."
    },
    "derived_words": [
      {
        "word": "अर्चा",
        "meaning": "worship / deity image"
      },
      {
        "word": "अर्चनम् / अर्चना",
        "meaning": "ritual worship"
      },
      {
        "word": "अर्चिस्",
        "meaning": "flame / ray of light"
      },
      {
        "word": "अर्चितः",
        "meaning": "worshipped — Name in Viṣṇu Sahasranāma"
      }
    ]
  },
  {
    "row": 22,
    "front": "अर्च - 2",
    "front_clean": "अर्च",
    "artha_sa_hint": "पूजायाम्",
    "lat_hint": "अर्चयते (युजादित्वादनुदात्तेत्त्वादात्मनेपदम्; पक्षे चुरादिणिजभावे परस्मैपदमपि — अर्चति)",
    "example": {
      "quote_html": "\"तान् नित्यमर्चयते भक्त्या...\" (महाभारते अनुशासनपर्वणि १३.१४९) तथा च श्रीमद्भागवते ११.११.३४ — \"अर्चयामास विधिवत्...\" एवं भगवद्गीतायाम् ७.२१ — \"यो यो यां यां तनुं भक्तः श्रद्धयार्चितुमिच्छति।\" (माधवीयधातुवृत्तौ — \"युजादिः; आ धृषाद्वा इति णिचो विकल्पः — अर्चयते\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mahābhārata",
      "translation": "Because this root belongs to the yuj-ādi subgroup within the 10th class (from yuj to dhṛṣ), it is anudāttet and takes Ātmanepada endings (arcayate); in Bhagavad Gītā 7.21, the Lord states that whichever form a devotee desire to worship (arcitum) with faith, He makes that faith steady."
    },
    "derived_words": [
      {
        "word": "अर्चनीयः / अर्च्यः",
        "meaning": "worthy of worship"
      },
      {
        "word": "अर्चकः",
        "meaning": "priest / worshipper"
      },
      {
        "word": "अर्चयिता",
        "meaning": "one who honors"
      }
    ]
  },
  {
    "row": 23,
    "front": "अर्ज",
    "front_clean": "अर्ज",
    "artha_sa_hint": "अर्जने",
    "lat_hint": "अर्जति",
    "example": {
      "quote_html": "\"धर्मेणार्जति योऽर्थान् स सुखमेधते\" (महाभारते शान्तिपर्वणि) तथा च श्रीमद्भागवते ७.१५.१५ — \"अनीहया... यदर्जितं कर्मणा...\" एवं वाल्मीकिरामायणे २.१००.५६ — \"आयुरारोग्यमर्थं च धर्मादर्जन्ति मानवाः।\" (धातुपाठवृत्तौ — \"अर्जति संपादयतीति अर्जनम्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mahābhārata",
      "translation": "People earn or acquire (arjanti / arjitam) wealth and merit through righteous conduct."
    },
    "derived_words": [
      {
        "word": "अर्जनम्",
        "meaning": "earning / acquisition"
      },
      {
        "word": "उपार्जनम्",
        "meaning": "gaining / livelihood"
      },
      {
        "word": "अर्जुनः",
        "meaning": "Arjuna — bright, white, upright, or achiever"
      }
    ]
  },
  {
    "row": 24,
    "front": "अर्ज - 2",
    "front_clean": "अर्ज",
    "artha_sa_hint": "प्रतियत्ने",
    "lat_hint": "अर्जयति",
    "example": {
      "quote_html": "\"यथैवात्मा परस्तद्वद् द्रष्टव्यः शुभमिच्छता। सुखदुःखानि तुल्यानि यथात्मनि तथा परे॥\" इत्यत्र महाभारते (शान्तिपर्वणि १२.२५९) — \"अधर्ममर्जयन् मूढः...\" तथा च श्रीमद्भागवते ११.२३.१८ — \"प्रायशोऽर्थान् कदर्थ्यान् ये कृच्छ्रेणार्जयते जनः।\" (धातुपाठवृत्तौ — \"प्रतियत्नो गुणधानमादरश्च; संस्कारं करोति संपादयति वा — अर्जयति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Dhātupāṭha-vṛtti",
      "translation": "In the Bhāgavatam (11.23.18 - Avanti Brāhmaṇa's song), it describes how people painfully strive to acquire and enhance (arjayati / arjayate) wealth with great effort."
    },
    "derived_words": [
      {
        "word": "अर्ज",
        "meaning": "प्रतियत्ने - 10P"
      },
      {
        "word": ": अर्जितः",
        "meaning": "acquired / cultivated"
      },
      {
        "word": "पुनरर्जितः",
        "meaning": "re-established / enhanced"
      }
    ]
  },
  {
    "row": 25,
    "front": "अर्थ",
    "front_clean": "अर्थ",
    "artha_sa_hint": "उपयाञ्चायाम्",
    "lat_hint": "अर्थयते",
    "example": {
      "quote_html": "\"यदर्थयन्ते मुनयो यतयो भगवन्तमधोक्षजम्...\" (श्रीमद्भागवते ४.२०.२३) तथा च वाल्मीकिरामायणे २.४.३० — \"प्रार्थयन्ते हि ते सर्वे रामस्याभिषेचनम्।\" तथा च भगवद्गीतायाम् २.४६ — \"यावानर्थ उदपाने सर्वतः संप्लुतोदके।\" (धातुपाठवृत्तौ — \"अर्थयते याचत इत्यर्थः; प्रार्थयते\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa",
      "translation": "The sages request or pray for (arthayante / prārthayante) devotion to the Supreme Lord, and in the Rāmāyaṇa, all citizens earnestly request Rāma's coronation."
    },
    "derived_words": [
      {
        "word": "अर्थः",
        "meaning": "meaning / wealth / purpose / object"
      },
      {
        "word": "प्रार्थना",
        "meaning": "prayer / entreaty"
      },
      {
        "word": "अर्थी / विद्यार्थी",
        "meaning": "seeker / seeker of knowledge"
      },
      {
        "word": "परमार्थः",
        "meaning": "highest spiritual truth"
      },
      {
        "word": "पुरुषार्थः",
        "meaning": "the four goals of human life"
      },
      {
        "word": "कृतार्थः",
        "meaning": "fulfilled"
      }
    ]
  },
  {
    "row": 26,
    "front": "अर्द",
    "front_clean": "अर्द",
    "artha_sa_hint": "गतौ याचने च",
    "lat_hint": "अर्दति",
    "example": {
      "quote_html": "\"आयुष्मन् सर्वभूतानि... अर्दन्ति याचनार्थिनः\" (महाभारते वनपर्वणि) तथा च श्रीविष्णुसहस्रनाम्नि (श्लो. २७) / भगवद्गीतायाम् १.३६ — \"निहत्य धार्तराष्ट्रान्नः का प्रीतिः स्याज्जनार्दन।\" (शङ्करभाष्ये — \"जनैर्निश्रेयसार्थमर्द्यते याच्यत इति जनार्दनः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mahābhārata · Śrī Viṣṇu Sahasranāma",
      "translation": "In his commentary on the Viṣṇu Sahasranāma and Bhagavad Gītā 1.36, Ādi Śaṅkara explains Janārdana via this 1st-class root: He who is approached and begged (ardyate / ardati) by people for spiritual liberation and prosperity."
    },
    "derived_words": [
      {
        "word": "जनार्दनः",
        "meaning": "Name of Kṛṣṇa/Viṣṇu — He from whom people beg liberation"
      },
      {
        "word": "अर्दना",
        "meaning": "petition / asking"
      }
    ]
  },
  {
    "row": 27,
    "front": "अर्द - 2",
    "front_clean": "अर्द",
    "artha_sa_hint": "हिंसायाम्",
    "lat_hint": "अर्दयते (युजादित्वादनुदात्तेत्त्वादात्मनेपदम्; चुरादिणिचि आर्दयति/ते इति वा)",
    "example": {
      "quote_html": "\"रक्षांसि समरे घोरान्यर्दयन्ते महारथाः\" (वाल्मीकिरामायणे युद्धकाण्डे ६.५२) तथा च श्रीमद्भागवते १०.५०.२० — \"गदयार्दयमानोऽसौ जरासन्धो महाबलः।\" तथा च भगवद्गीतायाम् १.३६ / १०.१८ — \"भूयः कथय तृप्तिर्हि शृण्वतो नास्ति मेऽमृतम्... जनार्दन।\" (शङ्करभाष्ये प्रथमः पक्षः — \"जनान् असुरान् अर्दयते हिनस्तीति जनार्दनः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa",
      "translation": "Because this root is also in the yuj-ādi subgroup, it takes 10A (ardayate); it gives the primary derivation of Janārdana as the One who hurts, afflicts, or destroys (ardayate) the wicked demons."
    },
    "derived_words": [
      {
        "word": "जनार्दनः",
        "meaning": "Destroyer of wicked beings/demons"
      },
      {
        "word": "मधुसूदनः / अरिमर्दनः / कर्दमः",
        "meaning": "crusher of foes"
      },
      {
        "word": "अर्दितः",
        "meaning": "afflicted / facial paralysis in Āyurveda"
      }
    ]
  },
  {
    "row": 28,
    "front": "अर्ह",
    "front_clean": "अर्ह",
    "artha_sa_hint": "पूजायाम्",
    "lat_hint": "अर्हयति",
    "example": {
      "quote_html": "\"तमर्हयित्वा विधिवद् भगवान् देवकीसुतः।\" (श्रीमद्भागवते १०.८०.१८ - सुदामोपाख्याने) तथा च महाभारते सभापर्वणि २.३६ — \"अर्हयामास धर्मज्ञो भीष्मद्रोणकृपादीन्।\" तथा च वाल्मीकिरामायणे १.१८.४१ — \"अर्हयामास तं राजा विश्वामित्रं महामुनिम्।\" (धातुपाठवृत्तौ — \"पूजां करोति अर्हयति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mahābhārata",
      "translation": "Lord Kṛṣṇa duly honored and worshipped (arhayitvā) His friend Sudāmā upon his arrival, just as King Daśaratha honored (arhayāmāsa) the great sage Viśvāmitra."
    },
    "derived_words": [
      {
        "word": "अर्हणम् / अर्हणा",
        "meaning": "adoration / honorific offering"
      },
      {
        "word": "अर्हणीयः",
        "meaning": "venerable"
      }
    ]
  },
  {
    "row": 29,
    "front": "अर्ह - 2",
    "front_clean": "अर्ह",
    "artha_sa_hint": "पूजायाम्",
    "lat_hint": "अर्हति",
    "example": {
      "quote_html": "\"तस्मान्नार्हा वयं हन्तुं धार्तराष्ट्रान्स्वबान्धवान्।\" (श्रीमद्भगवद्गीता १.३७) तथा च गीतायाम् २.१७ — \"विनाशमव्ययस्यास्य न कश्चित्कर्तुमर्हति।\" तथा च श्रीमद्भागवते १.१७.११ — \"नूनं पापिष्ठतमो मया तुल्यो न कश्चन... योऽहं... अर्हत्तमं न्यगादिषम्।\" (धातुपाठवृत्तौ — \"अर्हति पूज्यो भवतीत्यर्हः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "In Bhagavad Gītā 2.17, Kṛṣṇa says no one is able/worthy (arhati) to bring about the destruction of the imperishable soul; in the Bhāgavatam, arhattama refers to the most worshipful (arhati) saints."
    },
    "derived_words": [
      {
        "word": "अर्हः",
        "meaning": "worthy / deserving / Lord Indra"
      },
      {
        "word": "अर्हत्",
        "meaning": "venerable / liberated saint"
      },
      {
        "word": "अनर्हः",
        "meaning": "unworthy"
      },
      {
        "word": "महार्हः",
        "meaning": "priceless / very valuable"
      }
    ]
  },
  {
    "row": 30,
    "front": "अव",
    "front_clean": "अव",
    "artha_sa_hint": "पालने (प्रीति-तप्ति-कान्ति-श्रुति-स्वाम्यर्थ-याचन-क्रियेच्छा-दीप्ति-वाम्यालिङ्गन-हिंसा-दान-भाग-वृद्धिषु)",
    "lat_hint": "अवति",
    "example": {
      "quote_html": "\"य एक ईशो जगदात्मलीलया सृजत्यवत्यत्ति न तत्र सज्जते।\" (श्रीमद्भागवतम् १.१०.२४) तथा च भागवते १०.२.४१ — \"दिशः प्रसेदुर्गगनं निर्मलं... मङ्गलाय चावतीर्णस्य...\" तथा च बृहदारण्यकोपनिषदि / शान्तिपाठेषु — \"सह नाववतु। सह नौ भुनक्तु।\" (धातुपाठवृत्तौ — \"अवति रक्षति सर्वमिति ओम् / अविता\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "In Śrīmad Bhāgavatam 1.10.24, the Supreme Lord creates, protects (avati), and withdraws the universe by His own pastime; and in the Upaniṣadic peace invocation: \"May He protect (avatu - लोड्लकारः) us both together.\""
    },
    "derived_words": [
      {
        "word": "ओम्",
        "meaning": "अवम्"
      },
      {
        "word": "अवनिः",
        "meaning": "the Earth"
      },
      {
        "word": "अवतारः",
        "meaning": "divine descent for protection"
      },
      {
        "word": "अविः",
        "meaning": "sheep / the Sun / protector"
      },
      {
        "word": "अवतिः / ऊतिः",
        "meaning": "divine protection / aid"
      }
    ]
  },
  {
    "row": 31,
    "front": "अवधीर",
    "front_clean": "अवधीर",
    "artha_sa_hint": "अवज्ञायाम्",
    "lat_hint": "अवधीरयति",
    "example": {
      "quote_html": "\"हितं पथ्यं च वचनं योऽवधीरयति प्रभोः\" (वाल्मीकिरामायणे युद्धकाण्डे ६.१६ — विभीषणवाक्यप्रसङ्गे) तथा च श्रीमद्भागवते ३.१६.५ — \"ये मद्वचोऽवधीर्यैवं...\" एवं महाभारते उद्योगपर्वणि ५.१२४ — \"सुहृदां वचनं पथ्यमवधीर्य सुयोधनः।\" (धातुपाठवृत्तौ — \"अनादरं करोति तिरस्करोतीत्यवधीरयति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mahābhārata",
      "translation": "Duryodhana and Rāvaṇa came to ruin after disregarding or disrespecting (avadhīrya / avadhīrayati) the salutary counsel of their well-wishers."
    },
    "derived_words": [
      {
        "word": "अवधीरणा / अवधीरणम्",
        "meaning": "disrespect / scorn / rejection"
      },
      {
        "word": "अवधीरितः",
        "meaning": "disregarded / spurned"
      }
    ]
  },
  {
    "row": 32,
    "front": "अश",
    "front_clean": "अश",
    "artha_sa_hint": "भोजने",
    "lat_hint": "अश्नाति",
    "example": {
      "quote_html": "\"पत्रं पुष्पं फलं तोयं यो मे भक्त्या प्रयच्छति। तदहं भक्त्युपहृतमश्नामि प्रयतात्मनः॥\" (श्रीमद्भगवद्गीता ९.२६) तथा च गीतायाम् ३.१३ — \"यज्ञशिष्टाशिनः सन्तो मुच्यन्ते सर्वकिल्बिषैः।\" तथा च श्रीमद्भागवते ५.५.३ — \"महतां बहुमानो... नाश्नीयात्...\" एवं मुण्डकोपनिषदि ३.१.१ — \"अनश्नन्नन्यो अभिचाकशीति।\" (धातुपाठवृत्तौ — \"अश्नाति भुङ्क्ते इति अशनम्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "In Bhagavad Gītā 9.26, the Lord says He eats/accepts (aśnāmi) the leaf, flower, fruit, or water offered with devotion by a pure-hearted soul; in Gītā 3.13, those who eat (aśinaḥ) the remnants of sacrifice are freed from all sins."
    },
    "derived_words": [
      {
        "word": "अशनम्",
        "meaning": "food / meal"
      },
      {
        "word": "प्राशितम् / अन्नप्राशनम्",
        "meaning": "first feeding of solid food ceremony"
      },
      {
        "word": "अनशनम्",
        "meaning": "fasting"
      },
      {
        "word": "हुताशनः",
        "meaning": "Agni — consumer of oblations"
      },
      {
        "word": "उपांशु / अशनाया",
        "meaning": "hunger"
      }
    ]
  },
  {
    "row": 33,
    "front": "अशूङ्",
    "front_clean": "अशूङ्",
    "artha_sa_hint": "व्याप्तौ (सङ्घाते च)",
    "lat_hint": "अश्नुते",
    "example": {
      "quote_html": "\"इन्द्रियार्थान्विमूढात्मा मिथ्याचारः स उच्यते... असक्तो ह्याचरन्कर्म परमाप्नोति पूरुषः\" इत्यस्य प्रकरणात् परं श्रीमद्भगवद्गीतायाम् ३.४ — \"न कर्मणामनारम्भान्नैष्कर्म्यं पुरुषोऽश्नुते।\" तथा च गीतायाम् ५.२१ — \"स ब्रह्मयोगयुक्तात्मा सुखमक्षयमश्नुते।\" तथा च श्रीमद्भागवते १.२.१० — \"कामस्य नेन्द्रियप्रीतिर्लाभो जीवेत यावता...\" एवं तैत्तिरीयोपनिषदि २.१.१ — \"सोऽश्नुते सर्वान् कामान् सह ब्रह्मणा विपश्चिता।\" (धातुपाठवृत्तौ — \"अश्नुते व्याप्नोति प्राप्नोति च\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "In Bhagavad Gītā 3.4, a person does not attain/obtain (aśnute) freedom from reaction merely by abstaining from work; and in Gītā 5.21, one whose self is united in yoga with Brahman attains/enjoys (aśnute) imperishable happiness."
    },
    "derived_words": [
      {
        "word": "अंशुः / अश्नः",
        "meaning": "all-pervading"
      },
      {
        "word": "अशनिः",
        "meaning": "Indra's thunderbolt — that which pervades the sky"
      },
      {
        "word": "व्याप्तिः / अष्टी",
        "meaning": "pervasion / reach"
      }
    ]
  },
  {
    "row": 34,
    "front": "अस",
    "front_clean": "अस",
    "artha_sa_hint": "गतौ दीप्त्यादानयोश्च",
    "lat_hint": "असति / असते",
    "example": {
      "quote_html": "\"असति गच्छति दीप्यते आदत्ते वा इति असिः (खड्गः)\" (धातुपाठवृत्तौ / उणादिसूत्रवृत्तौ) तथा च श्रीमद्भगवद्गीतायाम् १५.३ — \"असङ्गशस्त्रेण दृढेन छित्त्वा...\" एवं श्रीमद्भागवते १०.४.९ — \"खड्गं चर्म च संगृह्य... असिनाऽच्छिनत्\" तथा च वाल्मीकिरामायणे ३.४४.१७ — \"चन्द्रहासमसिं श्रेष्ठम्\" (माधवीयधातुवृत्तौ — \"भ्वादिः उभयपदी; असति असते\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa",
      "translation": "While finite forms of this 1st-class root (asati / asate) are chiefly preserved in grammatical commentaries (Dhātuvṛtti), the classical noun asi (sword — that which flashes/shines, moves swiftly, or takes life) in the Rāmāyaṇa and Śrīmad Bhāgavatam (10.4.9) is derived directly from it."
    },
    "derived_words": [
      {
        "word": "असिः",
        "meaning": "sword — that which shines and moves swiftly"
      },
      {
        "word": "असिपत्रवनम्",
        "meaning": "the forest of sword-leaved trees"
      }
    ]
  },
  {
    "row": 35,
    "front": "अस - 2",
    "front_clean": "अस",
    "artha_sa_hint": "भुवि (सत्तायामित्यर्थः)",
    "lat_hint": "अस्ति",
    "example": {
      "quote_html": "\"नासतो विद्यते भावो नाभावो विद्यते सतः।\" (श्रीमद्भगवद्गीता २.१६ — 'अस्' धातोः शतृप्रत्ययेन 'सत्' रूपम्) तथा च गीतायाम् ७.७ — \"मत्तः परतरं नान्यत्किञ्चिदस्ति धनञ्जय।\" तथा च गीतायाम् १०.१९ — \"नान्तोऽस्ति मम दिव्यानां विभूतीनां परन्तप।\" तथा च श्रीमद्भागवते १०.१४.१८ — \"अस्त्येव मे सर्वमपि...\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam",
      "translation": "In Bhagavad Gītā 7.7, Lord Kṛṣṇa declares: \"O Dhanañjaya, there is/exists (asti) nothing whatsoever higher than Me\"; and in Gītā 2.16, sat (that which exists eternally) is the present participle of as."
    },
    "derived_words": [
      {
        "word": "सत्",
        "meaning": "being / eternal truth / good"
      },
      {
        "word": "सत्यम्",
        "meaning": "truth / reality"
      },
      {
        "word": "सत्त्वम्",
        "meaning": "goodness / existence / essence"
      },
      {
        "word": "सती",
        "meaning": "chaste woman / Goddess Satī"
      },
      {
        "word": "असत्",
        "meaning": "non-existent / temporary"
      },
      {
        "word": "अस्ति",
        "meaning": "existence"
      }
    ]
  },
  {
    "row": 36,
    "front": "असु",
    "front_clean": "असु",
    "artha_sa_hint": "क्षेपणे",
    "lat_hint": "अस्यति",
    "example": {
      "quote_html": "\"क्लैब्यं मा स्म गमः पार्थ नैतत्त्वय्युपपद्यते। क्षुद्रं हृदयदौर्बल्यं त्यक्त्वोत्तिष्ठ परन्तप॥\" इत्यस्य समनन्तरं श्रीमद्भगवद्गीतायाम् ६.२४ — \"सङ्कल्पप्रभवान्कामांस्त्यक्त्वा सर्वानशेषतः...\" एवं गीतायाम् ३.३० — \"मयि सर्वाणि कर्माणि संन्यस्याध्यात्मचेतसा।\" तथा च गीतायाम् १८.२ — \"काम्यानां कर्मणां न्यासं संन्यासं कवयो विदुः।\" तथा च श्रीमद्भागवते १.१५.१५ — \"गाण्डीवं धनुरास्यत्...\" एवं भागवते ३.१९.१३ — \"गदां... प्रास्यत\" (धातुपाठवृत्तौ — \"अस्यति क्षिपतीति अस्त्रम् / संन्यस्यति सम्यक् निक्षिपति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "Preceded by sam + ni, this root forms sannyasyati / sannyāsa (to cast off / lay down completely) in Bhagavad Gītā 3.30 (\"Surrendering/casting sannyasya all your works unto Me\"); and from asyati (throws/launches) comes astra (missile weapon)."
    },
    "derived_words": [
      {
        "word": "अस्त्रम्",
        "meaning": "missile weapon"
      },
      {
        "word": "संन्यासः",
        "meaning": "renunciation / laying down"
      },
      {
        "word": "न्यासः",
        "meaning": "trust / sacred placement"
      },
      {
        "word": "व्यासः",
        "meaning": "Vedavyāsa — compiler/arranger of the Vedas"
      },
      {
        "word": "समासः",
        "meaning": "compound word"
      },
      {
        "word": "असुः",
        "meaning": "vital breath / life"
      },
      {
        "word": "असुरः",
        "meaning": "demon — revelling in vital force or cast out"
      },
      {
        "word": "निरस्तः",
        "meaning": "cast out / refuted"
      }
    ]
  },
  {
    "row": 37,
    "front": "अहि",
    "front_clean": "अहि",
    "artha_sa_hint": "गतौ",
    "lat_hint": "अंहते",
    "example": {
      "quote_html": "\"अंहते गच्छतीति अंहिः (पादः) / अंहो (पापम्)\" (धातुपाठवृत्तौ) तथा च श्रीमद्भागवते १०.३१.७ (गोपीगीतम्) — \"प्रणतदेहिनां पापकर्षनम्... शमदमांहसाम्\" तथा च भागवते ६.२.१५ — \"अज्ञानादथवा ज्ञानादुत्तमश्लोकनाम यत्। सङ्कीर्तितमघं पुंसो दहेदेधो यथानलः॥\" (तथा च भागवते १.५.३५ — \"अंहो हरः\") तथा च वाल्मीकिरामायणे २.४२.११ — \"व्यपनेष्यति ते दुःखमंहः सर्वं च राघवः।\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Dhātupāṭha-vṛtti",
      "translation": "Taking the num-āgama because of its i-marker (idit), ahi forms aṁhate (moves/goes); from it is derived aṁhas (sin/distress/transgression — that which overtakes a person or makes one stray), frequently seen in the Śrīmad Bhāgavatam and Rāmāyaṇa."
    },
    "derived_words": [
      {
        "word": "अहिः",
        "meaning": "snake / Vṛtrāsura"
      },
      {
        "word": "अंहः",
        "meaning": "sin / distress"
      },
      {
        "word": "अङ्घ्रिः",
        "meaning": "foot"
      }
    ]
  },
  {
    "row": 38,
    "front": "आङ् + क्रन्द",
    "front_clean": "आङ् + क्रन्द",
    "artha_sa_hint": "क्रन्दनसातत्ये",
    "lat_hint": "आक्रन्दयति",
    "example": {
      "quote_html": "\"साक्रन्दयदनाथवत् कुररीव भृणातुरम्।\" (महाभारते स्त्रीपर्वणि ११.१६ / महाभारते १.१४६ — \"आक्रन्दन्तीं वने दीनाम्\") तथा च श्रीमद्भागवते १०.४.३० — \"आक्रन्दन्त्यः सुतहताः...\" एवं भागवते १.७.४१ — \"द्रौपदी... आक्रन्दमाना कुररीव विग्नचित्ता\" तथा च वाल्मीकिरामायणे ३.५२.५ — \"आक्रन्दमानां बहुशः सीतां हरति रावणः।\" (धातुपाठवृत्तौ — \"भृशं निरन्तरं वा रोदिति आक्रन्दयति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mahābhārata",
      "translation": "In the Rāmāyaṇa and Śrīmad Bhāgavatam, Sītā and Draupadī cry out continuously for help (ākrandamānām / ākrandayati) in deep distress like a weeping osprey (kurarī)."
    },
    "derived_words": [
      {
        "word": "आक्रन्दः",
        "meaning": "continuous weeping / loud lamentation / a friend or ally king who answers a cry for help in Kauṭilya's Arthaśāstra"
      },
      {
        "word": "आक्रन्दनम्",
        "meaning": "crying out"
      }
    ]
  },
  {
    "row": 39,
    "front": "आङ् + शसि",
    "front_clean": "आङ् + शसि",
    "artha_sa_hint": "इच्छायाम्",
    "lat_hint": "आशंसते",
    "example": {
      "quote_html": "\"आशंसेऽद्य जयं पार्थे ध्रुवं युद्धे सवासवे।\" (महाभारते उद्योगपर्वणि ५.१३५.२८) तथा च वाल्मीकिरामायणे ५.३७.७ — \"आशंसे सौम्य संग्रामे जयं रामस्य राघवे।\" तथा च श्रीमद्भागवते ३.१५.२४ — \"न नाकपृष्ठं न च पारमेष्ठ्यं... आशंसते\" (धातुपाठवृत्तौ — \"आङ्पूर्वः शसिः इच्छायां भ्वादिः आत्मनेपदी; इदित्त्वान्नुम् — आशंसते\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mahābhārata",
      "translation": "Because the root śas[i] has an i-marker (idit), it inserts a nasal to form āśaṁsate; in the Rāmāyaṇa and Mahābhārata, Kuntī and Sītā declare: \"I firmly hope for/expect (āśaṁse) Rāma's / Arjuna's victory in battle.\""
    },
    "derived_words": [
      {
        "word": "आशंसा",
        "meaning": "hope / expectation / wish"
      },
      {
        "word": "आशंसितः",
        "meaning": "hoped for / desired"
      }
    ]
  },
  {
    "row": 40,
    "front": "आङ् + शासु",
    "front_clean": "आङ् + शासु",
    "artha_sa_hint": "इच्छायाम्",
    "lat_hint": "आशास्ते",
    "example": {
      "quote_html": "\"न कामयेऽहं गतिमीश्वरात्पराम् अष्टर्द्धियुक्तामपुनर्भवं वा। आर्तिं प्रपद्येऽखिलदेहभाजामन्तःस्थितो येन भवन्त्यदुःखाः॥\" इत्यस्य प्रकरणात् श्रीमद्भागवते ९.२१.१२ तथा १०.८३.४१ — \"तस्यां वयं... नाशास्महेऽन्यद्भगवन् पदारविन्दात्\" तथा च भागवते ४.२०.२९ — \"नाशासते तत्पादमूलम्...\" एवं महाभारते वनपर्वणि ३.२९७.६२ — \"अमृतत्वमिव प्रेत्य राज्यादाशास्ते जीवितं वरम्।\" (धातुपाठवृत्तौ — \"आङ्पूर्वः शासुः अदादिः आत्मनेपदी — आशास्ते, आशासाते, आशासते\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Dhātupāṭha-vṛtti",
      "translation": "Belonging to the 2nd class (Adādi) in Ātmanepada, ā + śās drops its vowel widening in weak forms to give āśāste (3rd sg.) and āśāsmahe (1st pl.); in Śrīmad Bhāgavatam 10.83.41, the queens of Dvārakā say: \"We do not desire (nāśāsmahe) anything other than the lotus feet of the Lord.\""
    },
    "derived_words": [
      {
        "word": "आशा",
        "meaning": "hope / desire"
      },
      {
        "word": "आशीः / आशीर्वादः",
        "meaning": "blessing / benediction — āśiṣ"
      },
      {
        "word": "निराशा",
        "meaning": "hopelessness / despair"
      }
    ]
  },
  {
    "row": 41,
    "front": "आङ् + षद",
    "front_clean": "आङ् + षद",
    "artha_sa_hint": "प्राप्तौ",
    "lat_hint": "आसादयति (युजादित्वादात्मनेपदमपि — आसादयते)",
    "example": {
      "quote_html": "\"मामासाद्य पुनर्जन्म न विद्यते...\" (तुलनीयम् — गीता ८.१५ \"मामुपेत्य पुनर्जन्म\") तथा च वाल्मीकिरामायणे ५.१.१९८ — \"आसाद्य लङ्कां नगरीं समृद्धाम्...\" तथा च श्रीमद्भागवते १०.४७.१२ — \"यमासाद्य भवान्...\" एवं महाभारते उद्योगपर्वणि ५.७०.४५ — \"आसादयति वै नित्यं यः प्राज्ञान्...\" (माधवीयधातुवृत्तौ — \"षत्वोपदेशादाङि सत्वम्; युजादिः — आसादयति / आसादयते\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mahābhārata",
      "translation": "In the Rāmāyaṇa (Sundarakāṇḍa) and Śrīmad Bhāgavatam, Hanumān reaches/attains (āsādya / āsādayati) the prosperous city of Laṅkā after crossing the ocean."
    },
    "derived_words": [
      {
        "word": "आसादनम्",
        "meaning": "reaching / obtaining / encountering"
      },
      {
        "word": "आसादितः",
        "meaning": "reached / overtaken / obtained"
      }
    ]
  },
  {
    "row": 42,
    "front": "आछि",
    "front_clean": "आछि",
    "artha_sa_hint": "आयामे",
    "lat_hint": "आञ्छति",
    "example": {
      "quote_html": "\"आञ्छति विस्तारयति रज्जुम्\" (माधवीयधातुवृत्तौ — \"इदित्त्वान्नुम्, छत्वम्; आयामो दैर्घ्यं विस्तारो वा — आञ्छति\") तथा च सुश्रुतसंहितायाम् (चिकित्सास्थाने ३.१७ — भग्नचिकित्सायाम्) — \"अवनामितमुन्नमयेदुन्नमितमवनामयेदाञ्छेदतिक्षिप्तम्...\" तथा च महाभारते ४.१३.२२ — \"बाहून् प्राञ्छयते वीरः...\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti · Dhātuvṛtti",
      "translation": "Because the root āch[i] has an i-marker (idit), it takes the nasal augment num to form āñchati (stretches/lengthens); in Āyurvedic orthopedics (Suśruta Saṁhitā), a displaced bone fracture is treated by traction/pulling (āñchet - विधिलिङ्)."
    },
    "derived_words": [
      {
        "word": "आञ्छनम्",
        "meaning": "Stretching, drawing, or pulling (आञ्छ् + ल्युट्)"
      },
      {
        "word": "आञ्छितः",
        "meaning": "Stretched out, extended, or regulated (आञ्छ् + क्त)"
      },
      {
        "word": "आयामः",
        "meaning": "Expansion, length, restraint, or breath-control as in Prāṇāyāma (semantically linked via the Dhātupāṭha gloss āyāme, derived from आ + यम्)"
      }
    ]
  },
  {
    "row": 43,
    "front": "आन्दोल",
    "front_clean": "आन्दोल",
    "artha_sa_hint": "चालने",
    "lat_hint": "आन्दोलयति",
    "example": {
      "quote_html": "\"प्रेङ्खान्दोलनलीलया वनमाली विभाति\" (वैष्णवकाव्येषु / दोलोत्सवप्रसङ्गे) तथा च श्रीमद्भागवते १०.११.७ — \"गोपीभिः... प्रेङ्खयान्दोलयन्तीभिः\" (धातुपाठवृत्तौ — \"कथादिः नामधातुः; दोलया चालने — आन्दोलयति; आन्दोलः = दोला\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "In devotional literature and the Dola-utsava swing festival, the Gopīs gently rock and swing (āndolayati / āndolana) young Kṛṣṇa on a swing."
    },
    "derived_words": [
      {
        "word": "आन्दोलनम्",
        "meaning": "swinging / oscillating / a major social or political movemnt"
      },
      {
        "word": "आन्दोलः",
        "meaning": "a swing / tremor / vibration"
      },
      {
        "word": "आन्दोलितः",
        "meaning": "swung / shaken / agitated / deeply moved"
      },
      {
        "word": "आन्दोलकः",
        "meaning": "one who swings / an agitator or instigator of a movement"
      },
      {
        "word": "आन्दोलिका",
        "meaning": "a litter / palanquin / small swing"
      },
      {
        "word": "प्रान्दोलितः",
        "meaning": "violently shaken / swaying back and forth"
      }
    ]
  },
  {
    "row": 44,
    "front": "आप्लृ",
    "front_clean": "आप्लृ",
    "artha_sa_hint": "लम्भने",
    "lat_hint": "आपयति / आपयते (युजादिः)",
    "example": {
      "quote_html": "\"कामान् आपयते कामी...\" (माधवीयधातुवृत्तौ — \"आप्लृ लम्भने चुरादिः युजादिः; लम्भनं प्राप्तिः — आपयति / आपयते\") तथा च श्रीमद्भागवते १०.४७.४७ — \"प्रापयन्त्यञ्जसा पदम्\" तथा च महाभारते १२.२०१.११ — \"सुखमापयते प्राज्ञः...\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Mādhavīya Dhātuvṛtti",
      "translation": "Belonging to the 10th class (Curādi, yuj-ādi), this root forms āpayati or āpayate directly in the sense of obtaining or causing one to attain (lambhana); the wise obtain (āpayate) happiness and the supreme abode."
    },
    "derived_words": [
      {
        "word": "आपणः",
        "meaning": "a market / shop / trade — where goods are obtained and exchanged"
      },
      {
        "word": "आपणिकः",
        "meaning": "a merchant / shopkeeper — taddhita derivative from आपण"
      },
      {
        "word": "प्रापणम्",
        "meaning": "causing to reach / procuring / conveying / leading to"
      },
      {
        "word": "प्रापणीयः",
        "meaning": "that which is to be procured or reached"
      },
      {
        "word": "अवापनम्",
        "meaning": "causing to obtain / acquiring"
      },
      {
        "word": "व्यापनम्",
        "meaning": "causing to pervade / spreading throughout"
      }
    ]
  },
  {
    "row": 45,
    "front": "आप्लृ - 2",
    "front_clean": "आप्लृ",
    "artha_sa_hint": "व्याप्तौ",
    "lat_hint": "आप्नोति",
    "example": {
      "quote_html": "\"श्रद्धावाँल्लभते ज्ञानं तत्परः संयतेन्द्रियः। ज्ञानं लब्ध्वा परां शान्तिमचिरेणाधिगच्छति॥\" इत्यस्य प्रकरणात् श्रीमद्भगवद्गीतायाम् ३.१९ — \"असक्तो ह्याचरन्कर्म परमाप्नोति पूरुषः।\" तथा च गीतायाम् ६.४० — \"ततो याति परां गतिम् / कश्चिन्मां वेत्ति तत्त्वतः... मामाप्नोति\" (७.१९ / ८.१५) तथा च श्रीमद्भागवते १.२.६ — \"ययात्मा सुप्रसीदति... भक्तिरधोक्षजे... व्याप्नोति\" तथा च श्रीविष्णुसहस्रनाम्नि (श्लो. ५४) — \"व्यापी नैकात्म नैककर्मकृत्।\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Śrī Viṣṇu Sahasranāma",
      "translation": "In Bhagavad Gītā 3.19, by performing duty without attachment, a person attains (āpnoti) the Supreme; and with the prefix vi (vyāpnoti), it means to pervade the entire universe, giving Lord Viṣṇu's name Vyāpī."
    },
    "derived_words": [
      {
        "word": "आप्तः",
        "meaning": "trustworthy authority / realized sage / close relative"
      },
      {
        "word": "आप्तिः",
        "meaning": "acquisition / attainment / connection"
      },
      {
        "word": "प्राप्तिः",
        "meaning": "gain / arrival / attainment / the Siddhi of reaching anywhere"
      },
      {
        "word": "व्याप्तिः",
        "meaning": "pervasion / omnipresence / invariable concomitance in Nyāya logic"
      },
      {
        "word": "व्यापकः",
        "meaning": "all-pervading / universal / comprehensive"
      },
      {
        "word": "पर्याप्तः",
        "meaning": "sufficient / enough / complete / adequate"
      },
      {
        "word": "समाप्तिः",
        "meaning": "completion / conclusion / end"
      },
      {
        "word": "अवाप्तिः",
        "meaning": "obtaining / attaining / realization"
      },
      {
        "word": "प्राप्तः",
        "meaning": "obtained / reached / arrived"
      }
    ]
  },
  {
    "row": 46,
    "front": "आस",
    "front_clean": "आस",
    "artha_sa_hint": "उपवेशने विद्यमानतायां च",
    "lat_hint": "आस्ते",
    "example": {
      "quote_html": "\"तत्रैकाग्रं मनः कृत्वा यतचित्तेन्द्रियक्रियः। उपविश्यासने युञ्ज्याद्योगमात्मविशुद्धये॥\" (श्रीमद्भगवद्गीता ६.१२) तथा च गीतायाम् ३.६ — \"कर्मेन्द्रियाणि संयम्य य आस्ते मनसा स्मरन्।\" तथा च गीतायाम् ९.१९ — \"सदसच्चाहमर्जुन... उदासीनवदासीनम्\" (९.९) तथा च श्रीमद्भागवते १०.१४.३६ — \"आस्तेऽद्य राजन्...\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam",
      "translation": "In Bhagavad Gītā 3.6, one who restrains the organs of action but sits/remains (āste) mentally dwelling on sense objects is a pretender; and in Gītā 6.12, the yogī sits on a seat (āsane — derived from āste)."
    },
    "derived_words": [
      {
        "word": "आसनम्",
        "meaning": "seat / yogic posture / sitting / dwelling"
      },
      {
        "word": "उपासना",
        "meaning": "worship / meditation / devotion — literally \"sitting near\""
      },
      {
        "word": "उपासकः",
        "meaning": "worshipper / devotee / practitioner"
      },
      {
        "word": "उपास्यः",
        "meaning": "worthy of worship / the deity meditated upon"
      },
      {
        "word": "उदासीनः",
        "meaning": "indifferent / neutral / stoic / detached — literally \"sitting apart\""
      },
      {
        "word": "आसीनः",
        "meaning": "seated / sitting down"
      },
      {
        "word": "अध्यासः",
        "meaning": "superimposition / false attribution in Advaita Vedānta"
      },
      {
        "word": "पर्युपासनम्",
        "meaning": "attending upon / honoring / service"
      },
      {
        "word": "आसिका",
        "meaning": "the act or turn of sitting"
      }
    ]
  },
  {
    "row": 47,
    "front": "इ",
    "front_clean": "इ",
    "artha_sa_hint": "गतौ",
    "lat_hint": "अयति",
    "example": {
      "quote_html": "\"उदयति हि शशाङ्कः कामिनीगण्डपाण्डुः\" (सुभाषितेषु) तथा च श्रीमद्भागवते १०.२०.४६ — \"उदयन् सविता...\" तथा च वाल्मीकिरामायणे २.६३.१५ — \"सूर्यश्चास्तमयन्...\" (धातुपाठवृत्तौ — \"भ्वादिः परस्मैपदी शब्विकरणः; एचोऽयवायावः — अयति, अयतः, अयन्ति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Dhātupāṭha-vṛtti",
      "translation": "Because this इ belongs to the 1st class (Bhvādi), it takes the śap suffix (अ), turning इ into ए (by guṇa) and then अय् (by ayavāyāvaḥ) to give अयति (ayati); with the prefix ud, it forms udayati (rises/goes up, as the sun or moon)."
    },
    "derived_words": [
      {
        "word": "अयनम्",
        "meaning": "path / course / going / solstice, as in Uttarāyaṇa and Dakṣiṇāyana"
      },
      {
        "word": "नारायणः",
        "meaning": "Nārāyaṇa — Lord Viṣṇu, whose abode/path is the cosmic waters or the refuge of all beings"
      },
      {
        "word": "रामायणम्",
        "meaning": "Rāmāyaṇa — the journey/course of Rāma"
      },
      {
        "word": "अयः",
        "meaning": "going / moving / good fortune"
      },
      {
        "word": "पलायनम्",
        "meaning": "fleeing / running away / escape — from परा + अय्/इ, where र changes to ल"
      },
      {
        "word": "परायणम्",
        "meaning": "chief refuge / highest goal / wholly devoted to, as in विष्णुपरायण"
      }
    ]
  },
  {
    "row": 48,
    "front": "इक्",
    "front_clean": "इक्",
    "artha_sa_hint": "स्मरणे",
    "lat_hint": "एति (प्रायः 'अधि' उपसर्गपूर्वकः — अध्येति)",
    "example": {
      "quote_html": "\"मातुः अध्येति\" (काशिकावृत्तौ २.३.५२ — 'अधीगर्थदयेशां कर्मणि' इति सूत्रे — मातुः स्मरणं करोतीत्यर्थः) तथा च महाभारते ३.२.१५ — \"सम्यगध्येति यः शास्त्रम्...\" तथा च श्रीमद्भागवते ११.२६.२६ — \"असदध्ययनं मुक्त्वा...\" (माधवीयधातुवृत्तौ — \"इक् स्मरणे अदादिः परस्मैपदी; कित्त्वमनुबन्धः — एति, इतः, यन्ति; अध्येति = स्मरति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Mādhavīya Dhātuvṛtti",
      "translation": "Used classically in Pāṇini's Aṣṭādhyāyī (2.3.52 adhīgarthadayeśāṁ karmaṇi), this 2nd-class Parasmaipada root with adhi (adhyeti) means to remember wistfully (taking the genitive case of the person remembered, e.g., mātuḥ adhyeti — \"he remembers his mother\")."
    },
    "derived_words": [
      {
        "word": "अध्ययनम्",
        "meaning": "remembrance / recollection / thinking of"
      },
      {
        "word": "अधीतम्",
        "meaning": "remembered / recollected / called to mind"
      },
      {
        "word": "अध्येता",
        "meaning": "one who remembers or recollects"
      },
      {
        "word": "अधीतिः",
        "meaning": "recollection / memory / reflection"
      },
      {
        "word": "अध्येतव्यम्",
        "meaning": "worthy of being remembered / to be borne in mind"
      }
    ]
  },
  {
    "row": 49,
    "front": "इङ्",
    "front_clean": "इङ्",
    "artha_sa_hint": "अध्ययने",
    "lat_hint": "अधीते (नित्यम् 'अधि' उपसर्गपूर्वकः)",
    "example": {
      "quote_html": "\"अध्येष्यते च य इमं धर्म्यं संवादमावयोः। ज्ञानयज्ञेन तेनाहम् इष्टः स्यामिति मे मतिः॥\" (श्रीमद्भगवद्गीता १८.७० - लृट्लकारः 'अध्येष्यते') तथा च छान्दोग्योपनिषदि ७.१.२ — \"सोऽहं भगवो मन्त्रविदेवास्मि नात्मवित्... यदधीते...\" तथा च श्रीमद्भागवते १.४.२० — \"इतिहासपुराणं च पञ्चमं वेदानां वेदम् अधीयते\" (धातुपाठवृत्तौ — \"इङ् अध्ययने अदादिः आत्मनेपदी नित्यमधिपूर्वः — अधीते, अधीयाते, अधीयते\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "Always preceded by the prefix adhi, this 2nd-class Ātmanepada root forms अधीते (adhīte - studies/recites); in Bhagavad Gītā 18.70, Lord Kṛṣṇa declares that whoever studies (adhyeṣyate) His sacred dialogue with Arjuna worships Him through the sacrifice of knowledge."
    },
    "derived_words": [
      {
        "word": "अध्ययनम्",
        "meaning": "study / learning / reading of sacred texts"
      },
      {
        "word": "अध्यायः",
        "meaning": "chapter / lesson / section of a text, like the 18 Adhyāyas of the Gītā"
      },
      {
        "word": "स्वाध्यायः",
        "meaning": "self-study / Vedic recitation / personal reflection"
      },
      {
        "word": "अध्यापकः",
        "meaning": "teacher / professor / instructor — causative derivative from अध्यापयति"
      },
      {
        "word": "अध्यापनम्",
        "meaning": "teaching / instruction / lecturing"
      },
      {
        "word": "अध्येता",
        "meaning": "student / learner / reader"
      },
      {
        "word": "अधीती",
        "meaning": "a learned scholar who has mastered the texts"
      }
    ]
  },
  {
    "row": 50,
    "front": "इण्",
    "front_clean": "इण्",
    "artha_sa_hint": "गतौ",
    "lat_hint": "एति",
    "example": {
      "quote_html": "\"यं यं वापि स्मरन्भावं त्यजत्यन्ते कलेवरम् । तं तमेवैति कौन्तेय सदा तद्भ‍ावभावित:॥\" (श्रीमद्भगवद्गीता ८.६) तथा च गीतायाम् ४.९ — \"त्यक्त्वा देहं पुनर्जन्म नैति मामेति सोऽर्जुन।\" तथा च गीतायाम् ११.५४ — \"भक्त्या त्वनन्यया शक्य अहमेवंविधोऽर्जुन। ज्ञातुं द्रष्टुं च तत्त्वेन प्रवेष्टुं च परन्तप॥\" एवं ११.५५ — \"मत्कर्मकृन्मत्परमो मद्भक्तः सङ्गवर्जितः। निर्वैरः सर्वभूतेषु यः स मामेति पाण्डव॥\" तथा च श्रीमद्भागवते १०.८७.३८ — \"तरव इव जीवन्ति... ये न यन्ति...\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam",
      "translation": "One of the most frequent verbs in the Bhagavad Gītā (4.9, 8.6, 11.55), the 2nd-class root इण् takes guṇa in singular active forms (एति, एषि, एमि) and drops the vowel to य् before vowel endings in plural (यन्ति); Kṛṣṇa promises: \"He does not go (na eti) to rebirth, he comes (eti) to Me, O Arjuna.\""
    },
    "derived_words": [
      {
        "word": "उदयः",
        "meaning": "rising of the sun / emergence / prosperity / success — उत् + इ + अच्"
      },
      {
        "word": "अस्तमयः",
        "meaning": "setting of the sun / decline / disappearance"
      },
      {
        "word": "प्रत्ययः",
        "meaning": "trust / conviction / cognition / grammatical suffix — प्रति + इ + अच्"
      },
      {
        "word": "अन्वयः",
        "meaning": "lineage / family / logical connection of words — अनु + इ + अच्"
      },
      {
        "word": "समयः",
        "meaning": "time / season / agreement / opportunity — सम् + इ + अच्"
      },
      {
        "word": "समितिः",
        "meaning": "assembly / council / committee / battle — सम् + इ + क्तिन्"
      },
      {
        "word": "समवायः",
        "meaning": "inherence in Vaiśeṣika philosophy / multitude / union — सम् + अव + इ + घञ्"
      },
      {
        "word": "उपायः",
        "meaning": "means / way / strategy / remedy — उप + इ + घञ्"
      },
      {
        "word": "अपायः",
        "meaning": "danger / loss / destruction / departure — अप + इ + घञ्"
      },
      {
        "word": "अतीतः",
        "meaning": "past / gone beyond / transcended, as in गुणातीतः — अति + इ + क्त"
      },
      {
        "word": "प्रेतः",
        "meaning": "departed spirit / dead — प्र + इ + क्त"
      },
      {
        "word": "इतिः",
        "meaning": "going / motion / plague or calamity, as in the six Ītis of agriculture"
      }
    ]
  },
  {
    "row": 51,
    "front": "इख",
    "front_clean": "इख",
    "artha_sa_hint": "गतौ",
    "lat_hint": "एखति",
    "example": {
      "quote_html": "\"एखति प्रेखति मन्दं मन्दं मारुतः\" (माधवीयधातुवृत्तौ — \"इख गतौ भ्वादिः; गुणे कृते — एखति; प्रपूर्वः — प्रेखति\") तथा च श्रीमद्भागवते १०.११.७ — \"प्रेङ्खयान्दोलयन्तीभिः\" (एखति/इङ्खति चलता इति प्रेङ्खा) तथा च वाल्मीकिरामायणे ५.९.१४ — \"प्रेङ्खन्तीमिव मारुतात्\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
      "translation": "Taking guṇa in the 1st class (Bhvādi), इख becomes एखति (ekhati - moves/glides); preceded by pra, it forms prekhati (sways/rocks to and fro), heard across the Rāmāyaṇa and Bhāgavatam."
    },
    "derived_words": [
      {
        "word": "एखः / इङ्खः",
        "meaning": "motion / going / gentle shaking"
      },
      {
        "word": "इङ्खणम्",
        "meaning": "moving / rocking / swaying back and forth"
      },
      {
        "word": "प्रेङ्खा",
        "meaning": "a swing / rocking hammock / wandering / dancing"
      },
      {
        "word": "प्रेङ्खणम्",
        "meaning": "swinging / oscillating / a type of one-act Sanskrit drama"
      },
      {
        "word": "प्रेङ्खितः",
        "meaning": "swung / oscillating / glittering / vibrating, e.g., waves or sidelong glances"
      },
      {
        "word": "प्रेङ्खोलितः",
        "meaning": "gently rocked or swung"
      }
    ]
  },
  {
    "row": 52,
    "front": "इगि",
    "front_clean": "इगि",
    "artha_sa_hint": "गतौ",
    "lat_hint": "इङ्गति",
    "example": {
      "quote_html": "\"यथा दीपो निवातस्थो नेङ्गते सोपमा स्मृता। योगिनो यतचित्तस्य युञ्जतो योगमात्मनः॥\" (श्रीमद्भगवद्गीता ६.१९) तथा च गीतायाम् १४.२३ — \"गुणैर्यो न विचाल्यते। गुणा वर्तन्त इत्येवं योऽवतिष्ठति नेङ्गते॥\" तथा च श्रीमद्भागवते ८.३.११ (गजेन्द्रस्तुतौ) — \"यस्येङ्गितं न विदुरात्मवतामधीशो...\" तथा च वाल्मीकिरामायणे २.१.१६ — \"आकारेणेङ्गितैर्गत्या चेष्टया भाषितेन च।\" (धातुपाठवृत्तौ — \"इदित्त्वान्नुमागमः — इङ्गति / आत्मनेपदे इङ्गते; इङ्गति चलतीति इङ्गितम्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa",
      "translation": "In Bhagavad Gītā 6.19, just as a lamp in a windless place does not flicker or move (neṅgate), such is the subdued mind of a yogī absorbed in meditation; and from iṅgati comes iṅgitam (gesture/hint/facial expression), seen in Śrīmad Bhāgavatam 8.3.11 and Vālmīki Rāmāyaṇa 2.1.16."
    },
    "derived_words": [
      {
        "word": "इङ्गितम्",
        "meaning": "gesture / facial expression / internal hint or intention"
      },
      {
        "word": "इङ्गितज्ञः",
        "meaning": "one skilled in reading subtle cues and body language"
      },
      {
        "word": "इङ्गनम्",
        "meaning": "flickering / shaking"
      },
      {
        "word": "नेङ्गनम्",
        "meaning": "steadiness"
      }
    ]
  },
  {
    "row": 53,
    "front": "इदि",
    "front_clean": "इदि",
    "artha_sa_hint": "परमैश्वर्ये",
    "lat_hint": "इन्दति",
    "example": {
      "quote_html": "\"इन्दति परमैश्वर्ययुक्तो भवतीति इन्द्रः\" (यास्कस्य निरुक्ते १०.८ / उणादिसूत्रवृत्तौ २.२८ — 'इदिः परमैश्वर्ये' इति धातोः रन्-प्रत्ययेन 'इन्द्र'-शब्दनिष्पत्तिः) तथा च श्रीमद्भगवद्गीतायाम् १०.२२ — \"देवानामस्मि वासवः। इन्द्रियाणां मनश्चास्मि भूतानामस्मि चेतना॥\" तथा च श्रीविष्णुसहस्रनाम्नि (श्लो. ८०) — \"महेन्द्रो वसुदो वसुः\" तथा च श्रीमद्भागवते ८.५.२५ — \"तदिदं भगवन् राजन् जलेन्द्रिय इवोदकम्\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Śrī Viṣṇu Sahasranāma",
      "translation": "Taking the nasal augment num because of its i-marker (idit), id[i] forms इन्दति (indati - possesses supreme sovereignty/power); from this very root are derived इन्द्रः (Indra - the sovereign king of the gods), इन्दुः (the Moon), and इन्द्रियम् (sense organ — the instrument or mark of Indra/the soul, as cited in Bhagavad Gītā 10.22)."
    },
    "derived_words": [
      {
        "word": "इन्द्रः",
        "meaning": "Lord Indra — King of the Devas / supreme ruler / chief"
      },
      {
        "word": "इन्द्रियम्",
        "meaning": "sense organ / power of Indra"
      },
      {
        "word": "इन्दुः",
        "meaning": "the Moon / drop of Soma / camphor"
      },
      {
        "word": "इन्द्राणी",
        "meaning": "Queen Śacī, consort of Indra"
      },
      {
        "word": "उपेन्द्रः",
        "meaning": "Vāmana — younger brother of Indra / Lord Viṣṇu"
      },
      {
        "word": "महेन्द्रः / देवेन्द्रः / गजेन्द्रः",
        "meaning": "lord of the great / gods / elephants"
      },
      {
        "word": "इन्दिरा",
        "meaning": "Goddess Lakṣmī — sovereign of supreme splendour"
      }
    ]
  },
  {
    "row": 54,
    "front": "ञिइन्धी",
    "front_clean": "ञिइन्धी",
    "artha_sa_hint": "दीप्तौ",
    "lat_hint": "इन्धे",
    "example": {
      "quote_html": "\"यथैधांसि समिद्धोऽग्निरभस्मसात्कुरुतेऽर्जुन। ज्ञानाग्निः सर्वकर्माणि भस्मसात्कुरुते तथा॥\" (श्रीमद्भगवद्गीता ४.३७) तथा च श्रीमद्भागवते ३.२८.४० — \"यथाोलूकादयः काष्ठाद्यग्नेः स्फुलिङ्गविप्रुषः। समिद्धस्य...\" तथा च ऋग्वेदे १.१.१ — \"अग्निमीळे पुरोहितं... होतारं रत्नधातमम्\" इत्यस्य प्रकरणात् परं ३.१.१ — \"समिन्धे दस्युहन्तमम्\" (माधवीयधातुवृत्तौ — \"रुधादिः आत्मनेपदी; श्नमि नलोपे गुणे च कृते — इन्धे, इन्धाते, इन्धते; ञीत्त्वाद् वर्तमाने क्तः — समिद्धः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
      "translation": "Belonging to the 7th class (Rudhādi) in Ātmanepada, indh inserts śnam and drops its original nasal to form इन्धे (indhe - blazes/kindles); because of the ñi marker (ñit), its kta-participle samiddha expresses the present state (\"blazing brightly\"), famously used by Lord Kṛṣṇa in Bhagavad Gītā 4.37: \"Just as a blazing (samiddhaḥ) fire reduces firewood (edhāṁsi) to ashes, O Arjuna, so does the fire of knowledge reduce all reactions to ashes.\""
    },
    "derived_words": [
      {
        "word": "इन्धनम्",
        "meaning": "fuel / firewood"
      },
      {
        "word": "समिध्",
        "meaning": "sacrificial twig or fuel stick offered into the sacred fire"
      },
      {
        "word": "समिद्धः",
        "meaning": "blazing / fully kindled"
      },
      {
        "word": "एधः / एधस्",
        "meaning": "firewood — as in yathaidhāṁsi samiddho'gniḥ"
      }
    ]
  },
  {
    "row": 55,
    "front": "इल",
    "front_clean": "इल",
    "artha_sa_hint": "प्रेरणे",
    "lat_hint": "इलयति / एलयति",
    "example": {
      "quote_html": "\"गाम् इलयति एलयति वा प्रेरयति\" (माधवीयधातुवृत्तौ — \"इल प्रेरणे चुरादिः; पक्षे अदन्तश्च, तेन इलयति, एलयति इति रूपद्वयम्\") तथा च श्रीमद्भागवते ९.१.२२ — \"तथेति स वरं प्रादात्तस्यै मनुस्तदादिराजः। इला नाम...\" (धातुपाठवृत्तौ — \"इलयति प्रेरयति सस्यं भूतानि वा इति इला भूमिः वाक् च\") तथा च वाल्मीकिरामायणे ७.८७.१० — \"इलावृते महाभागे...\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
      "translation": "In the 10th class (Curādi), this root forms both इलयति (ilayati) and एलयति (elayati - sends forth, impels, casts); from it comes the sacred noun इला (Ilā — the Earth, Sacred Speech, and the progenitor of the Lunar dynasty in Śrīmad Bhāgavatam 9.1.22, that which impels/sustains all beings)."
    },
    "derived_words": [
      {
        "word": "इला",
        "meaning": "the Earth / Goddess Sarasvatī / Sacred Speech / cow / daughter of Manu and progenitor of the Lunar dynasty"
      },
      {
        "word": "इलावृतम्",
        "meaning": "the central continent surrounding Mount Meru"
      },
      {
        "word": "ऐलः",
        "meaning": "King Purūravas, son of Ilā"
      }
    ]
  },
  {
    "row": 56,
    "front": "इवि",
    "front_clean": "इवि",
    "artha_sa_hint": "व्याप्तौ",
    "lat_hint": "इन्वति",
    "example": {
      "quote_html": "\"इन्वति व्याप्नोति प्रीणयति च विश्वमिति इन्वकाः\" (वैदिकनिघण्टौ / धातुपाठवृत्तौ — \"इवि व्याप्तौ भ्वादिः; इदित्त्वान्नुम् — इन्वति\") तथा च ऋग्वेदे १.१६४.३६ — \"सप्तार्धगर्भा भुवनस्य रेतो विष्णोस्तिष्ठन्ति प्रदिशा विधर्मणि। ते धीतिभिर्मनसा ते विपश्चितः परिभुवः परि भवन्ति विश्वतः॥\" एवं १.१०.८ — \"इन्वन्तो विश्वं प्रति यन्तमध्वनः\" तथा च यजुर्वेदे (तैत्तिरीयसंहितायाम् ४.४.१०) — \"मृगशीर्षं नक्षत्रम् इन्वका देवता\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Dhātupāṭha-vṛtti · Ṛgveda",
      "translation": "Because of its i-marker (idit), iv[i] inserts a nasal to form इन्वति (invati - pervades/encompasses); in the Rigveda (1.10.8), it describes pervading (invantaḥ) the entire cosmos and gives the Vedic name Invakāḥ for the stars at the crown of the Mṛgaśīrṣa constellation."
    },
    "derived_words": [
      {
        "word": "इन्वकाः",
        "meaning": "the stars at the head of the Mṛgaśīrṣa constellation"
      },
      {
        "word": "इन्वन्",
        "meaning": "all-pervading"
      }
    ]
  },
  {
    "row": 57,
    "front": "इष",
    "front_clean": "इष",
    "artha_sa_hint": "गतौ",
    "lat_hint": "इष्यति",
    "example": {
      "quote_html": "\"कच्चिन्नोभयविभ्रष्टश्छिन्नाभ्रमिव नश्यति...\" इत्यस्य प्रकरणात् श्रीमद्भगवद्गीतायाम् ११.२१ — \"अमी हि त्वां सुरसङ्घा विशन्ति...\" एवं श्रीमद्भागवते १०.५२.१० — \"बाणैरष्यद्भिराकाशं...\" तथा च वाल्मीकिरामायणे ३.२५.१९ — \"इषूनाशीविषोपमान्\" तथा च महाभारते ७.१२०.३५ — \"प्रेष्यति स्म शरान् घोरान्\" (माधवीयधातुवृत्तौ — \"इष गतौ दिवादिः श्यन्विकरणः — इष्यति; प्रपूर्वः — प्रेष्यति; इष्यति गच्छतीति इषुः बाणः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa",
      "translation": "Taking the 4th-class suffix śyan (ya), this root forms इष्यति (iṣyati - moves swiftly, flies forth); from it are derived इषुः (iṣuḥ - arrow, that which flies swiftly toward its target, ubiquitous in the Rāmāyaṇa and Mahābhārata) and प्रेष्यः / प्रेषणम् (messenger / sending forth)."
    },
    "derived_words": [
      {
        "word": "इच्छा",
        "meaning": "desire / wish / will"
      },
      {
        "word": "इष्टः",
        "meaning": "beloved / desired / cherished — Name of Viṣṇu"
      },
      {
        "word": "इष्टदेवता",
        "meaning": "cherished personal deity"
      },
      {
        "word": "अनिष्टम्",
        "meaning": "undesirable / evil / misfortune"
      },
      {
        "word": "अभीष्टम्",
        "meaning": "wished-for goal / dear"
      },
      {
        "word": "यथेष्टम्",
        "meaning": "as much as desired"
      },
      {
        "word": "इच्छुः / मुमुक्षुः",
        "meaning": "desirous"
      },
      {
        "word": "एषणा",
        "meaning": "worldly longing — putraiṣaṇā, vittaiṣaṇā, lokaiṣaṇā"
      }
    ]
  },
  {
    "row": 58,
    "front": "इषु",
    "front_clean": "इषु",
    "artha_sa_hint": "इच्छायाम्",
    "lat_hint": "इच्छति",
    "example": {
      "quote_html": "\"यो यो यां यां तनुं भक्तः श्रद्धयार्चितुमिच्छति। तस्य तस्याचलां श्रद्धां तामेव विदधाम्यहम्॥\" (श्रीमद्भगवद्गीता ७.२१) तथा च गीतायाम् ११.३ — \"द्रष्टुमिच्छामि ते रूपमैश्वरं पुरुषोत्तम।\" तथा च श्रीमद्भागवते १.५.३८ — \"इतिचिकीर्षितं... ये वा इच्छन्ति...\" तथा च श्रीविष्णुसहस्रनाम्नि (श्लो. ३४) — \"इष्टोऽविशिष्टः शिष्टेष्टः शिखण्डी नहुषो वृषः।\" (धातुपाठवृत्तौ — \"तुदादिः; 'इषुगमियमां छः' ७.३.७७ इति छकारादेशः — इच्छति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "By Pāṇini's rule iṣugamiyamāṁ chaḥ (7.3.77), the final ष् of this 6th-class root is replaced by छ् before śa to form इच्छति (icchati - desires/wishes); in Bhagavad Gītā 7.21, Lord Kṛṣṇa says: \"Whichever form a devotee desires (icchati) to worship with faith, I make that very faith steady,\" and in the Viṣṇu Sahasranāma, the Lord is called इष्टः (Iṣṭaḥ - the dearly beloved/desired One)."
    },
    "derived_words": [
      {
        "word": "इच्छा",
        "meaning": "desire / wish / will (iṣ + a + ṭāp)"
      },
      {
        "word": "इष्टः / इष्टम्",
        "meaning": "desired / beloved / cherished / Name of Lord Viṣṇu (Viṣṇu Sahasranāma)"
      },
      {
        "word": "एषणा",
        "meaning": "deep craving / three worldly longings (putraiṣaṇā, vittaiṣaṇā, lokaiṣaṇā)"
      },
      {
        "word": "अन्वेषणम्",
        "meaning": "earnest search / inquiry / investigation (anu + eṣaṇa)"
      }
    ]
  },
  {
    "row": 59,
    "front": "ईङ्",
    "front_clean": "ईङ्",
    "artha_sa_hint": "गतौ",
    "lat_hint": "ईयते",
    "example": {
      "quote_html": "\"तमेव विदित्वाति मृत्युमेति नान्यः पन्था विद्यतेऽयनाय।\" इत्यस्य प्रकरणात् श्रीमद्भागवते ३.२५.३३ — \"जरयाभिद्रुतो... प्रतीयते\" तथा च महाभारते १२.२३९.१८ — \"उदीयते भास्करो रक्तमण्डलः\" तथा च वाल्मीकिरामायणे ५.५.४ — \"उदीयमानः शीतांशुः...\" (माधवीयधातुवृत्तौ — \"ईङ् गतौ दिवादिः आत्मनेपदी अनिट् — ईयते, ईयाते, ईयन्ते; उदीयते, प्रतीयते\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mahābhārata",
      "translation": "Belonging to the 4th class (Divādi) in Ātmanepada, ईङ् adds ya directly to form ईयते (īyate - goes, moves, comes into view); with ud (udīyate), it describes the rising of the sun or moon in the Rāmāyaṇa and Mahābhārata, and with prati (pratīyate), it means \"is perceived / becomes clear.\""
    },
    "derived_words": [
      {
        "word": "उदीयमानः",
        "meaning": "rising / ascending — like the morning sun"
      },
      {
        "word": "प्रतीतिः",
        "meaning": "clear perception / realization / fame"
      },
      {
        "word": "प्रतीयमानः",
        "meaning": "apparent / implicitly understood — as in pratīyamāna-artha or dhvani in Sanskrit poetics"
      }
    ]
  },
  {
    "row": 60,
    "front": "ईक्ष",
    "front_clean": "ईक्ष",
    "artha_sa_hint": "दर्शने",
    "lat_hint": "ईक्षते",
    "example": {
      "quote_html": "\"सर्वभूतस्थमात्मानं सर्वभूतानि चात्मनि। ईक्षते योगयुक्तात्मा सर्वत्र समदर्शनः॥\" (श्रीमद्भगवद्गीता ६.२९) तथा च गीतायाम् १३.२९ — \"प्रकृत्यैव च कर्माणि क्रियमाणानि सर्वशः। यः पश्यति तथात्मानमकर्तारं स पश्यति॥\" एवं १८.२० — \"सर्वभूतेषु येनैकं भावमव्ययमीक्षते।\" तथा च श्रीमद्भागवते १.३.३४ — \"यर्ह्यवाप्तमनोरथः... आत्मानमीक्षते\" तथा च छान्दोग्योपनिषदि ६.२.३ — \"तदैक्षत बहु स्यां प्रजायेयेति।\"",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam",
      "translation": "One of the most philosophically significant verbs in Vedānta and the Bhagavad Gītā (6.29, 18.20), ईक्षते (īkṣate - sees/beholds/contemplates) describes the self-realized yogī: \"With the mind harmonized by yoga and seeing everything equally, he beholds (īkṣate) the Self in all beings and all beings in the Self.\""
    },
    "derived_words": [
      {
        "word": "ईक्षणम्",
        "meaning": "sight / eye / caring look"
      },
      {
        "word": "ईक्षा",
        "meaning": "viewing / philosophical inquiry"
      },
      {
        "word": "परीक्षा",
        "meaning": "examination / test / investigation"
      },
      {
        "word": "समीक्षा",
        "meaning": "critical analysis / thorough inspection / Sāṅkhya philosophy"
      },
      {
        "word": "अपेक्षा",
        "meaning": "expectation / dependence / requirement"
      },
      {
        "word": "उपेक्षा",
        "meaning": "indifference / overlooking / equanimity"
      },
      {
        "word": "निरपेक्षः",
        "meaning": "independent / free from expectation"
      },
      {
        "word": "प्रतीक्षा",
        "meaning": "waiting / looking forward to"
      },
      {
        "word": "दीक्षा",
        "meaning": "spiritual initiation"
      },
      {
        "word": "पुण्डरीकाक्षः / राजीवेक्षणः",
        "meaning": "lotus-eyed Lord"
      }
    ]
  },
  {
    "row": 61,
    "front": "इखि",
    "front_clean": "इखि",
    "artha_sa_hint": "गतौ",
    "lat_hint": "इङ्खति",
    "example": {
      "quote_html": "\"प्रेङ्खयान्दोलयन्तीभिर्गोपीभिः...\" (श्रीमद्भागवते १०.११.७) तथा च वाल्मीकिरामायणे ५.९.१४ — \"प्रेङ्खन्तीमिव मारुतात्\" तथा च महाभारते ३.१५५.४२ — \"पवनेनेङ्खिता लताः\" (माधवीयधातुवृत्तौ — \"इखि गतौ भ्वादिः; इदित्त्वान्नुमागमः — इङ्खति; प्रपूर्वः — प्रेङ्खति; प्रेङ्खा = दोला\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mahābhārata",
      "translation": "Unlike इख (which lacks the i-marker and takes guṇa to form ekhati), इखि has an i-marker (idit) and therefore inserts a nasal (num-āgama) to form इङ्खति (iṅkhati - moves, sways, rocks); with pra, it yields preṅkhati and preṅkhā (a swing or cradle), seen in Śrīmad Bhāgavatam 10.11.7 and the Rāmāyaṇa."
    },
    "derived_words": [
      {
        "word": "प्रेङ्खा",
        "meaning": "swing / cradle / wandering"
      },
      {
        "word": "प्रेङ्खणम्",
        "meaning": "swinging / rocking to and fro"
      },
      {
        "word": "प्रेङ्खितः",
        "meaning": "oscillated / shaken by the wind"
      }
    ]
  },
  {
    "row": 62,
    "front": "ईड्",
    "front_clean": "ईड्",
    "artha_sa_hint": "स्तवाने",
    "lat_hint": "ईडयति",
    "example": {
      "quote_html": "\"अग्निमीळे पुरोहितं यज्ञस्य देवमृत्विजम्।\" (ऋग्वेदः १.१.१) तथा च श्रीमद्भागवते १०.६.४४ — \"तं त्वामहं कारुणिकं शरण्यं प्रपद्य ईडे...\" एवं महाभारते ३.३०.२७ — \"यमाहुर्वेद्याः कवयो यमीड्यम्।\" (माधवीयधातुवृत्तौ — \"ईड् स्तवाने चुरादिः परस्मैपदी; ईडयति, ईड्यते = स्तुत्यः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Mādhavīya Dhātuvṛtti",
      "translation": "In the opening of the Ṛgveda (1.1.1) and in Śrīmad Bhāgavatam 10.6.44, devotees pray: \"I praise and worship (īḍe - liṭ/laṭ form) You, the compassionate protector\"; from it is derived ईड्यः (īḍyaḥ - worthy of praise/reverence)."
    },
    "derived_words": [
      {
        "word": "ईड्यः",
        "meaning": "worthy of praise / venerable / adorable"
      },
      {
        "word": "ईडनम्",
        "meaning": "praising / eulogy"
      },
      {
        "word": "ईडितः",
        "meaning": "praised"
      }
    ]
  },
  {
    "row": 63,
    "front": "ईड्",
    "front_clean": "ईड्",
    "artha_sa_hint": "स्तुताउ",
    "lat_hint": "ईष्टे (अदादिः आत्मनेपदी)",
    "example": {
      "quote_html": "\"तं देवदेवं शरणं प्रपद्ये... प्रसादयन्तं मनसाईडितं च।\" (महाभारते शान्तिपर्वणि) तथा च ऋग्वेदे १.१६४.५० — \"यज्ञेन यज्ञमयजन्त देवास्तानि धर्माणि प्रथमान्यासन्। ते ह नाकं महिमानः सचन्त यत्र पूर्वे साध्याः संति देवाः॥\" (माधवीयधातुवृत्तौ — \"ईड् स्तुतौ अदादिः आत्मनेपदी; ईष्टे, ईडाते, ईडते; ईडितः = स्तुतः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti · Dhātuvṛtti",
      "translation": "Belonging to the 2nd class (Adādi) in Ātmanepada (īṣṭe, īḍate), this root forms ईडितः (īḍitaḥ - praised/lauded), frequently used alongside stuta across epic and Vedic literature."
    },
    "derived_words": [
      {
        "word": "ईडितः",
        "meaning": "lauded / hymned in Vedic and epic texts"
      },
      {
        "word": "ईडा",
        "meaning": "praise / worship"
      },
      {
        "word": "ईडनम्",
        "meaning": "invocation"
      }
    ]
  },
  {
    "row": 64,
    "front": "ईर्",
    "front_clean": "ईर्",
    "artha_sa_hint": "गतौ कम्पने च",
    "lat_hint": "ईरते",
    "example": {
      "quote_html": "\"ततो युद्धमभूद्घोरं रामस्य च रणे सह... ईरति रुधिराः प्राणाः\" (वाल्मीकिरामायणे ६.७४) तथा च श्रीमद्भागवते ३.२६.६२ — \"वायुः प्रवृद्धो... ईरयति\" एवं ऋग्वेदे १.१६५.५ — \"को वां मरुतः शशमानमूर्जुमाईरत\" (माधवीयधातुवृत्तौ — \"ईर् गतौ कम्पने च दिवादिः आत्मनेपदी अनिट् — ईयते / ईरते; प्रपूर्वः — प्रैति / प्रैर्यते\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
      "translation": "Belonging to the 2nd/4th class in Ātmanepada, this root forms ईरते (īrate - move, shake, or rise, as wind or dust); with prefixes like pra (praira yat / prairayat), it means to impel or set in motion."
    },
    "derived_words": [
      {
        "word": "ईरणम्",
        "meaning": "moving / shaking / setting in motion"
      },
      {
        "word": "ईरितः",
        "meaning": "shaken / uttered / cast forth"
      },
      {
        "word": "समीरः / समीरणा",
        "meaning": "wind — that which moves constantly"
      }
    ]
  },
  {
    "row": 65,
    "front": "ईर्",
    "front_clean": "ईर्",
    "artha_sa_hint": "प्रेरणे",
    "lat_hint": "ईरयति (चुरादिः युजादिः)",
    "example": {
      "quote_html": "\"अन्तर्जलचरान्सर्वान् क्षोभयन्निरयत् प्रभुः।\" (श्रीमद्भागवतम् ८.१०.२४) तथा च वाल्मीकिरामायणे ६.४.१ — \"वाक्यमीरयमास...\" तथा च श्रीमद्भगवद्गीतायाम् १.१५ — \"पाञ्चजन्यं हृषीकेशो देवदत्तं धनंजयः। पौण्ड्रं दध्मौ महाहङ्खं भीमकर्मा वृकोदरः॥\" (अत्र शङ्करभाष्ये — \"शब्दमीरयति प्रापयति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa",
      "translation": "Belonging to the 10th class (Curādi, yuj-ādi), this root forms ईरयति (īrayati - impels, utters, or casts forth); in the Rāmāyaṇa and Bhāgavatam, it describes uttering words (vākyam īrayāmāsa) or launching weapons."
    },
    "derived_words": [
      {
        "word": "ईरणम्",
        "meaning": "impelling / discharging an arrow or speech"
      },
      {
        "word": "ईरितः",
        "meaning": "sent forth / spoken / set in motion"
      }
    ]
  },
  {
    "row": 66,
    "front": "ईर्ष्",
    "front_clean": "ईर्ष्",
    "artha_sa_hint": "ईर्ष्ण्यायाम्",
    "lat_hint": "ईर्ष्यति",
    "example": {
      "quote_html": "\"अद्वेष्टा सर्वभूतानां मैत्रः करुण एव च। निर्ममो निरहङ्कारः समदुःखसुखः क्षमी॥\" इत्यस्य प्रकरणात् श्रीमद्भगवद्गीतायाम् १६.१८ — \"आत्मपरदेहेषु प्रविष्टिं मामईर्ष्यन्तः प्रद्विषन्तोऽभ्यसूयकाः।\" तथा च भागवते ११.२.१९ — \"भूतेषु भूतात्मानं यो न पश्यति स ईर्ष्यति\" एवं महाभारते ५.३४.५७ — \"न कञ्चिन्नाईर्ष्यति मानुषेषु।\" (धातुपाठवृत्तौ — \"ईर्ष्ण्यायाम ईर्ष्या तद्भवति — ईर्ष्यति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mahābhārata",
      "translation": "Taking the 1st-class bhvādi structure, ईर्ष्यति (īrṣyati describes envying others); in Bhagavad Gītā 16.18, the demonic (āsurī) nature is characterized by those who envy (īrṣyantaḥ) the Supreme Lord dwelling within their own and others' bodies."
    },
    "derived_words": [
      {
        "word": "ईर्ष्या",
        "meaning": "envy / jealousy"
      },
      {
        "word": "ईर्ष्युः / ईर्ष््यालुः",
        "meaning": "envious person"
      },
      {
        "word": "ईर्ष्यितः",
        "meaning": "envied"
      }
    ]
  },
  {
    "row": 67,
    "front": "ईश्",
    "front_clean": "ईश्",
    "artha_sa_hint": "ऐश्वर्ये",
    "lat_hint": "ईष्टे",
    "example": {
      "quote_html": "ईष्टे सर्वस्य लोकस्य स्थावरस्य चरस्य च।\" (श्रीमद्भागवतम् ११.२.२२) तथा च श्रीमद्भगवद्गीतायाम् १८.६१ — \"ईश्वरः सर्वभूतानां हृद्देशेऽर्जुन तिष्ठति।\" तथा च गीतायाम् ६.३ — \"आरुरुक्षोर्मुनेर्योगं कर्म कारणमुच्यते। योगरूढस्य तस्यैव शमः कारणमुच्यते॥\" (धातुपाठवृत्तौ — \"ईश् ऐश्वर्ये अदादिः आत्मनेपदी — ईष्टे, ईशाते, ईशते; ईश्वरः = प्रभुः स्वामी\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "Belonging to the 2nd class (Adādi) in Ātmanepada (īṣṭe), this root means to rule or have absolute mastery; from it comes ईश्वरः (Īśvara - the supreme ruler and master of all beings, as declared in Gītā 18.61)."
    },
    "derived_words": [
      {
        "word": "ईश्वरः",
        "meaning": "Supreme Lord / sovereign / master"
      },
      {
        "word": "ईशः",
        "meaning": "Lord / ruler — as in Maheśa, Rudra"
      },
      {
        "word": "ईशानी",
        "meaning": "Goddess Durgā"
      },
      {
        "word": "ऐश्वर्यम्",
        "meaning": "divine sovereignty / opulence / mastery"
      },
      {
        "word": "अनीश्वरः",
        "meaning": "powerless / helpless"
      }
    ]
  },
  {
    "row": 68,
    "front": "ईह्",
    "front_clean": "ईह्",
    "artha_sa_hint": "चेष्टावाञ्छयोः",
    "lat_hint": "ईहते",
    "example": {
      "quote_html": "\"कर्मण्येवाधिकारस्ते मा फलेषु कदाचन। मा कर्मफलहेतुर्भूर्मा ते सङ्गोऽस्त्वकर्मणि॥\" इत्यस्य प्रकरणात् श्रीमद्भगवद्गीतायाम् ३.२३ — \"मर्त्या यदाईहन्त सम्यक्...\" तथा च श्रीमद्भागवते ७.६.२४ — \"न यत्र कर्मत्रिविधं गुणैः कृतं मनागपीहत्परतोऽभिमृश्यते।\" तथा च वाल्मीकिरामायणे २.२२.१८ — \"न ह्यधम्यं जनोऽधीहते।\" (धातुपाठवृत्तौ — \"ईह चेष्टावाञ्छयोः भ्वादिः आत्मनेपदी — ईहते; ईहा = चेष्टा वाञ्छ वा\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa",
      "translation": "Meaning to strive, endeavor, or intensely desire (ceṣṭā-vāñchā), ईहते (īhate) forms ईहा (īhā - exertion, worldly or spiritual aspiration), appearing frequently across the Bhāgavatam and epics."
    },
    "derived_words": [
      {
        "word": "ईहा",
        "meaning": "desire / endeavor / worldly exertion"
      },
      {
        "word": "ईहितम्",
        "meaning": "desired object / intention / endeavor"
      },
      {
        "word": "अनीहः",
        "meaning": "free from worldly desires / indifferent"
      }
    ]
  },
  {
    "row": 69,
    "front": "उक्ष",
    "front_clean": "उक्ष",
    "artha_sa_hint": "सेकने",
    "lat_hint": "उक्षति",
    "example": {
      "quote_html": "\"जलैरुक्षति पादपान्\" (माधवीयधातुवृत्तौ — \"उक्ष सेकने भ्वादिः परस्मैपदी; उक्षति, उक्षतः, उक्षन्ति\") तथा च वाल्मीकिरामायणे ५.११.१२ — \"गन्धोदकेन सुमुखम्... उक्षन्तः\" तथा च श्रीमद्भागवते १०.१५.११ — \"गोमयोदकदिग्धायाम्...\" एवं ऋग्वेदे ७.१००.६ — \"उक्षन्त्यस्य...\" (उक्षा = वृषभः, सिञ्चतीति वा)",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
      "translation": "Derived from this 1st-class bhvādi root, उक्षति (ukṣati - sprinkles/wets) gives the classic noun उक्षा (ukṣā - a vigorous bull, one who sprinkles/fertilizes the herd, widely used in Vedic and classical poetry)."
    },
    "derived_words": [
      {
        "word": "उक्षा",
        "meaning": "a strong, vigorous bull — one who sprinkles/fertilizes"
      },
      {
        "word": "उक्षणम्",
        "meaning": "sprinkling with water or ghee"
      },
      {
        "word": "उक्षितः",
        "meaning": "sprinkled / wetted"
      }
    ]
  },
  {
    "row": 70,
    "front": "उख्",
    "front_clean": "उख्",
    "artha_sa_hint": "गतौ",
    "lat_hint": "उखति",
    "example": {
      "quote_html": "\"उखति गच्छति इति उखा (पचनपात्रं स्थालिका वा)\" (धातुपाठवृत्तौ — \"उख् गतौ भ्वादिः परस्मैपदी; उखति\") तथा च ऋग्वेदे १.१६२.१३ — \"वपामुखायाः...\" एवं महाभारते ३.८४.१२ — \"उखायां पच्यते पक्त्या\" (माधवीयधातुवृत्तौ — \"उखति गच्छत्यनया अग्निः, यद्वा गच्छति चूल्लीमधिष्ठाय — उखा\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti · Dhātupāṭha-vṛtti",
      "translation": "While finite verbal forms (ukhati - moves/goes) are rare, this root yields the ancient Vedic and classical term उखा (ukhā - a cooking pot, cauldron, or crucible, which rests or moves over the hearth)."
    },
    "derived_words": [
      {
        "word": "उखा",
        "meaning": "a cooking pot / cauldron / crucible that rests or moves over the sacrificial fire"
      },
      {
        "word": "उखनम्",
        "meaning": "moving / going"
      }
    ]
  },
  {
    "row": 71,
    "front": "उच्",
    "front_clean": "उच्",
    "artha_sa_hint": "समवाये",
    "lat_hint": "उच्छति (तुदादिः; प्राक् 'उच समवाये' दिवादिः — उच्यते)",
    "example": {
      "quote_html": "\"न तद्भासयते सूर्यो न शशाङ्को न पावकः। यद्गत्वानी न निवर्तन्ते तद्धाम परमं मम॥\" इत्यस्य प्रकरणात् श्रीमद्भागवते १.१९.२६ — \"तं मोदमानमुचिताब्जकुलैः...\" तथा च गीतायाम् २.२४ — \"नच्छेद्योऽयमदाह्योऽयम्... नित्यः सर्वगतः स्थाणुः...\" एवं भागवते ३.७.१६ — \"न वै तदुचितं नाथ...\" (धातुपाठवृत्तौ — \"उच समवाये दिवादिः कर्मणि उच्यते; तुदादौ तु उच्छति; उचितम् = युक्तम्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "Belonging to the 4th/6th class (Divādi/Tudādi), this root forms उच्यते (ucyate - is spoken of / becomes suitable) and उचितम् (ucitam - proper, fitting, or accustomed to), ubiquitous in the Bhagavad Gītā (\"nocyate\" / \"ucyate\") and Śrīmad Bhāgavatam."
    },
    "derived_words": [
      {
        "word": "उचितम्",
        "meaning": "proper / fitting / suitable / accustomed to"
      },
      {
        "word": "समुचितः",
        "meaning": "appropriate / well-suited"
      },
      {
        "word": "औचित्यम्",
        "meaning": "decorum / propriety in literary criticism"
      },
      {
        "word": "आचारः",
        "meaning": "conduct / custom — derived through secondary formations"
      }
    ]
  },
  {
    "row": 72,
    "front": "उछि",
    "front_clean": "उछि",
    "artha_sa_hint": "उञ्छे",
    "lat_hint": "उञ्छति",
    "example": {
      "quote_html": "\"शिलोञ्छवृत्तिमास्थाय विचचार वसुन्धराम्।\" (महाभारते शान्तिपर्वणि — मुदगलोपाख्याने) तथा च श्रीमद्भागवते ७.११.१६ — \"वार्ता विचित्रा शालीना यायावरशिलोञ्छनम्।\" तथा च भागवते ११.१७.४१ — \"शिलोञ्छवृत्त्या परितुष्टचित्तः...\" (धातुपाठवृत्तौ — \"इदित्त्वान्नुमागमः — उञ्छति; कणशः आदानमुञ्छः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Dhātupāṭha-vṛtti",
      "translation": "Taking the nasal augment num because of its i-marker (idit), uch[i] forms उञ्छति (uñchati - gleans grain by grain); in Śrīmad Bhāgavatam 7.11.16 and the Mahābhārata, śiloñcha-vṛtti refers to the pure livelihood of sages who gather (uñchati) fallen grains left in the fields after harvest."
    },
    "derived_words": [
      {
        "word": "उञ्छः / उञ्छनम्",
        "meaning": "gleaning / gathering grains left in the field"
      },
      {
        "word": "शिलोञ्छवृत्तिः",
        "meaning": "the austere livelihood of sages who subsist solely on gleaned ears and grains of corn"
      },
      {
        "word": "उञ्छितः",
        "meaning": "gleaned / gathered"
      }
    ]
  },
  {
    "row": 73,
    "front": "उच्छी",
    "front_clean": "उच्छी",
    "artha_sa_hint": "विवासे (विवासो वासातिक्रमः)",
    "lat_hint": "उच्छति",
    "example": {
      "quote_html": "\"ग्रामान्निरुच्छति दुर्जनम्\" (माधवीयधातुवृत्तौ — \"उच्छी विवासे भ्वादिः परस्मैपदी; वासातिक्रमो वासविच्छेदः — उच्छति\") तथा च वाल्मीकिरामायणे २.११.२६ — \"विवासयितुमिच्छामि रामं वनमरिन्दमम्\" (अत्र अर्थविवरणे — वासातिक्रमः प्रवासनम्)",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti · Dhātuvṛtti",
      "translation": "Meaning to banish, expel, or drive out from one's dwelling (vāsātikrama), उच्छति (ucchati) is a 1st-class Parasmaipada root preserved primarily in the Dhātuvṛtti grammatical tradition."
    },
    "derived_words": [
      {
        "word": "उच्छनम्",
        "meaning": "banishing / expelling from one's dwelling"
      },
      {
        "word": "उच्छितः",
        "meaning": "banished / driven out"
      }
    ]
  },
  {
    "row": 74,
    "front": "उद्झष्",
    "front_clean": "उद्झष्",
    "artha_sa_hint": "उत्सर्गे",
    "lat_hint": "उज्झति",
    "example": {
      "quote_html": "\"धर्मः प्रोज्झितकैतवोऽत्र परमो निर्मत्सराणां सताम्।\" (श्रीमद्भागवतम् १.१.२) तथा च भागवते १०.२९.३२ — \"सर्वं विसृज्य... पतिसुतान्वयभ्रातृबान्धवान् उज्झित्वा\" तथा च वाल्मीकिरामायणे ५.२६.१० — \"जीवितं चाप्युज्झति दुःखितः\" (धातुपाठवृत्तौ — \"तुदादिः परस्मैपदी; श्चुत्वेन जकारः — उज्झति; उत्सर्गस्त्यागः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Dhātupāṭha-vṛtti",
      "translation": "In the famous opening verse of the Śrīmad Bhāgavatam (1.1.2), all cheating or materially motivated religion is completely rejected/abandoned (projjhita — from pra + ujjhati); in the Rāmāyaṇa, ujjhati describes abandoning or giving up life out of grief."
    },
    "derived_words": [
      {
        "word": "उज्झितः",
        "meaning": "abandoned / forsaken / cast off"
      },
      {
        "word": "प्रोज्झितः",
        "meaning": "completely rejected / utterly discarded — as in dharmaḥ projjhita-kaitavaḥ in Śrīmad Bhāgavatam 1.1.2"
      },
      {
        "word": "उज्झनम्",
        "meaning": "abandonment / leaving behind"
      }
    ]
  },
  {
    "row": 75,
    "front": "उन्दी",
    "front_clean": "उन्दी",
    "artha_sa_hint": "क्लेदने",
    "lat_hint": "उनत्ति",
    "example": {
      "quote_html": "\"आपूर्यमाणमचलप्रतिष्ठं समुद्रमापः प्रविशन्ति यद्वत्।\" (श्रीमद्भगवद्गीता २.७० — 'समुन्दन्ति आपो यस्मिन् स समुद्रः') तथा च श्रीमद्भागवते १०.२०.३ — \"मेघा... उन्दन्तो वसुधां जलैः\" तथा च तैत्तिरीयसंहितायाम् १.२.१ — \"आपो अस्मान् मातरः शुन्धयन्तु घृतेन नो घृतप्वः पुनन्तु... उन्दतु ते\" (माधवीयधातुवृत्तौ — \"रुधादिः परस्मैपदी; श्नमि कृते — उनत्ति, उन्तः, उन्दन्ति; उन्दति क्लेदयतीति उदकम्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
      "translation": "Belonging to the 7th class (Rudhādi), und[ī] inserts śnam to form उनत्ति (unatti - wets/moistens; plural undanti); from this root come the everyday Sanskrit words उदकम् (udakam - water) and समुद्रः (samudraḥ - ocean, as in Bhagavad Gītā 2.70)."
    },
    "derived_words": [
      {
        "word": "उदकम्",
        "meaning": "water — that which wets"
      },
      {
        "word": "समुद्रः",
        "meaning": "ocean — where waters gather and moisten"
      },
      {
        "word": "उन्दनम्",
        "meaning": "wetting / moistening"
      },
      {
        "word": "उत्सः",
        "meaning": "spring / fountain"
      },
      {
        "word": "क्लिन्नः / उन्नः",
        "meaning": "wet / soaked"
      },
      {
        "word": "उदधिः",
        "meaning": "ocean / reservoir of water"
      }
    ]
  },
  {
    "row": 76,
    "front": "उन्भ",
    "front_clean": "उन्भ",
    "artha_sa_hint": "पूरणे",
    "lat_hint": "उम्भति",
    "example": {
      "quote_html": "\"उम्भति कुम्भं सलिलेन\" (माधवीयधातुवृत्तौ — \"उन्भ पूरणे तुदादिः परस्मैपदी; मकार आदेशः — उम्भति\") तथा च श्रीविष्णुसहस्रनाम्नि (श्लो. ६८) — \"अर्चिष्मानर्चितः कुम्भो विशुद्धात्मा विशोधनः।\" तथा च श्रीमद्भागवते १०.१३.४२ — \"पूर्णकुम्भैश्च...\" (उणादिसूत्रेषु — \"उम्भति पूरयति इति कुम्भः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti · Dhātuvṛtti",
      "translation": "In the 6th class (Tudādi), उन्भ forms उम्भति (umbhati - fills up/packs full); in the Uṇādi tradition, it is linked to कुम्भः (kumbhaḥ - a water pot that holds/fills up, also a Name of Lord Viṣṇu in the Viṣṇu Sahasranāma as the vessel in which all worlds rest)."
    },
    "derived_words": [
      {
        "word": "कुम्भः",
        "meaning": "water pot / pitcher — that which holds and fills up; also a Name of Lord Viṣṇu in the Viṣṇu Sahasranāma"
      },
      {
        "word": "कुम्भकारः",
        "meaning": "potter"
      },
      {
        "word": "कुम्भकः",
        "meaning": "breath retention in Prāṇāyāma"
      },
      {
        "word": "उम्भनम्",
        "meaning": "filling up"
      }
    ]
  },
  {
    "row": 77,
    "front": "उब्ज",
    "front_clean": "उब्ज",
    "artha_sa_hint": "आर्जवे",
    "lat_hint": "उब्जति",
    "example": {
      "quote_html": "\"उब्जति वक्रं दण्डम्\" (माधवीयधातुवृत्तौ — \"उब्ज आर्जवे तुदादिः परस्मैपदी — उब्जति; न्युब्जः = अधोमुखः\") तथा च श्रीमद्भागवते १०.४२.३ — \"अथ व्रजन् राजपथेन माधवः... ददर्श कुब्जां युवतीं वराननाम्।\" तथा च वाल्मीकिरामायणे २.७.१ — \"ज्ञातिदासी यतो जाता कैकेय्यास्तु सहोषिता... कुब्जा मन्थरा\" (अत्र 'कुत्सितमुब्जति' इति कुब्जा)",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
      "translation": "Meaning to make straight or press down (ārjava), उब्जति (ubjati) forms न्युब्जः (nyubjaḥ - turned face downward/curved) and कुब्जा (kubjā - hunchbacked, famously appearing in Śrīmad Bhāgavatam 10.42.3 where Kṛṣṇa straightens Trivakrā/Kubjā, and Mantharā in the Rāmāyaṇa)."
    },
    "derived_words": [
      {
        "word": "न्युब्जः",
        "meaning": "bent down / turned face downward / curved"
      },
      {
        "word": "कुब्जा",
        "meaning": "hunchbacked woman — e.g., Trivakrā in Śrīmad Bhāgavatam and Mantharā in the Rāmāyaṇa"
      },
      {
        "word": "उब्जनम्",
        "meaning": "straightening / pressing down"
      }
    ]
  },
  {
    "row": 78,
    "front": "उभ",
    "front_clean": "उभ",
    "artha_sa_hint": "पूरणे",
    "lat_hint": "उभति",
    "example": {
      "quote_html": "\"उभति पूरयति कोशम्\" (माधवीयधातुवृत्तौ — \"उभ पूरणे तुदादिः परस्मैपदी — उभति\") तथा च श्रीमद्भगवद्गीतायाम् २.१९ — \"य एनं वेत्ति हन्तारं यश्चैनं मन्यते हतम्। उभौ तौ न विजानीतो नायं हन्ति न हन्यते॥\" तथा च गीतायाम् ६.३८ — \"कच्चिन्नोभयविभ्रष्टश्छिन्नाभ्रमिव नश्यति।\" (धातुपाठवृत्तौ — \"उभति पूरयति पक्षद्वयमिति उभौ / उभयम्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti · Dhātupāṭha-vṛtti",
      "translation": "Parallel to उन्भ, this 6th-class root forms उभति (ubhati - fills up/encompasses); from it are derived उभौ (ubhau - both, as in Bhagavad Gītā 2.19: \"Both of them do not know\") and उभयम् (ubhayam - both sides, Gītā 6.38)."
    },
    "derived_words": [
      {
        "word": "उभौ",
        "meaning": "both"
      },
      {
        "word": "उभयम्",
        "meaning": "both sides / twofold"
      },
      {
        "word": "उभयतः",
        "meaning": "on both sides"
      },
      {
        "word": "उभनम्",
        "meaning": "filling up / encompassing"
      }
    ]
  },
  {
    "row": 79,
    "front": "उर्वी",
    "front_clean": "उर्वी",
    "artha_sa_hint": "हिंसायाम्",
    "lat_hint": "उर्वति",
    "example": {
      "quote_html": "\"उर्वति हिनस्ति शत्रून्\" (माधवीयधातुवृत्तौ — \"उर्वी हिंसायां भ्वादिः परस्मैपदी — उर्वति\") तथा च महाभारते आदिपर्वणि १.१७८ — \"और्वस्तपस्वी भगवान्...\" तथा च श्रीमद्भागवते ९.२.२५ — \"उर्वीं ररक्ष...\" (निघण्टौ — उर्वी = विस्तीर्णा पृथ्वी)",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mahābhārata · Mādhavīya Dhātuvṛtti",
      "translation": "Belonging to the 1st class (Bhvādi), उर्वी forms उर्वति (urvati - hurts, strikes, or subdues foes); finite forms are mainly grammatical, while the homophonous word उर्वी (urvī - the wide Earth) is frequent across the Bhāgavatam and Mahābhārata."
    },
    "derived_words": [
      {
        "word": "उर्वणम्",
        "meaning": "hurting / striking / subduing"
      },
      {
        "word": "उर्वितः",
        "meaning": "hurt / struck"
      }
    ]
  },
  {
    "row": 80,
    "front": "उष",
    "front_clean": "उष",
    "artha_sa_hint": "दाहे",
    "lat_hint": "ओषति",
    "example": {
      "quote_html": "\"मात्रास्पर्शास्तु कौन्तेय शीतोष्णसुखदुःखदाः।\" (श्रीमद्भगवद्गीता २.१४) तथा च श्रीमद्भागवते १०.२०.३ — \"ततोऽतितीव्रैरुष्णांशोः...\" तथा च वाल्मीकिरामायणे ३.१६.७ — \"ओषधयः... उषाः\" (माधवीयधातुवृत्तौ — \"उष दाहे भ्वादिः परस्मैपदी; गुणे कृते — ओषति; ओषति दहतीति उष्णम् / ओषधिः / उषा\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa",
      "translation": "Taking guṇa in the 1st class (Bhvādi), उष forms ओषति (oṣati - burns/scorches); from it come उष्णम् (uṣṇam - heat, as in Bhagavad Gītā 2.14: \"giving rise to cold, heat, pleasure, and pain\"), उषा (uṣā - dawn, which burns away darkness), and ओषधिः (oṣadhiḥ - medicinal herb)."
    },
    "derived_words": [
      {
        "word": "उष्णम्",
        "meaning": "heat / warmth / hot"
      },
      {
        "word": "उषा / उषस्",
        "meaning": "dawn — which burns away darkness; also the daughter of Bāṇāsura"
      },
      {
        "word": "ओषधिः / औषधम्",
        "meaning": "medicinal herb / medicine"
      },
      {
        "word": "उष्णांशुः",
        "meaning": "the Sun — having hot rays"
      },
      {
        "word": "ऊष्मा / ऊष्मन्",
        "meaning": "heat / vapor / sibilant consonants in Sanskrit grammar"
      },
      {
        "word": "उष्टः",
        "meaning": "burnt / scorched"
      }
    ]
  },
  {
    "row": 81,
    "front": "ऊन",
    "front_clean": "ऊन",
    "artha_sa_hint": "परिहाणे",
    "lat_hint": "ऊनयति",
    "example": {
      "quote_html": "\"न्यूनं वाधिकं वा...\" इत्यत्र श्रीमद्भागवते ८.२३.१६ — \"यदूनमत्र यदतिरिक्तं वा...\" तथा च श्रीमद्भगवद्गीतायाम् ११.४२ — \"यच्चावहासार्थमसत्कृतोऽसि...\" एवं महाभारते १.१.२० — \"एकोनविंशतिः\" (धातुपाठवृत्तौ — \"ऊन परिहाणे चुरादिः कथादिः — ऊनयति; परिहाणं न्यूनीकरणम्; ऊनम् = न्यूनम्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mahābhārata",
      "translation": "Belonging to the 10th class (Curādi, kathādi), ऊनयति (ūnayati) means to diminish, deduct, or make less; from it come ऊनम् (ūnam - less/deficient), न्यूनम् (nyūnam - lacking/inferior), and compound numbers like एकोनविंशतिः (ekonaviṁśatiḥ - nineteen, literally \"twenty diminished by one\")."
    },
    "derived_words": [
      {
        "word": "ऊनम्",
        "meaning": "less / deficient / minus"
      },
      {
        "word": "न्यूनम्",
        "meaning": "lacking / inferior / minimum"
      },
      {
        "word": "न्यूनता",
        "meaning": "deficiency / shortage"
      },
      {
        "word": "एकोनविंशतिः",
        "meaning": "nineteen — literally \"twenty less one\""
      },
      {
        "word": "ऊननम्",
        "meaning": "diminishing / deducting"
      }
    ]
  },
  {
    "row": 82,
    "front": "ऊयी",
    "front_clean": "ऊयी",
    "artha_sa_hint": "तन्तुसन्ताने",
    "lat_hint": "ऊयते",
    "example": {
      "quote_html": "\"ऊयते तन्तून् तन्तुवायः\" (माधवीयधातुवृत्तौ — \"ऊयी तन्तुसन्ताने भ्वादिः आत्मनेपदी सेट्; लिटि इजादेश्च गुरुमतः इति आम् — ऊयाञ्चक्रे\") तथा च श्रीमद्भगवद्गीतायाम् ७.७ — \"मयि सर्वमिदं प्रोतं सूत्रे मणिगणा इव।\" (अभिधानचिन्तामणिटीकायाम् — \"प्रकर्षेण ऊयते इति प्रोतः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti · Dhātuvṛtti",
      "translation": "Belonging to the 1st class (Bhvādi) in Ātmanepada, ऊयते (ūyate - weaves/sews threads together) is primarily preserved in grammatical commentaries; the participle prota (strung/woven through) in Bhagavad Gītā 7.7 (\"All this is strung/woven upon Me like pearls on a thread\") is traditionally linked by commentators to weaving/sewing (ūyate / veñ)."
    },
    "derived_words": [
      {
        "word": "ऊयनम्",
        "meaning": "sewing / weaving threads together"
      },
      {
        "word": "ऊयितः",
        "meaning": "sewn / woven"
      },
      {
        "word": "ऊतिः",
        "meaning": "weaving / web"
      }
    ]
  },
  {
    "row": 83,
    "front": "ऊर्ज",
    "front_clean": "ऊर्ज",
    "artha_sa_hint": "बलप्राणयोर्धारणे",
    "lat_hint": "ऊर्जयति",
    "example": {
      "quote_html": "\"यद्यद्विभूतिमत्सत्त्वं श्रीमदूर्जितमेव वा। तत्तदेवावगच्छ त्वं मम तेजोऽंशसम्भवम्॥\" (श्रीमद्भगवद्गीता १०.४१) तथा च श्रीविष्णुसहस्रनाम्नि (श्लो. १७) — \"उपेन्द्रो वामनः प्रांशुरमोघः शुचिरूर्जितः।\" तथा च श्रीमद्भागवते १०.६०.१० — \"महानुभावैः श्रीमद्भी रूपौदार्यबलौर्जितैः।\" (धातुपाठवृत्तौ — \"ऊर्ज बलप्राणयोर्धारणे चुरादिः परस्मैपदी — ऊर्जयति; बलवान् भवति प्राणिति वा\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "In Bhagavad Gītā 10.41, Lord Kṛṣṇa declares that whatever being possesses glory, splendor, or mighty vigor (ūrjitam — from ūrjayati, to be strong) springs from a spark of His splendor; in the Viṣṇu Sahasranāma, the Lord Himself is called ऊर्जितः (Ūrjitaḥ - the infinitely powerful), and in Śrīmad Bhāgavatam 10.60.10, kings are described as endowed with strength (balorjitaiḥ)."
    },
    "derived_words": [
      {
        "word": "ऊर्जा",
        "meaning": "energy / vigor / vital power"
      },
      {
        "word": "ऊर्जितः",
        "meaning": "mighty / spirited / powerful — also a Name of Lord Viṣṇu in the Viṣṇu Sahasranāma"
      },
      {
        "word": "ऊर्जः",
        "meaning": "strength / the sacred month of Kārttika, known as Ūrja-māsa"
      },
      {
        "word": "ऊर्जस्वी / ऊर्जस्वलः",
        "meaning": "energetic / vigorous / robust"
      }
    ]
  },
  {
    "row": 84,
    "front": "ऊर्णुञ्",
    "front_clean": "ऊर्णुञ्",
    "artha_sa_hint": "आच्छादने",
    "lat_hint": "ऊर्णौति / ऊर्णोति / ऊर्णुते",
    "example": {
      "quote_html": "\"यथोर्णनाभिः सृजते गृह्णते च\" (मुण्डकोपनिषत् १.१.७) तथा च श्रीमद्भागवते ११.२१.३८ — \"यथोर्णनाभिर्हृदयादूर्णामुद्वमते मुखात्...\" (लघुसिद्धान्तकौमुद्याम् अदादिप्रकरणे — \"'ऊर्णोतेर्विभाषा' ७.३.९० इति वृद्धिविकल्पः — ऊर्णौति, ऊर्णोति, ऊर्णुते; प्रोर्णोति = प्रकर्षेण आच्छादयति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam",
      "translation": "Belonging to the 2nd class (Adādi) in Ubhayapada, this root optionally takes vṛddhi or guṇa in Parasmaipada (ūrṇauti / ūrṇoti) and forms ūrṇute in Ātmanepada; from it come ऊर्णा (ūrṇā - wool/covering thread) and ऊर्णनाभिः (ūrṇanābhiḥ - spider, used in Muṇḍaka Upaniṣad 1.1.7 and Śrīmad Bhāgavatam 11.21.38 to illustrate how the Supreme Lord projects and withdraws the universe from Himself)."
    },
    "derived_words": [
      {
        "word": "ऊर्णा",
        "meaning": "wool / soft fleece / the auspicious spiral tuft of hair between the eyebrows of great beings"
      },
      {
        "word": "ऊर्णनाभिः",
        "meaning": "spider — famous Vedāntic metaphor from the Muṇḍaka Upaniṣad and Śrīmad Bhāgavatam"
      },
      {
        "word": "ऊर्णायुः",
        "meaning": "ram / woollen blanket / spider"
      },
      {
        "word": "प्रोर्णुतः",
        "meaning": "completely covered / wrapped"
      }
    ]
  },
  {
    "row": 85,
    "front": "ऊष",
    "front_clean": "ऊष",
    "artha_sa_hint": "रुजायाम्",
    "lat_hint": "ऊषति",
    "example": {
      "quote_html": "\"धर्मार्थौ यत्र न स्यातां शुश्रूषा वापि तद्विधा। तत्र विद्या न वप्तव्या शुभं बीजमिवोषरे॥\" (मनुस्मृतिः २.११२) तथा च चरकसंहितायाम् (सूत्रस्थानम् २५.३९) — \"ऊषरं लवणानामहिततमम्।\" (माधवीयधातुवृत्तौ — \"ऊष रुजायां भ्वादिः परस्मैपदी — ऊषति; रुजा रोगः; ऊषति रुजति शस्यानीति ऊषरम्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Dhātuvṛtti · Manu Smṛti",
      "translation": "Meaning to be diseased or afflicted (rujāyām), this 1st-class root (ūṣati) yields ऊषरम् (ūṣaram - barren, saline, or \"diseased\" soil in which crops cannot grow); Manusmṛti 2.112 states that sacred knowledge should not be imparted where there is neither righteousness nor service, just as good seed is not sown in barren soil (ūṣare)."
    },
    "derived_words": [
      {
        "word": "ऊषरम्",
        "meaning": "barren, saline, or unproductive soil — literally \"afflicted\" land"
      },
      {
        "word": "ऊषः",
        "meaning": "saline earth / dawn / cavity"
      },
      {
        "word": "ऊषणम्",
        "meaning": "black pepper / pungent spice — as in Āyurveda's tryūṣaṇa"
      }
    ]
  },
  {
    "row": 86,
    "front": "ऊह",
    "front_clean": "ऊह",
    "artha_sa_hint": "वितर्के",
    "lat_hint": "ऊहते",
    "example": {
      "quote_html": "\"सर्वस्य चाहं हृदि सन्निविष्टो मत्तः स्मृतिर्ज्ञानमपोहनं च।\" (श्रीमद्भगवद्गीता १५.१५ — 'अप + ऊह + ल्युट्' इत्यनेन अपोहनम्) तथा च महाभारते अनुशासनपर्वणि १३.१४५.४३ — \"इमे मनुष्या दृश्यन्ते ऊहापोहविशारदाः। ज्ञानविज्ञानसम्पन्नाः प्रजावन्तोऽथ कोविदाः॥\" तथा च प्रसिद्धसुभाषिते — \"अनुक्तमप्यूहति पण्डितो जनः।\" (धातुपाठवृत्तौ — \"ऊह वितर्के भ्वादिः आत्मनेपदी — ऊहते; सन्देहाद् विचारो वितर्कः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mahābhārata · Dhātupāṭha-vṛtti",
      "translation": "In Bhagavad Gītā 15.15, Lord Kṛṣṇa says: \"From Me come memory, knowledge, and reasoning/removal of doubt (apohanam — derived from apa + ūh)\"; and in Mahābhārata 13.145.43, wise humans are described as skilled in logical deliberation and critical analysis (ūhāpoha-viśāradāḥ)."
    },
    "derived_words": [
      {
        "word": "ऊहः",
        "meaning": "reasoning / logical inference / adaptation of Vedic mantras in Mīmāṁsā"
      },
      {
        "word": "अपोहः / अपोहनम्",
        "meaning": "elimination of doubt / negation / critical discernment — as in Bhagavad Gītā 15.15"
      },
      {
        "word": "ऊहापोहः",
        "meaning": "deliberation of pros and cons / critical analysis"
      },
      {
        "word": "व्यूहः",
        "meaning": "military formation like Cakravyūha / the fourfold divine emanations Caturvyūha"
      },
      {
        "word": "समूहः",
        "meaning": "group / multitude / collection"
      },
      {
        "word": "प्रत्यूहः",
        "meaning": "obstacle / impediment"
      },
      {
        "word": "अनूह्यः",
        "meaning": "inconceivable / beyond speculation"
      }
    ]
  },
  {
    "row": 87,
    "front": "ऋ",
    "front_clean": "ऋ",
    "artha_sa_hint": "गतौ",
    "lat_hint": "इयर्ति",
    "example": {
      "quote_html": "\"यो धृष्णुना शवसा बाधते तम इयर्ति रेणुं बृहदर्हरिष्वणिः।\" (ऋग्वेदः १.५६.४) तथा च ऋग्वेदे ९.६८.१ — \"अयं दिव इयर्ति विश्वमा रजः सोमः पुनानः कलशेषु सीदति।\" (माधवीयधातुवृत्तौ — \"जुहोत्यादिः परस्मैपदी अनिट्; 'अर्तिपिपर्त्योश्च' ७.४.७७ इति अभ्यासस्य इत्वम् — इयर्ति, इयृतः, इयरति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Dhātuvṛtti · Ṛgveda",
      "translation": "Belonging to the 3rd class (Juhotyādi), ऋ reduplicates with i by Pāṇini 7.4.77 to form इयर्ति (iyarti - moves, raises, sets in motion); in Ṛgveda 1.56.4, Indra dispels darkness with bold strength and raises/stirs up (iyarti) a vast cloud of dust."
    },
    "derived_words": [
      {
        "word": "ऋतम्",
        "meaning": "eternal cosmic order / truth / right path"
      },
      {
        "word": "ऋतुः",
        "meaning": "season / natural cycle / fixed time"
      },
      {
        "word": "आर्यः",
        "meaning": "noble / venerable / righteous"
      },
      {
        "word": "अरिः",
        "meaning": "enemy / adversary"
      },
      {
        "word": "अरः",
        "meaning": "spoke of a wheel"
      },
      {
        "word": "अर्णवः",
        "meaning": "ocean — surging/moving waters"
      },
      {
        "word": "अरण्यम्",
        "meaning": "forest / wilderness"
      }
    ]
  },
  {
    "row": 88,
    "front": "ऋच्छ",
    "front_clean": "ऋच्छ",
    "artha_sa_hint": "गतौ",
    "lat_hint": "ऋच्छति",
    "example": {
      "quote_html": "\"अनिग्रहाच्चेन्द्रियाणां नरः पतनमृच्छति।\" (याज्ञवल्क्यस्मृतिः ३.२१९) तथा च विष्णुपुराणे ६.१.८ — \"धर्मश्चतुष्पाद्भगवान्यस्मिन्विप्लवमृच्छति॥\" (माधवीयधातुवृत्तौ — \"ऋच्छ गतौ भ्वादिः सेट्; संयोगपरत्वात् लघु-उपधाभावाद् गुणो न भवति — ऋच्छति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Dhātuvṛtti · Viṣṇu Purāṇa",
      "translation": "Unlike 1st-class ऋ (aniṭ), ऋच्छ (1P) is seṭ, yet because the vowel ऋ is followed by the conjunct च्छ् (making it heavy), it does not take guṇa and also conjugates as ऋच्छति (ṛcchati - goes/moves toward); Yājñavalkya Smṛti 3.219 warns that by failing to restrain the senses, a person goes toward (ṛcchati) downfall."
    },
    "derived_words": [
      {
        "word": "ऋच्छनम्",
        "meaning": "going / moving toward / encountering"
      },
      {
        "word": "ऋच्छितः",
        "meaning": "reached / attained"
      }
    ]
  },
  {
    "row": 89,
    "front": "ऋच्छ",
    "front_clean": "ऋच्छ",
    "artha_sa_hint": "गतीन्द्रियप्रलयमूर्तीभावेषु",
    "lat_hint": "ऋच्छति",
    "example": {
      "quote_html": "\"धर्मश्चतुष्पाद्भगवान्यस्मिन्विप्लवमृच्छति।\" (विष्णुपुराणम् ६.१.८) तथा च श्रीमद्भागवते ३.२९.२३ — \"भूतेषु बद्धवैरस्य न मनः शान्तिमृच्छति॥\" (माधवीयधातुवृत्तौ — \"तुदादिः परस्मैपदी सेट् — ऋच्छति; गच्छति, इन्द्रियप्रलयं मोहं वा प्राप्नोति, काठिन्यं मूर्तीभावं वा भजते\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti · Dhātuvṛtti",
      "translation": "Belonging to the 6th class (Tudādi), ऋच्छति (ṛcchati) extends beyond simple movement to mean falling into dissolution/failure of faculties (indriya-pralaya, akin to fainting) or congealing/assuming solid form (mūrtī-bhāva), as seen in Viṣṇu Purāṇa 6.1.8 where four-legged Dharma falls into decline (viplavam ṛcchati) in Kali-yuga."
    },
    "derived_words": [
      {
        "word": "ऋच्छनम्",
        "meaning": "falling into stupor or fainting / congealing into solid form"
      },
      {
        "word": "ऋच्छितः",
        "meaning": "stupefied / fallen into decline / solidified"
      },
      {
        "word": "ऋच्छा",
        "meaning": "encountering / failure of faculties / assuming concrete form"
      }
    ]
  },
  {
    "row": 90,
    "front": "ऋ",
    "front_clean": "ऋ",
    "artha_sa_hint": "गतौ प्रापणे च",
    "lat_hint": "ऋच्छति",
    "example": {
      "quote_html": "\"एषा ब्राह्मी स्थितिः पार्थ नैनां प्राप्य विमुह्यति। स्थित्वास्यामन्तकालेऽपि ब्रह्मनिर्वाणमृच्छति॥\" (श्रीमद्भगवद्गीता २.७२) तथा च श्रीमद्भागवते ३.२९.२३ — \"द्विषतः परकाये मां मानिनो भिन्नदर्शिनः। भूतेषु बद्धवैरस्य न मनः शान्तिमृच्छति॥\" (धातुपाठवृत्तौ — \"भ्वादिः परस्मैपदी अनिट्; 'पाघ्राध्मा... ऋति...' ७.३.७८ इति सूत्रेण शिति 'ऋच्छ' आदेशः — ऋच्छति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "In the 1st class (Bhvādi), Pāṇini 7.3.78 replaces ऋ with ऋच्छ् to yield ऋच्छति (ṛcchati - attains/goes to); in Bhagavad Gītā 2.72, one established in the Brāhmī state even at the hour of death attains (ṛcchati) brahma-nirvāṇa, while in Śrīmad Bhāgavatam 3.29.23, the mind of one who hates the Lord in other beings never attains (ṛcchati) peace."
    },
    "derived_words": [
      {
        "word": "अर्पणम् / समर्पणम्",
        "meaning": "offering / dedication / surrender — from the causative arpayati, \"causes to reach\""
      },
      {
        "word": "अर्पितः / समर्पितः",
        "meaning": "offered / dedicated — as in Bhagavad Gītā 8.7 mayy arpita-mano-buddhiḥ"
      },
      {
        "word": "आर्तः",
        "meaning": "distressed / afflicted — one of the four types of devotees in Bhagavad Gītā 7.16"
      },
      {
        "word": "आर्तिः",
        "meaning": "distress / pain / intense longing"
      },
      {
        "word": "ऋणम्",
        "meaning": "debt / sacred obligation — deva-ṛṇa, ṛṣi-ṛṇa, pitṛ-ṛṇa"
      },
      {
        "word": "प्रत्यर्पणम्",
        "meaning": "restoring / returning"
      }
    ]
  },
  {
    "row": 91,
    "front": "ऋधु",
    "front_clean": "ऋधु",
    "artha_sa_hint": "वृद्धौ",
    "lat_hint": "ऋध्यति",
    "example": {
      "quote_html": "\"तस्मात्त्वमुत्तिष्ठ यशो लभस्व जित्वा शत्रून्भुङ्क्ष्व राज्यं समृद्धम्।\" (श्रीमद्भगवद्गीता ११.३३) तथा च गीतायाम् ११.२९ — \"यथा प्रदीप्तं ज्वलनं पतङ्गा विशन्ति नाशाय समृद्धवेगाः।\" तथा च श्रीविष्णुसहस्रनाम्नि — \"ऋद्धः स्पष्टाक्षरो मन्त्रश्चन्द्रांशुर्भास्करद्युतिः।\" तथा च श्रीमद्भागवते ९.२१.१२ (रन्तिदेवस्तुतौ) — \"न कामयेऽहं गतिमीश्वरात्पराम् अष्टर्द्धियुक्तामपुनर्भवं वा।\" (माधवीयधातुवृत्तौ — \"दिवादिः पुषादिः अकर्मकः — ऋध्यति; लुङि 'पुषादिद्युताद्यृदितः परस्मैपदेषु' ३.१.५५ इति अङ् — आर्धत्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
      "translation": "In Bhagavad Gītā 11.33, Lord Kṛṣṇa tells Arjuna to conquer his foes and enjoy a prosperous (samṛddham) kingdom; in Śrīmad Bhāgavatam 9.21.12, King Rantideva declares he does not desire even the supreme state endowed with the eightfold mystic opulences (aṣṭa-ṛddhi), and in the Viṣṇu Sahasranāma, the Lord is called ऋद्धः (Ṛddhaḥ — ever-prosperous and full)."
    },
    "derived_words": [
      {
        "word": "ऋद्धिः",
        "meaning": "prosperity / abundance / mystic opulence; also Goddess Ṛddhi, consort of Lord Gaṇeśa"
      },
      {
        "word": "ऋद्धः",
        "meaning": "prosperous / full / thriving — Name of Lord Viṣṇu in the Viṣṇu Sahasranāma"
      },
      {
        "word": "समृद्धिः",
        "meaning": "great prosperity / affluence / flourishing growth"
      },
      {
        "word": "समृद्धः",
        "meaning": "abundant / rich / flourishing — as in Bhagavad Gītā 11.33 rājyaṁ samṛddham"
      },
      {
        "word": "अष्टर्द्धिः",
        "meaning": "the eightfold mystic opulences, as in Śrīmad Bhāgavatam 9.21.12"
      },
      {
        "word": "ऋद्धिमत्",
        "meaning": "wealthy / prosperous"
      }
    ]
  },
  {
    "row": 92,
    "front": "ऋधु",
    "front_clean": "ऋधु",
    "artha_sa_hint": "वृद्धौ",
    "lat_hint": "ऋध्नोति",
    "example": {
      "quote_html": "\"अवाप्य भूमावसपत्नमृद्धं राज्यं सुराणामपि चाधिपत्यम्।\" (श्रीमद्भगवद्गीता २.८) तथा च तैत्तिरीयसंहितायां शतपथब्राह्मणे च — \"य एवं वेद प्रजया पशुभिर्ब्रह्मवर्चसेन ऋध्नोति\" / \"ऋध्नोत्येव\" (माधवीयधातुवृत्तौ — \"स्वादिः परस्मैपदी श्नुविकरणः — ऋध्नोति, ऋध्नुतः, ऋध्नुवन्ति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Mādhavīya Dhātuvṛtti · Dhātuvṛtti",
      "translation": "In the 5th class (Svādi), this root takes the śnu suffix to form ऋध्नोति (ṛdhnoti — prospers, thrives, succeeds), a staple formula across Vedic Brāhmaṇa texts (\"He verily prospers in progeny, wealth, and spiritual luster\"); its kta-participle ऋद्धम् (ṛddham) appears in Bhagavad Gītā 2.8 (\"a prosperous, unrivalled kingdom on earth\")."
    },
    "derived_words": [
      {
        "word": "ऋद्धम्",
        "meaning": "prosperous / unrivalled — as in Bhagavad Gītā 2.8 ṛddhaṁ rājyam"
      },
      {
        "word": "ऋध्नुवन्",
        "meaning": "thriving / increasing"
      },
      {
        "word": "ऋधक्",
        "meaning": "Vedic adverb meaning \"prosperously / separately / apart\""
      },
      {
        "word": "अर्धनम्",
        "meaning": "causing to increase or prosper — from the causative ardhayati"
      },
      {
        "word": "समृद्धत्वम्",
        "meaning": "state of abundance"
      }
    ]
  },
  {
    "row": 93,
    "front": "ॠ",
    "front_clean": "ॠ",
    "artha_sa_hint": "गतौ",
    "lat_hint": "ऋणाति",
    "example": {
      "quote_html": "\"ऋणाति पन्थानम्\" (माधवीयधातुवृत्तौ / सिद्धान्तकौमुद्यां क्र्यादिप्रकरणे — \"ॠ गतौ क्र्यादिः परस्मैपदी; 'प्वादीनां ह्रस्वः' ७.३.८० इति ह्रस्वत्वे णत्वे च कृते — ऋणाति, ऋणीतः, ऋणन्ति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Dhātuvṛtti",
      "translation": "Belonging to the 9th class (Kryādi), ॠ shortens its vowel to ऋ before śnā by Pāṇini 7.3.80 (pvādīnāṁ hrasvaḥ) and undergoes retroflexion (ṇatva) to form ऋणाति (ṛṇāti — goes, moves); finite forms of this 9th-class root are exceedingly rare in the epics and Purāṇas and are preserved primarily in the Vedic and Pāṇinian grammatical tradition."
    },
    "derived_words": [
      {
        "word": "अरणम्",
        "meaning": "going / moving"
      },
      {
        "word": "अरिता / अरीता",
        "meaning": "one who goes or moves"
      },
      {
        "word": "ऋणन्",
        "meaning": "moving — present participle"
      }
    ]
  },
  {
    "row": 94,
    "front": "एजृ",
    "front_clean": "एजृ",
    "artha_sa_hint": "कम्पने",
    "lat_hint": "एजति",
    "example": {
      "quote_html": "तदेजति तन्नैजति तद्दूरे तद्वन्तिके। तदन्तरस्य सर्वस्य तदु सर्वस्यास्य बाह्यतः॥\" (ईशावास्योपनिषत् ५) तथा च ईशावास्योपनिषदि ४ — \"अनेजदेकं मनसो जवीयो नैनद्देवा आप्नुवन्पूर्वमर्षत्।\" तथा च कठोपनिषदि २.३.२ — \"यदिदं किञ्च जगत्सर्वं प्राण एजति निःसृतम्।\" (धातुपाठवृत्तौ — \"भ्वादिः परस्मैपदी — एजति; कम्पते चलति वा\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Dhātupāṭha-vṛtti",
      "translation": "In Īśāvāsya Upaniṣad 4–5, the Supreme Reality is paradoxically described as unmoving (anejat), yet \"It moves/vibrates (ejati) and It moves not (na ejati)\"; in Kaṭha Upaniṣad 2.3.2, this entire universe that has emerged from Prāṇa (Brahman) trembles and moves (ejati) within it."
    },
    "derived_words": [
      {
        "word": "अनेजत्",
        "meaning": "unmoving / motionless / immutable — famous Upaniṣadic epithet of Brahman in Īśāvāsya Upaniṣad 4"
      },
      {
        "word": "एजत्",
        "meaning": "trembling / vibrating / living"
      },
      {
        "word": "एजनम्",
        "meaning": "shaking / trembling / vibration"
      },
      {
        "word": "एजितः",
        "meaning": "shaken / agitated"
      },
      {
        "word": "प्रेजत्",
        "meaning": "trembling intensely"
      }
    ]
  },
  {
    "row": 95,
    "front": "एध",
    "front_clean": "एध",
    "artha_sa_hint": "वृद्धौ",
    "lat_hint": "एधते",
    "example": {
      "quote_html": "\"अधर्मेणैधते तावत्ततो भद्राणि पश्यति। ततः सपत्नाञ्जयति समूलस्तु विनश्यति॥\" (मनुस्मृतिः ४.१७४ / महाभारते च प्रसिद्धः श्लोकः) तथा च महाभारते (शान्तिपर्वणि) — \"धर्मेणैधते श्रीः\" तथा च पाणिनीये (अष्टाध्यायी ६.१.८९ 'एत्येधत्यूठ्सु' इति सूत्रवृत्तौ) — \"उप + एधते = उपैधते\" (माधवीयधातुवृत्तौ — \"भ्वादिः आत्मनेपदी सेट् — एधते, एधेते, एधन्ते; समेधते = वर्धते\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mahābhārata · Mādhavīya Dhātuvṛtti · Dhātuvṛtti",
      "translation": "In Manusmṛti 4.174 (also echoed in the Mahābhārata), it is warned: \"Through unrighteousness a person prospers (edhate) for a while, sees good fortune, and conquers rivals—yet eventually perishes down to the very root.\" (Note: Do not confuse this root with एधस् meaning firewood in Gītā 4.37, which comes from इन्ध्.)"
    },
    "derived_words": [
      {
        "word": "एधमानः",
        "meaning": "prospering / growing / flourishing"
      },
      {
        "word": "एधितः / समेधितः",
        "meaning": "grown / nourished / raised / prospered"
      },
      {
        "word": "एधनम् / समेधनम्",
        "meaning": "growth / thriving / increasing"
      },
      {
        "word": "एधतुः",
        "meaning": "prosperity / increase"
      }
    ]
  },
  {
    "row": 96,
    "front": "ओज",
    "front_clean": "ओज",
    "artha_sa_hint": "सामर्थ्ये",
    "lat_hint": "ओजयति",
    "example": {
      "quote_html": "\"गामाविश्य च भूतानि धारयाम्यहमोजसा।\" (श्रीमद्भगवद्गीता १५.१३) तथा च श्रीविष्णुसहस्रनाम्नि — \"ओजस्तेजोद्युतिधरः प्रकाशात्मा प्रतापनः।\" तथा च श्रीमद्भागवते १.१६.२७ — \"ओजस्तेजो बलं भगः\" (माधवीयधातुवृत्तौ — \"ओज सामर्थ्ये चुरादिः कथादिः अदन्तः — ओजयति; समर्थो भवति बलवान् भवति वा\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
      "translation": "Belonging to the kathādi subgroup of the 10th class (Curādi), ओजयति (ojayati — is able, displays vitality/strength) is the root behind ओजस् (ojas — vital energy and power); in Bhagavad Gītā 15.13, Lord Kṛṣṇa states: \"Entering the earth, I sustain all beings by My vital energy (ojasā),\" and in the Viṣṇu Sahasranāma, He is praised as Ojas-tejo-dyutidharaḥ (the bearer of strength, splendor, and radiance)."
    },
    "derived_words": [
      {
        "word": "ओजस्",
        "meaning": "vital energy / bodily vigor / spiritual potency / forceful poetic style in Alaṅkāraśāstra"
      },
      {
        "word": "ओजस्वी / ओजस्विन्",
        "meaning": "vigorous / radiant / spirited / mighty"
      },
      {
        "word": "ओजस्विता",
        "meaning": "vitality / dynamism"
      },
      {
        "word": "ओजस्तेजोद्युतिधरः",
        "meaning": "Name of Lord Viṣṇu in the Viṣṇu Sahasranāma — bearer of vital power, splendor, and radiance"
      },
      {
        "word": "निरोजस् / हतौजस्",
        "meaning": "devoid of vigor / drained of strength"
      }
    ]
  },
  {
    "row": 97,
    "front": "ओणृ",
    "front_clean": "ओणृ",
    "artha_sa_hint": "अपनयने",
    "lat_hint": "ओणति",
    "example": {
      "quote_html": "\"ओणति अपनयति द्रव्यम्\" (माधवीयधातुवृत्तौ / सिद्धान्तकौमुद्यां भ्वादिप्रकरणे — \"ओणृ अपनयने भ्वादिः परस्मैपदी सेट्; ऋदित्त्वाच्चङि उपधाह्रस्वो न भवति — ओणति, ओणतः, ओणन्ति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Dhātuvṛtti",
      "translation": "This 1st-class root (ओणति — takes away, removes, abstracts) is virtually absent from the epics and Purāṇas and is preserved chiefly in the Pāṇinian grammatical tradition (Mādhavīyadhātuvṛtti and Siddhānta Kaumudī), where its ऋ-marker (ṛdit) illustrates Pāṇini 7.4.2 (blocking vowel shortening in the causative aorist)."
    },
    "derived_words": [
      {
        "word": "ओणनम्",
        "meaning": "taking away / removing / abstracting"
      },
      {
        "word": "ओणितः",
        "meaning": "taken away / removed"
      },
      {
        "word": "ओणिता",
        "meaning": "remover"
      }
    ]
  },
  {
    "row": 98,
    "front": "कटे",
    "front_clean": "कटे",
    "artha_sa_hint": "वर्षावरणयोः",
    "lat_hint": "कटति",
    "example": {
      "quote_html": "\"कटति वर्षति देवः; कटति आवृणोति गृहम्\" (माधवीयधातुवृत्तौ — \"कटे वर्षावरणयोः भ्वादिः परस्मैपदी सेट्; एदित्त्वात् सिचि वृद्धिर्निषिध्यते — कटति; कटति आवृणोतीति कटः, कटिः, कटकम्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Dhātuvṛtti",
      "translation": "Meaning to rain/flow down or to cover/enclose, कटति (kaṭati) has an ए-marker (edit) that blocks vṛddhi in the luṅ aorist (akaṭīt); while finite forms are mainly grammatical, its classic nouns—कटः (woven mat covering the floor, or an elephant's temple flowing with mada), कटिः (waist), and कटकम् (bracelet/encampment)—appear constantly across the Rāmāyaṇa, Mahābhārata, and Śrīmad Bhāgavatam."
    },
    "derived_words": [
      {
        "word": "कटः",
        "meaning": "woven grass mat covering the floor / hip / an elephant's temple flowing with mada"
      },
      {
        "word": "कटिः / कटी",
        "meaning": "waist / hip — that which is covered by garments"
      },
      {
        "word": "कटकम्",
        "meaning": "gold bracelet / royal army encampment / mountain slope"
      },
      {
        "word": "कटाहः",
        "meaning": "cauldron / frying pan / hemispherical shell of the universe, as in brahmāṇḍa-kaṭāha"
      },
      {
        "word": "कटनम्",
        "meaning": "raining / covering"
      }
    ]
  },
  {
    "row": 99,
    "front": "कठि",
    "front_clean": "कठि",
    "artha_sa_hint": "शोके",
    "lat_hint": "कण्ठते",
    "example": {
      "quote_html": "\"यास्यत्यद्य शकुन्तलेति हृदयं संस्पृष्टमुत्कण्ठया।\" (अभिज्ञानशाकुन्तलम् ४.६) तथा च श्रीमद्भागवते (दशमस्कन्धे विरहप्रसङ्गे) वाल्मीकिरामायणे च — \"उत्कण्ठिताः\" / \"सोत्कण्ठम्\" (माधवीयधातुवृत्तौ — \"कठि शोके भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — कण्ठते; उत्पूर्वः — उत्कण्ठते, बन्धुं स्मरन् शोचति आकुलो भवति वा\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhāgavatam · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti",
      "translation": "Taking the nasal augment num because of its इ-marker (idit), कठि forms कण्ठते (kaṇṭhate) and far more commonly उत्कण्ठते (utkaṇṭhate — yearns anxiously, pines with sorrow); in Kālidāsa's Śākuntalam 4.6, Sage Kaṇva says his heart is touched with anxious longing (utkaṇṭhayā) at Śakuntalā's departure, a sentiment and word echoed throughout the Rāmāyaṇa and the Gopīs' separation in the Bhāgavatam."
    },
    "derived_words": [
      {
        "word": "उत्कण्ठा",
        "meaning": "anxious longing / intense yearning — prominent in bhakti poetry and the Gopīs' mood of separation"
      },
      {
        "word": "उत्कण्ठितः",
        "meaning": "anxious / yearning / pining for someone"
      },
      {
        "word": "सोत्कण्ठम्",
        "meaning": "eagerly / with deep longing"
      },
      {
        "word": "निरुत्कण्ठः",
        "meaning": "free from anxiety or longing"
      },
      {
        "word": "कण्ठः",
        "meaning": "throat / neck — linked to कठि in the Uṇādi tradition as the place where grief and longing choke the voice"
      }
    ]
  },
  {
    "row": 100,
    "front": "कठि",
    "front_clean": "कठि",
    "artha_sa_hint": "शोके",
    "lat_hint": "कण्ठयति",
    "example": {
      "quote_html": "\"कण्ठयति बन्धुम्\" / \"उत्कण्ठयति चेतः\" (माधवीयधातुवृत्तौ — \"कठि शोके चुरादिः युजादिः; इदित्त्वान्नुमागमः, युजादित्वाद्विकल्पेन णिच् — कण्ठयति, पक्षे कण्ठति; स्मरणपूर्वकं शोचति, शोकं जनयति वा\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Dhātuvṛtti",
      "translation": "Belonging to the yuj-ādi subgroup in the 10th class (Curādi), this root also inserts a nasal due to its i-marker to form कण्ठयति (kaṇṭhayati — mourns, grieves for, or fills with longing; optionally कण्ठति without ṇic); with उत्, उत्कण्ठयति means to cause anxious yearning or sorrow in another."
    },
    "derived_words": [
      {
        "word": "उत्कण्ठनम्",
        "meaning": "causing anxious longing / grieving over"
      },
      {
        "word": "कण्ठितः",
        "meaning": "mourned / grieved for"
      },
      {
        "word": "उत्कण्ठकः",
        "meaning": "that which arouses yearning or sorrow"
      },
      {
        "word": "कण्ठयिता",
        "meaning": "one who mourns or fills another with longing"
      }
    ]
  },
  {
    "row": 101,
    "front": "कडि",
    "front_clean": "कडि",
    "artha_sa_hint": "भेदे",
    "lat_hint": "कण्डयति",
    "example": {
      "quote_html": "\"पञ्च सूना गृहस्थस्य चुल्ली पेषण्युपस्करः। कण्डनी चोदकुम्भश्च बध्यते यास्तु वाहयन्॥\" (मनुस्मृतिः ३.६८) तथा च वाल्मीकिरामायणे — \"अयोध्याकाण्डम् / सुन्दरकाण्डम्\" (माधवीयधातुवृत्तौ — \"कडि भेदे चुरादिः परस्मैपदी; इदित्त्वान्नुमागमः — कण्डयति; तण्डुलान् कण्डयति; कण्ड्यते भिद्यतेऽनयेति कण्डनी; कण्डयति भिनत्ति विभागं करोतीति काण्डः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mādhavīya Dhātuvṛtti · Dhātuvṛtti",
      "translation": "Taking the nasal augment num because of its i-marker (idit), this 10th-class root forms कण्डयति (kaṇḍayati — breaks apart, pounds, husks grain); Manusmṛti 3.68 lists the husking mortar (kaṇḍanī) among the five domestic implements where unintentional harm to tiny creatures occurs, while the Uṇādi tradition connects kāṇḍa (a divided section/chapter, as in the Kāṇḍas of the Vālmīki Rāmāyaṇa) to this root."
    },
    "derived_words": [
      {
        "word": "कण्डनी",
        "meaning": "mortar for husking grain"
      },
      {
        "word": "कण्डनम्",
        "meaning": "pounding / husking / threshing"
      },
      {
        "word": "काण्डः / काण्डम्",
        "meaning": "a divided section or chapter, e.g., Ayodhyākāṇḍa, Sundarakāṇḍa / arrow / stem"
      },
      {
        "word": "कण्डितः",
        "meaning": "broken / pounded"
      }
    ]
  },
  {
    "row": 102,
    "front": "कडि - 2",
    "front_clean": "कडि",
    "artha_sa_hint": "तुषापकरणे",
    "lat_hint": "कण्डते",
    "example": {
      "quote_html": "\"व्रीहीन् कण्डते\" (माधवीयधातुवृत्तौ — \"कडि तुषापकरणे भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — कण्डते; तुषापकरणं कण्डनम्\") तथा च मनुस्मृतौ ३.६८ — \"कण्डनी चोदकुम्भश्च\" (कण्ड्यते तुषोऽस्यामिति कण्डनी)",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Mādhavīya Dhātuvṛtti · Dhātuvṛtti · Manu Smṛti",
      "translation": "While the 10P entry (कण्डयति) denotes breaking/splitting in general, this 1st-class Ātmanepada root (कण्डते — kaṇḍate) specifically means separating the husk or chaff (tuṣa) from grain; finite usages are chiefly preserved in grammatical texts (Dhātuvṛtti), while the derived nouns kaṇḍanam (husking) and kaṇḍanī (mortar, Manusmṛti 3.68) are standard across Dharmaśāstra and Purāṇic literature."
    },
    "derived_words": [
      {
        "word": "कण्डनम्",
        "meaning": "separating chaff from grain"
      },
      {
        "word": "कण्डनी",
        "meaning": "wooden mortar"
      },
      {
        "word": "कण्डितः",
        "meaning": "husked / winnowed"
      }
    ]
  },
  {
    "row": 103,
    "front": "कत्थ",
    "front_clean": "कत्थ",
    "artha_sa_hint": "आत्मश्लाघायाम्",
    "lat_hint": "कत्थते",
    "example": {
      "quote_html": "\"किं वृथा विकत्थसे\" / \"विकत्थनः\" (महाभारते कर्णपर्वणि विराटपर्वणि च, तथा वाल्मीकिरामायणे युद्धकाण्डे च युद्धप्रसङ्गेषु बहुशः प्रयुक्तम्) तथा च महाभारते — \"अकत्थनः\" (शूरस्य विशेषणम्) (माधवीयधातुवृत्तौ — \"कत्थ आत्मश्लाघायां भ्वादिः आत्मनेपदी अकर्मकः — कत्थते; विपूर्वः — विकत्थते, आत्मप्रशंसां करोति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Mādhavīya Dhātuvṛtti",
      "translation": "Meaning to brag or engage in self-praise (ātma-ślāghā), कत्थते (katthate) and especially its prefixed form विकत्थते (vikatthate) appear frequently in the battle dialogues of the Mahābhārata (such as Śalya rebuking Karṇa as vikatthanaḥ, a boaster) and the Yuddhakāṇḍa of the Vālmīki Rāmāyaṇa, whereas noble warriors are praised as akatthanaḥ (free from boasting)."
    },
    "derived_words": [
      {
        "word": "कत्थनम् / विकत्थनम्",
        "meaning": "boasting / bragging / self-praise"
      },
      {
        "word": "विकत्थनः",
        "meaning": "a boaster — frequently used in battle taunts in the Mahābhārata"
      },
      {
        "word": "अकत्थनः",
        "meaning": "modest / free from boasting — an epithet of a true hero"
      }
    ]
  },
  {
    "row": 104,
    "front": "कथ",
    "front_clean": "कथ",
    "artha_sa_hint": "वाक्यप्रबन्धे",
    "lat_hint": "कथयति",
    "example": {
      "quote_html": "\"विस्तरेणात्मनो योगं विभूतिं च जनार्दन। भूयः कथय तृप्तिर्हि शृण्वतो नास्ति मेऽमृतम्॥\" (श्रीमद्भगवद्गीता १०.१८) तथा च गीतायाम् १०.९ — \"मच्चित्ता मद्गतप्राणा बोधयन्तः परस्परम्। कथयन्तश्च मां नित्यं तुष्यन्ति च रमन्ति च॥\" तथा च श्रीमद्भागवते १०.३१.९ (गोपीगीतम्) — \"तव कथामृतं तप्तजीवनं कविभिरीडितं कल्मषापहम्।\" तथा च भागवते १.२.१७ — \"शृण्वतां स्वकथाः कृष्णः पुण्यश्रवणकीर्तनः।\" (धातुपाठवृत्तौ — \"चुरादिः कथादिः; अदन्तत्वात् 'अतो लोपः' ६.४.४८ इति अलोपे वृद्ध्यभावः — कथयति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Dhātupāṭha-vṛtti",
      "translation": "As the lead root of the kathādi subgroup, कथ ends in अ and therefore avoids vṛddhi to form कथयति (kathayati — narrates/tells); in Bhagavad Gītā 10.18, Arjuna begs Kṛṣṇa: \"Tell (kathaya) me again in detail of Your mystic power and glories,\" in Gītā 10.9 devotees constantly converse about (kathayantaḥ) Him, and in Śrīmad Bhāgavatam 10.31.9 the Gopīs praise the nectar of His narrations (kathāmṛtam)."
    },
    "derived_words": [
      {
        "word": "कथा",
        "meaning": "sacred story / narration / discourse, e.g., Harikathā, Kathāmṛtam"
      },
      {
        "word": "कथनम्",
        "meaning": "narrating / telling / statement"
      },
      {
        "word": "कथितः",
        "meaning": "told / described"
      },
      {
        "word": "कथ्यः",
        "meaning": "fit to be narrated"
      },
      {
        "word": "कथकः",
        "meaning": "storyteller / classical Kathak dancer"
      }
    ]
  },
  {
    "row": 105,
    "front": "कपि",
    "front_clean": "कपि",
    "artha_sa_hint": "चलने",
    "lat_hint": "कम्पते",
    "example": {
      "quote_html": "\"स्वधर्ममपि चावेक्ष्य न विकम्पितुमर्हसि।\" (श्रीमद्भगवद्गीता २.३१) तथा च महाभारते वाल्मीकिरामायणे च युद्धप्रसङ्गेषु — \"चकम्पे मेदिनी\" (लिट्लकारः) तथा च सुन्दरकाण्डे — \"प्रकम्पमाना\" (अशोकवने सीता) (माधवीयधातुवृत्तौ — \"कपि चलने भ्वादिः आत्मनेपदी अकर्मकः; इदित्त्वान्नुमागमः — कम्पते; वातेन शाखा कम्पते\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Vālmīki Rāmāyaṇa · Mahābhārata",
      "translation": "Because of its i-marker (idit), कपि inserts a nasal (नुम्) to form कम्पते (kampate — trembles, shakes, wavers); in Bhagavad Gītā 2.31, Lord Kṛṣṇa tells Arjuna: \"Looking also to your own svadharma, you ought not to waver or tremble (na vikampitum arhasi),\" while the Mahābhārata and Rāmāyaṇa regularly use cakampe (\"the earth trembled\") and prakampamānā (\"trembling\")."
    },
    "derived_words": [
      {
        "word": "कम्पः / कम्पनम्",
        "meaning": "trembling / shaking / vibration"
      },
      {
        "word": "भूकम्पः",
        "meaning": "earthquake"
      },
      {
        "word": "अकम्पः / अकम्पितः",
        "meaning": "unshaken / steady / steadfast"
      },
      {
        "word": "विकम्पः",
        "meaning": "wavering / hesitation"
      },
      {
        "word": "प्रकम्पितः",
        "meaning": "violently shaken"
      }
    ]
  },
  {
    "row": 106,
    "front": "कवृ",
    "front_clean": "कवृ",
    "artha_sa_hint": "वर्णे",
    "lat_hint": "कवते",
    "example": {
      "quote_html": "\"कविं पुराणमनुशासितारमणोरणीयांसमनुस्मरेद्यः।\" (श्रीमद्भगवद्गीता ८.९) तथा च गीतायाम् १०.३७ — \"मुनीनामप्यहं व्यासः कवीनामुशना कविः।\" तथा च श्रीमद्भागवते १.१.१ — \"तेने ब्रह्म हृदा य आदिकवये मुह्यन्ति यत्सूरयः।\" तथा च ईशावास्योपनिषदि ८ — \"कविर्मनीषी परिभूः स्वयम्भूः।\" (माधवीयधातुवृत्तौ — \"कवृ वर्णे भ्वादिः आत्मनेपदी; वर्णो वर्णनं स्तुतिर्वा — कवते; कवते वर्णयति क्रान्तदर्शी भवतीति कविः / काव्यम्\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
      "translation": "Meaning to depict, praise, or envision poetically (कवते — kavate), this root gives the celebrated word कविः (kaviḥ — omniscient seer/poet); in Bhagavad Gītā 8.9 the Supreme Lord is meditated upon as the ancient Seer (kavim purāṇam), in Gītā 10.37 Kṛṣṇa identifies Himself as Uśanā (Śukrācārya) among the seers (kavīnām uśanā kaviḥ), and in Śrīmad Bhāgavatam 1.1.1 He imparts the Vedic wisdom through the heart to Brahmā, the primal seer (ādikavaye)."
    },
    "derived_words": [
      {
        "word": "कविः",
        "meaning": "omniscient seer / poet — Name of Lord Viṣṇu and Brahmā as Ādikavi"
      },
      {
        "word": "काव्यम्",
        "meaning": "poetry / literary masterpiece"
      },
      {
        "word": "कविता / कवित्वम्",
        "meaning": "poetic genius / verse"
      },
      {
        "word": "कवितामृतम्",
        "meaning": "nectar of poetry"
      }
    ]
  },
  {
    "row": 107,
    "front": "कमु",
    "front_clean": "कमु",
    "artha_sa_hint": "कान्तौ (कान्तिरिच्छा)",
    "lat_hint": "कामयते",
    "example": {
      "quote_html": "\"न कामयेऽहं गतिमीश्वरात्पराम् अष्टर्द्धियुक्तामपुनर्भवं वा।\" (श्रीमद्भागवतम् ९.२१.१२ - रन्तिदेवस्तुतिः) तथा च श्रीमद्भगवद्गीतायाम् २.७० — \"स शान्तिमाप्नोति न कामकामी।\" तथा च गीतायाम् ७.११ — \"धर्माविरुद्धो भूतेषु कामोऽस्मि भरतर्षभ।\" तथा च श्रीविष्णुसहस्रनाम्नि (श्लो. ३२) — \"कामहा कामकृत्कान्तः कामः कामप्रदः प्रभुः।\" (पाणिनीयसूत्रे 'कमेर्णिङ्' ३.१.३० इति सार्वधातुके नित्यं णिङ्-प्रत्यये उपधावृद्धौ च — कामयते)",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Śrī Viṣṇu Sahasranāma",
      "translation": "By Pāṇini's special rule kamer ṇiṅ (3.1.30), this 1st-class root obligatorily takes ṇiṅ (causing penultimate vṛddhi) in the present system to form कामयते (kāmayate — desires/loves, rather than kamate); in Śrīmad Bhāgavatam 9.21.12, King Rantideva declares: \"I do not desire (na kāmaye) the supreme state with the eight mystic powers or even liberation,\" while the Viṣṇu Sahasranāma praises the Lord through five derivatives in a single line (Kāmahā, Kāmakṛt, Kāntaḥ, Kāmaḥ, Kāmapradaḥ)."
    },
    "derived_words": [
      {
        "word": "कामः",
        "meaning": "desire / love / one of the four Puruṣārthas / Kāmadeva"
      },
      {
        "word": "कान्तः / कान्ता",
        "meaning": "beloved / radiant / husband or wife"
      },
      {
        "word": "कान्तिः",
        "meaning": "splendor / beauty / loveliness"
      },
      {
        "word": "कामना",
        "meaning": "wish / longing"
      },
      {
        "word": "निष्कामः",
        "meaning": "desireless / selfless, as in niṣkāma-karma"
      },
      {
        "word": "कामधेनुः",
        "meaning": "wish-fulfilling cow"
      },
      {
        "word": "कामिनी",
        "meaning": "loving woman"
      }
    ]
  },
  {
    "row": 108,
    "front": "कल",
    "front_clean": "कल",
    "artha_sa_hint": "संख्याने",
    "lat_hint": "कलते",
    "example": {
      "quote_html": "\"एते चांशकलाः पुंसः कृष्णस्तु भगवान् स्वयम्।\" (श्रीमद्भागवतम् १.३.२८) तथा च श्रीमद्भगवद्गीतायाम् ११.३२ — \"कालोऽस्मि लोकक्षयकृत्प्रवृद्धः।\" तथा च श्रीविष्णुसहस्रनाम्नि — \"कालनेमिनिहा वीरः शौरिः शूरजनेश्वरः।\" (माधवीयधातुवृत्तौ — \"कल संख्याने भ्वादिः आत्मनेपदी — कलते; संख्यानं गणनम्; कलते गणयतीति कला / कालः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
      "translation": "In the 1st class (Bhvādi, Ātmanepada), कलते (kalate — counts, reckons, measures) underlies कला (kalā — a counted fraction, digit, or subtle division of time/divine power, as in Śrīmad Bhāgavatam 1.3.28: \"All these incarnations are portions or fractional parts [aṁśa-kalāḥ] of the Supreme Person, whereas Kṛṣṇa is the Supreme Lord Himself\") and कालः (kālaḥ — Time, the supreme measurer, as in Bhagavad Gītā 11.32)."
    },
    "derived_words": [
      {
        "word": "कला",
        "meaning": "digit of the Moon / fine art / fractional portion of divine power, e.g., aṁśa-kalāḥ / unit of time"
      },
      {
        "word": "कालः",
        "meaning": "Time — the supreme measurer"
      },
      {
        "word": "कलितः",
        "meaning": "counted / endowed with"
      }
    ]
  },
  {
    "row": 109,
    "front": "कल - 2",
    "front_clean": "कल",
    "artha_sa_hint": "गतौ संख्याने",
    "lat_hint": "कलयति",
    "example": {
      "quote_html": "\"प्रह्लादश्चास्मि दैत्यानां कालः कलयतामहम्।\" (श्रीमद्भगवद्गीता १०.३०) तथा च श्रीमद्भागवते ३.२९.३८ — \"स विष्ण्वाख्योऽधियज्ञोऽसौ कालः कलयतां प्रभुः।\" (माधवीयधातुवृत्तौ — \"कल गतौ संख्याने चुरादिः कथादिः; अदन्तत्वाद् वृद्ध्यभावः — कलयति; आकलयति, संकलयति\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Śrīmad Bhagavad Gītā · Śrīmad Bhāgavatam · Mādhavīya Dhātuvṛtti",
      "translation": "Belonging to the kathādi subgroup of the 10th class (Curādi), this root drops its final अ without vṛddhi to form कलयति (kalayati — reckons, calculates, drives/impels); in Bhagavad Gītā 10.30, Lord Kṛṣṇa declares: \"Among reckoners/calculators (kalayatām), I am Time,\" echoed verbatim in Śrīmad Bhāgavatam 3.29.38 (kālaḥ kalayatāṁ prabhuḥ)."
    },
    "derived_words": [
      {
        "word": "कलनम्",
        "meaning": "counting / reckoning / impelling"
      },
      {
        "word": "संकलनम्",
        "meaning": "addition / compilation / gathering together"
      },
      {
        "word": "आकलनम्",
        "meaning": "estimation / comprehension / binding"
      },
      {
        "word": "व्याकुलः",
        "meaning": "agitated / bewildered"
      },
      {
        "word": "कलयिता",
        "meaning": "calculator / reckoner — as in Bhagavad Gītā 10.30 kālaḥ kalayatām"
      }
    ]
  },
  {
    "row": 110,
    "front": "कष",
    "front_clean": "कष",
    "artha_sa_hint": "हिंसायाम्",
    "lat_hint": "कषति",
    "example": {
      "quote_html": "\"लये सम्बोधयेच्चित्तं विक्षिप्तं शमयेत्पुनः। सकषायं विजानीयात्समप्राप्तं न चालयेत्॥\" (माण्डूक्यकारिका ३.४४) तथा च महाभारते वाल्मीकिरामायणे च बहुशः — \"अहो कष्टम्\" / \"कषायवसनः\" (काशिकावृत्तौ पाणिनीयसूत्रे 'कृच्छ्रगहनयोः कषः' ७.२.२२ — \"इडभावे कष्टोऽग्निः, कष्टं वनम्\"; धातुपाठवृत्तौ — \"निकषे सुवर्णं कषति; चित्तं कषति हिनस्तीति कषायः\")",
      "source": "Śāstra & Dhātuvṛtti (शास्त्रधातुवृत्तिः) · Vālmīki Rāmāyaṇa · Mahābhārata · Dhātupāṭha-vṛtti",
      "translation": "Meaning to hurt, rub, scratch, or afflict (कषति — kaṣati), this root drops the iṭ-augment by Pāṇini 7.2.22 (kṛcchragahanayoḥ kaṣaḥ) to form कष्टम् (kaṣṭam — painful, difficult, impenetrable), gives निकषः (nikaṣaḥ — touchstone on which gold is rubbed/tested), and yields कषायः (kaṣāyaḥ — latent mental impurity that afflicts the mind, highlighted in Gauḍapāda's Māṇḍūkya Kārikā 3.44, as well as the ochre robe of renunciants)."
    },
    "derived_words": [
      {
        "word": "कष्टम्",
        "meaning": "pain / difficulty / distress / impenetrable"
      },
      {
        "word": "निकषः",
        "meaning": "touchstone for testing gold"
      },
      {
        "word": "कषायः",
        "meaning": "astringent taste / ochre robe of a renunciant / latent mental impurity"
      },
      {
        "word": "कषणम्",
        "meaning": "rubbing / scratching / testing"
      }
    ]
  }
]""")

# Known spelling equivalents between CSV headwords and Pāṇinian Dhātupāṭha upadeśa
ALIAS_MAP = {
    "अंश": "अंस",
    "इन्ध": "ञिइन्धी",
    "अञ्ज": "अञ्जू",
    "ऊर्णु": "ऊर्णुञ्",
    "ऋध": "ऋधु",
    "ओलडि": "ओलडि",
    "कमु": "कमु",
    "कपि": "कपि",
}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\import_flashcards_world_csv.py")


def norm_root(s: str) -> str:
    s = (s or "").strip()
    s = ALIAS_MAP.get(s, s)
    s = re.sub(r"\s*\([^)]*\)", "", s)
    s = re.sub(r"^(?:टुओ|टु|डु|ञि|ओ|ई)(?=[क-ह])", "", s)
    s = re.sub(r"(?:िर्|िङ्|ऊष्|ूष्|उष्|ुष्|ष्|ञ्|ङ्|ण्|क्|प्|ट्|ॢ)$", "", s)
    s = s.replace("्", "").replace("श", "स").replace("ष", "स").replace("ण", "न")
    return s.strip()


def norm_lat(s: str) -> str:
    return re.sub(r"[\s/,]+", " ", (s or "").strip()).lower()


def find_core_match(entry: dict, dhatus: list[dict]) -> dict | None:
    front = entry["front_clean"]
    front_alias = ALIAS_MAP.get(front, front)
    lat_h = entry["lat_hint"].strip()
    lat_first = re.split(r"[/,]", lat_h)[0].strip() if lat_h else ""

    # Tier 1: Exact dhatu + matching lat_3sg
    for d in dhatus:
        if d.get("dhatu") in (front, front_alias):
            if lat_first and lat_first in (d.get("lat_3sg") or ""):
                return d

    # Tier 2: Normalized root + matching lat_3sg
    nr = norm_root(front)
    for d in dhatus:
        if norm_root(d.get("dhatu", "")) == nr:
            if lat_first and lat_first in (d.get("lat_3sg") or ""):
                return d

    # Tier 3: Exact lat_3sg match (great for upadeśa differences like इन्ध -> इन्धे vs ञिइन्धी)
    if lat_first:
        lat_hits = [d for d in dhatus if lat_first in re.split(r"[/,\s]+", d.get("lat_3sg") or "")]
        if len(lat_hits) == 1:
            return lat_hits[0]
        for d in lat_hits:
            if norm_root(d.get("dhatu", ""))[:2] == nr[:2]:
                return d

    # Tier 4: Exact dhatu match (first core entry)
    for d in dhatus:
        if d.get("dhatu") in (front, front_alias):
            return d

    # Tier 5: Normalized root match
    for d in dhatus:
        if norm_root(d.get("dhatu", "")) == nr:
            return d

    return None


def merge_into_card(card: dict, csv_entry: dict) -> tuple[bool, int]:
    # 1. Merge elaborate example (avoid duplicate if already imported)
    exs = card.setdefault("examples", [])
    new_ex = csv_entry["example"]
    new_sig = re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", new_ex["quote_html"]))[:60]
    already_ex = any(
        re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", e.get("quote_html", "")))[:60] == new_sig
        for e in exs
    )
    added_ex = False
    if not already_ex:
        # Place elaborate CSV citation first so it's immediately visible, keeping existing quotes below!
        exs.insert(0, new_ex)
        added_ex = True

    # 2. Merge derived words (prefer richer/longer meaning if word already exists)
    words = card.setdefault("derived_words", [])
    by_word = {w.get("word", "").strip(): w for w in words}
    added_w = 0
    for nw in csv_entry["derived_words"]:
        k = nw["word"].strip()
        if not k:
            continue
        if k in by_word:
            if len(nw["meaning"]) > len(by_word[k].get("meaning", "")):
                by_word[k]["meaning"] = nw["meaning"]
        else:
            words.append(nw)
            by_word[k] = nw
            added_w += 1

    return added_ex, added_w


def main() -> None:
    root = locate_repo_root()
    dh_path = root / "data" / "dhatus.json"
    dhatus = json.loads(dh_path.read_text(encoding="utf-8-sig"))

    before_quoted = sum(1 for d in dhatus if d.get("examples"))
    before_words = sum(len(d.get("derived_words", [])) for d in dhatus)

    matched_count = 0
    unmatched = []
    batch_archive = []
    total_ex_added = 0
    total_w_added = 0

    for item in CSV_ENTRIES:
        target = find_core_match(item, dhatus)
        if not target:
            unmatched.append((item["row"], item["front"], item["lat_hint"]))
            continue
        matched_count += 1
        added_ex, added_w = merge_into_card(target, item)
        if added_ex:
            total_ex_added += 1
        total_w_added += added_w
        batch_archive.append({
            "id": target.get("id"),
            "jg_num": target.get("jg_num"),
            "dhatu": target.get("dhatu"),
            "gana": target.get("gana"),
            "pada": target.get("pada"),
            "lat_3sg": target.get("lat_3sg"),
            "examples": [item["example"]],
            "derived_words": item["derived_words"],
        })

    # Write updated data/dhatus.json
    dh_path.write_text(json.dumps(dhatus, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Save structured archive batch
    batches_dir = root / "batches"
    batches_dir.mkdir(exist_ok=True)
    (batches_dir / "batch_10_flashcards_world.json").write_text(
        json.dumps(batch_archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    # Bump sw.js cache to sastrasvam-v10
    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v10";', sw)
        sw_p.write_text(sw, encoding="utf-8")

    after_quoted = sum(1 for d in dhatus if d.get("examples"))
    after_words = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"CSV Entries Matched        : {matched_count} / {len(CSV_ENTRIES)}")
    print(f"New Elaborate Quotes Added : {total_ex_added}")
    print(f"New Derived Words Added    : {total_w_added}")
    print(f"Enriched Dhātus (Before→After): {before_quoted} → {after_quoted}")
    print(f"Total Derived Words (Before→After): {before_words} → {after_words}")
    if unmatched:
        print(f"Unmatched CSV rows ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Import 110 intricate alphabetical dhatus from Flashcards World CSV (Dhātuvṛtti + derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
