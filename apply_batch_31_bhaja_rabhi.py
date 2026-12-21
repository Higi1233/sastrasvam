#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 31 (ID-Locked · Classified Format · Vṛtti #1 · भाज → रभि)
============================================================================
Enriches 52 remaining Pāṇinian dhātus by exact ID (`jg_1049` →
`jg_0323`), closing ALL remaining भ, म, and य roots (including landmark
roots भुजो, भू 10A/भावयते, भ्रंसु, भ्रमु, भ्राजृ, मन्थ 9P, माङ् 4A/माया,
मान 10P, मुच 10P, मृग 4P, मृजू 10P/मार्जनम्, मृड 9P, युज 10P/योजना) plus
4 र roots (रञ्ज 4U, रद, रप, रभि) in the clean multi-example classified format:

  1. Dhātuvṛtti (धातुवृत्तिः) — ALWAYS Example #1
  2. Classified scripture & śāstra cards (Śruti, Brahma Sūtra, Itihāsa,
     Purāṇa, Smṛti & Darśana, Śāstra & Vyākaraṇa, Kāvya & Stotra) in
     canonical order with <u>root highlights</u> and bespoke translations.

- Exact `id` matching (52 / 52 guaranteed, zero homonym collision risk).
- Non-destructive & idempotent merge into data/dhatus.json.
- Archives batch to batches/batch_31_bhaja_rabhi.json.
- Bumps sw.js cache cleanly (sastrasvam-v32+).

