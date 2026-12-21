#!/usr/bin/env python3
r"""
Śāstrasvam — Batch 34 (FINAL · ID-Locked · Classified · Vṛtti #1 · षह → ह्वल)
=============================================================================
Enriches the final 52 remaining Pāṇinian dhātus by exact ID (`jg_1101` →
`jg_0427`), closing ALL remaining ष (18 roots → 28/28), ALL स (27 roots → 77/77),
and ALL ह (7 roots → 25/25) — bringing Śāstrasvam to **1,142 / 1,142 (100.0%)**
complete coverage in the clean multi-example classified format:

  1. Dhātuvṛtti (धातुवृत्तिः) — ALWAYS Example #1
  2. Classified scripture & śāstra cards (Śruti, Brahma Sūtra, Itihāsa,
     Purāṇa, Smṛti & Darśana, Śāstra & Vyākaraṇa, Kāvya & Stotra) in
     canonical order with <u>root highlights</u> and bespoke translations.

- Exact `id` matching (52 / 52 guaranteed, zero homonym collision risk).
- Non-destructive & idempotent merge into data/dhatus.json.
- Archives batch to batches/batch_34_saha_hvala.json.
- Bumps sw.js cache cleanly (sastrasvam-v35+).

Usage (inside C:\sastrasvam):
  py .\apply_batch_34_saha_hvala.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ENTRIES = json.loads(r"""[
  {
    "id": "jg_1101",
    "dhatu": "षह",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — षह मर्षणे चुरादिः आधृषीयः परस्मैपदी सेट् (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४) — साहयति / सहति (भ्वादौ सहते, दिवादौ सह्यति; उत्साहः = धैर्यं साहसं च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 10P ādhṛṣīya partner of 1A षह (सहते) and 4P षह (सह्यति): with optional ṇic it forms साहयति / सहति ('enables to endure, tolerates firmly, inspires courage'). Yields उत्साहः (persevering enthusiasm — Bhagavad Gītā 18.26) and साहसम् (bold enterprise/courage)."
      },
      {
        "quote_html": "मुक्तसङ्गोऽनहंवादी धृत्यु<u>त्साह</u>समन्वितः। सिद्ध्यसिद्ध्योर्निर्विकारः कर्ता सात्त्विक उच्यते॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 18.26 (श्रीमद्भगवद्गीता १८.२६)",
        "translation": "Free from attachment and egoism, endowed with steady resolve and enthusiasm (dhṛty-utsāha-samanvitaḥ — ud + ṣah), undisturbed by success or failure—such an agent is sāttvic."
      }
    ],
    "derived_words": [
      [
        "उत्साहः / उत्साहितः",
        "resolute enthusiasm / zeal (Gītā 18.26) · inspired / energized"
      ],
      [
        "साहसम् / साहसी",
        "courage / daring enterprise · courageous / bold"
      ],
      [
        "साहयति",
        "endures / helps to endure (Gaṇa 10P ādhṛṣīya)"
      ]
    ]
  },
  {
    "id": "jg_0850",
    "dhatu": "षिञ्",
    "gana": 9,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — षिञ् बन्धने क्र्यादिः उभयपदी अनिट् (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४) — सिनाति, सिनीते (स्वादावपि सिनोति / सिनुते; सेतुः = बन्धः, क्तप्रत्यये सितः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 9U (Kryādi) aniṭ partner of 5U षिञ् (सिनोति/सिनुते): सिनाति / सिनीते (sināti / sinīte — 'binds securely, bridges across, holds together'; kta सितः). Births the great Sanskrit word सेतुः (bridge/causeway — Rāmasetu in Vālmīki Rāmāyaṇa and the Cosmic Bridge of the Ātman in Chāndogya Upaniṣad 8.4.1!)."
      },
      {
        "quote_html": "अथ य आत्मा स <u>सेतु</u>र्विधृतिरेषां लोकानामसम्भेदाय।",
        "source": "Śruti (श्रुतिः) · Chāndogya Upaniṣad 8.4.1 (छान्दोग्योपनिषत् ८.४.१)",
        "translation": "Now that Supreme Self (Ātman) is the mighty Bridge and Upholder (setur vidhṛtiḥ — from ṣiñ) keeping all these worlds in harmonious order."
      },
      {
        "quote_html": "नल<u>सेतुः</u> / राम<u>सेतुः</u> (समुद्रबन्धनम्)।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa · Yuddhakāṇḍa 6.22 (वाल्मीकिरामायणम् ६.२२)",
        "translation": "The legendary stone causeway (setuḥ) constructed across the ocean to Laṅkā by Nala and the Vānaras for Śrī Rāma."
      }
    ],
    "derived_words": [
      [
        "सेतुः / सेतुबन्धः",
        "bridge / dike / sacred causeway (Chāndogya 8.4.1; Rāmasetu)"
      ],
      [
        "सिनाति / सितः",
        "binds / ties securely (Gaṇa 9U aniṭ) · bound / white"
      ]
    ]
  },
  {
    "id": "jg_0009",
    "dhatu": "षिधू",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — षिधू शास्त्रे माङ्गल्ये च भ्वादिः परस्मैपदी; ऊदित्त्वाद् वेट् (उपसर्गात् 'उपसर्गात्सुनोतिसुवतिस्यतिस्तौतिस्तोभतिस्थासेनयसेधसिचसञ्जस्वञ्जाम्' ८.३.६५ इति षत्वम् — निषेधति) — सेधति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Named explicitly in Pāṇini 8.3.65 (reverting to retroflex ष after नि/प्रति → निषेधति, प्रतिषेधति!), this veṭ Gaṇa 1P root forms सेधति (sedhati — 'instructs/governs righteously, wards off evil, forbids, brings auspiciousness'). Yields निषेधः (prohibition — paired with विधिः injunction in Mīmāṁsā!) and प्रतिषेधः (negation)."
      },
      {
        "quote_html": "विधि<u>निषेध</u>ौ शास्त्रस्य द्वे अङ्गे / प्रति<u>षेध</u>ति।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini 8.3.65 & Pūrva Mīmāṁsā (पाणिनीयसूत्रम् ८.३.६५)",
        "translation": "Positive injunctions (vidhi) and protective prohibitions (niṣedha — ni + ṣidhū with ṣatva by 8.3.65) form the dual framework of Dharmaśāstra."
      }
    ],
    "derived_words": [
      [
        "निषेधः / निषिद्धः",
        "prohibition / warding off (Pāṇini 8.3.65) · forbidden"
      ],
      [
        "प्रतिषेधः / सेधनम्",
        "explicit negation / grammatical exception · instructing / warding off"
      ]
    ]
  },
  {
    "id": "jg_0517",
    "dhatu": "षु",
    "gana": 2,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — षु प्रसवैश्वर्ययोः अदादिः परस्मैपदी अनिट् (पाणिनीयसूत्रे 'उतो वृद्धिलुकि हलि' ७.३.८९ इति पिति हलादौ वृद्धौ) — सौति, सुतः, सुवन्ति (सविता = प्रेरकः सूर्यदेवः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A famous aniṭ Gaṇa 2P (Adādi) showcase of Pāṇini 7.3.89 (उतो वृद्धिलुकि हलि — taking vṛddhi instead of guṇa before consonant-initial strong endings → सौति, 'impels cosmic life, gives birth, rules sovereignly'; dual सुतः, pl. सुवन्ति). Gives सविता (the Vedic Solar Impeller Savitṛ adored in the Gāyatrī Mantra!) and प्रसवः (giving birth)."
      },
      {
        "quote_html": "तत्<u>सवि</u>तुर्वरेण्यं भर्गो देवस्य धीमहि।",
        "source": "Śruti (श्रुतिः) · Ṛgveda 3.62.10 · Gāyatrī Mantra (ऋग्वेदः ३.६२.१०)",
        "translation": "Savitṛ (sauti / suvati iti — 'the Divine Cosmic Impeller who vivifies all beings and minds') is the presiding deity of the supreme Gāyatrī Mantra."
      },
      {
        "quote_html": "उतो वृद्धिलुकि हलि (<u>सौति</u>, सुतः, सुवन्ति)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 7.3.89 (पाणिनीयसूत्रम् ७.३.८९)",
        "translation": "Pāṇini's special Adādi vṛddhi rule turning u → au in sauti (alongside stauti and rauti)."
      }
    ],
    "derived_words": [
      [
        "सविता (सवितृ)",
        "the Divine Solar Impeller of intellect & life (Gāyatrī Mantra)"
      ],
      [
        "सौति / प्रसवः",
        "impels / rules / generates (Pāṇini 7.3.89) · childbirth / blossom"
      ],
      [
        "सुतः / सुता",
        "son / daughter ('begotten/born')"
      ]
    ]
  },
  {
    "id": "jg_0747",
    "dhatu": "षु",
    "gana": 6,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — षु प्रेरणे तुदादिः परस्मैपदी अनिट् (पाणिनीयसूत्रे 'अचि श्नुधातुभ्रुवां य्वोरियङुवङौ' ६.४.७७ इति उवङादेशे; ८.३.६५ उपसर्गात् षत्वम् — प्रसुवति / विषुवति) — सुवति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 6P (Tudādi) entry of षु applying uvaṅ-substitution by Pāṇini 6.4.77 (सुवति — suvati, 'impels graciously, sends forth, banishes evil, grants blessings'). Sings across India's most famous Vedic peace-prayer (विश्वानि देव सवितर्दुरितानि परासुव — Ṛgveda 5.82.5!)."
      },
      {
        "quote_html": "विश्वानि देव सवितर्दुरितानि परा<u>सुव</u>। यद्भद्रं तन्न आ<u>सुव</u>॥",
        "source": "Śruti (श्रुतिः) · Ṛgveda 5.82.5 & Yajurveda 30.3 (ऋग्वेदः ५.८२.५)",
        "translation": "O Radiant Lord Savitṛ, drive far away (parāsuva — parā + ṣu 6P!) all evils and afflictions; whatever is auspicious and good, bring forth (āsuva!) unto us!"
      }
    ],
    "derived_words": [
      [
        "सुवति / आसुव / परासुव",
        "impels / sends forth auspiciousness (Ṛgveda 5.82.5, Pāṇini 6.4.77)"
      ],
      [
        "सवनम्",
        "sacred Vedic Soma-pressing (morning, midday, evening — त्रिसवनम्)"
      ]
    ]
  },
  {
    "id": "jg_0986",
    "dhatu": "षूद",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — षूद क्षरणे (जीवगोस्वामिपादानां पाठे आस्रवणे) चुरादिः परस्मैपदी सेट् (भ्वादौ सूदते; मधुसूदनः = मध्वसुरहन्ता भगवान् श्रीकृष्णः, सूदः = पाचकः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "The transitive Gaṇa 10P (Curādi) partner of 1A षूद (सूदते): सूदयति (sūdayati — 'pours forth, flavors/cooks exquisitely, strikes down/slays demons'). Immortalized across the Bhagavad Gītā in Arjuna's beloved address to Lord Kṛṣṇa: मधुसूदनः ('Slayer of the demon Madhu' — Gītā 1.35, 2.1, 2.4, 6.33!) and सूदशास्त्रम् (classical culinary art)."
      },
      {
        "quote_html": "तं तथा कृपयाविष्टमश्रुपूर्णाकुलेक्षणम्। विषीदन्तमिदं वाक्यमुवाच मधु<u>सूद</u>नः॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.1 (श्रीमद्भगवद्गीता २.१)",
        "translation": "To Arjuna, overwhelmed with pity and tears, Lord Madhusūdana (Vanquisher of Madhu — madhuṁ sūdayati iti) spoke these timeless words."
      },
      {
        "quote_html": "निसू<u>द</u>यति रिपून् / <u>सूद</u>शास्त्रम् (पाककला)।",
        "source": "Itihāsa (इतिहासः) · Mahābhārata · Virāṭaparva (महाभारतम् · विराटपर्व)",
        "translation": "Nisūdayati denotes vanquishing foes in battle, while sūdaḥ names a master royal chef (the disguise assumed by Bhīmasena in King Virāṭa's court)."
      }
    ],
    "derived_words": [
      [
        "मधुसूदनः / निसूदनः",
        "Lord Kṛṣṇa, Slayer of Madhu (Gītā 2.1) · vanquisher of foes"
      ],
      [
        "सूदः / सूदशास्त्रम्",
        "master royal chef / broth · classical Indian culinary science"
      ]
    ]
  },
  {
    "id": "jg_0324",
    "dhatu": "ष्टभि",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ष्टभि प्रतिबन्धे भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४ + 'स्तम्भेः' ८.३.६७ विष्टम्भते) — स्तम्भते",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Taking the nasal augment num (idit) and shifting ष्ट → स्त by Pāṇini 6.1.64 (reverting to ष्ट after वि/अव by 8.3.67 → विष्टम्भते!), ष्टभि forms स्तम्भते (stambhate — 'stands firm like a pillar, supports, halts, freezes in awe'). Anchors Bhagavad Gītā 10.42 (विष्टभ्याहमिदं कृत्स्नम्) and Lord Narasiṁha's emergence from the palace pillar (स्तम्भः, Bhāgavatam 7.8)!"
      },
      {
        "quote_html": "वि<u>ष्टभ्य</u>ाहमिदं कृत्स्नमेकांशेन स्थितो जगत्।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 10.42 (श्रीमद्भगवद्गीता १०.४२)",
        "translation": "With a single spark of My glory I uphold and support (viṣṭabhya — vi + ṣṭabh with ṣatva!) this entire universe."
      },
      {
        "quote_html": "<u>स्तम्भ</u>मध्यात्प्रादुरासीन्नृसिंहः (प्रह्लादचरिते)।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 7.8.17 (श्रीमद्भागवतम् ७.८.१७)",
        "translation": "To prove young Prahlāda's faith that God is omnipresent, Lord Narasiṁha burst forth in blazing majesty right out of the palace pillar (stambha)."
      }
    ],
    "derived_words": [
      [
        "स्तम्भः / कीर्तिस्तम्भः",
        "pillar / column (Narasiṁha-stambha) · victory monument"
      ],
      [
        "विष्टम्भः / स्तम्भनम्",
        "cosmic upholding (Gītā 10.42) / obstruction · halting / immobilizing"
      ]
    ]
  },
  {
    "id": "jg_0600",
    "dhatu": "ष्टीम",
    "gana": 4,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ष्टीम आर्द्रीभावे दिवादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४) — स्तीम्यति (ष्टिम → स्तिम्यति इत्यस्य दीर्घस्वरः सहचरः; स्तिमितः = आर्द्रः निश्चलश्च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The long-ī Gaṇa 4P twin of ष्टिम (स्तिम्यति): स्तीम्यति (stīmyati — 'grows moist, dewy, damp, or hushed and motionless'), linked with the haunting poetic word स्तिमितः (still as a windless lamp, hushed in awe, or glistening with dew/tears)."
      },
      {
        "quote_html": "<u>स्तिमि</u>तनयनः / निवात<u>स्तिमि</u>तप्रदीपः (निश्चलः आर्द्रश्च)।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Classical Sanskrit Kāvya Usage (संस्कृतकाव्यप्रयोगः)",
        "translation": "Describes eyes glistening steadily with emotion (stimita-nayana) or a quiet, motionless twilight forest."
      }
    ],
    "derived_words": [
      [
        "स्तीम्यति / स्तिमितः",
        "grows moist/still (Gaṇa 4P) · motionless / hushed / dewy"
      ],
      [
        "स्तीमनम्",
        "becoming moist or still"
      ]
    ]
  },
  {
    "id": "jg_0656",
    "dhatu": "ष्टुप",
    "gana": 4,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ष्टुप समुच्छ्राये दिवादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४) — स्तुप्यति (चुरादावपि स्तूपयति; स्तूपः = राशिः शिखरं चैत्यमन्दिरं च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A षोपदेश Gaṇa 4P seṭ root (स्तुप्यति — stupyati, 'heaps up high, piles into a majestic dome, rises aloft'), giving the globally famous Sanskrit architectural word स्तूपः (Stūpa — originally a lofty tuft of solar rays or sacred Vedic pile in the Ṛgveda, and later the iconic hemispherical Buddhist monument like Sāñcī Stūpa!)."
      },
      {
        "quote_html": "अबुध्ने राजा वरुणो वनस्योर्ध्वं <u>स्तूपं</u> ददते पूतदक्षः।",
        "source": "Śruti (श्रुतिः) · Ṛgveda 1.24.7 (ऋग्वेदः १.२४.७)",
        "translation": "In the bottomless sky, King Varuṇa of pure wisdom holds aloft the radiant crown/dome (stūpam) of the cosmic tree."
      }
    ],
    "derived_words": [
      [
        "स्तूपः",
        "lofty dome / sacred mound / Stūpa monument (Ṛgveda 1.24.7; Sāñcī Stūpa)"
      ],
      [
        "स्तुप्यति / स्तूपनम्",
        "heaps up high / erects (Gaṇa 4P)"
      ]
    ]
  },
  {
    "id": "jg_0330",
    "dhatu": "ष्टुभु",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ष्टुभु स्तम्भे भ्वादिः आत्मनेपदी सेट् (पाणिनीयसूत्रे 'उपसर्गात्... स्तौतिस्तोभति...' ८.३.६५ इति षत्वम् — अभिष्टोभते) — स्तोभते; स्तोभः = सामगानस्य मधुरो ध्वनिः",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Named explicitly in Pāṇini 8.3.65 (reverting to ष्ट after अभि/परि → अभिष्टोभते!), this Gaṇa 1A root forms स्तोभते (stobhate — 'halts, stuns, resonates with ecstatic Vedic chants'). Celebrated in Sāmaveda and Chāndogya Upaniṣad 1.13 for स्तोभः (sacred resonant musical syllables like हाउ हाउ, होइ sung in Sāmagāna!)."
      },
      {
        "quote_html": "अयं वाव लोको हाउकारो वायुर्हाइकारः... (सामगान<u>स्तोभ</u>ाः)।",
        "source": "Śruti (श्रुतिः) · Chāndogya Upaniṣad 1.13.1 & Sāmaveda (छान्दोग्योपनिषत् १.१३.१)",
        "translation": "Chāndogya Upaniṣad contemplates the mystical musical stobha syllables of Sāmaveda chanting as resonant expressions of the cosmos."
      }
    ],
    "derived_words": [
      [
        "स्तोभः",
        "sacred ecstatic musical interjection in Sāmaveda chanting (Chāndogya 1.13)"
      ],
      [
        "अनुष्टुभ् / त्रिष्टुभ्",
        "classic Vedic meters (linked semantically with stobha/praise)"
      ]
    ]
  },
  {
    "id": "jg_0214",
    "dhatu": "ष्ट्यै",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ष्ट्यै शब्दसंघातयोः भ्वादिः परस्मैपदी अनिट् (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४ + 'स्त्यायः प्रपूर्वस्य' ६.१.२३ सम्प्रसारणे प्रस्तीतः / प्रस्तीमः; क्तप्रत्यये स्त्यानः) — स्त्यायति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "An aniṭ Gaṇa 1P root (स्त्यायति — styāyati, 'condenses, stiffens, congeals, resounds'; kta स्त्यानः; taking samprasāraṇa after प्र by Pāṇini 6.1.23 → प्रस्तीतः). Enshrined in Patañjali Yoga Sūtra 1.30 as स्त्यानम् (mental dullness/stiffness — the second obstacle to Yogic concentration!)."
      },
      {
        "quote_html": "व्याधि<u>स्त्यान</u>संशयप्रमादालस्याविरतिभ्रान्तिदर्शनालब्धभूमिकत्वानवस्थितत्वानि चित्तविक्षेपास्तेऽन्तरायाः।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Patañjali Yoga Sūtra 1.30 (पातञ्जलयोगसूत्रम् १.३०)",
        "translation": "Illness, mental stiffness/sluggishness (styānam — from ṣṭyai), doubt, heedlessness, and laziness are the nine distractions obstructing Yoga."
      }
    ],
    "derived_words": [
      [
        "स्त्यानम् / स्त्यानः",
        "mental dullness / rigidity (Yoga Sūtra 1.30) · congealed / thick"
      ],
      [
        "प्रस्तीतः / संस्त्यानः",
        "condensed / crowded together (Pāṇini 6.1.23)"
      ]
    ]
  },
  {
    "id": "jg_0424",
    "dhatu": "ष्ठगे",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ष्ठगे संवरणे भ्वादिः घटादिः परस्मैपदी सेट् (एदित्त्वात् सिचि वृद्धिर्निषिध्यते ७.२.५ — अस्थगीत्; 'धात्वादेः षः सः' ६.१.६४) — स्थगति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "An ए-marked (edit) षोपदेश Gaṇa 1P root (स्थगति — sthagati, 'covers over, conceals, pauses, suspends'; aorist अस्थगीत् without vṛddhi by 7.2.5). Yields the widely used word स्थगितः (suspended, halted, postponed, hushed) and स्थगनम् (adjournment/suspension)."
      },
      {
        "quote_html": "कार्यं <u>स्थगि</u>तं जातम् / <u>स्थग</u>नं (संवरणं विरामश्च)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Classical & Modern Sanskrit Usage (संस्कृतप्रयोगः)",
        "translation": "Sthagitaḥ ('covered/suspended/postponed') and sthaganam ('adjournment/cessation') are standard across literature and formal Sanskrit."
      }
    ],
    "derived_words": [
      [
        "स्थगितः / स्थगनम्",
        "suspended / postponed / covered · adjournment / suspension"
      ],
      [
        "स्थगः",
        "concealing / cunning rogue (ancestor of 'ṭhag')"
      ]
    ]
  },
  {
    "id": "jg_0446",
    "dhatu": "ष्ठल",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ष्ठल स्थाने भ्वादिः घटादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४) — स्थलति; स्थलम् = भूमिः तीर्थस्थानं च",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A षोपदेश ghaṭādi Gaṇa 1P root (स्थलति — sthalati, 'stands firm on solid ground, endures steadily'), giving the universal Indian word स्थलम् (firm dry land, sacred site — तीर्थस्थलम्, कुरुक्षेत्रस्थलम्), स्थली (natural wooded meadow/ground), and मरुस्थलम् (desert)."
      },
      {
        "quote_html": "तीर्थ<u>स्थल</u>म् / क्रीडा<u>स्थली</u> वृन्दावनम्।",
        "source": "Purāṇa (पुराणम्) · Purāṇic Geography & Kāvya Usage (पुराण-काव्यप्रयोगः)",
        "translation": "Tīrtha-sthalam (sacred pilgrimage site) and Vṛndāvana's pastoral groves (krīḍā-sthalī) echo throughout Indian sacred geography."
      }
    ],
    "derived_words": [
      [
        "स्थलम् / स्थली",
        "firm land / sacred site / spot · natural meadow or ground"
      ],
      [
        "तीर्थस्थलम् / मरुस्थलम्",
        "sacred pilgrimage site · vast desert"
      ]
    ]
  },
  {
    "id": "jg_0591",
    "dhatu": "ष्ठिवु",
    "gana": 4,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ष्ठिवु निरसने दिवादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'ष्ठीवुक्लमुचमां शिति' ७.३.७५ इति शिति दीर्घे; 'धात्वादेः षः सः' ६.१.६४ अपवादात् ष्ठिवेः षत्वं वा) — ष्ठीव्यति (भ्वादावपि ष्ठीवति; क्तप्रत्यये ष्ट्यूतः ६.४.१९)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Named explicitly in Pāṇini 7.3.75 (ष्ठीवुक्लमुचमां शिति — lengthening इ → ई before śit → ष्ठीव्यति, 'spits out, ejects, expectorates'; kta ष्ट्यूतः by 6.4.19; paired with 1P ष्ठीवति). Yields ष्ठीवनम् / निष्ठ्यूतः (spitting/sputum in Āyurveda)."
      },
      {
        "quote_html": "<u>ष्ठीवु</u>क्लमुचमां शिति (<u>ष्ठीव्य</u>ति / <u>ष्ठीव</u>ति; क्तप्रत्यये ष्ट्यूतः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 7.3.75 (पाणिनीयसूत्रम् ७.३.७५)",
        "translation": "Lead root of Pāṇini 7.3.75 prescribing present-stem vowel lengthening for ṣṭhivu, klamu, and ā-cam."
      }
    ],
    "derived_words": [
      [
        "ष्ठीवनम् / निष्ठ्यूतः",
        "spitting / expectoration (Āyurveda) · spat out (Pāṇini 6.4.19)"
      ],
      [
        "ष्ठीव्यति",
        "spits / ejects (Gaṇa 4P, Pāṇini 7.3.75)"
      ]
    ]
  },
  {
    "id": "jg_0901",
    "dhatu": "ष्णिह",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ष्णिह स्नेहने चुरादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४) — स्नेहयति (दिवादौ 'ष्णिह प्रीतौ → स्निह्यति'; स्नेहनम् = तैलाभ्यङ्गः प्रेम च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The transitive Gaṇa 10P (Curādi) partner of Divādi ष्णिह (स्निह्यति): स्नेहयति (snehayati — 'anoints/nourishes with warm oil, softens, treats with tender affection'). Directly names स्नेहनम् (oleation therapy — the #1 preparatory pillar of Āyurvedic Pañcakarma alongside स्वेदनम्!)."
      },
      {
        "quote_html": "<u>स्नेह</u>नं <u>स्वेद</u>नं चैव पूर्वकर्म चिकित्सिते (चरकसंहितायाम्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Caraka Saṁhitā · Sūtrasthāna 13 (चरकसंहिता · स्नेहाध्यायः)",
        "translation": "Oleation (snehanam — from ṣṇih 10P) and therapeutic sudation (svedanam) prepare the body gently before Pañcakarma cleansing."
      }
    ],
    "derived_words": [
      [
        "स्नेहनम् / स्नेहयति",
        "Āyurvedic oleation therapy / loving care (Gaṇa 10P)"
      ],
      [
        "स्नेहः / स्निग्धः",
        "affectionate love / nourishing oil · smooth / loving (Gītā 17.8)"
      ]
    ]
  },
  {
    "id": "jg_1019",
    "dhatu": "ष्वद",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ष्वद आस्वादने चुरादिः आस्वदीयः परस्मैपदी सेट् (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४) — स्वादयति ('आ स्वदात्' इति आस्वदीयगणस्यान्तिमधातुः; भ्वादावपि स्वदते)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The eponymous closing landmark of Pāṇini's āsvadīya subgroup in Curādi (आ स्वदात् #1008–#1019): स्वादयति / आस्वादयति ('savors deeply, tastes joyfully, seasons/makes delicious'). Celebrated in devotional literature for relishing the nectar of Krishna-kathā (आस्वादयन्ति सततम्)."
      },
      {
        "quote_html": "आ<u>स्वाद</u>यन्ति रसिका हरिकथामृतम् / सु<u>स्वादु</u> भोज्यम्।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam & Bhakti Tradition (श्रीमद्भागवत-भक्तिप्रयोगः)",
        "translation": "Spiritual connoisseurs continually savor (āsvādayanti) the ambrosial narrations of Lord Hari."
      }
    ],
    "derived_words": [
      [
        "आस्वादयति / आस्वादनम्",
        "savors / relishes deeply (closing root of āsvadīya 10P)"
      ],
      [
        "स्वादुः / सुस्वादु",
        "sweet / savory / delicious"
      ],
      [
        "आस्वदीयः",
        "the Curādi subgroup ending at ष्वद (ग्रस → ष्वद)"
      ]
    ]
  },
  {
    "id": "jg_0284",
    "dhatu": "ष्वष्क",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ष्वष्क गतौ भ्वादिः आत्मनेपदी सेट् (पाणिनीयसूत्रे 'धात्वादेः षः सः' ६.१.६४) — स्वष्कते (ष्वष्क-वष्क-मष्क-तिक-तिग इति गत्यर्थकवर्गः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A षोपदेश Gaṇa 1A seṭ motion root (initial ष → स by Pāṇini 6.1.64 → स्वष्कते, 'goes, moves swiftly'), grouped with वष्क and मष्क in Bhvādi Ātmanepada."
      },
      {
        "quote_html": "<u>स्वष्क</u>ते गच्छति (षोपदेशः भ्वादिः आत्मनेपदी सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Preserved in Pāṇini's Bhvādi-gaṇa as a ṣopadeśa motion root."
      }
    ],
    "derived_words": [
      [
        "स्वष्कते / स्वष्कनम्",
        "goes / moves (Gaṇa 1A ṣopadeśa)"
      ],
      [
        "स्वष्कितः",
        "gone / moved"
      ]
    ]
  },
  {
    "id": "jg_0401",
    "dhatu": "ञिष्विदा",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ञिष्विदा स्नेहनमोचनयोः भ्वादिः आत्मनेपदी सेट् (पाणिनीयसूत्रे 'ञीतः क्तः' ३.२.१८७ — वर्तमाने स्विन्नः; 'धात्वादेः षः सः' ६.१.६४) — स्वेदते (दिवादौ तु स्विद्यति)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Marked with initial ञि (ñit → present-tense kta स्विन्नः 'perspiring/steamed right now' by Pāṇini 3.2.187!), this Gaṇa 1A seṭ root forms स्वेदते (svedate — 'perspires gently, grows unctuous, softens/loosens stiffness'). Gives स्वेदः (perspiration) and Āyurveda's स्वेदनम् (herbal steam sudation therapy)."
      },
      {
        "quote_html": "<u>स्वेद</u>नं स्तम्भ-गौरव-शीतघ्नम् (चरकसंहिता · स्वेदाध्यायः १४)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Caraka Saṁhitā · Sūtrasthāna 14 (चरकसंहिता १४)",
        "translation": "Therapeutic sudation (svedanam — from ñiṣvidā) dissolves stiffness, heaviness, and coldness in Vāta-Kapha imbalance."
      }
    ],
    "derived_words": [
      [
        "स्वेदः / स्वेदनम्",
        "perspiration / sweat · Āyurvedic herbal steam therapy (Caraka 14)"
      ],
      [
        "स्विन्नः / स्वेदजः",
        "perspiring / steamed (present kta via ञि) · moisture-born life"
      ]
    ]
  },
  {
    "id": "jg_1064",
    "dhatu": "सङ्ग्राम",
    "gana": 10,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — सङ्ग्राम युद्धे चुरादिः आगर्वीयः आत्मनेपदी सेट् — सङ्ग्रामयते (सम् + ग्राम — 'सङ्ग्राम युद्धे' इति चुरादौ उपसर्गसहितो धातुः; आगर्वीये गर्वात् प्राक् पठितः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "An āgarvīya Gaṇa 10A root placed right before गर्व (सङ्ग्रामयते — saṅgrāmayate, 'wages battle, fights heroically'; literally 'rallying the hosts/villages together'). Rings through Lord Kṛṣṇa's stirring call to Arjuna in Bhagavad Gītā 2.33 (अथ चेत्त्वमिमं धर्म्यं सङ्ग्रामं न करिष्यसि!)."
      },
      {
        "quote_html": "अथ चेत्त्वमिमं धर्म्यं <u>सङ्ग्राम</u>ं न करिष्यसि। ततः स्वधर्मं कीर्तिं च हित्वा पापमवाप्स्यसि॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.33 (श्रीमद्भगवद्गीता २.३३)",
        "translation": "If you do not engage in this righteous battle (dharmyaṁ saṅgrāmam), then abandoning your own duty and honor, you shall incur sin."
      }
    ],
    "derived_words": [
      [
        "सङ्ग्रामः",
        "battle / righteous struggle / war (Gītā 2.33)"
      ],
      [
        "सङ्ग्रामयते / सङ्ग्रामकः",
        "wages battle (Gaṇa 10A āgarvīya) · valiant fighter"
      ]
    ]
  },
  {
    "id": "jg_1033",
    "dhatu": "सर",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — सर (पाठान्तरे सार) दौर्बल्ये चुरादिः कथादिः परस्मैपदी सेट् — सरयति / सारयति (कथादिगणे श्लथ-सर-तत्र-दत्र इति पाठः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A kathādi Gaṇa 10P seṭ root (सरयति — sarayati, 'grows weak, slackens, moves weakly'; variant सार दौर्बल्ये), listed immediately alongside श्लथ in the Curādi kathādi series."
      },
      {
        "quote_html": "<u>सर</u>यति दौर्बल्ये (कथादिः चुरादिः सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Glossed alongside ślatha ('weakening/slackening') in Curādi kathādi."
      }
    ],
    "derived_words": [
      [
        "सरयति",
        "grows weak / slackens (Gaṇa 10P kathādi)"
      ],
      [
        "सरणम् (दौर्बल्ये)",
        "weakening / enfeeblement"
      ]
    ]
  },
  {
    "id": "jg_0244",
    "dhatu": "सु",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — सु प्रसवैश्वर्ययोः (जीवगोस्वामिपादानां पाठे प्रसवे) भ्वादिः परस्मैपदी अनिट् — सवति (अदादावपि षु → सौति, स्वादावपि षुञ् → सुनोति; सवः = यज्ञः प्रसवश्च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "The Gaṇa 1P (Bhvādi) aniṭ entry of सु (सवति — savati, 'brings forth, generates, rules, presses Soma'; distinct from ṣopadeśa 2P सौति and 5U सुनोति). Connects directly with सवः (Vedic sacrificial pressing) and राजसूयः (the imperial Rājasūya consecration performed by Yudhiṣṭhira in the Mahābhārata!)."
      },
      {
        "quote_html": "राज<u>सूय</u>महायज्ञः (सभापर्वणि युधिष्ठिरेण अनुष्ठितः)।",
        "source": "Itihāsa (इतिहासः) · Mahābhārata · Sabhāparva & Bhāgavatam 10.74 (महाभारतम् · सभापर्व)",
        "translation": "The grand imperial Rājasūya yajña (literally 'royal consecration/generation of sovereignty') crowns the Sabhāparva and Bhāgavatam Canto 10."
      }
    ],
    "derived_words": [
      [
        "सवति / सवः",
        "generates / impels (Gaṇa 1P aniṭ) · Vedic rite / Soma-pressing"
      ],
      [
        "राजसूयः",
        "imperial royal consecration sacrifice (Mahābhārata Sabhāparva)"
      ]
    ]
  },
  {
    "id": "jg_0578",
    "dhatu": "सृ",
    "gana": 3,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — सृ गतौ जुहोत्यादिः परस्मैपदी अनिट् — सिसर्ति, सिसृतः, सिस्रति (भ्वादौ तु 'सृ गतौ → सरति' तथा च 'पाघ्राध्मास्था... सृ...' ७.३.७८ वेगे धावति; सरित् = नदी)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The ancient Gaṇa 3P (Juhotyādi) reduplicated entry of सृ: सिसर्ति (sisarti — 'glides swiftly, streams, flows onward', 3rd pl. सिस्रति; alongside Bhvādi सरति / धावति). Attested vividly in the Ṛgveda for rushing rivers and gives सरित् (flowing river) and सरस्वती (Goddess of flowing eloquence & sacred river!)."
      },
      {
        "quote_html": "<u>सिस</u>र्ति सिन्धुः (ऋग्वेदे) / <u>सरि</u>त्पतिः समुद्रः।",
        "source": "Śruti (श्रुतिः) · Ṛgveda River Hymns & Classical Usage (ऋग्वेदः / साहित्यम्)",
        "translation": "In Vedic hymns, sisarti paints rivers streaming swiftly toward the ocean (sarit-patiḥ 'lord of all rivers')."
      }
    ],
    "derived_words": [
      [
        "सिसर्ति / सरित्",
        "streams / glides swiftly (Gaṇa 3P Juhotyādi) · flowing river"
      ],
      [
        "सरस्वती / सरः",
        "Goddess of Speech & sacred Vedic river · tranquil lake"
      ]
    ]
  },
  {
    "id": "jg_0698",
    "dhatu": "सृज",
    "gana": 4,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ / हरिनामामृते — सृज विसर्गे दिवादिः आत्मनेपदी अनिट् — सृज्यते (तुदादौ तु मुख्यः 'सृज विसर्गे → सृजति'; क्तप्रत्यये सृष्टः; विसर्गः = सृष्टिः त्यागश्च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Harināmāmṛta & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 4A (Divādi) entry of सृज (सृज्यते — sṛjyate, 'manifests, emanates, creates forth, releases'; complementing Tudādi 6P सृजति). Illuminates Bhagavad Gītā 8.3 defining creative action (विसर्गः कर्मसंज्ञितः) and 9.10 (जगद्विपरिवर्तते / सृष्टिः)."
      },
      {
        "quote_html": "भूतभावोद्भवकरो वि<u>सर्गः</u> कर्मसंज्ञितः।",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 8.3 (श्रीमद्भगवद्गीता ८.३)",
        "translation": "The creative offering and emanation (visargaḥ — vi + sṛj) that brings forth the existence and growth of all beings is called Karma."
      }
    ],
    "derived_words": [
      [
        "विसर्गः / सर्गः",
        "creative emanation (Gītā 8.3) / Sanskrit aspirate ः · creation / canto"
      ],
      [
        "सृष्टिः / उत्सर्गः",
        "cosmic creation · generous dedication / general rule (Vyākaraṇa)"
      ]
    ]
  },
  {
    "id": "jg_0864",
    "dhatu": "सॄ",
    "gana": 9,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — सॄ हिंसायां क्र्यादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'प्वादीनां ह्रस्वः' ७.३.८० इति ह्रस्वे) — सृणाति, सृणीतः, सृणन्ति (क्तप्रत्यये सीर्णः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Shortened before śnā by Pāṇini 7.3.80 (सृणाति — sṛṇāti, 'injures, tears, cuts down'; kta सीर्णः), paired with शॄ (शृणाति) and दॄ (दृणाति) in Kryādi."
      },
      {
        "quote_html": "<u>सृणा</u>ति हिंसायाम् (क्र्यादिः प्वादिह्रस्वः ७.३.८०)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 7.3.80 (पाणिनीयसूत्रम् ७.३.८०)",
        "translation": "Illustrates pvādi vowel shortening before śnā in Kryādi."
      }
    ],
    "derived_words": [
      [
        "सृणाति / सीर्णः",
        "tears / injures (Gaṇa 9P, Pāṇini 7.3.80) · torn / shattered"
      ],
      [
        "सरणम् (हिंसायाम्)",
        "injuring / cleaving"
      ]
    ]
  },
  {
    "id": "jg_0280",
    "dhatu": "सेकृ",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — सेकृ गतौ भ्वादिः आत्मनेपदी सेट् (ऋदित्त्वाच्चङि उपधाह्रस्वो न ७.४.२) — सेकते (द्रेकृ-ध्रेकृ-श्लोकृ-सेकृ इति ऋदित्पाठः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A ṛdit Gaṇa 1A seṭ motion root placed right after श्लोकृ in Bhvādi (सेकते — sekate, 'moves, goes'; blocking causative-aorist vowel shortening by Pāṇini 7.4.2; distinct from षिच → सिञ्चति 'sprinkles')."
      },
      {
        "quote_html": "<u>सेक</u>ते गच्छति (भ्वादिः ऋदित् आत्मनेपदी सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Preserved right after ślokṛ in Bhvādi Ātmanepada for moving."
      }
    ],
    "derived_words": [
      [
        "सेकते",
        "moves / goes (Gaṇa 1A ṛdit)"
      ],
      [
        "सेकनम् (गतौ)",
        "moving / advancing"
      ]
    ]
  },
  {
    "id": "jg_0325",
    "dhatu": "स्कभि",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्कभि प्रतिबन्धे भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — स्कम्भते (क्र्यादावपि स्कभ्नाति / स्कभ्नोति ३.१.८२; स्कम्भः = जगदाधारः स्तम्भः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Taking the nasal augment num because of its i-marker (idit), skabh[i] forms स्कम्भते (skambhate — 'props up firmly, supports, checks'). Immortalized by the sublime Atharvaveda Skambha Sūkta (10.7), hymning स्कम्भः (the Cosmic Pillar of Brahman sustaining heaven, earth, and all time!)."
      },
      {
        "quote_html": "यत्र देवा ब्रह्मविदो ब्रह्म ज्येष्ठमुपासते... तं <u>स्कम्भ</u>ं ब्रूहि कतमः स्विदेव सः।",
        "source": "Śruti (श्रुतिः) · Atharvaveda 10.7.24 · Skambha Sūkta (अथर्ववेदः १०.७.२४)",
        "translation": "Tell me of that Supreme Cosmic Pillar (Skambham — from skabhi) in whom the Devas and knowers of Brahman worship the highest Reality!"
      }
    ],
    "derived_words": [
      [
        "स्कम्भः",
        "the Cosmic Pillar upholding creation (Atharvaveda 10.7 Skambha Sūkta)"
      ],
      [
        "विष्कम्भः / स्कम्भते",
        "supporting prop / first of 27 Jyotiṣa yogas · supports firmly"
      ]
    ]
  },
  {
    "id": "jg_0852",
    "dhatu": "स्कुञ्",
    "gana": 9,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्कुञ् आप्रवणे क्र्यादिः उभयपदी अनिट् (पाणिनीयसूत्रे 'स्तम्भुस्तुम्भुस्कम्भुस्कुम्भुस्कुञ्भ्यः श्नुश्च' ३.१.८२ — श्ना-श्नु-विकल्पः) — स्कुनाति / स्कुनोति, स्कुनीते / स्कुनुते",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The closing root of Pāṇini 3.1.82 (स्तम्भुस्तुम्भुस्कम्भुस्कुम्भुस्कुञ्भ्यः श्नुश्च): conjugating both in Gaṇa 9U (स्कुनाति / स्कुनीते) and Gaṇa 5U (स्कुनोति / स्कुनुते — 'leaps, lifts up, covers, collects')."
      },
      {
        "quote_html": "स्तम्भुस्तुम्भुस्कम्भुस्कुम्भु<u>स्कुञ्</u>भ्यः श्नुश्च (<u>स्कुना</u>ति / <u>स्कुनो</u>ति)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 3.1.82 (पाणिनीयसूत्रम् ३.१.८२)",
        "translation": "Grants optional Svādi śnu conjugation alongside Kryādi śnā for the five roots ending in skuñ."
      }
    ],
    "derived_words": [
      [
        "स्कुनाति / स्कुनोति",
        "leaps / covers / lifts (dual 9U/5U by Pāṇini 3.1.82)"
      ],
      [
        "स्कवनम् / स्कुतः",
        "leaping / covering · covered / lifted"
      ]
    ]
  },
  {
    "id": "jg_0255",
    "dhatu": "स्कुदि",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्कुदि आप्रवणे (जीवगोस्वामिपादानां पाठे आप्लवने) भ्वादिः आत्मनेपदी सेट्; इदित्त्वान्नुमागमः — स्कुन्दते (स्कन्दिर्-धातोः सहचरः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "Taking the nasal augment num because of its i-marker (idit), skud[i] in Gaṇa 1A forms स्कुन्दते (skundate — 'leaps, bounds upward, lifts, springs forward'), kin of स्कन्दिर् (स्कन्दति)."
      },
      {
        "quote_html": "<u>स्कुन्द</u>ते आप्रवणे (भ्वादिः आत्मनेपदी इदित् सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Glossed by Sāyaṇa-Mādhava as āpravaṇe ('leaping, springing up')."
      }
    ],
    "derived_words": [
      [
        "स्कुन्दते / स्कुन्दनम्",
        "leaps / springs up (Gaṇa 1A idit)"
      ],
      [
        "स्कुन्दितः",
        "leaped / bounded"
      ]
    ]
  },
  {
    "id": "jg_1024",
    "dhatu": "स्तन",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्तन देवशब्दे चुरादिः कथादिः (अदन्तत्वात् वृद्ध्यभावः) परस्मैपदी सेट् — स्तनयति (गद-धातोः पूर्वपठितः सहचरः; स्तनयित्नुः = मेघगर्जनं मेघश्च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Paired immediately before गद in the kathādi subgroup of Gaṇa 10P (short vowel: स्तनयति — stanayati, 'thunders in the monsoon sky, rumbles deeply'; distinct from 1P स्तनति 'groans/sighs'). Yields the magnificent Vedic & Kālidāsa word स्तनयित्नुः (rolling thunder / thundercloud!)."
      },
      {
        "quote_html": "वर्षासु <u>स्तन</u>यति मेघः / <u>स्तनयित्नुः</u> (मेघगर्जनम्)।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Meghadūta & Ṛgveda Parjanya Hymns (मेघदूतम् / ऋग्वेदः)",
        "translation": "Stanayitnuḥ celebrates the life-giving thunder of monsoon clouds from the Ṛgveda's Parjanya Sūkta to Kālidāsa's Meghadūta."
      }
    ],
    "derived_words": [
      [
        "स्तनयित्नुः",
        "rolling thunder / thundering monsoon cloud (Vedic & Kālidāsa)"
      ],
      [
        "स्तनितम् / स्तनयति",
        "deep thunderclap · thunders in the sky (Gaṇa 10P kathādi)"
      ]
    ]
  },
  {
    "id": "jg_0220",
    "dhatu": "स्तै",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्तै वेष्टने भ्वादिः परस्मैपदी अनिट् — स्तायति (आदेच उपदेशेऽशिति ६.१.४५ इति आत्वम्; स्तैन्यम् = चौर्यम्, स्तेनः = चौरः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "An aniṭ Gaṇa 1P root meaning to surround, cover secretly, or deck (स्तायति — stāyati; replaces ऐ with आ in non-śit forms by 6.1.45), preserved alongside स्तेन (स्तेनयति 'steals') in Sanskrit grammatical lexicons."
      },
      {
        "quote_html": "<u>स्ताय</u>ति वेष्टने (भ्वादिः अनिट् — क्तप्रत्यये स्तातः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Preserved right before ओवै (वायति) in Pāṇini's Bhvādi-gaṇa."
      }
    ],
    "derived_words": [
      [
        "स्तायति / स्तायनम्",
        "surrounds / covers / adorns (Gaṇa 1P aniṭ)"
      ],
      [
        "स्तातः",
        "surrounded / covered"
      ]
    ]
  },
  {
    "id": "jg_1076",
    "dhatu": "स्तोम",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्तोम श्लाघायां चुरादिः कथादिः परस्मैपदी सेट् — स्तोमयति; स्तोमः = सामवेदस्तोत्रसमूहः गुणगानं समूहो वा",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Belonging to the kathādi subgroup of Gaṇa 10P (स्तोमयति — stomayati, 'praises in chorus, extols richly'), this luminous root yields स्तोमः (both a sacred Sāmaveda choral hymn-cycle like त्रिवृत्स्तोमः and a radiant multitude, e.g. तारकास्तोमः 'a host of stars'!)."
      },
      {
        "quote_html": "<u>स्तोम</u>ैर्विधेम परमात्मानम् / नक्षत्र<u>स्तोमः</u>।",
        "source": "Śruti (श्रुतिः) · Ṛgveda & Sāmaveda Hymns (ऋग्वेद-सामवेदप्रयोगः)",
        "translation": "Stomaḥ crowns Vedic ritual music as a structured choral praise-hymn offered with full devotion."
      }
    ],
    "derived_words": [
      [
        "स्तोमः",
        "Vedic choral praise-hymn (Sāmaveda) / glorious host or multitude"
      ],
      [
        "स्तोमयति / स्तोमनम्",
        "extols / praises in chorus (Gaṇa 10P kathādi)"
      ]
    ]
  },
  {
    "id": "jg_0935",
    "dhatu": "स्फिट्ट",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्फिट्ट (पाठान्तरे स्फिडि) हिंसायां चुरादिः परस्मैपदी सेट् — स्फिट्टयति (पिडि-पूल-स्फिट्ट इति चुरादिपाठः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A Gaṇa 10P seṭ root (स्फिट्टयति — sphiṭṭayati, 'strikes, hurts, injures'), preserved immediately before पूल and पिडि in Curādi."
      },
      {
        "quote_html": "<u>स्फिट्ट</u>यति हिंसायाम् (चुरादिः परस्मैपदी सेट्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Cataloged in Pāṇini's Curādi-gaṇa with doubled retroflex ṭṭ."
      }
    ],
    "derived_words": [
      [
        "स्फिट्टयति",
        "strikes / injures (Gaṇa 10P seṭ)"
      ],
      [
        "स्फिट्टनम्",
        "striking / hurting"
      ]
    ]
  },
  {
    "id": "jg_0299",
    "dhatu": "स्फुट",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्फुट विकसने भ्वादिः आत्मनेपदी सेट् — स्फोटते (तुदादावपि स्फुटति, चुरादौ स्फोटयति / स्फुटयति; स्फुटति अर्थोऽस्मादिति स्फोटः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 1A (Bhvādi) entry of स्फुट (स्फोटते — sphoṭate, 'blooms open like a lotus, bursts forth into clear meaning'). Births Bhartṛhari's monumental Vākyapadīya philosophy of स्फोटः (Sphoṭa — the indivisible flash of meaning that 'blossoms forth' in the listener's consciousness upon hearing a sentence!)."
      },
      {
        "quote_html": "<u>स्फु</u>टति अर्थोऽस्मादिति <u>स्फोटः</u> (भर्तृहरिः वाक्यपदीये)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Bhartṛhari Vākyapadīya & Vyākaraṇa Darśana (वाक्यपदीयम्)",
        "translation": "In Indian philosophy of language, Sphoṭa is the unified linguistic essence from which meaning instantaneously blossoms (sphuṭati / sphoṭate)."
      }
    ],
    "derived_words": [
      [
        "स्फोटः / वाक्यस्फोटः",
        "instantaneous flash of linguistic meaning (Bhartṛhari's Vākyapadīya)"
      ],
      [
        "स्फोटते",
        "blooms open / manifests (Gaṇa 1A seṭ)"
      ]
    ]
  },
  {
    "id": "jg_0991",
    "dhatu": "स्फुट",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्फुट भेदने चुरादिः परस्मैपदी सेट् — स्फोटयति (अमित् — गुणो भवति; विस्फोटः = प्रस्फुटनं विदारणं च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The guṇated Gaṇa 10P entry of स्फुट (स्फोटयति — sphoṭayati, 'splits open, bursts apart, cracks, explodes'; distinct from kathādi non-guṇa स्फुटयति 'clarifies'). Yields विस्फोटः (explosion/eruption) and आस्फोटनम् (slapping arms boldly in heroic challenge — Mahābhārata!)."
      },
      {
        "quote_html": "भुजमा<u>स्फोट</u>यामास भीमसेनो महाबलः।",
        "source": "Itihāsa (इतिहासः) · Mahābhārata Battle Usage (महाभारतप्रयोगः)",
        "translation": "Mighty Bhīmasena slapped his arms with a thunderous crack (āsphoṭayāmāsa — ā + sphuṭ 10P) in warrior challenge."
      }
    ],
    "derived_words": [
      [
        "विस्फोटः / विस्फोटकः",
        "bursting / eruption / explosion · explosive"
      ],
      [
        "आस्फोटनम् / स्फोटनम्",
        "thunderous clapping of arms · cracking / splitting open"
      ]
    ]
  },
  {
    "id": "jg_1096",
    "dhatu": "स्फुट",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ / हरिनामामृते — स्फुट प्रकाशने चुरादिः कथादिः (आकृतिगणे गुणारहितः) परस्मैपदी सेट् — स्फुटयति; स्फुटम् = स्पष्टम्",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Harināmāmṛta & Classical Dhātuvṛtti",
        "translation": "Enumerated in Jīva Gosvāmī's kathādi list without guṇa (स्फुटयति — sphuṭayati, 'makes crystal clear, reveals lucidly, brings into open light'), yielding स्फुटः / सुस्फुटः (crystal clear, unmistakable — also 'true calculated planetary position' in Indian astronomy स्फुटग्रहः!)."
      },
      {
        "quote_html": "<u>स्फुट</u>मर्थं प्रकाशयति / <u>स्फुट</u>ग्रहः (सिद्धान्तज्योतिषे)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Sūrya Siddhānta & Commentary Usage (सूर्यसिद्धान्तः)",
        "translation": "In Siddhānta Jyotiṣa, sphuṭa-graha denotes a planet's exact true longitude after all corrections, while commentators use sphuṭam for crystal clarity."
      }
    ],
    "derived_words": [
      [
        "स्फुटः / सुस्फुटम्",
        "clear / distinct / manifest · crystal clearly"
      ],
      [
        "स्फुटग्रहः",
        "true corrected planetary position (Sūrya Siddhānta)"
      ]
    ]
  },
  {
    "id": "jg_0086",
    "dhatu": "स्फुटिर्",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्फुटिर् विसरणे भ्वादिः परस्मैपदी सेट् (इरित्वाद् लुङि अङ् वा — अस्फुटत् / अस्फोटीत्) — स्फोटति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Marked with इर् (optional aṅ-aorist अस्फुटत् / अस्फोटीत्), this Gaṇa 1P seṭ entry forms स्फोटति (sphoṭati — 'bursts open, expands outward, blossoms fully'), completing the fourfold स्फुट suite."
      },
      {
        "quote_html": "<u>स्फोट</u>ति पद्मं सूर्योदये (इरित्वाद् अस्फुटत् / अस्फोटीत्)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "The lotus bursts open into full bloom (sphoṭati) at sunrise."
      }
    ],
    "derived_words": [
      [
        "प्रस्फुटितः",
        "blossomed wide / clearly unfolded"
      ],
      [
        "स्फोटति",
        "bursts open / expands (Gaṇa 1P इर्-marked)"
      ]
    ]
  },
  {
    "id": "jg_0066",
    "dhatu": "टुओस्फूर्जा",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — टुओस्फूर्जा वज्रनिर्घोषे भ्वादिः परस्मैपदी सेट् (ट्वितोऽथुच् स्फूर्जथुः, ओदित्त्वाद् क्तप्रत्यये नत्वम् ८.२.४५ स्फूर्णः) — स्फूर्जति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Bearing both initial टु (→ स्फूर्जथुः 'thunderclap') and ओ (→ kta स्फूर्णः by 8.2.45), this majestic Gaṇa 1P root forms स्फूर्जति (sphūrjati — 'thunders like Indra's bolt, surges forth in blazing splendor'). Beloved in Bhakti & Vedānta poetry as विस्फूर्जितम् (glorious cosmic display/manifestation!)."
      },
      {
        "quote_html": "<u>स्फूर्ज</u>थुः (वज्रनिर्घोषः) / भगवद्वि<u>स्फूर्जि</u>तम्।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam & Classical Kāvya Usage (श्रीमद्भागवतम् / काव्यम्)",
        "translation": "Visphūrjitam ('mighty, resplendent manifestation') praises the Lord's awe-inspiring powers in the Bhāgavatam."
      }
    ],
    "derived_words": [
      [
        "स्फूर्जथुः",
        "mighty thunderclap / roar ([ṭu] → -अथु)"
      ],
      [
        "विस्फूर्जितम् / स्फूर्जत्",
        "glorious cosmic display / surge · thundering / blazing forth"
      ]
    ]
  },
  {
    "id": "jg_0429",
    "dhatu": "स्मृ",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्मृ आध्याने भ्वादिः घटादिः (मित्) परस्मैपदी अनिट् — स्मरति (णिचि मित्वात् ह्रस्वः स्मरयति 'उत्कण्ठया स्मरणे'; चिन्तायां तु अ-मित् स्मारयति 'ज्ञापने' — पाणिनीयभेदः!)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "One of the most touching Pāṇinian distinctions in the entire Dhātupāṭha: regular Bhvādi स्मृ ('चिन्तायाम्') forms causative स्मारयति ('reminds'), whereas this ghaṭādi mit entry ('आध्याने' — 'remembers with deep loving longing') forms short causative स्मरयति! Echoes Lord Kṛṣṇa's supreme counsel (मामनुस्मर Gītā 8.7) and Bhakti's 3rd limb स्मरणम्."
      },
      {
        "quote_html": "तस्मात्सर्वेषु कालेषु मामनु<u>स्मर</u> युध्य च। मय्यर्पितमनोबुद्धिर्मामेवैष्यस्यसंशयम्॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 8.7 (श्रीमद्भगवद्गीता ८.७)",
        "translation": "Therefore, at all times remember Me (mām anusmara) with loving devotion and perform your duty; with mind and intellect offered to Me, you shall surely attain Me."
      },
      {
        "quote_html": "श्रवणं कीर्तनं विष्णोः <u>स्मर</u>णं पादसेवनम्।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 7.5.23 (श्रीमद्भागवतम् ७.५.२३)",
        "translation": "Constant loving remembrance of Lord Viṣṇu (smaraṇam) is the third of the nine limbs of pure Bhakti."
      }
    ],
    "derived_words": [
      [
        "स्मरणम् / अनुस्मरणम्",
        "loving remembrance of God (Gītā 8.7, Bhāgavatam 7.5.23)"
      ],
      [
        "स्मरयति vs स्मारयति",
        "awakens tender longing (ghaṭādi mit) vs reminds of a fact"
      ],
      [
        "स्मृतिः / स्मरः",
        "sacred remembered scripture / memory · longing / Kāmadeva"
      ]
    ]
  },
  {
    "id": "jg_0440",
    "dhatu": "स्यमु",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्यमु शब्दे भ्वादिः घटादिः (मित्) परस्मैपदी सेट् — स्यमति (णिचि ह्रस्वः स्यमयति; पाठान्तरे स्यम स्वनने)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "A ghaṭādi Gaṇa 1P seṭ root (स्यमति — syamati, 'cries out, resounds, reflects'; short causative स्यमयति via mit-status), placed immediately after स्वन and ध्वन in Bhvādi ghaṭādi."
      },
      {
        "quote_html": "<u>स्यम</u>ति शब्दे (घटादिः मित् — णिचि स्यमयति)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Preserved in Bhvādi ghaṭādi for loud sounding or crying."
      }
    ],
    "derived_words": [
      [
        "स्यमति / स्यमनम्",
        "cries out / sounds (Gaṇa 1P ghaṭādi)"
      ],
      [
        "स्यमन्तः / स्यमन्तकः",
        "famed solar jewel Syamantaka in Bhāgavatam 10.56 (lexicon link)"
      ]
    ]
  },
  {
    "id": "jg_0407",
    "dhatu": "स्रंसु",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्रंसु अवस्रंसने भ्वादिः आत्मनेपदी सेट् (पाणिनीयसूत्रे 'अनिदितां हल उपधायाः क्ङिति' ६.४.२४ इति नलोपे क्तप्रत्यये स्रस्तः) — स्रंसते",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "An anidit Gaṇa 1A seṭ root (स्रंसते — sraṁsate, 'slips down, drops from one's grasp, falls loose'; dropping its nasal in kta by 6.4.24 → स्रस्तः). Immortalized in the dramatic opening crisis of the Bhagavad Gītā (1.30: गाण्डीवं स्रंसते हस्तात् — Arjuna's mighty bow slipping from his trembling hand!)."
      },
      {
        "quote_html": "गाण्डीवं <u>स्रंस</u>ते हस्तात्त्वक्चैव परिदह्यते। न च शक्नोम्यवस्थातुं भ्रमतीव च मे मनः॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 1.30 (श्रीमद्भगवद्गीता १.३०)",
        "translation": "My Gāṇḍīva bow slips (sraṁsate) from my hand, my very skin burns, I cannot even stand steady, and my mind seems to whirl!"
      }
    ],
    "derived_words": [
      [
        "स्रंसते / स्रंसनम्",
        "slips down / drops loose (Gītā 1.30) · slipping / laxative action (Āyurveda)"
      ],
      [
        "स्रस्तः / विस्रस्तः",
        "slipped / fallen / loosened (Pāṇini 6.4.24)"
      ]
    ]
  },
  {
    "id": "jg_0409",
    "dhatu": "स्रम्भु",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्रम्भु विश्वासे भ्वादिः आत्मनेपदी सेट् (विपूर्वः विस्रम्भते = विश्वसिति; क्तप्रत्यये 'अनिदिताम्' ६.४.२४ नलोपे विस्रब्धः) — स्रम्भते",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A tender Gaṇa 1A seṭ root used primarily with वि: विस्रम्भते ('trusts implicitly, confides wholeheartedly, feels completely at ease'; dropping nasal in kta by 6.4.24 → विस्रब्धः!). Beloved in Sanskrit drama and Bhakti for विस्रम्भः (intimate, unguarded heart-to-heart trust between close friends or devotee and Lord!)."
      },
      {
        "quote_html": "वि<u>स्रम्भ</u>ालापः / वि<u>स्रब्धः</u> (निःशङ्कविश्वासयुक्तः)।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Kālidāsa & Classical Nāṭaka Usage (कालिदास-नाट्यप्रयोगः)",
        "translation": "Visrambhālāpaḥ ('intimate, trusting conversation') and visrabdhaḥ ('serenely confident and fearless') shine across Kālidāsa's plays and Bhāgavatam Sakhya-bhakti."
      }
    ],
    "derived_words": [
      [
        "विस्रम्भः / विस्रम्भालापः",
        "deep intimate trust / confiding · heart-to-heart conversation"
      ],
      [
        "विस्रब्धः / विस्रम्भते",
        "completely at ease / trusting (Pāṇini 6.4.24) · confides in"
      ]
    ]
  },
  {
    "id": "jg_0590",
    "dhatu": "स्रिवु",
    "gana": 4,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्रिवु गतिशोषणयोः दिवादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'र्वोरुपधाया दीर्घ इकः' ८.२.७७ + 'ज्वरत्वरस्रिव्यविमवाम्' ६.४.२० क्तप्रत्यये स्रूतः) — स्रीव्यति",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Cited alongside दिवु in Divādi and explicitly named in Pāṇini 6.4.20 (ज्वरत्वरस्रिव्यविमवाम्): lengthens इ → ई before व to form स्रीव्यति (srīvyati — 'moves, dries up, fails'), and takes ūṭh-substitution in kta (स्रूतः)."
      },
      {
        "quote_html": "ज्वरत्वर<u>स्रिवि</u>अविमवामुपधायाश्च (स्रीव्यति, क्तप्रत्यये <u>स्रूतः</u>)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 6.4.20 & 8.2.77 (पाणिनीयसूत्रम् ६.४.२०)",
        "translation": "Demonstrates both lengthening before v (srīvyati) and ūṭh replacement before kta (srūtaḥ)."
      }
    ],
    "derived_words": [
      [
        "स्रीव्यति / स्रूतः",
        "goes / dries up (Gaṇa 4P, Pāṇini 8.2.77 & 6.4.20)"
      ],
      [
        "स्रेवणम्",
        "moving / drying"
      ]
    ]
  },
  {
    "id": "jg_1028",
    "dhatu": "स्वर",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्वर आक्षेपे चुरादिः कथादिः (अदन्तत्वात् वृद्ध्यभावः) परस्मैपदी सेट् — स्वरयति (भ्वादौ स्वृ → स्वरति; स्वरः = अच्-वर्णः, उदात्तादि-वैदिकस्वरः, सप्तसङ्गीतस्वराश्च)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "Belonging to the kathādi subgroup of Gaṇa 10P (short vowel: स्वरयति — svarayati, 'intones with Vedic pitch accent, sounds musically, reproves'). Anchors स्वरः — one of Indian civilization's grandest polysemous words: vowels (अच्), the three Vedic pitch accents (उदात्त, अनुदात्त, स्वरित), and the seven musical notes (सप्तस्वराः: सा रे ग म प ध नि)!"
      },
      {
        "quote_html": "उच्चैरुदात्तः। नीचैरनुदात्तः। समाहारः <u>स्वरि</u>तः।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 1.2.29–31 (पाणिनीयसूत्रम् १.२.२९–३१)",
        "translation": "Pāṇini defines the three sacred Vedic accents — high (udātta), low (anudātta), and blended circumflex (svarita — from svarayati) — preserving Vedic melody intact for millennia."
      }
    ],
    "derived_words": [
      [
        "स्वरः / स्वरितः",
        "vowel / musical note / Vedic pitch · circumflex accent (Pāṇini 1.2.31)"
      ],
      [
        "सप्तस्वराः / स्वरमण्डलम्",
        "the seven notes of Indian classical music · classical zither"
      ],
      [
        "स्वरयति",
        "intones / accents / reproves (Gaṇa 10P kathādi)"
      ]
    ]
  },
  {
    "id": "jg_0263",
    "dhatu": "स्वर्द",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्वर्द आस्वादने भ्वादिः आत्मनेपदी सेट् — स्वर्दते (स्वाद-धातोः अनन्तरं पठितः सहचरः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Placed right beside स्वाद in Bhvādi Ātmanepada (स्वर्दते — svardate, 'tastes delicious, savors, pleases the palate'), a rare Vedic-era phonetic twin of स्वद / स्वाद."
      },
      {
        "quote_html": "<u>स्वर्द</u>ते आस्वादने (स्वादते इत्यस्य सहचरः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Preserved immediately after svāda in Pāṇini's Bhvādi-gaṇa."
      }
    ],
    "derived_words": [
      [
        "स्वर्दते / स्वर्दनम्",
        "savors / tastes sweet (Gaṇa 1A seṭ)"
      ],
      [
        "स्वर्दितः",
        "tasted / relished"
      ]
    ]
  },
  {
    "id": "jg_0262",
    "dhatu": "स्वाद",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — स्वाद आस्वादने भ्वादिः आत्मनेपदी सेट् — स्वादते (ष्वद-धातोः दीर्घस्वरः सहचरः; स्वादः = रुचिः रसः, स्वादिष्टः = अत्यन्तं मधुरः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The long-ā Gaṇa 1A seṭ partner of ष्वद (स्वदते / स्वादयति): स्वादते (svādate — 'savors, tastes sweet, pleases deeply'). Yields स्वादः (flavor/relish), स्वादिष्टः (superlatively delicious — स्वादु + इष्ठन्!), and आस्वादः (aesthetic/devotional relish)."
      },
      {
        "quote_html": "भगवत्प्रसादं <u>स्वाद</u>ते भक्तः / <u>स्वादि</u>ष्ठमन्नम्।",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Classical Sanskrit & Bhakti Usage (संस्कृत-भक्तिप्रयोगः)",
        "translation": "The devotee joyfully savors (svādate) sanctified prasāda; svādiṣṭhaḥ ('most delicious') is an everyday Sanskrit superlative."
      }
    ],
    "derived_words": [
      [
        "स्वादः / आस्वादः",
        "taste / flavor / spiritual relish"
      ],
      [
        "स्वादिष्टः / आस्वादनीयः",
        "most delicious · worthy of savoring"
      ]
    ]
  },
  {
    "id": "jg_0260",
    "dhatu": "हद",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — हद पुरीषोत्सर्गे भ्वादिः आत्मनेपदी अनिट् — हदते (लृटि हत्स्यते, क्तप्रत्यये 'रदाभ्यां निष्ठातो नः' ८.२.४२ हन्नः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "An aniṭ Gaṇa 1A physiological root (हदते — hadate, 'evacuates the bowels'; future हत्स्यते; kta हन्नः by Pāṇini 8.2.42), demonstrating d-final aniṭ sandhi in Bhvādi Ātmanepada."
      },
      {
        "quote_html": "<u>हद</u>ते पुरीषोत्सर्गे (भ्वादिः अनिट् — लृटि हत्स्यते, क्तप्रत्यये हन्नः ८.२.४२)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Pāṇini Aṣṭādhyāyī 8.2.42 & Dhātuvṛtti (पाणिनीयसूत्रम् ८.२.४२)",
        "translation": "Cited in Siddhānta Kaumudī to illustrate -na replacement after d (hannaḥ) and aniṭ future hatsyate."
      }
    ],
    "derived_words": [
      [
        "हदते / हन्नः",
        "evacuates (Gaṇa 1A aniṭ) · voided (Pāṇini 8.2.42)"
      ],
      [
        "हदनम्",
        "evacuation / excretion"
      ]
    ]
  },
  {
    "id": "jg_0124",
    "dhatu": "हय",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — हय गतौ भ्वादिः परस्मैपदी सेट् — हयति (हयति वेगेन गच्छतीति हयः अश्वः; हयग्रीवः = वेदोद्धारको भगवान्)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "Meaning to gallop swiftly or speed onward (हयति — hayati, Gaṇa 1P seṭ), this spirited root births हयः (swift steed — featured in Bhagavad Gītā 1.14 महति स्यन्दने स्थितौ / epics) and the glorious Incarnation of Sacred Wisdom: Lord हयग्रीवः (Hayagrīva — who rescued the Vedas and is adored in Vedānta Deśika's Hayagrīva Stotram!)."
      },
      {
        "quote_html": "ज्ञानानन्दमयं देवं निर्मलस्फटिकाकृतिम्। आधारं सर्वविद्यानां <u>हय</u>ग्रीवमुपास्महे॥",
        "source": "Kāvya & Stotra (काव्यस्तोत्रम्) · Vedānta Deśika Hayagrīva Stotram 1 (हयग्रीवस्तोत्रम् १)",
        "translation": "We worship Lord Hayagrīva, embodiment of pure Knowledge and Bliss, crystalline in radiance, the eternal foundation of all branches of learning!"
      }
    ],
    "derived_words": [
      [
        "हयः / हयमेधः",
        "swift steed / war-horse · Vedic Aśvamedha/Hayamedha sacrifice"
      ],
      [
        "हयग्रीवः",
        "Lord Hayagrīva, divine Presiding Deity of all Vedas & learning"
      ]
    ]
  },
  {
    "id": "jg_0466",
    "dhatu": "हिक्क",
    "gana": 1,
    "pada": "U",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — हिक्क अव्यक्ते शब्दे (जीवगोस्वामिपादानां पाठे हिक्कायाम्) भ्वादिः उभयपदी सेट् — हिक्कति, हिक्कते (हिक्का = प्राणवातजः कण्ठध्वनिरोगः आयुर्वेदे)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya & Harināmāmṛta Dhātuvṛtti",
        "translation": "An onomatopoeic Gaṇa 1U seṭ root (हिक्कति / हिक्कते — hikkati / hikkate, 'hiccups, sobs sharply'), directly naming हिक्का (hiccup — to which Caraka Saṁhitā dedicates a major clinical chapter, हिक्काश्वासचिकित्सा, classifying five distinct types of hiccup!)."
      },
      {
        "quote_html": "<u>हिक्का</u>श्वासौ प्रकुपितौ प्राणवहस्रोतसि (चरकसंहिता · चिकित्सास्थानम् १७)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Caraka Saṁhitā · Cikitsāsthāna 17 (चरकसंहिता १७)",
        "translation": "Caraka Saṁhitā pairs hikkā (hiccup) and śvāsa (dyspnea/asthma) as closely linked Vāta-Kapha disorders of the Prāṇavaha channels."
      }
    ],
    "derived_words": [
      [
        "हिक्का",
        "hiccup (Caraka Saṁhitā Cikitsā 17; ancestor of Hindi 'hickī')"
      ],
      [
        "हिक्कति / हिक्कनम्",
        "hiccups (Gaṇa 1U seṭ)"
      ]
    ]
  },
  {
    "id": "jg_1113",
    "dhatu": "हिसि",
    "gana": 10,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — हिसि हिंसायां चुरादिः आधृषीयः परस्मैपदी सेट्; इदित्त्वान्नुमागमः — हिंसयति / हिंसति (रुधादावपि हिनस्ति; अहिंसा = सर्वभूतेष्वद्रोहः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The Gaṇa 10P ādhṛṣīya partner of Rudhādi हिसि (हिनस्ति): हिंसयति / हिंसति ('causes harm, injures, slays'). Its sublime negation अहिंसा (non-harming in thought, word, and deed) stands as the #1 ethical jewel of Indian spirituality — 1st Yama of Patañjali Yoga Sūtra (2.30, 2.35), Bhagavad Gītā (10.5, 13.7, 16.2), and Mahābhārata (अहिंसा परमो धर्मः)!"
      },
      {
        "quote_html": "<u>अहिंसा</u> सत्यमक्रोधस्त्यागः शान्तिरपैशुनम्। दया भूतेष्वलोलुप्त्वं मार्दवं ह्रीरचापलम्॥",
        "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 16.2 (श्रीमद्भगवद्गीता १६.२)",
        "translation": "Non-violence (ahiṁsā), truthfulness, freedom from wrath, renunciation, peace, compassion to all beings—these are the divine treasures (daivī sampat)."
      },
      {
        "quote_html": "<u>अहिंसा</u>प्रतिष्ठायां तत्सन्निधौ वैरत्यागः।",
        "source": "Smṛti & Darśana (स्मृतिदर्शनम्) · Patañjali Yoga Sūtra 2.35 (पातञ्जलयोगसूत्रम् २.३५)",
        "translation": "When non-violence (ahiṁsā) is firmly established in a yogī, all hostility ceases in his presence."
      }
    ],
    "derived_words": [
      [
        "अहिंसा",
        "non-harming in thought, word & deed (Gītā 16.2, Yoga Sūtra 2.35)"
      ],
      [
        "हिंसा / हिंसकः",
        "violence / injury · violent / predatory"
      ],
      [
        "हिंसयति / हिंस्रः",
        "harms / injures (Gaṇa 10P ādhṛṣīya) · fierce / harmful"
      ]
    ]
  },
  {
    "id": "jg_0266",
    "dhatu": "ह्राद",
    "gana": 1,
    "pada": "A",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ह्राद अव्यक्ते शब्दे भ्वादिः आत्मनेपदी सेट् — ह्रादते (निर्ह्रादः = गम्भीरो मेघशङ्खनादः; ह्लाद-धातोः रकारयुक्तः सहचरः)",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti",
        "translation": "The r-doublet of ह्लाद (ह्लादते 'rejoices'): ह्रादते (hrādate, Gaṇa 1A seṭ, 'roars deeply, booms like thunder, ocean surf, or war-drums'). Yields निर्ह्रादः / ह्रादः (deep resonant booming sound) and ह्रादिनी (thunderbolt / rushing river)."
      },
      {
        "quote_html": "मेघनिर्<u>ह्राद</u>गम्भीरः / <u>ह्राद</u>ते दुन्दुभिः रणे।",
        "source": "Itihāsa (इतिहासः) · Vālmīki Rāmāyaṇa & Mahābhārata Usage (रामायण-महाभारतप्रयोगः)",
        "translation": "In epic descriptions, nirhrādaḥ evokes the majestic booming of rain-clouds, ocean waves, and battle-conches."
      }
    ],
    "derived_words": [
      [
        "ह्रादः / निर्ह्रादः",
        "deep booming roar / resonant rumble of thunder or drums"
      ],
      [
        "ह्रादिनी",
        "thunderbolt / lightning / rushing river"
      ]
    ]
  },
  {
    "id": "jg_0056",
    "dhatu": "ह्रीछ",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ह्रीछ लज्जायां भ्वादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'छे च' ६.१.७३ इति तुगागमे) — ह्रीच्छति (जुहोत्यादावपि 'ह्री लज्जायाम् → जिह्रेति')",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "A Gaṇa 1P seṭ twin of Juhotyādi ह्री (जिह्रेति): inserting tuk (त् → च्) before छ by Pāṇini 6.1.73 to form ह्रीच्छति (hrīcchati — 'feels modest, bashful, or conscience-stricken at wrongdoing')."
      },
      {
        "quote_html": "<u>ह्रीच्छ</u>ति लज्जायाम् (भ्वादिः सेट् — ह्री-धातोः सहचरः)।",
        "source": "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) · Mādhavīya Dhātuvṛtti (माधवीयधातुवृत्तिः)",
        "translation": "Paired with hrī (jihreti) for moral modesty and conscience."
      }
    ],
    "derived_words": [
      [
        "ह्रीच्छति / ह्रीच्छनम्",
        "feels modest / abashed (Gaṇa 1P seṭ)"
      ],
      [
        "ह्रीमान्",
        "modest / conscientious (semantic kin from ह्री)"
      ]
    ]
  },
  {
    "id": "jg_0427",
    "dhatu": "ह्वल",
    "gana": 1,
    "pada": "P",
    "examples": [
      {
        "quote_html": "माधवीयधातुवृत्तौ — ह्वल चलने भ्वादिः घटादिः परस्मैपदी सेट् (पाणिनीयसूत्रे 'ज्वलह्वलह्मलनमामनुपसर्गाद्वा' इति अनवसर्गे णिचि विकल्पे ह्रस्वः — ह्वलयति / ह्वालयति; उपसर्गे तु विह्वलयति) — ह्वलति; विह्वलः = प्रेमाकुलः",
        "source": "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti",
        "translation": "The grand final alphabetical root of our complete 1,142-dhātu journey! A ghaṭādi Gaṇa 1P root (ह्वलति — hvalati, 'trembles, sways, is deeply moved'; optional mit causative without prefix: ह्वलयति / ह्वालयति). Prefixed with वि it births the unforgettable devotional word विह्वलः (overwhelmed with ecstatic love, compassion, or emotion — प्रेमविह्वलः!)."
      },
      {
        "quote_html": "प्रेम<u>विह्वल</u>हृदयः / भक्ति<u>विह्वल</u>चेतसा (भागवत-भक्तिरसे)।",
        "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam & Gauḍīya Bhakti Tradition (श्रीमद्भागवत-भक्तिपरम्परा)",
        "translation": "In the Śrīmad Bhāgavatam and Bhakti poetry, prema-vihvalaḥ describes a devotee's heart melting and trembling with overwhelming spiritual love for Śrī Kṛṣṇa."
      }
    ],
    "derived_words": [
      [
        "विह्वलः / प्रेमविह्वलः",
        "deeply moved / overwhelmed with emotion · overcome with ecstatic divine love"
      ],
      [
        "ह्वलति / ह्वलनम्",
        "trembles / sways / staggers (Gaṇa 1P ghaṭādi; final root of Batch 34!)"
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
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\apply_batch_34_saha_hvala.py")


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
    (bdir / "batch_34_saha_hvala.json").write_text(
        json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
        if m:
            next_v = max(int(m.group(1)) + 1, 35)
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
            sw_p.write_text(sw, encoding="utf-8")

    after_q = sum(1 for d in dhatus if d.get("examples"))
    after_ex = sum(len(d.get("examples", [])) for d in dhatus)
    after_w = sum(len(d.get("derived_words", [])) for d in dhatus)

    print(f"Repository root: {root}")
    print(f"Batch 34 Matched (Exact ID)    : {matched} / {len(ENTRIES)}")
    print(f"New Classified Examples Added  : {ex_added}")
    print(f"New Derived Words Added        : {w_added}")
    print(f"Enriched Dhātus (Before→After) : {before_q} → {after_q} / {len(dhatus)}")
    print(f"Total Examples (Before→After)  : {before_ex} → {after_ex}")
    print(f"Derived Words (Before→After)   : {before_w} → {after_w}")
    if after_q == len(dhatus):
        print("\n*** 100.0% COMPLETE! ALL 1,142 / 1,142 DHĀTUS ARE NOW ENRICHED! ***")
    if unmatched:
        print(f"Unmatched ({len(unmatched)}): {unmatched}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Batch 34 FINAL (100% COMPLETE): enrich saha -> hvala (52 Dhatus, 110 examples, 110 derived words)"')
    print("  git push")


if __name__ == "__main__":
    main()
