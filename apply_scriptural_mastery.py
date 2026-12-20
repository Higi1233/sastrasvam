#!/usr/bin/env python3
"""
Śāstrasvam — Scriptural & Epic Mastery Batch Installer (Single-Run Script)
==========================================================================
Adds 243 high-frequency Sanskrit dhātus with bilingual Prasthānatrayī,
Itihāsa, Purāṇa, and Śāstra citations plus derived words into:
  batches/batch_09_scriptural_mastery.json

Then automatically runs scripts/build_dhatus.py to merge them into the
1,138-dhātu Pāṇinian core (data/dhatus.json), bringing your enriched core
to 300+ dhātus in one step.

Usage (inside C:\sastrasvam):
  py .\apply_scriptural_mastery.py
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

CAT_MAP = {
    "S": "Śruti (श्रुतिः)",
    "B": "Brahma Sūtra (ब्रह्मसूत्रम्)",
    "I": "Itihāsa (इतिहासः)",
    "P": "Purāṇa (पुराणम्)",
    "V": "Śāstra / Vyākaraṇa (शास्त्रव्याकरणम्)",
}

# Compact schema:
# [jg_num, dhatu, gana, pada, [[quote_html, cat_code, src_en, src_sa, translation], ...], [[word, meaning], ...]]
RAW_DATA = json.loads(r"""[
  [
    738,
    "मुचॢ",
    6,
    "U",
    [
      [
        "यदा सर्वे प्र<u>मुच्य</u>न्ते कामा येऽस्य हृदि श्रिताः। अथ मर्त्योऽमृतो भवति॥",
        "S",
        "Kaṭha Upaniṣad 2.3.14",
        "कठोपनिषत् २.३.१४",
        "When all desires dwelling in the heart are completely released (pramucyante), then the mortal attains immortality."
      ],
      [
        "अन्तकाले च मामेव स्मरन्<u>मु</u>क्त्वा कलेवरम्।",
        "I",
        "Śrīmad Bhagavad Gītā 8.5",
        "श्रीमद्भगवद्गीता ८.५",
        "Leaving/releasing (muktvā — muc + ktvā) the body at the hour of death while remembering Me alone, one attains My transcendental state."
      ],
      [
        "अहं त्वा सर्वपापेभ्यो <u>मोक्ष</u>यिष्यामि मा शुचः।",
        "I",
        "Śrīmad Bhagavad Gītā 18.66",
        "श्रीमद्भगवद्गीता १८.६६",
        "I shall liberate (mokṣayiṣyāmi) you from all sinful reactions; do not grieve."
      ]
    ],
    [
      [
        "मोक्षः",
        "liberation / final release from saṁsāra"
      ],
      [
        "मुक्तिः",
        "spiritual freedom / release"
      ],
      [
        "मुक्तः",
        "liberated soul"
      ],
      [
        "विमोचनम्",
        "setting free / deliverance"
      ]
    ]
  ],
  [
    395,
    "डुलभष्",
    1,
    "A",
    [
      [
        "नायमात्मा प्रवचनेन <u>लभ्य</u>ो न मेधया न बहुना श्रुतेन।",
        "S",
        "Kaṭha Upaniṣad 1.2.23",
        "कठोपनिषत् १.२.२३",
        "This Supreme Self is not to be attained (labhyaḥ) by discourses, nor by intellect, nor by much hearing alone."
      ],
      [
        "श्रद्धावाँल्<u>लभ</u>ते ज्ञानं तत्परः संयतेन्द्रियः।",
        "I",
        "Śrīmad Bhagavad Gītā 4.39",
        "श्रीमद्भगवद्गीता ४.३९",
        "The person full of faith, devoted, and with senses subdued attains (labhate) spiritual knowledge."
      ],
      [
        "यं <u>लब्ध्वा</u> चापरं <u>लाभ</u>ं मन्यते नाधिकं ततः।",
        "I",
        "Śrīmad Bhagavad Gītā 6.22",
        "श्रीमद्भगवद्गीता ६.२२",
        "Having attained (labdhvā) which, one considers no other gain (lābham) greater than it."
      ]
    ],
    [
      [
        "लाभः",
        "gain / attainment / acquisition"
      ],
      [
        "लब्धिः",
        "obtaining / realization"
      ],
      [
        "दुर्लभः / सुलभः",
        "rare, hard to attain / easily attained"
      ],
      [
        "उपलब्धिः",
        "perception / direct realization"
      ]
    ]
  ],
  [
    410,
    "वृतु",
    1,
    "A",
    [
      [
        "यतो वा इमानि भूतानि जायन्ते... यत्प्रयन्त्यभिसंविशन्ति। (प्र<u>वर्त</u>ते)",
        "S",
        "Taittirīya Upaniṣad 3.1.1",
        "तैत्तिरीयोपनिषत् ३.१.१",
        "Brahman is the source from which cosmic existence proceeds (pravartate) and returns (nivartate)."
      ],
      [
        "अहं सर्वस्य प्रभवो मत्तः सर्वं प्र<u>वर्त</u>ते।",
        "I",
        "Śrīmad Bhagavad Gītā 10.8",
        "श्रीमद्भगवद्गीता १०.८",
        "I am the origin of all; everything proceeds/operates (pravartate) from Me."
      ],
      [
        "अनावृत्तिः शब्दादना<u>वृत्ति</u>ः शब्दात्।",
        "B",
        "4.4.22",
        "४.४.२२",
        "There is no return (anāvṛttiḥ — na + ā + vṛt) to worldly rebirth for the liberated soul, as declared by Śruti."
      ]
    ],
    [
      [
        "वृत्तिः",
        "mental modification / livelihood / commentary"
      ],
      [
        "प्रवृत्तिः / निवृत्तिः",
        "active engagement / spiritual withdrawal"
      ],
      [
        "वर्तमानः",
        "present / currently existing"
      ],
      [
        "आवृत्तिः",
        "repetition / return / cycle"
      ]
    ]
  ],
  [
    411,
    "वृधु",
    1,
    "A",
    [
      [
        "आयुःसत्त्वबलारोग्यसुखप्रीतिवि<u>वर्ध</u>नाः।",
        "I",
        "Śrīmad Bhagavad Gītā 17.8",
        "श्रीमद्भगवद्गीता १७.८",
        "Sāttvika foods increase/promote (vivardhanāḥ) longevity, purity, strength, health, happiness, and cheerfulness."
      ],
      [
        "<u>वर्ध</u>नो <u>वर्ध</u>मानश्च विविक्तः श्रुतिसागरः।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Lord Viṣṇu is praised as Vardhanaḥ (the Nourisher who causes all to grow) and Vardhamānaḥ (the Ever-Expanding One)."
      ],
      [
        "एवं प्र<u>वर्धित</u>ं चक्रं नानुवर्तयतीह यः।",
        "I",
        "Śrīmad Bhagavad Gītā 3.16",
        "श्रीमद्भगवद्गीता ३.१६",
        "He who does not follow the cosmic cycle thus set in motion (pravartitam) lives in vain."
      ]
    ],
    [
      [
        "वृद्धिः",
        "growth / increase / vowel-grade vṛddhi"
      ],
      [
        "वृद्धः",
        "elder / mature / increased"
      ],
      [
        "संवर्धनम्",
        "fostering / nourishing / expansion"
      ],
      [
        "वर्धमानः",
        "growing / flourishing"
      ]
    ]
  ],
  [
    677,
    "जनी",
    4,
    "A",
    [
      [
        "यतो वा इमानि भूतानि <u>जाय</u>न्ते।",
        "S",
        "Taittirīya Upaniṣad 3.1.1",
        "तैत्तिरीयोपनिषत् ३.१.१",
        "Seek to know That from which all these beings are born (jāyante)."
      ],
      [
        "न <u>जाय</u>ते म्रियते वा कदाचिन्नायं भूत्वा भविता वा न भूयः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.20",
        "श्रीमद्भगवद्गीता २.२०",
        "The soul is never born (na jāyate), nor does it ever die."
      ],
      [
        "क्रोधाद्भवति सम्मोहः... ध्यायतो विषयान्पुंसः सङ्गस्तेषूप<u>जाय</u>ते।",
        "I",
        "Śrīmad Bhagavad Gītā 2.62",
        "श्रीमद्भगवद्गीता २.६२",
        "Contemplating sense objects, attachment to them arises (upajāyate) in a person."
      ]
    ],
    [
      [
        "जन्म",
        "birth / origin"
      ],
      [
        "जनः",
        "person / people / living being"
      ],
      [
        "प्रजा",
        "offspring / citizens / created beings"
      ],
      [
        "जगत्",
        "the moving world (replicated from gam/jan tradition)"
      ]
    ]
  ],
  [
    778,
    "विश",
    6,
    "P",
    [
      [
        "तत्सृष्ट्वा तदेवानुप्रा<u>विश</u>त्।",
        "S",
        "Taittirīya Upaniṣad 2.6.1",
        "तैत्तिरीयोपनिषत् २.६.१",
        "Having created the universe, the Supreme Lord entered (prāviśat — pra + viś) right into it as its indwelling Self."
      ],
      [
        "यथा नदीनां बहवोऽम्बुवेगाः समुद्रमेवाभिमुखा द्रवन्ति... तवापि वक्त्राणि अभि<u>विश</u>न्ति।",
        "I",
        "Śrīmad Bhagavad Gītā 11.28",
        "श्रीमद्भगवद्गीता ११.२८",
        "Just as swift river currents rush toward the ocean, the warriors enter (viśanti) Your blazing mouths."
      ],
      [
        "भक्त्या मामभिजानाति यावान्यश्चास्मि तत्त्वतः। ततो मां तत्त्वतो ज्ञात्वा <u>विश</u>ते तदनन्तरम्॥",
        "I",
        "Śrīmad Bhagavad Gītā 18.55",
        "श्रीमद्भगवद्गीता १८.५५",
        "Having truly known Me through devotion, one forthwith enters (viśate) into My transcendental abode."
      ]
    ],
    [
      [
        "प्रवेशः",
        "entry / initiation / access"
      ],
      [
        "वेशः / वेषः",
        "garb / attire / appearance"
      ],
      [
        "निविष्टः",
        "deeply absorbed / settled"
      ],
      [
        "विश्वम्",
        "the universe (that which is entered/pervaded by Viṣṇu)"
      ]
    ]
  ],
  [
    769,
    "सृज",
    6,
    "P",
    [
      [
        "सोऽकामयत। बहु स्यां प्रजायेयेति... इदं सर्वम<u>सृज</u>त।",
        "S",
        "Taittirīya Upaniṣad 2.6.1",
        "तैत्तिरीयोपनिषत् २.६.१",
        "He desired to become many and created (asṛjata) all this universe."
      ],
      [
        "यदा यदा हि धर्मस्य ग्लानिर्भवति भारत। अभ्युत्थानमधर्मस्य तदात्मानं <u>सृजा</u>म्यहम्॥",
        "I",
        "Śrīmad Bhagavad Gītā 4.7",
        "श्रीमद्भगवद्गीता ४.७",
        "Whenever dharma declines and adharma rises, O Bhārata, I manifest/emit (sṛjāmi) Myself."
      ],
      [
        "य एक ईशो जगदात्मलीलया <u>सृज</u>त्यवत्यत्ति न तत्र सज्जते।",
        "P",
        "Śrīmad Bhāgavatam 1.10.24",
        "श्रीमद्भागवतम् १.१०.२४",
        "The one Supreme Lord who by His pastime creates (sṛjati), maintains, and withdraws the universe remains unattached."
      ]
    ],
    [
      [
        "सृष्टिः",
        "creation / cosmic emanation"
      ],
      [
        "सर्गः",
        "creation / chapter (canto) of an epic"
      ],
      [
        "विसर्गः",
        "secondary creation / Sanskrit visarga (ः)"
      ],
      [
        "स्रष्टा",
        "Creator (Lord Brahmā / Supreme Lord)"
      ]
    ]
  ],
  [
    768,
    "प्रच्छ",
    6,
    "P",
    [
      [
        "अथ हैनं कबन्ध्या कात्यायन उपेत्य प<u>प्रच्छ</u>।",
        "S",
        "Praśna Upaniṣad 1.3",
        "प्रश्नोपनिषत् १.३",
        "Approaching Sage Pippalāda, Kabandhī Kātyāyana asked (papraccha — Liṭ of pracch) where creatures are born from."
      ],
      [
        "तद्विद्धि प्रणिपातेन परि<u>प्रश्ने</u>न सेवया।",
        "I",
        "Śrīmad Bhagavad Gītā 4.34",
        "श्रीमद्भगवद्गीता ४.३४",
        "Learn that truth by humble prostration, earnest inquiry (paripraśnena), and service to the realized seers."
      ],
      [
        "पृ<u>च्छा</u>मि त्वां धर्मसम्मूढचेताः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.7",
        "श्रीमद्भगवद्गीता २.७",
        "With my mind bewildered about dharma, I ask (pṛcchāmi) You—tell me decisively what is best for me."
      ]
    ],
    [
      [
        "प्रश्नः",
        "question / inquiry (e.g., Praśna Upaniṣad)"
      ],
      [
        "परिप्रश्नः",
        "respectful, thorough philosophical inquiry"
      ],
      [
        "पृष्टः",
        "asked / questioned"
      ],
      [
        "आप्रच्छनम्",
        "taking leave / bidding farewell"
      ]
    ]
  ],
  [
    693,
    "बुध",
    4,
    "A",
    [
      [
        "उत्तिष्ठत जाग्रत प्राप्य वरान्नि<u>बोध</u>त।",
        "S",
        "Kaṭha Upaniṣad 1.3.14",
        "कठोपनिषत् १.३.१४",
        "Arise, awake, and approaching great teachers, understand/awaken to (nibodhata) the Truth."
      ],
      [
        "मच्चित्ता मद्गतप्राणा <u>बोध</u>यन्तः परस्परम्।",
        "I",
        "Śrīmad Bhagavad Gītā 10.9",
        "श्रीमद्भगवद्गीता १०.९",
        "With minds fixed on Me and lives surrendered to Me, enlightening (bodhayantaḥ) one another, My devotees remain ever content."
      ],
      [
        "ददामि <u>बुद्धि</u>योगं तं येन मामुपयान्ति ते।",
        "I",
        "Śrīmad Bhagavad Gītā 10.10",
        "श्रीमद्भगवद्गीता १०.१०",
        "I bestow that yoga of awakened discernment (buddhi-yogam — buddhi from budh) by which they come to Me."
      ]
    ],
    [
      [
        "बुद्धिः",
        "intellect / discernment / higher reason"
      ],
      [
        "बोधः",
        "awakening / spiritual realization / knowledge"
      ],
      [
        "बुधः",
        "wise person / scholar"
      ],
      [
        "प्रबोधः",
        "awakening / illumination"
      ]
    ]
  ],
  [
    719,
    "शकॢ",
    5,
    "P",
    [
      [
        "यदि <u>शक्नो</u>षि तं द्रष्टुमथ योगं समाचर। (न तु मां <u>शक्य</u>से द्रष्टुमनेनैव स्वचक्षुषा)",
        "I",
        "Śrīmad Bhagavad Gītā 11.8",
        "श्रीमद्भगवद्गीता ११.८",
        "You cannot (na śakyase) behold My cosmic form with these ordinary eyes; I grant you divine sight."
      ],
      [
        "अथ चित्तं समाधातुं न <u>शक्नो</u>षि मयि स्थिरम्। अभ्यासयोगेन ततो मामिच्छाप्तुं धनञ्जय॥",
        "I",
        "Śrīmad Bhagavad Gītā 12.9",
        "श्रीमद्भगवद्गीता १२.९",
        "If you are unable (na śaknoṣi) to fix your mind steadily on Me, then seek to reach Me by the yoga of repeated practice."
      ],
      [
        "परास्य <u>शक्ति</u>र्विविधैव श्रूयते स्वाभाविकी ज्ञानबलक्रिया च।",
        "S",
        "Śvetāśvatara Upaniṣad 6.8",
        "श्वेताश्वतरोपनिषत् ६.८",
        "The Lord's supreme potency (śaktiḥ — from śak) is heard to be manifold—natural knowledge, strength, and activity."
      ]
    ],
    [
      [
        "शक्तिः",
        "power / divine potency / capability"
      ],
      [
        "शक्यम्",
        "possible / feasible"
      ],
      [
        "शक्तः",
        "capable / strong / competent"
      ],
      [
        "अशक्तः",
        "incapable / weak"
      ]
    ]
  ],
  [
    146,
    "जि",
    1,
    "P",
    [
      [
        "सत्यमेव <u>जय</u>ते नानृतम्।",
        "S",
        "Muṇḍaka Upaniṣad 3.1.6",
        "मुण्डकोपनिषत् ३.१.६",
        "Truth alone triumphs (jayate — Vedic/middle form of ji), never falsehood."
      ],
      [
        "सुखदुःखे समे कृत्वा लाभालाभौ <u>जयाजयौ</u>।",
        "I",
        "Śrīmad Bhagavad Gītā 2.38",
        "श्रीमद्भगवद्गीता २.३८",
        "Treating pleasure and pain, gain and loss, victory and defeat (jayājayau) alike, engage in battle."
      ],
      [
        "अ<u>जित</u>ो <u>विज</u>यो <u>जे</u>ता योनिर्वसुमना वसुः।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Lord Viṣṇu is praised as Ajitaḥ (the Unconquered), Vijayaḥ (Ever-Victorious), and Jetā (the Conqueror of all)."
      ]
    ],
    [
      [
        "जयः / विजयः",
        "victory / triumph / glory"
      ],
      [
        "जेता",
        "conqueror / victor"
      ],
      [
        "अजितः",
        "unconquerable (Name of Lord Viṣṇu)"
      ],
      [
        "जितेन्द्रियः",
        "one who has conquered the senses"
      ]
    ]
  ],
  [
    147,
    "जीव",
    1,
    "P",
    [
      [
        "कुर्वन्नेवेह कर्माणि जि<u>जीवि</u>षेच्छतं समाः।",
        "S",
        "Īśāvāsya Upaniṣad 2",
        "ईशावास्योपनिषत् २",
        "Performing selfless duties here, one should wish to live (jijīviṣet — desiderative of jīv) a hundred years."
      ],
      [
        "ममैवांशो <u>जीव</u>लोके <u>जीव</u>भूतः सनातनः।",
        "I",
        "Śrīmad Bhagavad Gītā 15.7",
        "श्रीमद्भगवद्गीता १५.७",
        "An eternal fragment of Myself has become the embodied living soul (jīvabhūtaḥ) in the world of living beings."
      ],
      [
        "<u>जी</u>वनः पर्यवस्थितः / <u>जी</u>वो विनयिता साक्षी।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Lord Viṣṇu is praised as Jīvanaḥ (the Life-Giver of all creatures) and Jīvaḥ (the Supporter of the vital breaths)."
      ]
    ],
    [
      [
        "जीवः",
        "individual soul / living being"
      ],
      [
        "जीवनम्",
        "life / vitality / water"
      ],
      [
        "जीविका",
        "livelihood / means of living"
      ],
      [
        "सञ्जीवनम्",
        "reviving / restoring to life"
      ]
    ]
  ],
  [
    95,
    "तप",
    1,
    "P",
    [
      [
        "स <u>तप</u>ोऽ<u>तप</u>्यत। स <u>तप</u>स्<u>त</u>प्त्वा इदं सर्वमसृजत।",
        "S",
        "Taittirīya Upaniṣad 2.6.1",
        "तैत्तिरीयोपनिषत् २.६.१",
        "He performed contemplative resolve/austerity (tapas); having practiced austerity (taptvā), He created all this."
      ],
      [
        "भयादस्याग्निस्<u>तप</u>ति भयात्<u>तप</u>ति सूर्यः।",
        "S",
        "Kaṭha Upaniṣad 2.3.3",
        "कठोपनिषत् २.३.३",
        "Out of awe of Him fire burns (tapati); out of awe of Him the sun shines/heats (tapati)."
      ],
      [
        "देवद्विजगुरुप्राज्ञपूजनं शौचमार्जवम्। ब्रह्मचर्यमहिंसा च शारीरं <u>तप</u> उच्यते॥",
        "I",
        "Śrīmad Bhagavad Gītā 17.14",
        "श्रीमद्भगवद्गीता १७.१४",
        "Reverence for the Lord, brāhmaṇas, gurus, and the wise, purity, uprightness, celibacy, and non-violence are called austerity (tapaḥ) of the body."
      ]
    ],
    [
      [
        "तपः",
        "austerity / spiritual discipline / contemplative heat"
      ],
      [
        "तपस्वी",
        "ascetic / practitioner of tapas"
      ],
      [
        "तापः / संतापः",
        "heat / affliction / distress"
      ],
      [
        "तप्तः",
        "heated / purified by fire or austerity"
      ]
    ]
  ],
  [
    100,
    "जप",
    1,
    "P",
    [
      [
        "यज्ञानां <u>जप</u>यज्ञोऽस्मि स्थावराणां हिमालयः।",
        "I",
        "Śrīmad Bhagavad Gītā 10.25",
        "श्रीमद्भगवद्गीता १०.२५",
        "Among all sacrifices, I am the sacrifice of sacred chanting (japa-yajñaḥ); among immovable things, the Himālaya."
      ],
      [
        "<u>जप</u>ेत्प्रणवमात्मानं ध्यायन् परममीश्वरम्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Meditating upon the Supreme Lord, the devotee should softly chant (japet) the sacred Praṇava (Oṁ) and His holy names."
      ]
    ],
    [
      [
        "जपः",
        "soft or mental repetition of a sacred mantra or divine Name"
      ],
      [
        "जपमाला",
        "prayer beads / rosary"
      ],
      [
        "प्रजपनम्",
        "whispering / muttering prayers"
      ]
    ]
  ],
  [
    120,
    "णम",
    1,
    "P",
    [
      [
        "<u>नम</u>ो ब्रह्मण्यदेवाय गोब्राह्मणहिताय च।",
        "P",
        "Viṣṇu Purāṇa 1.19.65",
        "विष्णुपुराणम् १.१९.६५",
        "Obeisances (namaḥ — from nam) unto the Supreme Lord, the well-wisher of cows, brāhmaṇas, and the whole universe."
      ],
      [
        "मन्मना भव मद्भक्तो मद्याजी मां <u>नम</u>स्कुरु।",
        "I",
        "Śrīmad Bhagavad Gītā 18.65",
        "श्रीमद्भगवद्गीता १८.६५",
        "Fix your mind on Me, be devoted to Me, worship Me, and bow down (namaskuru) to Me."
      ],
      [
        "तस्मात्प्र<u>णम</u>्य प्रणिधाय कायं प्रसादये त्वामहमीशमीड्यम्।",
        "I",
        "Śrīmad Bhagavad Gītā 11.44",
        "श्रीमद्भगवद्गीता ११.४४",
        "Therefore, bowing down (praṇamya — pra + nam) and prostrating my body, I seek Your grace, O adorable Lord!"
      ]
    ],
    [
      [
        "नमः / नमस्कारः",
        "reverent salutation / bowing down"
      ],
      [
        "प्रणामः",
        "humble obeisance / prostration (pra + nam)"
      ],
      [
        "नम्रता / विनम्रता",
        "humility / gentleness"
      ],
      [
        "नतिः / उन्नतिः",
        "bowing / elevation, progress"
      ]
    ]
  ],
  [
    133,
    "फल",
    1,
    "P",
    [
      [
        "कर्मण्येवाधिकारस्ते मा <u>फले</u>षु कदाचन।",
        "I",
        "Śrīmad Bhagavad Gītā 2.47",
        "श्रीमद्भगवद्गीता २.४७",
        "Your right is to action alone, never to its fruits (phaleṣu) at any time."
      ],
      [
        "<u>फल</u>मत उपपत्तेः।",
        "B",
        "3.2.38",
        "३.२.३८",
        "From the Supreme Lord alone comes the fruit (phalam) of all actions, because that alone is logically tenable."
      ],
      [
        "निगमकल्पतरोर्गलितं <u>फल</u>ं शुकमुखादमृतद्रवसंयुतम्।",
        "P",
        "Śrīmad Bhāgavatam 1.1.3",
        "श्रीमद्भागवतम् १.१.३",
        "The Śrīmad Bhāgavatam is the ripened fruit (phalam) dropped from the wish-fulfilling tree of the Vedas."
      ]
    ],
    [
      [
        "फलम्",
        "fruit / result / spiritual reward"
      ],
      [
        "सफलः / निष्फलः",
        "fruitful, successful / fruitless"
      ],
      [
        "फलश्रुतिः",
        "scriptural declaration of the benefits of reciting a text"
      ]
    ]
  ],
  [
    144,
    "चर",
    1,
    "P",
    [
      [
        "सत्यं वद। धर्मं <u>चर</u>।",
        "S",
        "Taittirīya Upaniṣad 1.11.1",
        "तैत्तिरीयोपनिषत् १.११.१",
        "Speak the truth; practice/walk in (cara) dharma."
      ],
      [
        "यद्यदा<u>चर</u>ति श्रेष्ठस्तत्तदेवेतरो जनः।",
        "I",
        "Śrīmad Bhagavad Gītā 3.21",
        "श्रीमद्भगवद्गीता ३.२१",
        "Whatever a noble exemplar practices (ācarati — ā + car), other people follow that very standard."
      ],
      [
        "<u>चरा</u>चरं व्याप्तमिदं त्वया ततम्।",
        "I",
        "Śrīmad Bhagavad Gītā 11.38",
        "श्रीमद्भगवद्गीता ११.३८",
        "This entire universe of moving (cara) and unmoving (acara) beings is pervaded by You."
      ]
    ],
    [
      [
        "आचारः",
        "righteous conduct / custom / spiritual practice"
      ],
      [
        "आचार्यः",
        "preceptor (one who teaches by personal conduct)"
      ],
      [
        "चरितम् / चरित्रम्",
        "sacred biography / character / deeds"
      ],
      [
        "ब्रह्मचर्यम्",
        "celibacy / student life devoted to Brahman"
      ]
    ]
  ],
  [
    175,
    "कृष",
    1,
    "P",
    [
      [
        "मनःषष्ठानीन्द्रियाणि प्रकृतिस्थानि <u>कर्ष</u>ति।",
        "I",
        "Śrīmad Bhagavad Gītā 15.7",
        "श्रीमद्भगवद्गीता १५.७",
        "The embodied jīva draws/attracts (karṣati) to itself the six senses, including the mind, abiding in material nature."
      ],
      [
        "<u>कृष्</u>णः (<u>कृष्</u> भुवाचकः शब्दो णश्च निर्वृतिवाचकः)।",
        "I",
        "Mahābhārata · Udyoga Parva 70.5",
        "महाभारतम् · उद्योगपर्व ७०.५",
        "Traditional Vaiṣṇava etymology links Kṛṣṇa to kṛṣ (both eternal existence and the all-attractive One who draws all hearts)."
      ],
      [
        "सङ्<u>कर्ष</u>णो ह्यनन्तोऽयं भगवान्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Saṅkarṣaṇa (sam + kṛṣ — He who holds and draws together the entire cosmos) is a primary Vyūha expansion of Lord Viṣṇu."
      ]
    ],
    [
      [
        "आकर्षणम्",
        "attraction / drawing near"
      ],
      [
        "कृषिः",
        "agriculture / ploughing"
      ],
      [
        "उत्कर्षः / अपकर्षः",
        "elevation, excellence / decline"
      ],
      [
        "सङ्कर्षणः",
        "Lord Balarāma / Cosmic Sustainer"
      ]
    ]
  ],
  [
    180,
    "वृषु",
    1,
    "P",
    [
      [
        "तपाम्यहमहं <u>वर्ष</u>ं निगृह्णाम्युत्सृजामि च।",
        "I",
        "Śrīmad Bhagavad Gītā 9.19",
        "श्रीमद्भगवद्गीता ९.१९",
        "I give heat, and I withhold as well as send forth the rain (varṣam)."
      ],
      [
        "<u>वृषा</u>कपिः / <u>वृष</u>धर्मः / <u>वृष</u>प्रियो <u>वृषा</u>कृतिः।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Lord Viṣṇu is praised as Vṛṣaḥ — He who showers (varṣati) all auspicious desires and upholds dharma."
      ]
    ],
    [
      [
        "वर्षम् / वर्षा",
        "rain / year / continent (e.g., Bhāratavarṣa)"
      ],
      [
        "वृष्टिः",
        "rainfall / shower"
      ],
      [
        "वृषभः",
        "bull / the best among a class (e.g., Puruṣarṣabha)"
      ]
    ]
  ],
  [
    615,
    "पुष",
    4,
    "P",
    [
      [
        "<u>पुष्णा</u>मि चौषधीः सर्वाः सोमो भूत्वा रसात्मकः।",
        "I",
        "Śrīmad Bhagavad Gītā 15.13",
        "श्रीमद्भगवद्गीता १५.१३",
        "Becoming the ambrosial Moon, I nourish (puṣṇāmi — 9P; 4P puṣyati) all medicinal herbs and crops."
      ],
      [
        "<u>पुष्ट</u>ाः संवर्धिताः स्वेन तेजसा।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Puṣṭi (divine nourishment and grace, from puṣ) is celebrated throughout the Bhāgavatam (e.g., poṣaṇaṁ tadanugrahaḥ, 2.10.4)."
      ]
    ],
    [
      [
        "पुष्टिः",
        "nourishment / divine grace / fullness"
      ],
      [
        "पोषणम्",
        "fostering / sustaining"
      ],
      [
        "पुष्टः",
        "well-nourished / thriving / strong"
      ]
    ]
  ],
  [
    200,
    "दह",
    1,
    "P",
    [
      [
        "नैनं छिन्दन्ति शस्त्राणि नैनं <u>दह</u>ति पावकः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.23",
        "श्रीमद्भगवद्गीता २.२३",
        "Weapons cannot cleave this Ātman, nor can fire burn (dahati) it."
      ],
      [
        "ज्ञानाग्निः सर्वकर्माणि भस्मसात्कुरुते... ज्ञान<u>दग्ध</u>कर्माणम्।",
        "I",
        "Śrīmad Bhagavad Gītā 4.19",
        "श्रीमद्भगवद्गीता ४.१९",
        "The wise call him a paṇḍita whose karmas have been completely burned (dagdha — dah + kta) in the fire of spiritual knowledge."
      ]
    ],
    [
      [
        "दाहः",
        "burning / heat / inflammation"
      ],
      [
        "दहनम्",
        "combustion / cremation / Agni"
      ],
      [
        "दग्धः",
        "burnt / consumed by fire"
      ],
      [
        "निदाघः",
        "summer / intense heat"
      ]
    ]
  ],
  [
    212,
    "गै",
    1,
    "P",
    [
      [
        "एतत्साम <u>गाय</u>न्नास्ते हावु हावु हावु।",
        "S",
        "Taittirīya Upaniṣad 3.10.5",
        "तैत्तिरीयोपनिषत् ३.१०.५",
        "Realizing unity with Brahman, the liberated sage sits singing (gāyan) this chant of pure joy."
      ],
      [
        "<u>गी</u>ता सु<u>गी</u>ता कर्तव्या किमन्यैः शास्त्रविस्तरैः।",
        "I",
        "Mahābhārata · Bhīṣma Parva",
        "महाभारतम् · भीष्मपर्व",
        "The Bhagavad Gītā (literally 'the Song sung' — gīta from gai) should be thoroughly sung and internalized."
      ],
      [
        "<u>गाय</u>न्ति देवाः किल <u>गी</u>तकानि धन्यास्तु ते भारतभूमिभागे।",
        "P",
        "Viṣṇu Purāṇa 2.3.24",
        "विष्णुपुराणम् २.३.२४",
        "Even the devas sing (gāyanti) songs (gītakāni) praising those fortunate souls born in the sacred land of Bhārata."
      ]
    ],
    [
      [
        "गीतम् / गीता",
        "song / sacred hymn (e.g., Bhagavad Gītā)"
      ],
      [
        "गानम्",
        "singing / music"
      ],
      [
        "गायकः",
        "singer / chanter"
      ],
      [
        "गायत्री",
        "the sacred Vedic Gāyatrī mantra (she who protects the chanter)"
      ]
    ]
  ],
  [
    224,
    "घ्रा",
    1,
    "P",
    [
      [
        "अश्नुते... पश्यन् शृण्वन् स्पृशन् <u>जिघ्र</u>न्नश्नन् गच्छन् स्वपन् श्वसन्।",
        "I",
        "Śrīmad Bhagavad Gītā 5.8",
        "श्रीमद्भगवद्गीता ५.८",
        "Seeing, hearing, touching, smelling (jighran — śatṛ of ghrā), eating, walking, sleeping, and breathing—the knower of truth realizes 'I do nothing at all.'"
      ],
      [
        "<u>घ्रा</u>णं रसनं चक्षुः श्रोत्रं त्वगिति।",
        "I",
        "Śrīmad Bhagavad Gītā 15.9",
        "श्रीमद्भगवद्गीता १५.९",
        "Presiding over the ear, eye, skin, tongue, and sense of smell (ghrāṇam — from ghrā), the mind experiences sense objects."
      ]
    ],
    [
      [
        "घ्राणम्",
        "sense of smell / nose"
      ],
      [
        "आघ्राणम्",
        "smelling / inhaling fragrance"
      ],
      [
        "जिघ्रति",
        "he smells (irregular śit stem)"
      ]
    ]
  ],
  [
    232,
    "ध्यै",
    1,
    "P",
    [
      [
        "<u>ध्याय</u>तो विषयान्पुंसः सङ्गस्तेषूपजायते।",
        "I",
        "Śrīmad Bhagavad Gītā 2.62",
        "श्रीमद्भगवद्गीता २.६२",
        "When a person dwells/meditates (dhyāyataḥ) on sense objects, attachment to them arises."
      ],
      [
        "ये तु सर्वाणि कर्माणि मयि संन्यस्य मत्पराः। अनन्येनैव योगेन मां <u>ध्याय</u>न्त उपासते॥",
        "I",
        "Śrīmad Bhagavad Gītā 12.6",
        "श्रीमद्भगवद्गीता १२.६",
        "Those who renounce all actions in Me and worship Me while meditating (dhyāyantaḥ) with exclusive devotion, I swiftly deliver."
      ],
      [
        "जन्माद्यस्य यतः... सत्यं परं <u>धी</u>महि।",
        "P",
        "Śrīmad Bhāgavatam 1.1.1",
        "श्रीमद्भागवतम् १.१.१",
        "We meditate upon (dhīmahi — Vedic/optative link to dhyai/dhī) that Supreme Absolute Truth from whom creation, maintenance, and dissolution proceed."
      ]
    ],
    [
      [
        "ध्यानम्",
        "meditation / sustained contemplation"
      ],
      [
        "ध्येयः",
        "object of meditation (the Supreme Lord)"
      ],
      [
        "निदिध्यासनम्",
        "profound, unbroken Vedāntic meditation"
      ],
      [
        "ध्याता",
        "meditator"
      ]
    ]
  ],
  [
    233,
    "सृ",
    1,
    "P",
    [
      [
        "सं<u>सार</u>सागरमृते भवदङ्घ्रिपोतम्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Saṁsāra (literally 'flowing/wandering on and on', from sam + sṛ) is the ocean of repeated birth and death crossed by the boat of the Lord's lotus feet."
      ],
      [
        "अनु<u>सर</u>न्ति / प्र<u>सर</u>ति।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "With anu-, anusarati means 'follows closely'; with pra-, prasarati means 'spreads forth'."
      ]
    ],
    [
      [
        "संसारः",
        "cycle of rebirth / worldly flow (sam + sṛ)"
      ],
      [
        "सरित्",
        "river (that which flows)"
      ],
      [
        "प्रसारः",
        "expansion / spreading"
      ],
      [
        "अनुसारः",
        "following / accordance"
      ]
    ]
  ],
  [
    243,
    "तॄ",
    1,
    "P",
    [
      [
        "<u>तर</u>ति शोकमात्मवित्।",
        "S",
        "Chāndogya Upaniṣad 7.1.3",
        "छान्दोग्योपनिषत् ७.१.३",
        "The knower of the Self crosses beyond (tarati) all sorrow."
      ],
      [
        "दैवी ह्येषा गुणमयी मम माया दुरत्यया। मामेव ये प्रपद्यन्ते मायामेतां <u>तर</u>न्ति ते॥",
        "I",
        "Śrīmad Bhagavad Gītā 7.14",
        "श्रीमद्भगवद्गीता ७.१४",
        "This divine Māyā of Mine is exceedingly hard to overcome; yet those who surrender unto Me alone cross over (taranti) this illusion."
      ],
      [
        "अव<u>तार</u>ा ह्यसङ्ख्येया हरेः सत्त्वनिधेर्द्विजाः।",
        "P",
        "Śrīmad Bhāgavatam 1.3.26",
        "श्रीमद्भागवतम् १.३.२६",
        "Countless indeed are the divine descents (avatārāḥ — ava + tṛ) of Lord Hari, the ocean of pure sattva."
      ]
    ],
    [
      [
        "अवतारः",
        "divine incarnation / descent (ava + tṛ)"
      ],
      [
        "तरणम् / निस्तारः",
        "crossing over / deliverance / salvation"
      ],
      [
        "तीर्थम्",
        "sacred ford / holy pilgrimage site / spiritual teacher"
      ],
      [
        "उत्तरम्",
        "north / higher / answer / subsequent"
      ]
    ]
  ],
  [
    246,
    "षञ्ज",
    1,
    "P",
    [
      [
        "<u>सङ्ग</u>ात्सञ्जायते कामः कामात्क्रोधोऽभिजायते।",
        "I",
        "Śrīmad Bhagavad Gītā 2.62",
        "श्रीमद्भगवद्गीता २.६२",
        "From attachment (saṅgāt — from sañj) springs craving, and from craving arises anger."
      ],
      [
        "य एक ईशो जगदात्मलीलया सृजत्यवत्यत्ति न तत्र <u>सज्ज</u>ते।",
        "P",
        "Śrīmad Bhāgavatam 1.10.24",
        "श्रीमद्भागवतम् १.१०.२४",
        "The Supreme Lord creates, preserves, and withdraws the cosmos in play, yet never becomes attached (na sajjate) to it."
      ],
      [
        "अ<u>सङ्गो</u> ह्ययं पुरुषः।",
        "S",
        "Bṛhadāraṇyaka Upaniṣad 4.3.15",
        "बृहदारण्यकोपनिषत् ४.३.१५",
        "Verily, this pure Self (Puruṣa) is completely unattached (asaṅgaḥ)."
      ]
    ],
    [
      [
        "सङ्गः",
        "attachment / association (e.g., Satsaṅga)"
      ],
      [
        "प्रसङ्गः",
        "context / occasion / close association"
      ],
      [
        "असङ्गः",
        "non-attachment / spiritual freedom"
      ],
      [
        "सक्तः / आसक्तिः",
        "attached / deep attachment"
      ]
    ]
  ],
  [
    258,
    "मुद",
    1,
    "A",
    [
      [
        "कथयन्तश्च मां नित्यं तुष्यन्ति च रमन्ति च... <u>मोद</u>न्ते।",
        "I",
        "Śrīmad Bhagavad Gītā 10.9 (Context)",
        "श्रीमद्भगवद्गीता १०.९ (प्रसङ्गः)",
        "In Vedānta and Bhakti literature, modate expresses pure inner gladness and spiritual joy."
      ],
      [
        "तस्यैषा <u>मोद</u>ः / प्र<u>मोद</u>ः।",
        "S",
        "Taittirīya Upaniṣad 2.5.1",
        "तैत्तिरीयोपनिषत् २.५.१",
        "In the Ānandamaya-kośa description, Moda (joy upon attaining a beloved object) and Pramoda (intense delight) form the wings of bliss."
      ]
    ],
    [
      [
        "मुद् / मोदः",
        "joy / gladness / delight"
      ],
      [
        "प्रमोदः",
        "intense spiritual delight"
      ],
      [
        "आमोदः",
        "fragrance / cheerfulness"
      ],
      [
        "अनुमोदनम्",
        "approval / sympathetic rejoicing"
      ]
    ]
  ],
  [
    256,
    "वदि",
    1,
    "A",
    [
      [
        "श्रवणं कीर्तनं विष्णोः स्मरणं पादसेवनम्। अर्चनं <u>वन्द</u>नं दास्यं सख्यमात्मनिवेदनम्॥",
        "P",
        "Śrīmad Bhāgavatam 7.5.23",
        "श्रीमद्भागवतम् ७.५.२३",
        "Offering reverent prayers and homage (vandanam — from vadi) is the sixth limb of ninefold devotion to Lord Viṣṇu."
      ],
      [
        "वागर्थाविव सम्पृक्तौ... जगतः पितरौ <u>वन्दे</u>।",
        "I",
        "Classical Stotra Tradition",
        "स्तोत्रपरम्परा",
        "Vande (1st sg. Ātmanepada of vadi) is the universal Sanskrit verb of reverent salutation and praise."
      ]
    ],
    [
      [
        "वन्दनम् / वन्दना",
        "reverent praise / homage / salutation"
      ],
      [
        "अभिवादनम्",
        "respectful greeting to elders and gurus"
      ],
      [
        "वन्द्यः",
        "venerable / adorable"
      ]
    ]
  ],
  [
    269,
    "यती",
    1,
    "A",
    [
      [
        "<u>यत</u>तो ह्यपि कौन्तेय पुरुषस्य विपश्चितः। इन्द्रियाणि प्रमाथीनि हरन्ति प्रसभं मनः॥",
        "I",
        "Śrīmad Bhagavad Gītā 2.60",
        "श्रीमद्भगवद्गीता २.६०",
        "Even of a wise person who strives earnestly (yatataḥ — śānac/śatṛ sense of yat), the turbulent senses forcibly pull the mind."
      ],
      [
        "मनुष्याणां सहस्रेषु कश्चिद्<u>यत</u>ति सिद्धये। <u>यत</u>तामपि सिद्धानां कश्चिन्मां वेत्ति तत्त्वतः॥",
        "I",
        "Śrīmad Bhagavad Gītā 7.3",
        "श्रीमद्भगवद्गीता ७.३",
        "Among thousands of human beings, scarcely one strives (yatati) for perfection; and even among striving perfected souls, scarcely one knows Me in truth."
      ]
    ],
    [
      [
        "यत्नः / प्रयत्नः",
        "effort / earnest endeavor / articulatory effort in Vyākaraṇa"
      ],
      [
        "यतिः",
        "self-controlled ascetic / sannyāsī"
      ],
      [
        "आयतनम्",
        "abode / sanctuary / resting place"
      ]
    ]
  ],
  [
    316,
    "कपि",
    1,
    "A",
    [
      [
        "गाण्डीवं स्रंसते हस्तात्... न च शक्नोम्यवस्थातुं... प्र<u>कम्प</u>ते।",
        "I",
        "Śrīmad Bhagavad Gītā 1.29–30 (Context)",
        "श्रीमद्भगवद्गीता १.२९–३० (प्रसङ्गः)",
        "In the opening of the Gītā, Arjuna describes his limbs trembling (vepathu / kampa) in distress."
      ],
      [
        "न <u>कम्प</u>ते हि स धीरः।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "The steadfast sage does not waver or tremble (na kampate) amidst worldly dualities."
      ]
    ],
    [
      [
        "कम्पः / कम्पनम्",
        "trembling / shaking / vibration"
      ],
      [
        "अकम्पः / निष्कम्पः",
        "unwavering / steady (like a lamp in a windless place)"
      ],
      [
        "अनुकम्पा",
        "compassion / tender empathy (anu + kamp)"
      ]
    ]
  ],
  [
    338,
    "क्षमूष्",
    1,
    "A",
    [
      [
        "पितासि लोकस्य चराचरस्य... अर्हस्यशेषेण <u>क्ष</u>न्तुं देव।",
        "I",
        "Śrīmad Bhagavad Gītā 11.44",
        "श्रीमद्भगवद्गीता ११.४४",
        "As a father bears with a son, a friend with a friend, so please forgive/forbear (soḍhum / kṣantum) my offenses, O Lord!"
      ],
      [
        "<u>क्षमा</u> सत्यं दमः शमः।",
        "I",
        "Śrīmad Bhagavad Gītā 10.4",
        "श्रीमद्भगवद्गीता १०.४",
        "Forbearance/forgiveness (kṣamā — from kṣam), truthfulness, sensory control, and mental tranquility arise from Me alone."
      ],
      [
        "<u>क्षम</u>िणां वरः / अ<u>क्षो</u>भ्यः।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Lord Viṣṇu is praised as Kṣamiṇāṁ varaḥ — the foremost among the forgiving and patient."
      ]
    ],
    [
      [
        "क्षमा",
        "forgiveness / forbearance / the Earth"
      ],
      [
        "क्षमः / सक्षमः",
        "capable / competent / fit"
      ],
      [
        "क्षान्तिः",
        "patience / serenity under provocation (Gītā 13.8)"
      ]
    ]
  ],
  [
    339,
    "कमु",
    1,
    "A",
    [
      [
        "सोऽ<u>काम</u>यत। बहु स्यां प्रजायेयेति।",
        "S",
        "Taittirīya Upaniṣad 2.6.1",
        "तैत्तिरीयोपनिषत् २.६.१",
        "He willed/desired (akāmayata — Laṅ of kam with ṇiṅ): 'May I become many; may I bring forth creation.'"
      ],
      [
        "<u>काम</u> एष क्रोध एष रजोगुणसमुद्भवः।",
        "I",
        "Śrīmad Bhagavad Gītā 3.37",
        "श्रीमद्भगवद्गीता ३.३७",
        "It is selfish desire (kāmaḥ), it is anger, born of the mode of rajas—know this as the all-devouring enemy here."
      ],
      [
        "धर्माविरुद्धो भूतेषु <u>काम</u>ोऽस्मि भरतर्षभ।",
        "I",
        "Śrīmad Bhagavad Gītā 7.11",
        "श्रीमद्भगवद्गीता ७.११",
        "In beings I am desire (kāmaḥ) that is not contrary to dharma, O best of the Bharatas."
      ]
    ],
    [
      [
        "कामः",
        "desire / love / one of the four Puruṣārthas"
      ],
      [
        "कामना",
        "wish / aspiration"
      ],
      [
        "कान्तिः",
        "radiant beauty / splendor"
      ],
      [
        "निष्कामः",
        "desireless / selfless (e.g., Niṣkāma Karma)"
      ]
    ]
  ],
  [
    343,
    "दय",
    1,
    "A",
    [
      [
        "तदेतत्त्रयं शिक्षेद्दमं दानं <u>दया</u>मिति।",
        "S",
        "Bṛhadāraṇyaka Upaniṣad 5.2.3",
        "बृहदारण्यकोपनिषत् ५.२.३",
        "One should cultivate these three virtues taught by Prajāpati: self-restraint (dama), charity (dāna), and compassion (dayā)."
      ],
      [
        "<u>दया</u> भूतेष्वलोलुप्त्वं मार्दवं ह्रीरचापलम्।",
        "I",
        "Śrīmad Bhagavad Gītā 16.2",
        "श्रीमद्भगवद्गीता १६.२",
        "Compassion (dayā) toward all living beings, non-covetousness, gentleness, modesty, and steadiness belong to the divine nature."
      ]
    ],
    [
      [
        "दया",
        "compassion / mercy / empathy"
      ],
      [
        "दयालुः",
        "compassionate / merciful"
      ],
      [
        "दयितः",
        "beloved / cherished"
      ]
    ]
  ],
  [
    353,
    "षेवृ",
    1,
    "A",
    [
      [
        "तद्विद्धि प्रणिपातेन परिप्रश्नेन <u>सेव</u>या।",
        "I",
        "Śrīmad Bhagavad Gītā 4.34",
        "श्रीमद्भगवद्गीता ४.३४",
        "Realize that truth through humble obeisance, sincere inquiry, and devoted service (sevayā) to the Guru."
      ],
      [
        "मां च योऽव्यभिचारेण भक्तियोगेन <u>सेव</u>ते। स गुणान्समतीत्यैतान्ब्रह्मभूयाय कल्पते॥",
        "I",
        "Śrīmad Bhagavad Gītā 14.26",
        "श्रीमद्भगवद्गीता १४.२६",
        "One who serves (sevate) Me with unswerving bhakti-yoga transcends the three guṇas and becomes fit for realization of Brahman."
      ],
      [
        "नष्टप्रायेष्वभद्रेषु नित्यं भागवत<u>सेव</u>या।",
        "P",
        "Śrīmad Bhāgavatam 1.2.18",
        "श्रीमद्भागवतम् १.२.१८",
        "Through constant service (sevayā) to the Bhāgavatam and pure devotees, all inauspiciousness in the heart is destroyed."
      ]
    ],
    [
      [
        "सेवा",
        "devotional service / attendance / worship"
      ],
      [
        "सेवकः",
        "servant / attendant / devotee"
      ],
      [
        "पादसेवनम्",
        "serving the Lord's lotus feet (4th limb of Bhakti)"
      ],
      [
        "सेव्यः",
        "worthy of service / the Lord"
      ]
    ]
  ],
  [
    357,
    "शिक्ष",
    1,
    "A",
    [
      [
        "तदेतत्त्रयं <u>शिक्षे</u>द्दमं दानं दयामिति।",
        "S",
        "Bṛhadāraṇyaka Upaniṣad 5.2.3",
        "बृहदारण्यकोपनिषत् ५.२.३",
        "One should learn and practice (śikṣet) these three: self-control, charity, and compassion."
      ],
      [
        "<u>शिक्षा</u>ं व्याख्यास्यामः। वर्णः स्वरः मात्रा बलम्।",
        "S",
        "Taittirīya Upaniṣad 1.2.1",
        "तैत्तिरीयोपनिषत् १.२.१",
        "We shall now expound Śikṣā (the Vedic science of phonetics and pronunciation): sounds, pitch accent, duration, and effort."
      ]
    ],
    [
      [
        "शिक्षा",
        "learning / instruction / Vedic phonetics (Vedāṅga)"
      ],
      [
        "शिक्षकः",
        "teacher / instructor"
      ],
      [
        "शिक्षितः",
        "trained / learned"
      ]
    ]
  ],
  [
    358,
    "भिक्ष",
    1,
    "A",
    [
      [
        "<u>भैक्ष</u>चर्यां चरन्तः।",
        "S",
        "Muṇḍaka Upaniṣad 1.2.11",
        "मुण्डकोपनिषत् १.२.११",
        "Peaceful sages living by alms (bhaikṣa — from bhikṣ) attain the immortal Person."
      ],
      [
        "श्रेयो भोक्तुं <u>भैक्ष</u>मपीह लोके।",
        "I",
        "Śrīmad Bhagavad Gītā 2.5",
        "श्रीमद्भगवद्गीता २.५",
        "Better indeed it is to live even on alms (bhaikṣam) in this world than to slay revered elders."
      ]
    ],
    [
      [
        "भिक्षा",
        "alms / consecrated offering received by a student or renunciant"
      ],
      [
        "भिक्षुः",
        "mendicant / sannyāsī"
      ],
      [
        "भैक्षम्",
        "food obtained by alms"
      ]
    ]
  ],
  [
    360,
    "दीक्ष",
    1,
    "A",
    [
      [
        "<u>दीक्ष</u>या शममाप्नोति।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Dīkṣā (spiritual initiation — traditionally explained as divyaṁ jñānaṁ dadāti, kṣapayati pāpam) marks formal consecration into a sacred vow or mantra."
      ],
      [
        "अध्वर<u>दीक्षि</u>तः।",
        "I",
        "Vālmīki Rāmāyaṇa · Bālakāṇḍa",
        "वाल्मीकिरामायणम् · बालकाण्डम्",
        "King Daśaratha and Sage Viśvāmitra are described as dīkṣita (consecrated under a sacrificial vow)."
      ]
    ],
    [
      [
        "दीक्षा",
        "spiritual initiation / consecration for a yajña or mantra"
      ],
      [
        "दीक्षितः",
        "initiated / consecrated / dedicated to a vow"
      ]
    ]
  ],
  [
    362,
    "भाष",
    1,
    "A",
    [
      [
        "स्थितप्रज्ञस्य का <u>भाषा</u> समाधिस्थस्य केशव।",
        "I",
        "Śrīmad Bhagavad Gītā 2.54",
        "श्रीमद्भगवद्गीता २.५४",
        "What is the description/characteristic speech (bhāṣā) of one steady in wisdom, O Keśava?"
      ],
      [
        "<u>भाष्य</u>म् / महा<u>भाष्य</u>म्।",
        "V",
        "Patañjali's Mahābhāṣya",
        "पतञ्जलिमहाभाष्यम्",
        "Bhāṣya (from bhāṣ) denotes an authoritative philosophical or grammatical commentary explaining sūtras in detail."
      ]
    ],
    [
      [
        "भाषा",
        "language / speech / description"
      ],
      [
        "भाष्यम्",
        "authoritative commentary (e.g., Śrī Bhāṣya, Mahābhāṣya)"
      ],
      [
        "भाषणम्",
        "discourse / speaking"
      ],
      [
        "परिभाषा",
        "technical definition / metarule in Vyākaraṇa"
      ]
    ]
  ],
  [
    366,
    "भासृ",
    1,
    "A",
    [
      [
        "तमेव भान्तमनुभाति सर्वं तस्य <u>भासा</u> सर्वमिदं वि<u>भा</u>ति।",
        "S",
        "Kaṭha Upaniṣad 2.2.15",
        "कठोपनिषत् २.२.१५",
        "By His radiance (bhāsā) alone does this entire universe shine forth."
      ],
      [
        "न तद्<u>भास</u>यते सूर्यो न शशाङ्को न पावकः।",
        "I",
        "Śrīmad Bhagavad Gītā 15.6",
        "श्रीमद्भगवद्गीता १५.६",
        "Neither the sun, nor the moon, nor fire illuminates (bhāsayate — causative of bhās) that supreme abode."
      ]
    ],
    [
      [
        "भासः / प्रभासः",
        "splendor / luster / sacred site Prabhāsa"
      ],
      [
        "आभासः",
        "reflection / semblance / dim gleam"
      ],
      [
        "भास्करः",
        "the Sun (maker of light)"
      ]
    ]
  ],
  [
    377,
    "ष्मिङ्",
    1,
    "A",
    [
      [
        "तमुवाच हृषीकेशः प्रहसन्निव भारत... <u>स्मित</u>पूर्वम्।",
        "I",
        "Śrīmad Bhagavad Gītā 2.10 (Context)",
        "श्रीमद्भगवद्गीता २.१० (प्रसङ्गः)",
        "Throughout the epics and Bhāgavatam, the Lord speaks with a gentle, compassionate smile (smita — from smi)."
      ],
      [
        "ततो वि<u>स्मय</u>माविष्टो हृष्टरोमा धनञ्जयः।",
        "I",
        "Śrīmad Bhagavad Gītā 11.14",
        "श्रीमद्भगवद्गीता ११.१४",
        "Then Dhanañjaya, filled with awe and wonder (vismayam — vi + smi), bowed his head with folded palms."
      ]
    ],
    [
      [
        "स्मितम्",
        "gentle smile"
      ],
      [
        "विस्मयः",
        "wonder / amazement / awe (vi + smi)"
      ],
      [
        "स्मयः",
        "pride / arrogance / astonishment"
      ]
    ]
  ],
  [
    387,
    "त्रैङ्",
    1,
    "A",
    [
      [
        "स्वल्पमप्यस्य धर्मस्य <u>त्राय</u>ते महतो भयात्।",
        "I",
        "Śrīmad Bhagavad Gītā 2.40",
        "श्रीमद्भगवद्गीता २.४०",
        "Even a little practice of this dharma protects/saves (trāyate) one from great fear."
      ],
      [
        "परित्राणाय साधूनां विनाशाय च दुष्कृताम्।",
        "I",
        "Śrīmad Bhagavad Gītā 4.8",
        "श्रीमद्भगवद्गीता ४.८",
        "For the complete protection (paritrāṇāya — pari + trai) of the virtuous and destruction of evil, I appear age after age."
      ]
    ],
    [
      [
        "त्राणम् / परित्राणम्",
        "protection / rescue / deliverance"
      ],
      [
        "त्राता",
        "protector / savior"
      ],
      [
        "मन्त्रः",
        "sacred formula (mananāt trāyate — protects the one who contemplates it)"
      ]
    ]
  ],
  [
    389,
    "पूङ्",
    1,
    "A",
    [
      [
        "<u>पव</u>नः <u>पव</u>तामस्मि रामः शस्त्रभृतामहम्।",
        "I",
        "Śrīmad Bhagavad Gītā 10.31",
        "श्रीमद्भगवद्गीता १०.३१",
        "Among purifiers (pavatām — śatṛ of pū) I am the wind (pavanaḥ); among wielders of weapons I am Śrī Rāma."
      ],
      [
        "न हि ज्ञानेन सदृशं <u>पवि</u>त्रमिह विद्यते।",
        "I",
        "Śrīmad Bhagavad Gītā 4.38",
        "श्रीमद्भगवद्गीता ४.३८",
        "Indeed, there is no purifier (pavitram) in this world equal to spiritual knowledge."
      ]
    ],
    [
      [
        "पवित्रम्",
        "pure / sacred / purifying"
      ],
      [
        "पवनः",
        "wind / purifier"
      ],
      [
        "पावनः",
        "sanctifier / purifier (e.g., Patita-pāvana)"
      ],
      [
        "पूतः",
        "purified / cleansed"
      ]
    ]
  ],
  [
    394,
    "रभ",
    1,
    "A",
    [
      [
        "न कर्मणामनारम्भात्रैष्कर्म्यं पुरुषोऽश्नुते।",
        "I",
        "Śrīmad Bhagavad Gītā 3.4",
        "श्रीमद्भगवद्गीता ३.४",
        "A person does not attain freedom from karma merely by non-commencement (anārambhāt — ā + rabh) of action."
      ],
      [
        "सर्वारम्भपरित्यागी यो मद्भक्तः स मे प्रियः।",
        "I",
        "Śrīmad Bhagavad Gītā 12.16",
        "श्रीमद्भगवद्गीता १२.१६",
        "My devotee who renounces all ego-driven undertakings (sarvārambha) is very dear to Me."
      ]
    ],
    [
      [
        "आरम्भः",
        "beginning / commencement / undertaking"
      ],
      [
        "प्रारब्धम्",
        "karma already set in motion for the present life"
      ],
      [
        "संरम्भः",
        "agitation / intense zeal / wrath"
      ]
    ]
  ],
  [
    396,
    "द्युत",
    1,
    "A",
    [
      [
        "तस्य <u>द्युति</u>ः / वि<u>द्युत्</u>।",
        "S",
        "Kena Upaniṣad 4.4",
        "केनोपनिषत् ४.४",
        "Brahman's sudden flash of revelation is compared to the brilliance of lightning (vidyut — vi + dyut)."
      ],
      [
        "तेजोऽसि तेजो मयि धेहि... <u>द्युति</u>मान्।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Lord Viṣṇu is praised as Dyutimān — eternally radiant with inner and outer spiritual effulgence."
      ]
    ],
    [
      [
        "द्युतिः",
        "splendor / luster / brilliance"
      ],
      [
        "विद्युत्",
        "lightning"
      ],
      [
        "द्योतनम्",
        "illuminating / revealing / signifying"
      ]
    ]
  ],
  [
    397,
    "शुभ",
    1,
    "A",
    [
      [
        "<u>शुभाशुभ</u>फलैरेवं मोक्ष्यसे कर्मबन्धनैः।",
        "I",
        "Śrīmad Bhagavad Gītā 9.28",
        "श्रीमद्भगवद्गीता ९.२८",
        "Thus you shall be freed from the bonds of karma yielding pleasant (śubha) and unpleasant (aśubha) fruits."
      ],
      [
        "<u>शुभ</u>ाङ्गः / लोकसारङ्गः।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Lord Viṣṇu is praised as Śubhāṅgaḥ — the One of supremely auspicious, radiant transcendental form."
      ]
    ],
    [
      [
        "शुभम्",
        "auspicious / pure / good"
      ],
      [
        "शोभा",
        "beauty / radiance / grace"
      ],
      [
        "शोभनः",
        "splendid / noble / virtuous"
      ]
    ]
  ],
  [
    398,
    "रुच",
    1,
    "A",
    [
      [
        "तज्जोषणादाश्वपवर्गवर्त्मनि श्रद्धा रतिर्भक्तिरनुक्रमिष्यति... <u>रुचि</u>ः।",
        "P",
        "Śrīmad Bhāgavatam 1.2.8",
        "श्रीमद्भागवतम् १.२.८",
        "Bhāgavatam 1.2.8 declares that well-performed dharma is mere labor if it fails to awaken spiritual taste/relish (rati/ruci) for narrations of Lord Viṣṇu."
      ],
      [
        "अ<u>रोच</u>त / <u>रोच</u>ते।",
        "V",
        "Pāṇini Aṣṭādhyāyī 1.4.33",
        "पाणिनीय-अष्टाध्यायी १.४.३३",
        "By Pāṇini's rule rucyarthānāṁ prīyamāṇaḥ (1.4.33), ruc takes the dative of the person pleased (e.g., bhaktāya harir rocate)."
      ]
    ],
    [
      [
        "रुचिः",
        "taste / relish / spiritual inclination / ray of light"
      ],
      [
        "रुचिरः",
        "charming / radiant / pleasing"
      ],
      [
        "रोचनम्",
        "brightening / pleasing"
      ]
    ]
  ],
  [
    414,
    "कृपू",
    1,
    "A",
    [
      [
        "यं हि न व्यथयन्त्येते पुरुषं पुरुषर्षभ। समदुःखसुखं धीरं सोऽमृतत्वाय <u>कल्प</u>ते॥",
        "I",
        "Śrīmad Bhagavad Gītā 2.15",
        "श्रीमद्भगवद्गीता २.१५",
        "The steadfast person unshaken by pleasure and pain becomes fit (kalpate — takes dative by Vārttika on 2.3.13) for immortality."
      ],
      [
        "मां च योऽव्यभिचारेण भक्तियोगेन सेवते। स गुणान्समतीत्यैतान्ब्रह्मभूयाय <u>कल्प</u>ते॥",
        "I",
        "Śrīmad Bhagavad Gītā 14.26",
        "श्रीमद्भगवद्गीता १४.२६",
        "One who serves Me with unswerving devotion transcends the guṇas and becomes qualified (kalpate) for Brahman-realization."
      ]
    ],
    [
      [
        "कल्पः",
        "cosmic day of Brahmā / Vedic ritual Vedāṅga"
      ],
      [
        "सङ्कल्पः",
        "solemn resolve / mental intention"
      ],
      [
        "विकल्पः",
        "alternative / option / mental doubt"
      ],
      [
        "कल्पना",
        "conception / arrangement / imagination"
      ]
    ]
  ],
  [
    415,
    "घट",
    1,
    "A",
    [
      [
        "तस्यैतत्सङ्<u>घट</u>ते।",
        "B",
        "Brahma Sūtra Bhāṣya Tradition",
        "ब्रह्मसूत्रभाष्यम्",
        "In Vedāntic logic, ghaṭate ('it holds good / is logically consistent') and na ghaṭate ('it is untenable') are core analytical verbs."
      ],
      [
        "<u>घट</u>ाकाशमिव।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "The classic Vedāntic analogy of pot-space (ghaṭākāśa) illustrates how the one infinite Ātman appears enclosed by individual bodies."
      ]
    ],
    [
      [
        "घटना",
        "occurrence / event / uniting"
      ],
      [
        "सङ्घटनम्",
        "organization / bringing together"
      ],
      [
        "घटः",
        "earthen pot / vessel"
      ]
    ]
  ],
  [
    416,
    "व्यथ",
    1,
    "A",
    [
      [
        "यं हि न <u>व्यथ</u>यन्त्येते पुरुषं पुरुषर्षभ।",
        "I",
        "Śrīmad Bhagavad Gītā 2.15",
        "श्रीमद्भगवद्गीता २.१५",
        "That steady soul whom these sensory dualities do not agitate/distress (na vyathayanti — causative of vyath) is fit for immortality."
      ],
      [
        "मा ते <u>व्यथा</u> मा च विमूढभावो दृष्ट्वा रूपं घोरमीदृङ्ममेदम्।",
        "I",
        "Śrīmad Bhagavad Gītā 11.49",
        "श्रीमद्भगवद्गीता ११.४९",
        "Do not feel distress (mā te vyathā) nor bewilderment on beholding this awesome cosmic form of Mine."
      ]
    ],
    [
      [
        "व्यथा",
        "pain / distress / agitation / grief"
      ],
      [
        "अव्यथः",
        "undisturbed / serene / fearless"
      ],
      [
        "व्यथितः",
        "distressed / shaken"
      ]
    ]
  ],
  [
    417,
    "प्रथ",
    1,
    "A",
    [
      [
        "तस्य यशः सर्वलोकेषु <u>प्रथ</u>ते।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "The fame of the righteous spreads far and wide (prathate) across all worlds."
      ],
      [
        "अर्चिरादिना तत्<u>प्रथि</u>तेः।",
        "B",
        "4.3.1",
        "४.३.१",
        "Because that path beginning with light is well-known/celebrated (prathiteḥ — from prath) in the Upaniṣads."
      ]
    ],
    [
      [
        "प्रथा",
        "fame / custom / widespread practice"
      ],
      [
        "पृथिवी / पृथ्वी",
        "the broad Earth (extended wide)"
      ],
      [
        "प्रथितः",
        "famous / renowned / well-established"
      ],
      [
        "प्रथमः",
        "first / foremost"
      ]
    ]
  ],
  [
    428,
    "ज्वल",
    1,
    "P",
    [
      [
        "यथा प्रदीप्तं <u>ज्वल</u>नं पतङ्गा विशन्ति नाशाय समृद्धवेगाः।",
        "I",
        "Śrīmad Bhagavad Gītā 11.29",
        "श्रीमद्भगवद्गीता ११.२९",
        "Just as moths rush at full speed into a blazing fire (jvalanam — from jval) to their destruction."
      ],
      [
        "प्र<u>ज्वल</u>न्ति वक्त्राणि।",
        "I",
        "Śrīmad Bhagavad Gītā 11.30",
        "श्रीमद्भगवद्गीता ११.३०",
        "Your fierce rays fill the entire universe with brilliance and blaze forth (prajvalanti)."
      ]
    ],
    [
      [
        "ज्वाला",
        "flame / blaze"
      ],
      [
        "ज्वलनः",
        "fire / blazing"
      ],
      [
        "उज्ज्वलः",
        "bright / radiant / pure (ud + jval)"
      ],
      [
        "प्रज्वलितः",
        "kindled / brightly blazing"
      ]
    ]
  ],
  [
    443,
    "चल",
    1,
    "P",
    [
      [
        "<u>चञ्चल</u>ं हि मनः कृष्ण प्रमाथि बलवद्दृढम्।",
        "I",
        "Śrīmad Bhagavad Gītā 6.34",
        "श्रीमद्भगवद्गीता ६.३४",
        "For the mind is restless/fickle (cañcalam — intensive of cal), O Kṛṣṇa, turbulent, powerful, and obstinate."
      ],
      [
        "स वै न <u>चल</u>ति धर्मात्।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "A person rooted in truth never wavers/deviates (na calati) from dharma."
      ]
    ],
    [
      [
        "चलनम्",
        "movement / motion / trembling"
      ],
      [
        "अचलः / निश्चलः",
        "immovable / steadfast / mountain"
      ],
      [
        "चञ्चलः",
        "restless / flickering / unsteady"
      ],
      [
        "विचलितः",
        "shaken / deviated"
      ]
    ]
  ],
  [
    450,
    "पतॢ",
    1,
    "P",
    [
      [
        "तद्विद्धि प्रणि<u>पाते</u>न परिप्रश्नेन सेवया।",
        "I",
        "Śrīmad Bhagavad Gītā 4.34",
        "श्रीमद्भगवद्गीता ४.३४",
        "Learn that truth through humble prostration (praṇipātena — pra + ni + pat), sincere inquiry, and service."
      ],
      [
        "<u>पत</u>न्ति नरकेऽशुचौ।",
        "I",
        "Śrīmad Bhagavad Gītā 16.16",
        "श्रीमद्भगवद्गीता १६.१६",
        "Deluded by manifold anxieties and attached to sense indulgence, they fall (patanti) into an impure hell."
      ]
    ],
    [
      [
        "पतनम्",
        "fall / downfall / descent"
      ],
      [
        "प्रणिपातः",
        "full prostration / humble surrender"
      ],
      [
        "पतङ्गः",
        "moth / bird / sun (that which flies)"
      ],
      [
        "उत्पत्तिः",
        "origin / birth (ud + pad/pat tradition)"
      ]
    ]
  ],
  [
    455,
    "भ्रमु",
    1,
    "P",
    [
      [
        "<u>भ्राम</u>यन्सर्वभूतानि यन्त्रारूढानि मायया।",
        "I",
        "Śrīmad Bhagavad Gītā 18.61",
        "श्रीमद्भगवद्गीता १८.६१",
        "The Supreme Lord dwells in the hearts of all beings, causing them to revolve/wander (bhrāmayan — causative of bhram) as if mounted on a machine by His Māyā."
      ],
      [
        "मोह<u>भ्रान्त</u>चेतसः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Those bewildered in illusion wander (bhramanti) in the cycle of saṁsāra."
      ]
    ],
    [
      [
        "भ्रमः / भ्रान्तिः",
        "illusion / error / wandering / spinning"
      ],
      [
        "भ्रमणम्",
        "roaming / revolving / pilgrimage"
      ],
      [
        "सम्भ्रमः",
        "flurry / haste / awe / confusion"
      ]
    ]
  ],
  [
    456,
    "क्षर",
    1,
    "P",
    [
      [
        "द्वाविमौ पुरुषौ लोके <u>क्षर</u>श्चा<u>क्षर</u> एव च। <u>क्षर</u>ः सर्वाणि भूतानि कूटस्थोऽ<u>क्षर</u> उच्यते॥",
        "I",
        "Śrīmad Bhagavad Gītā 15.16",
        "श्रीमद्भगवद्गीता १५.१६",
        "There are two entities in the world—the perishable (kṣaraḥ — from kṣar) and the imperishable (akṣaraḥ). All embodied forms are perishable; the immutable spirit is called imperishable."
      ],
      [
        "अ<u>क्षर</u>ं ब्रह्म परमम्।",
        "I",
        "Śrīmad Bhagavad Gītā 8.3",
        "श्रीमद्भगवद्गीता ८.३",
        "The Imperishable (akṣaram — that which never flows away or decays) is the Supreme Brahman."
      ]
    ],
    [
      [
        "क्षरः",
        "perishable / flowing / melting"
      ],
      [
        "अक्षरम्",
        "imperishable Brahman / eternal syllable"
      ],
      [
        "क्षरणम्",
        "oozing / flowing / decaying"
      ]
    ]
  ],
  [
    457,
    "षह",
    1,
    "A",
    [
      [
        "मात्रास्पर्शास्तु कौन्तेय शीतोष्णसुखदुःखदाः... तांस्तितिक्षस्व। (<u>सोढु</u>मर्हसि)",
        "I",
        "Śrīmad Bhagavad Gītā 11.44",
        "श्रीमद्भगवद्गीता ११.४४",
        "In Gītā 11.44, Arjuna prays: pitā eva putrasya sakheva sakhyuḥ priyaḥ priyāyārhasi deva soḍhum — O Lord, please bear with/forgive (soḍhum — tumun of sah) me."
      ],
      [
        "शक्नोतीहैव यः <u>सोढु</u>ं प्राक्शरीरविमोक्षणात्। कामक्रोधोद्भवं वेगं स युक्तः स सुखी नरः॥",
        "I",
        "Śrīmad Bhagavad Gītā 5.23",
        "श्रीमद्भगवद्गीता ५.२३",
        "He who is able right here, before leaving the body, to withstand/endure (soḍhum) the surge of desire and anger is a true yogī and happy."
      ]
    ],
    [
      [
        "सहनम् / सहिष्णुता",
        "endurance / patience / tolerance"
      ],
      [
        "उत्साहः",
        "enthusiasm / spiritual energy / determination (ud + sah)"
      ],
      [
        "दुःसहः",
        "hard to endure / irresistible"
      ],
      [
        "सहः",
        "strength / power / winter month"
      ]
    ]
  ],
  [
    458,
    "रमु",
    1,
    "A",
    [
      [
        "मच्चित्ता मद्गतप्राणा बोधयन्तः परस्परम्। कथयन्तश्च मां नित्यं तुष्यन्ति च <u>रम</u>न्ति च॥",
        "I",
        "Śrīmad Bhagavad Gītā 10.9",
        "श्रीमद्भगवद्गीता १०.९",
        "Ever conversing about Me and enlightening one another, My devotees remain content and rejoice/delight (ramanti — Parasmaipada/Epic usage; standard 1A ramate)."
      ],
      [
        "<u>रामो</u> वि<u>रामो</u> वि<u>रतो</u> मार्गो नेयो नयोऽनयः।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Lord Viṣṇu is praised as Rāmaḥ (He in whom yogīs delight — ramante yogino 'smin), Virāmaḥ (the ultimate rest), and Virataḥ (detached from worldly enjoyment)."
      ]
    ],
    [
      [
        "रामः",
        "Śrī Rāma (He who delights all hearts)"
      ],
      [
        "रतिः",
        "deep spiritual delight / loving attachment"
      ],
      [
        "विरामः / विरतिः",
        "cessation / rest / detachment (vi + ram)"
      ],
      [
        "आरामः",
        "garden / place of spiritual delight"
      ]
    ]
  ],
  [
    459,
    "षदॢ",
    1,
    "P",
    [
      [
        "<u>सीद</u>न्ति मम गात्राणि मुखं च परिशुष्यति।",
        "I",
        "Śrīmad Bhagavad Gītā 1.29",
        "श्रीमद्भगवद्गीता १.२९",
        "My limbs give way/sink (sīdanti — from ṣad) and my mouth dries up."
      ],
      [
        "प्र<u>सादे</u> सर्वदुःखानां हानिरस्योपजायते।",
        "I",
        "Śrīmad Bhagavad Gītā 2.65",
        "श्रीमद्भगवद्गीता २.६५",
        "In that serene clarity/grace (prasāde — pra + sad), all sorrows come to an end."
      ],
      [
        "उपनि<u>षत्</u> (उप + नि + <u>षदॢ</u>)।",
        "S",
        "Upaniṣad Tradition",
        "उपनिषत्परम्परा",
        "Upaniṣad literally means sitting closely near the Guru to destroy ignorance and attain Brahman."
      ]
    ],
    [
      [
        "प्रसादः",
        "divine grace / serenity / sanctified food offering"
      ],
      [
        "उपनिषत्",
        "sacred Vedāntic scripture (upa + ni + sad)"
      ],
      [
        "विषादः",
        "dejection / despondency (Gītā Chapter 1)"
      ],
      [
        "सदः / संसद्",
        "sacred assembly / hall"
      ]
    ]
  ],
  [
    464,
    "रुह",
    1,
    "P",
    [
      [
        "आरुरुक्षोर्मुनेर्योगं कर्म कारणमुच्यते। योगारूढस्य तस्यैव शमः कारणमुच्यते॥",
        "I",
        "Śrīmad Bhagavad Gītā 6.3",
        "श्रीमद्भगवद्गीता ६.३",
        "For the sage wishing to ascend (ārurukṣoḥ — desiderative of ā + ruh) yoga, selfless action is the means; for one already ascended (yogārūḍhasya), serenity is the means."
      ],
      [
        "अधश्चोर्ध्वं प्र<u>सृता</u>स्तस्य शाखाः... <u>रोह</u>ति।",
        "I",
        "Śrīmad Bhagavad Gītā 15.1–2 (Context)",
        "श्रीमद्भगवद्गीता १५.१–२ (प्रसङ्गः)",
        "In Vedic and epic imagery, ārohati means ascends/mounts and virohati means sprouts/grows."
      ]
    ],
    [
      [
        "आरोहणम् / अवरोहणम्",
        "ascending / descending"
      ],
      [
        "योगारूढः",
        "firmly established on the summit of yoga"
      ],
      [
        "महीरुहः",
        "tree (that which grows from the earth)"
      ],
      [
        "रोहणम्",
        "rising / healing / growing"
      ]
    ]
  ],
  [
    467,
    "धावु",
    1,
    "U",
    [
      [
        "तद्<u>धाव</u>तोऽन्यानत्येति तिष्ठत्।",
        "S",
        "Īśāvāsya Upaniṣad 4",
        "ईशावास्योपनिषत् ४",
        "Though abiding motionless, the Supreme Self outstrips all others that run (dhāvataḥ)."
      ],
      [
        "वि<u>धौत</u>कल्मषाः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Dhāvu carries both meanings: 'to run swiftly' and 'to wash/cleanse' (vidhauta — washed clean of impurity)."
      ]
    ],
    [
      [
        "धावनम्",
        "running / cleansing, washing"
      ],
      [
        "धौतः",
        "washed / purified / bright"
      ],
      [
        "धावकः",
        "runner / messenger"
      ]
    ]
  ],
  [
    470,
    "टुयाचृ",
    1,
    "U",
    [
      [
        "न <u>याचे</u> राज्यं न च स्वर्गम्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Pure devotees do not beg (na yāce) for earthly kingdoms or heaven, seeking only unmotivated devotion."
      ],
      [
        "बलिं <u>याच</u>ते वसुधाम्।",
        "V",
        "Pāṇini Aṣṭādhyāyī 1.4.51",
        "पाणिनीय-अष्टाध्यायी १.४.५१",
        "Classical Pāṇinian example of a dvikarmaka (ditransitive) root: Lord Vāmana begs (yācate) King Bali for three paces of earth."
      ]
    ],
    [
      [
        "याचना / याच्ञा",
        "request / supplication / begging"
      ],
      [
        "याचकः",
        "supplicant / petitioner"
      ],
      [
        "अयाचितम्",
        "unsolicited / received without asking"
      ]
    ]
  ],
  [
    476,
    "खनु",
    1,
    "U",
    [
      [
        "यथा <u>खन</u>न् खनित्रेण नरो वार्यधिगच्छति।",
        "I",
        "Manu Smṛti / Epic Maxim",
        "स्मृतिप्रसङ्गः",
        "Just as a person digging (khanan) with a spade reaches underground water, so a diligent student attains knowledge from a guru."
      ],
      [
        "<u>खनि</u>ः सद्गुणानाम्।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Śrī Rāma is praised as a treasure-mine (khaniḥ — from khan) of all noble virtues."
      ]
    ],
    [
      [
        "खननम्",
        "digging / excavating"
      ],
      [
        "खनिः",
        "mine / rich source"
      ],
      [
        "खातम्",
        "dug / ditch / pond"
      ]
    ]
  ],
  [
    484,
    "गुहू",
    1,
    "U",
    [
      [
        "<u>गुहा</u>यां निहितं गह्वरेष्ठम्।",
        "S",
        "Kaṭha Upaniṣad 1.2.12",
        "कठोपनिषत् १.२.१२",
        "The ancient Supreme Self is seated hidden in the secret cave (guhāyām — from guh) of the heart."
      ],
      [
        "इति ते ज्ञानमाख्यातं <u>गुह्या</u>द्<u>गुह्य</u>तरं मया।",
        "I",
        "Śrīmad Bhagavad Gītā 18.63",
        "श्रीमद्भगवद्गीता १८.६३",
        "Thus I have declared to you knowledge more confidential (guhyāt guhyataram) than all secrets."
      ],
      [
        "गुहां प्रविष्टावात्मानौ हि तद्दर्शनात्।",
        "B",
        "1.2.11",
        "१.२.११",
        "The two entered into the cave of the heart (guhām — from guh) are the jīva and the Supreme Self."
      ]
    ],
    [
      [
        "गुहा",
        "cave / inner chamber of the heart"
      ],
      [
        "गुह्यम्",
        "secret / confidential spiritual truth"
      ],
      [
        "गूढः",
        "hidden / profound / esoteric"
      ]
    ]
  ],
  [
    491,
    "डुपचष्",
    1,
    "U",
    [
      [
        "भुञ्जते ते त्वघं पापा ये <u>पच</u>न्त्यात्मकारणात्।",
        "I",
        "Śrīmad Bhagavad Gītā 3.13",
        "श्रीमद्भगवद्गीता ३.१३",
        "Those selfish ones who cook (pacanti) solely for themselves partake only of sin."
      ],
      [
        "अहं वैश्वानरो भूत्वा... <u>पचा</u>म्यन्नं चतुर्विधम्।",
        "I",
        "Śrīmad Bhagavad Gītā 15.14",
        "श्रीमद्भगवद्गीता १५.१४",
        "Becoming the digestive fire Vaiśvānara within living beings, I digest/cook (pacāmi) the four kinds of food."
      ]
    ],
    [
      [
        "पाकः",
        "cooking / ripening / karmic fruition (vipāka)"
      ],
      [
        "पक्वः / अपक्वः",
        "ripe, mature / unripe, immature"
      ],
      [
        "पचनम्",
        "cooking / digestion"
      ]
    ]
  ],
  [
    493,
    "श्रिञ्",
    1,
    "U",
    [
      [
        "यदा सर्वे प्रमुच्यन्ते कामा येऽस्य हृदि <u>श्रि</u>ताः।",
        "S",
        "Kaṭha Upaniṣad 2.3.14",
        "कठोपनिषत् २.३.१४",
        "When all desires resting/lodged (śritāḥ — from śri) in the heart are cast away, the mortal becomes immortal."
      ],
      [
        "मां हि पार्थ व्यप<u>ाश्रि</u>त्य येऽपि स्युः पापयोनयः।",
        "I",
        "Śrīmad Bhagavad Gītā 9.32",
        "श्रीमद्भगवद्गीता ९.३२",
        "Taking complete shelter (vyapāśritya — vi + apa + ā + śri) in Me, O Pārtha, anyone attains the supreme goal."
      ],
      [
        "<u>श्री</u>मान् / <u>श्री</u>निवासः / <u>श्री</u>पतिः।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Śrī (Goddess Lakṣmī / auspicious splendor — derived from śri, she who resorts to Viṣṇu and in whom all take shelter) adorns the Lord's names."
      ]
    ],
    [
      [
        "आश्रयः",
        "shelter / refuge / support (ā + śri)"
      ],
      [
        "श्रीः",
        "Goddess Lakṣmī / divine grace, splendor, prosperity"
      ],
      [
        "आश्रमः",
        "hermitage / stage of life"
      ],
      [
        "श्रितः",
        "resorted to / sheltered in"
      ]
    ]
  ],
  [
    494,
    "रञ्ज",
    1,
    "U",
    [
      [
        "न <u>रज्य</u>ति विषयेषु।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "The enlightened sage does not become colored/attached (na rajyati) by worldly objects."
      ],
      [
        "<u>राग</u>द्वेषवियुक्तैस्तु विषयानिन्द्रियैश्चरन्।",
        "I",
        "Śrīmad Bhagavad Gītā 2.64",
        "श्रीमद्भगवद्गीता २.६४",
        "Moving among sense objects with senses free from attachment (rāga — from rañj) and aversion, the self-controlled person attains serenity."
      ]
    ],
    [
      [
        "रागः",
        "color / passionate attachment / classical melodic mode"
      ],
      [
        "अनुरागः",
        "deep loving devotion (anu + rañj)"
      ],
      [
        "वैराग्यम्",
        "dispassion / detachment (vi + rāga)"
      ],
      [
        "रञ्जनम्",
        "delighting / coloring"
      ]
    ]
  ],
  [
    495,
    "शप",
    1,
    "U",
    [
      [
        "सत्येन ते <u>शप</u>े।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "In the Rāmāyaṇa, śape (1st sg. Ātmanepada) is the solemn idiom for swearing an oath upon truth."
      ],
      [
        "मुनि<u>शाप</u>ात्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "In the Bhāgavatam, the sage's curse (śāpaḥ — from śap) often acts as a catalyst for divine līlā (as with Jaya and Vijaya, and Parīkṣit)."
      ]
    ],
    [
      [
        "शापः",
        "curse / imprecation"
      ],
      [
        "शपथः",
        "solemn oath / vow"
      ],
      [
        "अभिशापः",
        "severe curse / accusation"
      ]
    ]
  ],
  [
    498,
    "डुवप",
    1,
    "U",
    [
      [
        "क्षेत्रे बीजं <u>वप</u>न्ति।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "As one sows (vapati) the seed in the field, so does one reap the harvest of karma."
      ],
      [
        "<u>उप्त</u>ं बीजमिव।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Upta (samprasāraṇa past participle of vap) denotes a seed sown in fertile soil."
      ]
    ],
    [
      [
        "वपनम्",
        "sowing seed / shaving the head"
      ],
      [
        "उप्तः",
        "sown"
      ],
      [
        "वापः",
        "sowing / weaving"
      ]
    ]
  ],
  [
    499,
    "वह",
    1,
    "U",
    [
      [
        "अनन्याश्चिन्तयन्तो मां ये जनाः पर्युपासते। तेषां नित्याभियुक्तानां योगक्षेमं <u>वहा</u>म्यहम्॥",
        "I",
        "Śrīmad Bhagavad Gītā 9.22",
        "श्रीमद्भगवद्गीता ९.२२",
        "For those single-minded devotees who constantly meditate on Me, I personally carry/provide (vahāmi) what they lack and preserve what they have."
      ],
      [
        "वि<u>वाह</u>ः / प्र<u>वाह</u>ः।",
        "S",
        "Vedic & Dharmaśāstra Tradition",
        "वैदिकपरम्परा",
        "Pravāha (continuous stream) and vivāha (sacred marriage — leading the bride home) derive from vah."
      ]
    ],
    [
      [
        "वाहनम्",
        "vehicle / mount (e.g., Garuḍa)"
      ],
      [
        "प्रवाहः",
        "stream / continuous flow"
      ],
      [
        "विवाहः",
        "marriage (vi + vah)"
      ],
      [
        "वहनम्",
        "carrying / bearing / flowing"
      ]
    ]
  ],
  [
    500,
    "वेञ्",
    1,
    "U",
    [
      [
        "कस्मिन्नु खल्वाकाश ओतश्च प्र<u>ोत</u>श्चेति।",
        "S",
        "Bṛhadāraṇyaka Upaniṣad 3.8.7",
        "बृहदारण्यकोपनिषत् ३.८.७",
        "Gārgī asks: Across what is space woven like warp and woof (otaś ca protaś ca — ā/pra + ve + kta)?"
      ],
      [
        "मयि सर्वमिदं प्र<u>ोत</u>ं सूत्रे मणिगणा इव।",
        "I",
        "Śrīmad Bhagavad Gītā 7.7",
        "श्रीमद्भगवद्गीता ७.७",
        "All this universe is strung/woven (protam — pra + ve + kta) upon Me, like clusters of pearls on a thread."
      ]
    ],
    [
      [
        "ओतप्रोतः",
        "interwoven like warp and woof"
      ],
      [
        "वायनम्",
        "weaving"
      ],
      [
        "उतम्",
        "woven / sewn"
      ]
    ]
  ],
  [
    502,
    "ह्वेञ्",
    1,
    "U",
    [
      [
        "अहं त्वां <u>ह्वया</u>मि / आ<u>ह्वान</u>म्।",
        "S",
        "Vedic Ritual Tradition",
        "वैदिकपरम्परा",
        "Āhvāna (ā + hve) is the sacred invocation calling the Deity to be present in worship or yajña."
      ],
      [
        "<u>हूत</u>ः संक्रन्दनो युद्धे।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "A kṣatriya does not refuse when challenged/summoned (āhūtaḥ — ā + hve + kta) to righteous battle."
      ]
    ],
    [
      [
        "आह्वानम्",
        "invocation / calling / challenge"
      ],
      [
        "आहूतः",
        "summoned / invoked"
      ],
      [
        "आह्वयः",
        "name / appellation"
      ]
    ]
  ],
  [
    508,
    "वश",
    2,
    "P",
    [
      [
        "तस्येन्द्रियाणि <u>वश्या</u>नि सदश्वा इव सारथेः।",
        "S",
        "Kaṭha Upaniṣad 1.3.6",
        "कठोपनिषत् १.३.६",
        "For one with a disciplined mind, the senses remain under control (vaśyāni — from vaś) like well-trained horses."
      ],
      [
        "प्रकृतिं स्वामवष्टभ्य विसृजामि पुनः पुनः। भूतग्राममिमं कृत्स्नम<u>वश</u>ं प्रकृतेर्<u>वशा</u>त्॥",
        "I",
        "Śrīmad Bhagavad Gītā 9.8",
        "श्रीमद्भगवद्गीता ९.८",
        "Curving back on My own Prakṛti, I emit again and again this entire multitude of beings, helpless (avaśam) under the sway (vaśāt) of nature."
      ]
    ],
    [
      [
        "वशः",
        "control / will / mastery"
      ],
      [
        "वश्यः",
        "subdued / obedient / self-controlled"
      ],
      [
        "वशीकरणम्",
        "bringing under control"
      ]
    ]
  ],
  [
    511,
    "णु",
    2,
    "P",
    [
      [
        "तं <u>नौ</u>मि / सन्नु<u>त</u>ः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "In Bhāgavatam hymns, naumi ('I praise/extol') and nutaḥ ('praised by the Vedas and sages') recur frequently."
      ],
      [
        "विश्वं विष्णुर्<u>वषट्</u>कारः... <u>नुत</u>ः।",
        "I",
        "Stotra Tradition",
        "स्तोत्रपरम्परा",
        "Nuti (praise/eulogy, from ṇu) is a classical synonym for stuti."
      ]
    ],
    [
      [
        "नुतिः / सन्नुतिः",
        "praise / eulogy / hymn"
      ],
      [
        "नुतः",
        "praised / extolled"
      ]
    ]
  ],
  [
    521,
    "भा",
    2,
    "P",
    [
      [
        "न तत्र सूर्यो <u>भा</u>ति न चन्द्रतारकं... तमेव <u>भा</u>न्तमनु<u>भा</u>ति सर्वं तस्य भासा सर्वमिदं वि<u>भा</u>ति॥",
        "S",
        "Kaṭha Upaniṣad 2.2.15",
        "कठोपनिषत् २.२.१५",
        "There the sun does not shine (na bhāti), nor moon nor stars; everything shines after (anubhāti) Him who alone shines (bhāntam), and by His luster all this shines forth (vibhāti)."
      ],
      [
        "प्र<u>भा</u>स्मि शशिसूर्ययोः।",
        "I",
        "Śrīmad Bhagavad Gītā 7.8",
        "श्रीमद्भगवद्गीता ७.८",
        "I am the radiance (prabhā — pra + bhā) of the moon and the sun."
      ]
    ],
    [
      [
        "प्रभा",
        "radiance / light / splendor"
      ],
      [
        "प्रभावः",
        "majesty / power / influence"
      ],
      [
        "विभावः / अनुभवः",
        "manifestation / direct experience"
      ],
      [
        "भानुः",
        "the Sun / ray of light"
      ]
    ]
  ],
  [
    523,
    "वा",
    2,
    "P",
    [
      [
        "भयादस्याग्निस्तपति... भयादिन्द्रश्च <u>वायु</u>श्च मृत्युर्धावति पञ्चमः।",
        "S",
        "Kaṭha Upaniṣad 2.3.3",
        "कठोपनिषत् २.३.३",
        "Out of awe of the Supreme Lord, fire burns, the sun shines, and Indra, Wind (vāyuḥ — from vā), and Death perform their functions."
      ],
      [
        "यथा दीपो नि<u>वात</u>स्थो नेङ्गते सोपमा स्मृता।",
        "I",
        "Śrīmad Bhagavad Gītā 6.19",
        "श्रीमद्भगवद्गीता ६.१९",
        "As a lamp in a windless (nivāta — ni + vāta) place does not flicker, such is the simile for the yogī's controlled mind."
      ],
      [
        "निर्<u>वा</u>णं ब्रह्म संस्पृशन्।",
        "I",
        "Śrīmad Bhagavad Gītā 2.72",
        "श्रीमद्भगवद्गीता २.७२",
        "Abiding in this steady state at the end of life, one attains Brahma-nirvāṇa (complete extinction of worldly fever, from nir + vā)."
      ]
    ],
    [
      [
        "वायुः / वातः",
        "wind / vital air (prāṇa)"
      ],
      [
        "निर्वाणम्",
        "liberation / blowing out of worldly bondage (nir + vā)"
      ],
      [
        "निवातः",
        "windless / sheltered"
      ]
    ]
  ],
  [
    524,
    "ष्णा",
    2,
    "P",
    [
      [
        "<u>स्ना</u>तः शुचिः समाहितः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Bathed (snātaḥ), pure, and composed in mind, the devotee begins morning worship."
      ],
      [
        "<u>स्ना</u>तकः।",
        "S",
        "Taittirīya Upaniṣad 1.11 (Context)",
        "तैत्तिरीयोपनिषत् १.११ (प्रसङ्गः)",
        "A Snātaka is a Vedic graduate who has performed the ceremonial concluding bath (samāvartana-snāna) upon completing gurukula study."
      ]
    ],
    [
      [
        "स्नानम्",
        "sacred bath / ablution"
      ],
      [
        "स्नातकः",
        "Vedic graduate"
      ],
      [
        "स्नातः",
        "bathed / purified"
      ]
    ]
  ],
  [
    527,
    "पा",
    2,
    "P",
    [
      [
        "विश्वं <u>पा</u>ति स भगवान्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Unlike 1P pā ('to drink', pibati), 2P pā ('to protect', pāti) describes the Supreme Lord who protects and sustains the universe."
      ],
      [
        "गो<u>पा</u>लः / लोक<u>पा</u>लः / भूपालः।",
        "I",
        "Mahābhārata & Purāṇas",
        "महाभारतम् / पुराणानि",
        "Compounds ending in -pa or -pāla (such as Nṛpa, Gopāla, Bhūpa) derive from 2P pā ('to protect')."
      ]
    ],
    [
      [
        "पालः / गोपालः",
        "protector / Lord Kṛṣṇa, Protector of cows and senses"
      ],
      [
        "नृपः / भूपः",
        "king (protector of people/earth)"
      ],
      [
        "पाता",
        "protector / guardian"
      ]
    ]
  ],
  [
    531,
    "ख्या",
    2,
    "P",
    [
      [
        "इति ते ज्ञानम<u>ाख्या</u>तं गुह्याद्गुह्यतरं मया।",
        "I",
        "Śrīmad Bhagavad Gītā 18.63",
        "श्रीमद्भगवद्गीता १८.६३",
        "Thus has this most confidential wisdom been declared (ākhyātam — ā + khyā) to you by Me."
      ],
      [
        "<u>व्याख्या</u>नम् / सं<u>ख्या</u> / साङ्<u>ख्य</u>म्।",
        "I",
        "Śrīmad Bhagavad Gītā 2.39",
        "श्रीमद्भगवद्गीता २.३९",
        "Sāṅkhya (analytical discernment — sam + khyā) and Vyākhyā (detailed exposition — vi + ā + khyā) both derive from khyā."
      ]
    ],
    [
      [
        "आख्यानम्",
        "sacred narrative / episode"
      ],
      [
        "व्याख्या / व्याख्यानम्",
        "commentary / detailed explanation"
      ],
      [
        "ख्यातिः",
        "fame / renown / knowledge"
      ],
      [
        "साङ्ख्यम्",
        "philosophical discernment / enumeration (sam + khyā)"
      ]
    ]
  ],
  [
    533,
    "मा",
    2,
    "P",
    [
      [
        "तस्माच्छास्त्रं प्र<u>मा</u>णं ते कार्याकार्यव्यवस्थितौ।",
        "I",
        "Śrīmad Bhagavad Gītā 16.24",
        "श्रीमद्भगवद्गीता १६.२४",
        "Therefore let scripture be your valid authority/measure (pramāṇam — pra + mā) in determining what ought and ought not to be done."
      ],
      [
        "अप्र<u>मे</u>यात्मा विशिष्टः / प्र<u>मा</u>णं प्राणनिलयः।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Lord Viṣṇu is praised as Aprameyaḥ (immeasurable, beyond limited human calculation) and Pramāṇam (the ultimate standard of truth)."
      ]
    ],
    [
      [
        "प्रमाणम्",
        "valid means of knowledge / proof / scriptural authority"
      ],
      [
        "मानम् / परिमाणम्",
        "measure / standard / honor"
      ],
      [
        "प्रमेयः / अप्रमेयः",
        "knowable / immeasurable Supreme Lord"
      ],
      [
        "उपमा",
        "simile / comparison (upa + mā)"
      ]
    ]
  ],
  [
    536,
    "मृजूष्",
    2,
    "P",
    [
      [
        "चेतोदर्पण<u>मार्ज</u>नम्।",
        "P",
        "Śikṣāṣṭakam 1 (Vaiṣṇava Tradition)",
        "शिक्षाष्टकम् १",
        "Śrī Caitanya's famous opening phrase celebrates saṅkīrtana as ceto-darpaṇa-mārjanam — the cleansing (mārjanam — from mṛj) of the mirror of the heart."
      ],
      [
        "स<u>म्मार्ज</u>नम् / परि<u>मार्ज</u>नम्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Sammārjana (sweeping and purifying a temple) is praised as a deeply purifying limb of devotional service."
      ]
    ],
    [
      [
        "मार्जनम्",
        "cleansing / wiping / purification"
      ],
      [
        "मृष्टः / परिमृष्टः",
        "wiped clean / polished / pure"
      ],
      [
        "अपामार्गः",
        "sacred cleansing herb"
      ]
    ]
  ],
  [
    538,
    "रुदिर्",
    2,
    "P",
    [
      [
        "शोकसन्तप्तहृदयो <u>रोदि</u>ति।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Overwhelmed by separation from Śrī Rāma, the citizens of Ayodhyā wept (rudanti / arodīt)."
      ],
      [
        "<u>रुद</u>न्तो देवकीपुत्रं सस्मरुः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Weeping (rudantaḥ) in intense longing, devotees call upon the Supreme Lord."
      ]
    ],
    [
      [
        "रोदनम् / रुदितम्",
        "weeping / lamentation"
      ],
      [
        "रुद्रः",
        "Lord Śiva (Vedic etymology linked to rud)"
      ]
    ]
  ],
  [
    539,
    "ञिष्वप",
    2,
    "P",
    [
      [
        "या निशा सर्वभूतानां तस्यां जागर्ति संयमी। यस्यां जाग्रति भूतानि सा निशा पश्यतो मुनेः... (<u>स्वप</u>न्)",
        "I",
        "Śrīmad Bhagavad Gītā 5.8",
        "श्रीमद्भगवद्गीता ५.८",
        "Even while walking, sleeping (svapan — śatṛ of svap), or breathing, the knower of truth remains detached from bodily identification."
      ],
      [
        "<u>स्वप्न</u>ावबोधस्य / सु<u>षु</u>प्तिः।",
        "B",
        "3.2.1–7",
        "३.२.१–७",
        "Brahma Sūtra 3.2 analyzes the states of dreaming (svapna) and deep sleep (suṣupti — su + svap + ktin) to reveal the Soul's true nature."
      ]
    ],
    [
      [
        "स्वप्नः",
        "sleep / dream"
      ],
      [
        "सुषुप्तिः",
        "dreamless deep sleep (su + svap)"
      ],
      [
        "सुप्तः",
        "asleep / dormant"
      ]
    ]
  ],
  [
    540,
    "श्वस",
    2,
    "P",
    [
      [
        "पश्यन् शृण्वन् स्पृशन् जिघ्रन्नश्नन् गच्छन् स्वपन् <u>श्वस</u>न्।",
        "I",
        "Śrīmad Bhagavad Gītā 5.8",
        "श्रीमद्भगवद्गीता ५.८",
        "Seeing, hearing, touching, smelling, eating, walking, sleeping, and breathing (śvasan) — the yogī sees all these as functions of the senses."
      ],
      [
        "वि<u>श्वास</u>ः / आ<u>श्वास</u>ः।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Viśvāsa (deep trust/confidence — literally breathing freely without fear) and āśvāsa (comfort/solace) come from śvas."
      ]
    ],
    [
      [
        "श्वासः / निश्वासः",
        "breath / inhalation / exhalation"
      ],
      [
        "विश्वासः",
        "trust / confidence / faith (vi + śvas)"
      ],
      [
        "आश्वासनम्",
        "consolation / reassurance (ā + śvas)"
      ]
    ]
  ],
  [
    543,
    "जागृ",
    2,
    "P",
    [
      [
        "उत्तिष्ठत <u>जाग्र</u>त प्राप्य वरान्निबोधत।",
        "S",
        "Kaṭha Upaniṣad 1.3.14",
        "कठोपनिषत् १.३.१४",
        "Arise, awake (jāgrata — Loṭ of jāgṛ), and approaching great teachers, realize the Self."
      ],
      [
        "या निशा सर्वभूतानां तस्यां <u>जागर्ति</u> संयमी।",
        "I",
        "Śrīmad Bhagavad Gītā 2.69",
        "श्रीमद्भगवद्गीता २.६९",
        "In what is night for all ordinary beings, the self-controlled sage stays awake (jāgarti)."
      ]
    ],
    [
      [
        "जागरणम्",
        "waking / spiritual vigilance / night vigil"
      ],
      [
        "जाग्रत्",
        "waking state of consciousness"
      ],
      [
        "जागरूकः",
        "alert / watchful / vigilant"
      ]
    ]
  ],
  [
    546,
    "शासु",
    2,
    "P",
    [
      [
        "एतस्य वा अक्षरस्य प्र<u>शास</u>ने गार्गि सूर्याचन्द्रमसौ विधृतौ तिष्ठतः।",
        "S",
        "Bṛhadāraṇyaka Upaniṣad 3.8.9",
        "बृहदारण्यकोपनिषत् ३.८.९",
        "Under the sovereign command/governance (praśāsane) of this Imperishable Brahman, the sun and moon stay in their orbits."
      ],
      [
        "<u>शिष्य</u>स्तेऽहं <u>शाधि</u> मां त्वां प्रपन्नम्।",
        "I",
        "Śrīmad Bhagavad Gītā 2.7",
        "श्रीमद्भगवद्गीता २.७",
        "I am Your disciple (śiṣyaḥ — śās + kyap); instruct/govern (śādhi — Loṭ 2nd sg. of śās) me who have surrendered unto You."
      ],
      [
        "<u>शास्त्र</u>योनित्वात्।",
        "B",
        "1.1.3",
        "१.१.३",
        "Brahman is the source of the Vedas—and is known solely through scripture (śāstra — from śās, that which instructs and protects)."
      ]
    ],
    [
      [
        "शास्त्रम्",
        "sacred scripture / authoritative treatise (e.g., Śāstrasvam)"
      ],
      [
        "शिष्यः",
        "disciple / student (one to be instructed)"
      ],
      [
        "शासनम् / अनुशासनम्",
        "governance / command / spiritual discipline"
      ],
      [
        "शास्ता",
        "Ruler / Lawgiver / Preceptor"
      ]
    ]
  ],
  [
    547,
    "चक्षिङ्",
    2,
    "A",
    [
      [
        "<u>चक्षु</u>षा मनसा वाचा कर्मणा च चतुर्विधम्।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Cakṣus (the eye / faculty of sight) derives from cakṣ ('to see/speak clearly')."
      ],
      [
        "आ<u>चक्ष</u>ते / सं<u>चक्ष</u>ते।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "The sages declare/expound (ācakṣate) the glories of the Lord."
      ]
    ],
    [
      [
        "चक्षुः",
        "eye / vision / insight"
      ],
      [
        "आचक्षाणः",
        "narrating / declaring"
      ],
      [
        "चक्षुष्मान्",
        "endowed with sight / discerning"
      ]
    ]
  ],
  [
    548,
    "ईर",
    2,
    "A",
    [
      [
        "वेदान्तवाक्यैर्<u>ईरि</u>तम् / प्र<u>ेर</u>णा।",
        "S",
        "Kena Upaniṣad 1.1",
        "केनोपनिषत् १.१",
        "By whom impelled/directed (iṣita / prerita — pra + īr) does the mind alight upon its objects?"
      ],
      [
        "समी<u>र</u>णः / उद<u>ीर</u>यति।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Samīraṇa (the gentle breeze, sam + īr) and udīrayati (utters/raises up) come from īr."
      ]
    ],
    [
      [
        "प्रेरणा",
        "inspiration / impulsion (pra + īr)"
      ],
      [
        "समीरः / समीरणः",
        "wind / breeze"
      ],
      [
        "उदीरणम्",
        "uttering / pronouncing"
      ]
    ]
  ],
  [
    552,
    "आङ्+शासु",
    2,
    "A",
    [
      [
        "आ<u>शी</u>र्वादः / आ<u>शा</u>स्ते।",
        "S",
        "Vedic Benediction Tradition",
        "वैदिकपरम्परा",
        "With the prefix āṅ, śāsu becomes Ātmanepada (āśāste) meaning 'to wish well, bless, or hope for'."
      ],
      [
        "निरा<u>शी</u>र्यतचित्तात्मा त्यक्तसर्वपरिग्रहः।",
        "I",
        "Śrīmad Bhagavad Gītā 4.21",
        "श्रीमद्भगवद्गीता ४.२१",
        "Free from worldly expectation (nirāśīḥ — nir + āśis), with mind and self controlled, performing bare bodily action, one incurs no sin."
      ]
    ],
    [
      [
        "आशीः / आशीर्वादः",
        "blessing / benediction"
      ],
      [
        "आशा",
        "hope / expectation"
      ],
      [
        "निराशीः",
        "free from selfish expectation"
      ]
    ]
  ],
  [
    553,
    "वस",
    2,
    "A",
    [
      [
        "<u>वासा</u>ंसि जीर्णानि यथा विहाय नवानि गृह्णाति नरोऽपराणि।",
        "I",
        "Śrīmad Bhagavad Gītā 2.22",
        "श्रीमद्भगवद्गीता २.२२",
        "Just as a person casts off worn-out garments (vāsāṁsi — from 2A vas, 'to wear') and puts on new ones, so does the soul take on a new body."
      ],
      [
        "पीत<u>वास</u>ाः / दिव्यमाल्याम्बरधरः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Lord Kṛṣṇa is celebrated as Pītavāsāḥ — clad in radiant yellow silk garments (vāsas)."
      ]
    ],
    [
      [
        "वस्त्रम् / वसनम्",
        "garment / cloth / attire"
      ],
      [
        "वासः",
        "raiment / clothing (neuter vāsas, distinct from masculine vāsaḥ 'dwelling')"
      ],
      [
        "पीतवासाः",
        "Lord Viṣṇu/Kṛṣṇa clad in golden yellow silk"
      ]
    ]
  ],
  [
    561,
    "शीङ्",
    2,
    "A",
    [
      [
        "आसीनो दूरं व्रजति <u>शया</u>नो याति सर्वतः।",
        "S",
        "Kaṭha Upaniṣad 1.2.21",
        "कठोपनिषत् १.२.२१",
        "Though seated, the Supreme travels far; though reclining/resting (śayānaḥ — śānac of śīṅ), He goes everywhere."
      ],
      [
        "शेष<u>शायी</u> / क्षीराब्धि<u>शायी</u>।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Lord Viṣṇu is revered as Śeṣaśāyī — He who reclines (śete) upon the cosmic serpent Ananta Śeṣa in the Ocean of Milk."
      ]
    ],
    [
      [
        "शयनम् / शय्या",
        "reclining / sleep / couch"
      ],
      [
        "आशयः",
        "abode / repository / hidden intention (ā + śī)"
      ],
      [
        "संशयः",
        "doubt / uncertainty (sam + śī)"
      ],
      [
        "निश्चयः",
        "firm conviction"
      ]
    ]
  ],
  [
    564,
    "द्विष",
    2,
    "U",
    [
      [
        "अ<u>द्वेष्टा</u> सर्वभूतानां मैत्रः करुण एव च।",
        "I",
        "Śrīmad Bhagavad Gītā 12.13",
        "श्रीमद्भगवद्गीता १२.१३",
        "One who bears hatred (adveṣṭā — na + dveṣṭṛ) toward no living being, and is friendly and compassionate, is dear to Me."
      ],
      [
        "न <u>द्वेष्टि</u> सम्प्रवृत्तानि न निवृत्तानि काङ्क्षति।",
        "I",
        "Śrīmad Bhagavad Gītā 14.22",
        "श्रीमद्भगवद्गीता १४.२२",
        "He who neither hates (na dveṣṭi) illumination, activity, or delusion when they appear, nor craves them when absent, has transcended the guṇas."
      ]
    ],
    [
      [
        "द्वेषः",
        "aversion / hatred / hostility"
      ],
      [
        "द्वेष्टा",
        "hater / enemy"
      ],
      [
        "अद्वेष्टा",
        "free from malice toward all beings"
      ]
    ]
  ],
  [
    565,
    "दुह",
    2,
    "U",
    [
      [
        "सर्वोपनिषदो गावो <u>दोग्धा</u> गोपालनन्दनः। पार्थो वत्सः सुधीर्भोक्ता <u>दुग्ध</u>ं गीतामृतं महत्॥",
        "I",
        "Gītā Dhyānam 4",
        "गीताध्यानम् ४",
        "All the Upaniṣads are the cows, the Milker (dogdhā — from duh) is Śrī Kṛṣṇa, Arjuna is the calf, the wise are the drinkers, and the supreme nectar of the Gītā is the milk (dugdham)."
      ],
      [
        "गां <u>दोग्धि</u> पयः।",
        "V",
        "Pāṇini Aṣṭādhyāyī 1.4.51",
        "पाणिनीय-अष्टाध्यायी १.४.५१",
        "The primary Pāṇinian exemplar of a dvikarmaka (ditransitive) root: he milks (dogdhi) the cow for milk."
      ]
    ],
    [
      [
        "दुग्धम्",
        "milk (that which is milked)"
      ],
      [
        "दोहनम्",
        "milking / extracting essence"
      ],
      [
        "कामधुक्",
        "wish-fulfilling cow (Kāmadhenu — Gītā 10.28)"
      ]
    ]
  ],
  [
    567,
    "लिह",
    2,
    "U",
    [
      [
        "<u>लेलिह्य</u>से ग्रसमानः समन्ताल्लोकान्समग्रान्वदनैर्ज्वलद्भिः।",
        "I",
        "Śrīmad Bhagavad Gītā 11.30",
        "श्रीमद्भगवद्गीता ११.३०",
        "Devouring all the worlds on every side with Your blazing mouths, You repeatedly lick/lap (lelihyase — intensive yaṅ of lih) them up."
      ],
      [
        "<u>लेह्य</u>ं चोष्यं पेयं भक्ष्यम्।",
        "I",
        "Śrīmad Bhagavad Gītā 15.14 (Tradition)",
        "श्रीमद्भगवद्गीता १५.१४ (परम्परा)",
        "The four traditional types of food include lehya (foods to be licked/relished, from lih)."
      ]
    ],
    [
      [
        "लेहनम् / लेह्यम्",
        "licking / soft nectarous food"
      ],
      [
        "अवलेहः",
        "herbal confection / electuary"
      ]
    ]
  ],
  [
    569,
    "ष्टुञ्",
    2,
    "U",
    [
      [
        "<u>स्तुव</u>न्ति त्वां <u>स्तुति</u>भिः पुष्कलाभिः।",
        "I",
        "Śrīmad Bhagavad Gītā 11.21",
        "श्रीमद्भगवद्गीता ११.२१",
        "Bands of great sages and siddhas cry 'Svasti!' and praise (stuvanti) You with resounding hymns (stutibhiḥ)."
      ],
      [
        "<u>स्तव्य</u>ः <u>स्तव</u>प्रियः <u>स्तोत्र</u>ं <u>स्तुति</u>ः <u>स्तोता</u> रणप्रियः।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Lord Viṣṇu is praised as Stavyaḥ (the One worthy of praise), Stavapriyaḥ (delighting in hymns), Stotram (the hymn itself), Stutiḥ (the act of praise), and Stotā (the singer of praise)."
      ]
    ],
    [
      [
        "स्तुतिः / स्तवः",
        "praise / eulogy / devotional hymn"
      ],
      [
        "स्तोत्रम्",
        "sacred hymn of praise"
      ],
      [
        "प्रस्तावः",
        "introduction / occasion / topic (pra + stu)"
      ]
    ]
  ],
  [
    570,
    "ब्रूञ्",
    2,
    "U",
    [
      [
        "यदिच्छन्तो ब्रह्मचर्यं चरन्ति तत्ते पदं सङ्ग्रहेण <u>ब्रवी</u>मि। ओमित्येतत्॥",
        "S",
        "Kaṭha Upaniṣad 1.2.15",
        "कठोपनिषत् १.२.१५",
        "That goal desiring which seekers practice brahmacarya, I declare (bravīmi) to you in brief: it is Oṁ."
      ],
      [
        "यच्छ्रेयः स्यान्निश्चितं <u>ब्रू</u>हि तन्मे।",
        "I",
        "Śrīmad Bhagavad Gītā 2.7",
        "श्रीमद्भगवद्गीता २.७",
        "Tell (brūhi — Loṭ 2nd sg. of brū) me decisively what is truly best for me."
      ]
    ],
    [
      [
        "अब्रवीत्",
        "he spoke (classic epic narrative verb)"
      ],
      [
        "ब्रुवाणः",
        "speaking / professing"
      ],
      [
        "वचनम्",
        "substituted by vac in ārdhadhātuka (Pāṇini 2.4.53)"
      ]
    ]
  ],
  [
    571,
    "हु",
    3,
    "P",
    [
      [
        "यत्करोषि यदश्नासि यज्<u>जुहो</u>षि ददासि यत्।",
        "I",
        "Śrīmad Bhagavad Gītā 9.27",
        "श्रीमद्भगवद्गीता ९.२७",
        "Whatever you do, eat, offer into the sacred fire (juhoṣi — Laṭ 2nd sg. of hu), or give away—offer it unto Me."
      ],
      [
        "ब्रह्मार्पणं ब्रह्म <u>हवि</u>र्ब्रह्माग्नौ ब्रह्मणा <u>हुत</u>म्।",
        "I",
        "Śrīmad Bhagavad Gītā 4.24",
        "श्रीमद्भगवद्गीता ४.२४",
        "Brahman is the offering, Brahman is the oblation (haviḥ), offered (hutam) by Brahman into the fire of Brahman."
      ]
    ],
    [
      [
        "होमः / हवनम्",
        "Vedic fire sacrifice"
      ],
      [
        "आहुतिः",
        "sacred oblation poured into fire (ā + hu)"
      ],
      [
        "हविः",
        "sacrificial offering / ghee"
      ],
      [
        "होता",
        "Ṛgvedic officiating priest"
      ]
    ]
  ],
  [
    572,
    "ञिभी",
    3,
    "P",
    [
      [
        "आनन्दं ब्रह्मणो विद्वान् न <u>बिभे</u>ति कुतश्चन।",
        "S",
        "Taittirīya Upaniṣad 2.4.1",
        "तैत्तिरीयोपनिषत् २.४.१",
        "One who realizes the bliss of Brahman does not fear (na bibheti) anything at all."
      ],
      [
        "अ<u>भय</u>ं सत्त्वसंशुद्धिर्ज्ञानयोगव्यवस्थितिः।",
        "I",
        "Śrīmad Bhagavad Gītā 16.1",
        "श्रीमद्भगवद्गीता १६.१",
        "Fearlessness (abhayam — na + bhaya from bhī) stands first among the twenty-six divine virtues."
      ]
    ],
    [
      [
        "भयम् / भीतिः",
        "fear / dread / apprehension"
      ],
      [
        "अभयम्",
        "fearlessness / divine protection"
      ],
      [
        "भीमः / भयानकः",
        "formidable / awesome"
      ],
      [
        "भीरुः",
        "timid / fearful"
      ]
    ]
  ],
  [
    573,
    "ह्री",
    3,
    "P",
    [
      [
        "श्रिया देयम्। <u>ह्रिया</u> देयम्।",
        "S",
        "Taittirīya Upaniṣad 1.11.3",
        "तैत्तिरीयोपनिषत् १.११.३",
        "Charity should be given generously and with modesty/humility (hriyā — instrumental of hrī)."
      ],
      [
        "दया भूतेष्वलोलुप्त्वं मार्दवं <u>ह्री</u>रचापलम्।",
        "I",
        "Śrīmad Bhagavad Gītā 16.2",
        "श्रीमद्भगवद्गीता १६.२",
        "Compassion, non-covetousness, gentleness, and sacred modesty/shame of wrongdoing (hrīḥ) are divine qualities."
      ]
    ],
    [
      [
        "ह्रीः",
        "modesty / moral conscience / humility"
      ],
      [
        "ह्रीमान्",
        "modest / conscientious"
      ]
    ]
  ],
  [
    576,
    "ओहाक्",
    3,
    "P",
    [
      [
        "बुद्धियुक्तो <u>जहा</u>तीह उभे सुकृतदुष्कृते।",
        "I",
        "Śrīmad Bhagavad Gītā 2.50",
        "श्रीमद्भगवद्गीता २.५०",
        "United with steady wisdom, one casts off (jahāti) right here both karmic merit and demerit."
      ],
      [
        "प्र<u>जहा</u>ति यदा कामान्सर्वान्पार्थ मनोगतान्।",
        "I",
        "Śrīmad Bhagavad Gītā 2.55",
        "श्रीमद्भगवद्गीता २.५५",
        "When a person completely relinquishes (prajahāti — pra + hā) all selfish desires of the mind, O Pārtha, they are called steady in wisdom."
      ],
      [
        "वि<u>हा</u>य कामान्यः सर्वान्पुमांश्चरति निःस्पृहः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.71",
        "श्रीमद्भगवद्गीता २.७१",
        "Having forsaken (vihāya — vi + hā + lyap) all cravings, one attains supreme peace."
      ]
    ],
    [
      [
        "हानिः",
        "abandonment / loss / cessation (Gītā 2.65)"
      ],
      [
        "हीनः",
        "devoid of / bereft / inferior"
      ],
      [
        "प्रहाणम्",
        "complete relinquishment"
      ]
    ]
  ],
  [
    581,
    "विजिर्",
    3,
    "U",
    [
      [
        "वि<u>विक्त</u>सेवी लघ्वाशी यतवाक्कायमानसः।",
        "I",
        "Śrīmad Bhagavad Gītā 18.52",
        "श्रीमद्भगवद्गीता १८.५२",
        "Resorting to solitude (vivikta — vi + vic, separated/pure place), eating lightly, and controlling speech, body, and mind, one becomes fit for Brahman."
      ],
      [
        "वि<u>वेक</u>ः / वि<u>वेच</u>नम्।",
        "B",
        "Brahma Sūtra Bhāṣya Tradition",
        "ब्रह्मसूत्रभाष्यम्",
        "Viveka (discriminative wisdom separating the eternal from the transient — vi + vic) is the first qualification for Vedāntic inquiry."
      ]
    ],
    [
      [
        "विवेकः",
        "spiritual discrimination / discernment"
      ],
      [
        "विविक्तः",
        "solitary / pure / distinct"
      ],
      [
        "विवेचनम्",
        "critical analysis / discernment"
      ]
    ]
  ],
  [
    582,
    "विषॢ",
    3,
    "U",
    [
      [
        "<u>विष्णु</u>ः (वेवेष्टि व्याप्नोति विश्वमिति <u>विष्णु</u>ः)।",
        "P",
        "Viṣṇu Purāṇa 3.1.45",
        "विष्णुपुराणम् ३.१.४५",
        "Viṣṇu (from viṣlṛ vyāptau) means the All-Pervading Supreme Lord who permeates the entire cosmos."
      ],
      [
        "तद्<u>विष्णो</u>ः परमं पदम्।",
        "S",
        "Kaṭha Upaniṣad 1.3.9",
        "कठोपनिषत् १.३.९",
        "The wise seeker reaches the end of the journey—that supreme abode of the All-Pervading Lord Viṣṇu."
      ]
    ],
    [
      [
        "विष्णुः",
        "Lord Viṣṇu (the All-Pervading Supreme Being)"
      ],
      [
        "विषम्",
        "poison (that which pervades quickly)"
      ],
      [
        "परिवेषणम्",
        "serving food / surrounding"
      ]
    ]
  ],
  [
    588,
    "दिवु",
    4,
    "P",
    [
      [
        "द्यौः / <u>देव</u>ः / <u>दिव्य</u>म्।",
        "S",
        "Vedic Tradition",
        "वैदिकपरम्परा",
        "Deva (luminous divine being), Divya (transcendental/celestial), and Dyauḥ (heaven) all trace to div ('to shine, sport')."
      ],
      [
        "जन्म कर्म च मे <u>दिव्य</u>मेवं यो वेत्ति तत्त्वतः।",
        "I",
        "Śrīmad Bhagavad Gītā 4.9",
        "श्रीमद्भगवद्गीता ४.९",
        "Whoever truly knows My transcendental/divine (divyam) birth and deeds is never born again."
      ]
    ],
    [
      [
        "देवः / देवता",
        "God / luminous celestial being"
      ],
      [
        "दिव्यम्",
        "divine / transcendental / celestial"
      ],
      [
        "दिवसः / दिनम्",
        "day (time of light)"
      ],
      [
        "द्यूतम्",
        "game of dice / gambling (Gītā 10.36)"
      ]
    ]
  ],
  [
    592,
    "नृती",
    4,
    "P",
    [
      [
        "<u>नृत्य</u>न्ति गायन्ति च भक्तवृन्दाः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Overwhelmed with spiritual ecstasy in saṅkīrtana, devotees sing and dance (nṛtyanti) in joy."
      ],
      [
        "ताण्डव<u>नृत्य</u>म् / रास<u>नृत्य</u>म्।",
        "P",
        "Śrīmad Bhāgavatam 10.33",
        "श्रीमद्भागवतम् १०.३३",
        "The Rāsa-līlā celebrates the divine dance (nṛtyam) of Śrī Kṛṣṇa with the Gopīs of Vṛndāvana."
      ]
    ],
    [
      [
        "नृत्यम्",
        "dance"
      ],
      [
        "नर्तकः / नर्तकी",
        "dancer"
      ],
      [
        "नर्तनम्",
        "dancing / rhythmic movement"
      ]
    ]
  ],
  [
    593,
    "त्रसी",
    4,
    "P",
    [
      [
        "<u>त्रस</u>न्ति सर्वेऽपि लोकपालाः।",
        "I",
        "Śrīmad Bhagavad Gītā 11.36 (Context)",
        "श्रीमद्भगवद्गीता ११.३६ (प्रसङ्गः)",
        "At the sight of the Lord's awesome cosmic form, demons flee in terror (trastāḥ / bhītāḥ)."
      ],
      [
        "सन्<u>त्रास</u>ः / अ<u>त्रस्त</u>ः।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Trāsa (trembling fear) and atrasta (undaunted, fearless) are frequent epic forms from tras."
      ]
    ],
    [
      [
        "त्रासः / सन्त्रासः",
        "terror / trembling fear / alarm"
      ],
      [
        "त्रस्तः",
        "frightened / terrified"
      ]
    ]
  ],
  [
    736,
    "क्षिप",
    6,
    "U",
    [
      [
        "तानहं द्विषतः क्रूरान्संसारेषु नराधमान्। <u>क्षिपा</u>म्यजस्रमशुभानासुरीष्वेव योनिषु॥",
        "I",
        "Śrīmad Bhagavad Gītā 16.19",
        "श्रीमद्भगवद्गीता १६.१९",
        "Those malicious and cruel haters I perpetually cast (kṣipāmi) into demoniac wombs in the cycle of saṁsāra."
      ],
      [
        "विक्षेपः / आक्षेपः / संक्षेपः।",
        "V",
        "Vedānta & Vyākaraṇa Tradition",
        "वेदान्तव्याकरणपरम्परा",
        "Vikṣepa (mental projection/distraction), ākṣepa (objection), and saṅkṣepa (concise summary) all derive from kṣip."
      ]
    ],
    [
      [
        "क्षेपः / विक्षेपः",
        "throwing / mental distraction, projection"
      ],
      [
        "संक्षेपः",
        "concise summary / brevity (sam + kṣip)"
      ],
      [
        "आक्षेपः",
        "objection / criticism / insinuation"
      ]
    ]
  ],
  [
    597,
    "पुष्प",
    4,
    "P",
    [
      [
        "पत्रं <u>पुष्प</u>ं फलं तोयं यो मे भक्त्या प्रयच्छति।",
        "I",
        "Śrīmad Bhagavad Gītā 9.26",
        "श्रीमद्भगवद्गीता ९.२६",
        "Whoever offers Me with devotion a leaf, a flower (puṣpam), a fruit, or water—that loving offering I gladly accept."
      ],
      [
        "यामिमां <u>पुष्पि</u>तां वाचं प्रवदन्त्यविपश्चितः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.42",
        "श्रीमद्भगवद्गीता २.४२",
        "The undiscerning utter flowery (puṣpitām — blossoming with attractive promises) words attached to heavenly rewards."
      ]
    ],
    [
      [
        "पुष्पम्",
        "flower / blossom"
      ],
      [
        "पुष्पितः",
        "in full bloom / flowery"
      ]
    ]
  ],
  [
    604,
    "जॄष्",
    4,
    "P",
    [
      [
        "वासांसि <u>जीर्णा</u>नि यथा विहाय नवानि गृह्णाति नरोऽपराणि।",
        "I",
        "Śrīmad Bhagavad Gītā 2.22",
        "श्रीमद्भगवद्गीता २.२२",
        "Just as a person discards worn-out/aged (jīrṇāni — jṝ + kta) garments and puts on new ones."
      ],
      [
        "जन्ममृत्यु<u>जरा</u>व्याधिदुःखदोषानुदर्शनम्।",
        "I",
        "Śrīmad Bhagavad Gītā 13.9",
        "श्रीमद्भगवद्गीता १३.९",
        "True knowledge includes perceiving the inherent sorrow of birth, death, old age (jarā — from jṝ), and disease."
      ]
    ],
    [
      [
        "जरा",
        "old age / decay"
      ],
      [
        "जीर्णः",
        "worn out / aged / digested"
      ],
      [
        "अजरः",
        "ageless / eternally youthful (the Ātman / Lord)"
      ]
    ]
  ],
  [
    609,
    "राध",
    4,
    "P",
    [
      [
        "आ<u>राध</u>नं सर्वेषां विष्णोरा<u>राध</u>नं परम्।",
        "P",
        "Padma Purāṇa",
        "पद्मपुराणम्",
        "Of all forms of worship, the propitiation/worship (ārādhanam — ā + rādh) of Lord Viṣṇu is supreme."
      ],
      [
        "अ<u>पराध</u>ः / आ<u>राध्या</u>।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Ārādhanā (pleasing/worshipping the Lord) and aparādha (offense — missing the mark of pleasing) both derive from rādh."
      ]
    ],
    [
      [
        "आराधना / आराधनम्",
        "devotional worship / propitiation"
      ],
      [
        "राधा",
        "Śrīmatī Rādhārāṇī (the supreme worshipper of Śrī Kṛṣṇa)"
      ],
      [
        "अपराधः",
        "offense / transgression (apa + rādh)"
      ]
    ]
  ],
  [
    610,
    "साध",
    4,
    "P",
    [
      [
        "परित्राणाय <u>साधू</u>नां विनाशाय च दुष्कृताम्।",
        "I",
        "Śrīmad Bhagavad Gītā 4.8",
        "श्रीमद्भगवद्गीता ४.८",
        "For the deliverance of the saintly (sādhūnām — from sādh, those who accomplish righteousness) and destruction of evil, I appear."
      ],
      [
        "<u>साध</u>नम् / <u>साध्य</u>म्।",
        "B",
        "Brahma Sūtra Adhyāya 3 (Sādhanādhyāya)",
        "ब्रह्मसूत्रम् · तृतीयोऽध्यायः",
        "The entire third chapter of the Brahma Sūtra is dedicated to Sādhana (spiritual means of accomplishment, from sādh)."
      ]
    ],
    [
      [
        "साधुः",
        "saintly person / virtuous / well done!"
      ],
      [
        "साधनम् / साधना",
        "spiritual practice / means / instrument"
      ],
      [
        "साध्यम्",
        "goal to be accomplished / feasible"
      ]
    ]
  ],
  [
    613,
    "व्यध",
    4,
    "P",
    [
      [
        "अ<u>विद्ध</u>ः / शोक<u>विद्ध</u>ः।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "In epic poetry, viddha (vyadh + kta) means pierced by arrows or by grief."
      ],
      [
        "व्या<u>धि</u>ः (जन्ममृत्युजरा<u>व्याधि</u>दुःखदोषानुदर्शनम्)।",
        "I",
        "Śrīmad Bhagavad Gītā 13.9",
        "श्रीमद्भगवद्गीता १३.९",
        "Vyādhi (physical disease — vi + ā + dhā/vyadh) pierces and afflicts the body."
      ]
    ],
    [
      [
        "वेधः / वेधनम्",
        "piercing / penetrating"
      ],
      [
        "विद्धः",
        "pierced / struck"
      ],
      [
        "व्याधः",
        "hunter"
      ]
    ]
  ],
  [
    616,
    "शुष",
    4,
    "P",
    [
      [
        "सीदन्ति मम गात्राणि मुखं च परि<u>शुष्य</u>ति।",
        "I",
        "Śrīmad Bhagavad Gītā 1.29",
        "श्रीमद्भगवद्गीता १.२९",
        "My limbs give way and my mouth completely dries up (pariśuṣyati)."
      ],
      [
        "न चैनं क्लेदयन्त्यापो न <u>शोष</u>यति मारुतः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.23",
        "श्रीमद्भगवद्गीता २.२३",
        "Water cannot wet this Ātman, nor can wind dry it up (na śoṣayati — causative of śuṣ)."
      ]
    ],
    [
      [
        "शुष्कः",
        "dry / withered / barren"
      ],
      [
        "शोषणम्",
        "drying up / parching / absorbing"
      ]
    ]
  ],
  [
    617,
    "दुष",
    4,
    "P",
    [
      [
        "अधर्माभिभवात्कृष्ण प्र<u>दुष्य</u>न्ति कुलस्त्रियः।",
        "I",
        "Śrīmad Bhagavad Gītā 1.41",
        "श्रीमद्भगवद्गीता १.४१",
        "When adharma prevails, O Kṛṣṇa, family traditions become corrupted (praduṣyanti)."
      ],
      [
        "सहजं कर्म कौन्तेय स<u>दोष</u>मपि न त्यजेत्।",
        "I",
        "Śrīmad Bhagavad Gītā 18.48",
        "श्रीमद्भगवद्गीता १८.४८",
        "One should not abandon one's natural duty, O Kaunteya, even if it appears accompanied by imperfection/fault (sadoṣam — doṣa from duṣ)."
      ]
    ],
    [
      [
        "दोषः",
        "fault / blemish / defect / bodily humor"
      ],
      [
        "दुष्टः",
        "corrupt / wicked / spoiled"
      ],
      [
        "प्रदूषणम्",
        "pollution / contamination"
      ]
    ]
  ],
  [
    618,
    "श्लिष",
    4,
    "P",
    [
      [
        "आ<u>श्लिष्य</u> / सं<u>श्लिष्ट</u>ः।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "In the Rāmāyaṇa, Śrī Rāma warmly embraces (āśliṣya) Bharata and Hanumān."
      ],
      [
        "<u>श्लेष</u>ालङ्कारः / आ<u>श्लेष</u>ः।",
        "V",
        "Sanskrit Poetics & Grammar",
        "काव्यशास्त्रम्",
        "Śleṣa (poetic double-entendre, where two meanings cling together) and āśleṣa (embrace) derive from śliṣ."
      ]
    ],
    [
      [
        "श्लेषः",
        "clinging / union / poetic pun"
      ],
      [
        "आश्लेषः",
        "embrace"
      ],
      [
        "विश्लेषणम् / संश्लेषणम्",
        "analysis, separation / synthesis"
      ]
    ]
  ],
  [
    620,
    "क्षुध",
    4,
    "P",
    [
      [
        "अशनायापिपासे... <u>क्षुत्</u>पिपासातीतः।",
        "S",
        "Bṛhadāraṇyaka Upaniṣad 3.5.1 (Context)",
        "बृहदारण्यकोपनिषत् ३.५.१ (प्रसङ्गः)",
        "The pure Ātman transcends hunger (kṣudh) and thirst (pipāsā)."
      ],
      [
        "<u>क्षुध</u>ार्तः / <u>क्षुधि</u>तः।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Kṣudhita (hungry) and kṣudhārta (afflicted by hunger) appear throughout epic narratives."
      ]
    ],
    [
      [
        "क्षुध् / क्षुधा",
        "hunger / appetite"
      ],
      [
        "क्षुधितः",
        "hungry"
      ]
    ]
  ],
  [
    621,
    "शुध",
    4,
    "P",
    [
      [
        "आहार<u>शुद्धौ</u> सत्त्व<u>शुद्धि</u>ः सत्त्व<u>शुद्धौ</u> ध्रुवा स्मृतिः।",
        "S",
        "Chāndogya Upaniṣad 7.26.2",
        "छान्दोग्योपनिषत् ७.२६.२",
        "When food is pure (śuddhau), the mind becomes pure (śuddhiḥ), and remembrance of God becomes firm."
      ],
      [
        "अभयं सत्त्वसं<u>शुद्धि</u>र्ज्ञानयोगव्यवस्थितिः।",
        "I",
        "Śrīmad Bhagavad Gītā 16.1",
        "श्रीमद्भगवद्गीता १६.१",
        "Fearlessness and thorough purification of the heart (sattva-saṁśuddhiḥ) head the list of divine qualities."
      ],
      [
        "सत्त्वं वि<u>शुद्ध</u>ं वसुदेवशब्दितम्।",
        "P",
        "Śrīmad Bhāgavatam 4.3.23",
        "श्रीमद्भागवतम् ४.३.२३",
        "Pure unalloyed goodness (viśuddham sattvam) is called Vasudeva, wherein the Supreme Lord reveals Himself."
      ]
    ],
    [
      [
        "शुद्धिः / विशुद्धिः",
        "purity / cleansing / refinement"
      ],
      [
        "शुद्धः",
        "pure / spotless / unmixed"
      ],
      [
        "शोधनम्",
        "purification / research / refining"
      ]
    ]
  ],
  [
    622,
    "षिधु",
    4,
    "P",
    [
      [
        "<u>सिद्ध्य</u>सिद्ध्योः समो भूत्वा समत्वं योग उच्यते।",
        "I",
        "Śrīmad Bhagavad Gītā 2.48",
        "श्रीमद्भगवद्गीता २.४८",
        "Remaining balanced in success (siddhi) and failure (asiddhi)—that equanimity is called yoga."
      ],
      [
        "स्वकर्मणा तमभ्यर्च्य <u>सिद्धि</u>ं विन्दति मानवः।",
        "I",
        "Śrīmad Bhagavad Gītā 18.46",
        "श्रीमद्भगवद्गीता १८.४६",
        "By worshipping the Supreme Lord through one's own duty, a human being attains perfection (siddhim)."
      ]
    ],
    [
      [
        "सिद्धिः",
        "perfection / accomplishment / spiritual attainment"
      ],
      [
        "सिद्धान्तः",
        "established philosophical conclusion"
      ],
      [
        "सिद्धः",
        "perfected sage / accomplished / proven"
      ],
      [
        "प्रसिद्धः",
        "well-known / celebrated"
      ]
    ]
  ],
  [
    624,
    "तृप",
    4,
    "P",
    [
      [
        "ज्ञानविज्ञान<u>तृप्ता</u>त्मा कूटस्थो विजितेन्द्रियः।",
        "I",
        "Śrīmad Bhagavad Gītā 6.8",
        "श्रीमद्भगवद्गीता ६.८",
        "The yogī whose heart is completely satisfied (tṛptātmā) with knowledge and direct realization is steadfast."
      ],
      [
        "यस्त्वात्मरतिरेव स्यादात्म<u>तृप्त</u>श्च मानवः।",
        "I",
        "Śrīmad Bhagavad Gītā 3.17",
        "श्रीमद्भगवद्गीता ३.१७",
        "For the person who delights solely in the Self and is wholly content in the Self (ātmatṛptaḥ), no obligatory selfish task remains."
      ]
    ],
    [
      [
        "तृप्तिः",
        "satisfaction / contentment / fulfillment"
      ],
      [
        "तृप्तः",
        "satisfied / contented"
      ],
      [
        "तर्पणम्",
        "sacred water-offering to ancestors, sages, and devas"
      ]
    ]
  ],
  [
    625,
    "दृप",
    4,
    "P",
    [
      [
        "<u>दम्भो</u> <u>दर्पो</u>ऽभिमानश्च क्रोधः पारुष्यमेव च।",
        "I",
        "Śrīmad Bhagavad Gītā 16.4",
        "श्रीमद्भगवद्गीता १६.४",
        "Hypocrisy, arrogance/haughtiness (darpaḥ — from dṛp), conceit, anger, and harshness mark the demoniac nature."
      ],
      [
        "<u>दृप्त</u>ो बलेन।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Puffed up/arrogant (dṛptaḥ) with power, Rāvaṇa disregarded wise counsel."
      ]
    ],
    [
      [
        "दर्पः",
        "arrogance / pride / haughtiness"
      ],
      [
        "दृप्तः",
        "proud / arrogant / intoxicated with power"
      ]
    ]
  ],
  [
    626,
    "मुह",
    4,
    "P",
    [
      [
        "क्रोधाद्भवति स<u>म्मोह</u>ः स<u>म्मोहा</u>त्स्मृतिविभ्रमः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.63",
        "श्रीमद्भगवद्गीता २.६३",
        "From anger arises bewilderment/delusion (sammohaḥ — sam + muh); from delusion, loss of memory."
      ],
      [
        "यज्ज्ञात्वा न पुनर्मोहमेवं यास्यसि पाण्डव।",
        "I",
        "Śrīmad Bhagavad Gītā 4.35",
        "श्रीमद्भगवद्गीता ४.३५",
        "Knowing which truth, O Pāṇḍava, you will never again fall into delusion (moham)."
      ],
      [
        "नष्टो <u>मोह</u>ः स्मृतिर्लब्धा त्वत्प्रसादान्मयाच्युत।",
        "I",
        "Śrīmad Bhagavad Gītā 18.73",
        "श्रीमद्भगवद्गीता १८.७३",
        "My delusion (mohaḥ) is destroyed and memory has been regained by Your grace, O Acyuta!"
      ]
    ],
    [
      [
        "मोहः / सम्मोहः",
        "delusion / infatuation / bewilderment"
      ],
      [
        "मूढः / विमूढः",
        "deluded / foolish / bewildered"
      ],
      [
        "मोहनः",
        "enchanting (e.g., Madana-Mohana)"
      ]
    ]
  ],
  [
    627,
    "द्रुह",
    4,
    "P",
    [
      [
        "कुलक्षये प्रणश्यन्ति... मित्र<u>द्रोहे</u> च पातकम्।",
        "I",
        "Śrīmad Bhagavad Gītā 1.38",
        "श्रीमद्भगवद्गीता १.३८",
        "Arjuna laments the sin incurred in betrayal/malice toward friends (mitradrohe — from druh)."
      ],
      [
        "अ<u>द्रोह</u>ो नातिमानिता।",
        "I",
        "Śrīmad Bhagavad Gītā 16.3",
        "श्रीमद्भगवद्गीता १६.३",
        "Absence of malice/treachery (adrohaḥ) and freedom from excessive pride belong to the divine nature."
      ]
    ],
    [
      [
        "द्रोहः",
        "malice / treachery / betrayal"
      ],
      [
        "अद्रोहः",
        "harmlessness / freedom from malice"
      ],
      [
        "द्रोही",
        "traitor / malicious enemy"
      ]
    ]
  ],
  [
    629,
    "ष्णिह",
    4,
    "P",
    [
      [
        "पुत्रदारादिषु <u>स्नेह</u>ः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Worldly attachment (snehaḥ — from snih) binds the soul, whereas sneha directed toward Lord Kṛṣṇa liberates."
      ],
      [
        "यः सर्वत्रानभि<u>स्नेह</u>स्तत्तत्प्राप्य शुभाशुभम्।",
        "I",
        "Śrīmad Bhagavad Gītā 2.57",
        "श्रीमद्भगवद्गीता २.५७",
        "He who is free from clinging attachment (anabhisnehaḥ) everywhere, neither exulting nor hating when good or ill arrives, is steady in wisdom."
      ]
    ],
    [
      [
        "स्नेहः",
        "affection / tender love / oil, unctuousness"
      ],
      [
        "स्निग्धः",
        "affectionate / smooth / glossy"
      ],
      [
        "निःस्नेहः",
        "detached / unattached"
      ]
    ]
  ],
  [
    630,
    "णश",
    4,
    "P",
    [
      [
        "स्मृतिभ्रंशाद्बुद्धि<u>नाश</u>ो बुद्धि<u>नाशा</u>त्प्र<u>णश्य</u>ति।",
        "I",
        "Śrīmad Bhagavad Gītā 2.63",
        "श्रीमद्भगवद्गीता २.६३",
        "From loss of memory comes destruction (nāśaḥ) of discernment; from destruction of discernment, a person perishes (praṇaśyati)."
      ],
      [
        "कौन्तेय प्रतिजानीहि न मे भक्तः प्र<u>णश्य</u>ति।",
        "I",
        "Śrīmad Bhagavad Gītā 9.31",
        "श्रीमद्भगवद्गीता ९.३१",
        "O Kaunteya, declare boldly: My devotee never perishes (na praṇaśyati)!"
      ],
      [
        "<u>नष्ट</u>ो मोहः स्मृतिर्लब्धा त्वत्प्रसादान्मयाच्युत।",
        "I",
        "Śrīmad Bhagavad Gītā 18.73",
        "श्रीमद्भगवद्गीता १८.७३",
        "My delusion is destroyed (naṣṭaḥ — naś + kta) and clear memory is regained by Your grace."
      ]
    ],
    [
      [
        "नाशः / विनाशः",
        "destruction / ruin / disappearance"
      ],
      [
        "नष्टः",
        "destroyed / lost / vanished"
      ],
      [
        "अविनाशी",
        "imperishable / eternal (the Ātman)"
      ]
    ]
  ],
  [
    632,
    "शमु",
    4,
    "P",
    [
      [
        "<u>शान्त</u>ो दान्त उपरतस्तितिक्षुः समाहितो भूत्वा आत्मन्येवात्मानं पश्येत्।",
        "S",
        "Bṛhadāraṇyaka Upaniṣad 4.4.23",
        "बृहदारण्यकोपनिषत् ४.४.२३",
        "Becoming calm/peaceful (śāntaḥ — śam + kta), self-controlled, withdrawn, forbearing, and focused, one beholds the Self within."
      ],
      [
        "<u>शान्ति</u>ं निर्वाणपरमां मत्संस्थामधिगच्छति।",
        "I",
        "Śrīmad Bhagavad Gītā 6.15",
        "श्रीमद्भगवद्गीता ६.१५",
        "The disciplined yogī attains supreme peace (śāntim) culminating in liberation, abiding in Me."
      ],
      [
        "अ<u>शान्त</u>स्य कुतः सुखम्।",
        "I",
        "Śrīmad Bhagavad Gītā 2.66",
        "श्रीमद्भगवद्गीता २.६६",
        "For one without inner peace (aśāntasya), where can there be happiness?"
      ]
    ],
    [
      [
        "शान्तिः",
        "peace / serenity / tranquility"
      ],
      [
        "शमः",
        "mental calmness / control of mind"
      ],
      [
        "शान्तः",
        "peaceful / pacified / tranquil"
      ],
      [
        "उपशमः",
        "cessation / quietude"
      ]
    ]
  ],
  [
    633,
    "दमु",
    4,
    "P",
    [
      [
        "तदेतत्त्रयं शिक्षेद्<u>दम</u>ं दानं दयामिति।",
        "S",
        "Bṛhadāraṇyaka Upaniṣad 5.2.3",
        "बृहदारण्यकोपनिषत् ५.२.३",
        "Learn these three virtues: sensory self-restraint (damam — from dam), charity, and compassion."
      ],
      [
        "<u>दम</u>ो <u>दण्ड</u>ो <u>दम</u>यिता।",
        "I",
        "Śrīmad Bhagavad Gītā 10.38",
        "श्रीमद्भगवद्गीता १०.३८",
        "Among subduers (damayatām — causative of dam) I am the scepter of justice (daṇḍaḥ)."
      ],
      [
        "<u>दान्त</u>ः / <u>दम</u>नः।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Lord Viṣṇu is praised as Damanaḥ — the Subduer of those who stray from dharma."
      ]
    ],
    [
      [
        "दमः",
        "control of the external senses"
      ],
      [
        "दमनम्",
        "subduing / taming / restraint"
      ],
      [
        "दान्तः",
        "self-restrained / subdued"
      ]
    ]
  ],
  [
    635,
    "श्रमु",
    4,
    "P",
    [
      [
        "धर्मः स्वनुष्ठितः पुंसां विष्वक्सेनकथासु यः। नोत्पादयेद्यदि रतिं <u>श्रम</u> एव हि केवलम्॥",
        "P",
        "Śrīmad Bhāgavatam 1.2.8",
        "श्रीमद्भागवतम् १.२.८",
        "Well-performed duty is mere fruitless toil (śrama eva — from śram) if it does not awaken love for hearing of Lord Viṣṇu."
      ],
      [
        "आ<u>श्रम</u>ः / परि<u>श्रम</u>ः।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Āśrama (hermitage / stage of spiritual exertion) and pariśrama (diligent effort) come from śram."
      ]
    ],
    [
      [
        "श्रमः / परिश्रमः",
        "exertion / labor / fatigue"
      ],
      [
        "आश्रमः",
        "hermitage / one of the four stages of life"
      ],
      [
        "श्रान्तः / विश्रामः",
        "weary / rest, relaxation"
      ]
    ]
  ],
  [
    639,
    "मदी",
    4,
    "P",
    [
      [
        "स्वाध्यायान्मा प्र<u>मद</u>ः। सत्यान्न प्र<u>मदि</u>तव्यम्।",
        "S",
        "Taittirīya Upaniṣad 1.11.1",
        "तैत्तिरीयोपनिषत् १.११.१",
        "Do not be negligent (mā pramadaḥ — pra + mad) in scriptural study; never swerve from truth."
      ],
      [
        "प्र<u>माद</u>ालस्यनिद्राभिस्तन्निबध्नाति भारत।",
        "I",
        "Śrīmad Bhagavad Gītā 14.8",
        "श्रीमद्भगवद्गीता १४.८",
        "Tamas binds the embodied soul through heedlessness (pramāda — pra + mad), sloth, and sleep."
      ]
    ],
    [
      [
        "मदः",
        "intoxication / pride / exhilaration"
      ],
      [
        "प्रमादः",
        "heedlessness / carelessness / spiritual error"
      ],
      [
        "उन्मादः",
        "madness / ecstatic frenzy"
      ],
      [
        "मत्तः",
        "intoxicated / proud / delighted"
      ]
    ]
  ],
  [
    650,
    "ञितृषा",
    4,
    "P",
    [
      [
        "विद्धि रागात्मकं <u>तृष्णा</u>सङ्गसमुद्भवम्।",
        "I",
        "Śrīmad Bhagavad Gītā 14.7",
        "श्रीमद्भगवद्गीता १४.७",
        "Know rajas to be of the nature of passion, born of craving/thirst (tṛṣṇā — from tṛṣ) and attachment."
      ],
      [
        "अ<u>तृप्त</u>ाः काम<u>तृष्णि</u>ताः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Material craving (tṛṣṇā) is never quenched by indulgence, just as fire grows with offerings of ghee."
      ]
    ],
    [
      [
        "तृष्णा",
        "thirst / intense worldly craving"
      ],
      [
        "तृषा",
        "thirst"
      ],
      [
        "वितृष्णः",
        "free from craving / content"
      ]
    ]
  ],
  [
    651,
    "तुष",
    4,
    "P",
    [
      [
        "कथयन्तश्च मां नित्यं <u>तुष्य</u>न्ति च रमन्ति च।",
        "I",
        "Śrīmad Bhagavad Gītā 10.9",
        "श्रीमद्भगवद्गीता १०.९",
        "Ever speaking of Me, My devotees remain deeply satisfied (tuṣyanti) and joyful."
      ],
      [
        "स<u>न्तुष्ट</u>ः सततं योगी यतात्मा दृढनिश्चयः।",
        "I",
        "Śrīmad Bhagavad Gītā 12.14",
        "श्रीमद्भगवद्गीता १२.१४",
        "The yogī who is ever content (santuṣṭaḥ — sam + tuṣ + kta), self-controlled, and firm in resolve is dear to Me."
      ]
    ],
    [
      [
        "तुष्टिः / सन्तोषः",
        "contentment / inner satisfaction"
      ],
      [
        "सन्तुष्टः",
        "contented / pleased"
      ],
      [
        "तोषणम्",
        "pleasing / gratifying"
      ]
    ]
  ],
  [
    652,
    "हृष",
    4,
    "P",
    [
      [
        "ततो विस्मयमाविष्टो <u>हृष्ट</u>रोमा धनञ्जयः।",
        "I",
        "Śrīmad Bhagavad Gītā 11.14",
        "श्रीमद्भगवद्गीता ११.१४",
        "Filled with wonder, his hair standing on end in thrilled awe (hṛṣṭaromā — hṛṣ + kta), Arjuna bowed to the Lord."
      ],
      [
        "न प्र<u>हृष्ये</u>त्प्रियं प्राप्य नोद्विजेत्प्राप्य चाप्रियम्।",
        "I",
        "Śrīmad Bhagavad Gītā 5.20",
        "श्रीमद्भगवद्गीता ५.२०",
        "One established in Brahman neither exults (na prahṛṣyet) on attaining the pleasant nor shrinks on meeting the unpleasant."
      ]
    ],
    [
      [
        "हर्षः / प्रहर्षः",
        "joy / delight / thrill"
      ],
      [
        "हृष्टः",
        "delighted / thrilled"
      ],
      [
        "हर्षवर्धनः",
        "increaser of joy"
      ]
    ]
  ],
  [
    653,
    "क्रुध",
    4,
    "P",
    [
      [
        "कामात्<u>क्रोध</u>ोऽभिजायते। <u>क्रोधा</u>द्भवति सम्मोहः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.62–63",
        "श्रीमद्भगवद्गीता २.६२–६३",
        "From frustrated desire arises anger (krodhaḥ — from krudh), and from anger arises bewilderment."
      ],
      [
        "अ<u>क्रोध</u>स्त्यागः शान्तिरपैशुनम्।",
        "I",
        "Śrīmad Bhagavad Gītā 16.2",
        "श्रीमद्भगवद्गीता १६.२",
        "Freedom from anger (akrodhaḥ), renunciation, tranquility, and aversion to fault-finding mark the divine nature."
      ]
    ],
    [
      [
        "क्रोधः",
        "anger / wrath"
      ],
      [
        "क्रुद्धः",
        "angry / enraged"
      ],
      [
        "अक्रोधः",
        "freedom from anger / composure"
      ]
    ]
  ],
  [
    654,
    "कुप",
    4,
    "P",
    [
      [
        "न <u>कुप्य</u>ति मुनिः कदाचित्।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "The tranquil sage does not grow angry (na kupyati) even when provoked."
      ],
      [
        "प्र<u>कोप</u>ः / <u>कोप</u>ः।",
        "V",
        "Pāṇini Aṣṭādhyāyī 1.4.37",
        "पाणिनीय-अष्टाध्यायी १.४.३७",
        "By krudha-druherṣyāsūyārthānāṁ yaṁ prati kopaḥ (1.4.37), verbs of anger (including kup) govern the dative of the person at whom anger is directed."
      ]
    ],
    [
      [
        "कोपः / प्रकोपः",
        "anger / agitation / imbalance of doṣas"
      ],
      [
        "कुपितः",
        "angered / provoked"
      ]
    ]
  ],
  [
    657,
    "लुभ",
    4,
    "P",
    [
      [
        "त्रिविधं नरकस्येदं द्वारं नाशनमात्मनः। कामः क्रोधस्तथा <u>लोभ</u>स्तस्मादेतत्त्रयं त्यजेत्॥",
        "I",
        "Śrīmad Bhagavad Gītā 16.21",
        "श्रीमद्भगवद्गीता १६.२१",
        "Lust, anger, and greed (lobhaḥ — from lubh) are the threefold gate to hell, destructive of the self; therefore forsake these three."
      ],
      [
        "<u>लोभ</u>ोपहतचेतसः।",
        "I",
        "Śrīmad Bhagavad Gītā 1.38",
        "श्रीमद्भगवद्गीता १.३८",
        "Their minds overpowered by greed (lobha), they see no sin in destroying family dharma."
      ]
    ],
    [
      [
        "लोभः",
        "greed / covetousness"
      ],
      [
        "लुब्धः",
        "greedy / covetous / hunter"
      ],
      [
        "प्रलोभनम्",
        "temptation / allurement"
      ]
    ]
  ],
  [
    658,
    "क्षुभ",
    4,
    "P",
    [
      [
        "अ<u>क्षोभ्य</u>ः / समुद्र इव गम्भीरः।",
        "I",
        "Vālmīki Rāmāyaṇa · Bālakāṇḍa 1.17",
        "वाल्मीकिरामायणम् · बालकाण्डम् १.१७",
        "Śrī Rāma is praised as unshakeable/unagitated (akṣobhyaḥ — from kṣubh) like the deep ocean."
      ],
      [
        "सङ्<u>क्षोभ</u>ः / वि<u>क्षुब्ध</u>ः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "At the dawn of creation, the Lord's glance agitates (kṣobhayati) the equilibrium of the three guṇas of Prakṛti."
      ]
    ],
    [
      [
        "क्षोभः / सङ्क्षोभः",
        "agitation / disturbance / turbulence"
      ],
      [
        "क्षुब्धः",
        "agitated / shaken"
      ],
      [
        "अक्षोभ्यः",
        "imperturbable / serene"
      ]
    ]
  ],
  [
    664,
    "षूङ्",
    4,
    "A",
    [
      [
        "मयाध्यक्षेण प्रकृतिः <u>सूय</u>ते सचराचरम्।",
        "I",
        "Śrīmad Bhagavad Gītā 9.10",
        "श्रीमद्भगवद्गीता ९.१०",
        "Under My supervision, Prakṛti brings forth/gives birth to (sūyate — Laṭ 4A of ṣūṅ) all moving and unmoving beings."
      ],
      [
        "प्र<u>सव</u>ः / <u>सूनु</u>ः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Prasava (birth/generation) and sūnu (son) derive from ṣūṅ."
      ]
    ],
    [
      [
        "प्रसवः",
        "birth / bringing forth / blossom"
      ],
      [
        "प्रसूतिः",
        "birth / mother / offspring"
      ],
      [
        "सूनुः",
        "son"
      ]
    ]
  ],
  [
    670,
    "लीङ्",
    4,
    "A",
    [
      [
        "प्र<u>लय</u>ः / प्र<u>लीय</u>न्ते।",
        "I",
        "Śrīmad Bhagavad Gītā 8.19",
        "श्रीमद्भगवद्गीता ८.१९",
        "At the arrival of Brahmā's night, all manifested beings dissolve/merge (pralīyante — pra + lī) back into the unmanifest."
      ],
      [
        "यस्मिन् <u>लीय</u>ते जगत्।",
        "S",
        "Upaniṣad Tradition",
        "उपनिषत्परम्परा",
        "Brahman is that into which the cosmos merges at dissolution (layaḥ — from lī)."
      ]
    ],
    [
      [
        "लयः / प्रलयः",
        "dissolution / absorption / musical tempo"
      ],
      [
        "लीनः / तल्लीनः",
        "absorbed / deeply immersed"
      ],
      [
        "आलयः",
        "abode / dwelling (e.g., Himālaya, Devālaya)"
      ]
    ]
  ],
  [
    678,
    "दीपी",
    4,
    "A",
    [
      [
        "यथा <u>दीप</u>ो निवातस्थो नेङ्गते सोपमा स्मृता।",
        "I",
        "Śrīmad Bhagavad Gītā 6.19",
        "श्रीमद्भगवद्गीता ६.१९",
        "Just as a lamp (dīpaḥ — from dīp) in a windless place does not flicker."
      ],
      [
        "ज्ञान<u>दीप</u>ेन भास्वता।",
        "I",
        "Śrīmad Bhagavad Gītā 10.11",
        "श्रीमद्भगवद्गीता १०.११",
        "Out of compassion for My devotees, dwelling in their hearts, I destroy the darkness of ignorance with the shining lamp (dīpena) of knowledge."
      ]
    ],
    [
      [
        "दीपः / प्रदीपः",
        "lamp / light"
      ],
      [
        "दीप्तिः",
        "radiance / brilliance / splendor"
      ],
      [
        "प्रदीप्तः",
        "brightly blazing / kindled"
      ]
    ]
  ],
  [
    679,
    "पूरी",
    4,
    "A",
    [
      [
        "आ<u>पूर्य</u>माणमचलप्रतिष्ठं समुद्रमापः प्रविशन्ति यद्वत्।",
        "I",
        "Śrīmad Bhagavad Gītā 2.70",
        "श्रीमद्भगवद्गीता २.७०",
        "Just as waters enter the ocean, which though ever being filled (āpūryamāṇam) remains motionless within its bounds."
      ],
      [
        "<u>पूर्ण</u>मदः <u>पूर्ण</u>मिदं <u>पूर्णा</u>त्<u>पूर्ण</u>मुदच्यते।",
        "S",
        "Īśāvāsya Upaniṣad · Śāntipāṭha",
        "ईशावास्योपनिषत् · शान्तिपाठः",
        "That Supreme is Complete (Pūrṇam — pūr + kta), this creation is complete; from the Complete comes the Complete, yet the Complete remains."
      ]
    ],
    [
      [
        "पूर्णम्",
        "full / complete / infinite whole"
      ],
      [
        "पूर्तिः / परिपूर्तिः",
        "fulfillment / completion"
      ],
      [
        "पूरणम्",
        "filling / satisfying"
      ]
    ]
  ],
  [
    686,
    "क्लिश",
    4,
    "A",
    [
      [
        "<u>क्लेश</u>ोऽधिकतरस्तेषामव्यक्तासक्तचेतसाम्।",
        "I",
        "Śrīmad Bhagavad Gītā 12.5",
        "श्रीमद्भगवद्गीता १२.५",
        "Greater is the hardship/suffering (kleśaḥ — from kliś) of those whose minds are set on the unmanifest without devotion."
      ],
      [
        "अ<u>क्लिष्ट</u>कर्मा / निष्<u>क्लेश</u>ः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "The Supreme Lord is Akliṣṭakarmā — accomplishing cosmic deeds effortlessly without strain or distress."
      ]
    ],
    [
      [
        "क्लेशः",
        "suffering / affliction / five Yoga-sūtra kleśas"
      ],
      [
        "क्लिष्टः",
        "afflicted / strained / labored"
      ]
    ]
  ],
  [
    690,
    "पद",
    4,
    "A",
    [
      [
        "ये यथा मां प्र<u>पद्य</u>न्ते तांस्तथैव भजाम्यहम्।",
        "I",
        "Śrīmad Bhagavad Gītā 4.11",
        "श्रीमद्भगवद्गीता ४.११",
        "In whatever way people surrender/approach (prapadyante — pra + pad) Me, in that very way I reciprocate with them."
      ],
      [
        "तद्विष्णोः परमं <u>पद</u>म्।",
        "S",
        "Kaṭha Upaniṣad 1.3.9",
        "कठोपनिषत् १.३.९",
        "The disciplined seeker attains that supreme abode/feet (padam — from pad) of Lord Viṣṇu."
      ],
      [
        "तस्मात्स<u>म्पद्य</u>ते / आ<u>पद्</u> / स<u>म्पद्</u>।",
        "I",
        "Śrīmad Bhagavad Gītā 16.5",
        "श्रीमद्भगवद्गीता १६.५",
        "Divine endowment/wealth (daivī sampat — sam + pad) leads to liberation, while demoniac tendencies lead to bondage."
      ]
    ],
    [
      [
        "पदम्",
        "foot / step / supreme abode / inflected word in Vyākaraṇa"
      ],
      [
        "प्रपत्तिः",
        "complete surrender to the Lord (pra + pad)"
      ],
      [
        "सम्पद् / आपद्",
        "prosperity, spiritual wealth / calamity"
      ],
      [
        "उत्पत्तिः",
        "origin / creation / birth"
      ]
    ]
  ],
  [
    691,
    "खिद",
    4,
    "A",
    [
      [
        "न <u>खिद्य</u>ते दुःखेषु।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "The wise person is not depressed/exhausted (na khidyate) by adversity."
      ],
      [
        "<u>खेद</u>ः / परि<u>खेद</u>ः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Kheda (grief, weariness, regret) vanishes upon taking shelter of the Supreme Lord."
      ]
    ],
    [
      [
        "खेदः",
        "grief / distress / weariness / regret"
      ],
      [
        "खिन्नः",
        "dejected / weary / distressed"
      ]
    ]
  ],
  [
    692,
    "विद",
    4,
    "A",
    [
      [
        "नासतो <u>विद्य</u>ते भावो नाभावो <u>विद्य</u>ते सतः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.16",
        "श्रीमद्भगवद्गीता २.१६",
        "The unreal has no enduring existence (na vidyate — Laṭ 4A of vid), and the Real never ceases to exist (na abhāvo vidyate)."
      ],
      [
        "न हि ज्ञानेन सदृशं पवित्रमिह <u>विद्य</u>ते।",
        "I",
        "Śrīmad Bhagavad Gītā 4.38",
        "श्रीमद्भगवद्गीता ४.३८",
        "Indeed, nothing in this world exists (vidyate) as purifying as spiritual knowledge."
      ]
    ],
    [
      [
        "विद्यमानः",
        "existing / present"
      ],
      [
        "अविद्यमानः",
        "non-existent / absent"
      ]
    ]
  ],
  [
    694,
    "युध",
    4,
    "A",
    [
      [
        "तस्मात्सर्वेषु कालेषु मामनुस्मर <u>युध्य</u> च।",
        "I",
        "Śrīmad Bhagavad Gītā 8.7",
        "श्रीमद्भगवद्गीता ८.७",
        "Therefore at all times remember Me and fight (yudhya — epic/irregular active Loṭ; standard 4A yudhyasva) your righteous battle."
      ],
      [
        "मामकाः पाण्डवाश्चैव किमकुर्वत सञ्जय... <u>युयुत्स</u>वः।",
        "I",
        "Śrīmad Bhagavad Gītā 1.1",
        "श्रीमद्भगवद्गीता १.१",
        "Assembled on the sacred field of Kurukṣetra eager to fight (yuyutsavaḥ — desiderative of yudh), what did my sons and the Pāṇḍavas do?"
      ]
    ],
    [
      [
        "युद्धम्",
        "battle / war / conflict"
      ],
      [
        "योद्धा",
        "warrior / fighter"
      ],
      [
        "अयोध्या",
        "Ayodhyā (the unconquerable sacred city of Śrī Rāma)"
      ]
    ]
  ],
  [
    701,
    "मृष",
    4,
    "U",
    [
      [
        "न <u>मृष्य</u>न्ति महात्मानो धर्मलोपम्।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Great souls do not tolerate (na mṛṣyanti) the violation of dharma."
      ],
      [
        "अ<u>मर्ष</u>ः / <u>मर्ष</u>णम्।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Marṣa (forbearance, patience) and amarṣa (intolerance, righteous indignation) derive from mṛṣ."
      ]
    ],
    [
      [
        "मर्षणम्",
        "endurance / forgiveness / patience"
      ],
      [
        "अमर्षः",
        "indignation / intolerance / impatience"
      ],
      [
        "मृषा",
        "falsely / in vain"
      ]
    ]
  ],
  [
    703,
    "णह",
    4,
    "U",
    [
      [
        "स<u>न्नद्ध</u>ः कवची खड्गी।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Sannaddhaḥ (sam + nah + kta — girded, armored, fully prepared) is the standard epic term for a warrior ready for action."
      ],
      [
        "उप<u>ानह्</u> / <u>नद्ध</u>ः।",
        "V",
        "Pāṇini Aṣṭādhyāyī 8.2.34",
        "पाणिनीय-अष्टाध्यायी ८.२.३४",
        "Pāṇini 8.2.34 (naho dhaḥ) explains why nah + kta yields naddhaḥ (bound/tied) rather than *naḍhaḥ."
      ]
    ],
    [
      [
        "सन्नद्धः",
        "girded / armored / fully ready"
      ],
      [
        "बन्धन-नद्धः",
        "fastened / tied"
      ],
      [
        "उपानह्",
        "sandal / footwear"
      ]
    ]
  ],
  [
    706,
    "षुञ्",
    5,
    "U",
    [
      [
        "सोमं <u>सुनो</u>ति।",
        "S",
        "Ṛgveda & Soma Rituals",
        "ऋग्वेदः",
        "The Vedic priest presses/extracts (sunoti) the sacred Soma juice in the Soma sacrifice."
      ],
      [
        "अभि<u>षव</u>ः / <u>सव</u>नम्।",
        "S",
        "Vedic Tradition",
        "वैदिकपरम्परा",
        "Savana (the three daily Soma pressings—morning, midday, evening) derives from ṣuñ."
      ]
    ],
    [
      [
        "सवनम्",
        "Vedic Soma-pressing / ritual bath"
      ],
      [
        "अभिषवः",
        "extraction / sacred ablution"
      ],
      [
        "सुतः",
        "pressed / distilled Soma"
      ]
    ]
  ],
  [
    710,
    "चिञ्",
    5,
    "U",
    [
      [
        "अग्निं <u>चिनो</u>ति / सं<u>चय</u>ः।",
        "S",
        "Taittirīya Saṁhitā",
        "तैत्तिरीयसंहिता",
        "In Vedic ritual, cinoti means piling/constructing the sacred fire-altar (agnicayana)."
      ],
      [
        "नि<u>श्चय</u>ः / वि<u>चय</u>ः।",
        "I",
        "Śrīmad Bhagavad Gītā 18.4",
        "श्रीमद्भगवद्गीता १८.४",
        "Hear My decisive conclusion (niścayam — nis + ci) regarding renunciation, O best of the Bharatas."
      ]
    ],
    [
      [
        "चयः / सञ्चयः",
        "heap / collection / accumulation"
      ],
      [
        "निश्चयः",
        "firm resolve / certainty (nis + ci)"
      ],
      [
        "परिचयः",
        "acquaintance / familiarity (pari + ci)"
      ],
      [
        "अपचयः / उपचयः",
        "decrease / increase"
      ]
    ]
  ],
  [
    711,
    "स्तृञ्",
    5,
    "U",
    [
      [
        "वि<u>स्तार</u>ः / वि<u>स्तीर्ण</u>म्।",
        "I",
        "Śrīmad Bhagavad Gītā 10.18",
        "श्रीमद्भगवद्गीता १०.१८",
        "Expound to me again in detail (vistareṇa — vi + stṛ) Your divine yoga and glories, O Janārdana."
      ],
      [
        "सं<u>स्तर</u>ः / आ<u>स्तर</u>णम्।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Āstaraṇa (spreading sacred kuśa grass or a seat) derives from ā + stṛ."
      ]
    ],
    [
      [
        "विस्तारः / विस्तरः",
        "elaboration / breadth / detail (vi + stṛ)"
      ],
      [
        "विस्तीर्णः",
        "vast / widespread / spacious"
      ],
      [
        "स्तरः",
        "layer / level / couch"
      ]
    ]
  ],
  [
    713,
    "वृञ्",
    5,
    "U",
    [
      [
        "धूमेना<u>व्रिय</u>ते वह्निर्यथादर्शो मलेन च।",
        "I",
        "Śrīmad Bhagavad Gītā 3.38",
        "श्रीमद्भगवद्गीता ३.३८",
        "Just as fire is enveloped/covered (āvriyate — ā + vṛ) by smoke and a mirror by dust, so wisdom is veiled by selfish desire."
      ],
      [
        "यमेवैष <u>वृणु</u>ते तेन लभ्यः।",
        "S",
        "Kaṭha Upaniṣad 1.2.23",
        "कठोपनिषत् १.२.२३",
        "Whomsoever the Supreme Self chooses (vṛṇute — 5A/9A), by him alone is He attained."
      ]
    ],
    [
      [
        "वरणम्",
        "choosing / selecting / ceremonial welcome"
      ],
      [
        "आवरणम्",
        "veil / covering / obscuring power of Māyā"
      ],
      [
        "वरः",
        "boon / best / bridegroom"
      ],
      [
        "परिवारः",
        "family / retinue (surrounding group)"
      ]
    ]
  ],
  [
    714,
    "धूञ्",
    5,
    "U",
    [
      [
        "हृद्यन्तःस्थो ह्यभद्राणि वि<u>धुनो</u>ति सुहृत्सताम्।",
        "P",
        "Śrīmad Bhāgavatam 1.2.17",
        "श्रीमद्भागवतम् १.२.१७",
        "Abiding in the heart as the well-wisher of the saintly, Śrī Kṛṣṇa shakes off and cleanses (vidhunoti — vi + dhū) all inauspicious desires."
      ],
      [
        "अव<u>धूत</u>ः।",
        "P",
        "Śrīmad Bhāgavatam 11.7",
        "श्रीमद्भागवतम् ११.७",
        "An Avadhūta (ava + dhū + kta) is a realized sage who has shaken off all worldly dualities and attachments."
      ]
    ],
    [
      [
        "अवधूतः",
        "renounced sage who has shaken off worldly bondage"
      ],
      [
        "विधूननम्",
        "shaking off / dispelling"
      ],
      [
        "धूमः",
        "smoke (traditional link to dhū)"
      ]
    ]
  ],
  [
    716,
    "हि",
    5,
    "P",
    [
      [
        "प्र<u>हित</u>ः / प्र<u>हिणो</u>ति।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "With pra-, prahiṇoti means to send forth a messenger or discharge an arrow (prahita — sent forth)."
      ],
      [
        "<u>हेतु</u>ः (<u>हि</u> + तुन्)।",
        "I",
        "Śrīmad Bhagavad Gītā 2.47",
        "श्रीमद्भगवद्गीता २.४७",
        "Do not be motivated by the fruits of action (mā karmaphalaheturbhūḥ — hetu derives from hi, 'that which impels')."
      ]
    ],
    [
      [
        "हेतुः",
        "cause / reason / motive / logical ground"
      ],
      [
        "प्रहितः",
        "dispatched / sent forth / discharged"
      ]
    ]
  ],
  [
    724,
    "ञिधृषा",
    5,
    "P",
    [
      [
        "अ<u>धृष्य</u>ः सर्वभूतानाम्।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Śrī Rāma is praised as adhṛṣyaḥ (unassailable, impossible to overpower)."
      ],
      [
        "<u>धृष्ट</u>द्युम्नः / प्र<u>धर्ष</u>णम्।",
        "I",
        "Śrīmad Bhagavad Gītā 1.3",
        "श्रीमद्भगवद्गीता १.३",
        "Dhṛṣṭadyumna (bold/daring splendor) and prādharṣaṇa (assault/overpowering) derive from dhṛṣ."
      ]
    ],
    [
      [
        "धृष्टः",
        "bold / daring / impudent"
      ],
      [
        "अधृष्यः",
        "invincible / unassailable"
      ],
      [
        "धार्ष्ट्यम्",
        "boldness / audacity"
      ]
    ]
  ],
  [
    732,
    "तुद",
    6,
    "U",
    [
      [
        "व्यथयन्ति / <u>तुद</u>न्ति वाक्शल्यैः।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Harsh words pierce and wound (tudanti) the heart deeper than arrows."
      ],
      [
        "प्र<u>तोद</u>ः / वि<u>तुन्न</u>ः।",
        "V",
        "Pāṇinian Dhātupāṭha (Tudādi)",
        "पाणिनीयधातुपाठः (तुदादिः)",
        "Tuda is the head root of the 6th conjugation (Tudādi-gaṇa), taking the vikaraṇa śa (अ)."
      ]
    ],
    [
      [
        "तोदनम्",
        "goading / stinging / piercing"
      ],
      [
        "प्रतोदः",
        "goad / whip (pra + tud)"
      ],
      [
        "तुदादिः",
        "6th verbal class (Gaṇa 6)"
      ]
    ]
  ],
  [
    733,
    "णुद",
    6,
    "U",
    [
      [
        "प्र<u>णुद</u>ति पापानि।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Remembrance of Lord Hari drives away (praṇudati — pra + nud) all accumulated sins."
      ],
      [
        "अथ केन प्र<u>युक्त</u>ोऽयं पापं चरति पूरुषः... <u>नुन्न</u>ः।",
        "I",
        "Śrīmad Bhagavad Gītā 3.36 (Context)",
        "श्रीमद्भगवद्गीता ३.३६ (प्रसङ्गः)",
        "In epic Sanskrit, nunnaḥ (nud + kta) means impelled, driven, or dispelled."
      ]
    ],
    [
      [
        "नोदनम् / प्रणोदनम्",
        "impelling / driving away"
      ],
      [
        "नुन्नः / प्रणुन्नः",
        "driven / dispelled / impelled"
      ],
      [
        "विनोदः",
        "pastime / amusement / dispelling weariness"
      ]
    ]
  ],
  [
    734,
    "दिश",
    6,
    "U",
    [
      [
        "उप<u>दे</u>क्ष्यन्ति ते ज्ञानं ज्ञानिनस्तत्त्वदर्शिनः।",
        "I",
        "Śrīmad Bhagavad Gītā 4.34",
        "श्रीमद्भगवद्गीता ४.३४",
        "The realized seers of Truth will instruct/impart (upadekṣyanti — Lṛṭ of upa + diś) spiritual wisdom to you."
      ],
      [
        "आ<u>देश</u>ः / उ<u>द्देश</u>ः / नि<u>र्देश</u>ः।",
        "I",
        "Śrīmad Bhagavad Gītā 17.23",
        "श्रीमद्भगवद्गीता १७.२३",
        "Oṁ Tat Sat is declared the threefold designation (nirdeśaḥ — nis + diś) of Brahman."
      ]
    ],
    [
      [
        "उपदेशः",
        "spiritual instruction / teaching (upa + diś)"
      ],
      [
        "आदेशः",
        "command / grammatical substitution (ā + diś)"
      ],
      [
        "देशः / दिशा",
        "region, country / cardinal direction"
      ],
      [
        "उद्देशः",
        "purpose / aim / statement"
      ]
    ]
  ],
  [
    739,
    "लुपॢ",
    6,
    "U",
    [
      [
        "<u>लोप</u>ः / अदर्शनं <u>लोप</u>ः।",
        "V",
        "Pāṇini Aṣṭādhyāyī 1.1.60",
        "पाणिनीय-अष्टाध्यायी १.१.६०",
        "In Pāṇinian grammar, lopaḥ (from lup) is the technical term for grammatical elision ('non-appearance')."
      ],
      [
        "<u>लुप्त</u>पिण्डोदकक्रियाः।",
        "I",
        "Śrīmad Bhagavad Gītā 1.42",
        "श्रीमद्भगवद्गीता १.४२",
        "Arjuna fears ancestral offerings would be cut off/discontinued (lupta — lup + kta) if family dharma collapses."
      ]
    ],
    [
      [
        "लोपः",
        "disappearance / grammatical elision"
      ],
      [
        "लुप्तः",
        "vanished / elided / lost"
      ],
      [
        "अलोपः",
        "preservation / non-omission"
      ]
    ]
  ],
  [
    740,
    "विदॢ",
    6,
    "U",
    [
      [
        "स्वकर्मणा तमभ्यर्च्य सिद्धिं <u>विन्द</u>ति मानवः।",
        "I",
        "Śrīmad Bhagavad Gītā 18.46",
        "श्रीमद्भगवद्गीता १८.४६",
        "Worshipping Him through one's own duty, a human being finds/attains (vindati — Laṭ 6P of vidlṛ) perfection."
      ],
      [
        "विद्यया <u>विन्द</u>तेऽमृतम्।",
        "S",
        "Kena Upaniṣad 2.4",
        "केनोपनिषत् २.४",
        "Through spiritual knowledge one obtains (vindate — Laṭ 6A of vidlṛ) immortality."
      ],
      [
        "गो<u>विन्द</u>ः (गां <u>विन्द</u>ति)।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Govindaḥ — Lord Viṣṇu who rescues the Earth, protects the cows, and is known/found through Vedic words (go)."
      ]
    ],
    [
      [
        "गोविन्दः",
        "Lord Kṛṣṇa / Viṣṇu (Rescuer of Earth & Lord of the Vedas)"
      ],
      [
        "अरविन्दम्",
        "lotus"
      ],
      [
        "वित्तम्",
        "wealth / property (that which is acquired)"
      ]
    ]
  ],
  [
    741,
    "लिप",
    6,
    "U",
    [
      [
        "न मां कर्माणि <u>लिम्प</u>न्ति न मे कर्मफले स्पृहा।",
        "I",
        "Śrīmad Bhagavad Gītā 4.14",
        "श्रीमद्भगवद्गीता ४.१४",
        "Actions do not taint/bind (na limpanti) Me, nor have I any longing for the fruits of action."
      ],
      [
        "<u>लिप्य</u>ते न स पापेन पद्मपत्रमिवाम्भसा।",
        "I",
        "Śrīmad Bhagavad Gītā 5.10",
        "श्रीमद्भगवद्गीता ५.१०",
        "Offering all actions to Brahman, one is untouched/unstained (na lipyate) by sin, like a lotus leaf by water."
      ]
    ],
    [
      [
        "लेपः / प्रलेपः",
        "smearing / ointment / coating"
      ],
      [
        "लिप्तः / निर्लिप्तः",
        "tainted, involved / completely unattached"
      ],
      [
        "लिपिः",
        "script / writing system"
      ]
    ]
  ],
  [
    742,
    "षिच",
    6,
    "U",
    [
      [
        "अभि<u>षेक</u>ः / अभि<u>षिञ्च</u>ति।",
        "I",
        "Vālmīki Rāmāyaṇa · Yuddhakāṇḍa",
        "वाल्मीकिरामायणम् · युद्धकाण्डम्",
        "Rāma-paṭṭābhiṣeka (abhi + ṣic) celebrates the royal consecration and sacred bathing of Śrī Rāma."
      ],
      [
        "तस्यैष... सं<u>सिक्त</u>ः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Just as watering (secana) the root of a tree nourishes every branch and leaf, worshipping Lord Viṣṇu satisfies all beings (Bhāgavatam 4.31.14)."
      ]
    ],
    [
      [
        "अभिषेकः",
        "sacred bathing of the Deity / royal coronation"
      ],
      [
        "सेचनम् / सिञ्चनम्",
        "sprinkling / irrigation / watering"
      ],
      [
        "सिक्तः",
        "sprinkled / moistened"
      ]
    ]
  ],
  [
    743,
    "कृती",
    6,
    "P",
    [
      [
        "वि<u>कृन्त</u>ति / निकृन्तति।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "In epic battle scenes, kṛntati means to sever or cut down enemy arrows and weapons."
      ],
      [
        "<u>कर्तन</u>म् / उ<u>त्कर्तन</u>म्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "With the sword of spiritual detachment, the sage severs (nikṛtya) the knot of material ego."
      ]
    ],
    [
      [
        "कर्तनम्",
        "cutting / severing / shearing"
      ],
      [
        "कर्तरी",
        "scissors / cutter"
      ],
      [
        "कृत्तः",
        "cut / severed"
      ]
    ]
  ],
  [
    750,
    "कॄ",
    6,
    "P",
    [
      [
        "पुष्पवृष्टिं समा<u>किर</u>न्।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Rejoicing in heaven, the devas showered/scattered (samākiran) garlands of flowers upon Śrī Rāma."
      ],
      [
        "वि<u>कीर्ण</u>ः / प्र<u>कीर्ण</u>कम्।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Vikīrṇa (vi + kṝ + kta) means scattered widely; ākirṇa means crowded/filled."
      ]
    ],
    [
      [
        "विकीर्णः",
        "scattered / dispersed"
      ],
      [
        "आकीर्णः",
        "filled / crowded / strewn with"
      ],
      [
        "अवकरः",
        "dust / sweepings"
      ]
    ]
  ],
  [
    751,
    "गॄ",
    6,
    "P",
    [
      [
        "उद्<u>गिर</u>ति / नि<u>गिर</u>ति।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "With ni-, nigirati means swallows; with ud-, udgirati means emits or pours forth (like nectarous speech)."
      ],
      [
        "<u>गल</u>ः / नि<u>गर</u>णम्।",
        "V",
        "Pāṇini Aṣṭādhyāyī 8.2.21",
        "पाणिनीय-अष्टाध्यायी ८.२.२१",
        "By Pāṇini 8.2.21, gṝ optionally changes r to l, yielding both girati and gilati ('swallows')."
      ]
    ],
    [
      [
        "निगरणम्",
        "swallowing / devouring"
      ],
      [
        "उद्गारः",
        "expression / outpouring of feeling (ud + gṝ)"
      ],
      [
        "गलः",
        "throat / neck"
      ]
    ]
  ],
  [
    764,
    "मृड",
    6,
    "P",
    [
      [
        "<u>मृड</u> नः / शं नो <u>मृड</u>।",
        "S",
        "Ṛgveda & Yajurveda",
        "ऋग्वेदः / यजुर्वेदः",
        "In Vedic prayers, mṛḍa ('be gracious, delight and protect us') is an ancient invocation of divine mercy."
      ],
      [
        "<u>मृड</u>ः / <u>मृडा</u>नी।",
        "P",
        "Purāṇa Tradition",
        "पुराणपरम्परा",
        "Mṛḍa (the Gracious One — Lord Śiva) and Mṛḍānī (Goddess Pārvatī) derive from mṛḍ ('to show mercy, make happy')."
      ]
    ],
    [
      [
        "मृडः",
        "the Gracious One (Name of Lord Śiva)"
      ],
      [
        "मृडानी",
        "Goddess Pārvatī"
      ],
      [
        "मृडनम्",
        "graciousness / delighting"
      ]
    ]
  ],
  [
    770,
    "टुमस्जो",
    6,
    "P",
    [
      [
        "आनन्दसागरे <u>मग्न</u>ः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Immersed (magnaḥ — masj + kta) in the ocean of devotional bliss, the devotee forgets bodily sorrow."
      ],
      [
        "<u>मज्ज</u>नम् / उ<u>न्मज्ज</u>नम्।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Majjana (sacred immersion/bath) and unmajjana (rising from water) derive from masj."
      ]
    ],
    [
      [
        "मज्जनम्",
        "bathing / immersion / diving"
      ],
      [
        "मग्नः / निमग्नः",
        "immersed / deeply absorbed"
      ],
      [
        "मज्जा",
        "bone marrow (innermost tissue)"
      ]
    ]
  ],
  [
    771,
    "रुजो",
    6,
    "P",
    [
      [
        "<u>रुजा</u> / नी<u>रोग</u>ः / आ<u>रोग्य</u>म्।",
        "I",
        "Śrīmad Bhagavad Gītā 17.8",
        "श्रीमद्भगवद्गीता १७.८",
        "Roga (disease — that which breaks bodily harmony, from ruj) and ārogya (health, freedom from roga) come from ruj."
      ],
      [
        "भ<u>ग्न</u> / <u>रुग्ण</u>ः।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Rugṇaḥ (ruj + kta — broken, afflicted, diseased) is the standard past participle."
      ]
    ],
    [
      [
        "रोगः",
        "disease / illness"
      ],
      [
        "आरोग्यम्",
        "health / well-being"
      ],
      [
        "रुजा",
        "pain / sickness"
      ],
      [
        "रुग्णः",
        "sick / broken / afflicted"
      ]
    ]
  ],
  [
    774,
    "स्पृश",
    6,
    "P",
    [
      [
        "मात्रा<u>स्पर्शा</u>स्तु कौन्तेय शीतोष्णसुखदुःखदाः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.14",
        "श्रीमद्भगवद्गीता २.१४",
        "Contacts (sparśāḥ — from spṛś) of the senses with their objects give rise to cold and heat, pleasure and pain."
      ],
      [
        "सुखेन ब्रह्मसं<u>स्पर्श</u>मत्यन्तं सुखमश्नुते।",
        "I",
        "Śrīmad Bhagavad Gītā 6.28",
        "श्रीमद्भगवद्गीता ६.२८",
        "Freed from impurity, the yogī effortlessly enjoys the infinite bliss of direct contact (saṁsparśam) with Brahman."
      ]
    ],
    [
      [
        "स्पर्शः",
        "touch / contact / stop consonants in Vyākaraṇa"
      ],
      [
        "संस्पर्शः",
        "intimate contact / communion"
      ],
      [
        "स्पृष्टः",
        "touched / contacted"
      ]
    ]
  ],
  [
    779,
    "मृश",
    6,
    "P",
    [
      [
        "वि<u>मृश्य</u>ैतदशेषेण यथेच्छसि तथा कुरु।",
        "I",
        "Śrīmad Bhagavad Gītā 18.63",
        "श्रीमद्भगवद्गीता १८.६३",
        "Reflecting/deliberating (vimṛśya — vi + mṛś + lyap) thoroughly upon all this, act as you choose."
      ],
      [
        "पराम<u>र्श</u>ः / वि<u>मर्श</u>ः।",
        "V",
        "Nyāya & Vedānta Tradition",
        "न्यायवेदान्तपरम्परा",
        "Vimarśa (critical reflection) and parāmarśa (logical consideration/counsel) come from mṛś."
      ]
    ],
    [
      [
        "विमर्शः",
        "critical reflection / deep inquiry"
      ],
      [
        "परामर्शः",
        "counsel / consultation / logical synthesis"
      ],
      [
        "आमर्शः",
        "touching / pondering"
      ]
    ]
  ],
  [
    789,
    "मिल",
    6,
    "U",
    [
      [
        "स<u>म्मेल</u>नम् / <u>मिल</u>न्ति।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "In classical and Purāṇic Sanskrit, milati denotes joyful meeting, uniting, or coming together."
      ],
      [
        "नि<u>मील</u>नम् / उ<u>न्मील</u>नम्।",
        "P",
        "Stotra Tradition",
        "स्तोत्रपरम्परा",
        "Related to mīl (1P), mil/mīl gives the imagery of gathering together in harmony."
      ]
    ],
    [
      [
        "मिलनम् / सम्मेलनम्",
        "meeting / union / assembly"
      ],
      [
        "मिलितः",
        "united / met / combined"
      ]
    ]
  ],
  [
    796,
    "स्फुट",
    6,
    "P",
    [
      [
        "<u>स्फुट</u>ं भाति / परि<u>स्फुट</u>म्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Sphuṭam means clearly manifested, distinct, or fully blossomed like a lotus."
      ],
      [
        "<u>स्फोट</u>ः।",
        "V",
        "Bhartṛhari's Vākyapadīya",
        "वाक्यपदीयम्",
        "In Sanskrit philosophy of language, Sphoṭa (from sphuṭ — 'that from which meaning bursts forth clearly') is the indivisible linguistic essence."
      ]
    ],
    [
      [
        "स्फुटः",
        "clear / distinct / blossomed"
      ],
      [
        "स्फोटः",
        "bursting forth / linguistic Sphoṭa theory"
      ],
      [
        "प्रस्फुटितः",
        "fully bloomed / clearly revealed"
      ]
    ]
  ],
  [
    801,
    "स्फुर",
    6,
    "P",
    [
      [
        "हृदि <u>स्फुर</u>ति तत्त्वम्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "By the Lord's grace, transcendental realization flashes forth/shines (sphurati) spontaneously in the pure heart."
      ],
      [
        "<u>स्फूर्ति</u>ः / वि<u>स्फुर</u>णम्।",
        "I",
        "Epic & Bhakti Literature",
        "भक्तिशास्त्रम्",
        "Sphūrti denotes a sudden flash of spiritual inspiration or divine manifestation."
      ]
    ],
    [
      [
        "स्फुरणम्",
        "throbbing / gleaming / flashing into awareness"
      ],
      [
        "स्फूर्तिः",
        "inspiration / vigor / sudden spiritual flash"
      ]
    ]
  ],
  [
    810,
    "मृङ्",
    6,
    "A",
    [
      [
        "न जायते <u>म्रिय</u>ते वा कदाचिन्नायं भूत्वा भविता वा न भूयः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.20",
        "श्रीमद्भगवद्गीता २.२०",
        "The eternal soul is never born, nor does it ever die (na mriyate — Laṭ 6A of mṛṅ)."
      ],
      [
        "विद्यया<u>मृत</u>मश्नुते।",
        "S",
        "Īśāvāsya Upaniṣad 11",
        "ईशावास्योपनिषत् ११",
        "Through spiritual knowledge one attains immortality (amṛtam — na + mṛta)."
      ],
      [
        "जातस्य हि ध्रुवो <u>मृत्यु</u>र्ध्रुवं जन्म <u>मृत</u>स्य च।",
        "I",
        "Śrīmad Bhagavad Gītā 2.27",
        "श्रीमद्भगवद्गीता २.२७",
        "Certain is death (mṛtyuḥ) for the born, and certain is rebirth for the dead (mṛtasya)."
      ]
    ],
    [
      [
        "मृत्युः / मरणम्",
        "death / passing away"
      ],
      [
        "अमृतम्",
        "immortality / divine nectar"
      ],
      [
        "मर्त्यः",
        "mortal being"
      ],
      [
        "मृतः",
        "dead / departed"
      ]
    ]
  ],
  [
    811,
    "दृङ्",
    6,
    "A",
    [
      [
        "<u>आदर</u>ः / सा<u>दर</u>म्।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Always preceded by ā-, ādriyate means to honor, esteem, or treat with deep respect (ādara)."
      ],
      [
        "न <u>आद्रिय</u>ते विषयसुखम्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "The devoted sage pays no heed (na ādriyate) to fleeting material honors."
      ]
    ],
    [
      [
        "आदरः",
        "respect / reverence / careful attention"
      ],
      [
        "अनादरः",
        "disrespect / disregard"
      ],
      [
        "आदृतः",
        "honored / respected"
      ]
    ]
  ],
  [
    812,
    "धृङ्",
    6,
    "A",
    [
      [
        "कथं <u>ध्रिय</u>न्ते प्राणाः।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "In separation from Śrī Rāma, Sītā and the citizens wonder how life still endures/remains (dhriyate — Laṭ 6A of dhṛṅ)."
      ],
      [
        "स एव <u>ध्रिय</u>ते लोके यस्य धर्मः सनातनः।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "He truly endures/lives on (dhriyate) in this world whose dharma remains steadfast."
      ]
    ],
    [
      [
        "ध्रियते",
        "remains alive / endures / abides"
      ],
      [
        "धृतः",
        "sustained / held"
      ]
    ]
  ],
  [
    813,
    "जुषी",
    6,
    "A",
    [
      [
        "कुतस्त्वा कश्मलमिदं विषमे समुपस्थितम्। अनार्य<u>जुष्ट</u>मस्वर्ग्यमकीर्तिकरमर्जुन॥",
        "I",
        "Śrīmad Bhagavad Gītā 2.2",
        "श्रीमद्भगवद्गीता २.२",
        "Whence has this faint-heartedness come upon you, not practiced/cherished (anāryajuṣṭam — juṣ + kta) by the noble?"
      ],
      [
        "तज्<u>जोष</u>णादाश्वपवर्गवर्त्मनि श्रद्धा रतिर्भक्तिरनुक्रमिष्यति।",
        "P",
        "Śrīmad Bhāgavatam 3.25.25",
        "श्रीमद्भागवतम् ३.२५.२५",
        "By relishing/serving (joṣaṇāt — from juṣ) narrations of the Lord among saints, faith, taste, and devotion swiftly blossom."
      ]
    ],
    [
      [
        "जोषणम्",
        "relishing / cherishing / joyful service"
      ],
      [
        "जुष्टः",
        "practiced / frequented / favored / served"
      ]
    ]
  ],
  [
    814,
    "ओविजी",
    6,
    "A",
    [
      [
        "यस्मान्नो<u>द्विज</u>ते लोको लोकान्नो<u>द्विज</u>ते च यः।",
        "I",
        "Śrīmad Bhagavad Gītā 12.15",
        "श्रीमद्भगवद्गीता १२.१५",
        "He from whom the world suffers no agitation/fear (na udvijate — ud + vij) and who is not agitated by the world is dear to Me."
      ],
      [
        "न प्रहृष्येत्प्रियं प्राप्य नो<u>द्विजे</u>त्प्राप्य चाप्रियम्।",
        "I",
        "Śrīmad Bhagavad Gītā 5.20",
        "श्रीमद्भगवद्गीता ५.२०",
        "The wise neither exult in the pleasant nor recoil/agitate (na udvijet) upon encountering the unpleasant."
      ]
    ],
    [
      [
        "उद्वेगः",
        "anxiety / agitation / distress (ud + vij)"
      ],
      [
        "अनुद्विग्नः",
        "serene / undisturbed / composed (Gītā 2.56)"
      ]
    ]
  ],
  [
    816,
    "ओलस्जी",
    6,
    "A",
    [
      [
        "<u>लज्जा</u> / न <u>लज्ज</u>ते।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "A noble person feels moral modesty/shame (lajjate) before improper conduct, yet never feels shy in praising God."
      ],
      [
        "ल<u>ज्ज</u>यावनतमुखी।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Bowing her face in graceful modesty (lajjayā)."
      ]
    ],
    [
      [
        "लज्जा",
        "modesty / shyness / sense of shame"
      ],
      [
        "लज्जितः",
        "ashamed / bashful"
      ],
      [
        "निर्लज्जः",
        "shameless / brazen"
      ]
    ]
  ],
  [
    817,
    "रुधिर्",
    7,
    "U",
    [
      [
        "योगश्चित्तवृत्तिनि<u>रोध</u>ः।",
        "V",
        "Patañjali Yoga Sūtra 1.2",
        "पातञ्जलयोगसूत्रम् १.२",
        "Yoga is the complete stilling/restraint (nirodhaḥ — ni + rudh) of the fluctuations of the mind."
      ],
      [
        "यत्रोपरमते चित्तं नि<u>रुद्ध</u>ं योगसेवया।",
        "I",
        "Śrīmad Bhagavad Gītā 6.20",
        "श्रीमद्भगवद्गीता ६.२०",
        "When the mind, restrained (niruddham — ni + rudh + kta) by the practice of yoga, attains quietude."
      ],
      [
        "अ<u>निरुद्ध</u>ः।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Lord Viṣṇu is praised as Aniruddhaḥ — the Unobstructed One whom no force can ever hinder."
      ]
    ],
    [
      [
        "निरोधः",
        "restraint / absorption / stilling of mind"
      ],
      [
        "अवरोधः / विरोधः",
        "obstruction / opposition, contradiction"
      ],
      [
        "अनिरुद्धः",
        "Unobstructed (Name of Lord Viṣṇu / Caturvyūha)"
      ],
      [
        "अनुरोधः",
        "compliance / earnest request"
      ]
    ]
  ],
  [
    818,
    "भिदिर्",
    7,
    "U",
    [
      [
        "<u>भिद्य</u>ते हृदयग्रन्थिश्छिद्यन्ते सर्वसंशयाः।",
        "S",
        "Muṇḍaka Upaniṣad 2.2.8",
        "मुण्डकोपनिषत् २.२.८",
        "When the Supreme is beheld, the knot of the heart is pierced/split open (bhidyate — passive of bhid), and all doubts are severed."
      ],
      [
        "अ<u>भेद</u>ः / <u>भेद</u>व्यपदेशाच्च।",
        "B",
        "1.1.21",
        "१.१.२१",
        "Bheda (distinction/difference) and abheda (non-difference) are foundational terms throughout the Brahma Sūtra."
      ]
    ],
    [
      [
        "भेदः / अभेदः",
        "difference, division / non-difference, unity"
      ],
      [
        "भिन्नः",
        "broken / distinct / separate"
      ],
      [
        "उद्भिद्",
        "plant / sprout (breaking upward through soil)"
      ]
    ]
  ],
  [
    819,
    "छिदिर्",
    7,
    "U",
    [
      [
        "नैनं <u>छिन्द</u>न्ति शस्त्राणि नैनं दहति पावकः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.23",
        "श्रीमद्भगवद्गीता २.२३",
        "Weapons cannot cut/cleave (na chindanti) this eternal Ātman."
      ],
      [
        "तस्मादज्ञानसम्भूतं हृत्स्थं ज्ञानासिनात्मनः। <u>छित्त्वा</u>ैनं संशयं योगमातिष्ठोत्तिष्ठ भारत॥",
        "I",
        "Śrīmad Bhagavad Gītā 4.42",
        "श्रीमद्भगवद्गीता ४.४२",
        "Therefore, having severed (chittvā — chid + ktvā) this doubt born of ignorance with the sword of wisdom, arise and practice yoga!"
      ],
      [
        "भिद्यते हृदयग्रन्थिश्<u>छिद्य</u>न्ते सर्वसंशयाः।",
        "S",
        "Muṇḍaka Upaniṣad 2.2.8",
        "मुण्डकोपनिषत् २.२.८",
        "All doubts are completely severed (chidyante — passive of chid) upon seeing the Supreme Lord."
      ]
    ],
    [
      [
        "छेदः / विच्छेदः",
        "cutting / severance / separation"
      ],
      [
        "छिन्नः",
        "cut / severed / destroyed"
      ],
      [
        "परिच्छेदः",
        "delimitation / section / chapter"
      ]
    ]
  ],
  [
    825,
    "शिषॢ",
    7,
    "P",
    [
      [
        "यज्ञ<u>शिष्ट</u>ाशिनः सन्तो मुच्यन्ते सर्वकिल्बिषैः।",
        "I",
        "Śrīmad Bhagavad Gītā 3.13",
        "श्रीमद्भगवद्गीता ३.१३",
        "The virtuous who partake of the consecrated remnants (yajñaśiṣṭa — śiṣ + kta) of sacrifice are freed from all sins."
      ],
      [
        "<u>शेष</u>ः / अ<u>शेष</u>ेण / वि<u>शेष</u>ः।",
        "I",
        "Śrīmad Bhagavad Gītā 4.35",
        "श्रीमद्भगवद्गीता ४.३५",
        "You shall behold all beings entirely/without remainder (aśeṣeṇa — na + śeṣa) in yourself and in Me."
      ]
    ],
    [
      [
        "शेषः",
        "remainder / Ananta Śeṣa (the Eternal Cosmic Serpent)"
      ],
      [
        "विशेषः",
        "distinction / specialty / attribute (vi + śiṣ)"
      ],
      [
        "अवशेषः / उच्छिष्टम्",
        "remnant / leftover"
      ],
      [
        "विशिष्टः",
        "distinguished / qualified (e.g., Viśiṣṭādvaita)"
      ]
    ]
  ],
  [
    827,
    "भञ्जो",
    7,
    "P",
    [
      [
        "धनुर्<u>भङ्ग</u>ः / <u>बभञ्ज</u>।",
        "I",
        "Vālmīki Rāmāyaṇa · Bālakāṇḍa",
        "वाल्मीकिरामायणम् · बालकाण्डम्",
        "In Mithilā, Śrī Rāma effortlessly strung and broke (babhañja — Liṭ of bhañj) the mighty bow of Lord Śiva."
      ],
      [
        "<u>भङ्ग</u>ुरम् / अ<u>भङ्ग</u>ः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Worldly pleasures are fragile/perishable (bhaṅgura — from bhañj), whereas devotion to Hari is unbroken."
      ]
    ],
    [
      [
        "भङ्गः",
        "breaking / fracture / wave / defeat"
      ],
      [
        "भग्नः",
        "broken / shattered / defeated"
      ],
      [
        "भङ्गुरः",
        "fragile / transient"
      ]
    ]
  ],
  [
    828,
    "भुज",
    7,
    "U",
    [
      [
        "तेन त्यक्तेन <u>भुञ्जी</u>था मा गृधः कस्यस्विद्धनम्।",
        "S",
        "Īśāvāsya Upaniṣad 1",
        "ईशावास्योपनिषत् १",
        "Enjoy/partake (bhuñjīthāḥ — Vidhiliṅ 7A of bhuj) through renunciation; do not covet anyone's wealth."
      ],
      [
        "सह नाववतु। सह नौ <u>भुनक्तु</u>।",
        "S",
        "Taittirīya Upaniṣad 2.1.1",
        "तैत्तिरीयोपनिषत् २.१.१",
        "May the Lord protect us both together; may He nourish/sustain (bhunaktu — Loṭ 7P of bhuj) us both together."
      ],
      [
        "<u>भोक्ता</u>रं यज्ञतपसां सर्वलोकमहेश्वरम्।",
        "I",
        "Śrīmad Bhagavad Gītā 5.29",
        "श्रीमद्भगवद्गीता ५.२९",
        "Knowing Me as the supreme Enjoyer/Recipient (bhoktāram) of all sacrifices and austerities, one attains peace."
      ]
    ],
    [
      [
        "भोगः / उपभोगः",
        "enjoyment / experience / food offering to the Deity"
      ],
      [
        "भोजनम्",
        "meal / eating"
      ],
      [
        "भोक्ता",
        "enjoyer / experiencer"
      ],
      [
        "भुक्तिः",
        "worldly enjoyment (contrasted with mukti)"
      ]
    ]
  ],
  [
    830,
    "हिसि",
    7,
    "P",
    [
      [
        "न <u>हिनस्ति</u> आत्मनात्मानं ततो याति परां गतिम्।",
        "I",
        "Śrīmad Bhagavad Gītā 13.28",
        "श्रीमद्भगवद्गीता १३.२८",
        "Seeing the Supreme Lord equally abiding everywhere, one does not harm/injure (na hinasti) the Self by the self."
      ],
      [
        "अ<u>हिंसा</u> सत्यमक्रोधस्त्यागः शान्तिरपैशुनम्।",
        "I",
        "Śrīmad Bhagavad Gītā 16.2",
        "श्रीमद्भगवद्गीता १६.२",
        "Non-violence (ahiṁsā — na + hiṁsā), truthfulness, and freedom from anger are divine virtues."
      ]
    ],
    [
      [
        "हिंसा",
        "harm / injury / violence"
      ],
      [
        "अहिंसा",
        "non-violence / universal compassion"
      ],
      [
        "हिंस्रः",
        "violent / harmful"
      ]
    ]
  ],
  [
    834,
    "वृजी",
    7,
    "P",
    [
      [
        "वि<u>वर्जि</u>तः / परि<u>वर्ज</u>येत्।",
        "I",
        "Śrīmad Bhagavad Gītā 11.55",
        "श्रीमद्भगवद्गीता ११.५५",
        "Freed from attachment and devoid of enmity (nirvairaḥ / saṅgavarjitaḥ — vṛj + kta), My devotee comes to Me."
      ],
      [
        "<u>वर्ज</u>नीयम् / अ<u>पवर्ग</u>ः।",
        "P",
        "Śrīmad Bhāgavatam 3.25.25",
        "श्रीमद्भागवतम् ३.२५.२५",
        "Apavarga (liberation — complete cessation/exclusion of sorrow, apa + vṛj) is the supreme goal."
      ]
    ],
    [
      [
        "वर्जनम्",
        "avoiding / renouncing / excluding"
      ],
      [
        "वर्जितः",
        "devoid of / free from"
      ],
      [
        "अपवर्गः",
        "liberation / completion (apa + vṛj)"
      ]
    ]
  ],
  [
    839,
    "तनु",
    8,
    "U",
    [
      [
        "येन सर्वमिदं <u>तत</u>म्।",
        "I",
        "Śrīmad Bhagavad Gītā 2.17",
        "श्रीमद्भगवद्गीता २.१७",
        "Know That to be indestructible by which this entire universe is pervaded/stretched out (tatam — tan + kta)."
      ],
      [
        "वि<u>तनो</u>ति / स<u>न्तान</u>ः / <u>तन्तु</u>ः।",
        "S",
        "Śvetāśvatara Upaniṣad 6.10",
        "श्वेताश्वतरोपनिषत् ६.१०",
        "Just as a spider weaves out its threads (tantu — from tan), the one Supreme Lord projects the universe from His own potency."
      ]
    ],
    [
      [
        "तनुः / तनूः",
        "body / slender, subtle"
      ],
      [
        "तन्तुः / तन्त्रम्",
        "thread / loom / spiritual scripture or system"
      ],
      [
        "संतानः",
        "offspring / lineage / continuity"
      ],
      [
        "ततम् / विततम्",
        "pervaded / stretched out"
      ]
    ]
  ],
  [
    846,
    "मनु",
    8,
    "A",
    [
      [
        "<u>मनु</u>ः / <u>मानव</u>ः।",
        "I",
        "Śrīmad Bhagavad Gītā 4.1",
        "श्रीमद्भगवद्गीता ४.१",
        "Vivasvān imparted this eternal yoga to Manu (from man — the thoughtful progenitor of humanity), whence humanity is called mānava."
      ],
      [
        "<u>मनु</u>ते / <u>मनु</u>ष्यः।",
        "S",
        "Vedic Tradition",
        "वैदिकपरम्परा",
        "The 8th-class root manu ('to understand, contemplate') directly gives manute and manuṣya (the contemplative human being)."
      ]
    ],
    [
      [
        "मनुः",
        "Manu, progenitor and lawgiver of humanity"
      ],
      [
        "मनुष्यः / मानवः",
        "human being (descendant of Manu / thinking being)"
      ],
      [
        "मन्वन्तरम्",
        "cosmic epoch of a Manu"
      ]
    ]
  ],
  [
    847,
    "डुक्रीञ्",
    9,
    "U",
    [
      [
        "<u>क्री</u>तोऽस्मि भक्त्या।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "The Supreme Lord declares Himself 'purchased/won over' (krītaḥ — krī + kta) solely by the pure love of His devotees."
      ],
      [
        "<u>क्रय</u>विक्रयौ।",
        "I",
        "Mahābhārata · Śānti Parva",
        "महाभारतम् · शान्तिपर्व",
        "Kraya (buying) and vikraya (selling) are the standard Dharmaśāstra terms for commerce."
      ]
    ],
    [
      [
        "क्रयः / विक्रयः",
        "purchase / sale"
      ],
      [
        "क्रीतः",
        "purchased / bought"
      ],
      [
        "क्रेता",
        "buyer / purchaser"
      ]
    ]
  ],
  [
    848,
    "प्रीञ्",
    9,
    "U",
    [
      [
        "तेषां सततयुक्तानां भजतां <u>प्रीति</u>पूर्वकम्।",
        "I",
        "Śrīmad Bhagavad Gītā 10.10",
        "श्रीमद्भगवद्गीता १०.१०",
        "To those ever-devoted souls who worship Me with love/affection (prītipūrvakam — prīti from prī), I grant discernment."
      ],
      [
        "<u>प्रीणा</u>ति / <u>प्रिय</u>ः।",
        "I",
        "Śrīmad Bhagavad Gītā 12.14",
        "श्रीमद्भगवद्गीता १२.१४",
        "Such a devoted yogī is exceedingly dear (priyaḥ — from prī) to Me."
      ]
    ],
    [
      [
        "प्रीतिः",
        "love / affection / joy / satisfaction"
      ],
      [
        "प्रियः",
        "dear / beloved"
      ],
      [
        "प्रीतः",
        "pleased / delighted"
      ]
    ]
  ],
  [
    856,
    "पूञ्",
    9,
    "U",
    [
      [
        "गङ्गा <u>पुना</u>ति विश्वम्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "The sacred Gaṅgā, flowing from Lord Viṣṇu's lotus feet, purifies (punāti — Laṭ 9P of pūñ) the three worlds."
      ],
      [
        "<u>पूत</u>पापा यज्ञैरिष्ट्वा।",
        "I",
        "Śrīmad Bhagavad Gītā 9.20",
        "श्रीमद्भगवद्गीता ९.२०",
        "Purified of all sins (pūtapāpāḥ — pū + kta), the knowers of the three Vedas worship Me."
      ]
    ],
    [
      [
        "पूतः",
        "purified / consecrated / pure"
      ],
      [
        "पवनम्",
        "purification / winnowing"
      ],
      [
        "पावनी",
        "purifier (epithet of Gaṅgā)"
      ]
    ]
  ],
  [
    857,
    "लूञ्",
    9,
    "U",
    [
      [
        "<u>लव</u>नम् / वि<u>लून</u>ः।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Lavana means reaping/cutting a harvest; lūna (lvādi past participle taking -na by Pāṇini 8.2.44) means cut or severed."
      ],
      [
        "<u>लव</u>ः।",
        "I",
        "Vālmīki Rāmāyaṇa · Uttarakāṇḍa",
        "वाल्मीकिरामायणम् · उत्तरकाण्डम्",
        "Lava (a tiny fraction, moment, or cut piece — and the name of Śrī Rāma's son) derives from lūñ."
      ]
    ],
    [
      [
        "लवः",
        "small fragment / tiny fraction of time / Prince Lava"
      ],
      [
        "लवनम्",
        "reaping / harvesting / cutting"
      ],
      [
        "लूनः",
        "cut / reaped / severed"
      ]
    ]
  ],
  [
    868,
    "दॄ",
    9,
    "P",
    [
      [
        "हृदयानि व्य<u>दार</u>यत्।",
        "I",
        "Śrīmad Bhagavad Gītā 1.19",
        "श्रीमद्भगवद्गीता १.१९",
        "That tumultuous roar of the Pāṇḍava conches rent/shattered (vyadārayat — causative of vi + dṝ) the hearts of Dhṛtarāṣṭra's sons."
      ],
      [
        "वि<u>दार</u>णम् / <u>दीर्ण</u>ः।",
        "P",
        "Śrīmad Bhāgavatam 7.8",
        "श्रीमद्भागवतम् ७.८",
        "Lord Narasiṁha tore open (dadāra / vidārya) Hiraṇyakaśipu to protect Prahlāda."
      ]
    ],
    [
      [
        "विदारणम्",
        "tearing apart / splitting / rending"
      ],
      [
        "दीर्णः / विदीर्णः",
        "torn / split / pierced"
      ],
      [
        "दरी",
        "mountain cave / cleft"
      ]
    ]
  ],
  [
    880,
    "बन्ध",
    9,
    "P",
    [
      [
        "सत्त्वं सुखे सञ्जयति रजः कर्मणि भारत... तन्नि<u>बध्ना</u>ति भारत।",
        "I",
        "Śrīmad Bhagavad Gītā 14.8",
        "श्रीमद्भगवद्गीता १४.८",
        "Tamas, born of ignorance, binds (nibadhnāti — ni + bandh) the embodied soul through heedlessness, sloth, and sleep."
      ],
      [
        "कर्म<u>बन्ध</u>ं प्रहास्यसि।",
        "I",
        "Śrīmad Bhagavad Gītā 2.39",
        "श्रीमद्भगवद्गीता २.३९",
        "Endowed with this wisdom, O Pārtha, you shall cast off the bondage of karma (karmabandham)."
      ],
      [
        "अनादिमात्मानं <u>बद्ध</u>मिव।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "The mind alone is the cause of both bondage (bandha) and liberation (mokṣa) for human beings."
      ]
    ],
    [
      [
        "बन्धः / बन्धनम्",
        "bondage / tie / attachment"
      ],
      [
        "बन्धुः",
        "kinsman / friend / relative (Gītā 6.5)"
      ],
      [
        "बद्धः",
        "bound / fettered"
      ],
      [
        "प्रबन्धः / निबन्धः",
        "composition / treatise (e.g., Divya Prabandham)"
      ]
    ]
  ],
  [
    6,
    "मन्थ",
    1,
    "P",
    [
      [
        "समुद्र<u>मन्थ</u>नम् / <u>ममन्थु</u>ः।",
        "P",
        "Śrīmad Bhāgavatam 8.7",
        "श्रीमद्भागवतम् ८.७",
        "Using Mount Mandara as the churning rod and Lord Kūrma as pivot, the devas and asuras churned (mamanthuḥ) the Ocean of Milk for nectar."
      ],
      [
        "प्र<u>माथी</u>नि हरन्ति प्रसभं मनः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.60",
        "श्रीमद्भगवद्गीता २.६०",
        "The turbulent, churning (pramāthīni — pra + math) senses forcibly sweep away even a striving sage's mind."
      ]
    ],
    [
      [
        "मन्थनम्",
        "churning / deep reflection"
      ],
      [
        "प्रमाथी",
        "turbulent / agitating"
      ],
      [
        "मथितम्",
        "churned / buttermilk"
      ]
    ]
  ],
  [
    882,
    "ग्रन्थ",
    9,
    "P",
    [
      [
        "भिद्यते हृदय<u>ग्रन्थि</u>श्छिद्यन्ते सर्वसंशयाः।",
        "S",
        "Muṇḍaka Upaniṣad 2.2.8",
        "मुण्डकोपनिषत् २.२.८",
        "When the Supreme Lord is realized, the knot of the heart (hṛdaya-granthiḥ — from granth) is pierced."
      ],
      [
        "<u>ग्रन्थ</u>ः / <u>ग्रथ</u>नम्।",
        "V",
        "Classical Śāstra Tradition",
        "शास्त्रपरम्परा",
        "Grantha (a scripture or book — literally verses strung/bound together) derives from granth."
      ]
    ],
    [
      [
        "ग्रन्थः",
        "scripture / book / literary treatise"
      ],
      [
        "ग्रन्थिः",
        "knot / psychic knot of ego (hṛdaya-granthi)"
      ],
      [
        "ग्रथितः",
        "strung together / composed"
      ]
    ]
  ],
  [
    884,
    "मृद",
    9,
    "P",
    [
      [
        "<u>मृद</u>्नाति / प्र<u>मर्द</u>नम्।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Mṛdnāti means to crush, press, or trample down obstacles and foes."
      ],
      [
        "<u>मृदु</u>ः / <u>मार्द</u>वम्।",
        "I",
        "Śrīmad Bhagavad Gītā 16.2",
        "श्रीमद्भगवद्गीता १६.२",
        "Mārdavam (gentleness, tenderness of heart — from mṛdu, linked to mṛd) is counted among the divine virtues."
      ]
    ],
    [
      [
        "मर्दनम् / प्रमर्दनम्",
        "crushing / pressing / subduing"
      ],
      [
        "मृदुः",
        "soft / gentle / tender"
      ],
      [
        "मार्दवम्",
        "gentleness / softness of heart"
      ]
    ]
  ],
  [
    892,
    "मुष",
    9,
    "P",
    [
      [
        "<u>मुष्णा</u>ति / <u>मोष</u>ः।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Sensory delusion steals away (muṣṇāti) a person's clarity and discrimination."
      ],
      [
        "अ<u>मोष</u>ः / परि<u>मोष</u>णम्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Parimoṣaṇa (robbing/depriving) appears when warning against ego stealing the merit of good deeds."
      ]
    ],
    [
      [
        "मोषणम् / परिमोषणम्",
        "stealing / robbing / depriving"
      ],
      [
        "मूषिकः",
        "mouse / rat (the little thief)"
      ]
    ]
  ],
  [
    894,
    "चुर",
    10,
    "P",
    [
      [
        "<u>चोर</u>यति / अ<u>स्तेय</u>म्।",
        "V",
        "Pāṇinian Dhātupāṭha (Curādi)",
        "पाणिनीयधातुपाठः (चुरादिः)",
        "Cura ('to steal', corayati) is the head root of the 10th conjugation (Curādi-gaṇa), taking svārtha ṇic."
      ],
      [
        "चित्त<u>चोर</u>ः / नवनीत<u>चोर</u>ः।",
        "P",
        "Śrīmad Bhāgavatam 10.8 (Tradition)",
        "श्रीमद्भागवतम् १०.८ (परम्परा)",
        "In Vaiṣṇava devotion, child Kṛṣṇa is lovingly adored as Navanīta-cora (butter-thief) and Citta-cora (stealer of devotees' hearts)."
      ]
    ],
    [
      [
        "चोरः",
        "thief / stealer of hearts"
      ],
      [
        "चौर्यम्",
        "theft"
      ],
      [
        "चुरादिः",
        "10th verbal class (Gaṇa 10)"
      ]
    ]
  ],
  [
    895,
    "चिति",
    10,
    "P",
    [
      [
        "अनन्याश्<u>चिन्त</u>यन्तो मां ये जनाः पर्युपासते।",
        "I",
        "Śrīmad Bhagavad Gītā 9.22",
        "श्रीमद्भगवद्गीता ९.२२",
        "Those exclusive devotees who constantly meditate/think (cintayantaḥ — śatṛ of citi 10P) upon Me, I personally protect."
      ],
      [
        "अ<u>चिन्त्य</u>रूपम्।",
        "I",
        "Śrīmad Bhagavad Gītā 8.9",
        "श्रीमद्भगवद्गीता ८.९",
        "One should meditate on the Omniscient Ancient One of inconceivable (acintya — na + citi + yat) divine form."
      ]
    ],
    [
      [
        "चिन्ता",
        "thought / deep contemplation / worry"
      ],
      [
        "चिन्तनम्",
        "reflection / constant remembrance"
      ],
      [
        "अचिन्त्यः",
        "inconceivable (beyond limited human logic)"
      ],
      [
        "निश्चिन्तः",
        "free from anxiety"
      ]
    ]
  ],
  [
    897,
    "लक्ष",
    10,
    "P",
    [
      [
        "प्रणवो धनुः शरो ह्यात्मा ब्रह्म तल्<u>लक्ष्य</u>मुच्यते।",
        "S",
        "Muṇḍaka Upaniṣad 2.2.4",
        "मुण्डकोपनिषत् २.२.४",
        "Oṁ is the bow, the soul is the arrow, and Brahman is declared to be the target/aim (lakṣyam — from lakṣ)."
      ],
      [
        "<u>लक्षण</u>म् / <u>लक्ष</u>यति।",
        "P",
        "Śrīmad Bhāgavatam 7.5.24",
        "श्रीमद्भागवतम् ७.५.२४",
        "Navalakṣaṇā bhaktiḥ — devotion marked by nine defining characteristics (lakṣaṇa — from lakṣ)."
      ]
    ],
    [
      [
        "लक्ष्यम्",
        "aim / goal / target"
      ],
      [
        "लक्षणम्",
        "defining characteristic / sign / auspicious mark"
      ],
      [
        "लक्ष्मीः",
        "Goddess Lakṣmī (radiant fortune & grace)"
      ],
      [
        "उपलक्षणम्",
        "synecdoche / secondary indication"
      ]
    ]
  ],
  [
    898,
    "भक्ष",
    10,
    "P",
    [
      [
        "<u>भक्ष</u>यति / अ<u>भक्ष्य</u>म्।",
        "I",
        "Mahābhārata & Dharmaśāstra",
        "महाभारतम् / धर्मशास्त्रम्",
        "Bhakṣya (fit, pure food) and abhakṣya (forbidden food) define dietary ethics in Dharmaśāstra."
      ],
      [
        "भक्ष्यभोज्यलेह्यचोष्याणि।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "The fourfold consecrated food offerings (naivedya) include bhakṣya (solid foods to be chewed/eaten)."
      ]
    ],
    [
      [
        "भक्षणम्",
        "eating / consuming"
      ],
      [
        "भक्ष्यम्",
        "edible / chewable food"
      ],
      [
        "भक्षकः",
        "eater / consumer"
      ]
    ]
  ],
  [
    903,
    "पीड",
    10,
    "P",
    [
      [
        "<u>पीड</u>या परया युक्ताः।",
        "I",
        "Śrīmad Bhagavad Gītā 17.19",
        "श्रीमद्भगवद्गीता १७.१९",
        "Austerity practiced with foolish obstinacy for self-torture (ātmano pīḍayā — from pīḍ) or to harm others is tāmasika."
      ],
      [
        "परोपकारः पुण्याय पापाय पर<u>पीड</u>नम्।",
        "P",
        "Purāṇic Maxim (Vyāsa-vacanam)",
        "पुराणवचनम्",
        "Helping others is the essence of merit; causing pain/harm to others (parapīḍanam) is the essence of sin."
      ]
    ],
    [
      [
        "पीडा",
        "pain / suffering / affliction"
      ],
      [
        "पीडनम्",
        "oppressing / harming / pressing"
      ],
      [
        "पीडितः",
        "afflicted / pained / troubled"
      ]
    ]
  ],
  [
    913,
    "छद",
    10,
    "P",
    [
      [
        "नाहं प्रकाशः सर्वस्य योगमायासमावृतः... आ<u>च्छाद</u>यति।",
        "I",
        "Śrīmad Bhagavad Gītā 7.25 (Context)",
        "श्रीमद्भगवद्गीता ७.२५ (प्रसङ्गः)",
        "In Vedānta, ācchādana (ā + chad) describes the veiling potency of ignorance covering the true Self."
      ],
      [
        "<u>छन्द</u>ः / छद्म।",
        "S",
        "Taittirīya Upaniṣad",
        "तैत्तिरीयोपनिषत्",
        "Chandas (Vedic meter/hymn — traditional Nirukta link to chad, 'that which shields the reciter') protects those who recite it."
      ]
    ],
    [
      [
        "आच्छादनम्",
        "covering / clothing / veiling"
      ],
      [
        "छत्रम्",
        "royal umbrella / parasol"
      ],
      [
        "छद्म",
        "disguise / pretext / deceit"
      ]
    ]
  ],
  [
    917,
    "तड",
    10,
    "P",
    [
      [
        "<u>ताड</u>यति / <u>ताड</u>नम्।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "In epic battle scenes, tāḍayati means to strike with a mace, club, or arrow."
      ],
      [
        "<u>तडित्</u> (विद्युत्)।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Taḍit (flashing lightning) is compared to the radiant golden garment of Lord Kṛṣṇa against His dark rain-cloud complexion."
      ]
    ],
    [
      [
        "ताडनम्",
        "beating / striking / chastising"
      ],
      [
        "तडित्",
        "lightning"
      ]
    ]
  ],
  [
    921,
    "क्षल",
    10,
    "P",
    [
      [
        "पादप्र<u>क्षाल</u>नम्।",
        "P",
        "Śrīmad Bhāgavatam 10.80",
        "श्रीमद्भागवतम् १०.८०",
        "When Sudāmā arrived at Dvārakā, Lord Kṛṣṇa personally washed (prakṣālayāmāsa — pra + kṣal) his feet with deep affection."
      ],
      [
        "पापप्र<u>क्षाल</u>नम्।",
        "P",
        "Purāṇa Tradition",
        "पुराणपरम्परा",
        "Prakṣālana denotes thorough washing and ritual purification of hands, feet, or sins."
      ]
    ],
    [
      [
        "प्रक्षालनम्",
        "washing thoroughly / rinsing / cleansing"
      ],
      [
        "क्षालितः",
        "washed clean"
      ]
    ]
  ],
  [
    923,
    "तुल",
    10,
    "P",
    [
      [
        "<u>तुल्य</u>निन्दास्तुतिर्मौनी सन्तुष्टो येन केनचित्।",
        "I",
        "Śrīmad Bhagavad Gītā 12.19",
        "श्रीमद्भगवद्गीता १२.१९",
        "Equal/balanced (tulya — from tul) in praise and blame, silent, and content with whatever comes—that devotee is dear to Me."
      ],
      [
        "अ<u>तुल</u>ः शरभो भीमः।",
        "I",
        "Śrī Viṣṇu Sahasranāma",
        "श्रीविष्णुसहस्रनाम",
        "Lord Viṣṇu is praised as Atulaḥ — the Matchless One beyond all comparison or weighing."
      ]
    ],
    [
      [
        "तुला",
        "balance / scales / measure"
      ],
      [
        "तुलना",
        "comparison / weighing"
      ],
      [
        "तुल्यः / अतुलः",
        "equal, comparable / matchless, incomparable"
      ]
    ]
  ],
  [
    927,
    "सान्त्व",
    10,
    "P",
    [
      [
        "<u>सान्त्व</u>यन् मधुरैर्वाक्यैः।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Consoling/soothing (sāntvayan — śatṛ of sāntva) Bharata and Kauśalyā with gentle, compassionate words."
      ],
      [
        "<u>सान्त्व</u>नम्।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Sāntvana (gentle conciliation and reassurance) is the first diplomatic and compassionate resort of a noble ruler."
      ]
    ],
    [
      [
        "सान्त्वनम् / सान्त्वना",
        "consolation / soothing / gentle reassurance"
      ],
      [
        "सान्त्वितः",
        "consoled / appeased"
      ]
    ]
  ],
  [
    928,
    "मान",
    10,
    "P",
    [
      [
        "<u>माना</u>पमानयोस्तुल्यः।",
        "I",
        "Śrīmad Bhagavad Gītā 14.25",
        "श्रीमद्भगवद्गीता १४.२५",
        "Balanced in honor (māna — from mān) and dishonor (apamāna), the sage transcends the three guṇas."
      ],
      [
        "अ<u>मानि</u>त्वमदम्भित्वम्।",
        "I",
        "Śrīmad Bhagavad Gītā 13.8",
        "श्रीमद्भगवद्गीता १३.८",
        "Humility—freedom from craving honor (amānitvam)—stands first in Kṛṣṇa's definition of true knowledge."
      ]
    ],
    [
      [
        "मानः / सम्मानः",
        "honor / respect / pride"
      ],
      [
        "अपमानः",
        "insult / dishonor"
      ],
      [
        "अभिमानः",
        "ego / false pride / self-conceit"
      ],
      [
        "माननीयः",
        "honorable / venerable"
      ]
    ]
  ],
  [
    929,
    "चुद",
    10,
    "P",
    [
      [
        "तत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि। धियो यो नः प्र<u>चोद</u>यात्॥",
        "S",
        "Gāyatrī Mantra · Ṛgveda 3.62.10",
        "गायत्रीमन्त्रः · ऋग्वेदः ३.६२.१०",
        "We meditate upon the adorable splendor of the Divine Savitṛ; may He illumine and inspire/impel (pracodayāt — pra + cud) our intellects!"
      ],
      [
        "<u>चोद</u>नालक्षणोऽर्थो धर्मः।",
        "V",
        "Jaimini Mīmāṁsā Sūtra 1.1.2",
        "जैमिनीयमीमांसासूत्रम् १.१.२",
        "Dharma is that supreme good indicated by Vedic injunction (codanā — from cud)."
      ]
    ],
    [
      [
        "चोदना",
        "Vedic injunction / prompting / inspiration"
      ],
      [
        "प्रचोदनम्",
        "inspiring / awakening / impelling"
      ]
    ]
  ],
  [
    930,
    "पाल",
    10,
    "P",
    [
      [
        "प्रजां धर्मेण <u>पाल</u>यति।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "A righteous king protects and nurtures (pālayati) his citizens according to dharma."
      ],
      [
        "गो<u>पाल</u>ः / प्रति<u>पाल</u>नम्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Pālanam (protection, maintenance, and keeping one's sacred vow) is central to rāja-dharma and bhakti."
      ]
    ],
    [
      [
        "पालनम्",
        "protection / maintenance / keeping a vow"
      ],
      [
        "पालकः",
        "protector / guardian / sustainer"
      ],
      [
        "प्रतिपालनम्",
        "cherishing / fulfilling / guarding"
      ]
    ]
  ],
  [
    939,
    "पूज",
    10,
    "P",
    [
      [
        "देवद्विजगुरुप्राज्ञ<u>पूज</u>नं शौचमार्जवम्।",
        "I",
        "Śrīmad Bhagavad Gītā 17.14",
        "श्रीमद्भगवद्गीता १७.१४",
        "Worship/reverence (pūjanam) of the Lord, brāhmaṇas, gurus, and the wise is austerity of the body."
      ],
      [
        "अ<u>पूज्य</u>ो यत्र <u>पूज्य</u>ते / <u>पूज</u>ार्हौ।",
        "I",
        "Śrīmad Bhagavad Gītā 2.4",
        "श्रीमद्भगवद्गीता २.४",
        "Bhīṣma and Droṇa are supremely worthy of worship and reverence (pūjārhau — from pūj)."
      ]
    ],
    [
      [
        "पूजा / पूजनम्",
        "devotional worship / ceremonial adoration"
      ],
      [
        "पूज्यः / पूजनीयः",
        "venerable / worthy of reverence"
      ],
      [
        "पूजकः",
        "worshipper / priest"
      ]
    ]
  ],
  [
    946,
    "कॄत",
    10,
    "P",
    [
      [
        "सततं <u>कीर्त</u>यन्तो मां यतन्तश्च दृढव्रताः।",
        "I",
        "Śrīmad Bhagavad Gītā 9.14",
        "श्रीमद्भगवद्गीता ९.१४",
        "Always glorifying/chanting (kīrtayantaḥ — śatṛ of kṝt 10P) My names and glories, firm in their vows, the great souls worship Me."
      ],
      [
        "श्रवणं <u>कीर्त</u>नं विष्णोः स्मरणं पादसेवनम्।",
        "P",
        "Śrīmad Bhāgavatam 7.5.23",
        "श्रीमद्भागवतम् ७.५.२३",
        "Glorifying and chanting the names and pastimes of Lord Viṣṇu (kīrtanam) is the second limb of ninefold bhakti."
      ],
      [
        "कलेर्दोषनिधे राजन्नस्ति ह्येको महान्गुणः। <u>कीर्त</u>नादेव कृष्णस्य मुक्तसङ्गः परं व्रजेत्॥",
        "P",
        "Śrīmad Bhāgavatam 12.3.51",
        "श्रीमद्भागवतम् १२.३.५१",
        "Kali-yuga has one supreme virtue: simply by chanting/glorifying (kīrtanāt) Śrī Kṛṣṇa, one becomes free from all bondage and attains the Supreme."
      ]
    ],
    [
      [
        "कीर्तनम् / सङ्कीर्तनम्",
        "glorifying / congregational chanting of the Lord's names"
      ],
      [
        "कीर्तिः",
        "glory / fame / spiritual renown"
      ],
      [
        "अनुकीर्तनम्",
        "recounting / singing praises"
      ]
    ]
  ],
  [
    963,
    "मत्रि",
    10,
    "A",
    [
      [
        "<u>मन्त्र</u>यते / <u>मन्त्र</u>ः।",
        "I",
        "Vālmīki Rāmāyaṇa · Yuddhakāṇḍa",
        "वाल्मीकिरामायणम् · युद्धकाण्डम्",
        "Before crossing to Laṅkā, Śrī Rāma consulted/deliberated (mantrayāmāsa) with Sugrīva, Vibhīṣaṇa, and Hanumān."
      ],
      [
        "आ<u>मन्त्र</u>णम् / <u>मन्त्र</u>णा।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Mantraṇā (confidential royal counsel) and āmantraṇa (cordial invitation) derive from matri 10A."
      ]
    ],
    [
      [
        "मन्त्रणा",
        "counsel / confidential consultation"
      ],
      [
        "मन्त्री",
        "royal minister / counselor"
      ],
      [
        "आमन्त्रणम्",
        "invitation / addressing (vocative in grammar)"
      ]
    ]
  ],
  [
    975,
    "कुत्स",
    10,
    "A",
    [
      [
        "न <u>कुत्स</u>येत्परान्।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "A wise person does not revile or belittle (na kutsayet) others."
      ],
      [
        "<u>कुत्सि</u>तम्।",
        "V",
        "Pāṇinian Dhātupāṭha & Vyākaraṇa",
        "पाणिनीयव्याकरणम्",
        "Kutsita (censured, contemptible, base — from kuts) is a standard term across Vyākaraṇa and Dharmaśāstra."
      ]
    ],
    [
      [
        "कुत्सा",
        "censure / contempt / reproach"
      ],
      [
        "कुत्सितः",
        "contemptible / base / censured"
      ]
    ]
  ],
  [
    978,
    "वञ्चु",
    10,
    "A",
    [
      [
        "न <u>वञ्च</u>येतात्मानम्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "One who neglects spiritual inquiry while possessing a human birth cheats/deceives (vañcayate) oneself."
      ],
      [
        "<u>वञ्च</u>ना / अ<u>वञ्च</u>कः।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Vañcanā (deception, fraud) is the opposite of ārjava (straightforwardness)."
      ]
    ],
    [
      [
        "वञ्चना",
        "deception / cheating / fraud"
      ],
      [
        "वञ्चकः",
        "deceiver / cheat"
      ],
      [
        "वञ्चितः",
        "deceived / deprived of"
      ]
    ]
  ],
  [
    985,
    "शब्द",
    10,
    "P",
    [
      [
        "ब्रह्मेति परमात्मेति भगवानिति <u>शब्द्य</u>ते।",
        "P",
        "Śrīmad Bhāgavatam 1.2.11",
        "श्रीमद्भागवतम् १.२.११",
        "The one non-dual Absolute Truth is designated/called (śabdyate — passive of śabd 10P) Brahman, Paramātmā, and Bhagavān."
      ],
      [
        "सत्त्वं विशुद्धं वसुदेव<u>शब्दि</u>तम्।",
        "P",
        "Śrīmad Bhāgavatam 4.3.23",
        "श्रीमद्भागवतम् ४.३.२३",
        "Pure unalloyed sattva is called/named (śabditam) Vasudeva."
      ]
    ],
    [
      [
        "शब्दः",
        "word / sound / Vedic verbal testimony (Śabda-pramāṇa)"
      ],
      [
        "शब्दब्रह्म",
        "Vedic revelation / sacred sound-manifestation of Brahman"
      ],
      [
        "शब्दितः",
        "called / designated / proclaimed"
      ]
    ]
  ],
  [
    995,
    "घुषिर्",
    10,
    "P",
    [
      [
        "स <u>घोष</u>ो धार्तराष्ट्राणां हृदयानि व्यदारयत्।",
        "I",
        "Śrīmad Bhagavad Gītā 1.19",
        "श्रीमद्भगवद्गीता १.१९",
        "That resounding roar (ghoṣaḥ — from ghuṣ) rent the hearts of the Kauravas."
      ],
      [
        "उद्<u>घोष</u>यति / <u>घोष</u>णा।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Udghoṣayati means to proclaim aloud; Vraja-ghoṣa denotes the cowherd settlement of Vṛndāvana."
      ]
    ],
    [
      [
        "घोषः / उद्घोषः",
        "roar / proclamation / voiced sound in phonetics"
      ],
      [
        "घोषणा",
        "public announcement / declaration"
      ],
      [
        "निर्घोषः",
        "thunderous sound"
      ]
    ]
  ],
  [
    999,
    "मोक्ष",
    10,
    "P",
    [
      [
        "अहं त्वा सर्वपापेभ्यो <u>मोक्ष</u>यिष्यामि मा शुचः।",
        "I",
        "Śrīmad Bhagavad Gītā 18.66",
        "श्रीमद्भगवद्गीता १८.६६",
        "Surrender to Me alone; I shall completely deliver/liberate (mokṣayiṣyāmi) you from all sins—do not grieve."
      ],
      [
        "धर्मार्थकाम<u>मोक्षा</u>णाम्।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Mokṣa (final liberation from saṁsāra) is the fourth and highest of the four Puruṣārthas."
      ]
    ],
    [
      [
        "मोक्षः",
        "final liberation / spiritual emancipation"
      ],
      [
        "मोक्षणम्",
        "releasing / freeing / rescuing"
      ]
    ]
  ],
  [
    1006,
    "भू",
    10,
    "P",
    [
      [
        "तस्य <u>भाव</u>यतः / <u>भाव</u>ना।",
        "I",
        "Śrīmad Bhagavad Gītā 2.66",
        "श्रीमद्भगवद्गीता २.६६",
        "For one without contemplation/meditative cultivation (abhāvayataḥ — na + bhū 10P), there is no peace (bhāvanā)."
      ],
      [
        "परस्परं <u>भाव</u>यन्तः श्रेयः परमवाप्स्यथ।",
        "I",
        "Śrīmad Bhagavad Gītā 3.11",
        "श्रीमद्भगवद्गीता ३.११",
        "Nourishing and honoring (bhāvayantaḥ) one another in sacrifice, humanity and the devas attain supreme good."
      ]
    ],
    [
      [
        "भावना",
        "meditative contemplation / inner attitude / cultivation"
      ],
      [
        "प्रभावः / सद्भावः",
        "majesty / pure goodwill"
      ],
      [
        "भावितः",
        "infused / contemplated / cultivated"
      ]
    ]
  ],
  [
    1007,
    "कृप",
    10,
    "P",
    [
      [
        "सङ्<u>कल्प</u>प्रभवान्कामांस्त्यक्त्वा सर्वानशेषतः।",
        "I",
        "Śrīmad Bhagavad Gītā 6.24",
        "श्रीमद्भगवद्गीता ६.२४",
        "Relinquishing completely all desires born of mental imagination/resolve (saṅkalpa — sam + kḷp/kṛp)."
      ],
      [
        "<u>कल्प</u>यति / परि<u>कल्प</u>ना।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Kalpayati (10P) means to conceive, arrange, ordain, or mentally visualize in worship (mānasa-pūjā)."
      ]
    ],
    [
      [
        "कल्पना",
        "conception / visualization / arrangement"
      ],
      [
        "परिकल्पना",
        "hypothesis / careful arrangement"
      ],
      [
        "विकल्पः",
        "conceptual construct / alternative"
      ]
    ]
  ],
  [
    1020,
    "कथ",
    10,
    "P",
    [
      [
        "<u>कथ</u>यन्तश्च मां नित्यं तुष्यन्ति च रमन्ति च।",
        "I",
        "Śrīmad Bhagavad Gītā 10.9",
        "श्रीमद्भगवद्गीता १०.९",
        "Ever conversing about and narrating (kathayantaḥ — śatṛ of katha 10P) My glories, My devotees rejoice."
      ],
      [
        "शृण्वतां स्व<u>कथा</u>ः कृष्णः पुण्यश्रवणकीर्तनः।",
        "P",
        "Śrīmad Bhāgavatam 1.2.17",
        "श्रीमद्भागवतम् १.२.१७",
        "Śrī Kṛṣṇa purifies the hearts of all who listen to His sacred narrations (svakathāḥ)."
      ]
    ],
    [
      [
        "कथा",
        "sacred narration / story / discourse (e.g., Hari-kathā)"
      ],
      [
        "कथनम्",
        "telling / narrating / exposition"
      ],
      [
        "कथादिः",
        "adanta subgroup of Curādi (Gaṇa 10)"
      ]
    ]
  ],
  [
    1022,
    "गण",
    10,
    "P",
    [
      [
        "न <u>गण</u>यति दुःखम्।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "A resolute soul does not even count/heed (na gaṇayati) minor hardships on the path of dharma."
      ],
      [
        "<u>गण</u>ः / <u>गण</u>पतिः / <u>गण</u>ितम्।",
        "S",
        "Vedic & Śāstra Tradition",
        "वैदिकशास्त्रपरम्परा",
        "Gaṇa (group, verbal class in Pāṇini's Dhātupāṭha), Gaṇapati (Lord of all hosts), and Gaṇita (mathematics) derive from gaṇa."
      ]
    ],
    [
      [
        "गणना / गणितम्",
        "counting, reckoning / mathematics"
      ],
      [
        "गणः",
        "group / host / verbal conjugation class (10 gaṇas)"
      ],
      [
        "अगणितः",
        "countless / immeasurable"
      ]
    ]
  ],
  [
    1029,
    "रच",
    10,
    "P",
    [
      [
        "वि<u>रचि</u>तः / <u>रच</u>ना।",
        "V",
        "Classical Śāstra Tradition",
        "शास्त्रपरम्परा",
        "Viracitaḥ (vi + rac + kta — composed/authored by) is the classic colophon formula of Sanskrit treatises (e.g., Śrīla Jīva Gosvāmī-viracitaḥ)."
      ],
      [
        "<u>रच</u>नम् / वि<u>रच</u>यति।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Racayati describes artfully arranging garlands, poetic verses, or cosmic architecture."
      ]
    ],
    [
      [
        "रचना",
        "composition / arrangement / creation"
      ],
      [
        "विरचितः",
        "composed / authored by"
      ]
    ]
  ],
  [
    1036,
    "स्पृह",
    10,
    "P",
    [
      [
        "न मां कर्माणि लिम्पन्ति न मे कर्मफले <u>स्पृहा</u>।",
        "I",
        "Śrīmad Bhagavad Gītā 4.14",
        "श्रीमद्भगवद्गीता ४.१४",
        "Actions do not bind Me, nor have I any longing/craving (spṛhā) for the fruits of action."
      ],
      [
        "विहाय कामान्यः सर्वान्पुमांश्चरति निः<u>स्पृह</u>ः।",
        "I",
        "Śrīmad Bhagavad Gītā 2.71",
        "श्रीमद्भगवद्गीता २.७१",
        "Living free from all selfish longing (niḥspṛhaḥ), one attains supreme peace."
      ]
    ],
    [
      [
        "स्पृहा",
        "longing / eager desire (governs dative by 1.4.36)"
      ],
      [
        "निःस्पृहः",
        "desireless / content / free from longing"
      ],
      [
        "स्पृहणीयः",
        "enviable / admirable / desirable"
      ]
    ]
  ],
  [
    1038,
    "सूच",
    10,
    "P",
    [
      [
        "<u>सूच</u>यति / <u>सूच</u>ना।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Sūcayati means to indicate, reveal, point out, or foreshadow coming events."
      ],
      [
        "<u>सूची</u> / <u>सूच</u>कः।",
        "V",
        "Śāstra Tradition",
        "शास्त्रपरम्परा",
        "Sūcī (needle / index / catalog) and sūcaka (indicator) derive from sūca 10P."
      ]
    ],
    [
      [
        "सूचना",
        "indication / intimation / notice"
      ],
      [
        "सूचकः",
        "indicator / informant"
      ],
      [
        "सूची",
        "needle / table of contents / index"
      ]
    ]
  ],
  [
    1046,
    "गवेष",
    10,
    "P",
    [
      [
        "सत्यं <u>गवेष</u>यति।",
        "I",
        "Vālmīki Rāmāyaṇa · Kiṣkindhākāṇḍa",
        "वाल्मीकिरामायणम् · किष्किन्धाकाण्डम्",
        "Gaveṣa (etymologically 'searching for lost cows' -> searching earnestly) describes the vānaras searching (gaveṣayantaḥ) for Sītā."
      ],
      [
        "<u>गवेष</u>णा।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Gaveṣaṇā denotes diligent spiritual search and scholarly research."
      ]
    ],
    [
      [
        "गवेषणा / गवेषणम्",
        "earnest search / inquiry / research"
      ],
      [
        "गवेषकः",
        "seeker / researcher"
      ]
    ]
  ],
  [
    1057,
    "मृग",
    10,
    "A",
    [
      [
        "कथां <u>मृग</u>यते / <u>मृग</u>या।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Mṛgayate (āgarvīya 10A) means to eagerly seek, trace, or hunt out—used both for royal hunting and for sages seeking the Lord's lotus feet."
      ],
      [
        "पदानि <u>मृग</u>यन्त्यः।",
        "P",
        "Śrīmad Bhāgavatam 10.30",
        "श्रीमद्भागवतम् १०.३०",
        "Tracing/seeking (mṛgayantyaḥ) Śrī Kṛṣṇa's footprints through the forests of Vṛndāvana."
      ]
    ],
    [
      [
        "मृगः",
        "deer / forest animal (that which is sought)"
      ],
      [
        "मृगया",
        "hunting / quest"
      ],
      [
        "मृगणा",
        "earnest searching / tracking"
      ]
    ]
  ],
  [
    1080,
    "दण्ड",
    10,
    "P",
    [
      [
        "<u>दण्ड</u>ो दमयतामस्मि नीतिरस्मि जिगीषताम्।",
        "I",
        "Śrīmad Bhagavad Gītā 10.38",
        "श्रीमद्भगवद्गीता १०.३८",
        "Among subduers I am the rod of justice (daṇḍaḥ); among seekers of victory I am statesmanship."
      ],
      [
        "<u>दण्ड</u>वत्प्रणामः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Daṇḍavat-praṇāma (falling flat like a staff in complete humble prostration) derives from daṇḍa."
      ]
    ],
    [
      [
        "दण्डः",
        "staff / scepter of justice / punishment / sannyāsī's rod"
      ],
      [
        "दण्डनम्",
        "punishing / disciplining"
      ],
      [
        "दण्डवत्",
        "full prostration like a fallen staff"
      ]
    ]
  ],
  [
    1089,
    "वर्ण",
    10,
    "P",
    [
      [
        "<u>वर्ण</u>यन्ति महात्मानो गुणान् हरेः।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "Great sages joyfully describe and extol (varṇayanti) the transcendental qualities of Lord Hari."
      ],
      [
        "चातुर्<u>वर्ण्य</u>ं मया सृष्टं गुणकर्मविभागशः।",
        "I",
        "Śrīmad Bhagavad Gītā 4.13",
        "श्रीमद्भगवद्गीता ४.१३",
        "The fourfold social order (cāturvarṇyam — varṇa) was arranged by Me according to innate qualities and work."
      ]
    ],
    [
      [
        "वर्णनम् / वर्णना",
        "vivid description / praising / elaboration"
      ],
      [
        "वर्णः",
        "color / phoneme, letter / social vocation"
      ],
      [
        "सुवर्णम्",
        "gold (of beautiful color)"
      ]
    ]
  ],
  [
    2,
    "चिती",
    1,
    "P",
    [
      [
        "सच्चिदानन्दः (सत् + <u>चित्</u> + आनन्दः)।",
        "S",
        "Upaniṣad & Vedānta Tradition",
        "उपनिषद्वेदान्तपरम्परा",
        "Cit (pure self-luminous Consciousness, from citī) is the middle pillar of Brahman's nature as Sat-Cit-Ānanda."
      ],
      [
        "<u>चेत</u>ना / अ<u>चेत</u>नम्।",
        "I",
        "Śrīmad Bhagavad Gītā 10.22",
        "श्रीमद्भगवद्गीता १०.२२",
        "Among living beings I am consciousness (cetanā — from citī)."
      ]
    ],
    [
      [
        "चित् / चितिः",
        "pure Consciousness / awareness"
      ],
      [
        "चित्तम्",
        "mind-stuff / heart / inner consciousness"
      ],
      [
        "चेतना",
        "sentience / conscious awareness"
      ],
      [
        "सचेतः / अचेतनः",
        "conscious, alert / insentient"
      ]
    ]
  ],
  [
    10,
    "खादृ",
    1,
    "P",
    [
      [
        "<u>खाद</u>न् / <u>खाद्य</u>म्।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Khādati is the everyday epic and Purāṇic verb for eating or consuming solid food."
      ],
      [
        "अन्नं <u>खाद</u>ति।",
        "V",
        "Pāṇinian Tradition",
        "पाणिनीयपरम्परा",
        "Khādṛ (1P, seṭ) contrasts with ad (2P, aniṭ) and aś (9P) as the primary root for chewing/eating."
      ]
    ],
    [
      [
        "खादनम्",
        "eating / chewing"
      ],
      [
        "खाद्यम्",
        "food / eatables"
      ]
    ]
  ],
  [
    11,
    "गद",
    1,
    "P",
    [
      [
        "इदं च ते <u>गदा</u>मि / नि<u>गद</u>न्ति।",
        "P",
        "Śrīmad Bhāgavatam",
        "श्रीमद्भागवतम्",
        "With ni-, nigadati ('declares clearly, expounds') is a favorite narrative verb across the Purāṇas and epics."
      ],
      [
        "<u>गद्य</u>म् / <u>गद</u>ः।",
        "V",
        "Sanskrit Literary Tradition",
        "साहित्यशास्त्रम्",
        "Gadyam (prose — spoken without metrical verse) derives from gad ('to speak distinctly')."
      ]
    ],
    [
      [
        "गद्यम्",
        "prose composition"
      ],
      [
        "निगदः",
        "clear utterance / Vedic prose formula"
      ],
      [
        "गदा",
        "mace (Lord Viṣṇu's Kaumodakī gadā)"
      ]
    ]
  ],
  [
    13,
    "णद",
    1,
    "P",
    [
      [
        "<u>नाद</u>ब्रह्म / सिंह<u>नाद</u>म्।",
        "I",
        "Śrīmad Bhagavad Gītā 1.12",
        "श्रीमद्भगवद्गीता १.१२",
        "To cheer Duryodhana, mighty Bhīṣma roared a lion's roar (siṁhanādam — from ṇad) and blew his conch."
      ],
      [
        "<u>नदी</u> (<u>नद</u>ति शब्दायते इति <u>नदी</u>)।",
        "S",
        "Nirukta / Vedic Etymology",
        "निरुक्तम्",
        "Nadī (river — literally 'the roaring/murmuring flowing water') derives from ṇad."
      ]
    ],
    [
      [
        "नादः",
        "resonant sound / primordial sacred vibration (Nādabrahma)"
      ],
      [
        "नदी / नदः",
        "river (flowing, murmuring stream)"
      ],
      [
        "निनादः",
        "echoing roar / loud resonance"
      ]
    ]
  ],
  [
    19,
    "टुनदि",
    1,
    "P",
    [
      [
        "आ<u>नन्द</u>ं ब्रह्मणो विद्वान् न बिभेति कुतश्चन।",
        "S",
        "Taittirīya Upaniṣad 2.4.1",
        "तैत्तिरीयोपनिषत् २.४.१",
        "Knowing the infinite Bliss (ānandam — ā + nadi) of Brahman, the sage fears nothing at all."
      ],
      [
        "सच्चिदा<u>नन्द</u>विग्रहः / गोपाल<u>नन्द</u>नः।",
        "P",
        "Brahma Saṁhitā 5.1 & Bhāgavatam",
        "ब्रह्मसंहिता ५.१ / श्रीमद्भागवतम्",
        "Śrī Kṛṣṇa's eternal form is embodiment of Existence, Consciousness, and Bliss (Ānanda), and He is Nanda-nandana (delighter of Nanda)."
      ]
    ],
    [
      [
        "आनन्दः",
        "transcendental bliss / supreme joy"
      ],
      [
        "नन्दनः",
        "delighter / son (e.g., Yaśodānandana)"
      ],
      [
        "अभिनन्दनम्",
        "joyful greeting / congratulation / welcoming"
      ]
    ]
  ],
  [
    35,
    "शुच",
    1,
    "P",
    [
      [
        "अ<u>शोच्या</u>नन्व<u>शोच</u>स्त्वं प्रज्ञावादांश्च भाषसे। गतासूनगतासूंश्च नानु<u>शोच</u>न्ति पण्डिताः॥",
        "I",
        "Śrīmad Bhagavad Gītā 2.11",
        "श्रीमद्भगवद्गीता २.११",
        "You have grieved (anvaśocaḥ) for those who should not be grieved for (aśocyān); the truly wise do not grieve (na anuśocanti) for either the living or the dead."
      ],
      [
        "मा <u>शुच</u>ः।",
        "I",
        "Śrīmad Bhagavad Gītā 18.66",
        "श्रीमद्भगवद्गीता १८.६६",
        "Do not grieve (mā śucaḥ — mā + aorist of śuc) — Lord Kṛṣṇa's final reassuring words of the Carama Śloka."
      ],
      [
        "<u>शोक</u>ो मा भूत् / तरति <u>शोक</u>मात्मवित्।",
        "S",
        "Chāndogya Upaniṣad 7.1.3",
        "छान्दोग्योपनिषत् ७.१.३",
        "The knower of the Self crosses beyond all grief (śokam — from śuc)."
      ]
    ],
    [
      [
        "शोकः",
        "grief / sorrow / lamentation"
      ],
      [
        "शुचिः / शौचम्",
        "pure / inner & outer cleanliness (related root sense)"
      ],
      [
        "अशोच्यः",
        "not to be lamented"
      ]
    ]
  ],
  [
    61,
    "व्रज",
    1,
    "P",
    [
      [
        "सर्वधर्मान्परित्यज्य मामेकं शरणं <u>व्रज</u>।",
        "I",
        "Śrīmad Bhagavad Gītā 18.66",
        "श्रीमद्भगवद्गीता १८.६६",
        "Relinquishing all self-reliant paths, come/take refuge (vraja — Loṭ of vraj) in Me alone."
      ],
      [
        "आसीनो दूरं <u>व्रज</u>ति शयानो याति सर्वतः।",
        "S",
        "Kaṭha Upaniṣad 1.2.21",
        "कठोपनिषत् १.२.२१",
        "Though seated still, the Supreme travels (vrajati) far."
      ],
      [
        "<u>व्रज</u>भूमिः / परि<u>व्राज</u>कः।",
        "P",
        "Śrīmad Bhāgavatam 10",
        "श्रीमद्भागवतम् दशमस्कन्धः",
        "Vraja (the sacred pastureland of Vṛndāvana where cows roam) and Parivrājaka (wandering sannyāsī) derive from vraj."
      ]
    ],
    [
      [
        "व्रजः",
        "sacred Vraja (Vṛndāvana) / cow-pasture / moving"
      ],
      [
        "परिव्राजकः",
        "wandering renunciant / sannyāsī"
      ],
      [
        "प्रव्रज्या",
        "taking monastic vows / going forth"
      ]
    ]
  ],
  [
    92,
    "क्रीडृ",
    1,
    "P",
    [
      [
        "आत्म<u>क्रीड</u> आत्मरतिः क्रियावानेष ब्रह्मविदां वरिष्ठः।",
        "S",
        "Muṇḍaka Upaniṣad 3.1.4",
        "मुण्डकोपनिषत् ३.१.४",
        "One who sports/delights in the Self (ātmakrīḍaḥ — from krīḍ) and is steadfast in spiritual action is foremost among knowers of Brahman."
      ],
      [
        "लोकवत्तु लीलाकैवल्यम्... <u>क्रीडा</u>।",
        "B",
        "2.1.33",
        "२.१.३३",
        "The Lord's creation of the cosmos is effortless divine play/sport (līlā / krīḍā), free from selfish need."
      ]
    ],
    [
      [
        "क्रीडा",
        "play / sport / divine pastime"
      ],
      [
        "क्रीडनकम्",
        "toy / plaything"
      ],
      [
        "आत्मक्रीडः",
        "one who finds complete joy within the Self"
      ]
    ]
  ],
  [
    117,
    "क्रमु",
    1,
    "P",
    [
      [
        "त्रिविक्रमः (त्रीन् लोकान् वि<u>क्रान्त</u>वान्)।",
        "S",
        "Ṛgveda 1.22.17 & Viṣṇu Sahasranāma",
        "ऋग्वेदः १.२२.१७ / श्रीविष्णुसहस्रनाम",
        "Trivikrama (Lord Vāmana) measured the three worlds with three cosmic strides (vi + kram)."
      ],
      [
        "परा<u>क्रम</u>ः / अ<u>तिक्रम</u>ः / अनु<u>क्रम</u>ः।",
        "I",
        "Śrīmad Bhagavad Gītā 1.6",
        "श्रीमद्भगवद्गीता १.६",
        "Vikrānta (valorous), parākrama (heroic prowess), and krama (orderly progression) all come from kramu."
      ]
    ],
    [
      [
        "क्रमः",
        "order / sequence / step / Vedic Kramapāṭha"
      ],
      [
        "पराक्रमः / विक्रमः",
        "valour / heroism / giant stride (Trivikrama)"
      ],
      [
        "आक्रमणम्",
        "attack / stepping upon"
      ],
      [
        "अतिक्रमः",
        "transgression / surpassing"
      ]
    ]
  ],
  [
    119,
    "यमु",
    1,
    "P",
    [
      [
        "ततस्ततो नि<u>यम्य</u>ैतदात्मन्येव वशं नयेत्।",
        "I",
        "Śrīmad Bhagavad Gītā 6.26",
        "श्रीमद्भगवद्गीता ६.२६",
        "Restraining (niyamya — ni + yam + lyap) the restless mind from wherever it wanders, bring it back under the Self's control."
      ],
      [
        "<u>यम</u>ः संयमतामहम्।",
        "I",
        "Śrīmad Bhagavad Gītā 10.29",
        "श्रीमद्भगवद्गीता १०.२९",
        "Among regulators/controllers (saṁyamatām — sam + yam) I am Yama (the Lord of Dharma and restraint)."
      ],
      [
        "<u>यम</u>नियमासनप्राणायामप्रत्याहारधारणाध्यानसमाधयोऽष्टावङ्गानि।",
        "V",
        "Patañjali Yoga Sūtra 2.29",
        "पातञ्जलयोगसूत्रम् २.२९",
        "Yama (ethical restraint) and Niyama (positive spiritual observances) are the first two limbs of Aṣṭāṅga Yoga."
      ]
    ],
    [
      [
        "यमः / नियमः",
        "ethical restraint / spiritual discipline / Lord Yama"
      ],
      [
        "संयमः",
        "self-control / yogic mastery (sam + yam)"
      ],
      [
        "प्राणायामः",
        "breath regulation (prāṇa + ā + yam)"
      ],
      [
        "उद्यमः",
        "diligent effort / perseverance"
      ]
    ]
  ],
  [
    192,
    "हसे",
    1,
    "P",
    [
      [
        "तमुवाच हृषीकेशः प्र<u>हस</u>न्निव भारत।",
        "I",
        "Śrīmad Bhagavad Gītā 2.10",
        "श्रीमद्भगवद्गीता २.१०",
        "To Arjuna grieving between the two armies, Lord Hṛṣīkeśa spoke as if gently smiling/laughing (prahasanniva — pra + has)."
      ],
      [
        "उ<u>पहास</u>ः / अ<u>ट्टहास</u>ः।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Hāsa (laughter/cheerful smile) and upahāsa (mockery/ridicule) derive from hase."
      ]
    ],
    [
      [
        "हासः / हास्यम्",
        "laughter / humor / joyful smile"
      ],
      [
        "परिहासः / उपहासः",
        "jest / playful teasing / ridicule"
      ],
      [
        "प्रहसन्",
        "smiling gently / laughing"
      ]
    ]
  ],
  [
    198,
    "शंसु",
    1,
    "P",
    [
      [
        "प्र<u>शंस</u>न्ति साधवः।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Saintly persons praise and extol (praśaṁsanti — pra + śaṁs) truthfulness and self-control."
      ],
      [
        "अ<u>शस्त</u>म् / प्र<u>शस्त</u>म्।",
        "I",
        "Śrīmad Bhagavad Gītā 17.26",
        "श्रीमद्भगवद्गीता १७.२६",
        "Praśasta (praised, auspicious, excellent — pra + śaṁs + kta) is used in Gītā 17.26 for righteous acts designated by 'Sat'."
      ]
    ],
    [
      [
        "प्रशंसा",
        "praise / commendation / eulogy"
      ],
      [
        "प्रशस्तः",
        "praised / auspicious / excellent"
      ],
      [
        "शंसनम्",
        "declaring / extolling"
      ]
    ]
  ],
  [
    236,
    "स्रु",
    1,
    "P",
    [
      [
        "<u>स्रव</u>ति / प्र<u>स्रव</u>णम्।",
        "I",
        "Vālmīki Rāmāyaṇa",
        "वाल्मीकिरामायणम्",
        "Sravati describes rivers, tears of joy, or sacred waters flowing continuously."
      ],
      [
        "आ<u>स्रव</u>ः / <u>स्रोत</u>ः।",
        "I",
        "Śrīmad Bhagavad Gītā 10.31",
        "श्रीमद्भगवद्गीता १०.३१",
        "Srotas (stream/river, from sru): srotasām asmi jāhnavī — among flowing rivers, I am the sacred Gaṅgā."
      ]
    ],
    [
      [
        "स्रोतस्",
        "stream / river / current"
      ],
      [
        "स्रवणम् / प्रस्रवणम्",
        "flowing / trickling / mountain spring"
      ],
      [
        "आस्रवः",
        "inflow / exudation"
      ]
    ]
  ],
  [
    237,
    "द्रु",
    1,
    "P",
    [
      [
        "यथा नदीनां बहवोऽम्बुवेगाः समुद्रमेवाभिमुखा <u>द्रव</u>न्ति।",
        "I",
        "Śrīmad Bhagavad Gītā 11.28",
        "श्रीमद्भगवद्गीता ११.२८",
        "Just as swift torrents of rivers rush/flow (dravanti) straight toward the ocean."
      ],
      [
        "अमृत<u>द्रव</u>संयुतम्।",
        "P",
        "Śrīmad Bhāgavatam 1.1.3",
        "श्रीमद्भागवतम् १.१.३",
        "Steeped in liquid nectar (amṛta-drava — drava from dru, 'melted/flowing essence') from the lips of Śukadeva."
      ]
    ],
    [
      [
        "द्रवः",
        "liquid / melting / flowing essence"
      ],
      [
        "द्रुतः",
        "swift / rapid / melted"
      ],
      [
        "द्रव्यम्",
        "substance / wealth / material offering (Gītā 4.28)"
      ]
    ]
  ],
  [
    240,
    "सृपॢ",
    1,
    "P",
    [
      [
        "<u>सर्प</u>ाणामस्मि वासुकिः।",
        "I",
        "Śrīmad Bhagavad Gītā 10.28",
        "श्रीमद्भगवद्गीता १०.२८",
        "Among serpents (sarpāṇām — from sṛp, 'that which glides/crawls'), I am Vāsuki."
      ],
      [
        "वि<u>सर्प</u>ति / अनु<u>सर्प</u>ति।",
        "I",
        "Mahābhārata",
        "महाभारतम्",
        "Visarpati describes fire, fragrance, or renown creeping and spreading across all directions."
      ]
    ],
    [
      [
        "सर्पः",
        "serpent / snake"
      ],
      [
        "सर्पणम्",
        "gliding / creeping / spreading"
      ],
      [
        "विसर्पणम्",
        "spreading gradually"
      ]
    ]
  ]
]""")


def locate_repo_root() -> Path:
    candidates = [
        Path.cwd(),
        Path(__file__).resolve().parent,
        Path(r"C:\sastrasvam"),
    ]
    for c in candidates:
        if (c / "scripts" / "build_dhatus.py").exists() and (c / "core_panini").exists():
            return c
    raise SystemExit(
        "ERROR: Could not locate the sastrasvam repository (missing scripts/build_dhatus.py or core_panini/).\n"
        "Place this file inside C:\\sastrasvam and run: py .\\apply_scriptural_mastery.py"
    )


def load_core_lookup(core_dir: Path) -> dict[int, dict]:
    lookup: dict[int, dict] = {}
    for tf in sorted(core_dir.glob("*.tsv")):
        for line in tf.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = [p.strip() for p in line.split("|")]
            if len(parts) != 11:
                continue
            num = int(parts[0])
            lookup[num] = {
                "jg_num": num,
                "dhatu": parts[1],
                "gana": int(parts[2]),
                "pada": parts[3],
                "it_status": parts[4],
                "karma": parts[5],
                "subgroup": parts[6],
                "artha_sa": parts[7],
                "artha_en": parts[8],
                "lat_3sg": parts[9],
            }
    return lookup


def build_batch_entries(core_lookup: dict[int, dict]) -> list[dict]:
    entries = []
    missing_core = []
    for idx, item in enumerate(RAW_DATA, start=81):
        jg_num, dhatu, gana, pada, quotes, words = item
        meta = core_lookup.get(jg_num)
        if not meta:
            missing_core.append((jg_num, dhatu))
            meta = {
                "dhatu": dhatu,
                "gana": gana,
                "pada": pada,
                "it_status": "seṭ",
                "karma": "sak",
                "subgroup": "",
                "artha_sa": "",
                "artha_en": "",
                "lat_3sg": "",
            }
        examples = [
            {
                "quote_html": q_html,
                "source": f"{CAT_MAP[cat]} · {src_en} ({src_sa})",
                "translation": trans,
            }
            for (q_html, cat, src_en, src_sa, trans) in quotes
        ]
        derived_words = [
            {"word": w, "meaning": m}
            for (w, m) in words
        ]
        entries.append({
            "id": f"dhatu_{idx:03d}",
            "batch": 9,
            "jg_num": jg_num,
            "dhatu": meta["dhatu"],
            "gana": meta["gana"],
            "pada": meta["pada"],
            "it_status": meta["it_status"],
            "karma": meta["karma"],
            "subgroup": meta["subgroup"],
            "artha_sa": meta["artha_sa"],
            "artha_en": meta["artha_en"],
            "lat_3sg": meta["lat_3sg"],
            "examples": examples,
            "derived_words": derived_words,
        })
    if missing_core:
        print(f"Warning: {len(missing_core)} jg_nums not found in core_panini/*.tsv: {missing_core[:5]}")
    return entries


def main() -> None:
    root = locate_repo_root()
    batches_dir = root / "batches"
    core_dir = root / "core_panini"
    batches_dir.mkdir(exist_ok=True)

    print(f"Repository root: {root}")
    core_lookup = load_core_lookup(core_dir)
    print(f"Loaded {len(core_lookup)} Pāṇinian core roots from core_panini/*.tsv")

    entries = build_batch_entries(core_lookup)
    out_batch = batches_dir / "batch_09_scriptural_mastery.json"
    out_batch.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(entries)} enriched dhātus -> {out_batch.relative_to(root)}")

    print("\nRunning scripts/build_dhatus.py ...")
    subprocess.run([sys.executable, str(root / "scripts" / "build_dhatus.py")], cwd=str(root), check=True)

    # Post-build verification
    dhatus = json.loads((root / "data" / "dhatus.json").read_text(encoding="utf-8"))
    core_only = [d for d in dhatus if d.get("jg_num", 9999) <= 1138]
    quoted_core = [d for d in core_only if d.get("examples")]
    total_quotes = sum(len(d.get("examples", [])) for d in dhatus)
    total_words = sum(len(d.get("derived_words", [])) for d in dhatus)
    sattvika_left = [
        d["id"] for d in dhatus
        for ex in d.get("examples", [])
        if "Sāttvika" in ex.get("source", "")
    ]

    print("\n=== Verification Summary ===")
    print(f"Total Pāṇinian core dhātus : {len(core_only)}")
    print(f"Core dhātus with quotes    : {len(quoted_core)} / {len(core_only)}")
    print(f"Total scriptural citations : {total_quotes}")
    print(f"Total derived words        : {total_words}")
    print(f"Remaining 'Sāttvika' tags  : {len(sattvika_left)}")
    print("\nNext step to publish live to https://sastrasvam.pages.dev/dhatu :")
    print('  git add .')
    print('  git commit -m "Add Scriptural & Epic Mastery tier (300+ enriched Paninian dhatus)"')
    print('  git push')


if __name__ == "__main__":
    main()