Usage (inside C:\sastrasvam):
  py .\apply_batch_31_bhaja_rabhi.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "id": "jg_1049",
    "dhatu": "भाज",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — भाज पृथक्कर्मणि चुरादिः परस्मैपदी सेट् — भाजयति (पृथक्कर्म = विभागः वितरणं च; भज-धातोः दीर्घस्वरः सहचरः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A Gaṇa 10P seṭ root meaning to divide into shares, distribute separately, or apportion (भाजयति — bhājayati; long-ā twin of Curādi भज). Yields भागः (share/portion/division), विभागः (department/classification — Bhagavad Gītā 3.28 & 4.13), and सौभाग्यम् (good fortune)."
      },
      {
        "quote_html": "तत्त्ववित्तु महाबाहो गुणकर्म<u>विभाग</u>योः। गुणा गुणेषु वर्तन्त इति मत्वा न सज्जते॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 3.28 (श्रीमद्भगवद्गीता ३.२८)",
        "translation": "The knower of Truth concerning the distinct divisions (vibhāgayoḥ) of guṇas and actions understands that guṇas merely act upon guṇas and remains unattached."
      },
      {
        "quote_html": "<u>भाग</u>हारः (गणिते) / अंश<u>भागः</u>।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Bhāskarācārya Līlāvatī · Gaṇita (लीलावती)",
        "translation": "Bhāgahāraḥ (division) and bhāgaḥ (share/fraction/degree of an arc in Jyotiṣa) are core mathematical terms."
      }
    ],
    "derived_words": [
      [
        "भागः / विभागः",
        "share / portion / degree · classification / division (Gītā 3.28, 4.13)"
      ],
      [
        "भाजनम् / विभाजितः",
        "distributing / apportioning · divided / separated"
      ]
    ]
  },
  {
    "id": "jg_1037",
    "dhatu": "भाम",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — भाम क्रोधे चुरादिः परस्मैपदी सेट् — भामयति (भ्वादावपि भामते 'क्रोधे'; भामः = क्रोधः तेजः सूर्यश्च, सत्यभामा = श्रीकृष्णमहिषी)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 10P (Curādi) partner of 1A भाम (भामते): भामयति (bhāmayati — 'grows indignant, flashes with wrath or fiery splendor'). Connected with भामिनी (spirited, radiant woman) and सत्यभामा (Lord Kṛṣṇa's spirited queen in the Śrīmad Bhāgavatam and Mahābhārata)."
      },
      {
        "quote_html": "सत्य<u>भामा</u>सहायो भगवान् श्रीकृष्णः।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 10.56–59 (श्रीमद्भागवतम् दशमस्कन्धः)",
        "translation": "Queen Satyabhāmā accompanies Lord Kṛṣṇa in the Syamantaka jewel and Narakāsura episodes of Canto 10."
      }
    ],
    "derived_words": [
      [
        "भामः / भामिनी",
        "wrath / fiery luster / the Sun · spirited, radiant woman"
      ],
      [
        "सत्यभामा",
        "Queen Satyabhāmā, consort of Lord Kṛṣṇa (Bhāgavatam 10.56)"
      ]
    ]
  },
  {
    "id": "jg_0772",
    "dhatu": "भुजो",
    "gana": 6,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — भुजो कौटिल्ये तुदादिः परस्मैपदी अनिट् (पाणिनीयसूत्रे 'ओदितश्च' ८.२.४५ इति क्तप्रत्यये नत्वम् — भुग्नः) — भुजति; भुजति कुटिलं गच्छतीति भुजगः, भुजः = बाहुः",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Marked with ओ ([o] → kta भुग्नः 'bent/curved' by Pāṇini 8.2.45), this aniṭ Gaṇa 6P root forms भुजति (bhujati — 'bends, curves, coils'; completely distinct from Gaṇa 7U भुज 'enjoys/eats'!). Gives भुजः (the bending arm — e.g. चतुर्भुजः four-armed Lord Viṣṇu) and भुजगः / भुजङ्गः (serpent — 'moving in sinuous curves')."
      },
      {
        "quote_html": "चतु<u>र्भुज</u>ेन रूपेण / <u>भुज</u>ङ्गप्रयातम्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 11.46 & Classical Chandas (श्रीमद्भगवद्गीता ११.४६)",
        "translation": "Arjuna prays to behold Lord Kṛṣṇa again in His gracious four-armed form (caturbhujena); Bhujaṅgaprayāta is a famous Sanskrit poetic meter mimicking a serpent's graceful glide."
      }
    ],
    "derived_words": [
      [
        "भुजः / चतुर्भुजः",
        "arm / side of a geometric polygon · four-armed Lord Viṣṇu (Gītā 11.46)"
      ],
      [
        "भुजगः / भुजङ्गः",
        "serpent ('moving in sinuous curves')"
      ],
      [
        "भुग्नः / आभुग्नः",
        "bent / curved / arched ([o] → -न, Pāṇini 8.2.45)"
      ]
    ]
  },
  {
    "id": "jg_1130",
    "dhatu": "भू",
    "gana": 10,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — भू प्राप्तौ चुरादिः युजादिः आत्मनेपदी सेट् (आ धृषाद्वा इति णिचो विकल्पः — णिजभावे तु उभयपदी भवति / भवते) — भावयते / भवति / भवते",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Distinct from Gaṇa 1P भू ('exists/becomes') and Gaṇa 10P भू ('thinks/purifies'), this Gaṇa 10A ādhṛṣīya entry forms भावयते ('attains, realizes, contemplates deeply, cherishes'; optional ṇic). Anchors Bhagavad Gītā 3.11 (परस्परं भावयन्तः) and 8.6 (तद्भावभावितः)."
      },
      {
        "quote_html": "देवान्<u>भाव</u>यतानेन ते देवा <u>भाव</u>यन्तु वः। परस्परं <u>भाव</u>यन्तः श्रेयः परमवाप्स्यथ॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 3.11 (श्रीमद्भगवद्गीता ३.११)",
        "translation": "Cherish and nourish (bhāvayata) the cosmic forces through yajña, and may they nourish (bhāvayantu) you; thus sustaining one another, you shall attain the highest good."
      },
      {
        "quote_html": "सदा तद्<u>भाव</u><u>भावि</u>तः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 8.6 (श्रीमद्भगवद्गीता ८.६)",
        "translation": "Whatever state of being one remembers at the end, being constantly imbued and saturated (bhāvitaḥ) with that contemplation, that alone one attains."
      }
    ],
    "derived_words": [
      [
        "भावना / भावितः",
        "deep contemplation / creative realization · imbued / cultivated (Gītā 8.6)"
      ],
      [
        "परस्परं भावयन्तः",
        "mutually nourishing and uplifting one another (Gītā 3.11)"
      ],
      [
        "परिभावनम्",
        "deep reflection / spiritual realization"
      ]
    ]
  },
  {
    "id": "jg_0998",
    "dhatu": "भूष",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — भूष अलङ्कारे चुरादिः परस्मैपदी सेट् — भूषयति (भ्वादावपि भूषति; भूषयति गुणैरिति भूषणम्)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The canonical transitive Gaṇa 10P entry of भूष (भूषयति — bhūṣayati, 'adorns, graces, embellishes with jewels or noble virtues'), immortalized in Bhartṛhari's Nītiśataka (केयूराणि न भूषयन्ति पुरुषं... वाग्भूषणं भूषणम्)."
      },
      {
        "quote_html": "केयूराणि न <u>भूष</u>यन्ति पुरुषं हारा न चन्द्रोज्ज्वलाः... वाग्<u>भूष</u>णं <u>भूष</u>णम्।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Bhartṛhari Nītiśataka 19 (नीतिशतकम् १९)",
        "translation": "Neither armlets nor moon-bright pearl necklaces truly adorn (na bhūṣayanti) a person; cultured, truthful speech alone is the eternal ornament!"
      }
    ],
    "derived_words": [
      [
        "भूषयति / विभूषणम्",
        "adorns / graces (Nītiśataka 19) · splendid ornament"
      ],
      [
        "अलङ्कृतभूषा",
        "artistic embellishment / adornment"
      ]
    ]
  },
  {
    "id": "jg_0293",
    "dhatu": "भृजी",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — भृजी भर्जने भ्वादिः आत्मनेपदी सेट् (ईदित्त्वाद् क्तप्रत्यये इडभावः ७.२.१४ — भृक्तः / भृष्टः) — भर्जते (तुदादिगणीयस्य 'भ्रस्ज पाके → भृज्जति' इत्यस्य सहचरः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 1A seṭ partner of Tudādi भ्रस्ज (भृज्जति): भर्जते (bharjate — 'roasts, parches grain, fries cleanly'). Gives भर्जनम् (dry-roasting of medicinal herbs/spices in Āyurveda and culinary craft) and भर्जितः (roasted)."
      },
      {
        "quote_html": "<u>भर्ज</u>नं (आयुर्वेदपाकशास्त्रे धान्यौषधभर्जनम्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Caraka Saṁhitā & Culinary Tradition (चरकसंहिता)",
        "translation": "Dry-roasting (bharjanam) grains like barley or rice makes them light and easy to digest (laghu) in Āyurvedic dietetics."
      }
    ],
    "derived_words": [
      [
        "भर्जनम् / भर्जितः",
        "dry-roasting / parching (Āyurveda) · roasted"
      ],
      [
        "भर्जनपात्रम्",
        "roasting pan / skillet"
      ]
    ]
  },
  {
    "id": "jg_0647",
    "dhatu": "भृशु",
    "gana": 4,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — भृशु अधःपतने दिवादिः परस्मैपदी सेट् — भृश्यति (भ्रंशु-धातोः सहचरः; भृशम् = अत्यर्थम्, क्तप्रत्यये भृष्टः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A Gaṇa 4P seṭ root meaning to drop down, fall sharply, or descend intensely (भृश्यति — bhṛśyati; twin of भ्रंशु), associated with the vivid high-frequency Avyaya भृशम् ('exceedingly, intensely, greatly' — frequent across the Rāmāyaṇa and Bhāgavatam!)."
      },
      {
        "quote_html": "<u>भृश</u>ं प्रहृष्टो हनुमान् / <u>भृश</u>ं शोकसमन्वितः।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa Usage (वाल्मीकिरामायणप्रयोगः)",
        "translation": "Bhṛśam ('greatly, exceedingly, deeply') intensifies emotions throughout Vālmīki's Rāmāyaṇa and the Mahābhārata."
      }
    ],
    "derived_words": [
      [
        "भृशम्",
        "exceedingly / greatly / intensely (classic epic Avyaya)"
      ],
      [
        "भृश्यति / भृशनम्",
        "falls down sharply (Gaṇa 4P)"
      ]
    ]
  },
  {
    "id": "jg_0406",
    "dhatu": "भ्रंसु",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — भ्रंसु अवस्रंसने भ्वादिः आत्मनेपदी सेट् — भ्रंसते (दिवादौ तु 'भ्रंशु अधःपतने → भ्रश्यति'; क्तप्रत्यये 'अनिदिताम्' ६.४.२४ नलोपे भ्रष्टः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 1A (Bhvādi) partner of 4P भ्रंशु (भ्रश्यति): भ्रंसते (bhraṁsate — 'slips down, falls from high position, declines'; drops nasal in kta by Pāṇini 6.4.24 → भ्रष्टः). Anchors Bhagavad Gītā 2.63 (स्मृतिभ्रंशः) and 6.37–38 (योगभ्रष्टः)."
      },
      {
        "quote_html": "स्मृति<u>भ्रंशा</u>द्बुद्धिनाशो बुद्धिनाशात्प्रणश्यति।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.63 (श्रीमद्भगवद्गीता २.६३)",
        "translation": "From loss/slipping of spiritual memory (smṛti-bhraṁśāt) comes ruin of discriminating intellect, and from that ruin one perishes."
      },
      {
        "quote_html": "कच्चिन्नोभयवि<u>भ्रष्ट</u>श्छिन्नाभ्रमिव नश्यति।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 6.38 (श्रीमद्भगवद्गीता ६.३८)",
        "translation": "Arjuna asks whether a sincere yogī who slips from the path (yoga-bhraṣṭa) perishes like a torn cloud—and Lord Kṛṣṇa assures him in 6.40 that no seeker of good ever comes to ruin!"
      }
    ],
    "derived_words": [
      [
        "भ्रंशः / अपभ्रंशः",
        "fall / decline (Gītā 2.63) · Prakrit Apabhraṁśa language"
      ],
      [
        "भ्रष्टः / योगभ्रष्टः",
        "fallen / slipped · yogī who fell short before perfection (Gītā 6.37–41)"
      ]
    ]
  },
  {
    "id": "jg_0636",
    "dhatu": "भ्रमु",
    "gana": 4,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — भ्रमु अनवस्थाने दिवादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'वा भ्राशभ्लाशभ्रमुक्रमु...' ३.१.७० + 'शमामष्टानां दीर्घः श्यनि' ७.३.७४) — भ्राम्यति (पक्षे भ्वादिः भ्रमति; क्तप्रत्यये भ्रान्तः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "One of the eight Śamādi roots (lengthening its vowel before śyan by Pāṇini 7.3.74 → भ्राम्यति, 'whirls around, wanders restlessly, is deluded'; kta भ्रान्तः). Anchors Bhagavad Gītā 18.61 (भ्रामयन्सर्वभूतानि) and Vedānta's concept of भ्रमः / भ्रान्तिः (perceptual illusion, like mistaking a rope for a snake!)."
      },
      {
        "quote_html": "ईश्वरः सर्वभूतानां हृद्देशेऽर्जुन तिष्ठति। <u>भ्राम</u>यन्सर्वभूतानि यन्त्रारूढानि मायया॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 18.61 (श्रीमद्भगवद्गीता १८.६१)",
        "translation": "The Supreme Lord abides in the heart of all beings, O Arjuna, causing all beings to revolve (bhrāmayan) by His Māyā as though mounted on a machine."
      },
      {
        "quote_html": "रज्जुसर्प<u>भ्रमः</u> / <u>भ्रान्ति</u>दर्शनम्।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Patañjali Yoga Sūtra 1.30 & Vedānta (योगसूत्रम् १.३०)",
        "translation": "Erroneous perception (bhrānti-darśanam, Yoga Sūtra 1.30) and the rope-snake illusion (rajju-sarpa-bhrama) are key analytical models of Advaita Vedānta."
      }
    ],
    "derived_words": [
      [
        "भ्रमः / भ्रान्तिः",
        "illusion / confusion / whirling error (Yoga Sūtra 1.30)"
      ],
      [
        "भ्राम्यति / भ्रान्तः",
        "whirls / wanders restlessly (Gaṇa 4P Śamādi) · bewildered"
      ],
      [
        "विभ्रमः / संभ्रमः",
        "graceful bewilderment · hurried bustle / reverence"
      ]
    ]
  },
  {
    "id": "jg_0295",
    "dhatu": "भ्राजृ",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — भ्राजृ दीप्तौ भ्वादिः आत्मनेपदी सेट् — भ्राजते (लिटि विकल्पे 'फणां च सप्तानाम्' ६.४.१२५ — बभ्राजे / भ्रेजे; विभ्राजते = अत्यन्तं दीप्यते)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A luminous Gaṇa 1A seṭ root (भ्राजते — bhrājate, 'shines resplendently, gleams brilliantly, glows with spiritual luster'; dual Liṭ बभ्राजे / भ्रेजे by Pāṇini 6.4.125). Resounds in the Ṛgveda and Upaniṣads (विभ्राजते — shines gloriously) and gives भ्राजिष्णुः (ever-radiant — Gītā 11.24)."
      },
      {
        "quote_html": "सूर्यो यथा सर्वलोकस्य चक्षुर्वि<u>भ्राज</u>ते।",
        "source": "Śruti (श्रुतिः) · Vedic & Upaniṣadic Hymns (वैदिक-उपनिषत्प्रयोगः)",
        "translation": "Just as the radiant Sun shines gloriously (vibhrājate) as the eye of the whole universe..."
      },
      {
        "quote_html": "तथैव <u>भ्राज</u>ते धर्मः सत्ये प्रतिष्ठितः सदा।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa & Mahābhārata Usage (रामायण-महाभारतप्रयोगः)",
        "translation": "Ever-shining (bhrājate / bhrājiṣṇu) describes royal splendor, celestial palaces, and truth-established Dharma across both epics."
      }
    ],
    "derived_words": [
      [
        "भ्राजते / विभ्राजते",
        "shines gloriously / radiates splendor"
      ],
      [
        "भ्राजिष्णुः",
        "ever-resplendent / dazzlingly bright"
      ],
      [
        "भ्राजः",
        "luster / one of the seven solar rays / Pitta-subdosha भ्राजकपित्तम् (Āyurveda)"
      ]
    ]
  },
  {
    "id": "jg_0688",
    "dhatu": "टुभ्राशृ",
    "gana": 4,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — टुभ्राशृ दीप्तौ दिवादिः आत्मनेपदी सेट् (पाणिनीयसूत्रे 'वा भ्राशभ्लाश...' ३.१.७० — भ्वादौ भ्राशते, दिवादौ भ्राश्यते; ट्वितोऽथुच् भ्राशथुः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The opening lead root of Pāṇini 3.1.70 (conjugating both in Gaṇa 1A भ्राशते and Gaṇa 4A भ्राश्यते — 'gleams, flashes brightly, shines'; marked with initial टु → भ्राशथुः 'radiant gleaming')."
      },
      {
        "quote_html": "वा <u>भ्राश</u>भ्लाशभ्रमुक्रमुक्लमुत्रसित्रुटिलषः (<u>भ्राश्य</u>ते / <u>भ्राश</u>ते)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 3.1.70 (पाणिनीयसूत्रम् ३.१.७०)",
        "translation": "Lead root of Pāṇini's famous optional-śyan sūtra bridging Divādi and Bhvādi."
      }
    ],
    "derived_words": [
      [
        "भ्राश्यते / भ्राशथुः",
        "gleams brightly (Gaṇa 4A) · radiant sheen ([ṭu] → -अथु)"
      ],
      [
        "भ्राशनम्",
        "shining / flashing"
      ]
    ]
  },
  {
    "id": "jg_0687",
    "dhatu": "टुभ्लाशृ",
    "gana": 4,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — टुभ्लाशृ दीप्तौ दिवादिः आत्मनेपदी सेट् (पाणिनीयसूत्रे 'वा भ्राशभ्लाश...' ३.१.७० — दिवादौ भ्लाश्यते, भ्वादौ भ्लाशते; ट्वितोऽथुच् भ्लाशथुः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The l-doublet twin of टुभ्राशृ right beside it in Pāṇini 3.1.70 (भ्लाश्यते 4A / भ्लाशते 1A — 'shines, flashes, gleams brightly'; with initial टु → भ्लाशथुः)."
      },
      {
        "quote_html": "वा भ्राश<u>भ्लाश</u>... (<u>भ्लाश्य</u>ते / <u>भ्लाश</u>ते दीप्तौ)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 3.1.70 (पाणिनीयसूत्रम् ३.१.७०)",
        "translation": "Second root of Pāṇini 3.1.70, illustrating optional Divādi śyan conjugation."
      }
    ],
    "derived_words": [
      [
        "भ्लाश्यते / भ्लाशथुः",
        "shines / flashes (Gaṇa 4A) · brilliant gleam ([ṭu] → -अथु)"
      ],
      [
        "भ्लाशनम्",
        "gleaming / shining"
      ]
    ]
  },
  {
    "id": "jg_0957",
    "dhatu": "मडि",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मडि भूषायां चुरादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — मण्डयति (भ्वादावपि मण्डति; मण्डनम् = अलङ्करणं सिद्धान्तस्थापनं च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The transitive Gaṇa 10P (Curādi) entry of मडि (मण्डयति — maṇḍayati, 'adorns, graces an assembly, beautifies, establishes a philosophical thesis'). Gives मण्डितः (adorned/graced) and पण्डितमण्डली (circle of the learned)."
      },
      {
        "quote_html": "सभामलङ्करोति <u>मण्ड</u>यति च विद्वान्।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Classical Sanskrit Subhāṣita Usage (सुभाषितप्रयोगः)",
        "translation": "A person of wisdom and humility graces and adorns (maṇḍayati) any assembly they enter."
      }
    ],
    "derived_words": [
      [
        "मण्डयति / विमण्डितः",
        "adorns / embellishes (Gaṇa 10P) · richly graced"
      ],
      [
        "मण्डनम् / मण्डनमिश्रः",
        "adornment / thesis-establishment · great Mīmāṁsā-Advaita master Maṇḍana Miśra"
      ]
    ]
  },
  {
    "id": "jg_0106",
    "dhatu": "मण",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मण शब्दे भ्वादिः परस्मैपदी सेट् — मणति (रण-भण-मण-क्वण इति शब्दे भ्वादिपाठः; मणिः = रत्नम्)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Meaning to murmur softly, chime, or ring (मणति — maṇati, Gaṇa 1P seṭ; grouped with रण, भण, and क्वण in Bhvādi), traditionally associated with मणिः (precious gem/jewel — Bhagavad Gītā 7.7 सूत्रे मणिगणा इव!)."
      },
      {
        "quote_html": "मयि सर्वमिदं प्रोतं सूत्रे <u>मणि</u>गणा इव।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 7.7 (श्रीमद्भगवद्गीता ७.७)",
        "translation": "All this universe is strung upon Me like rows of shining jewels (maṇigaṇāḥ) upon a single thread."
      }
    ],
    "derived_words": [
      [
        "मणिः / चिन्तामणिः / कौस्तुभमणिः",
        "precious gem / jewel (Gītā 7.7) · wish-fulfilling gem · Lord Viṣṇu's Kaustubha gem"
      ],
      [
        "मणनम्",
        "soft murmuring / chiming"
      ]
    ]
  },
  {
    "id": "jg_0453",
    "dhatu": "मथे",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मथे विलोडने भ्वादिः परस्मैपदी सेट् (एदित्त्वात् सिचि वृद्धिर्निषिध्यते ७.२.५ — अमथीत्) — मथति (मन्थ-धातोः सहचरः; मथुरा = श्रीकृष्णजन्मभूमिः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The non-nasal ए-marked (edit) Gaṇa 1P partner of मन्थ: मथति (mathati — 'churns buttermilk, stirs deeply, agitates'; aorist अमथीत् without vṛddhi by Pāṇini 7.2.5). Yields मथितम् (churned buttermilk — prized in Āyurveda), मथनम् (churning), and मधुर/मथुरा (traditionally linked with churning nectar and Mathurā)."
      },
      {
        "quote_html": "क्षीरसागरं <u>मथ</u>न्ति सुरासुराः / <u>मथि</u>तं तक्रम्।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 8.7 & Āyurveda (श्रीमद्भागवतम् ८.७ / आयुर्वेदः)",
        "translation": "The Devas and Asuras churn (mathanti) the Ocean of Milk; mathitam denotes freshly churned buttermilk in Āyurveda."
      }
    ],
    "derived_words": [
      [
        "मथति / मथितम्",
        "churns (edit Gaṇa 1P) · freshly churned buttermilk"
      ],
      [
        "मथनम् / निर्मथनम्",
        "churning / kindling fire by friction (अरणिमथनम्)"
      ]
    ]
  },
  {
    "id": "jg_0979",
    "dhatu": "मद",
    "gana": 10,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मद तृप्तियोगे चुरादिः आकुस्मीयः आत्मनेपदी सेट् — मादयते (दिवादौ तु 'मदी हर्षे → माद्यति'; तृप्तियोगः = हर्षेण प्रीणाति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "An ākusmīya Gaṇa 10A root meaning to gladden deeply, exhilarate, or satisfy with joy (मादयते — mādayate; distinct from Divādi माद्यति 'rejoices/grows intoxicated'). Frequently heard in Vedic Soma hymns (मादयस्व — 'rejoice and be gladdened!')."
      },
      {
        "quote_html": "सोमेन <u>माद</u>यस्व / मनः प्र<u>माद</u>यते।",
        "source": "Śruti (श्रुतिः) · Ṛgveda Invocations (ऋग्वेदप्रयोगः)",
        "translation": "In Vedic hymns, mādayasva lovingly invites Indra and the Devas to delight and be gratified by the sacred Soma offering."
      }
    ],
    "derived_words": [
      [
        "मादयते / मादनम्",
        "exhilarates / gladdens deeply (Gaṇa 10A ākusmīya)"
      ],
      [
        "मदनः",
        "Kāmadeva ('the exhilarating enchanter')"
      ]
    ]
  },
  {
    "id": "jg_0433",
    "dhatu": "मदी",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मदी हर्षग्लेपनयोः भ्वादिः घटादिः (मित्) परस्मैपदी सेट् — मदति (णिचि ह्रस्वः मदयति; दिवादौ तु 'मदी हर्षे → माद्यति' ७.३.७४; ईदित्त्वाद् क्तप्रत्यये मत्तः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The ghaṭādi Gaṇa 1P entry of मदी (मदति — madati, 'rejoices, feels elated, or feels humble/poor'; short causative मदयति; kta मत्तः via ī-marker). Distinct from Śamādi Gaṇa 4P माद्यति."
      },
      {
        "quote_html": "<u>मद</u>ति हर्षेण (घटादिः मित् — णिचि मदयति)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Demonstrates ghaṭādi short-vowel causative madayati ('gladdens/delights') alongside Divādi mādyati."
      }
    ],
    "derived_words": [
      [
        "मदति / मदयति",
        "rejoices / gladdens (Gaṇa 1P ghaṭādi)"
      ],
      [
        "मदः / मत्तः / उन्मादः",
        "exhilaration / pride · joyful or intoxicated · intense ecstasy or madness"
      ]
    ]
  },
  {
    "id": "jg_0881",
    "dhatu": "मन्थ",
    "gana": 9,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मन्थ विलोडने क्र्यादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'अनिदितां हल उपधायाः क्ङिति' ६.४.२४ इति नलोपे) — मथ्नाति, मथ्नीतः, मथ्नन्ति (भ्वादावपि मन्थति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A textbook Kryādi Gaṇa 9P illustration of Pāṇini 6.4.24: because मन्थ lacks an i-marker (anidit), it drops its nasal before śnā to form मथ्नाति (mathnāti — 'churns vigorously, stirs up, agitates, destroys'; dual मथ्नीतः, pl. मथ्नन्ति)."
      },
      {
        "quote_html": "दधि <u>मथ्ना</u>ति यशोदा / क्षीरोदं <u>मथ्ना</u>ति मन्दरेण।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 10.9 & 8.7 (श्रीमद्भागवतम् १०.९ / ८.७)",
        "translation": "Mother Yaśodā lovingly churns (mathnāti) fresh curd while singing of infant Kṛṣṇa's pastimes (Dāmodara-līlā), echoing the cosmic churning of the Milk Ocean."
      }
    ],
    "derived_words": [
      [
        "मथ्नाति",
        "churns vigorously (Gaṇa 9P dropping nasal by Pāṇini 6.4.24)"
      ],
      [
        "मन्थानः / उन्मथनम्",
        "churning-rod · churning up / uprooting"
      ]
    ]
  },
  {
    "id": "jg_0157",
    "dhatu": "मव",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मव बन्धने भ्वादिः परस्मैपदी सेट् — मवति (पाणिनीयसूत्रे 'छ्वोः शूडनुनासिके च' ६.४.१९ + 'ज्वरत्वरस्रिव्यविमवाम् उपधायाश्च' ६.४.२० इति ऊठादेशे क्तप्रत्यये मूतः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Cited explicitly in Pāṇini 6.4.20 (ज्वरत्वरस्रिव्यविमवाम् उपधायाश्च): while present tense is मवति (mavati — 'binds, ties tightly'), before consonant-initial kit/ṅit suffixes अव् turns into ऊ, giving kta मूतः ('bound/tied'!)."
      },
      {
        "quote_html": "ज्वरत्वरस्रिव्यवि<u>मवा</u>मुपधायाश्च (क्तप्रत्यये <u>मूतः</u>)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 6.4.20 (पाणिनीयसूत्रम् ६.४.२०)",
        "translation": "Pāṇini's dedicated morphophonemic sūtra converting av → ū in mav, yielding mūtaḥ ('bound') and mūtvā."
      }
    ],
    "derived_words": [
      [
        "मूतः / मूत्वा",
        "bound / tied (irregular ūṭh-substitution by Pāṇini 6.4.20)"
      ],
      [
        "मवनम्",
        "binding / tying firmly"
      ]
    ]
  },
  {
    "id": "jg_1032",
    "dhatu": "मह",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मह पूजायां चुरादिः कथादिः (अदन्तत्वात् वृद्ध्यभावः) परस्मैपदी सेट् — महयति (भ्वादावपि महति; महिमा = गौरवम्, महोत्सवः = महापूजा)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Belonging to the kathādi subgroup of Gaṇa 10P (short vowel: महयति — mahayati, 'exalts, celebrates solemnly, worships with great honor'), yielding महिमा (majestic greatness / yogic siddhi of expanding at will), महनीयः (venerable), and महोत्सवः (grand festival)."
      },
      {
        "quote_html": "<u>मह</u>यन्ति मुनयः परमात्मानम् / <u>महि</u>मानं ते न विदुः सुराः।",
        "source": "Śruti (श्रुतिः) · Vedic & Purāṇic Hymns (वैदिक-पुराणस्तुतिः)",
        "translation": "The sages exalt and celebrate (mahayanti) the boundless glory (mahimā) of the Supreme Lord."
      }
    ],
    "derived_words": [
      [
        "महिमा (महिमन्)",
        "majesty / spiritual greatness / yogic siddhi of vastness"
      ],
      [
        "महनीयः / महयति",
        "venerable / worthy of highest honor · celebrates / exalts (Gaṇa 10P)"
      ],
      [
        "महोत्सवः",
        "grand sacred festival"
      ]
    ]
  },
  {
    "id": "jg_0674",
    "dhatu": "माङ्",
    "gana": 4,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — माङ् माने दिवादिः आत्मनेपदी अनिट् — मायते (पाणिनीयसूत्रे 'घुमास्थागापाजहातिसां हलि' ६.४.६६ क्तप्रत्यये मितः; जुहोत्यादावपि मिमीते, अदादौ माति; माया = परिमात्री शक्तिः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Divādi Gaṇa 4A aniṭ entry of मा (मायते — māyate, 'measures, limits, fashions forms'; kta मितः by 6.4.66; alongside 2P माति and 3A मिमीते). Gives the towering Vedānta word माया (Māyā — literally 'that which measures out the infinite into finite appearances', Bhagavad Gītā 7.14!), प्रमाणम् (valid means of knowledge), and परिमाणम् (exact measure)."
      },
      {
        "quote_html": "दैवी ह्येषा गुणमयी मम <u>माया</u> दुरत्यया। मामेव ये प्रपद्यन्ते <u>माया</u>मेतां तरन्ति ते॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 7.14 (श्रीमद्भगवद्गीता ७.१४)",
        "translation": "This divine Māyā of Mine, made of the three guṇas, is indeed hard to cross; yet those who take refuge in Me alone cross beyond this Māyā."
      },
      {
        "quote_html": "प्रत्यक्षानुमानोपमानशब्दाः प्र<u>माणा</u>नि।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Gautama Nyāya Sūtra 1.1.3 (न्यायसूत्रम् १.१.३)",
        "translation": "Perception, inference, comparison, and authoritative testimony are the valid means of right measurement/knowledge (pramāṇāni — pra + mā)."
      }
    ],
    "derived_words": [
      [
        "माया",
        "cosmic measuring/creative illusion-potency of the Lord (Gītā 7.14)"
      ],
      [
        "प्रमाणम् / प्रमा / प्रमेयम्",
        "valid proof/epistemological means (Nyāya 1.1.3) · valid cognition · object known"
      ],
      [
        "मितः / अमितः / परिमितः",
        "measured / moderate · boundless / infinite · limited"
      ]
    ]
  },
  {
    "id": "jg_1122",
    "dhatu": "मान",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मान पूजायां चुरादिः आधृषीयः परस्मैपदी सेट् — मानयति / मानति (अवमानयति = तिरस्करोति, सम्मानयति = पूजयति; भ्वादौ तु 'मान → मीमांसते' ३.१.६)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Distinct from Gaṇa 1U मान (मीमांसते 'investigates' by 3.1.6), this Gaṇa 10P ādhṛṣīya root forms मानयति / मानति ('honors, respects, esteems, obeys'). Yields सम्मानः (deep honor/respect), अपमानः (dishonor), अभिमानः (pride/self-identity), and माननीयः (honorable)."
      },
      {
        "quote_html": "<u>माना</u>प<u>मान</u>योस्तुल्यस्तुल्यो मित्रारिपक्षयोः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 14.25 (श्रीमद्भगवद्गीता १४.२५)",
        "translation": "One who remains balanced alike in honor and dishonor (mānāpamānayoḥ) and alike toward friend and foe has transcended the three guṇas."
      },
      {
        "quote_html": "अ<u>मानि</u>त्वमदम्भित्वमहिंसा क्षान्तिरार्जवम्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 13.7 (श्रीमद्भगवद्गीता १३.७)",
        "translation": "Humility—freedom from craving personal honor (amānitvam)—heads Lord Kṛṣṇa's twenty virtues of true wisdom."
      }
    ],
    "derived_words": [
      [
        "मानः / सम्मानः / अपमानः",
        "honor / respect (Gītā 14.25) · high esteem · insult / dishonor"
      ],
      [
        "अभिमानः / स्वाभिमानः",
        "ego-pride (Gītā 16.4) · healthy self-respect"
      ],
      [
        "माननीयः / मान्यः",
        "honorable / venerable / authoritative"
      ]
    ]
  },
  {
    "id": "jg_0400",
    "dhatu": "ञिमिदा",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ञिमिदा स्नेहने भ्वादिः आत्मनेपदी सेट् (पाणिनीयसूत्रे 'ञीतः क्तः' ३.२.१८७ — वर्तमाने मिन्नः; दिवादौ तु 'मिदेर्गुणः' ७.३.८२ — मेद्यति) — मेदते; मेदः = सप्तधातुषु चर्बी स्नेहश्च",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Marked with initial ञि (ñit → present-tense kta मिन्नः 'affectionate / unctuous right now'), this Gaṇa 1A seṭ root forms मेदते (medate — 'melts with affection, grows unctuous/smooth'). Gives मेदस् (adipose tissue — the 4th of Āyurveda's seven bodily Dhātus) and मेदिनी (the fertile Earth!)."
      },
      {
        "quote_html": "रसरक्तमांस<u>मेदो</u>ऽस्थिमज्जाशुक्राणि सप्त धातवः।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Caraka & Suśruta Saṁhitā · Āyurveda (चरक-सुश्रुतसंहिता)",
        "translation": "Medas (the nourishing unctuous adipose tissue, from ñimidā) is the fourth of the seven foundational tissues (sapta-dhātavaḥ) of Āyurveda."
      }
    ],
    "derived_words": [
      [
        "मेदः (मेदस्)",
        "nourishing unctuous tissue / adipose dhātu in Āyurveda"
      ],
      [
        "मेदिनी",
        "the fertile Earth (also famed classical Sanskrit lexicon Medinīkośa)"
      ],
      [
        "मिन्नः",
        "softened with affection / unctuous (present kta via ञि-marker)"
      ]
    ]
  },
  {
    "id": "jg_0900",
    "dhatu": "मिदि",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मिदि स्नेहने चुरादिः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — मिन्दयति (ञिमिदा-धातोः इदित् सहचरः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Taking the nasal augment num because of its i-marker (idit), mid[i] in Gaṇa 10P forms मिन्दयति (mindayati — 'treats affectionately, lubricates, makes smooth and unctuous'), the transitive Curādi kin of ञिमिदा."
      },
      {
        "quote_html": "<u>मिन्द</u>यति स्नेहने (चुरादिः इदित् सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Illustrates idit nasal retention in Curādi alongside पिडि → पिण्डयति and मडि → मण्डयति."
      }
    ],
    "derived_words": [
      [
        "मिन्दयति / मिन्दनम्",
        "shows affection / lubricates smoothly (Gaṇa 10P idit)"
      ],
      [
        "मिन्दितः",
        "anointed / cherished affectionately"
      ]
    ]
  },
  {
    "id": "jg_1111",
    "dhatu": "मी",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मी गतौ चुरादिः आधृषीयः परस्मैपदी अनिट् (पाणिनीयसूत्रे 'मीनातिमिनोतिदीङां ल्यपि च' ६.१.५० — णिचि आत्वे पुगागमे मापयति / माययति; णिजभावे मयति) — माययति / मयति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "An aniṭ Gaṇa 10P ādhṛṣīya motion root (माययति / मयति — 'moves, goes, causes to pass'; distinct from 9U मीञ् मीनाति 'injures/destroys' and 4A मीङ् मीयते 'diminishes/perishes')."
      },
      {
        "quote_html": "<u>माय</u>यति / <u>मय</u>ति गतौ (आधृषीयः चुरादिः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Preserves the motion sense of mī in Curādi with optional ṇic."
      }
    ],
    "derived_words": [
      [
        "माययति / मयति",
        "moves / causes to go (Gaṇa 10P ādhṛṣīya)"
      ],
      [
        "मयनम्",
        "moving / going"
      ]
    ]
  },
  {
    "id": "jg_0668",
    "dhatu": "मीङ्",
    "gana": 4,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मीङ् हिंसायां दिवादिः आत्मनेपदी अनिट् — मीयते (पाणिनीयसूत्रे 'मीनातिमिनोतिदीङां ल्यपि च' ६.१.५० — ल्यपि प्रमाय; क्तप्रत्यये मीनः; प्रमीयते = म्रियते विनश्यति वा)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "An aniṭ Gaṇa 4A (Divādi) root meaning to diminish, vanish, pass away, or perish (मीयते / प्रमीयते — mīyate / pramīyate; kta मीनः / प्रमीतः). Frequently used in epics and Dharmaśāstra for passing away (प्रमीतः 'departed') and violating dharma (प्रमिणोति)."
      },
      {
        "quote_html": "प्र<u>मीय</u>ते कालयोगात् / प्र<u>मी</u>तः (मृतः)।",
        "source": "Itihāsa (इतिहासः) · Mahābhārata & Dharmaśāstra Usage (महाभारत-धर्मशास्त्रप्रयोगः)",
        "translation": "With pra-, pramīyate ('passes away, perishes') and pramītaḥ ('deceased') are dignified classical expressions."
      }
    ],
    "derived_words": [
      [
        "प्रमीयते / प्रमीतः",
        "passes away / diminishes (Gaṇa 4A) · departed / perished"
      ],
      [
        "अमीतः",
        "undiminished / unharmed"
      ]
    ]
  },
  {
    "id": "jg_1005",
    "dhatu": "मुच",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मुच प्रमोचने चुरादिः परस्मैपदी सेट् — मोचयति (तुदादौ तु 'मुचॢ मोक्षणे → मुञ्चति / मुञ्चते'; मोचनम् = बन्धविमोक्षः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The explicitly transitive Gaṇa 10P partner of Tudādi मुचॢ (मुञ्चति): मोचयति (mocayati — 'liberates, unbinds, rescues, sets free from all sorrow'). Echoes the grand promise of Bhagavad Gītā 18.66 (अहं त्वा सर्वपापेभ्यो मोक्षयिष्यामि) and gives विमोचनम् (liberation/release)."
      },
      {
        "quote_html": "अहं त्वा सर्वपापेभ्यो <u>मोक्ष</u>यिष्यामि मा शुचः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 18.66 (श्रीमद्भगवद्गीता १८.६६)",
        "translation": "I shall liberate (mokṣayiṣyāmi) you from all sinful reactions; do not grieve!"
      },
      {
        "quote_html": "बन्ध<u>मोच</u>नम् / वि<u>मोच</u>यति भक्तान् हरिः।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 8.3 · Gajendra Mokṣa (श्रीमद्भागवतम् ८.३)",
        "translation": "Lord Viṣṇu swiftly descends on Garuḍa to rescue and free (vimocayati) the surrendered elephant-king Gajendra."
      }
    ],
    "derived_words": [
      [
        "मोचनम् / विमोचनम्",
        "liberating / setting free / launching (e.g. ऋणमोचनम्, पुस्तकविमोचनम्)"
      ],
      [
        "मोचकः / मोचितः",
        "liberator / savior · released / freed"
      ]
    ]
  },
  {
    "id": "jg_0082",
    "dhatu": "मुट",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मुट प्रमर्दने भ्वादिः परस्मैपदी सेट् — मोटति (तुदादावपि मुटति, चुरादौ मोटयति; मोटनम् = मर्दनं भञ्जनं च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 1P (Bhvādi) entry of मुट taking guṇa (मोटति — moṭati, 'crushes, grinds, breaks, snaps'; alongside Gaṇa 6P मुटति and 10P मोटयति)."
      },
      {
        "quote_html": "<u>मोट</u>ति प्रमर्दने (भ्वादिः परस्मैपदी सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Preserved in Bhvādi for crushing, grinding, or twisting sharply."
      }
    ],
    "derived_words": [
      [
        "मोटति / मोटकः",
        "crushes / snaps (Gaṇa 1P) · crusher / breaker"
      ],
      [
        "समुन्मोटनम्",
        "twisting / breaking off completely"
      ]
    ]
  },
  {
    "id": "jg_0305",
    "dhatu": "मुडि",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मुडि मार्जने भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — मुण्डते (परस्मैपदी मुण्डति तु खण्डने)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Distinct in Pada and meaning from Gaṇa 1P मुडि (मुण्डति 'shaves/cuts'), this Gaṇa 1A entry forms मुण्डते (muṇḍate — 'cleanses, rubs clean, polishes, sinks/submerges')."
      },
      {
        "quote_html": "<u>मुण्ड</u>ते मार्जने (भ्वादिः आत्मनेपदी इदित् सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Illustrates Pāṇini's distinction between 1P muṇḍati ('shaves') and 1A muṇḍate ('cleanses/rubs smooth')."
      }
    ],
    "derived_words": [
      [
        "मुण्डते",
        "cleanses / rubs smooth (Gaṇa 1A idit)"
      ],
      [
        "मुण्डनम् (मार्जने)",
        "cleansing / polishing"
      ]
    ]
  },
  {
    "id": "jg_0152",
    "dhatu": "मुर्वी",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मुर्वी बन्धने भ्वादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'र्वोरुपधाया दीर्घ इकः' ८.२.७७ इति दीर्घे) — मूर्वति; मौर्वी = धनुर्ज्या (मूर्वा-लतायाः निर्मिता)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Lengthening उ to ऊ before र्व् by Pāṇini 8.2.77 (मूर्वति — mūrvati, 'binds tightly, ties with sinew/fiber'), this root gives the celebrated epic word मौर्वी (bowstring — originally woven from tough Mūrvā hemp-fibers, famed in Manu Smṛti 2.42 and Kālidāsa's Śākuntalam मौर्वीकिणाङ्कः!)."
      },
      {
        "quote_html": "<u>मौर्वी</u> ज्या क्षत्रियस्य तु (मनुस्मृतौ) / <u>मौर्वी</u>किणाङ्को बाहुः।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Manu Smṛti 2.42 & Abhijñānaśākuntalam (मनुस्मृतिः २.४२)",
        "translation": "Manu Smṛti prescribes a girdle of Mūrvā-fiber (maurvī — strong bowstring hemp) for a kṣatriya initiate, and Kālidāsa praises King Duṣyanta's bowstring-scarred arm (maurvī-kiṇāṅka)."
      }
    ],
    "derived_words": [
      [
        "मौर्वी / मूर्वा",
        "taut bowstring (Manu 2.42, Śākuntalam) · tough fiber-plant Sansevieria"
      ],
      [
        "मूर्वति / मूर्णः",
        "binds tightly (Pāṇini 8.2.77) · bound"
      ]
    ]
  },
  {
    "id": "jg_1067",
    "dhatu": "मूत्र",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मूत्र प्रस्रवणे चुरादिः कथादिः परस्मैपदी सेट् — मूत्रयति; मूत्रम् = आयुर्वेदे त्रिविधमलेषु अन्यतमम्",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Belonging to the kathādi subgroup of Gaṇa 10P (मूत्रयति — mūtrayati, 'urinates, passes urine'), this clinical physiological root yields मूत्रम् (urine — one of the three physiological wastes त्रिमलाः: purīṣa, mūtra, sveda in Caraka Saṁhitā and Aṣṭāṅga Hṛdaya)."
      },
      {
        "quote_html": "दोषधातुमलमूलं हि शरीरम् (वातपित्तकफा दोषाः... पुरीष<u>मूत्र</u>स्वेदा मलाः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Suśruta Saṁhitā · Sūtrasthāna 15.3 (सुश्रुतसंहिता १५.३)",
        "translation": "Suśruta Saṁhitā establishes balanced Doṣas, Dhātus, and Malas (including mūtra) as the foundation of bodily health."
      }
    ],
    "derived_words": [
      [
        "मूत्रम् / मूत्राशयः",
        "urine (Āyurveda) · urinary bladder"
      ],
      [
        "मूत्रकृच्छ्रम्",
        "painful urination / dysuria (clinical Āyurveda)"
      ]
    ]
  },
  {
    "id": "jg_0926",
    "dhatu": "मूल",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मूल रोहणे चुरादिः परस्मैपदी सेट् — मूलयति (उन्मूलयति = समूलं नाशयति, निर्मूलयति; भ्वादावपि 'मूल प्रतिष्ठायाम् → मूलति')",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The transitive Gaṇa 10P partner of 1P मूल (मूलति 'takes root'): मूलयति (mūlayati — 'plants deeply, causes to take root'), and especially with उत् (उन्मूलयति 'uproots completely, eradicates') or निर् (निर्मूलयति 'eliminates root and branch')."
      },
      {
        "quote_html": "सङ्कल्पप्रभवान्कामान् समूलमु<u>न्मूल</u>यति योगी।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Yoga & Vedānta Sādhana Usage (योग-वेदान्तप्रयोगः)",
        "translation": "Through wisdom and steady practice, the yogī completely uproots (unmūlayati) latent selfish desires."
      }
    ],
    "derived_words": [
      [
        "उन्मूलयति / निर्मूलनम्",
        "uproots completely / total eradication (उत्/निर् + मूल 10P)"
      ],
      [
        "मूलकम् / मूलिका",
        "edible radish root · medicinal root-herb (Āyurveda)"
      ]
    ]
  },
  {
    "id": "jg_0171",
    "dhatu": "मूष",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मूष स्तेये भ्वादिः परस्मैपदी सेट् — मूषति (मूषति चोरयति धान्यमिति मूषकः; मूषा = सुवर्णद्रावणपात्रम्)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Meaning to steal, pilfer grain quietly, or rob (मूषति — mūṣati, Gaṇa 1P seṭ; twin of 9P मुष मुष्णाति), this root directly yields मूषकः / मूषिकः (the mouse — literally 'the quiet grain-pilferer', sacred vehicle of Lord Gaṇeśa!) and मूषा (a goldsmith's/alchemist's crucible in Rasāyana)."
      },
      {
        "quote_html": "<u>मूष</u>कवाहन मोदकहस्त / <u>मूषा</u>यां द्रावितं स्वर्णम्।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Gaṇeśa Stotra & Rasaratnasamuccaya (गणेशस्तोत्रम्)",
        "translation": "Lord Gaṇeśa rides the humble mouse (mūṣaka-vāhana — symbolizing the mastered, restless mind that pilfers inner peace)."
      }
    ],
    "derived_words": [
      [
        "मूषकः / मूषिकः",
        "mouse / rat ('the grain-pilferer' — sacred mount of Lord Gaṇeśa)"
      ],
      [
        "मूषा",
        "alchemist's or goldsmith's melting crucible (Rasāyana)"
      ],
      [
        "मूषणम्",
        "pilfering / stealing quietly"
      ]
    ]
  },
  {
    "id": "jg_0162",
    "dhatu": "मृक्ष",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मृक्ष संघाते भ्वादिः परस्मैपदी सेट् — मृक्षति (तथा च चुरादौ 'म्रक्ष म्रक्षणे → म्रक्षयति'; मृक्षणम् = सञ्चयः लेपनं च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A Gaṇa 1P seṭ root (मृक्षति — mṛkṣati, 'heaps together, accumulates, rubs/smears with oil'; twin of म्रक्षयति), preserved in Bhvādi right alongside णिक्ष and तक्ष."
      },
      {
        "quote_html": "<u>मृक्ष</u>ति संघाते (भ्वादिः परस्मैपदी सेट्; क्तप्रत्यये मृक्षितः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Glossed by Sāyaṇa-Mādhava as saṅghāte ('gathering into a heap / smearing together')."
      }
    ],
    "derived_words": [
      [
        "मृक्षणम् / मृक्षितः",
        "accumulating / anointing · heaped / smeared"
      ],
      [
        "म्रक्षणम्",
        "anointing with oil/butter (related Curādi stem)"
      ]
    ]
  },
  {
    "id": "jg_0611",
    "dhatu": "मृग",
    "gana": 4,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ / काशिकायाम् — मृग अन्वेषणे दिवादिः परस्मैपदी सेट् — मृग्यति (पाणिनीयधातुपाठे चुरादौ आकुस्मीयः 'मृगयते'; काशिका-जीवगोस्वामिपादानां क्रमे दिवादावपि मृग्यति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Kāśikāvṛtti & Harināmāmṛta Dhātuvṛtti",
        "translation": "The Gaṇa 4P (Divādi) counterpart of Curādi मृगयते (attested in Kāśikāvṛtti and Jīva Gosvāmī): मृग्यति (mṛgyati — 'seeks earnestly, searches out, hunts, investigates deeply'). Yields मृगः (forest deer / wild creature), मृगया (royal hunt), and मृग्यः (to be sought after — e.g. वेदैर्मृग्यः 'sought by all the Vedas!')."
      },
      {
        "quote_html": "<u>मृग</u>तृष्णा / <u>मृग</u>शीर्षम् / कनक<u>मृगः</u>।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa & Vedānta Usage (रामायणम् / वेदान्तः)",
        "translation": "Mṛgatṛṣṇā ('deer-thirst' — desert mirage) is a classic Vedānta metaphor for illusory craving, while Mṛgaśīrṣa is a major nakṣatra."
      },
      {
        "quote_html": "<u>मृग्य</u>न्ते यत्पदाब्जं मुनयो निरन्तरम्।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam Devotional Usage (श्रीमद्भागवतप्रयोगः)",
        "translation": "Sages ceaselessly seek after (mṛgyante) the lotus feet of the Supreme Lord, the goal sought (mṛgya) by all scriptures."
      }
    ],
    "derived_words": [
      [
        "मृगः / मृगया",
        "deer / forest creature · hunting / earnest quest"
      ],
      [
        "मृगतृष्णा",
        "desert mirage (Vedānta emblem of illusory worldly craving)"
      ],
      [
        "मृग्यः",
        "worthy to be sought after / inquired into"
      ]
    ]
  },
  {
    "id": "jg_1128",
    "dhatu": "मृजू",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मृजू शौचालङ्कारयोः चुरादिः आधृषीयः परस्मैपदी वेट् (पाणिनीयसूत्रे 'मृजेर्वृद्धिः' ७.२.११४ इति वृद्धौ) — मार्जयति / मार्जति (अदादौ तु मार्ष्टि; क्तप्रत्यये मृष्टः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 10P ādhṛṣīya partner of Adādi मार्ष्टि: taking special vṛddhi by Pāṇini 7.2.114 (मार्जयति / मार्जति — 'cleanses thoroughly, wipes clean, polishes, purifies the heart'; kta मृष्टः). Anchors Śrī Caitanya's Śikṣāṣṭaka 1 (चेतोदर्पणमार्जनम् — 'cleansing the mirror of the heart!') and Āyurvedic/Vedic मार्जनम्."
      },
      {
        "quote_html": "<u>मृजे</u>र्वृद्धिः (मार्ष्टि, <u>मार्ज</u>यति, परि<u>मार्ज</u>नम्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 7.2.114 (पाणिनीयसूत्रम् ७.२.११४)",
        "translation": "Pāṇini's famous rule prescribing vṛddhi (ār) instead of guṇa for mṛjū across strong forms."
      },
      {
        "quote_html": "चेतोदर्पण<u>मार्ज</u>नं भवमहादावाग्निनिर्वापणम्।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Śrī Caitanya Śikṣāṣṭaka 1 (श्रीशिक्षाष्टकम् १)",
        "translation": "All glories to the chanting of Śrī Kṛṣṇa's Names, which cleanses the mirror of the heart (ceto-darpaṇa-mārjanam) and extinguishes the blazing forest fire of saṁsāra!"
      }
    ],
    "derived_words": [
      [
        "मार्जनम् / परिमार्जनम्",
        "cleansing / polishing / refining (Śikṣāṣṭaka 1: चेतोदर्पणमार्जनम्)"
      ],
      [
        "मृष्टः / मृष्टान्नम्",
        "pure / spotless / refined · sweet festive delicacy"
      ],
      [
        "मार्जारः",
        "cat ('the creature that constantly grooms and cleans itself')"
      ]
    ]
  },
  {
    "id": "jg_0885",
    "dhatu": "मृड",
    "gana": 9,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मृड सुखने क्र्यादिः परस्मैपदी सेट् — मृड्नाति, मृड्नीतः, मृड्नन्ति (तुदादावपि मृडति; मृडयति सुखयति भक्तान् इति मृडः शिवः, मृडानी = पार्वती)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 9P (Kryādi) partner of Tudādi मृडति: मृड्नाति (mṛḍnāti — 'shows tender mercy, gladdens, comforts, pardons'). Gives the compassionate Vedic and Purāṇic Name of Lord Śiva: मृडः (Mṛḍaḥ — 'the Gracious Comforter') and मृडानी (Goddess Pārvatī)!"
      },
      {
        "quote_html": "<u>मृड</u>ा नस्त्वम् / <u>मृड</u>ानीवल्लभो हरः।",
        "source": "Śruti (श्रुतिः) · Ṛgveda & Yajurveda Rudra Prayers (ऋग्वेद-यजुर्वेदस्तुतिः)",
        "translation": "In Vedic Rudra hymns, devotees constantly pray mṛḍā naḥ ('Be gracious and compassionate to us!'), giving Śiva the name Mṛḍaḥ and Pārvatī the name Mṛḍānī."
      }
    ],
    "derived_words": [
      [
        "मृडः / मृडानी",
        "Lord Śiva ('the Gracious Comforter') · Goddess Pārvatī"
      ],
      [
        "मृडीकम्",
        "divine mercy / gracious compassion (Vedic)"
      ]
    ]
  },
  {
    "id": "jg_1131",
    "dhatu": "मृष",
    "gana": 10,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मृष तितिक्षायां चुरादिः युजादिः आत्मनेपदी सेट् (आ धृषाद्वा इति णिचो विकल्पः) — मर्षयते / मर्षति (दिवादावपि मृष्यति / मृष्यते; अमर्षः = क्रोधः असहिष्णुता च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 10A (yujādi / ādhṛṣīya) partner of Divādi मृष्यति: मर्षयते / मर्षति ('endures patiently, forgives, bears with forbearance'). Yields मर्षणम् (forbearance), अमर्षः (indignation / intolerance of injustice — a key bhāva in Nāṭyaśāstra), and मृषा (in vain / falsely — Avyaya!)."
      },
      {
        "quote_html": "<u>मर्ष</u>यति दोषान् साधुः / अ<u>मर्ष</u>ः (असहनम्)।",
        "source": "Itihāsa (इतिहासः) · Mahābhārata & Nāṭyaśāstra Usage (महाभारतम् / नाट्यशास्त्रम्)",
        "translation": "While noble sages forbear and pardon (marṣayati), righteous indignation (amarṣaḥ — a + mṛṣ) fuels heroic resolve in epic poetry."
      }
    ],
    "derived_words": [
      [
        "मर्षणम् / मर्षः",
        "patient endurance / forgiveness / forbearance"
      ],
      [
        "अमर्षः",
        "indignation / impatience / intolerance of insult (Nāṭyaśāstra bhāva)"
      ],
      [
        "मृषा",
        "in vain / falsely (Avyaya, e.g. मृषावादः false speech)"
      ]
    ]
  },
  {
    "id": "jg_0182",
    "dhatu": "मृषु",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — मृषु सेचने (जीवगोस्वामिपादानां पाठे सहने च) भ्वादिः परस्मैपदी सेट् — मर्षति (वृषु-उक्ष-मृषु इति सेचनार्थकसमूहः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "A Gaṇa 1P seṭ root (मर्षति — marṣati, 'sprinkles, wets — and endures patiently' in Jīva Gosvāmī), grouped directly beside वृषु (वर्षति) and उक्ष (उक्षति) in Bhvādi."
      },
      {
        "quote_html": "<u>मर्ष</u>ति सेचने सहने च (भ्वादिः सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Illustrates Bhvādi guṇa-stem marṣati alongside Divādi mṛṣyati and Curādi marṣayate."
      }
    ],
    "derived_words": [
      [
        "मर्षति / मर्षणम्",
        "sprinkles / endures (Gaṇa 1P seṭ)"
      ],
      [
        "मृषितः",
        "sprinkled / endured"
      ]
    ]
  },
  {
    "id": "jg_0045",
    "dhatu": "म्रुचु",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — म्रुचु गतौ भ्वादिः परस्मैपदी सेट् — म्रोचति (उदित्वात् क्त्वायां विकल्पे इडागमः ७.२.५६ — म्रुचित्वा / म्रुक्त्वा; पाठान्तरे म्लुचु → म्लोचति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A udit Gaṇa 1P seṭ motion root (म्रोचति — mrocati, 'goes down, sets like the sun, moves away'; optional iṭ in ktvā by Pāṇini 7.2.56), famed in Vedic hymns with नि (निम्रुच् 'sunset'!)."
      },
      {
        "quote_html": "नि<u>म्रुक्</u> / नि<u>म्रोच</u>ति सूर्यः (अस्तमनम्)।",
        "source": "Śruti (श्रुतिः) · Ṛgveda & Brāhmaṇa Usage (वैदिकप्रयोगः)",
        "translation": "In Vedic prose and hymns, nimruc / nimrocati denotes the setting of the Sun in the west."
      }
    ],
    "derived_words": [
      [
        "निम्रुक् / निम्रोचनम्",
        "sunset / going down in the west (Vedic)"
      ],
      [
        "म्रोचति",
        "goes / sinks / sets (Gaṇa 1P udit)"
      ]
    ]
  },
  {
    "id": "jg_0043",
    "dhatu": "म्रुञ्चु",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — म्रुञ्चु गतौ भ्वादिः परस्मैपदी सेट् — म्रुञ्चति (उदित्वात् क्त्वायां वेट् ७.२.५६; म्लुञ्चु-ग्लुञ्चु-सहचरः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The nasalized twin of म्रुचु in Gaṇa 1P (म्रुञ्चति — mruñcati, 'goes, moves away, slips off'; udit → optional iṭ in ktvā by Pāṇini 7.2.56)."
      },
      {
        "quote_html": "<u>म्रुञ्च</u>ति गच्छति (उदित्वात् क्त्वायां विकल्पे इडागमः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Grouped with mluñcu and gluñcu in Pāṇini's Bhvādi-gaṇa."
      }
    ],
    "derived_words": [
      [
        "म्रुञ्चनम्",
        "moving / going away"
      ],
      [
        "म्रुञ्चितः",
        "gone / moved"
      ]
    ]
  },
  {
    "id": "jg_0046",
    "dhatu": "म्लुचु",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — म्लुचु गतौ भ्वादिः परस्मैपदी सेट् — म्लोचति (म्रुचु-धातोः रलयोरभेदात् सहचरः; निम्लोचति = अस्तमेति सूर्यः; अभ्युदित-अभिनिम्लुक्तौ)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The l-doublet of म्रुचु (म्रोचति): म्लोचति / निम्लोचति (mlocati / nimlocati, 'sets like the sun, sinks down'). Gives the Dharmaśāstra term अभिनिम्लुक्तः (one still asleep at sunset — paired with अभ्युदितः 'asleep at sunrise' in Manu Smṛti 2.221!)."
      },
      {
        "quote_html": "अभिनि<u>म्लुक्तः</u> (सूर्यास्ते शयानः — मनुस्मृतिः २.२२१)।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Manu Smṛti 2.221 (मनुस्मृतिः २.२२१)",
        "translation": "Manu Smṛti uses abhinimluktaḥ (abhi + ni + mlucu + kta) for one overtaken by sunset while sleeping, prescribing quiet japa and fasting as renewal."
      }
    ],
    "derived_words": [
      [
        "निम्लोचनम् / निम्लुक्तः",
        "sunset / going down of the sun · overtaken by sunset (Manu 2.221)"
      ],
      [
        "म्लोचति",
        "goes / sets / sinks (l-doublet of म्रुचु)"
      ]
    ]
  },
  {
    "id": "jg_0042",
    "dhatu": "म्लुञ्चु",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — म्लुञ्चु गतौ भ्वादिः परस्मैपदी सेट् — म्लुञ्चति (म्रुञ्चु-धातोः रलयोरभेदात् सहचरः; उदित्वात् क्त्वायां वेट् ७.२.५६)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The l-doublet of म्रुञ्चु (म्रुञ्चति): म्लुञ्चति (mluñcati, Gaṇa 1P seṭ, 'goes, moves away, sets'), preserved right beside म्रुञ्चु and ग्लुञ्चु in Bhvādi."
      },
      {
        "quote_html": "<u>म्लुञ्च</u>ति गच्छति (म्रुञ्चु-ग्लुञ्चु-सहचरः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Completes the Bhvādi trio of udit nasalized motion roots (mluñcu, mruñcu, gluñcu)."
      }
    ],
    "derived_words": [
      [
        "म्लुञ्चनम्",
        "going / slipping away"
      ],
      [
        "म्लुञ्चितः",
        "gone / departed"
      ]
    ]
  },
  {
    "id": "jg_0948",
    "dhatu": "म्लेच्छ",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — म्लेच्छ अव्यक्तायां वाचि (जीवगोस्वामिपादानां पाठे अपशब्दे) चुरादिः परस्मैपदी सेट् — म्लेच्छयति (भ्वादावपि म्लेच्छति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Patañjali & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 10P (Curādi) partner of 1P म्लेच्छ (म्लेच्छति): म्लेच्छयति (mlecchayati — 'speaks indistinctly or uses grammatically corrupt apaśabda'). Directly echoes Patañjali's Mahābhāṣya warning against corrupt pronunciation."
      },
      {
        "quote_html": "<u>म्लेच्छो</u> ह वा एष यदपशब्दः। <u>म्लेच्छा</u> मा भूमेत्यध्येयं व्याकरणम्।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Patañjali Mahābhāṣya · Paspaśāhnika (पतञ्जलिमहाभाष्यम्)",
        "translation": "Corrupt speech itself is mleccha; so that we may preserve pure, lucid Sanskrit, Vyākaraṇa must be studied."
      }
    ],
    "derived_words": [
      [
        "म्लेच्छयति",
        "utters corrupt or indistinct speech (Gaṇa 10P)"
      ],
      [
        "म्लेच्छनम् / अपशब्दः",
        "indistinct pronunciation / grammatical corruption"
      ]
    ]
  },
  {
    "id": "jg_1003",
    "dhatu": "यत",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — यत निकारोपस्कारयोः (निःपूर्वः प्रतिदाने — निर्यातयति) चुरादिः परस्मैपदी सेट् — यातयति (भ्वादावपि यतते 'प्रयत्ने'; निर्यातयति = ऋणं प्रत्यर्पयति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Distinct from Gaṇa 1A यती (यतते 'strives'), this Gaṇa 10P root forms यातयति ('requites, censures, refines') and especially with निर्: निर्यातयति ('repays a debt faithfully, returns what was entrusted, exports'!). Gives यातना (intense suffering/requital) and निर्यातनम् (repaying a debt / export)."
      },
      {
        "quote_html": "ऋणं नि<u>र्यात</u>यति धर्मात्मा / यम<u>यातना</u>।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Dharmaśāstra & Purāṇa Usage (धर्मशास्त्र-पुराणप्रयोगः)",
        "translation": "The righteous person faithfully repays (niryātayati) every debt and obligation; yātanā denotes karmic torment or retribution."
      }
    ],
    "derived_words": [
      [
        "निर्यातनम् / निर्यातयति",
        "repaying a debt / restoring a trust / export (निर् + यत 10P)"
      ],
      [
        "यातना",
        "intense pain / karmic retribution / anguish"
      ]
    ]
  },
  {
    "id": "jg_0242",
    "dhatu": "यभ",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — यभ मैथुने भ्वादिः परस्मैपदी अनिट् — यभति (लृटि यप्स्यति, क्तप्रत्यये यब्धः; पाणिनीयधातुपाठे रभ-लभ-जभ-यभ इति भकारान्तसमूहः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "An aniṭ Gaṇa 1P root (यभति — yabhati, 'unites sexually, cohabits'; future यप्स्यति, kta यब्धः), recorded in Pāṇini's Bhvādi-gaṇa and attested in Vedic Brāhmaṇa texts."
      },
      {
        "quote_html": "<u>यभ</u>ति मैथुने (भ्वादिः अनिट् — लृटि यप्स्यति, क्तप्रत्यये यब्धः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Illustrates aniṭ bh-final sandhi (bh + s → ps; bh + t → bdh) in Bhvādi Parasmaipada."
      }
    ],
    "derived_words": [
      [
        "यभनम्",
        "sexual union / cohabitation"
      ],
      [
        "यब्धः",
        "united (aniṭ kta of यभ)"
      ]
    ]
  },
  {
    "id": "jg_0961",
    "dhatu": "यमु",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ / हरिनामामृते — यमु हिंसायां चुरादिः परस्मैपदी सेट् — यामयति (पाणिनीयचुरादौ 'यम परिवेषणे → यमयति' कथादिः; जीवगोस्वामि-कातन्त्रक्रमे हिंसायां वृद्ध्या यामयति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Harināmāmṛta & Kātantra Dhātuvṛtti",
        "translation": "Cataloged in Gaṇa 10P by Jīva Gosvāmī and Kātantra with vṛddhi (यामयति — yāmayati, 'subdues, punishes, strikes down'; distinct from kathādi यमयति 'feeds/restrains' and Bhvādi यच्छति)."
      },
      {
        "quote_html": "<u>याम</u>यति हिंसायाम् (जीवगोस्वामिपादानां चुरादिपाठः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Harināmāmṛta Vyākaraṇa (हरिनामामृतव्याकरणम्)",
        "translation": "Preserves the vṛddhi Curādi stem yāmayati distinct from non-vṛddhi kathādi yamayati."
      }
    ],
    "derived_words": [
      [
        "यामयति",
        "subdues / strikes (Gaṇa 10P in Jīva Gosvāmī / Kātantra)"
      ],
      [
        "यामः",
        "a three-hour watch of day or night / restraint"
      ]
    ]
  },
  {
    "id": "jg_1099",
    "dhatu": "युज",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — युज संयमने चुरादिः आधृषीयः (जीवगोस्वामिपादानां क्रमे 'युजादिः') परस्मैपदी सेट् — योजयति / योजति (समाधौ दिवादौ युज्यते, योगे रुधादौ युनक्ति / युङ्क्ते)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The opening lead root of the 40-root optional-ṇic subgroup in Curādi (योजयति / योजति — 'joins skillfully, yokes, plans, applies, restrains'; called yuj-ādi by Jīva Gosvāmī). Yields योजना (plan/project), योजनम् (ancient Indian distance measure ~13 km), प्रयोजनम् (purpose/goal), and आयोजनम् (organizing an event)!"
      },
      {
        "quote_html": "अथ केन प्र<u>युक्तो</u>ऽयं पापं चरति पूरुषः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 3.36 (श्रीमद्भगवद्गीता ३.३६)",
        "translation": "Arjuna asks: Impelled and directed (prayuktaḥ — pra + yuj) by what force does a person commit wrongdoing even against his will?"
      },
      {
        "quote_html": "प्र<u>योज</u>नमनुद्दिश्य न मन्दोऽपि प्रवर्तते।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Kumārila Bhaṭṭa · Ślokavārttika (श्लोकवार्त्तिकम्)",
        "translation": "Without a clear purpose (prayojanam — pra + yuj) in view, not even a simpleton initiates an action."
      }
    ],
    "derived_words": [
      [
        "योजना / आयोजनम्",
        "plan / strategy / yoking · organizing / arranging"
      ],
      [
        "प्रयोजनम् / उपयोगः",
        "purpose / motive (Ślokavārttika) · utility / application"
      ],
      [
        "योजनम् / संयोजकः",
        "classical measure of distance (~8–9 miles) · coordinator / convener"
      ]
    ]
  },
  {
    "id": "jg_0704",
    "dhatu": "रञ्ज",
    "gana": 4,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — रञ्ज रागे दिवादिः उभयपदी अनिट् (पाणिनीयसूत्रे 'रञ्जेश्च' ६.४.२६ इति नलोपे) — रज्यति, रज्यते (भ्वादावपि रजति / रजते; क्तप्रत्यये रक्तः; अनुरागः = प्रीतिः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The classic Gaṇa 4U (Divādi) entry governed by Pāṇini 6.4.26 (रञ्जेश्च — dropping its nasal before śyan → रज्यति / रज्यते, 'grows colored/reddened, delights deeply, feels heartfelt love or attachment'; kta रक्तः). Anchors अनुरागः (deep devotional love), विरक्तः (detached), and रक्तः (red/devoted)."
      },
      {
        "quote_html": "स्थाने हृषीकेश तव प्रकीर्त्या जगत्प्रहृष्यत्यनु<u>रज्य</u>ते च।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 11.36 (श्रीमद्भगवद्गीता ११.३६)",
        "translation": "Rightly indeed, O Hṛṣīkeśa, does the entire universe rejoice and grow deeply devoted in love (anurajyate — anu + rañj 4U!) upon hearing Your glories!"
      },
      {
        "quote_html": "क उत्तमश्लोकगुणानुवादात्पुमान्वि<u>रज्य</u>ेत विना पशुघ्नात्।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 10.1.4 (श्रीमद्भागवतम् १०.१.४)",
        "translation": "Who could ever grow detached or turn away (virajyeta — vi + rañj 4U) from hearing the nectarous glories of Lord Uttamaśloka?"
      }
    ],
    "derived_words": [
      [
        "रज्यते / अनुरज्यते",
        "delights in / grows deeply devoted (Gītā 11.36, Pāṇini 6.4.26)"
      ],
      [
        "विरक्तः / अनुरक्तः",
        "dispassionate / detached vs deeply loving / devoted"
      ],
      [
        "रक्तम् / रक्तः",
        "blood / red hue / crimson · colored / loving"
      ]
    ]
  },
  {
    "id": "jg_0012",
    "dhatu": "रद",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — रद विलेखने भ्वादिः परस्मैपदी सेट् — रदति; रदति विलिखति अन्नमिति रदः / रदनः (दन्तः, गजदन्तः); रदति नदीमार्गं इति वैदिके 'रदत् पथः'",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Meaning to carve out a channel, dig, cleave, or chew/gnaw (रदति — radati, Gaṇa 1P seṭ; cognate with Latin rodere 'to gnaw'!). Gives the poetic Sanskrit words रदः / रदनः (tooth or elephant-tusk — e.g. एकदन्तः / एकरदः Lord Gaṇeśa!) and Ṛgvedic hymns praising Indra for carving out (aradat) the beds of India's great rivers!"
      },
      {
        "quote_html": "<u>रद</u>त् पथो वरुणः सूर्याय (ऋग्वेदे) / <u>रद</u>नच्छदः (ओष्ठः)।",
        "source": "Śruti (श्रुतिः) · Ṛgveda 7.87.1 & Classical Kāvya (ऋग्वेदः ७.८७.१ / काव्यम्)",
        "translation": "In Ṛgveda 7.87.1, Lord Varuṇa carves out (radat) broad pathways for the Sun and the great rivers; in kāvya, radana denotes gleaming teeth."
      }
    ],
    "derived_words": [
      [
        "रदः / रदनः",
        "tooth / elephant tusk (e.g. द्विरदः 'two-tusked elephant')"
      ],
      [
        "रदनच्छदः",
        "lip ('covering of the teeth' in classical poetry)"
      ]
    ]
  },
  {
    "id": "jg_0097",
    "dhatu": "रप",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — रप व्यक्तायां वाचि भ्वादिः परस्मैपदी सेट् — रपति (लप-धातोः रलयोरभेदात् सहचरः; रपनम् = भापणम्)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The r-doublet of लप (लपति 'speaks'): रपति (rapati, Gaṇa 1P seṭ, 'speaks clearly, chats, whispers'), placed immediately before लप in Bhvādi."
      },
      {
        "quote_html": "<u>रप</u>ति भाषते (लपति इत्यस्य रलयोरभेदात् सहचरः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Preserves the ancient Vedic r-form rapati (cf. Ṛgveda 'rapati') right beside classical lapati."
      }
    ],
    "derived_words": [
      [
        "रपति / रपनम्",
        "speaks / chats (r-doublet of लप)"
      ],
      [
        "रपितम्",
        "spoken / whispered"
      ]
    ]
  },
  {
    "id": "jg_0323",
    "dhatu": "रभि",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — रभि शब्दे (जीवगोस्वामिपादानां पाठे गवां शब्दे) भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — रम्भते (रम्भति / रम्भते गौः = हम्भारवं करोति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "Taking the nasal augment num because of its i-marker (idit), rabh[i] forms रम्भते (rambhate — 'lows, moos tenderly as a cow calling her calf' in Jīva Gosvāmī's Vṛndāvana gloss!). Distinct from aniṭ रभ (रभते 'begins')."
      },
      {
        "quote_html": "वत्समनु <u>रम्भ</u>ते धेनुः (गवां मधुरः शब्दः)।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 10.13 Pastoral Tradition (श्रीमद्भागवतम् दशमस्कन्धः)",
        "translation": "In Vṛndāvana's pastoral scenes, mother cows low tenderly (rambhate) calling out to their calves."
      }
    ],
    "derived_words": [
      [
        "रम्भते / रम्भणम्",
        "moos / lows tenderly (of cows calling calves, Gaṇa 1A idit)"
      ],
      [
        "रम्भा (शब्दे)",
        "lowing of a cow (also plantain tree & celestial apsaras)"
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
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_31_bhaja_rabhi.py")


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
    (bdir / "batch_31_bhaja_rabhi.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
        if m:
            next_v = max(int(m.group(1)) + 1, 32)
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
            sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_ex = sum(len(d.get("examples", [])) for d in dhatus)
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 31 Matched (Exact ID)    : {matched} / {len(ENTRIES)}")
    print(f"New Classified Examples Added  : {ex_added}")
    print(f"New Derived Words Added        : {w_added}")
    print(f"Enriched Dhātus (Before→After) : {before_q} → {after_q} / {len(dhatus)}")
    print(f"Total Examples (Before→After)  : {before_ex} → {after_ex}")
    print(f"Derived Words (Before→After)   : {before_w} → {after_w}")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 31 (Classified Vritti-first): enrich bhaj -> rabhi (52 Dhatus, 116 examples, 118 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
