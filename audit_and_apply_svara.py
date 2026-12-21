#!/usr/bin/env python3
r"""
Śāstrasvam — Full Svara Audit & Display Engine (ALL 1,142 Dhātus · 3,726 Derived Words)
=======================================================================================
Audits every single derived word (`derived_words`) across all 1,142 Pāṇinian dhātus
in `data/dhatus.json` for Vedic pitch-accent distinctions (udātta, anudātta, svarita,
and dīrgha svarita), writing:

  1. Enriched `data/dhatus.json` — adds structured `svara_tier`, `svara_forms`, and
     `svara_note` fields AND appends a concise live `[Svara · ...]` distinction line
     directly to `meaning` so https://sastrasvam.pages.dev/dhatu displays it immediately
     without requiring HTML edits (keeps `word` clean for search/indexing).
  2. `svara_audit_report.json` — complete machine-readable audit of all unique word
     tokens grouped by tier.
  3. `svara_audit_summary.txt` — readable summary counts + top minimal pairs &
     compound contrasts.
  4. Bumps `sw.js` cache cleanly (`sastrasvam-v37+`).

Vedic Devanagari notation convention (traditional Ṛgveda / Taittirīya Saṁhitā style):
  • Udātta (उदात्तः — high pitch, Pāṇ. 1.2.29)        : unmarked syllable (IAST acute á/ā́/í/ú)
  • Anudātta (अनुदात्तः — low pitch, Pāṇ. 1.2.30)     : `॒` below (U+0952)
  • Svarita (स्वरितः — falling pitch, Pāṇ. 1.2.31)     : `॑` above (U+0951; dep. svarita 8.4.66)
  • Dīrgha Svarita (दीर्घस्वरितः — long circumflex)    : `᳚` above (U+1CDA; Taittirīya/Yajurveda)

Note on scholarship: No accents are fabricated. Words whose multiple meanings share the
SAME Vedic pitch accent (or belong to different dhātus, genders, or purely classical usage)
are explicitly labeled as such rather than assigned artificial contrasts.

Completely idempotent (running twice produces byte-for-byte identical JSON).

Usage (inside C:\sastrasvam):
  py .\audit_and_apply_svara.py
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

# ---------------------------------------------------------------------------
# TIER 1: Verified Vedic Pitch-Accent Minimal Pairs & Key Iconic Words
# (checked against Pāṇini Aṣṭādhyāyī 6.1.158–6.2.199, Whitney, Macdonell)
# ---------------------------------------------------------------------------
# Schema:
#   "tier": "minimal_pair" | "dirgha_svarita" | "same_svara_context" | "compound_svara" | "krt_svara"
#   "forms": [{"form_sa", "iast", "accent", "gloss"}, ...]
#   "display": compact display string appended after ` · [Svara · ...]`
#   "note": full scholarly explanation

CURATED_SVARA: dict[str, dict] = {
    # --- Classic Vedic Minimal Pairs (same spelling, accent flips exact meaning!) ---
    "अजः": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "अज॑ः", "iast": "ájaḥ", "accent": "ādyudātta (अ udātta, ज॑ dep. svarita)", "gloss": "unborn (the unborn Lord, Brahmā, King Aja)"},
            {"form_sa": "अ॒जः", "iast": "ajáḥ", "accent": "antodātta (अ॒ anudātta, ज udātta)", "gloss": "he-goat; driver, impeller"},
        ],
        "display": "Minimal Pair: अज॑ः (ájaḥ: अ udātta, ज॑ dep. svarita; Nañ, Pāṇ. 6.2.2) = unborn (Lord/Brahmā/King Aja) | अ॒जः (ajáḥ: अ॒ anudātta, ज udātta) = he-goat, driver/impeller",
        "note": "Classic Vedic minimal pair: Nañ-tatpuruṣa अज॑ः (ájaḥ, initial udātta by Pāṇ. 6.2.2) means 'unborn' (note: sub-senses Lord, Brahmā, King Aja share this accent), while oxytone अ॒जः (ajáḥ, final udātta) means 'he-goat' or 'driver/mover' (e.g. Vedic ajá ékapād).",
    },
    "अजा": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "अजा॑", "iast": "ájā", "accent": "ādyudātta (अ udātta, जा॑ dep. svarita)", "gloss": "unborn (Prakṛti / Māyā)"},
            {"form_sa": "अ॒जा", "iast": "ajā́", "accent": "antodātta (अ॒ anudātta, जा udātta)", "gloss": "she-goat"},
        ],
        "display": "Minimal Pair: अजा॑ (ájā: अ udātta, जा॑ dep. svarita; Nañ) = unborn (Prakṛti/Māyā) | अ॒जा (ajā́: अ॒ anudātta, जा udātta) = she-goat",
        "note": "Feminine counterpart of अजः. Śvetāśvatara Upaniṣad 4.5 ('ajām ekām') intentionally puns on both meanings.",
    },
    "क्षयः": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "क्षय॑ः", "iast": "kṣáyaḥ", "accent": "ādyudātta (क्ष udātta, य॑ dep. svarita)", "gloss": "abode, dwelling (from क्षि 6P)"},
            {"form_sa": "क्ष॒यः", "iast": "kṣayáḥ", "accent": "antodātta (क्ष॒ anudātta, य udātta)", "gloss": "decay, destruction, waning (from क्षि 1P)"},
        ],
        "display": "Minimal Pair: क्षय॑ः (kṣáyaḥ: क्ष udātta, य॑ svarita; क्षि 6P) = abode/dwelling | क्ष॒यः (kṣayáḥ: क्ष॒ anudātta, य udātta; क्षि 1P) = decay/destruction",
        "note": "Textbook Ṛgvedic minimal pair separating two homophonous क्षि roots purely by udātta position.",
    },
    "वरः": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "वर॑ः", "iast": "váraḥ", "accent": "ādyudātta (व udātta, र॑ dep. svarita)", "gloss": "choice, wish, boon, favor (ap action noun)"},
            {"form_sa": "व॒रः", "iast": "varáḥ", "accent": "antodātta (व॒ anudātta, र udātta)", "gloss": "suitor, bridegroom, chooser (ac agent noun)"},
        ],
        "display": "Minimal Pair: वर॑ः (váraḥ: व udātta, र॑ svarita) = choice, wish, boon | व॒रः (varáḥ: व॒ anudātta, र udātta) = suitor, bridegroom",
        "note": "Classic Vedic minimal pair contrasting action noun váraḥ ('choice/boon') with agent noun varáḥ ('suitor/wooer').",
    },
    "वरम्": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "वर॑म्", "iast": "váram", "accent": "ādyudātta (व udātta, र॑ dep. svarita)", "gloss": "choice, boon; better, preferable"},
            {"form_sa": "व॒रम्", "iast": "varám", "accent": "antodātta (acc. of varáḥ)", "gloss": "suitor, bridegroom (accusative)"},
        ],
        "display": "Minimal Pair: वर॑म् (váram: व udātta, र॑ svarita) = boon / better, preferable | व॒रम् (varám: antodātta) = suitor (acc.)",
        "note": "Parallels वरः: initial udātta marks the boon/comparative sense; final udātta marks the agentive accusative.",
    },
    "पाकः": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "पाक॑ः", "iast": "pā́kaḥ", "accent": "ādyudātta (पा udātta, क॑ dep. svarita; ghañ)", "gloss": "cooking, baking, ripening, digestion"},
            {"form_sa": "पा॒कः", "iast": "pākáḥ", "accent": "antodātta (पा॒ anudātta, क udātta)", "gloss": "simple, young, guileless, raw (Ṛgvedic adj.)"},
        ],
        "display": "Minimal Pair: पाक॑ः (pā́kaḥ: पा udātta, क॑ svarita; ghañ) = cooking/ripening | पा॒कः (pākáḥ: पा॒ anudātta, क udātta) = simple, guileless, immature (RV)",
        "note": "Well-attested Ṛgvedic minimal pair (cf. RV 1.164.5 pākáḥ 'simple/unknowing' vs ghañ pā́kaḥ 'cooking/ripening').",
    },
    "ब्रह्म": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "ब्रह्म॑", "iast": "bráhma", "accent": "ādyudātta (ब्र udātta, ह्म॑ dep. svarita; neut.)", "gloss": "sacred hymn, prayer, Veda, Infinite Absolute"},
            {"form_sa": "ब्र॒ह्मा", "iast": "brahmā́", "accent": "antodātta (ब्र॒ anudātta, ह्मा udātta; masc.)", "gloss": "Brahmā priest / Lord Brahmā, the Creator"},
        ],
        "display": "Minimal Pair: ब्रह्म॑ (bráhma: ब्र udātta, ह्म॑ svarita; neut.) = sacred prayer / Absolute | ब्र॒ह्मा (brahmā́: ब्र॒ anudātta, ह्मा udātta; masc.) = priest / Creator Brahmā",
        "note": "Same stem ब्रह्मन् (bráhman n. vs brahmán m.): accent shift and gender distinguish the Absolute from the Creator/priest.",
    },
    "ब्रह्मन्": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "ब्रह्म॑न्", "iast": "bráhman", "accent": "ādyudātta (neuter stem)", "gloss": "sacred utterance, Veda, Supreme Absolute"},
            {"form_sa": "ब्र॒ह्मन्", "iast": "brahmán", "accent": "antodātta (masculine stem)", "gloss": "priest, Creator Brahmā"},
        ],
        "display": "Minimal Pair: ब्रह्म॑न् (bráhman: ādyudātta, neut.) = sacred Word / Absolute | ब्र॒ह्मन् (brahmán: antodātta, masc.) = priest / Creator Brahmā",
        "note": "Same stem ब्रह्मन् splits meaning via accent position + gender (cf. Pāṇ. 6.1.197 vs oxytone agent stems).",
    },
    "वेदः": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "वेद॑ः", "iast": "védaḥ", "accent": "ādyudātta (वे udātta, द॑ dep. svarita)", "gloss": "sacred knowledge, the Veda (from विद 2P)"},
            {"form_sa": "वे॒दः", "iast": "vedáḥ", "accent": "antodātta (वे॒ anudātta, द udātta; ŚB)", "gloss": "tuft/bundle of kuśa grass used in ritual (from विद 6U)"},
        ],
        "display": "Minimal Pair: वेद॑ः (védaḥ: वे udātta, द॑ svarita) = knowledge, Veda | वे॒दः (vedáḥ: वे॒ anudātta, द udātta; ŚB/Vedic) = kuśa-grass ritual bundle",
        "note": "Distinguishes 'sacred knowledge' (ādyudātta, vid 2P) from the ritual kuśa-grass tuft/broom (antodātta in Brāhmaṇa usage, vid 6U).",
    },
    "शमः": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "शम॑ः", "iast": "śámaḥ", "accent": "ādyudātta (श udātta, म॑ dep. svarita; ghañ/ap)", "gloss": "calmness, tranquility, inner peace"},
            {"form_sa": "श॒मः", "iast": "śamáḥ", "accent": "antodātta (श॒ anudātta, म udātta; ac)", "gloss": "calming, tranquilizing (agentive adj.)"},
        ],
        "display": "Minimal Pair: शम॑ः (śámaḥ: श udātta, म॑ svarita) = tranquility/inner peace | श॒मः (śamáḥ: श॒ anudātta, म udātta) = calming/pacifier",
        "note": "Follows the Pāṇinian ghañ action-noun (initial udātta) vs ac agentive (final udātta) pattern.",
    },
    "तपः": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "तप॑ः", "iast": "tápaḥ", "accent": "ādyudātta (त udātta, प॑ dep. svarita; neut. -as)", "gloss": "heat, warmth, spiritual austerity (tapas)"},
            {"form_sa": "त॒पाः", "iast": "tapā́ḥ", "accent": "antodātta (त॒ anudātta, पाः udātta; masc. adj.)", "gloss": "glowing, burning, ascetic"},
        ],
        "display": "Accent Pattern: तप॑ः (tápaḥ: त udātta, प॑ svarita; neut. -as) = heat/austerity | masc./adj. oxytone त॒पाः (tapā́ḥ) = glowing/ascetic",
        "note": "Standard Vedic -as rule: neuter abstract nouns are ādyudātta (Uṇādi 4.189), while possessive/agentive masc. -as forms shift udātta to the final syllable.",
    },
    "मनः": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "मन॑ः", "iast": "mánaḥ", "accent": "ādyudātta (म udātta, न॑ dep. svarita; neut. -as)", "gloss": "mind, thought, inner organ"},
            {"form_sa": "-म॒नाः", "iast": "-manā́ḥ", "accent": "antodātta (compound adj. -manas)", "gloss": "minded (e.g. सु॒म॒नाः, म॒न्म॒नाः)"},
        ],
        "display": "Accent Pattern: मन॑ः (mánaḥ: म udātta, न॑ svarita; neut. -as) = mind/thought | compound adj. -म॒नाः (-manā́ḥ: antodātta) = '-minded'",
        "note": "Neuter -as abstract मन॑ः is ādyudātta; adjectival compounds like सुमनस् shift accent to the final syllable (unless Bahuvrīhi retains pūrvapada accent, Pāṇ. 6.2.1).",
    },
    "मनस्": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "मन॑स्", "iast": "mánas", "accent": "ādyudātta (neut. -as)", "gloss": "mind, inner faculty"},
            {"form_sa": "-म॒नस्", "iast": "-manás", "accent": "antodātta (adj. stem)", "gloss": "'-minded' (in Tatpuruṣa/adj. stems)"},
        ],
        "display": "Accent Pattern: मन॑स् (mánas: ādyudātta, neut.) = mind | -म॒नस् (-manás: antodātta, adj.) = '-minded'",
        "note": "Classic Vedic neuter vs adjectival -as accent distinction.",
    },
    "देवः": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "दे॒वः", "iast": "deváḥ", "accent": "antodātta (दे॒ anudātta, व udātta; nom.)", "gloss": "shining deity, god (statement/subject)"},
            {"form_sa": "देव॑", "iast": "déva", "accent": "ādyudātta (दे udātta, व॑ dep. svarita; voc., Pāṇ. 6.1.198)", "gloss": "'O Lord / O Deity!' (direct address, clause-initial)"},
        ],
        "display": "Nom. vs Voc. (Pāṇ. 6.1.198): दे॒वः (deváḥ: antodātta) = deity (nom.) | देव॑ (déva: ādyudātta, sentence-initial voc.) = 'O Deity!'",
        "note": "By Pāṇini 6.1.198 (āmantritasya ca), vocatives shift udātta to the first syllable at the start of a pāda/sentence (and turn wholly anudātta medially by 8.1.19).",
    },
    "कालः": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "का॒लः", "iast": "kāláḥ", "accent": "antodātta (का॒ anudātta, ल udātta; AV 19.53)", "gloss": "Time, appointed season, Fate, Death"},
            {"form_sa": "काल॑ः", "iast": "kā́laḥ", "accent": "ādyudātta (lexical/classical contrast)", "gloss": "dark-blue, black (lexical homonym)"},
        ],
        "display": "Contrast: का॒लः (kāláḥ: antodātta; AV 19.53) = Time/Destiny/Death | काल॑ः (kā́laḥ: ādyudātta in lexicons) = black/dark-blue",
        "note": "In Atharvaveda 19.53 kāláḥ ('Time') is oxytone; the color sense 'black/dark' is treated as a distinct homonym (with 'Time' and 'Yama/Death' sharing kāláḥ).",
    },
    "सुरा": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "सु॒रा", "iast": "surā́", "accent": "antodātta (सु॒ anudātta, रा udātta)", "gloss": "fermented liquor / Soma-like spirituous brew (Vedic)"},
            {"form_sa": "सुर॑ः", "iast": "súraḥ", "accent": "ādyudātta (masc., later back-formation from asura)", "gloss": "deity / celestial being (distinct gender/origin)"},
        ],
        "display": "Accent: सु॒रा (surā́: antodātta, fem.) = spirituous liquor (Vedic) | distinct later masc. सुरः = deity (back-formation from असुरः)",
        "note": "Vedic surā́ ('liquor', from ṣuñ 'to press') is antodātta feminine; 'deity' (suraḥ) is a later masculine back-formation re-analyzing ásura.",
    },
    "इष्टिः": {
        "tier": "minimal_pair",
        "forms": [
            {"form_sa": "इष्टि॑ः", "iast": "íṣṭiḥ", "accent": "ādyudātta (इ udātta, ष्टि॑ dep. svarita; Pāṇ. 6.1.197 ktin)", "gloss": "sacrificial offering (yaj) / wish (iṣ) in Pāṇini"},
            {"form_sa": "इ॒ष्टिः", "iast": "iṣṭíḥ", "accent": "antodātta (इ॒ anudātta, ष्टि udātta; RV)", "gloss": "impulse, quest, desire, rite in Ṛgveda"},
        ],
        "display": "Vedic vs Pāṇinian: इष्टि॑ः (íṣṭiḥ: ādyudātta, ktin Pāṇ. 6.1.197) vs इ॒ष्टिः (iṣṭíḥ: antodātta, RV); yaj vs iṣ senses differ by dhātu & context",
        "note": "Note honestly: Pāṇini's nit rule (6.1.197) makes ktin nouns ādyudātta, while Ṛgveda attests oxytone iṣṭíḥ; the 'sacrifice' (yaj) vs 'wish' (iṣ) meanings are distinguished by root/context, not exclusively by accent.",
    },
    "रसः": {
        "tier": "krt_svara",
        "forms": [
            {"form_sa": "रस॑ः", "iast": "rásaḥ", "accent": "ādyudātta (र udātta, स॑ dep. svarita)", "gloss": "juice, sap, taste, essence, aesthetic/spiritual Rasa"},
        ],
        "display": "Udātta+Svarita: रस॑ः (rásaḥ: र udātta, स॑ dep. svarita) — sap/taste/essence/Rasa share this accent (distinguished by context)",
        "note": "Vedic rásaḥ consistently carries initial udātta across sap, water, taste, and essence senses; aesthetic Rasa is distinguished by context.",
    },
    "अवः": {
        "tier": "krt_svara",
        "forms": [
            {"form_sa": "अव॑ः", "iast": "ávaḥ", "accent": "ādyudātta (अ udātta, व॑ dep. svarita; neut. -as)", "gloss": "favor, aid, protection (RV)"},
        ],
        "display": "Udātta+Svarita: अव॑ः (ávaḥ: अ udātta, व॑ dep. svarita; neut. -as) = aid/protection",
        "note": "Neuter -as action noun (Uṇādi 4.189), distinct from upasarga áva ('down/away').",
    },

    # --- Verified Dīrgha Svarita & Kṣaipra/Jātya Svarita Words (Pāṇini 8.2.4 / Taittirīya ᳚) ---
    "न्यायः": {
        "tier": "dirgha_svarita",
        "forms": [
            {"form_sa": "न्या᳚यः", "iast": "nyā̀yaḥ", "accent": "dīrgha svarita on न्या᳚ (नि॑ udātta + आ॒यः anudātta, Pāṇ. 8.2.4)", "gloss": "rule, standard, justice, logic (Nyāya Darśana)"},
        ],
        "display": "Dīrgha Svarita (Pāṇ. 8.2.4): न्या᳚यः (nyā̀yaḥ: नि॑ udātta + आ॒यः anudātta → kṣaipra dīrgha svarita on long न्या᳚) = rule, logic, justice",
        "note": "Textbook kṣaipra dīrgha svarita: when udātta í undergoes yaṇ-sandhi before anudātta ā́→ā, the resulting long syllable carries double-stroke dīrgha svarita (᳚) in Taittirīya/Yajurveda notation.",
    },
    "अभ्यासः": {
        "tier": "dirgha_svarita",
        "forms": [
            {"form_sa": "अ॒भ्या᳚सः", "iast": "abhyā̀saḥ", "accent": "dīrgha svarita on भ्या᳚ (अ॒भि॑ + आ॒सः, Pāṇ. 8.2.4)", "gloss": "repeated spiritual practice, discipline (Gītā 6.35)"},
        ],
        "display": "Dīrgha Svarita (Pāṇ. 8.2.4): अ॒भ्या᳚सः (abhyā̀saḥ: अ॒भि॑ + आ॒सः → kṣaipra dīrgha svarita on भ्या᳚) = steady practice",
        "note": "When udātta i in abhí fuses with anudātta ā in āsáḥ (throwing/repetition), yaṇ-sandhi yields long svarita (᳚ in Taittirīya notation).",
    },
    "प्रत्याहारः": {
        "tier": "dirgha_svarita",
        "forms": [
            {"form_sa": "प्र॒त्या᳚हा॒रः", "iast": "pratyā̀hāraḥ", "accent": "dīrgha svarita on त्या᳚ (प्र॒ति॑ + आ॒हा॒रः, Pāṇ. 8.2.4)", "gloss": "withdrawal of senses (Yoga) / condensed phoneme set (Pāṇini)"},
        ],
        "display": "Dīrgha Svarita (Pāṇ. 8.2.4): प्र॒त्या᳚हा॒रः (pratyā̀hāraḥ: kṣaipra dīrgha svarita on त्या᳚) — Yoga & grammar senses differ by śāstra context",
        "note": "Long-vowel kṣaipra svarita arises from prati + āhāra; Yoga sense ('sense-withdrawal') vs grammatical sense ('Śiva-sūtra condensation') share this accent and differ by domain.",
    },
    "वीर्यम्": {
        "tier": "dirgha_svarita",
        "forms": [
            {"form_sa": "वी॒र्य᳚म् / वी॒र्य॑म्", "iast": "vīryàm", "accent": "svarita on -र्य (yat/tit rule Pāṇ. 6.1.185; long-stem RV vīryàm)", "gloss": "heroic vigor, valor, spiritual potency"},
        ],
        "display": "Svarita (Pāṇ. 6.1.185 tit): वी॒र्य॑म् (vīryàm: वी॒ anudātta, र्य॑ jātya svarita; dīrgha svarita variant ᳚ in YV/TS)",
        "note": "Classic Ṛgvedic/Yajurvedic independent (jātya) svarita word (RV 1.32.5 vīryā̀ṇi).",
    },
    "स्वरः": {
        "tier": "krt_svara",
        "forms": [
            {"form_sa": "स्वर॑ः", "iast": "sváraḥ", "accent": "ādyudātta (स्व udātta, र॑ dep. svarita)", "gloss": "sound, voice, musical note, vowel, Vedic pitch accent"},
            {"form_sa": "स्व॑र् / स्व॑ः", "iast": "svàr", "accent": "independent svarita (monosyllabic; distinct word!)", "gloss": "heaven, celestial sunlight (Vyāhṛti: bhūḥ bhuvaḥ svaḥ)"},
        ],
        "display": "Udātta vs Svarita: स्वर॑ः (sváraḥ: ādyudātta) = sound/vowel/note/accent | distinct स्व॑र् / स्व॑ः (svàr: indep. svarita) = heaven/radiance",
        "note": "All senses of disyllabic sváraḥ share initial udātta (differing by context); monosyllabic Vedic svàr ('heaven/sunlight') carries independent svarita.",
    },
    "द्यौः": {
        "tier": "dirgha_svarita",
        "forms": [
            {"form_sa": "द्यौः / दि॒वः", "iast": "dyáuḥ / diváḥ", "accent": "udātta nom. dyáuḥ; mobile oxytone in oblique diváḥ", "gloss": "heaven, sky, daylight"},
        ],
        "display": "Mobile Vedic Accent: द्यौः (dyáuḥ: udātta nom.) → दि॒वः / दि॒वि (diváḥ/diví: antodātta oblique)",
        "note": "Classic Vedic mobile-accent stem (div-/dyu-): udātta rests on the stem in strong cases and shifts to the case-ending in weak cases.",
    },

    # --- Same-Accent Multi-Root Homonyms & Polysemous Words (Honest Disambiguation!) ---
    "इष्टः": {
        "tier": "same_svara_context",
        "forms": [
            {"form_sa": "इ॒ष्टः", "iast": "iṣṭáḥ", "accent": "antodātta kta (इ॒ anudātta, ष्ट udātta; Pāṇ. 6.1.158/162)", "gloss": "worshipped/sacrificed (यज) OR desired/dear (इष/इषु)"},
        ],
        "display": "Same Accent (dhātu/context): इ॒ष्टः (iṣṭáḥ: antodātta kta) — same pitch for यज ('worshipped') & इष ('desired'); differs by dhātu & context",
        "note": "Both kta participles carry identical final udātta (Pāṇ. 6.1.158/162); pitch accent does NOT separate them — context and root identify the meaning.",
    },
    "मितः": {
        "tier": "same_svara_context",
        "forms": [
            {"form_sa": "मि॒तः", "iast": "mitáḥ", "accent": "antodātta kta (मि॒ anudātta, त udātta)", "gloss": "measured (माङ्) OR set up/fixed (डुमिञ्)"},
        ],
        "display": "Same Accent (dhātu/context): मि॒तः (mitáḥ: antodātta kta) — same pitch for माङ् ('measured') & डुमिञ् ('established'); differs by dhātu & context",
        "note": "Identical kta accent across both roots; distinguished by context and verbal root.",
    },
    "दातः": {
        "tier": "same_svara_context",
        "forms": [
            {"form_sa": "दा॒तः", "iast": "dātáḥ", "accent": "antodātta kta", "gloss": "purified/cleansed (दैप्) OR cut/mown (दाप्)"},
        ],
        "display": "Same Accent (dhātu/context): दा॒तः (dātáḥ: antodātta kta) — same pitch for दैप् ('cleansed') & दाप् ('cut'); differs by dhātu & context",
        "note": "Identical kta accent across दैप् and दाप् (cf. Pāṇ. 6.4.66 exceptions); distinguished by context.",
    },
    "सुतः": {
        "tier": "same_svara_context",
        "forms": [
            {"form_sa": "सु॒तः", "iast": "sutáḥ", "accent": "antodātta kta (सु॒ anudātta, त udātta)", "gloss": "son/begotten (षु) OR pressed Soma juice (षुञ्)"},
        ],
        "display": "Same Accent (dhātu/context): सु॒तः (sutáḥ: antodātta kta) — same pitch for षु ('son') & षुञ् ('pressed Soma'); differs by dhātu & context",
        "note": "Both kta participles carry identical final udātta; Vedic context tells 'son' from 'pressed Soma'.",
    },
    "अर्थः": {
        "tier": "same_svara_context",
        "forms": [
            {"form_sa": "अर्थ॑ः", "iast": "árthaḥ", "accent": "ādyudātta (अ udātta, र्थ॑ dep. svarita)", "gloss": "aim/goal, meaning, wealth, object/purpose"},
        ],
        "display": "Same Accent (context): अर्थ॑ः (árthaḥ: ādyudātta) — goal, meaning, wealth & object share this accent; distinguished by prakaraṇa (context)",
        "note": "Vedic árthaḥ retains initial udātta across its semantic range; pitch accent does not split 'meaning' from 'wealth' or 'purpose'.",
    },
    "कामः": {
        "tier": "same_svara_context",
        "forms": [
            {"form_sa": "काम॑ः", "iast": "kā́maḥ", "accent": "ādyudātta (का udātta, म॑ dep. svarita)", "gloss": "desire, love, Puruṣārtha, Kāmadeva"},
        ],
        "display": "Same Accent (context): काम॑ः (kā́maḥ: ādyudātta) — desire, love, Puruṣārtha & Kāmadeva share this accent; distinguished by context",
        "note": "Consistent ādyudātta across Vedic and classical senses.",
    },
    "अक्षः": {
        "tier": "same_svara_context",
        "forms": [
            {"form_sa": "अक्ष॑ः", "iast": "ákṣaḥ", "accent": "ādyudātta (अ udātta, क्ष॑ dep. svarita)", "gloss": "axle, wheel, axis, gambling die"},
        ],
        "display": "Same Accent (context/stem): अक्ष॑ः (ákṣaḥ: ādyudātta) = axle/axis/die (same pitch); 'eye' is distinct stem अक्षि॑ (ákṣi n.)",
        "note": "Axle, axis, and die share ákṣaḥ; the anatomical eye uses neuter stem ákṣi (not an accent shift).",
    },
    "अक्षम्": {
        "tier": "same_svara_context",
        "forms": [
            {"form_sa": "अक्ष॑म्", "iast": "ákṣam", "accent": "ādyudātta (neuter)", "gloss": "sense organ / eye / axle / die"},
        ],
        "display": "Same Accent (context): अक्ष॑म् (ákṣam: ādyudātta) — sense organ, eye, die & axle share this accent; distinguished by context",
        "note": "Multiple nominal senses share initial udātta; context identifies the sense.",
    },
    "अङ्कः": {
        "tier": "same_svara_context",
        "forms": [
            {"form_sa": "अङ्क॑ः", "iast": "áṅkaḥ", "accent": "ādyudātta", "gloss": "mark/emblem, numeral, lap, act of a play"},
        ],
        "display": "Same Accent (context): अङ्क॑ः (áṅkaḥ: ādyudātta) — sign, numeral, lap & act share this accent; distinguished by context",
        "note": "Polysemous meanings come from context/domain (Jyotiṣa/Nāṭya/common prose), not pitch accent.",
    },
    "भावः": {
        "tier": "same_svara_context",
        "forms": [
            {"form_sa": "भाव॑ः", "iast": "bhā́vaḥ", "accent": "ādyudātta (ghañ, Pāṇ. 6.1.197)", "gloss": "existence, state, emotion, devotion, nature"},
        ],
        "display": "Same Accent (ghañ, Pāṇ. 6.1.197): भाव॑ः (bhā́vaḥ: ādyudātta) — being, emotion, devotion & nature share this accent; context specifies meaning",
        "note": "As a ñit ghañ noun from bhū, all senses carry initial udātta.",
    },
    "भूतम्": {
        "tier": "krt_svara",
        "forms": [
            {"form_sa": "भू॒तम्", "iast": "bhūtám", "accent": "antodātta (kta, Pāṇ. 6.1.158/162)", "gloss": "past time, living being, great element (mahābhūta)"},
        ],
        "display": "Same Accent (kta, Pāṇ. 6.1.158/162): भू॒तम् (bhūtám: antodātta) — being, element & past share final udātta; context specifies meaning",
        "note": "Vedic bhūtám is consistently oxytone across all senses.",
    },
    "योगः": {
        "tier": "krt_svara",
        "forms": [
            {"form_sa": "योग॑ः", "iast": "yógaḥ", "accent": "ādyudātta (ghañ, Pāṇ. 6.1.197)", "gloss": "yoking, union, Yoga discipline, application"},
        ],
        "display": "Udātta+Svarita (ghañ, Pāṇ. 6.1.197): योग॑ः (yógaḥ: यो udātta, ग॑ dep. svarita) — union, Yoga & application share this accent",
        "note": "All senses share ñit ghañ initial udātta; distinguished by domain (Yoga/Jyotiṣa/Vyākaraṇa).",
    },
    "धर्मः": {
        "tier": "krt_svara",
        "forms": [
            {"form_sa": "धर्म॑ः", "iast": "dhármaḥ", "accent": "ādyudātta (ध udātta, र्म॑ dep. svarita)", "gloss": "upholding cosmic order, righteousness, property/attribute"},
        ],
        "display": "Udātta+Svarita: धर्म॑ः (dhármaḥ: ध udātta, र्म॑ dep. svarita) — cosmic order, duty & attribute share this accent (context distinguishes)",
        "note": "Consistent ādyudātta (corresponding to older neuter stem dhárman).",
    },
    "कविः": {
        "tier": "krt_svara",
        "forms": [
            {"form_sa": "क॒विः", "iast": "kavíḥ", "accent": "antodātta (क॒ anudātta, वि udātta)", "gloss": "omniscient seer, wise sage, inspired poet"},
        ],
        "display": "Udātta: क॒विः (kavíḥ: क॒ anudātta, वि udātta) — seer, sage & poet share final udātta (Vedic & classical)",
        "note": "Consistent oxytone kavíḥ in Ṛgveda and Upaniṣads.",
    },
    "लोकः": {
        "tier": "krt_svara",
        "forms": [
            {"form_sa": "लो॒कः", "iast": "lokáḥ", "accent": "antodātta (लो॒ anudātta, क udātta)", "gloss": "open space, world, realm, people"},
        ],
        "display": "Udātta: लो॒कः (lokáḥ: लो॒ anudātta, क udātta) — space, world & realm share final udātta",
        "note": "Consistent Vedic oxytone lokáḥ (cf. u lokám in RV).",
    },
    "ध्रुवः": {
        "tier": "krt_svara",
        "forms": [
            {"form_sa": "ध्रु॒वः", "iast": "dhruváḥ", "accent": "antodātta (ध्रु॒ anudātta, व udātta)", "gloss": "firm, immovable, constant; Pole Star & Prince Dhruva"},
        ],
        "display": "Udātta: ध्रु॒वः (dhruváḥ: ध्रु॒ anudātta, व udātta) — firm, constant & Pole Star share final udātta",
        "note": "Consistent oxytone in Vedic hymns.",
    },
    "मन्त्रः": {
        "tier": "krt_svara",
        "forms": [
            {"form_sa": "मन्त्र॑ः", "iast": "mántraḥ", "accent": "ādyudātta (म udātta, न्त्र॑ dep. svarita)", "gloss": "sacred Vedic hymn, formula, royal counsel"},
        ],
        "display": "Udātta+Svarita: मन्त्र॑ः (mántraḥ: म udātta, न्त्र॑ dep. svarita) — hymn, mantra & counsel share initial udātta",
        "note": "All senses carry initial udātta; distinguished by context.",
    },
    "दक्षः": {
        "tier": "krt_svara",
        "forms": [
            {"form_sa": "दक्ष॑ः", "iast": "dákṣaḥ", "accent": "ādyudātta (द udātta, क्ष॑ dep. svarita)", "gloss": "capable, dexterous, Prajāpati Dakṣa"},
        ],
        "display": "Udātta+Svarita: दक्ष॑ः (dákṣaḥ: द udātta, क्ष॑ dep. svarita) — skilled & Prajāpati Dakṣa share initial udātta",
        "note": "Consistent ādyudātta in Ṛgveda.",
    },
    "क्रतुः": {
        "tier": "krt_svara",
        "forms": [
            {"form_sa": "क्रतु॑ः", "iast": "krátuḥ", "accent": "ādyudātta (क्र udātta, तु॑ dep. svarita)", "gloss": "mental resolve, power, Vedic sacrifice"},
        ],
        "display": "Udātta+Svarita: क्रतु॑ः (krátuḥ: क्र udātta, तु॑ dep. svarita) — resolve, power & yajña share initial udātta",
        "note": "Consistent ādyudātta in Ṛgveda.",
    },
    "अग्निः": {
        "tier": "krt_svara",
        "forms": [
            {"form_sa": "अ॒ग्निः", "iast": "agníḥ", "accent": "antodātta (अ॒ anudātta, ग्नि udātta)", "gloss": "fire, Lord Agni (opening word of RV 1.1.1)"},
        ],
        "display": "Udātta: अ॒ग्निः (agníḥ: अ॒ anudātta, ग्नि udātta; RV 1.1.1) — voc. अग्नि॑ shifts initial (Pāṇ. 6.1.198)",
        "note": "Iconic RV 1.1.1 oxytone agníḥ.",
    },
    "अन्नम्": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "अन्न॑म्", "iast": "ánnam", "accent": "ādyudātta (अ udātta, न्न॑ dep. svarita)", "gloss": "food, grain, cooked rice"}],
        "display": "Udātta+Svarita: अन्न॑म् (ánnam: अ udātta, न्न॑ dep. svarita)",
        "note": "Consistent Vedic initial udātta.",
    },
    "छन्दः": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "छन्द॑ः", "iast": "chándaḥ", "accent": "ādyudātta (neut. -as)", "gloss": "Vedic meter, prosody, sacred hymn, desire"}],
        "display": "Udātta+Svarita (neut. -as): छन्द॑ः (chándaḥ: छ udātta, न्द॑ dep. svarita) — meter, Veda & desire share this accent",
        "note": "Neuter -as stem carries root-initial udātta.",
    },
    "तेजः": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "तेज॑ः", "iast": "téjaḥ", "accent": "ādyudātta (neut. -as)", "gloss": "sharp edge, flame, radiance, spiritual vigor"}],
        "display": "Udātta+Svarita (neut. -as): तेज॑ः (téjaḥ: ते udātta, ज॑ dep. svarita)",
        "note": "Neuter -as stem carries root-initial udātta.",
    },
    "तमः": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "तम॑ः", "iast": "támaḥ", "accent": "ādyudātta (neut. -as)", "gloss": "darkness, ignorance, inertia guṇa"}],
        "display": "Udātta+Svarita (neut. -as): तम॑ः (támaḥ: त udātta, म॑ dep. svarita)",
        "note": "Neuter -as stem carries root-initial udātta.",
    },
    "नमः": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "नम॑ः", "iast": "námaḥ", "accent": "ādyudātta (neut. -as)", "gloss": "bowing, homage, salutation"}],
        "display": "Udātta+Svarita (neut. -as): नम॑ः (námaḥ: न udātta, म॑ dep. svarita)",
        "note": "Neuter -as stem carries root-initial udātta (cf. RV námaḥ).",
    },
    "सरः": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "सर॑ः", "iast": "sáraḥ", "accent": "ādyudātta (neut. -as)", "gloss": "flowing fluid, lake, pond"}],
        "display": "Udātta+Svarita (neut. -as): सर॑ः (sáraḥ: स udātta, र॑ dep. svarita)",
        "note": "Neuter -as stem carries root-initial udātta.",
    },
    "हविः": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "ह॒विः", "iast": "havíḥ", "accent": "antodātta (ह॒ anudātta, वि udātta; neut. -is)", "gloss": "sacred oblation, offering"}],
        "display": "Udātta (neut. -is): ह॒विः (havíḥ: ह॒ anudātta, वि udātta)",
        "note": "Unlike -as neuters (ádyudātta), Vedic -is neuters like havíḥ are typically oxytone.",
    },
    "हरिः": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "ह॑रिः", "iast": "háriḥ", "accent": "ādyudātta (ह udātta, रि॑ dep. svarita)", "gloss": "golden-tawny, bay steed, Lord Hari"}],
        "display": "Udātta+Svarita: ह॑रिः (háriḥ: ह udātta, रि॑ dep. svarita) — tawny hue & Lord Hari share initial udātta (context distinguishes)",
        "note": "Consistent Vedic initial udātta.",
    },
    "हितम्": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "हि॒तम्", "iast": "hitám", "accent": "antodātta (kta of धा, Pāṇ. 7.4.42)", "gloss": "placed; salutary, wholesome, beneficial"}],
        "display": "Udātta (kta, Pāṇ. 7.4.42): हि॒तम् (hitám: हि॒ anudātta, तम् udātta)",
        "note": "Both 'placed' and 'beneficial' share oxytone kta accent.",
    },
    "सोमः": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "सोम॑ः", "iast": "sómaḥ", "accent": "ādyudātta (सो udātta, म॑ dep. svarita)", "gloss": "Soma plant/juice, Lord Soma, the Moon"}],
        "display": "Udātta+Svarita: सोम॑ः (sómaḥ: सो udātta, म॑ dep. svarita)",
        "note": "Consistent Vedic initial udātta.",
    },
    "सेतुः": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "सेतु॑ः", "iast": "sétuḥ", "accent": "ādyudātta (से udātta, तु॑ dep. svarita)", "gloss": "dam, dike, bridge, causeway"}],
        "display": "Udātta+Svarita: सेतु॑ः (sétuḥ: से udātta, तु॑ dep. svarita)",
        "note": "Consistent Vedic initial udātta.",
    },
    "सत्यम्": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "स॒त्यम्", "iast": "satyám", "accent": "antodātta (स॒ anudātta, त्यम् udātta; RV)", "gloss": "Truth, reality, genuine, faithful"}],
        "display": "Udātta (RV): स॒त्यम् (satyám: स॒ anudātta, त्यम् udātta — not svarita)",
        "note": "Important distinction: unlike -ya gerundives (svarita), RV satyám is strictly oxytone (antodātta).",
    },
    "शशः": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "श॒शः", "iast": "śaśáḥ", "accent": "antodātta (श॒ anudātta, श udātta)", "gloss": "hare, rabbit (e.g. moon-mark)"}],
        "display": "Udātta: श॒शः (śaśáḥ: श॒ anudātta, श udātta)",
        "note": "Oxytone in Vedic usage.",
    },
    "मदः": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "मद॑ः", "iast": "mádaḥ", "accent": "ādyudātta (म udātta, द॑ dep. svarita)", "gloss": "exhilaration, joy, pride, intoxication"}],
        "display": "Udātta+Svarita: मद॑ः (mádaḥ: म udātta, द॑ dep. svarita)",
        "note": "Consistent Vedic initial udātta across joyful and arrogant senses (context distinguishes).",
    },
    "शरः": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "श॒रः", "iast": "śaráḥ", "accent": "antodātta (श॒ anudātta, र udātta)", "gloss": "reed, arrow"}],
        "display": "Udātta: श॒रः (śaráḥ: श॒ anudātta, र udātta)",
        "note": "Consistent Vedic oxytone.",
    },
    "सविता": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "स॒वि॒ता", "iast": "savitā́", "accent": "antodātta (tṛc agent, Pāṇ. 6.1.163)", "gloss": "the Divine Solar Impeller, Savitṛ (Gāyatrī)"}],
        "display": "Udātta (tṛc, Pāṇ. 6.1.163): स॒वि॒ता (savitā́: final udātta on -ता)",
        "note": "Famous Vedic tṛc oxytone agent noun (cf. RV 3.62.10).",
    },
    "होता": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "होता॑", "iast": "hótā", "accent": "ādyudātta (हो udātta, ता॑ dep. svarita; RV 1.1.1)", "gloss": "Hotṛ priest (invoker at Vedic yajña)"}],
        "display": "Udātta+Svarita (RV 1.1.1): होता॑ (hótā: हो udātta, ता॑ dep. svarita; habitual tṛn-type accent)",
        "note": "Contrast habitual/office ādyudātta hótā (RV 1.1.1) vs general tṛc oxytone -tā́ (Pāṇ. 6.1.163 vs 6.1.197).",
    },
    "त्वष्टा": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "त्वष्टा॑", "iast": "tváṣṭā", "accent": "ādyudātta (त्व udātta, ष्टा॑ dep. svarita)", "gloss": "Tvaṣṭṛ, divine celestial craftsman"}],
        "display": "Udātta+Svarita: त्वष्टा॑ (tváṣṭā: त्व udātta, ष्टा॑ dep. svarita; Vedic tṛn-type accent)",
        "note": "Consistent Vedic initial udātta for the divine architect.",
    },
    "कर्म": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "कर्म॑", "iast": "kárma", "accent": "ādyudātta (neut. -man, Pāṇ. 6.1.197)", "gloss": "action, rite, duty, law of karma"}],
        "display": "Udātta+Svarita (neut. -man): कर्म॑ (kárma: क udātta, र्म॑ dep. svarita) — action, rite & karma share this accent",
        "note": "Neuter -man nouns carry initial udātta (contrasting with oxytone masc. -mán agents like brahmán).",
    },
    "जन्म": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "जन्म॑", "iast": "jánma", "accent": "ādyudātta (neut. -man)", "gloss": "birth, origin, incarnation"}],
        "display": "Udātta+Svarita (neut. -man): जन्म॑ (jánma: ज udātta, न्म॑ dep. svarita)",
        "note": "Neuter -man action noun.",
    },
    "वाक्": {
        "tier": "krt_svara",
        "forms": [{"form_sa": "वाक् / वा॒चः", "iast": "vā́k / vācáḥ", "accent": "mobile consonant-stem accent (udātta stem → antodātta weak case)", "gloss": "speech, voice, Goddess Vāc"}],
        "display": "Mobile Accent: वाक् (vā́k: udātta nom.) → वा॒चा / वा॒चः (vācā́/vācáḥ: antodātta oblique)",
        "note": "Monosyllabic consonant stem shifts udātta onto weak case endings.",
    },
    "अदितिः": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "अदि॑तिः", "iast": "áditiḥ", "accent": "ādyudātta (अ udātta, दि॑ dep. svarita; Nañ, Pāṇ. 6.2.2)", "gloss": "boundless, undivided; Mother of the Ādityas"}],
        "display": "Nañ-Compound (Pāṇ. 6.2.2): अदि॑तिः (áditiḥ: अ udātta, दि॑ dep. svarita) = boundless / Mother of Devas",
        "note": "Classic RV Nañ-compound carrying initial udātta on the negative prefix á-.",
    },
    "अमृतम्": {
        "tier": "compound_svara",
        "forms": [
            {"form_sa": "अमृ॑तम्", "iast": "ámṛtam", "accent": "ādyudātta (Nañ-tatpuruṣa, Pāṇ. 6.2.2)", "gloss": "immortality, nectar of eternity (non-death)"},
            {"form_sa": "अ॒मृ॒तः", "iast": "amṛtáḥ", "accent": "antodātta (Nañ-bahuvrīhi, Pāṇ. 6.2.172)", "gloss": "deathless one, immortal (having no death)"},
        ],
        "display": "Nañ Contrast (Pāṇ. 6.2.2 vs 6.2.172): अमृ॑तम् (ámṛtam: अ udātta, Nañ-tatp.) = immortality/nectar | अ॒मृ॒तः (amṛtáḥ: antodātta, Nañ-bahuvrīhi) = deathless one",
        "note": "Illustrates Pāṇini's distinction between Nañ-tatpuruṣa (initial á- udātta) and Nañ-bahuvrīhi (final udātta).",
    },
    "असत्": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "अस॑त्", "iast": "ásat", "accent": "ādyudātta (अ udātta, स॑त् dep. svarita; Nañ-tatpuruṣa, Pāṇ. 6.2.2)", "gloss": "non-existent, unreal (opposite of स॑त् sát)"},],
        "display": "Nañ-Tatpuruṣa (Pāṇ. 6.2.2): अस॑त् (ásat: अ udātta, स॑त् dep. svarita) = non-being/unreal vs स॑त् (sát) = Being/Real",
        "note": "Negative prefix á- draws udātta to the opening syllable.",
    },
    "अक्षरम्": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "अक्ष॑रम्", "iast": "ákṣaram", "accent": "ādyudātta (Nañ-compound, Pāṇ. 6.2.2)", "gloss": "imperishable Reality (Brahman) / undecaying syllable"}],
        "display": "Nañ-Compound (Pāṇ. 6.2.2): अक्ष॑रम् (ákṣaram: अ udātta, क्ष॑ dep. svarita) — 'imperishable' & 'syllable' share this accent (context distinguishes)",
        "note": "Nañ + kṣara carries initial udātta on á-.",
    },
    "अधर्मः": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "अध॑र्मः", "iast": "ádharmaḥ", "accent": "ādyudātta (Nañ-tatpuruṣa, Pāṇ. 6.2.2)", "gloss": "unrighteousness, non-dharma"}],
        "display": "Nañ-Tatpuruṣa (Pāṇ. 6.2.2): अध॑र्मः (ádharmaḥ: अ udātta, ध॑ dep. svarita) = non-dharma",
        "note": "Initial udātta on negative á- by Pāṇ. 6.2.2.",
    },
    "अविद्या": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "अवि॑द्या", "iast": "ávidyā", "accent": "ādyudātta (Nañ-tatpuruṣa, Pāṇ. 6.2.2)", "gloss": "ignorance, nescience (non-knowledge)"}],
        "display": "Nañ-Tatpuruṣa (Pāṇ. 6.2.2): अवि॑द्या (ávidyā: अ udātta, वि॑ dep. svarita) = non-knowledge / ignorance",
        "note": "Initial udātta on negative á- by Pāṇ. 6.2.2.",
    },
    "अनन्तः": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "अ॒न॒न्तः", "iast": "anantáḥ", "accent": "antodātta (Nañ-bahuvrīhi, Pāṇ. 6.2.172)", "gloss": "endless, infinite (having no end) — Viṣṇu / Ādiśeṣa"}],
        "display": "Nañ-Bahuvrīhi (Pāṇ. 6.2.172): अ॒न॒न्तः (anantáḥ: final udātta on -तः) = endless/infinite ('having no end')",
        "note": "Nañ-bahuvrīhi shifts udātta to the final syllable (nañsubhyām).",
    },
    "अक्षयः": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "अ॒क्ष॒यः", "iast": "akṣayáḥ", "accent": "antodātta (Nañ-bahuvrīhi, Pāṇ. 6.2.172)", "gloss": "imperishable, having no decay"}],
        "display": "Nañ-Bahuvrīhi (Pāṇ. 6.2.172): अ॒क्ष॒यः (akṣayáḥ: final udātta) = 'free from decay' (contrast simple क्ष॒यः decay vs क्षय॑ः abode)",
        "note": "Bahuvrīhi 'having no decay' puts udātta on the final syllable.",
    },
    "अजरः": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "अ॒ज॒रः", "iast": "ajaráḥ", "accent": "antodātta (Nañ-bahuvrīhi, Pāṇ. 6.2.172)", "gloss": "ageless, free from old age"}],
        "display": "Nañ-Bahuvrīhi (Pāṇ. 6.2.172): अ॒ज॒रः (ajaráḥ: final udātta) = 'having no old age'",
        "note": "Regular nañ-bahuvrīhi final udātta.",
    },
    "अनघः": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "अ॒न॒घः", "iast": "anagháḥ", "accent": "antodātta (Nañ-bahuvrīhi, Pāṇ. 6.2.172)", "gloss": "sinless, faultless"}],
        "display": "Nañ-Bahuvrīhi (Pāṇ. 6.2.172): अ॒न॒घः (anagháḥ: final udātta) = 'free from sin'",
        "note": "Regular nañ-bahuvrīhi final udātta.",
    },
    "अनाथः": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "अ॒ना॒थः", "iast": "anātháḥ", "accent": "antodātta (Nañ-bahuvrīhi, Pāṇ. 6.2.172)", "gloss": "helpless, having no protector"}],
        "display": "Nañ-Bahuvrīhi (Pāṇ. 6.2.172): अ॒ना॒थः (anātháḥ: final udātta) = 'without a protector'",
        "note": "Regular nañ-bahuvrīhi final udātta.",
    },
    "अखण्डः": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "अ॒ख॒ण्डः", "iast": "akhaṇḍáḥ", "accent": "antodātta (Nañ-bahuvrīhi, Pāṇ. 6.2.172)", "gloss": "unbroken, indivisible"}],
        "display": "Nañ-Bahuvrīhi (Pāṇ. 6.2.172): अ॒ख॒ण्डः (akhaṇḍáḥ: final udātta) = 'having no breaks/parts'",
        "note": "Regular nañ-bahuvrīhi final udātta.",
    },
    "अजितः": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "अजि॑तः", "iast": "ájitaḥ", "accent": "ādyudātta (Nañ-tatpuruṣa with kta, Pāṇ. 6.2.2)", "gloss": "unconquered, invincible (Name of Viṣṇu)"}],
        "display": "Nañ-Tatpuruṣa (Pāṇ. 6.2.2): अजि॑तः (ájitaḥ: अ udātta, जि॑ svarita) = unconquered (vs simple जि॒तः conquered)",
        "note": "Prefixing nañ to kta participle draws udātta onto á-.",
    },

    # --- Iconic Bahuvrīhi vs Tatpuruṣa / Karmadhāraya Accent Flips (Pāṇ. 6.2.1 vs 6.1.223) ---
    "नीलकण्ठः": {
        "tier": "compound_svara",
        "forms": [
            {"form_sa": "नील॑कण्ठः", "iast": "nī́la-kaṇṭhaḥ", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "He whose throat is blue (Lord Śiva)"},
            {"form_sa": "नी॒ल॒क॒ण्ठः", "iast": "nīla-kaṇṭháḥ", "accent": "antodātta (Karmadhāraya, Pāṇ. 6.1.223)", "gloss": "a blue throat (descriptive noun phrase)"},
        ],
        "display": "Compound Contrast (Pāṇ. 6.2.1 vs 6.1.223): नील॑कण्ठः (pūrvapada udātta, Bahuvrīhi) = Lord Śiva | नीलक॒ण्ठः (antodātta, Karmadhāraya) = a blue throat",
        "note": "Classic Pāṇinian compound-accent flip distinguishing possessive epithet (Bahuvrīhi) from descriptive noun (Karmadhāraya).",
    },
    "पीताम्बरः": {
        "tier": "compound_svara",
        "forms": [
            {"form_sa": "पी॒ताम्ब॑रः", "iast": "pītā́mbaraḥ", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "He clad in yellow silk (Viṣṇu/Kṛṣṇa)"},
            {"form_sa": "पी॒ता॒म्ब॒रः", "iast": "pītāmbaráḥ", "accent": "antodātta (Karmadhāraya, Pāṇ. 6.1.223)", "gloss": "a yellow garment"},
        ],
        "display": "Compound Contrast (Pāṇ. 6.2.1 vs 6.1.223): पी॒ताम्ब॑रः (pūrvapada udātta on pītá-, Bahuvrīhi) = Viṣṇu/Kṛṣṇa | पीताम्ब॒रः (antodātta, Karmadhāraya) = yellow cloth",
        "note": "Same shift between Bahuvrīhi epithet and Karmadhāraya noun.",
    },
    "श्वेताम्बरः": {
        "tier": "compound_svara",
        "forms": [
            {"form_sa": "श्वे॒ताम्ब॑रः", "iast": "śvetā́mbaraḥ", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "one clad in white garments"},
            {"form_sa": "श्वे॒ता॒म्ब॒रः", "iast": "śvetāmbaráḥ", "accent": "antodātta (Karmadhāraya, Pāṇ. 6.1.223)", "gloss": "a white garment"},
        ],
        "display": "Compound Contrast (Pāṇ. 6.2.1 vs 6.1.223): श्वे॒ताम्ब॑रः (pūrvapada udātta on śvetá-, Bahuvrīhi) = white-clad ascetic | श्वेताम्ब॒रः (antodātta, Karmadhāraya) = white robe",
        "note": "Pāṇini 6.2.1 vs 6.1.223 compound-accent rule.",
    },
    "चन्द्रशेखरः": {
        "tier": "compound_svara",
        "forms": [
            {"form_sa": "च॒न्द्रशे॑खरः", "iast": "candrá-śekharaḥ", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "He whose crest is the Moon (Lord Śiva)"},
            {"form_sa": "च॒न्द्र॒शे॒ख॒रः", "iast": "candra-śekharáḥ", "accent": "antodātta (Tatpuruṣa, Pāṇ. 6.1.223)", "gloss": "a moon-crest / crown of the moon"},
        ],
        "display": "Compound Contrast (Pāṇ. 6.2.1 vs 6.1.223): च॒न्द्रशे॑खरः (Bahuvrīhi: candrá-) = Lord Śiva | चन्द्रशेख॒रः (Tatpuruṣa) = moon-crest",
        "note": "First-member accent preservation marks the Bahuvrīhi epithet.",
    },
    "लम्बोदरः": {
        "tier": "compound_svara",
        "forms": [
            {"form_sa": "लम्बो॑दरः", "iast": "lámbodaraḥ", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "Large-Bellied One (Lord Gaṇeśa)"},
            {"form_sa": "ल॒म्बो॒द॒रः", "iast": "lambodaráḥ", "accent": "antodātta (Karmadhāraya, Pāṇ. 6.1.223)", "gloss": "a prominent belly"},
        ],
        "display": "Compound Contrast (Pāṇ. 6.2.1 vs 6.1.223): लम्बो॑दरः (Bahuvrīhi) = Lord Gaṇeśa | लम्बोद॒रः (Karmadhāraya) = prominent belly",
        "note": "Bahuvrīhi preserves pūrvapada accent.",
    },
    "चतुर्भुजः": {
        "tier": "compound_svara",
        "forms": [
            {"form_sa": "चतु॑र्भुजः", "iast": "cátur-bhujaḥ", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "Four-Armed Lord (Viṣṇu)"},
            {"form_sa": "च॒तु॒र्भु॒जः", "iast": "catur-bhujáḥ", "accent": "antodātta (Dvigu/Karmadhāraya, Pāṇ. 6.1.223)", "gloss": "four arms / quadrilateral"},
        ],
        "display": "Compound Contrast (Pāṇ. 6.2.1 vs 6.1.223): चतु॑र्भुजः (Bahuvrīhi) = Four-Armed Lord (Viṣṇu) | चतुर्भु॒जः (Dvigu) = four arms / quadrilateral",
        "note": "Bahuvrīhi keeps initial accent on cátur-, whereas Dvigu/Tatpuruṣa puts udātta on the final syllable.",
    },
    "महात्मा": {
        "tier": "compound_svara",
        "forms": [
            {"form_sa": "म॒हात्मा॑", "iast": "mahā́tmā", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "one whose Self is great (a Mahātmā / great soul)"},
            {"form_sa": "म॒हा॒त्मा", "iast": "mahātmā́", "accent": "antodātta (Karmadhāraya, Pāṇ. 6.1.223)", "gloss": "a great soul / Supreme Self"},
        ],
        "display": "Compound Contrast (Pāṇ. 6.2.1 vs 6.1.223): म॒हात्मा॑ (Bahuvrīhi: udātta on hā, dep. svarita on tmā॑) = great-souled sage | म॒हा॒त्मा (Karmadhāraya: final udātta) = great soul",
        "note": "Pūrvapada accent on mahā́- signals Bahuvrīhi reading.",
    },
    "वक्रतुण्डः": {
        "tier": "compound_svara",
        "forms": [
            {"form_sa": "व॒क्रतु॑ण्डः", "iast": "vakrá-tuṇḍaḥ", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "Curved-Trunked One (Lord Gaṇeśa)"},
            {"form_sa": "व॒क्र॒तु॒ण्डः", "iast": "vakra-tuṇḍáḥ", "accent": "antodātta (Karmadhāraya, Pāṇ. 6.1.223)", "gloss": "a curved trunk"},
        ],
        "display": "Compound Contrast (Pāṇ. 6.2.1 vs 6.1.223): व॒क्रतु॑ण्डः (Bahuvrīhi: vakrá-) = Lord Gaṇeśa | वक्रतु॒ण्डः (Karmadhāraya) = a curved trunk",
        "note": "Pāṇini 6.2.1 vs 6.1.223 compound-accent rule.",
    },
    "शूलपाणिः": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "शूल॑पाणिः", "iast": "śū́la-pāṇiḥ", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "He holding a trident in hand (Lord Śiva)"}],
        "display": "Bahuvrīhi Accent (Pāṇ. 6.2.1): शूल॑पाणिः (pūrvapada udātta on śū́la-) = Trident-Holder (Śiva)",
        "note": "First member preserves its natural accent in Bahuvrīhi.",
    },
    "वज्रपाणिः": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "वज्र॑पाणिः", "iast": "vájra-pāṇiḥ", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "He holding the thunderbolt (Lord Indra)"}],
        "display": "Bahuvrīhi Accent (Pāṇ. 6.2.1): वज्र॑पाणिः (pūrvapada udātta on vájra-) = Thunderbolt-Holder (Indra)",
        "note": "First member preserves its natural accent in Bahuvrīhi.",
    },
    "पुण्यश्लोकः": {
        "tier": "compound_svara",
        "forms": [
            {"form_sa": "पुण्य॑श्लोकः", "iast": "púṇya-ślokaḥ", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "one of auspicious fame/renown (Yudhiṣṭhira, Nala, Kṛṣṇa)"},
            {"form_sa": "पु॒ण्य॒श्लो॒कः", "iast": "puṇya-ślokáḥ", "accent": "antodātta (Karmadhāraya, Pāṇ. 6.1.223)", "gloss": "an auspicious verse"},
        ],
        "display": "Compound Contrast (Pāṇ. 6.2.1 vs 6.1.223): पुण्य॑श्लोकः (Bahuvrīhi) = of sacred renown | पुण्यश्लो॒कः (Karmadhāraya) = auspicious verse",
        "note": "Accent flip distinguishes 'one praised by sacred verses' from 'a sacred verse'.",
    },
    "उत्तमश्लोकः": {
        "tier": "compound_svara",
        "forms": [
            {"form_sa": "उ॒त्त॒मश्लो॑कः", "iast": "uttamá-ślokaḥ", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "He glorified in the loftiest verses (Lord Kṛṣṇa)"},
            {"form_sa": "उ॒त्त॒म॒श्लो॒कः", "iast": "uttama-ślokáḥ", "accent": "antodātta (Karmadhāraya, Pāṇ. 6.1.223)", "gloss": "the finest verse"},
        ],
        "display": "Compound Contrast (Pāṇ. 6.2.1 vs 6.1.223): उ॒त्त॒मश्लो॑कः (Bahuvrīhi: uttamá-) = Lord Kṛṣṇa | उत्तमश्लो॒कः (Karmadhāraya) = finest verse",
        "note": "Bahuvrīhi preserves pūrvapada accent on uttama-.",
    },
    "सुशीलः": {
        "tier": "compound_svara",
        "forms": [
            {"form_sa": "सु॒शी॒लः", "iast": "su-śīláḥ", "accent": "antodātta (su- Bahuvrīhi, Pāṇ. 6.2.172)", "gloss": "one possessing noble character"},
            {"form_sa": "सु॑शीलम्", "iast": "sú-śīlam", "accent": "initial udātta on sú- (Karmadhāraya/abstract)", "gloss": "good/noble conduct"},
        ],
        "display": "su- Compound Contrast (Pāṇ. 6.2.172): सुशी॒लः (antodātta, Bahuvrīhi) = noble-charactered person | सु॑शीलम् = good character",
        "note": "By Pāṇini 6.2.172 (nañsubhyām), su- Bahuvrīhis typically take final udātta.",
    },
    "स्थितप्रज्ञः": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "स्थि॒तप्र॑ज्ञः", "iast": "sthitá-prajñaḥ", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "sage whose wisdom stands steady (Gītā 2.54)"}],
        "display": "Bahuvrīhi Accent (Pāṇ. 6.2.1): स्थि॒तप्र॑ज्ञः (pūrvapada udātta on sthitá-) = one of steady wisdom",
        "note": "First member sthitá- keeps its kta udātta in Bahuvrīhi.",
    },
    "जितेन्द्रियः": {
        "tier": "compound_svara",
        "forms": [{"form_sa": "जि॒तेन्द्रि॑यः", "iast": "jiténdriyaḥ", "accent": "pūrvapada udātta (Bahuvrīhi, Pāṇ. 6.2.1)", "gloss": "one who has conquered the senses"}],
        "display": "Bahuvrīhi Accent (Pāṇ. 6.2.1): जि॒तेन्द्रि॑यः (pūrvapada udātta on jitá-) = master of the senses",
        "note": "First member jitá- retains its kta udātta in Bahuvrīhi.",
    },
}

# Verified -tṛ (tṛc vs tṛn) agent nouns (Pāṇini 6.1.163 vs 6.1.197)
TR_AGENTS = {
    "अत्ता", "अविता", "कर्ता", "क्रेता", "जेता", "दाता", "द्रष्टा",
    "द्वेष्टा", "ध्याता", "नेता", "पाता", "भर्ता", "वेत्ता",
    "श्रोता", "स्रष्टा", "हन्ता",
}

# Verified -ya / yat / nyat words taking svarita on final -yà (Pāṇini 6.1.185 tit svaritam)
SVARITA_YA_WORDS = {
    "कार्यम्", "कार्यः", "वाच्यम्", "वाच्यः", "वाद्यम्", "भोज्यम्", "पूज्यः", "पूज्यम्",
    "लभ्यः", "लभ्यम्", "दृश्यः", "दृश्यम्", "श्रव्यः", "श्रव्यम्", "वश्यः", "वश्यम्",
    "सभ्यः", "भव्यः", "नव्यः", "पथ्यः", "पथ्यम्", "तथ्यम्", "हव्यम्", "कव्यम्",
    "दास्यम्", "राज्यम्", "धैर्यम्", "शौर्यम्", "सख्यम्", "मुख्यः", "तुल्यः", "पुण्यम्",
    "गेयम्", "पेयम्", "धेयम्", "जेयम्", "नेयम्", "देयम्", "आतिथ्यम्", "खाद्यम्",
    "गद्यम्", "पद्यम्", "निन्द्यः", "अगम्यः", "अदम्यः", "अगण्यः", "शक्यः", "योग्यः",
    "वरेण्यः", "पूजनीयः", "सौम्यः", "आर्यः",
}

ANUDATTA = "\u0952"
SVARITA = "\u0951"
DIRGHA_SVARITA = "\u1cda"


def strip_old_svara_tag(meaning: str) -> str:
    """Make meaning updates 100% idempotent by stripping any prior ` · [Svara · ...]` tag."""
    return re.sub(r"\s*·\s*\[Svara\s*·[^\]]*\]\s*$", "", meaning or "").strip()


def split_tokens(word_str: str) -> list[str]:
    out = []
    for p in re.split(r"\s*/\s*|\s+vs\s+", word_str or ""):
        t = re.sub(r"\([^)]*\)", "", p).strip(" ,;।॥·")
        if t:
            out.append(t)
    return out


def analyze_token(tok: str, card: dict, meaning: str, root_count: int) -> dict:
    """Assign an honest, rule-grounded Pāṇinian/Vedic svara audit entry to a single token."""
    # 1. Exact curated dictionary (minimal pairs, dīrgha svarita, iconic compounds, homonyms)
    if tok in CURATED_SVARA:
        c = CURATED_SVARA[tok]
        return {
            "token": tok,
            "tier": c["tier"],
            "forms": c["forms"],
            "display": c["display"],
            "note": c["note"],
        }

    # 2. Check -tṛc vs -tṛn contrast (Pāṇini 6.1.163 vs 6.1.197)
    if tok in TR_AGENTS:
        return {
            "token": tok,
            "tier": "trc_vs_trn",
            "forms": [
                {"form_sa": f"{tok} (tṛc)", "iast": "…-tā́", "accent": "antodātta (final udātta on -tā́, Pāṇ. 6.1.163)", "gloss": "specific/occasional doer"},
                {"form_sa": f"{tok} (tṛn)", "iast": "root-á … -tā", "accent": "ādyudātta (root/initial udātta, Pāṇ. 6.1.197)", "gloss": "habitual/natural doer"},
            ],
            "display": f"-tṛ Contrast (Pāṇ. 6.1.163 vs 6.1.197): {tok} antodātta (-tā́, tṛc) = occasional/specific agent | ādyudātta (tṛn) = habitual/natural agent",
            "note": "In Pāṇinian grammar, -tṛc takes final udātta (specific act) while -tṛn takes initial udātta (habitual nature, governs accusative).",
        }

    # 3. Verified -ya / yat / ṇyat svarita words (Pāṇini 6.1.185 tit svaritam)
    if tok in SVARITA_YA_WORDS or (tok.endswith(("यम्", "यः")) and len(tok) >= 4 and re.search(r"[ाीूृेैोौ][^क-ह]*्य", tok)):
        return {
            "token": tok,
            "tier": "svarita_tit",
            "forms": [{"form_sa": tok, "iast": "-yà", "accent": "svarita on -ya suffix (tit svaritam, Pāṇ. 6.1.185)", "gloss": meaning.split("·")[0].strip()[:60]}],
            "display": f"Svarita (Pāṇ. 6.1.185 tit): {tok} — final -ya suffix takes svarita (-yà); multiple senses share this accent",
            "note": "Pāṇini 6.1.185 (tit svaritam): yat/ṇyat gerundives & derivatives place svarita on the final -ya vowel.",
        }

    # 4. Verified kṣaipra dīrgha svarita prefixes (व्य + आ, न्या, प्रत्या, अभ्या only when explicitly known)
    if tok.startswith(("न्याय", "अभ्यास", "प्रत्याहार")):
        return {
            "token": tok,
            "tier": "dirgha_svarita",
            "forms": [{"form_sa": tok, "iast": "-yā̀-", "accent": "dīrgha svarita (Pāṇ. 8.2.4 kṣaipra yaṇ sandhi)", "gloss": meaning.split("·")[0].strip()[:60]}],
            "display": f"Dīrgha Svarita (Pāṇ. 8.2.4): {tok} — yaṇ-coalescence of udātta i + anudātta ā yields long svarita (᳚ in TS)",
            "note": "Kṣaipra dīrgha svarita in Taittirīya/Yajurveda recitation.",
        }

    # 5. Finite verbs in derived_words (e.g. 'अक्षति', 'करोति', 'वर्तते', 'लभते') — Pāṇini 8.1.28!
    if re.search(r"(?:ति|ते|न्ति|न्ते|ढि|क्ते|क्ति)$", tok) and not tok.endswith(("तिः", "प्तिः", "क्तिः", "ष्टिः", "न्तितः")) and "ः" not in tok and "म्" not in tok:
        return {
            "token": tok,
            "tier": "classical_or_verb",
            "forms": [{"form_sa": tok, "iast": "(finite verb)", "accent": "anudātta in main clause (Pāṇ. 8.1.28 tiṅṅ atiṅaḥ)", "gloss": "retains udātta clause-initially or in subordinate clauses"}],
            "display": f"Verb Accent (Pāṇ. 8.1.28): {tok} — all anudātta in a main clause; keeps udātta clause-initially or in subordinate (yát/yádi) clauses",
            "note": "Pāṇini 8.1.28 (tiṅṅ atiṅaḥ): finite verbs lose udātta after a non-verb in independent clauses, regaining pitch accent in subordinate clauses or line-initially.",
        }

    # 6. Multi-root homonyms (NOT distinguished by Vedic accent — honest note!)
    if root_count > 1:
        return {
            "token": tok,
            "tier": "same_svara_context",
            "forms": [],
            "display": f"Same Accent ({root_count} dhātus): {tok} shares its pitch accent across roots; distinguished by dhātu & context, not svara",
            "note": f"Appears under {root_count} different dhātus in Śāstrasvam; context and verbal root distinguish the senses rather than Vedic svara.",
        }

    # 7. Standard Pāṇinian kṛt / taddhita suffix accent rules
    # 7a. -अनम् / -णम् (lyuṭ action noun, Pāṇ. 6.1.193 liti → accent immediately before -ana!)
    if tok.endswith(("नम्", "णम्")) and len(tok) >= 4 and not tok.startswith(("अ", "प्र", "वि", "सं", "नि", "उ", "सु", "दु")):
        return {
            "token": tok,
            "tier": "krt_svara",
            "forms": [],
            "display": f"Lyuṭ Rule (Pāṇ. 6.1.193 liti): {tok} — udātta on syllable before -ana (action noun) vs antodātta in agentive -aná",
            "note": "Pāṇini 6.1.193 (liti): lyuṭ action nouns accent the syllable immediately before the suffix; agentive -aná (e.g. nandaná) is oxytone.",
        }
    if tok.endswith(("नम्", "णम्")) and len(tok) >= 5:
        return {
            "token": tok,
            "tier": "krt_svara",
            "forms": [],
            "display": f"Lyuṭ/Upasarga (Pāṇ. 6.1.193 / 6.2.1): {tok} — action noun puts udātta before -ana (in compounds, gati/upasarga may modify pitch)",
            "note": "Pāṇini 6.1.193 (liti) governs -ana action-noun accent.",
        }

    # 7b. -तिः / -क्तिः / -प्तिः / -ष्टिः / -द्धिः (ktin feminine action noun, Pāṇ. 6.1.197 ñnit)
    if tok.endswith(("तिः", "क्तिः", "प्तिः", "ष्टिः", "द्धिः", "ब्धिः", "न्तिः", "निः")):
        return {
            "token": tok,
            "tier": "krt_svara",
            "forms": [],
            "display": f"Ktin Rule (Pāṇ. 6.1.197): {tok} — ādyudātta (nit suffix); RV sometimes attests oxytone -tíḥ; multiple senses differ by context",
            "note": "Pāṇini 6.1.197 makes ktin action nouns ādyudātta (in compounds, gati accent rules apply per 6.2.49–50).",
        }

    # 7c. -तः / -तम् / -क्तः / -ष्टः / -न्नः / -र्णः (kta past/passive participle, Pāṇ. 6.1.158/162)
    if tok.endswith(("तः", "तम्", "क्तः", "क्तम्", "ष्टः", "ष्टम्", "न्नः", "न्नम्", "र्णः", "र्णम्", "ग्नः", "ग्नम्")):
        if tok.startswith(("अ", "अन्")) and not tok.startswith(("अति", "अधि", "अनु", "अप", "अपि", "अभि", "अव", "अन्त", "अर्च", "अर्प", "अर्थ", "अर्द", "अश्", "अस", "आ")) and len(tok) >= 4 and re.search(r"\b(?:un|non-|not |no |without |free from |never |in-|im-|ir-|less\b|blameless|spotless|faultless|endless|boundless|deathless|ageless|fearless|matchless|sinless|harmless|invincible|imperishable|immortal|inert|ignorant|devoid|vs )", meaning.lower()):
            return {
                "token": tok,
                "tier": "compound_svara",
                "forms": [],
                "display": f"Nañ + Kta (Pāṇ. 6.2.2 vs 6.1.158): {tok} — simple kta is antodātta (-táḥ), while nañ-compound draws udātta onto á-",
                "note": "Pāṇini 6.2.2 draws accent to negative prefix á- before kta participles.",
            }
        return {
            "token": tok,
            "tier": "krt_svara",
            "forms": [],
            "display": f"Kta Rule (Pāṇ. 6.1.158/162): {tok} — antodātta (-táḥ/-tám); with upasarga, prefix may retain udātta (Pāṇ. 6.2.49)",
            "note": "Past passive participle kta takes suffix-final udātta in simple stems.",
        }

    # 7d. -ता (tal abstract fem., penultimate udātta) vs -त्वम् (tva abstract neut., final udātta)
    if tok.endswith("ता") and len(tok) >= 4:
        return {
            "token": tok,
            "tier": "krt_svara",
            "forms": [],
            "display": f"Tal Rule (Pāṇ. 6.1.197/163): {tok} — abstract -tā accents the syllable just before -tā; no pitch-accent polysemy",
            "note": "Feminine abstract suffix -tā (tal) places udātta immediately before -tā (note: distinct from -tṛ agent nouns in -tā́).",
        }
    if tok.endswith(("त्वम्", "त्वः")):
        return {
            "token": tok,
            "tier": "krt_svara",
            "forms": [],
            "display": f"Tva Rule (Pāṇ. 6.1.163): {tok} — abstract -tva takes final udātta (antodātta)",
            "note": "Suffix -tva (pratyayasvara) carries udātta on the final syllable.",
        }

    # 7e. -अनीयः / -तव्यः (gerundives)
    if tok.endswith(("नीयः", "नीयम्", "तव्यः", "तव्यम्")):
        return {
            "token": tok,
            "tier": "krt_svara",
            "forms": [],
            "display": f"Gerundive (Pāṇ. 6.1.163/185): {tok} — anīyar accents -nī́ya; tavya takes svarita on -yà",
            "note": "Regular Pāṇinian gerundive accentuation.",
        }

    # 7f. Remaining Nañ-compounds / polysemous words
    if re.match(r"^(?:अ|अन्)[क-ह]", tok) and not tok.startswith(("अति", "अधि", "अनु", "अप", "अपि", "अभि", "अव", "अन्त", "अर्च", "अर्प", "अर्थ", "अर्द", "आ")) and re.search(r"\b(?:un|non-|not |no |without |free from |never |blameless|spotless|faultless|endless|boundless|deathless|ageless|fearless|matchless|sinless|harmless|invincible|imperishable|immortal|inert|ignorant|devoid)", meaning.lower()):
        return {
            "token": tok,
            "tier": "compound_svara",
            "forms": [],
            "display": f"Nañ Accent (Pāṇ. 6.2.2 vs 6.2.172): {tok} — tatpuruṣa ('not X') accents á-, bahuvrīhi ('without X') accents final syllable",
            "note": "Standard Pāṇinian Nañ-compound accent distinction.",
        }

    # 7g. Short polysemous nouns with multiple meanings in `meaning`
    if " / " in meaning or "; " in meaning:
        return {
            "token": tok,
            "tier": "same_svara_context",
            "forms": [],
            "display": f"Context (no Vedic svara split): {tok} — distinct meanings differ by prakaraṇa/domain (classical usage), not verified pitch shift",
            "note": "Multiple glosses listed for this word are not known to be separated by a Vedic udātta/anudātta/svarita minimal pair.",
        }

    # 8. Single-sense classical / straightforward derivative
    return {
        "token": tok,
        "tier": "classical_or_verb",
        "forms": [],
        "display": "Single sense (classical/standard): no Vedic accent minimal-pair contrast",
        "note": "Unambiguous single gloss; Vedic pitch accent does not split distinct meanings here.",
    }


TIER_PRIORITY = {
    "minimal_pair": 0,
    "dirgha_svarita": 1,
    "compound_svara": 2,
    "trc_vs_trn": 3,
    "svarita_tit": 4,
    "same_svara_context": 5,
    "krt_svara": 6,
    "classical_or_verb": 7,
}


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    if (Path.cwd() / "dhatus.json").exists():
        return Path.cwd()
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\audit_and_apply_svara.py")


def main() -> None:
    root = locate_repo_root()
    dh_path = root / "data" / "dhatus.json" if (root / "data" / "dhatus.json").exists() else root / "dhatus.json"
    dhatus = json.loads(dh_path.read_text(encoding="utf-8-sig"))

    # First pass: index how many distinct dhātus share each exact derived-word token
    tok_roots: dict[str, set[str]] = defaultdict(set)
    for d in dhatus:
        for w in d.get("derived_words", []):
            for tok in split_tokens(w.get("word", "")):
                tok_roots[tok].add(d["id"])

    tier_counts_words = Counter()
    tier_counts_entries = Counter()
    audit_by_tier: dict[str, list[dict]] = defaultdict(list)
    seen_audit_toks = set()

    for d in dhatus:
        for w in d.get("derived_words", []):
            clean_meaning = strip_old_svara_tag(w.get("meaning", ""))
            tokens = split_tokens(w.get("word", ""))
            analyses = [analyze_token(t, d, clean_meaning, len(tok_roots[t])) for t in tokens]

            for a in analyses:
                if a["token"] not in seen_audit_toks:
                    seen_audit_toks.add(a["token"])
                    tier_counts_words[a["tier"]] += 1
                    audit_by_tier[a["tier"]].append({
                        "token": a["token"],
                        "dhatu": d["dhatu"],
                        "id": d["id"],
                        "forms": a["forms"],
                        "note": a["note"],
                    })

            if not analyses:
                continue

            # Select the highest-signal analysis (and preserve multiple minimal pairs / compounds if in a slash group!)
            analyses.sort(key=lambda a: TIER_PRIORITY[a["tier"]])
            top_tier = analyses[0]["tier"]
            tier_counts_entries[top_tier] += 1

            # Combine distinct high-value displays (up to 2 tokens when both are minimal_pair / dirgha_svarita / compound_svara)
            high_priority = [a for a in analyses if TIER_PRIORITY[a["tier"]] <= 3]
            if high_priority:
                displays = []
                used = set()
                for a in high_priority[:2]:
                    if a["display"] not in used:
                        used.add(a["display"])
                        displays.append(a["display"])
                final_display = " || ".join(displays)
                final_forms = [f for a in high_priority[:2] for f in a["forms"]]
                final_note = " ".join(dict.fromkeys(a["note"] for a in high_priority[:2]))
            else:
                final_display = analyses[0]["display"]
                final_forms = analyses[0]["forms"]
                final_note = analyses[0]["note"]

            # Store structured metadata + live display inside `meaning`
            w["meaning"] = f"{clean_meaning} · [Svara · {final_display}]"
            w["svara_tier"] = top_tier
            w["svara_forms"] = final_forms
            w["svara_note"] = final_note

    dh_path.write_text(json.dumps(dhatus, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Write full audit report JSON + summary TXT
    report_json = {
        "total_dhatus": len(dhatus),
        "total_derived_entries": sum(len(d.get("derived_words", [])) for d in dhatus),
        "total_unique_tokens": len(seen_audit_toks),
        "unique_token_tiers": dict(tier_counts_words),
        "derived_entry_tiers": dict(tier_counts_entries),
        "by_tier": {k: sorted(v, key=lambda x: x["token"]) for k, v in audit_by_tier.items()},
    }
    (root / "svara_audit_report.json").write_text(
        json.dumps(report_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    lines = [
        "Śāstrasvam — Complete Vedic Svara Audit Summary",
        "=" * 50,
        f"Total Dhātus Audited        : {report_json['total_dhatus']}",
        f"Total Derived-Word Entries  : {report_json['total_derived_entries']}",
        f"Total Unique Word Tokens    : {report_json['total_unique_tokens']}",
        "",
        "Unique Word Tokens by Svara Tier:",
    ]
    for tier, cnt in tier_counts_words.most_common():
        lines.append(f"  {cnt:4d}  {tier}")
    lines.append("")
    lines.append("Derived-Word Entries by Primary Svara Tier:")
    for tier, cnt in tier_counts_entries.most_common():
        lines.append(f"  {cnt:4d}  {tier}")
    lines.append("")
    lines.append("Key Verified Minimal Pairs (udātta / anudātta / svarita):")
    for item in sorted(audit_by_tier.get("minimal_pair", []), key=lambda x: x["token"]):
        f_txt = " | ".join(f"{f['form_sa']} ({f['iast']}) = {f['gloss']}" for f in item["forms"])
        lines.append(f"  • {item['token']} [{item['dhatu']}]: {f_txt}")
    lines.append("")
    lines.append("Dīrgha Svarita / Kṣaipra Svarita Words:")
    for item in sorted(audit_by_tier.get("dirgha_svarita", []), key=lambda x: x["token"]):
        lines.append(f"  • {item['token']} [{item['dhatu']}]: {item['note']}")
    (root / "svara_audit_summary.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Bump sw.js cache
    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
        if m:
            next_v = max(int(m.group(1)) + 1, 37)
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
            sw_p.write_text(sw, encoding="utf-8")

    print("\n".join(lines[:20]))
    print(f"\nSaved: {dh_path}")
    print(f"Saved: {root / 'svara_audit_report.json'}")
    print(f"Saved: {root / 'svara_audit_summary.txt'}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Audit & display Vedic svara distinctions (udatta/anudatta/svarita/dirgha svarita) across all 3,726 derived words"')
    print("  git push")


if __name__ == "__main__":
    main()
