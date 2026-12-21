#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 33 (ID-Locked · Classified Format · Vṛtti #1 · वृजी → षह)
============================================================================
Enriches 52 remaining Pāṇinian dhātus by exact ID (`jg_1104` →
`jg_0603`), closing ALL remaining व (14 roots → 84/84) and ALL remaining श
(33 roots → 69/69) plus 5 ष roots (षच, षण, षदॢ 6P, षस्ज, षह 4P) in the clean
multi-example classified format:

  1. Dhātuvṛtti (धातुवृत्तिः) — ALWAYS Example #1
  2. Classified scripture & śāstra cards (Śruti, Brahma Sūtra, Itihāsa,
     Purāṇa, Smṛti & Darśana, Śāstra & Vyākaraṇa, Kāvya & Stotra) in
     canonical order with <u>root highlights</u> and bespoke translations.

- Exact `id` matching (52 / 52 guaranteed, zero homonym collision risk).
- Non-destructive & idempotent merge into data/dhatus.json.
- Archives batch to batches/batch_33_vrji_saha.json.
- Bumps sw.js cache cleanly (sastrasvam-v34+).

Usage (inside C:\sastrasvam):
  py .\apply_batch_33_vrji_saha.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "id": "jg_1104",
    "dhatu": "वृजी",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — वृजी वर्जने चुरादिः आधृषीयः परस्मैपदी सेट् — वर्जयति / वर्जति (रुधादौ तु वृणक्ति, अदादौ वृक्ते; वर्जनम् = परिहारः त्यागश्च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 10P ādhṛṣīya partner of 7P वृणक्ति and 2A वृक्ते: with optional ṇic it forms वर्जयति / वर्जति ('excludes, avoids, renounces, abstains from'). Widely heard in the Bhagavad Gītā (7.11 कामरागविवर्जितम्) and Dharmaśāstra injunctions."
      },
      {
        "quote_html": "बलं बलवतां चाहं कामरागवि<u>वर्जि</u>तम्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 7.11 (श्रीमद्भगवद्गीता ७.११)",
        "translation": "Among the strong, I am strength devoid of (vivarjitam — vi + vṛjī) selfish desire and attachment."
      },
      {
        "quote_html": "असत्सङ्गं परि<u>वर्ज</u>येत् मुमुक्षुः।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Dharmaśāstra & Bhakti Sādhana (धर्मशास्त्रम्)",
        "translation": "The earnest spiritual seeker carefully avoids (parivarjayet) unwholesome company."
      }
    ],
    "derived_words": [
      [
        "वर्जयति / वर्जनम्",
        "avoids / excludes / abstains from (Gaṇa 10P ādhṛṣīya)"
      ],
      [
        "विवर्जितः / परिवर्जितः",
        "completely devoid of / free from (Gītā 7.11)"
      ],
      [
        "वर्जनीयः / अवर्जनीयः",
        "to be avoided vs unavoidable"
      ]
    ]
  },
  {
    "id": "jg_1136",
    "dhatu": "वृञ्",
    "gana": 10,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — वृञ् आवरणे चुरादिः युजादिः उभयपदी सेट् (आ धृषाद्वा इति णिचो विकल्पः) — वारयति, वारयते / वरति (निवारयति = अपनयति, प्रतिषेधति च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Distinct from 5U वृञ् (वृणोति/वृणुते 'chooses/covers'), this Gaṇa 10U ādhṛṣīya entry forms वारयति / वारयते / वरति ('covers, wards off, prevents, obstructs, restrains'). Anchors निवारणम् (remedy/removal), दुर्निवारः (irresistible), and वारणम् (elephant / warding off)."
      },
      {
        "quote_html": "न तं शशाक <u>वार</u>यितुं रणे / दुःखनि<u>वार</u>णम्।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa & Mahābhārata Usage (रामायण-महाभारतप्रयोगः)",
        "translation": "Vārayitum ('to halt, ward off, check') and duḥkha-nivāraṇam ('removal of sorrow') are staples of epic and devotional Sanskrit."
      }
    ],
    "derived_words": [
      [
        "वारयति / निवारणम्",
        "wards off / prevents (Gaṇa 10U) · removal / remedy"
      ],
      [
        "दुर्निवारः / अनिवार्यः",
        "hard to resist / irresistible · inevitable / mandatory"
      ],
      [
        "वारणम् / वारकः",
        "warding off / elephant · defender / preventer"
      ]
    ]
  },
  {
    "id": "jg_0685",
    "dhatu": "वृतु",
    "gana": 4,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — वृतु वरणे दिवादिः आत्मनेपदी सेट् — वृत्यते (भ्वादावपि 'वृतु वर्तने → वर्तते'; दिवादौ तु वरणे 'वृत्यते' इति विशेषपाठः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Distinct in class and nuance from Gaṇa 1A वृतु (वर्तते 'turns/exists'), this Gaṇa 4A (Divādi) entry forms वृत्यते (vṛtyate — 'chooses, selects, encircles, attends to'), preserved in Pāṇini's Divādi-gaṇa."
      },
      {
        "quote_html": "<u>वृत्य</u>ते वरणे (दिवादिः आत्मनेपदी सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Separates Divādi vṛtyate ('chooses/selects') from Bhvādi vartate ('abides/turns')."
      }
    ],
    "derived_words": [
      [
        "वृत्यते",
        "chooses / selects (Gaṇa 4A Divādi)"
      ],
      [
        "वृतिः",
        "choice / enclosure / hedge"
      ]
    ]
  },
  {
    "id": "jg_1015",
    "dhatu": "वृतु",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — वृतु भाषार्थे (जीवगोस्वामिपादानां पाठे दीप्तौ) चुरादिः आस्वदीयः परस्मैपदी सेट् — वर्तयति (प्रवर्तयति = प्रचलितं करोति, अनुवर्तयति = अनुसरति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "The transitive āsvadīya Gaṇa 10P partner of 1A वृतु (वर्तते): वर्तयति (vartayati — 'speaks, shines, sustains, passes time, sets in motion'). Echoes Bhagavad Gītā 3.16 (एवं प्रवर्तितं चक्रं नानुवर्तयतीह यः — keeping the cosmic cycle of yajña turning!)."
      },
      {
        "quote_html": "एवं प्र<u>वर्ति</u>तं चक्रं नानु<u>वर्त</u>यतीह यः। अघायुरिन्द्रियारामो मोघं पार्थ स जीवति॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 3.16 (श्रीमद्भगवद्गीता ३.१६)",
        "translation": "One who does not follow and keep turning (na anuvartayati) the wheel of sacrifice thus set in motion (pravartitam) lives in vain."
      }
    ],
    "derived_words": [
      [
        "प्रवर्तयति / प्रवर्तकः",
        "sets in motion / pioneers · founder / initiator (Gītā 3.16)"
      ],
      [
        "अनुवर्तयति / निर्वर्तनम्",
        "keeps turning / follows faithfully · accomplishing / performing"
      ]
    ]
  },
  {
    "id": "jg_1016",
    "dhatu": "वृधु",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — वृधु भाषार्थे (जीवगोस्वामिपादानां पाठे दीप्तौ) चुरादिः आस्वदीयः परस्मैपदी सेट् — वर्धयति (भ्वादावपि वर्धते; संवर्धयति = पोषयति प्रवर्धयति च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "The transitive āsvadīya Gaṇa 10P entry of वृधु (वर्धयति — vardhayati, 'causes to grow, fosters, speaks, illuminates'). Immortalized in Bhagavad Gītā 17.8 describing sāttvic foods that increase (vivardhana) lifespan, purity, strength, health, joy, and love!"
      },
      {
        "quote_html": "आयुःसत्त्वबलारोग्यसुखप्रीतिवि<u>वर्ध</u>नाः। रस्याः स्निग्धाः स्थिरा हृद्या आहाराः सात्त्विकप्रियाः॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 17.8 (श्रीमद्भगवद्गीता १७.८)",
        "translation": "Foods that augment (vivardhanāḥ) life, sattva, strength, health, happiness, and cheerfulness are dear to the sāttvic."
      }
    ],
    "derived_words": [
      [
        "वर्धयति / विवर्धनम्",
        "fosters / increases / speaks (Gaṇa 10P) · augmentation (Gītā 17.8)"
      ],
      [
        "प्रीतिवर्धनः",
        "increaser of divine love (Śrī Viṣṇu Sahasranāma)"
      ]
    ]
  },
  {
    "id": "jg_0786",
    "dhatu": "वृहू",
    "gana": 6,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — वृहू (बृहू) उद्यमे तुदादिः परस्मैपदी; ऊदित्त्वाद् वेट् — वृहति / बृहति (वबयोरभेदात् द्वे रूपे; क्तप्रत्यये वृढः / बृंहितः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Marked with long ū (ūdit → veṭ), Tudādi Gaṇa 6P वृहू (variant बृहू) forms वृहति / बृहति ('strives, lifts up, expands, roars'), reflecting the classical v/b interchange alongside बृहि (बृंहति)."
      },
      {
        "quote_html": "<u>वृह</u>ति उद्यमे (तुदादिः ऊदित् वेट् — वबयोरभेदः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Preserves the v-spelling variant alongside bṛh in Tudādi for striving or uplifting."
      }
    ],
    "derived_words": [
      [
        "वृहति / बृहति",
        "strives / lifts up / expands (Gaṇa 6P veṭ)"
      ],
      [
        "वृहणम्",
        "endeavoring / uplifting"
      ]
    ]
  },
  {
    "id": "jg_0867",
    "dhatu": "वॄ",
    "gana": 9,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — वॄ वरणे क्र्यादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'प्वादीनां ह्रस्वः' ७.३.८० इति ह्रस्वे) — वृणाति, वृणीतः, वृणन्ति (वरेण्यः = पूज्यतमः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Shortened before śnā by Pāṇini 7.3.80 (वृणाति — vṛṇāti, 'chooses, selects, favors, covers'), the Parasmaipada Kryādi partner of 9U वॄञ् and 5U वृञ्. Echoes the supreme Vedic adjective वरेण्यम् ('most worthy to be chosen/adored') in the Gāyatrī Mantra!"
      },
      {
        "quote_html": "तत्सवितु<u>र्वरे</u>ण्यं भर्गो देवस्य धीमहि।",
        "source": "Śruti (श्रुतिः) · Ṛgveda 3.62.10 · Gāyatrī Mantra (ऋग्वेदः ३.६२.१०)",
        "translation": "We meditate upon the supreme, most adorable (vareṇyam — from vṛ/vṝ) radiance of the Divine Sun, Savitṛ."
      }
    ],
    "derived_words": [
      [
        "वृणाति",
        "chooses / selects / covers (Gaṇa 9P, Pāṇini 7.3.80)"
      ],
      [
        "वरेण्यः / वरम्",
        "most adorable / supreme (Gāyatrī) · better / preferable"
      ]
    ]
  },
  {
    "id": "jg_0860",
    "dhatu": "वॄञ्",
    "gana": 9,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — वॄञ् वरणे क्र्यादिः उभयपदी सेट् (पाणिनीयसूत्रे 'प्वादीनां ह्रस्वः' ७.३.८० इति ह्रस्वे + 'वृतो वा' ७.२.३८ इति विकल्पे दीर्घः ईट्) — वृणाति, वृणीते (लृटि वरिष्यति / वरीष्यति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Governed by both Pāṇini 7.3.80 (shortening before śnā → वृणाति / वृणीते) and 7.2.38 (optional long īṭ → वरीष्यति / वरिष्यति), this noble root anchors Yama's timeless teaching to Naciketas in Kaṭha Upaniṣad 1.2.2 on choosing the enduring Good (Śreyas) over the fleeting pleasant (Preyas)."
      },
      {
        "quote_html": "श्रेयो हि धीरोऽभि प्रेयसो <u>वृणी</u>ते प्रेयो मन्दो योगक्षेमा<u>द्वृणी</u>ते।",
        "source": "Śruti (श्रुतिः) · Kaṭha Upaniṣad 1.2.2 (कठोपनिषत् १.२.२)",
        "translation": "The wise person chooses (vṛṇīte) the spiritual Good over the merely pleasant; the unwise chooses the pleasant out of attachment to acquisition and security."
      },
      {
        "quote_html": "<u>वृ</u>तो वा (दीर्घविकल्पः — वरीता / वरिता)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 7.2.38 (पाणिनीयसूत्रम् ७.२.३८)",
        "translation": "Prescribes optional lengthening of the iṭ augment in ārdhadhātuka forms of vṝñ and ṝ-final roots."
      }
    ],
    "derived_words": [
      [
        "वृणीते / वरणम्",
        "chooses with discernment (Kaṭha 1.2.2) · choosing / selection"
      ],
      [
        "वरीयान् / वरिष्ठः",
        "better / foremost / very best (comparative & superlative of वर)"
      ]
    ]
  },
  {
    "id": "jg_1044",
    "dhatu": "वेल",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — वेल कालोपदेशे (जीवगोस्वामिपादानां पाठे कालगणने) चुरादिः परस्मैपदी सेट् — वेलयति; वेला = समयः समुद्रतटश्च (सन्ध्यावेला, गोधूलिवेला)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "Belonging to Gaṇa 10P (वेलयति — velayati, 'reckons, marks, or indicates time'), this root yields the beloved classical word वेला (exact time/hour/opportunity — e.g. सन्ध्यावेला twilight hour, गोधूलिवेला dusk — as well as ocean shore/tide-line!)."
      },
      {
        "quote_html": "गोधूलि<u>वेला</u>याम् / <u>वेला</u>तटे समुद्रस्य।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Classical Kāvya & Purāṇa Usage (काव्य-पुराणप्रयोगः)",
        "translation": "Velā marks both the appointed hour (sandhyā-velā, godhūli-velā) and the tidal boundary of the sea (velā-taṭa)."
      }
    ],
    "derived_words": [
      [
        "वेला / सन्ध्यावेला",
        "time / appointed hour / tidal shore · twilight hour"
      ],
      [
        "अवेला / बेलावनम्",
        "untimely moment · coastal grove (velā-vana)"
      ]
    ]
  },
  {
    "id": "jg_0219",
    "dhatu": "ओवै",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ओवै शोषणे भ्वादिः परस्मैपदी अनिट् — वायति (पाणिनीयसूत्रे 'ओदितश्च' ८.२.४५ इति क्तप्रत्यये नत्वम् — वानः; 'वा गतिगन्धनयोः → वाति' इत्यस्मात् भिन्नः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Distinct from Gaṇa 2P वा (वाति 'blows'), this aniṭ Gaṇa 1P root marked with ओ forms वायति (vāyati — 'dries up, parches, withers, grows weary'; kta वानः by Pāṇini 8.2.45). Preserves the rare pair वानः ('dried') vs वातः ('wind')."
      },
      {
        "quote_html": "<u>वाय</u>ति शोषणे (ओदित्त्वाद् क्तप्रत्यये <u>वानः</u> ८.२.४५)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 8.2.45 (पाणिनीयसूत्रम् ८.२.४५)",
        "translation": "Illustrates how the initial ओ it-marker triggers -na replacement of -ta in kta (vānaḥ 'dried/withered')."
      }
    ],
    "derived_words": [
      [
        "वायति / वानः",
        "dries / withers (Gaṇa 1P aniṭ) · dried / withered (Pāṇini 8.2.45)"
      ],
      [
        "प्रवानः",
        "parched / dried out"
      ]
    ]
  },
  {
    "id": "jg_1085",
    "dhatu": "व्यय",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — व्यय वित्तसमुत्सर्गे चुरादिः कथादिः (अदन्तत्वात् वृद्ध्यभावः) परस्मैपदी सेट् — व्यययति (भ्वादावपि व्ययति / व्ययते 'गतौ'; अव्ययः = अक्षयः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Belonging to the kathādi subgroup of Gaṇa 10P (short vowel: व्यययति — vyayayati, 'spends, expends wealth, disburses'). Yields व्ययः (expenditure/outlay), आयव्ययौ (income and expenditure), अपव्ययः (extravagance), मितव्ययः (frugality), and its famous negated antonym अव्ययः (imperishable — Gītā 2.17, 4.1)."
      },
      {
        "quote_html": "अविनाशि तु तद्विद्धि येन सर्वमिदं ततम्। विनाशम<u>व्यय</u>स्यास्य न कश्चित्कर्तुमर्हति॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.17 (श्रीमद्भगवद्गीता २.१७)",
        "translation": "Know That to be indestructible by which all this is pervaded; none can cause the destruction of this Imperishable (avyayasya)."
      },
      {
        "quote_html": "आय<u>व्यय</u>परीक्षा / मित<u>व्ययः</u> (अर्थशास्त्रे)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Kauṭilya Arthaśāstra Usage (कौटिलीयमर्थशास्त्रम्)",
        "translation": "In Kauṭilya's Arthaśāstra, āya-vyaya (revenue and expenditure) forms the backbone of treasury governance and auditing."
      }
    ],
    "derived_words": [
      [
        "व्यययति / व्ययः",
        "spends / disburses (Gaṇa 10P kathādi) · expenditure / loss"
      ],
      [
        "आयव्ययौ / मितव्ययः",
        "income and expenditure · frugal / economical"
      ],
      [
        "अव्ययः / अपव्ययः",
        "imperishable (Gītā 2.17) · wasteful spending"
      ]
    ]
  },
  {
    "id": "jg_0672",
    "dhatu": "व्रीङ्",
    "gana": 4,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — व्रीङ् वरणे दिवादिः आत्मनेपदी अनिट् — व्रीयते (क्र्यादौ तु व्रीणाति; क्तप्रत्यये 'ल्वादिभ्यः' ८.२.४४ व्रीनः / व्रीतः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 4A (Divādi) aniṭ partner of 9P व्री (व्रीणाति): व्रीयते (vrīyate — 'is chosen, selects, covers'; kta व्रीनः by Pāṇini 8.2.44)."
      },
      {
        "quote_html": "<u>व्रीय</u>ते वरणे (दिवादिः अनिट् — क्तप्रत्यये व्रीनः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Distinguishes Divādi vrīyate (4A) from Kryādi vrīṇāti (9P) in the sense of choosing or covering."
      }
    ],
    "derived_words": [
      [
        "व्रीयते / व्रीनः",
        "selects / chooses (Gaṇa 4A aniṭ) · chosen"
      ],
      [
        "व्रीडितः",
        "modest / bashful (cognate from व्रीड)"
      ]
    ]
  },
  {
    "id": "jg_0800",
    "dhatu": "व्रुड",
    "gana": 6,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ब्रुड (व्रुड) संवरणे (जीवगोस्वामिपादानां पाठे मज्जने) तुदादिः कुटादिः परस्मैपदी सेट् — व्रुडति / ब्रुडति (वुड-धातोः रकारयुक्तसहचरः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "The r-cluster twin placed immediately after वुड in Tudādi kuṭādi (व्रुडति / ब्रुडति — vruḍati / bruḍati, 'sinks, dives beneath water, covers over'), illustrating both v/b and r-insertion variants in the Dhātupāṭha."
      },
      {
        "quote_html": "<u>व्रुड</u>ति जले मज्जने (तुदादिः कुटादिः सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Plunges or sinks into water (vruḍati / bruḍati), paired with vuḍa in Tudādi."
      }
    ],
    "derived_words": [
      [
        "व्रुडति / व्रुडनम्",
        "sinks / dives / covers over (Gaṇa 6P kuṭādi)"
      ],
      [
        "व्रुडितः",
        "submerged / covered"
      ]
    ]
  },
  {
    "id": "jg_0866",
    "dhatu": "व्ली",
    "gana": 9,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — व्ली वरणे क्र्यादिः परस्मैपदी अनिट् (पाणिनीयसूत्रे 'प्वादीनां ह्रस्वः' ७.३.८० इति ह्रस्वे + 'अर्तिह्रीव्लीरीक्नूयी...' ७.३.३६ इति पुङ्णौ) — व्लिनाति, व्लिनीतः, व्लिनन्ति (णिचि व्लेपयति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "An aniṭ Gaṇa 9P root shortened before śnā by Pāṇini 7.3.80 (व्लिनाति — vlināti, 'chooses, presses, goes') and explicitly named in Pāṇini 7.3.36 (taking puṅ augment प् in causative → व्लेपयति!)."
      },
      {
        "quote_html": "अर्तिह्री<u>व्ली</u>रीक्नूयीक्ष्माय्यातां पुङ्णौ (णिचि व्लेपयति)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 7.3.36 (पाणिनीयसूत्रम् ७.३.३६)",
        "translation": "Prescribes the augment puṅ (p) before ṇic for vlī, producing vlepayati."
      }
    ],
    "derived_words": [
      [
        "व्लिनाति / व्लेपयति",
        "chooses / goes (Gaṇa 9P) · causative with puṅ (Pāṇini 7.3.36)"
      ],
      [
        "व्लितः / व्लिनः",
        "chosen / pressed"
      ]
    ]
  },
  {
    "id": "jg_0700",
    "dhatu": "शक",
    "gana": 4,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ / हरिनामामृते — शक मर्षणे (जीवगोस्वामिपादानां पाठे क्षमायाम्) दिवादिः उभयपदी सेट् — शक्यति, शक्यते (स्वादावपि 'शकॢ शक्तौ → शक्नोति')",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Harināmāmṛta & Mādhavīya Dhātuvṛtti",
        "translation": "Distinct from Gaṇa 5P शकॢ (शक्नोति 'is able'), this Divādi entry (शक्यति / शक्यते — śakyati / śakyate, 'bears patiently, tolerates, endures, forgives') is recognized in the Kātantra, Vopadeva, and Jīva Gosvāmī traditions."
      },
      {
        "quote_html": "<u>शक्य</u>ति / <u>शक्य</u>ते क्षमायां मर्षणे (दिवादिः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Harināmāmṛta Vyākaraṇa (हरिनामामृतव्याकरणम्)",
        "translation": "Distinguishes Divādi śakyati ('tolerates/endures') from the passive of Svādi śaknoti ('is possible')."
      }
    ],
    "derived_words": [
      [
        "शक्यति / शक्यते (क्षमायाम्)",
        "endures / tolerates patiently (Gaṇa 4U)"
      ],
      [
        "शकनम्",
        "forbearing / enduring"
      ]
    ]
  },
  {
    "id": "jg_0089",
    "dhatu": "शठ",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शठ कैतवे भ्वादिः परस्मैपदी सेट् — शठति (चुरादावपि 'शठ कैतवे → शठयति'; शठः = धूर्तः वञ्चकः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 1P (Bhvādi) partner of 10P शठ (शठयति): शठति (śaṭhati — 'deceives, acts cunningly, cheats'). Yields शठः (rogue — named in Bhagavad Gītā 18.28 describing tāmasic agents) and शाठ्यम् (deceit/guile)."
      },
      {
        "quote_html": "अयुक्तः प्राकृतः स्तब्धः <u>शठो</u> नैष्कृतिकोऽलसः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 18.28 (श्रीमद्भगवद्गीता १८.२८)",
        "translation": "Undisciplined, vulgar, stubborn, deceitful (śaṭhaḥ), malicious, and lazy — such an agent is declared to be tāmasic."
      }
    ],
    "derived_words": [
      [
        "शठः / शाठ्यम्",
        "deceitful rogue (Gītā 18.28) · guile / crookedness"
      ],
      [
        "शठनम्",
        "cheating / acting deceitfully (Gaṇa 1P)"
      ]
    ]
  },
  {
    "id": "jg_0780",
    "dhatu": "शदॢ",
    "gana": 6,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शदॢ शातने तुदादिः परस्मैपदी अनिट् (पाणिनीयसूत्रे 'शदेः शितः' १.३.६० + 'पाघ्राध्मास्था... शदसदां... शीयसीदाः' ७.३.७८ इति शिति आत्मनेपदे शीयादेशः) — शीयते (लृटि शत्स्यति; क्तप्रत्यये शन्नः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A famous showcase root in Pāṇini's Tudādi-gaṇa: though listed as Parasmaipada aniṭ, in present-system (śit) forms it shifts to Ātmanepada with stem शीय (शीयते — 'falls off, withers, decays, perishes'; future शत्स्यति; causative शातयति 'cuts down/slays'; kta शन्नः)."
      },
      {
        "quote_html": "<u>शदेः</u> शितः (आत्मनेपदम् — पर्णं <u>शीय</u>ते वृक्षात्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 1.3.60 & 7.3.78 (पाणिनीयसूत्रम् १.३.६०)",
        "translation": "Illustrates Pāṇini's rule forcing Ātmanepada and stem replacement śīya exclusively before śit endings."
      }
    ],
    "derived_words": [
      [
        "शीयते / शन्नः",
        "falls off / withers (Pāṇini 1.3.60, 7.3.78) · fallen / decayed"
      ],
      [
        "शातनम् / शत्रुशातनः",
        "cutting down / felling · vanquisher of foes"
      ]
    ]
  },
  {
    "id": "jg_0705",
    "dhatu": "शप",
    "gana": 4,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शप आक्रोशे दिवादिः उभयपदी अनिट् — शप्यति, शप्यते (भ्वादावपि शपति / शपते; पाणिनीयसूत्रे 'श्लाघह्नुङ्स्थाशपां ज्ञीप्स्यमानः' १.४.३४ — चतुर्थीविभक्तिः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 4U (Divādi) aniṭ partner of 1U शप (शपति/शपते): शप्यति / शप्यते (śapyati / śapyate — 'swears a solemn oath, invokes a curse, rebukes'; takes Dative of the person addressed by Pāṇini 1.4.34). Yields शपथः (solemn oath) and शापः (curse)."
      },
      {
        "quote_html": "श्लाघह्नुङ्स्था<u>शपां</u> ज्ञीप्स्यमानः (सत्येन कृष्णाय <u>शप्य</u>ते / <u>शप</u>ते)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 1.4.34 (पाणिनीयसूत्रम् १.४.३४)",
        "translation": "When swearing or protesting something to someone, the person one wishes to convince takes the Dative case."
      }
    ],
    "derived_words": [
      [
        "शपथः / शापः",
        "solemn vow / oath · curse pronounced in wrath"
      ],
      [
        "शप्तः / अभिशप्तः",
        "cursed / bound by an oath"
      ]
    ]
  },
  {
    "id": "jg_0973",
    "dhatu": "शम",
    "gana": 10,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शम आलोचने चुरादिः आकुस्मीयः आत्मनेपदी सेट् (अमित् — दीर्घो भवति) — शामयते; निपूर्वः निशामयति / निशामयते = पश्यति शृणोति अवगच्छति च (मित् तु शमयति 'शान्तौ')",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A famous Pāṇinian distinction: mit शमयति means 'pacifies/calms', whereas non-mit ākusmīya 10A शामयते — especially with नि (निशामयति / निशामयते) — means 'listens attentively, beholds, observes carefully' (frequent in the Rāmāyaṇa and Śrīmad Bhāgavatam!)."
      },
      {
        "quote_html": "नि<u>शाम</u>य वचो मह्यं / ततः स शब्दं नि<u>शाम्य</u>।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam & Vālmīki Rāmāyaṇa Usage (भागवत-रामायणप्रयोगः)",
        "translation": "Niśāmya ('having heard/beheld attentively') and niśāmaya ('please listen carefully!') ring throughout both epics and Purāṇas."
      }
    ],
    "derived_words": [
      [
        "निशामयति / निशाम्य",
        "listens carefully / beholds (non-mit नि + शम 10A) · having heard"
      ],
      [
        "शामयते (आलोचने)",
        "perceives / observes (distinct from mit शमयति 'calms')"
      ]
    ]
  },
  {
    "id": "jg_0197",
    "dhatu": "शसु",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शसु हिंसायां भ्वादिः परस्मैपदी सेट् — शसति (शस्यते हन्यतेऽनेनेति शस्त्रम्; विशसनम् = हिंसा)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Meaning to cut down, strike, or slay (शसति — śasati, Gaṇa 1P seṭ; distinct from शंसु 'praises'), this root yields the immortal Sanskrit word शस्त्रम् (weapon — Bhagavad Gītā 2.23 नैनं छिन्दन्ति शस्त्राणि) and विशसनम् (slaughter)."
      },
      {
        "quote_html": "नैनं छिन्दन्ति <u>शस्त्रा</u>णि नैनं दहति पावकः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.23 (श्रीमद्भगवद्गीता २.२३)",
        "translation": "Weapons (śastrāṇi — from śasu) cannot cleave the eternal Ātman, nor can fire burn It."
      }
    ],
    "derived_words": [
      [
        "शस्त्रम् / शस्त्रधारी",
        "weapon / blade (Gītā 2.23) · armed warrior"
      ],
      [
        "विशसनम् / शसनम्",
        "slaying / cutting down / sacrifice"
      ]
    ]
  },
  {
    "id": "jg_0312",
    "dhatu": "शाडृ",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शाडृ श्लाघायां भ्वादिः आत्मनेपदी सेट् (ऋदित्त्वाच्चङि उपधाह्रस्वो न ७.४.२) — शाडते (श्लाघा = स्तुतिः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A ṛdit Gaṇa 1A seṭ root meaning to praise, boast, or commend (शाडते — śāḍate; blocking vowel shortening in causative aorist by Pāṇini 7.4.2), paired semantically with श्लाघृ (श्लाघते) in Bhvādi."
      },
      {
        "quote_html": "<u>शाड</u>ते श्लाघायाम् (भ्वादिः ऋदित् आत्मनेपदी सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Preserved in Pāṇini's Bhvādi-gaṇa as a synonym of ślāghate ('praises/boasts')."
      }
    ],
    "derived_words": [
      [
        "शाडते / शाडनम्",
        "praises / commends / boasts (Gaṇa 1A ṛdit)"
      ],
      [
        "शाडितः",
        "praised / commended"
      ]
    ]
  },
  {
    "id": "jg_0557",
    "dhatu": "शिजि",
    "gana": 2,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शिजि अव्यक्ते शब्दे (जीवगोस्वामिपादानां पाठे भूषणध्वनौ) अदादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — शिङ्क्ते, शिञ्जाते, शिञ्जते",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "An enchanting Gaṇa 2A (Adādi) idit root (शिङ्क्ते — śiṅkte, 'tinkles, jingles sweetly like ankle-bells and bangles', 3rd pl. शिञ्जते). Beloved across Bhāgavatam, Gītagovinda, and Kālidāsa poetry as शिञ्जा / शिञ्जितम् (melodious chime of ornaments)!"
      },
      {
        "quote_html": "क्वणन्नूपुर<u>शिञ्जि</u>तैः / मणि<u>शिञ्जा</u>मनोहरम्।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Gītagovinda & Bhāgavatam Kāvya (गीतगोविन्दम् / काव्यम्)",
        "translation": "Describes the enchanting musical jingling (śiñjita / śiñjā) of jeweled ankle-bells (nūpura) during classical dance and Rāsa-līlā."
      }
    ],
    "derived_words": [
      [
        "शिञ्जा / शिञ्जितम्",
        "melodious tinkling of anklets, bangles, or bowstrings"
      ],
      [
        "शिङ्क्ते / शिञ्जते",
        "tinkles / jingles musically (Gaṇa 2A idit)"
      ]
    ]
  },
  {
    "id": "jg_0708",
    "dhatu": "शिञ्",
    "gana": 5,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शिञ् निशाने स्वादिः उभयपदी अनिट् — शिनोति, शिनुते (दिवादिगणीयस्य 'शो तनूकरणे → श्यति' इत्यस्य सहचरः; क्तप्रत्यये शितः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The aniṭ Gaṇa 5U (Svādi) partner of 4P शो (श्यति): शिनोति / शिनुते (śinoti / śinute — 'sharpens, whets to a keen edge'; kta शितः / निशितः 'razor-sharp')."
      },
      {
        "quote_html": "शरांश्च <u>शित</u>सन्धाय / नि<u>शित</u>ा धारा।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa & Kaṭha Upaniṣad 1.3.14 (रामायणम् / कठोपनिषत्)",
        "translation": "Nocking razor-sharp arrows (śita-śarān) or describing the whetted edge of the spiritual path (niśitā dhārā)."
      }
    ],
    "derived_words": [
      [
        "शिनोति / शिनुते",
        "whets / sharpens finely (Gaṇa 5U aniṭ)"
      ],
      [
        "शितः / निशितः",
        "sharpened / keen / razor-edged"
      ]
    ]
  },
  {
    "id": "jg_1107",
    "dhatu": "शिष",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शिष असर्वोपयोगे चुरादिः आधृषीयः परस्मैपदी सेट् — शेषयति / शेषति (रुधादौ तु शिनष्टि; शेषः = अवशिष्टः आदिशेषश्च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 10P ādhṛṣīya partner of Rudhādi शिषॢ (शिनष्टि): शेषयति / शेषति ('leaves a remainder, does not use up completely, spares'). Yields शेषः / अवशेषः (remainder — and Lord Ādiśeṣa who remains after cosmic dissolution) and निःशेषम् (utterly without remainder)."
      },
      {
        "quote_html": "अ<u>वशिष्य</u>ते / निः<u>शेष</u>ं नाशयेत्तमः।",
        "source": "Itihāsa (इतिहासः) · Mahābhārata & Śrīmad Bhāgavatam Usage (महाभारत-भागवतप्रयोगः)",
        "translation": "Niḥśeṣam ('completely, leaving nothing remaining') and avaśeṣaḥ ('remnant/remainder') echo across scriptures."
      }
    ],
    "derived_words": [
      [
        "शेषयति / अवशेषः",
        "leaves remaining (Gaṇa 10P ādhṛṣīya) · remainder / relic"
      ],
      [
        "निःशेषम् / अनन्तशेषः",
        "completely without remainder · Lord Ādiśeṣa"
      ]
    ]
  },
  {
    "id": "jg_0276",
    "dhatu": "शीकृ",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शीकृ सेचने भ्वादिः आत्मनेपदी सेट् (ऋदित्त्वाच्चङि उपधाह्रस्वो न ७.४.२) — शीकते; शीकरः = सूक्ष्मजलकणः",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A ṛdit Gaṇa 1A seṭ root (शीकते — śīkate, 'sprinkles fine droplets, drizzles, sends cool mist'; blocking causative-aorist shortening by 7.4.2), yielding the evocative poetic noun शीकरः (cool spray of waterfalls or ocean waves)."
      },
      {
        "quote_html": "निर्झर<u>शीकर</u>शीतलः पवनः।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Kālidāsa & Classical Kāvya Usage (कालिदास-काव्यप्रयोगः)",
        "translation": "A breeze cooled by the fine glistening spray (śīkara) of mountain waterfalls refreshes travelers in Sanskrit nature poetry."
      }
    ],
    "derived_words": [
      [
        "शीकरः / जलशीकरः",
        "fine spray / cool mist / drizzle of a waterfall"
      ],
      [
        "शीकते",
        "sprinkles gently / drizzles (Gaṇa 1A ṛdit)"
      ]
    ]
  },
  {
    "id": "jg_1042",
    "dhatu": "शील",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शील उपधारणे चुरादिः कथादिः परस्मैपदी सेट् — शीलयति (भ्वादावपि 'शील समाधौ → शीलति'; अनुशीलनम् = सततमाभ्यासः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 10P kathādi partner of 1P शील (शीलति): शीलयति (śīlayati — 'cultivates steadfastly, practices repeatedly, studies thoroughly'). Immortally enshrined in Rūpa Gosvāmī's definition of pure Bhakti (आनुकूल्येन कृष्णानुशीलनम्)!"
      },
      {
        "quote_html": "अन्याभिलाषिताशून्यं ज्ञानकर्माद्यनावृतम्। आनुकूल्येन कृष्णानु<u>शील</u>नं भक्तिरुत्तमा॥",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Śrī Rūpa Gosvāmī · Bhaktirasāmṛtasindhu 1.1.11 (भक्तिरसामृतसिन्धुः)",
        "translation": "Supreme devotion (uttamā bhakti) is the constant, favorable cultivation (anuśīlanam — anu + śīl 10P) of Śrī Kṛṣṇa, free from ulterior desires."
      }
    ],
    "derived_words": [
      [
        "शीलयति / अनुशीलनम्",
        "practices steadily / cultivates (Gaṇa 10P) · devoted study/practice"
      ],
      [
        "परिशीलनम् / सुशीलः",
        "thorough scholarly examination · noble and virtuous character"
      ]
    ]
  },
  {
    "id": "jg_0702",
    "dhatu": "ईशुचिर्",
    "gana": 4,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ईशुचिर् पूतीभावे दिवादिः परस्मैपदी सेट् (जीवगोस्वामिपादानां क्रमे उभयपदी; 'श्वीदितो निष्ठायाम्' ७.२.१४ — ईदित्त्वाद् क्तप्रत्यये इडभावः शुक्तः / शुचिः) — शुच्यति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Marked with initial ई (īdit → aniṭ kta by Pāṇini 7.2.14) and इर् (optional aṅ-aorist), ईशुचिर् forms शुच्यति (śucyati — 'becomes pure, spotless, clear, bright'). Anchors शुचिः (pure — Bhagavad Gītā 12.16) and शौचम् (inner & outer purity — 1st Niyama of Yoga Sūtra 2.32!)."
      },
      {
        "quote_html": "अनपेक्षः <u>शुचि</u>र्दक्ष उदासीनो गतव्यथः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 12.16 (श्रीमद्भगवद्गीता १२.१६)",
        "translation": "Unattached to expectation, pure within and without (śuciḥ), skillful, impartial, and free from distress—such a devotee is dear to Me."
      },
      {
        "quote_html": "<u>शौच</u>सन्तोषतपःस्वाध्यायेश्वरप्रणिधानानि नियमाः।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Patañjali Yoga Sūtra 2.32 (पातञ्जलयोगसूत्रम् २.३२)",
        "translation": "Purity (śaucam — from īśucir), contentment, austerity, self-study, and surrender to Īśvara constitute the five Niyamas."
      }
    ],
    "derived_words": [
      [
        "शुचिः / शौचम्",
        "spotlessly pure (Gītā 12.16) · cleanliness & purity (1st Niyama, Yoga Sūtra 2.32)"
      ],
      [
        "शुच्यति / अशुचिः",
        "becomes pure/bright (Gaṇa 4P) vs impure"
      ]
    ]
  },
  {
    "id": "jg_0941",
    "dhatu": "शुठि",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शुठि शोषणे चुरादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — शुण्ठयति (शुण्ठी = शुष्क आर्द्रकः, त्रिकटुषु अन्यतमा)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Taking the nasal augment num because of its i-marker (idit), śuṭh[i] in Gaṇa 10P forms शुण्ठयति (śuṇṭhayati — 'dries, parches'). Directly yields the beloved Āyurvedic household herb शुण्ठी (dry ginger — one of the famous Trikaṭu triad alongside pippalī and marica!)."
      },
      {
        "quote_html": "<u>शुण्ठी</u> पिप्पली मरिचमिति त्रिकटुः (आयुर्वेदे दीपनपाचनम्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Caraka & Bhāvaprakāśa Āyurveda (आयुर्वेदनिघण्टुः)",
        "translation": "Dry ginger (śuṇṭhī — from śuṭhi 'to dry') joins black pepper and long pepper in the classic Āyurvedic digestive formula Trikaṭu."
      }
    ],
    "derived_words": [
      [
        "शुण्ठी",
        "dried ginger root (classic Āyurvedic Trikaṭu herb; Hindi 'soṅṭh')"
      ],
      [
        "शुण्ठयति / शुण्ठनम्",
        "dries / parches (Gaṇa 10P idit)"
      ]
    ]
  },
  {
    "id": "jg_0759",
    "dhatu": "शुभ",
    "gana": 6,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शुभ शोभार्थे तुदादिः परस्मैपदी सेट् (उभयपक्षे तुदादौ शुम्भति; भ्वादावपि 'शुभ दीप्तौ → शोभते') — शुम्भति / शुभति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 6P (Tudādi) entry of शुभ (forming शुम्भति / शुभति — 'shines gloriously, gleams, radiates auspicious beauty'), complementing Bhvādi शोभते."
      },
      {
        "quote_html": "<u>शुभ</u>मस्तु ते सर्वत्र / <u>शुभा</u>शुभफलत्यागी।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 12.17 (श्रीमद्भगवद्गीता १२.१७)",
        "translation": "He who neither rejoices nor grieves, renouncing both pleasant and unpleasant fruits (śubhāśubha-parityāgī), is dear to Me."
      }
    ],
    "derived_words": [
      [
        "शुम्भति / शुभति",
        "shines gloriously (Gaṇa 6P Tudādi)"
      ],
      [
        "शुभमस्तु / शुभकरः",
        "may all be auspicious · bringing blessings"
      ]
    ]
  },
  {
    "id": "jg_0760",
    "dhatu": "शुम्भ",
    "gana": 6,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शुम्भ शोभार्थे तुदादिः परस्मैपदी सेट् — शुम्भति (शुभ-धातोः नुम्-युक्तं रूपान्तरम्; देव्या हतः शुम्भनिशुम्भासुरौ)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The nasalized Tudādi twin immediately following शुभ: शुम्भति (śumbhati — 'shines splendidly, looks magnificent, gleams'), echoing the famed Purāṇic asura brothers शुम्भ and निशुम्भ vanquished by Goddess Kauśikī in the Devī Māhātmya!"
      },
      {
        "quote_html": "<u>शुम्भ</u>नि<u>शुम्भ</u>प्रमथिनि प्रसीद (देवीमाहात्म्ये)।",
        "source": "Purāṇa (पुराणम्) · Devī Māhātmya · Mārkaṇḍeya Purāṇa (देवीमाहात्म्यम्)",
        "translation": "In the Mārkaṇḍeya Purāṇa's Devī Māhātmya, the Divine Mother is praised as vanquisher of Śumbha and Niśumbha."
      }
    ],
    "derived_words": [
      [
        "शुम्भति / शुम्भनम्",
        "shines / gleams splendidly (Gaṇa 6P)"
      ],
      [
        "शुम्भः / निशुम्भः",
        "mighty asuras vanquished by Devī in Mārkaṇḍeya Purāṇa"
      ]
    ]
  },
  {
    "id": "jg_0953",
    "dhatu": "शूर्प",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शूर्प माने चुरादिः परस्मैपदी सेट् — शूर्पयति; शूर्पम् = धान्यनिष्पवनपात्रम् (पाणिनीयसूत्रे 'शूर्पाणां नखानि' → शूर्पणखा)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Belonging to Gaṇa 10P (शूर्पयति — śūrpayati, 'measures grain, winnows chaff from grain'), directly giving शूर्पम् (winnowing-basket) and — via Pāṇini's ṇatva rule पूर्वपदात्संज्ञायामगः 8.4.3 — the famous Rāmāyaṇa name शूर्पणखा ('whose nails are like winnowing-baskets'!)."
      },
      {
        "quote_html": "<u>शूर्प</u>णखा (पञ्चवट्याम्) — पूर्वपदात्संज्ञायामगः ८.४.३।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 8.4.3 & Rāmāyaṇa (पाणिनीयसूत्रम् ८.४.३)",
        "translation": "Pāṇini 8.4.3 cites the proper name Śūrpaṇakhā (śūrpa + nakha → retroflex ṇ) as a textbook example of compound ṇatva."
      }
    ],
    "derived_words": [
      [
        "शूर्पम्",
        "woven winnowing-basket for cleaning grain (Hindi 'sūp')"
      ],
      [
        "शूर्पणखा",
        "Rāvaṇa's sister in Araṇyakāṇḍa (classic example of Pāṇini 8.4.3)"
      ]
    ]
  },
  {
    "id": "jg_0412",
    "dhatu": "शृधु",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शृधु शब्दकुत्सायाम् (जीवगोस्वामिपादानां पाठे अपानशब्दे) भ्वादिः आत्मनेपदी सेट् — शर्धते (वैदिके 'शर्धः' = बलवान् गणः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "A Gaṇa 1A seṭ root (शर्धते — śardhate, 'breaks wind / emits a scoffing sound' in classical lexicons; in Ṛgvedic hymns, शर्धस् means bold, spirited strength, e.g. of the Maruts!)."
      },
      {
        "quote_html": "<u>शर्ध</u>ते शब्दकुत्सायाम् (भ्वादिः आत्मनेपदी सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Glossed alongside pardate in Bhvādi Ātmanepada; preserves Vedic śardhas ('bold vigor/host')."
      }
    ],
    "derived_words": [
      [
        "शर्धते / शर्धनम्",
        "passes wind / scoffs loudly (Gaṇa 1A seṭ)"
      ],
      [
        "शर्धस्",
        "bold vigor / spirited troop (Vedic epithet of the Maruts)"
      ]
    ]
  },
  {
    "id": "jg_0354",
    "dhatu": "शेवृ",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शेवृ सेवने भ्वादिः आत्मनेपदी सेट् — शेवते (षेवृ → सेवते इत्यस्य तालव्यशकारादिः सहचरः; शेवधिः = निधिः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The palatal-श ṛdit twin of षेवृ (सेवते): शेवते (śevate — 'serves, honors, cherishes dearly'). Yields the exquisite Vedic and classical word शेवधिः (precious hidden treasure-chest — e.g. ब्रह्म शेवधिः in the Upaniṣads & Rāmāyaṇa!)."
      },
      {
        "quote_html": "आयुष्यं प्राङ्मुखो भुङ्क्ते... <u>शेव</u>धिर्निधिः (वेदे शेवः = प्रियः)।",
        "source": "Śruti (श्रुतिः) · Ṛgveda & Taittirīya Usage (वैदिकप्रयोगः)",
        "translation": "In the Vedas, śevaḥ means 'dear, gracious, blessed' and śevadhiḥ designates a treasured hoard of wealth or wisdom."
      }
    ],
    "derived_words": [
      [
        "शेवधिः",
        "precious treasure / prized hoard (Vedic & classical)"
      ],
      [
        "शेवः / शेवते",
        "dear / propitious · serves / cherishes (Gaṇa 1A ṛdit)"
      ]
    ]
  },
  {
    "id": "jg_0216",
    "dhatu": "शै",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शै पाके भ्वादिः परस्मैपदी अनिट् — शायति (श्रै → श्रायति इत्यस्य पूर्वपठितः सहचरः; 'आदेच उपदेशेऽशिति' ६.१.४५ इति आत्वम्)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "An aniṭ Gaṇa 1P root meaning to cook, heat, or boil (शायति — śāyati; replaces ऐ with आ before non-śit affixes by Pāṇini 6.1.45), placed directly before its twin श्रै (श्रायति) in Bhvādi."
      },
      {
        "quote_html": "<u>शाय</u>ति पाके (भ्वादिः अनिट् — श्रै-धातोः सहचरः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Preserves the simple root śai alongside śrai ('to cook/boil') in Bhvādi."
      }
    ],
    "derived_words": [
      [
        "शायति / शायनम्",
        "cooks / boils (Gaṇa 1P aniṭ)"
      ],
      [
        "शातः",
        "cooked / heated"
      ]
    ]
  },
  {
    "id": "jg_0112",
    "dhatu": "शोणृ",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शोणृ वर्णगत्योः (जीवगोस्वामिपादानां पाठे लौहित्ये) भ्वादिः परस्मैपदी सेट् (ऋदित्त्वाच्चङि उपधाह्रस्वो न ७.४.२) — शोणति; शोणितम् = रक्तम्",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A ṛdit Gaṇa 1P seṭ root (शोणति — śoṇati, 'glows crimson-red, moves'), yielding शोणः (deep scarlet/crimson — also the great River Śoṇa/Son celebrated in Vālmīki Rāmāyaṇa 1.32) and शोणितम् (blood — standard synonym of रक्तम् in Āyurveda!)."
      },
      {
        "quote_html": "<u>शोण</u>नदं तीर्त्वा / <u>शोणि</u>तं (रक्तधातुः आयुर्वेदे)।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa 1.32 & Āyurveda (वाल्मीकिरामायणम् १.३२)",
        "translation": "Viśvāmitra leads young Rāma and Lakṣmaṇa along the crimson-pebbled Śoṇa River; śoṇitam denotes vital blood in Suśruta Saṁhitā."
      }
    ],
    "derived_words": [
      [
        "शोणः / शोणिमा",
        "crimson / scarlet / the great River Śoṇa · redness"
      ],
      [
        "शोणितम्",
        "blood / vital red fluid (Suśruta Saṁhitā)"
      ]
    ]
  },
  {
    "id": "jg_0072",
    "dhatu": "शौटृ",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — शौटृ गर्वे भ्वादिः परस्मैपदी सेट् (ऋदित्त्वाच्चङि उपधाह्रस्वो न ७.४.२) — शौटति; शौटीरः = शूरः अभिमानी वा",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A ṛdit Gaṇa 1P seṭ root meaning to be proud, spirited, or haughty (शौटति — śauṭati), giving the classical heroic epithet शौटीरः (proud champion / fearless warrior)."
      },
      {
        "quote_html": "<u>शौट</u>ति गर्वे (ऋदित् भ्वादिः सेट् — <u>शौटीरः</u> वीरः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Blocked from vowel shortening in causative aorist by its ṛ it-marker (Pāṇini 7.4.2)."
      }
    ],
    "derived_words": [
      [
        "शौटीरः",
        "proud / fearless hero / champion"
      ],
      [
        "शौटनम्",
        "displaying pride or boldness"
      ]
    ]
  },
  {
    "id": "jg_0425",
    "dhatu": "श्रण",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — श्रण दाने भ्वादिः घटादिः (मित्) परस्मैपदी सेट् — श्रणति (णिचि ह्रस्वः श्रणयति; चुरादौ तु अ-मित् श्राणयति; विश्राणनम् = दानम्)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A ghaṭādi Gaṇa 1P root (श्रणति — śraṇati, 'gives generously, bestows gifts'; short causative श्रणयति via mit-status). With वि it yields the literary word विश्राणनम् (generous distribution of gifts/charity!)."
      },
      {
        "quote_html": "दानं वि<u>श्राण</u>नं साधोः (घटादिः मित् — श्रणति)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti & Amarakośa (अमरकोशः)",
        "translation": "Amarakośa lists viśrāṇanam (from śraṇa) among classical synonyms for generous giving and charity."
      }
    ],
    "derived_words": [
      [
        "विश्राणनम् / श्रणनम्",
        "generous giving / bestowing charity / distribution"
      ],
      [
        "विश्राणितः",
        "generously gifted / distributed"
      ]
    ]
  },
  {
    "id": "jg_0958",
    "dhatu": "श्रण",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — श्रण दाने चुरादिः परस्मैपदी सेट् (अमित् — वृद्धौ) — श्राणयति (भ्वादौ तु घटादित्वात् श्रणयति; विश्राणयति = ददाति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The non-mit Gaṇa 10P (Curādi) entry of श्रण taking vṛddhi: श्राणयति / विश्राणयति (śrāṇayati / viśrāṇayati — 'bestows lavishly, distributes charity'), contrasting directly with mit Bhvādi श्रणयति."
      },
      {
        "quote_html": "धनं वि<u>श्राण</u>यति याचकभ्यः (चुरादिः अमित् वृद्धियुक्तः)।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Classical Sanskrit Prose Usage (संस्कृतगद्यप्रयोगः)",
        "translation": "Generously distributes wealth and gifts (viśrāṇayati) to worthy seekers."
      }
    ],
    "derived_words": [
      [
        "श्राणयति / विश्राणयति",
        "bestows generously (Gaṇa 10P non-mit vṛddhi)"
      ],
      [
        "विश्राणकः",
        "generous donor / benefactor"
      ]
    ]
  },
  {
    "id": "jg_0272",
    "dhatu": "श्रथि",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — श्रथि शैथिल्ये भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — श्रन्थते (क्र्यादौ तु 'श्रन्थ → श्रथ्नाति' नलोपेन)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Taking the nasal augment num because of its i-marker (idit), śrath[i] in Gaṇa 1A forms श्रन्थते (śranthate — 'loosens, grows relaxed, unwinds'), contrasting with 9P श्रथ्नाति (which drops its nasal by 6.4.24)."
      },
      {
        "quote_html": "<u>श्रन्थ</u>ते शैथिल्ये (भ्वादिः आत्मनेपदी इदित् सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Illustrates idit nasal retention in Bhvādi Ātmanepada alongside ग्रथि → ग्रन्थते."
      }
    ],
    "derived_words": [
      [
        "श्रन्थते / श्रन्थनम्",
        "grows loose / relaxes (Gaṇa 1A idit)"
      ],
      [
        "प्रश्रथः",
        "loosened / relaxed"
      ]
    ]
  },
  {
    "id": "jg_0879",
    "dhatu": "श्रन्थ",
    "gana": 9,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — श्रन्थ विमोचने प्रतिहर्षे च क्र्यादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'अनिदितां हल उपधायाः क्ङिति' ६.४.२४ इति नलोपे) — श्रथ्नाति, श्रथ्नीतः, श्रथ्नन्ति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "An anidit Kryādi Gaṇa 9P root dropping its nasal before śnā by Pāṇini 6.4.24 (श्रथ्नाति — śrathnāti, 'unties, loosens bonds, releases, rejoices heartily'). Heard in Vedic prayers asking Varuṇa to loosen the threefold cords of bondage (पाशान् वि श्रथ्नन्तु!)."
      },
      {
        "quote_html": "उदुत्तमं मुमुग्धि नो वि पाशं मध्यमं चृत। अवाधमानि जीवसे (<u>श्रथ्ना</u>ति बन्धान्)।",
        "source": "Śruti (श्रुतिः) · Ṛgveda 1.25.21 & Kryādi Rule 6.4.24 (ऋग्वेदः १.२५.२१)",
        "translation": "Vedic prayers invoke Varuṇa to untie and loosen (śrathnāti) the cords of guilt and bondage."
      }
    ],
    "derived_words": [
      [
        "श्रथ्नाति / श्रथितः",
        "loosens / releases bonds (Gaṇa 9P, Pāṇini 6.4.24) · untied"
      ],
      [
        "विश्रथनम्",
        "unfastening / untying / relaxing"
      ]
    ]
  },
  {
    "id": "jg_1116",
    "dhatu": "श्रन्थ",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — श्रन्थ सन्दर्भे चुरादिः आधृषीयः परस्मैपदी सेट् — श्रन्थयति / श्रन्थति (ग्रन्थ-धातोः सहचरः — सन्दर्भे मालारचनायां शास्त्ररचनायां च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Placed right beside ग्रन्थ in the ādhṛṣīya subgroup of Gaṇa 10P (श्रन्थयति / श्रन्थति — śranthayati, 'strings blossoms together, arranges verses harmoniously, composes a work')."
      },
      {
        "quote_html": "पुष्पाणि <u>श्रन्थ</u>यति / ग्रन्थं स<u>न्द्रन्थ</u>यति (आधृषीयः चुरादिः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Sister verb to granthayati in Curādi ādhṛṣīya for stringing garlands or composing texts."
      }
    ],
    "derived_words": [
      [
        "श्रन्थयति / श्रन्थनम्",
        "strings together / composes (Gaṇa 10P ādhṛṣīya)"
      ],
      [
        "श्रन्थितः",
        "strung / composed / arranged"
      ]
    ]
  },
  {
    "id": "jg_0431",
    "dhatu": "श्रा",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — श्रा पाके भ्वादिः घटादिः (मित्) परस्मैपदी अनिट् — श्रायति (पाणिनीयसूत्रे 'मितां ह्रस्वः' ६.४.९२ — णिचि पुगागमे ह्रस्वे च श्रपयति; क्तप्रत्यये श्राणः / श्रृतः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The ghaṭādi Gaṇa 1P aniṭ entry of श्रा (श्रायति — śrāyati, 'boils, cooks ceremonial rice or milk'; causative श्रपयति via puṅ + mit-shortening by Pāṇini 6.4.92). Preserved in Vedic ritual cookery and Āyurveda (श्रृतं क्षीरम् boiled milk!)."
      },
      {
        "quote_html": "चरुं <u>श्रप</u>यति यज्ञे / <u>श्रृत</u>शीतं जलम् (आयुर्वेदे)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini 6.4.92 & Caraka Saṁhitā (चरकसंहिता)",
        "translation": "Śrapayati ('cooks/boils sacred caru oblation') and śṛta-śīta ('boiled and cooled water') are classic ritual and Āyurvedic terms."
      }
    ],
    "derived_words": [
      [
        "श्रपयति / श्रपणम्",
        "boils / cooks (causative via Pāṇini 6.4.92 & 7.3.36)"
      ],
      [
        "श्रृतः / श्रृतशीतम्",
        "boiled / decocted · boiled-and-cooled water (Āyurveda)"
      ]
    ]
  },
  {
    "id": "jg_0525",
    "dhatu": "श्रा",
    "gana": 2,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — श्रा पाके अदादिः परस्मैपदी अनिट् — श्राति, श्रातः, श्रान्ति (भ्वादावपि श्रायति; क्तप्रत्यये 'द्रा-श्रा-आदयः' — श्राणः / श्रृतः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 2P (Adādi) aniṭ entry of श्रा (श्राति — śrāti, 'boils, cooks, ripens'; dual श्रातः, pl. श्रान्ति; kta श्राणः 'cooked rice-gruel'), completing the पाके triad with 1P श्रायति and 1P श्रै."
      },
      {
        "quote_html": "<u>श्रा</u>ति पाके (अदादिः अनिट् — <u>श्राणः</u>)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Illustrates direct ā-stem conjugation in Adādi alongside स्नाति and याति."
      }
    ],
    "derived_words": [
      [
        "श्राति / श्राणः",
        "cooks / boils (Gaṇa 2P Adādi) · cooked gruel (yavāgū)"
      ],
      [
        "श्रातम्",
        "boiled / cooked"
      ]
    ]
  },
  {
    "id": "jg_0849",
    "dhatu": "श्रीञ्",
    "gana": 9,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — श्रीञ् पाके क्र्यादिः उभयपदी अनिट् — श्रीणाति, श्रीणीते (दध्ना सोमं श्रीणाति = मिश्रयति पचति वा; श्रै-श्रा-श्री इति त्रितयम्)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The aniṭ Gaṇa 9U (Kryādi) entry of श्रीञ् (श्रीणाति / श्रीणीते — śrīṇāti / śrīṇīte, 'cooks, boils, blends Soma with milk or curd', distinct from 1U श्रिञ् श्रयति 'resorts to'!). Attested widely in Ṛgvedic ritual hymns (दध्ना श्रीणाति सोमम्)."
      },
      {
        "quote_html": "दध्ना सोमं <u>श्रीणा</u>ति / <u>श्रीणी</u>ते (ऋग्वेदे सोमयागे)।",
        "source": "Śruti (श्रुतिः) · Ṛgveda Soma Rituals (ऋग्वेदः सोमयागप्रयोगः)",
        "translation": "In Vedic Soma offerings, priests skillfully blend and prepare (śrīṇāti) the golden Soma juice with fresh milk or curd."
      }
    ],
    "derived_words": [
      [
        "श्रीणाति / श्रीणीते",
        "prepares / blends / boils Soma (Gaṇa 9U aniṭ)"
      ],
      [
        "आश्रीः",
        "milk or curd mixed into Vedic Soma"
      ]
    ]
  },
  {
    "id": "jg_1035",
    "dhatu": "श्लथ",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — श्लथ दौर्बल्ये चुरादिः कथादिः (अदन्तत्वात् वृद्ध्यभावः) परस्मैपदी सेट् — श्लथयति; श्लथः = शिथिलः अलसश्च",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Belonging to the kathādi subgroup of Gaṇa 10P (short vowel: श्लथयति — ślathayati, 'loosens, slackens, relaxes, weakens'), giving the poetic adjective श्लथः (loosened/relaxed/drooping — e.g. श्लथबन्धनः) and श्लथीकरणम्."
      },
      {
        "quote_html": "प्रयत्न<u>शैथिल्य</u>ानन्तसमापत्तिभ्याम् (<u>श्लथ</u>यति बन्धम्)।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Patañjali Yoga Sūtra 2.47 Theme (योगसूत्रम् २.४७)",
        "translation": "Loosening and relaxing (ślathayati / śaithilya) unnecessary physical tension allows āsana to become steady and effortless."
      }
    ],
    "derived_words": [
      [
        "श्लथयति / श्लथः",
        "loosens / relaxes (Gaṇa 10P kathādi) · loose / slack / relaxed"
      ],
      [
        "श्लथीकरणम्",
        "relaxing / slackening"
      ]
    ]
  },
  {
    "id": "jg_0931",
    "dhatu": "श्लिष",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — श्लिष श्लेषणे चुरादिः परस्मैपदी सेट् — श्लेषयति (दिवादौ तु अनिट् श्लिष्यति; संश्लेषणम् = योजनम्, श्लेष्मा = कफधातुः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The transitive Gaṇa 10P (Curādi) partner of 4P श्लिष (श्लिष्यति): श्लेषयति (śleṣayati — 'joins together, glues, fuses, embraces, synthesizes'). Yields श्लेष्मा / श्लेष्मन् (Kapha-doṣa in Āyurveda — 'that which binds and lubricates every joint!'), संश्लेषणम् (synthesis), and विश्लेषणम् (analysis)."
      },
      {
        "quote_html": "वातपित्त<u>श्लेष्मा</u>णस्त्रयो दोषाः (आयुर्वेदे)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Caraka & Suśruta Saṁhitā · Āyurveda (चरक-सुश्रुतसंहिता)",
        "translation": "Śleṣmā (Kapha — from śliṣ, binding/cohesion) is the third of the three foundational biological Doṣas governing stability and lubrication."
      }
    ],
    "derived_words": [
      [
        "श्लेष्मा / श्लेष्मन्",
        "Kapha-doṣa / mucus / binding fluid in Āyurveda"
      ],
      [
        "श्लेषयति / संश्लेषणम्",
        "joins / fuses together (Gaṇa 10P) · synthesis / combining"
      ]
    ]
  },
  {
    "id": "jg_0279",
    "dhatu": "श्लोकृ",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — श्लोकृ संघाते भ्वादिः आत्मनेपदी सेट् (ऋदित्त्वाच्चङि उपधाह्रस्वो न ७.४.२) — श्लोकते; श्लोकते ग्रथ्नाति पद्यानीति श्लोकः (यशः पद्यं च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A ṛdit Gaṇa 1A seṭ root (श्लोकते — ślokate, 'weaves together in verse, praises in song, gathers renown'). Births one of the most iconic words in world literature: श्लोकः (Sanskrit verse/stanza AND spotless fame — as in Śrīmad Bhāgavatam's supreme Name for Lord Kṛṣṇa: उत्तमश्लोकः 'He who is glorified in the loftiest verses'!)."
      },
      {
        "quote_html": "भगवत्युत्तम<u>श्लोके</u> भक्तिर्भवति नैष्ठिकी।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 1.2.18 (श्रीमद्भागवतम् १.२.१८)",
        "translation": "Unwavering devotion arises toward Lord Uttamaśloka — the Supreme Lord glorified in the most sublime poetry and hymns."
      },
      {
        "quote_html": "<u>श्लोक</u>त्वमापद्यत यस्य शोकः (आदिकविः वाल्मीकिः)।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Kālidāsa Raghuvaṁśa 14.70 & Vālmīki Rāmāyaṇa (रघुवंशम् १४.७०)",
        "translation": "Kālidāsa hails Ādikavi Vālmīki, whose deep sorrow (śokaḥ) at the suffering of a bird transformed effortlessly into immortal poetry (ślokaḥ)!"
      }
    ],
    "derived_words": [
      [
        "श्लोकः",
        "Sanskrit metrical verse / stanza (Raghuvaṁśa 14.70) / sacred fame"
      ],
      [
        "उत्तमश्लोकः / पुण्यश्लोकः",
        "Lord Kṛṣṇa (Bhāgavatam 1.2.18) · of auspicious renown (Yudhiṣṭhira, Nala)"
      ]
    ]
  },
  {
    "id": "jg_0291",
    "dhatu": "षच",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — षच समवाये (सेवने च) भ्वादिः आत्मनेपदी सेट् (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४) — सचते (लिटि सेचे; सचिवः = सहचरः मन्त्री)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A षोपदेश Gaṇa 1A seṭ root (initial ष → स by Pāṇini 6.1.64 → सचते, 'accompanies closely, attends faithfully, associates with'). Yields the timeless administrative and epic word सचिवः (royal minister / loyal counselor / secretary — Rāmāyaṇa & Arthaśāstra!)."
      },
      {
        "quote_html": "<u>सचि</u>वैः सहितो राजा दशरथः / <u>सच</u>ते धर्मं साधुः।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa & Ṛgveda Usage (रामायणम् / ऋग्वेदः)",
        "translation": "King Daśaratha deliberates with his wise ministers (sacivaiḥ — from ṣaca 'to accompany closely'); in the Ṛgveda, sacate means 'abides faithfully with'."
      }
    ],
    "derived_words": [
      [
        "सचिवः / सचिवाः",
        "minister / counselor / secretary ('close companion to the ruler')"
      ],
      [
        "सचते / सचनम्",
        "accompanies / associates faithfully (Gaṇa 1A ṣopadeśa)"
      ]
    ]
  },
  {
    "id": "jg_0114",
    "dhatu": "षण",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — षण संभक्तौ भ्वादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४) — सनति (तनादौ तु 'षनु दाने → सनोति / सनुते'; क्तप्रत्यये सातः ६.४.४२)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A षोपदेश Gaṇa 1P seṭ root (initial ष → स by Pāṇini 6.1.64 → सनति, 'serves devotedly, honors, distributes, gains'; partner of Tanādi षनु सनोति)."
      },
      {
        "quote_html": "<u>सन</u>ति संभक्तौ (षोपदेशः भ्वादिः सेट्; सनिः = लाभः दानं च)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Paired with Tanādi ṣanu (sanoti) in Vedic and grammatical tradition for devoted sharing and honoring."
      }
    ],
    "derived_words": [
      [
        "सनति / सननम्",
        "honors / serves / shares (Gaṇa 1P ṣopadeśa)"
      ],
      [
        "सनिः",
        "gift / reward / winning (Vedic)"
      ]
    ]
  },
  {
    "id": "jg_0781",
    "dhatu": "षदॢ",
    "gana": 6,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — षदॢ विशरणगत्यवसादनेषु तुदादिः परस्मैपदी अनिट् (पाणिनीयसूत्रे 'पाघ्राध्मा... शदसदां... सीदः' ७.३.७८ — शिति सीदादेशः; उपसर्गात् ८.३.६६ विषीदति; क्तप्रत्यये सन्नः) — सीदति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 6P (Tudādi) entry of षदॢ (also substituting सीद before śit by Pāṇini 7.3.78 → सीदति, 'sinks down, sits, despairs, settles'; flips back to ष after वि/नि by 8.3.66 → विषीदति, विषादः, निषीदति, उपनिषत्!)."
      },
      {
        "quote_html": "अ<u>वसा</u>दः / नि<u>षद्य</u> (शिलायाम् उप<u>निषत्</u>)।",
        "source": "Śruti (श्रुतिः) · Upaniṣad Tradition (उपनिषत्परम्परा)",
        "translation": "From niṣadati ('sits closely') and upa-ni-ṣad ('sitting near the Guru') derives the entire Upaniṣadic revelation."
      },
      {
        "quote_html": "<u>सीद</u>न्ति मम गात्राणि मुखं च परिशुष्यति।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 1.29 (श्रीमद्भगवद्गीता १.२९)",
        "translation": "My limbs sink and give way (sīdanti — from ṣadḷ), and my mouth is completely parched!"
      }
    ],
    "derived_words": [
      [
        "सीदति / विषीदति",
        "sinks / despairs (Gītā 1.29; ṣatva by Pāṇini 8.3.66)"
      ],
      [
        "अवसादः / विषादः",
        "dejection / gloom / exhaustion (Gītā Ch. 1: अर्जुनविषादयोगः)"
      ],
      [
        "निषण्णः / सन्नः",
        "seated / sunk / dejected"
      ]
    ]
  },
  {
    "id": "jg_0047",
    "dhatu": "षस्ज",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — षस्ज गतौ भ्वादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४) — सज्जति (पक्षे 'सज्ज' इति धातुः; सज्जः = उद्यतः अलङ्कृतः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A षोपदेश Gaṇa 1P seṭ root (initial ष → स by Pāṇini 6.1.64 → सज्जति, 'moves, equips, gets ready, clings'; closely interacting with षञ्ज → सजति!). Gives the ubiquitous Sanskrit words सज्जः (ready/prepared/equipped) and सज्जा (preparation/adornment)."
      },
      {
        "quote_html": "<u>सज्ज</u>ो भवेत् कर्मणि / रण<u>सज्जा</u>।",
        "source": "Itihāsa (इतिहासः) · Classical & Epic Sanskrit Usage (रामायण-महाभारतप्रयोगः)",
        "translation": "Sajjaḥ ('ready, equipped, armored') and sajjā ('preparation/adornment') are everyday Sanskrit expressions."
      }
    ],
    "derived_words": [
      [
        "सज्जः / सुसज्जितः",
        "ready / prepared / well-equipped"
      ],
      [
        "सज्जा / सज्जनम्",
        "preparation / adornment / getting ready (distinct from सज्जनः 'noble person')"
      ]
    ]
  },
  {
    "id": "jg_0603",
    "dhatu": "षह",
    "gana": 4,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ / हरिनामामृते — षह चक्यर्थे (तृप्तौ) दिवादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४) — सह्यति (भ्वादौ तु आत्मनेपदी सहते 'मर्षणे', चुरादौ साहयति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Harināmāmṛta & Mādhavīya Dhātuvṛtti",
        "translation": "Distinct from Gaṇa 1A षह (सहते 'endures'), this Divādi Gaṇa 4P entry (noted with cakyarthe / satisfaction in Jīva Gosvāmī's Dhātusaṅgraha, initial ष → स by 6.1.64) forms सह्यति (sahyati — 'is satisfied, contented, able to bear')."
      },
      {
        "quote_html": "<u>सह्य</u>ति चक्यर्थे / <u>सह्य</u>पर्वतः (पश्चिमघट्टः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti & Purāṇa Geography (माधवीयधातुवृत्तिः)",
        "translation": "Separates Divādi sahyati (4P) from Bhvādi sahate (1A); Sahya (Sahyādri) also names India's majestic Western Ghats range."
      }
    ],
    "derived_words": [
      [
        "सह्यति",
        "is satisfied / bears (Gaṇa 4P ṣopadeśa)"
      ],
      [
        "सह्यः / सह्याद्रिः",
        "endurable / bearable · the Western Ghats mountain range (Sahyādri)"
      ]
    ]
  }
]""")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    if (Path.cwd() / "dhatus.json").exists():
        return Path.cwd()
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_33_vrji_saha.py")


def source_rank(src: str) -> int:
    s = (src or "").strip()
    if s.startswith("Dhātuvṛtti"):
        return 0
    if s.startswith("Śruti"):
        return 1
    if s.startswith("Brahma Sūtra"):
        return 2
    if s.startswith("Itihāsa"):
        return 3
    if s.startswith("Purāṇa"):
        return 4
    if s.startswith("Smṛti"):
        return 5
    if s.startswith(("Śāstra", "Vyākaraṇa")):
        return 6
    if s.startswith(("Kāvya", "Stotra")):
        return 7
    return 6


def quote_sig(q: str) -> str:
    s = re.sub(r"<[^>]+>", "", q or "")
    s = re.sub(r"[\s।॥,\"'«»—\-–\.\(\)\[\]:;/]+", "", s)
    return s[:36]


def merge_entry(card: dict, entry: dict) -> tuple[int, int]:
    exs = card.setdefault("examples", [])
    existing_sigs = {quote_sig(e.get("quote_html", "")) for e in exs}
    added_ex = 0

    for new_ex in entry["examples"]:
        sg = quote_sig(new_ex["quote_html"])
        if sg and sg in existing_sigs:
            continue
        exs.append({
            "quote_html": new_ex["quote_html"],
            "source": new_ex["source"],
            "translation": new_ex["translation"],
        })
        if sg:
            existing_sigs.add(sg)
        added_ex += 1

    exs.sort(key=lambda e: source_rank(e.get("source", "")))

    words = card.setdefault("derived_words", [])
    by_w = {w.get("word", "").strip(): w for w in words}
    added_w = 0
    for w_txt, m_txt in entry["derived_words"]:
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
    dh_path = root / "data" / "dhatus.json" if (root / "data" / "dhatus.json").exists() else root / "dhatus.json"
    dhatus = json.loads(dh_path.read_text(encoding="utf-8-sig"))
    by_id = {d.get("id"): d for d in dhatus}

    before_q = sum(1 for d in dhatus if d.get("examples"))
    before_ex = sum(len(d.get("examples", [])) for d in dhatus)
    before_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    matched, ex_added, w_added = 0, 0, 0
    unmatched = []
    archive = []

    for e in ENTRIES:
        target = by_id.get(e["id"])
        if not target:
            unmatched.append((e["id"], e["dhatu"]))
            continue
        matched += 1
        ae, aw = merge_entry(target, e)
        ex_added += ae
        w_added += aw
        archive.append({
            "id": target.get("id"),
            "jg_num": target.get("jg_num"),
            "dhatu": target.get("dhatu"),
            "gana": target.get("gana"),
            "pada": target.get("pada"),
            "examples": e["examples"],
            "derived_words": [{"word": w, "meaning": m} for w, m in e["derived_words"]],
        })

    dh_path.write_text(json.dumps(dhatus, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    bdir = root / "batches"
    bdir.mkdir(exist_ok=True)
    (bdir / "batch_33_vrji_saha.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
        if m:
            next_v = max(int(m.group(1)) + 1, 34)
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
            sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_ex = sum(len(d.get("examples", [])) for d in dhatus)
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 33 Matched (Exact ID)    : {matched} / {len(ENTRIES)}")
    print(f"New Classified Examples Added  : {ex_added}")
    print(f"New Derived Words Added        : {w_added}")
    print(f"Enriched Dhātus (Before→After) : {before_q} → {after_q} / {len(dhatus)}")
    print(f"Total Examples (Before→After)  : {before_ex} → {after_ex}")
    print(f"Derived Words (Before→After)   : {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 33 (Classified Vritti-first): enrich vrji -> saha (52 Dhatus, 110 examples, 108 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
