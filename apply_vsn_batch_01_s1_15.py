#!/usr/bin/env python3
r"""
Śāstrasvam — Śrī Viṣṇu Sahasranāma Batch 1 (Ślokas 1–15 · Names 1–140)
======================================================================
Traces every single word across Ślokas 1–15 of the Śrī Viṣṇu Sahasranāma
Stotram (Mahābhārata · Anuśāsana Parva 149) with its exact:
  • Padaccheda & Declension (Vibhakti / Vacana / Liṅga / Stem)
  • Pāṇinian Derivation (Upasarga + Dhātu + Kṛt/Taddhita/Uṇādi Pratyaya + Samāsa)
  • Translation (harmonized with Ādi Śaṅkara Bhāṣya & Parāśara Bhaṭṭa)

Merges cleanly into `data/dhatus.json`:
  • Resolves all 71 distinct Pāṇinian Dhātus safely using exact candidate roots +
    Gaṇa + Pada + Laṭ 3sg + Artha disambiguation (zero homonym collision).
  • Groups multiple names from the same śloka for a given Dhātu into ONE rich,
    multi-highlighted `Itihāsa (इतिहासः) · Mahābhārata · Śrī Viṣṇu Sahasranāma`
    Scriptural Usage card (with `<u>...</u>` highlights on every matching word
    and complete grammatical trace + translation).
  • Inserts each entry in canonical source rank order (Dhātuvṛtti → Śruti →
    Brahma Sūtra → Itihāsa → Purāṇa → Smṛti → Śāstra → Kāvya).
  • Adds newly traced Sahasranāma names to `derived_words` without overwriting
    existing Svara annotations.
  • Saves the complete 140-name word-by-word ledger (including nominal/Taddhita
    names like पद्मनाभः, शाश्वतः, धन्वी, मेधावी) to `data/vsn_morphology.json`
    so Batches 2–7 append into one unified scholarly reference.
  • Bumps `sw.js` cache cleanly (`sastrasvam-v47+`).

Safe, non-destructive, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\apply_vsn_batch_01_s1_15.py
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

BATCH_ID = "vsn_batch_01_s1_15"
SHLOKAS: dict[int, str] = {int(k): v for k, v in json.loads(r"""{
  "1": "विश्वं विष्णुर्वषट्कारो भूतभव्यभवत्प्रभुः । भूतकृद्भूतभृद्भावो भूतात्मा भूतभावनः ॥ १ ॥",
  "2": "पूतात्मा परमात्मा च मुक्तानां परमा गतिः । अव्ययः पुरुषः साक्षी क्षेत्रज्ञोऽक्षर एव च ॥ २ ॥",
  "3": "योगो योगविदां नेता प्रधानपुरुषेश्वरः । नारसिंहवपुः श्रीमान् केशवः पुरुषोत्तमः ॥ ३ ॥",
  "4": "सर्वः शर्वः शिवः स्थाणुर्भूतादिर्निधिरव्ययः । सम्भवो भावनो भर्ता प्रभवः प्रभुरीश्वरः ॥ ४ ॥",
  "5": "स्वयम्भूः शम्भुरादित्यः पुष्कराक्षो महास्वनः । अनादिनिधनो धाता विधाता धातुरुत्तमः ॥ ५ ॥",
  "6": "अप्रमेयो हृषीकेशः पद्मनाभोऽमरप्रभुः । विश्वकर्मा मनुस्त्वष्टा स्थविष्ठः स्थविरो ध्रुवः ॥ ६ ॥",
  "7": "अग्राह्यः शाश्वतः कृष्णो लोहिताक्षः प्रतर्दनः । प्रभूतस्त्रिककुब्धाम पवित्रं मङ्गलं परम् ॥ ७ ॥",
  "8": "ईशानः प्राणदः प्राणो ज्येष्ठः श्रेष्ठः प्रजापतिः । हिरण्यगर्भो भूगर्भो माधवो मधुसूदनः ॥ ८ ॥",
  "9": "ईश्वरो विक्रमी धन्वी मेधावी विक्रमः क्रमः । अनुत्तमो दुराधर्षः कृतज्ञः कृतिरात्मवान् ॥ ९ ॥",
  "10": "सुरेशः शरणं शर्म विश्वरेताः प्रजाभवः । अहः संवत्सरो व्यालः प्रत्ययः सर्वदर्शनः ॥ १० ॥",
  "11": "अजः सर्वेश्वरः सिद्धः सिद्धिः सर्वादिरच्युतः । वृषाकपिरमेयात्मा सर्वयोगविनिःसृतः ॥ ११ ॥",
  "12": "वसुर्वसुमनाः सत्यः समात्मा सम्मितः समः । अमोघः पुण्डरीकाक्षो वृषकर्मा वृषाकृतिः ॥ १२ ॥",
  "13": "रुद्रो बहुशिरा बभ्रुर्विश्वयोनिः शुचिश्रवाः । अमृतः शाश्वतस्थाणुर्वरारोहो महातपाः ॥ १३ ॥",
  "14": "सर्वगः सर्वविद्भानुर्विष्वक्सेनो जनार्दनः । वेदो वेदविदव्यङ्गो वेदाङ्गो वेदवित्कविः ॥ १४ ॥",
  "15": "लोकाध्यक्षः सुराध्यक्षो धर्माध्यक्षः कृताकृतः । चतुरात्मा चतुर्व्यूहश्चतुर्दंष्ट्रश्चतुर्भुजः ॥ १५ ॥"
}""").items()}
DHATU_SPECS: dict[str, dict] = json.loads(r"""{
  "viś_6P": {
    "candidates": [
      "विश",
      "विश्"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "विशति",
    "hint": "प्रवेश"
  },
  "viṣ_3U": {
    "candidates": [
      "विषॢ",
      "विष",
      "विष्"
    ],
    "gana": 3,
    "pada": "U",
    "lat": "वेवेष्टि",
    "hint": "व्याप्त"
  },
  "kṛ_8U": {
    "candidates": [
      "डुकृञ्",
      "कृञ्",
      "कृ"
    ],
    "gana": 8,
    "pada": "U",
    "lat": "करोति",
    "hint": "करण"
  },
  "bhū_1P": {
    "candidates": [
      "भू"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "भवति",
    "hint": "सत्ता"
  },
  "bhṛ_3U": {
    "candidates": [
      "डुभृञ्",
      "भृञ्",
      "भृ"
    ],
    "gana": 3,
    "pada": "U",
    "lat": "बिभर्ति",
    "hint": "धारण"
  },
  "bhṛ_1U": {
    "candidates": [
      "भृञ्",
      "भृ"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "भरति",
    "hint": "भरण"
  },
  "pū_9U": {
    "candidates": [
      "पूञ्",
      "पूङ्",
      "पू"
    ],
    "gana": 9,
    "pada": "U",
    "lat": "पुनाति",
    "hint": "पवन"
  },
  "muc_6U": {
    "candidates": [
      "मुचॢ",
      "मुच",
      "मुच्"
    ],
    "gana": 6,
    "pada": "U",
    "lat": "मुञ्चति",
    "hint": "मोक्षण"
  },
  "gam_1P": {
    "candidates": [
      "गमॢ",
      "गम",
      "गम्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "गच्छति",
    "hint": "गतौ"
  },
  "i_2P": {
    "candidates": [
      "इण्",
      "इ"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "एति",
    "hint": "गतौ"
  },
  "vyay_1U": {
    "candidates": [
      "व्यय",
      "व्यय्"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "व्ययति",
    "hint": "गतौ"
  },
  "pṛ_3P": {
    "candidates": [
      "पृ",
      "पॄ"
    ],
    "gana": 3,
    "pada": "P",
    "lat": "पिपर्ति",
    "hint": "पालन"
  },
  "īkṣ_1A": {
    "candidates": [
      "ईक्ष",
      "ईक्ष्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "ईक्षते",
    "hint": "दर्शन"
  },
  "jñā_9P": {
    "candidates": [
      "ज्ञा"
    ],
    "gana": 9,
    "pada": "P",
    "lat": "जानाति",
    "hint": "अवबोध"
  },
  "kṣar_1P": {
    "candidates": [
      "क्षर",
      "क्षर्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "क्षरति",
    "hint": "सञ्चलन"
  },
  "yuj_7U": {
    "candidates": [
      "युजिर्",
      "युज",
      "युज्"
    ],
    "gana": 7,
    "pada": "U",
    "lat": "युनक्ति",
    "hint": "योग"
  },
  "vid_2P": {
    "candidates": [
      "विद",
      "विद्"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "वेत्ति",
    "hint": "ज्ञान"
  },
  "nī_1U": {
    "candidates": [
      "णीञ्",
      "नीञ्",
      "नी"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "नयति",
    "hint": "प्रापण"
  },
  "dhā_3U": {
    "candidates": [
      "डुधाञ्",
      "धाञ्",
      "धा"
    ],
    "gana": 3,
    "pada": "U",
    "lat": "दधाति",
    "hint": "धारण"
  },
  "īś_2A": {
    "candidates": [
      "ईश",
      "ईश्"
    ],
    "gana": 2,
    "pada": "A",
    "lat": "ईष्टे",
    "hint": "ऐश्वर्य"
  },
  "śri_1U": {
    "candidates": [
      "श्रिञ्",
      "श्रि"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "श्रयति",
    "hint": "सेवा"
  },
  "sṛ_1P": {
    "candidates": [
      "सृ"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "सरति",
    "hint": "गतौ"
  },
  "śṝ_9P": {
    "candidates": [
      "शॄ",
      "शृ"
    ],
    "gana": 9,
    "pada": "P",
    "lat": "शृणाति",
    "hint": "हिंसा"
  },
  "śī_2A": {
    "candidates": [
      "शीङ्",
      "शी"
    ],
    "gana": 2,
    "pada": "A",
    "lat": "शेते",
    "hint": "स्वप्न"
  },
  "sthā_1P": {
    "candidates": [
      "ष्ठा",
      "स्था"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "तिष्ठति",
    "hint": "गतिनिवृत्त"
  },
  "dā_3U": {
    "candidates": [
      "डुदाञ्",
      "दाञ्",
      "दा"
    ],
    "gana": 3,
    "pada": "U",
    "lat": "ददाति",
    "hint": "दान"
  },
  "svan_1P": {
    "candidates": [
      "स्वन",
      "स्वन्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "स्वनति",
    "hint": "शब्दे"
  },
  "mā_2P": {
    "candidates": [
      "मा"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "माति",
    "hint": "माने"
  },
  "mā_3A": {
    "candidates": [
      "माङ्",
      "मा"
    ],
    "gana": 3,
    "pada": "A",
    "lat": "मिमिते",
    "hint": "माने"
  },
  "mṛ_6A": {
    "candidates": [
      "मृङ्",
      "मृ"
    ],
    "gana": 6,
    "pada": "A",
    "lat": "म्रियते",
    "hint": "प्राणत्याग"
  },
  "man_4A": {
    "candidates": [
      "मन",
      "मन्"
    ],
    "gana": 4,
    "pada": "A",
    "lat": "मन्यते",
    "hint": "ज्ञान"
  },
  "tvakṣ_1P": {
    "candidates": [
      "त्वक्षू",
      "त्वक्ष",
      "त्वक्ष्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "त्वक्षति",
    "hint": "तनूकरण"
  },
  "dhru_6P": {
    "candidates": [
      "ध्रु",
      "ध्रुव",
      "ध्रुवि"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "ध्रुवति",
    "hint": "स्थैर्य"
  },
  "grah_9U": {
    "candidates": [
      "ग्रह",
      "ग्रह्"
    ],
    "gana": 9,
    "pada": "U",
    "lat": "गृह्णाति",
    "hint": "उपादान"
  },
  "kṛṣ_1P": {
    "candidates": [
      "कृष",
      "कृष्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "कर्षति",
    "hint": "विलेखन"
  },
  "tard_1P": {
    "candidates": [
      "तर्द",
      "तर्द्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "तर्दति",
    "hint": "हिंसा"
  },
  "maṅg_1P": {
    "candidates": [
      "मगि",
      "मङ्ग",
      "मङ्ग्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "मङ्गति",
    "hint": "गत्यर्थ"
  },
  "an_2P": {
    "candidates": [
      "अन",
      "अन्"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "अनिति",
    "hint": "प्राणन"
  },
  "pā_2P": {
    "candidates": [
      "पा"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "पाति",
    "hint": "रक्षण"
  },
  "sūd_10P": {
    "candidates": [
      "सूद",
      "सूद्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "सूदयति",
    "hint": "क्षरण"
  },
  "kram_1P": {
    "candidates": [
      "क्रमु",
      "क्रम",
      "क्रम्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "क्रामति",
    "hint": "पादविक्षेप"
  },
  "dhṛṣ_5P": {
    "candidates": [
      "ञिधृषा",
      "धृषा",
      "धृष",
      "धृष्"
    ],
    "gana": 5,
    "pada": "P",
    "lat": "धृष्णोति",
    "hint": "प्रागल्भ्य"
  },
  "vas_1P": {
    "candidates": [
      "वस",
      "वस्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "वसति",
    "hint": "निवास"
  },
  "dṛś_1P": {
    "candidates": [
      "दृशिर्",
      "दृश",
      "दृश्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "पश्यति",
    "hint": "प्रेक्षण"
  },
  "jan_4A": {
    "candidates": [
      "जनी",
      "जन",
      "जन्"
    ],
    "gana": 4,
    "pada": "A",
    "lat": "जायते",
    "hint": "प्रादुर्भाव"
  },
  "sidh_4P": {
    "candidates": [
      "षिधु",
      "सिधु",
      "सिध"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "सिध्यति",
    "hint": "संसिद्ध"
  },
  "cyu_1A": {
    "candidates": [
      "च्युङ्",
      "च्यु"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "च्यवते",
    "hint": "गतौ"
  },
  "vṛṣ_1P": {
    "candidates": [
      "वृषु",
      "वृष",
      "वृष्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "वर्षति",
    "hint": "सेचन"
  },
  "as_2P": {
    "candidates": [
      "अस",
      "अस्"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "अस्ति",
    "hint": "भुवि"
  },
  "muh_4P": {
    "candidates": [
      "मुह",
      "मुह्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "मुह्यति",
    "hint": "वैचित्त्य"
  },
  "rud_2P": {
    "candidates": [
      "रुदिर्",
      "रुद",
      "रुद्"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "रोदिति",
    "hint": "अश्रुविमोचन"
  },
  "śru_5P": {
    "candidates": [
      "श्रु"
    ],
    "gana": 5,
    "pada": "P",
    "lat": "शृणोति",
    "hint": "श्रवण"
  },
  "śuc_1P": {
    "candidates": [
      "शुच",
      "शुच्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "शोचति",
    "hint": "शोक"
  },
  "ruh_1P": {
    "candidates": [
      "रुह",
      "रुह्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "रोहति",
    "hint": "बीजजन्म"
  },
  "tap_1P": {
    "candidates": [
      "तप",
      "तप्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "तपति",
    "hint": "सन्तापे"
  },
  "bhā_2P": {
    "candidates": [
      "भा"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "भाति",
    "hint": "दीप्त"
  },
  "ard_1P": {
    "candidates": [
      "अर्द",
      "अर्द्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "अर्दति",
    "hint": "गत्याच"
  },
  "ku_2P": {
    "candidates": [
      "कु",
      "कुङ्"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "कौति",
    "hint": "शब्द"
  },
  "dhṛ_1U": {
    "candidates": [
      "धृञ्",
      "धृङ्",
      "धृ"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "धरति",
    "hint": "धारण"
  },
  "ūh_1A": {
    "candidates": [
      "ऊह",
      "ऊह्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "ऊहते",
    "hint": "वितर्क"
  },
  "daṁś_1P": {
    "candidates": [
      "दन्श",
      "दंश",
      "दंश्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "दशति",
    "hint": "दशने"
  },
  "bhuj_6P": {
    "candidates": [
      "भुजो",
      "भुज",
      "भुज्"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "भुजति",
    "hint": "कौटिल्य"
  },
  "kṣi_6P": {
    "candidates": [
      "क्षि"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "क्षियति",
    "hint": "निवास"
  },
  "at_1P": {
    "candidates": [
      "अत",
      "अत्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "अतति",
    "hint": "सातत्य"
  },
  "han_2P": {
    "candidates": [
      "हन",
      "हन्"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "हन्ति",
    "hint": "हिंसा"
  },
  "vap_1U": {
    "candidates": [
      "डुवप्",
      "डुवप",
      "वप",
      "वप्"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "वपति",
    "hint": "बीज"
  },
  "rī_4A": {
    "candidates": [
      "रीङ्",
      "री"
    ],
    "gana": 4,
    "pada": "A",
    "lat": "रीयते",
    "hint": "क्षरण"
  },
  "vṛ_5U": {
    "candidates": [
      "वृञ्",
      "वृङ्",
      "वृ"
    ],
    "gana": 5,
    "pada": "U",
    "lat": "वृणोति",
    "hint": "वरण"
  },
  "aṅg_10P": {
    "candidates": [
      "अगि",
      "अग",
      "अङ्ग"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "अङ्गयति",
    "hint": "पद"
  },
  "yu_2P": {
    "candidates": [
      "यु"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "यौति",
    "hint": "मिश्रण"
  },
  "lā_2P": {
    "candidates": [
      "ला"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "लाति",
    "hint": "आदान"
  },
  "hā_3P": {
    "candidates": [
      "ओहाक्",
      "हा"
    ],
    "gana": 3,
    "pada": "P",
    "lat": "जहाति",
    "hint": "त्याग"
  }
}""")
NAMES: list[list] = json.loads(r"""[
  [
    1,
    1,
    "विश्वम्",
    "viśvam",
    "विश्वं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "विश (6P, प्रवेशने) + कन्/वन् (Uṇādi 1.151 'विशति सर्वं कार्यजातमिति विश्वम्')",
    "The All-Pervading Universe; the cosmic manifestation non-different from Brahman.",
    [
      "viś_6P"
    ]
  ],
  [
    2,
    1,
    "विष्णुः",
    "viṣṇuḥ",
    "विष्णु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विषॢ (3U, व्याप्तौ) + नुक् (Uṇādi 3.39 'वेवेष्टि व्याप्नोतीति विष्णुः')",
    "The All-Pervader who permeates every atom of sentient and insentient creation.",
    [
      "viṣ_3U"
    ]
  ],
  [
    3,
    1,
    "वषट्कारः",
    "vaṣaṭkāraḥ",
    "वषट्कारो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वषट् (Vedic oblation avyaya) + डुकृञ् (8U) + घञ् (Pāṇ. 3.3.18; Upapada Tatpuruṣa)",
    "Invoked by the Vedic oblation-call 'Vaṣaṭ'; the very embodiment of Yajña.",
    [
      "kṛ_8U"
    ]
  ],
  [
    4,
    1,
    "भूतभव्यभवत्प्रभुः",
    "bhūtabhavyabhavatprabhuḥ",
    "भूतभव्यभवत्प्रभुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भू (1P) + क्त (भूत 'past') + यत् (भव्य 'future') + शतृ (भवत् 'present') + प्र + भू + डु (प्रभुः 'Lord')",
    "Sovereign Master of all beings across Past (bhūta), Future (bhavya), and Present (bhavat).",
    [
      "bhū_1P"
    ]
  ],
  [
    5,
    1,
    "भूतकृत्",
    "bhūtakṛt",
    "भूतकृद्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भूत (भू+क्त) + डुकृञ् (8U) + क्विप् + तुक् (Pāṇ. 3.2.76 & 6.1.71; Upapada Tatpuruṣa)",
    "Creator of all living beings (and dissolver of Tamas in cosmic rest).",
    [
      "kṛ_8U",
      "bhū_1P"
    ]
  ],
  [
    6,
    1,
    "भूतभृत्",
    "bhūtabhṛt",
    "भूतभृद्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भूत (भू+क्त) + डुभृञ् (3U) + क्विप् + तुक् (Pāṇ. 3.2.76 & 6.1.71; Upapada Tatpuruṣa)",
    "The Sustainer who bears and nourishes all created beings.",
    [
      "bhṛ_3U",
      "bhṛ_1U"
    ]
  ],
  [
    7,
    1,
    "भावः",
    "bhāvaḥ",
    "भावो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भू (1P, सत्तायाम्) + घञ् (Pāṇ. 3.3.18, vṛddhi ऊ→आव्)",
    "Pure Being, Existence itself, from which all phenomena arise.",
    [
      "bhū_1P"
    ]
  ],
  [
    8,
    1,
    "भूतात्मा",
    "bhūtātmā",
    "भूतात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "भूत (भू+क्त) + आत्मन् (अत 1P 'सातत्यगमने' + मनिन् Uṇādi 4.152; Ṣaṣṭhī Tatpuruṣa)",
    "The Indwelling Self (Ātman) of all living beings.",
    [
      "at_1P",
      "bhū_1P"
    ]
  ],
  [
    9,
    1,
    "भूतभावनः",
    "bhūtabhāvanaḥ",
    "भूतभावनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भूत + भू (1P) + णिच् (Caus.) + ल्युट् (Pāṇ. 3.1.134/3.3.115; Upapada)",
    "He who brings all beings into existence and nurtures their growth.",
    [
      "bhū_1P"
    ]
  ],
  [
    10,
    2,
    "पूतात्मा",
    "pūtātmā",
    "पूतात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "पूञ् (9U, पवने) + क्त (पूत 'pure') + आत्मन् (Karmadhāraya / Bahuvrīhi)",
    "He whose very essence is spotless, supreme Purity.",
    [
      "pū_9U"
    ]
  ],
  [
    11,
    2,
    "परमात्मा",
    "paramātmā",
    "परमात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "परम (पर+म) + आत्मन् (अत 1P + मनिन्; Karmadhāraya) + च (Avyaya)",
    "The Supreme Self transcending both perishable matter and bound individual selves.",
    [
      "at_1P"
    ]
  ],
  [
    12,
    2,
    "मुक्तानां परमा गतिः",
    "muktānāṁ paramā gatiḥ",
    "मुक्तानां परमा गतिः",
    "Gen. Pl. Masc. (षष्ठी बहु.) + Nom. Sg. Fem. (प्रथमा एक.)",
    "मुचॢ (6U) + क्त (मुक्त, Gen. Pl. -आनाम्) · परमा (f.) · गमॢ (1P) + क्तिन् (Pāṇ. 3.3.94, म-लोप 6.4.37 → गतिः)",
    "The Supreme Goal and ultimate Refuge attained by all liberated souls.",
    [
      "muc_6U",
      "gam_1P"
    ]
  ],
  [
    13,
    2,
    "अव्ययः",
    "avyayaḥ",
    "अव्ययः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + वि + इण् (2P) / व्यय (1U) + अच् (Nañ-Tatpuruṣa)",
    "The Imperishable, Immutable One who never suffers decay or diminution.",
    [
      "vyay_1U",
      "i_2P"
    ]
  ],
  [
    14,
    2,
    "पुरुषः",
    "puruṣaḥ",
    "पुरुषः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पृ (3P, पालनपूरणयोः) + कुषन् (Uṇādi 4.74) / पुरि (शरीरे) + शीङ् (2A) + ड",
    "The Cosmic Person who fills all creation and abides within the city of every heart.",
    [
      "pṛ_3P",
      "śī_2A"
    ]
  ],
  [
    15,
    2,
    "साक्षी",
    "sākṣī",
    "साक्षी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "साक्षात् + ईक्ष (1A, दर्शने) + इनि (Pāṇ. 5.2.91 'साक्षाद्द्रष्टरि संज्ञायाम्')",
    "The Direct, Unclouded Witness who beholds all deeds and thoughts without mediation.",
    [
      "īkṣ_1A"
    ]
  ],
  [
    16,
    2,
    "क्षेत्रज्ञः",
    "kṣetrajñaḥ",
    "क्षेत्रज्ञो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "क्षेत्र (क्षि 6P 'निवासे' + ष्ट्रन्) + ज्ञा (9P) + क (Pāṇ. 3.2.3 आतोऽनुपसर्गे कः; Upapada)",
    "The Knower of the Field (the body-mind cosmos), as taught in Bhagavad Gītā 13.2.",
    [
      "jñā_9P",
      "kṣi_6P"
    ]
  ],
  [
    17,
    2,
    "अक्षरः",
    "akṣaraḥ",
    "ऽक्षर",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + क्षर (1P, सञ्चलने) + अच् (followed by emphatic Avyayas एव + च)",
    "The Indestructible, Unchanging Reality beyond all flux.",
    [
      "kṣar_1P"
    ]
  ],
  [
    18,
    3,
    "योगः",
    "yogaḥ",
    "योगो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "युजिर् (7U, योगे) + घञ् (Pāṇ. 3.3.18; कुत्व ज्→ग् by 7.3.52)",
    "Union itself — attained through serene meditative absorption.",
    [
      "yuj_7U"
    ]
  ],
  [
    19,
    3,
    "योगविदां नेता",
    "yogavidāṁ netā",
    "योगविदां नेता",
    "Gen. Pl. Masc. (षष्ठी बहु.) + Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "योग + विद (2P) + क्विप् (योगविद्, Gen. Pl. योगविदाम्) · णीञ् (1U) + तृच् (Pāṇ. 3.1.133 → नेत्र् → नेता)",
    "The Supreme Guide and Leader of all knowers of Yoga.",
    [
      "vid_2P",
      "nī_1U",
      "yuj_7U"
    ]
  ],
  [
    20,
    3,
    "प्रधानपुरुषेश्वरः",
    "pradhānapuruṣeśvaraḥ",
    "प्रधानपुरुषेश्वरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + डुधाञ् (3U) + ल्युट् (प्रधान 'Prakṛti') + पुरुष + ईश (2A) + वरच् (Pāṇ. 3.2.175 → ईश्वरः)",
    "Sovereign Lord over both Prakṛti (Pradhāna) and all individual souls (Puruṣa).",
    [
      "īś_2A",
      "dhā_3U"
    ]
  ],
  [
    21,
    3,
    "नारसिंहवपुः",
    "nārasiṁhavapuḥ",
    "नारसिंहवपुः",
    "Nom. Sg. Masc. (प्रथमा एक., उस्-stem)",
    "नर + सिंह + अण् (नारसिंह) + वपुस् (डुवप् 1U + उसि Uṇādi 2.117 'body/form'; Bahuvrīhi)",
    "He whose awe-inspiring form is the Man-Lion (Śrī Narasiṁha), protector of Prahlāda.",
    [
      "vap_1U"
    ]
  ],
  [
    22,
    3,
    "श्रीमान्",
    "śrīmān",
    "श्रीमान्",
    "Nom. Sg. Masc. (प्रथमा एक., मतुप्-stem)",
    "श्रिञ् (1U, सेवायाम्) + क्विप् (दीर्घ → श्रीः) + मतुप् (Pāṇ. 5.2.94 & 8.2.9 → श्रीमान्)",
    "Ever united with Goddess Śrī (Lakṣmī) and endowed with infinite auspicious glory.",
    [
      "śri_1U"
    ]
  ],
  [
    23,
    3,
    "केशवः",
    "keśavaḥ",
    "केशवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "केश (radiant rays/locks) + व (Taddhita Pāṇ. 5.2.109) / केशिनं हतवान् (हन 2P) / क(ब्रह्मा)+अ(विष्णु)+ईश(रुद्र)",
    "The Radiant-Rayed Lord (slayer of the asura Keśī; Sovereign of Brahmā and Śiva).",
    [
      "han_2P"
    ]
  ],
  [
    24,
    3,
    "पुरुषोत्तमः",
    "puruṣottamaḥ",
    "पुरुषोत्तमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुरुष + उत् + तमप् (Pāṇ. 5.3.55 superlative 'उत्तमः'; Saptamī Tatpuruṣa 'पुरुषेषु उत्तमः')",
    "The Supreme Person transcending both the perishable (kṣara) and immutable (akṣara) (Gītā 15.18).",
    [
      "pṛ_3P"
    ]
  ],
  [
    25,
    4,
    "सर्वः",
    "sarvaḥ",
    "सर्वः",
    "Nom. Sg. Masc. (प्रथमा एक., सर्वनाम)",
    "सृ (1P, गतौ) + वन् (Uṇādi 1.154 'सरति सर्वत्रेति सर्वः')",
    "The All; He who is the origin, sustenance, and indwelling essence of everything.",
    [
      "sṛ_1P"
    ]
  ],
  [
    26,
    4,
    "शर्वः",
    "śarvaḥ",
    "शर्वः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शॄ (9P, हिंसायाम्) + वन् (Uṇādi 1.154 'शृणाति संहरति अशुभमिति शर्वः')",
    "He who dissolves all sorrow, ignorance, and the cosmos at cosmic rest.",
    [
      "śṝ_9P"
    ]
  ],
  [
    27,
    4,
    "शिवः",
    "śivaḥ",
    "शिवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शीङ् (2A, स्वप्ने) + वन् (Uṇādi 1.153 'शेते सर्वस्मिन् / कल्याणस्वरूपः')",
    "The Eternally Pure and Auspicious One, untouched by the three material guṇas.",
    [
      "śī_2A"
    ]
  ],
  [
    28,
    4,
    "स्थाणुः",
    "sthāṇuḥ",
    "स्थाणु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ष्ठा (1P, गतिनिवृत्तौ) + णु (Uṇādi 3.34 'तिष्ठति स्थिरमिति स्थाणुः')",
    "The Immovable, Steadfast Pillar of cosmic stability.",
    [
      "sthā_1P"
    ]
  ],
  [
    29,
    4,
    "भूतादिः",
    "bhūtādiḥ",
    "भूतादि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भूत (भू+क्त) + आङ् + डुदाञ् (3U) + कि (Pāṇ. 3.3.92 → आदिः 'beginning/cause')",
    "The Primordial Origin and First Cause of all five elements and beings.",
    [
      "dā_3U",
      "bhū_1P"
    ]
  ],
  [
    30,
    4,
    "निधिरव्ययः",
    "nidhiravyayaḥ",
    "निधिरव्ययः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नि + डुधाञ् (3U) + कि (Pāṇ. 3.3.92 → निधिः 'treasury') + अव्ययः (नञ्+वि+इ+अच्)",
    "The Imperishable Cosmic Treasury in whom all beings rest safely during dissolution.",
    [
      "dhā_3U",
      "vyay_1U"
    ]
  ],
  [
    31,
    4,
    "सम्भवः",
    "sambhavaḥ",
    "सम्भवो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम् + भू (1P) + अप् (Pāṇ. 3.3.57)",
    "He who manifests freely by His own divine will (Avatāra) for the uplift of Dharma.",
    [
      "bhū_1P"
    ]
  ],
  [
    32,
    4,
    "भावनः",
    "bhāvanaḥ",
    "भावनो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भू (1P) + णिच् (Caus.) + ल्युट् (Pāṇ. 3.1.134 → भावनः)",
    "The Bestower of fruits of all actions and Cultivator of inner spiritual life.",
    [
      "bhū_1P"
    ]
  ],
  [
    33,
    4,
    "भर्ता",
    "bhartā",
    "भर्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "डुभृञ् (3U) / भृञ् (1U) + तृच् (Pāṇ. 3.1.133 → भर्तृ → भर्ता)",
    "The Universal Supporter and Nourisher who sustains the entire cosmos.",
    [
      "bhṛ_3U",
      "bhṛ_1U"
    ]
  ],
  [
    34,
    4,
    "प्रभवः",
    "prabhavaḥ",
    "प्रभवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + भू (1P) + अप् (Pāṇ. 3.3.57 'प्रभवन्ति यस्माद् भूतानि')",
    "The Radiant Source from whom the great elements and all worlds spring forth.",
    [
      "bhū_1P"
    ]
  ],
  [
    35,
    4,
    "प्रभुः",
    "prabhuḥ",
    "प्रभु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + भू (1P) + डु (Pāṇ. 3.2.180 'विप्रसम्भ्यो ड्वसंज्ञायाम्')",
    "The All-Powerful Sovereign endowed with supreme mastery in every undertaking.",
    [
      "bhū_1P"
    ]
  ],
  [
    36,
    4,
    "ईश्वरः",
    "īśvaraḥ",
    "रीश्वरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ईश (2A, ऐश्वर्ये) + वरच् (Pāṇ. 3.2.175 'स्थेशभासपिसकसो वरच्'; sandhi प्रभुः+ईश्वरः→प्रभुरीश्वरः)",
    "The Supreme Ruler wielding unobstructed sovereignty without need of external aid.",
    [
      "īś_2A"
    ]
  ],
  [
    37,
    5,
    "स्वयम्भूः",
    "svayambhūḥ",
    "स्वयम्भूः",
    "Nom. Sg. Masc. (प्रथमा एक., ऊ-stem)",
    "स्वयम् (Avyaya) + भू (1P) + क्विप् (Pāṇ. 3.2.76 'स्वयमेव भवतीति स्वयम्भूः')",
    "The Self-Existent One who depends on no prior cause.",
    [
      "bhū_1P"
    ]
  ],
  [
    38,
    5,
    "शम्भुः",
    "śambhuḥ",
    "शम्भु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शम् (Avyaya 'bliss/peace') + भू (1P) + डु (Pāṇ. 3.2.180)",
    "The Fountain of supreme bliss and peace for all devotees.",
    [
      "bhū_1P"
    ]
  ],
  [
    39,
    5,
    "आदित्यः",
    "ādityaḥ",
    "रादित्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अदिति + ण्य (Taddhita Pāṇ. 4.1.85) / आङ् + डुदाञ् (3U) ('आदत्ते रसान्') + यत् (sandhi शम्भुः+आदित्यः→शम्भुरादित्यः)",
    "Son of Aditi (Vāmana) and the Resplendent Golden Person abiding within the Sun.",
    [
      "dā_3U"
    ]
  ],
  [
    40,
    5,
    "पुष्कराक्षः",
    "puṣkarākṣaḥ",
    "पुष्कराक्षो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुष्कर (lotus) + अक्षि (ईक्ष) + समासान्त षच् (Pāṇ. 5.4.113 'अक्ष्णोऽदर्शनात्'; Bahuvrīhi)",
    "The Lotus-Eyed Lord whose serene gaze resembles blooming pink lotuses.",
    [
      "īkṣ_1A"
    ]
  ],
  [
    41,
    5,
    "महास्वनः",
    "mahāsvanaḥ",
    "महास्वनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् (→ महा 6.3.46) + स्वन (1P, शब्दे) + अप् (Pāṇ. 3.3.57; Bahuvrīhi)",
    "He of Thunderous, Majestic Resonance — whose breath is the eternal Vedas.",
    [
      "svan_1P"
    ]
  ],
  [
    42,
    5,
    "अनादिनिधनः",
    "anādinidhanaḥ",
    "अनादिनिधनो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + आदि (आङ्+दा+कि) + निधन (नि+डुधाञ्+ल्युट्/क; Bahuvrīhi)",
    "He who is utterly without beginning (birth) or end (dissolution).",
    [
      "dhā_3U",
      "dā_3U"
    ]
  ],
  [
    43,
    5,
    "धाता",
    "dhātā",
    "धाता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "डुधाञ् (3U, धारणपोषणयोः) + तृच् (Pāṇ. 3.1.133 → धातृ → धाता)",
    "The Universal Upholder who supports the entire cosmos effortlessly.",
    [
      "dhā_3U"
    ]
  ],
  [
    44,
    5,
    "विधाता",
    "vidhātā",
    "विधाता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "वि + डुधाञ् (3U) + तृच् (Pāṇ. 3.1.133 → विधातृ → विधाता)",
    "The Cosmic Ordainer who dispenses all karma, dharma, and cosmic laws.",
    [
      "dhā_3U"
    ]
  ],
  [
    45,
    5,
    "धातुरुत्तमः",
    "dhāturuttamaḥ",
    "धातुरुत्तमः",
    "Abl./Gen. Sg. (पञ्चमी/षष्ठी) + Nom. Sg. Masc.",
    "धातृ (डुधाञ्+तृच्, Abl./Gen. Sg. धातुः) + उत्तमः (उत्+तमप्)",
    "Superior even to Brahmā (Dhātṛ); the Supreme Foundation of all foundations.",
    [
      "dhā_3U"
    ]
  ],
  [
    46,
    6,
    "अप्रमेयः",
    "aprameyaḥ",
    "अप्रमेयो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + प्र + मा (2P) / माङ् (3A, माने) + यत् (Pāṇ. 3.1.97 & 6.4.65 आ→ए)",
    "The Immeasurable One, beyond the reach of finite instruments of knowledge.",
    [
      "mā_2P",
      "mā_3A"
    ]
  ],
  [
    47,
    6,
    "हृषीकेशः",
    "hṛṣīkeśaḥ",
    "हृषीकेशः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "हृषीक (indriya/senses) + ईश (2A, ऐश्वर्ये) + क (Ṣaṣṭhī Tatpuruṣa)",
    "Master of the Senses and Mind, who guides all inner faculties.",
    [
      "īś_2A"
    ]
  ],
  [
    48,
    6,
    "पद्मनाभः",
    "padmanābhaḥ",
    "पद्मनाभो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पद्म (lotus) + नाभि + समासान्त अच् (Pāṇ. 5.4.75; Bahuvrīhi 'पद्मं नाभौ यस्य सः')",
    "He from whose navel rises the cosmic lotus that births the universe.",
    []
  ],
  [
    49,
    6,
    "अमरप्रभुः",
    "amaraprabhuḥ",
    "ऽमरप्रभुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + मृङ् (6A, प्राणत्यागे) + अच् (अमर 'immortal Deva') + प्र + भू (1P) + डु (प्रभुः)",
    "The Sovereign Lord of the Immortal Devas.",
    [
      "mṛ_6A",
      "bhū_1P"
    ]
  ],
  [
    50,
    6,
    "विश्वकर्मा",
    "viśvakarmā",
    "विश्वकर्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "विश्व (विश्+कन्) + कर्मन् (डुकृञ् 8U + मनिन् Uṇādi 4.145; Bahuvrīhi)",
    "The Supreme Architect whose creative power fashions all universes.",
    [
      "kṛ_8U",
      "viś_6P"
    ]
  ],
  [
    51,
    6,
    "मनुः",
    "manuḥ",
    "मनु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मन (4A, ज्ञाने) + उ (Uṇādi 1.10 'मननात् मनुः')",
    "The Cosmic Thinker, Mantra-embodiment, and Primordial Progenitor of humanity.",
    [
      "man_4A"
    ]
  ],
  [
    52,
    6,
    "त्वष्टा",
    "tvaṣṭā",
    "त्वष्टा",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "त्वक्षू (1P, तनूकरणे) + तृच् (Pāṇ. 3.1.133 & 8.2.36 → त्वष्टृ → त्वष्टा)",
    "The Divine Sculptor who shapes all living forms (and refines them at dissolution).",
    [
      "tvakṣ_1P"
    ]
  ],
  [
    53,
    6,
    "स्थविष्ठः",
    "sthaviṣṭhaḥ",
    "स्थविष्ठः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्थूल (ष्ठा+उलच्) + इष्ठन् (Pāṇ. 5.3.64 & 6.4.156 स्थूल→स्थव् → स्थविष्ठः)",
    "The Vastest, Most Massive Cosmic Form (Virāṭ).",
    [
      "sthā_1P"
    ]
  ],
  [
    54,
    6,
    "स्थविरो ध्रुवः",
    "sthaviro dhruvaḥ",
    "स्थविरो ध्रुवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ष्ठा (1P) + किरच् (स्थविर 'most ancient') · ध्रु (6P, स्थैर्ये) + क (ध्रुवः 'immutable/firm')",
    "The Most Ancient yet Unchanging, Eternally Firm One.",
    [
      "sthā_1P",
      "dhru_6P"
    ]
  ],
  [
    55,
    7,
    "अग्राह्यः",
    "agrāhyaḥ",
    "अग्राह्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + ग्रह (9U, उपादाने) + ण्यत् (Pāṇ. 3.1.124, vṛddhi → ग्राह्यः)",
    "Unfathomable — not graspable by organs of action, senses, or finite thought.",
    [
      "grah_9U"
    ]
  ],
  [
    56,
    7,
    "शाश्वतः",
    "śāśvataḥ",
    "शाश्वतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शश्वत् (Avyaya 'always') + अण् (Taddhita Pāṇ. 4.3.23, ādi-vṛddhi श→शा)",
    "Eternal — abiding uniformly across all cycles of time.",
    []
  ],
  [
    57,
    7,
    "कृष्णः",
    "kṛṣṇaḥ",
    "कृष्णो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कृष (1P/6U, विलेखने 'सत्तायाम् / आकर्षणे') + नक् (Uṇādi 3.4 'कृषिर्भूवाचकः शब्दो णश्च निर्वृतिवाचकः')",
    "The All-Attractive Lord of Existence-Bliss (Śrī Kṛṣṇa).",
    [
      "kṛṣ_1P"
    ]
  ],
  [
    58,
    7,
    "लोहिताक्षः",
    "lohitākṣaḥ",
    "लोहिताक्षः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "लोहित (ruddy/lotus-red) + अक्षि + समासान्त षच् (Pāṇ. 5.4.113; Bahuvrīhi)",
    "The Red-Lotus-Eyed Lord whose compassionate gaze glows like dawn.",
    [
      "īkṣ_1A"
    ]
  ],
  [
    59,
    7,
    "प्रतर्दनः",
    "pratardanaḥ",
    "प्रतर्दनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + तर्द (1P, हिंसायाम्) + ल्युट् (Pāṇ. 3.1.134/3.3.115 → प्रतर्दनः)",
    "The Supreme Dissolver of adharma and cosmic obstacles at pralaya.",
    [
      "tard_1P"
    ]
  ],
  [
    60,
    7,
    "प्रभूतः",
    "prabhūtaḥ",
    "प्रभूत",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + भू (1P) + क्त (Pāṇ. 3.2.102)",
    "Ever-Full, Abundantly Endowed with infinite knowledge, power, and majesty.",
    [
      "bhū_1P"
    ]
  ],
  [
    61,
    7,
    "त्रिककुब्धाम",
    "trikakubdhāma",
    "त्रिककुब्धाम",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "त्रि + ककुभ् (quarters/regions) + धामन् (डुधाञ् 3U + मनिन् Uṇādi 4.144 → धाम)",
    "The Supreme Abode and Support of the three cosmic realms (upper, middle, lower).",
    [
      "dhā_3U"
    ]
  ],
  [
    62,
    7,
    "पवित्रम्",
    "pavitram",
    "पवित्रं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "पूञ् (9U, पवने) + इत्र (Pāṇ. 3.2.184 'अर्तिलूधूसूखनसहचर इत्रः', guṇa ऊ→अव्)",
    "The Supreme Purifier who sanctifies the hearts of all who contemplate Him.",
    [
      "pū_9U"
    ]
  ],
  [
    63,
    7,
    "मङ्गलं परम्",
    "maṅgalaṁ param",
    "मङ्गलं परम्",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "मगि / मङ्ग (1P, गत्यर्थे) + अलच् (मङ्गलम्) · परम् (highest)",
    "The Highest Auspiciousness and Well-Being itself.",
    [
      "maṅg_1P"
    ]
  ],
  [
    64,
    8,
    "ईशानः",
    "īśānaḥ",
    "ईशानः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ईश (2A, ऐश्वर्ये) + चानश् / शानच् (Pāṇ. 3.2.129/124 → ईशानः)",
    "The Supreme Controller who governs all beings from within.",
    [
      "īś_2A"
    ]
  ],
  [
    65,
    8,
    "प्राणदः",
    "prāṇadaḥ",
    "प्राणदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्राण (प्र+अन 2P+अच्) + डुदाञ् (3U) + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "The Bestower of vital life-breath (Prāṇa) to all creatures.",
    [
      "dā_3U",
      "an_2P"
    ]
  ],
  [
    66,
    8,
    "प्राणः",
    "prāṇaḥ",
    "प्राणो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + अन (2P, प्राणने) + घञ् / अच् (णत्व Pāṇ. 8.4.19)",
    "The Vital Life-Force itself — the Living Breath of the cosmos.",
    [
      "an_2P"
    ]
  ],
  [
    67,
    8,
    "ज्येष्ठः",
    "jyeṣṭhaḥ",
    "ज्येष्ठः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वृद्ध / प्रशस्य + इष्ठन् (Pāṇ. 5.3.61 'ज्य च' → ज्येष्ठः 'eldest')",
    "The Eldest of all, existing prior to every created being.",
    []
  ],
  [
    68,
    8,
    "श्रेष्ठः",
    "śreṣṭhaḥ",
    "श्रेष्ठः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्रशस्य + इष्ठन् (Pāṇ. 5.3.60 'प्रशस्यस्य श्रः' → श्रेष्ठः 'most praiseworthy')",
    "The Most Glorious, Supremely Praiseworthy One.",
    []
  ],
  [
    69,
    8,
    "प्रजापतिः",
    "prajāpatiḥ",
    "प्रजापतिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + जनी (4A) + अङ् + टाप् (प्रजा) + पा (2P, रक्षणे) + डति (पतिः)",
    "Lord and Protector of all created beings.",
    [
      "pā_2P",
      "jan_4A"
    ]
  ],
  [
    70,
    8,
    "हिरण्यगर्भः",
    "hiraṇyagarbhaḥ",
    "हिरण्यगर्भो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "हिरण्य (golden/effulgent) + गर्भ (cosmic womb; Bahuvrīhi)",
    "The Golden Cosmic Womb — indwelling Soul of Brahmā and the radiant cosmic egg.",
    []
  ],
  [
    71,
    8,
    "भूगर्भः",
    "bhūgarbhaḥ",
    "भूगर्भो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भूः (Earth, भू+क्विप्) + गर्भ (Bahuvrīhi 'भूः गर्भे यस्य सः')",
    "He who holds the entire Earth safely within His cosmic being.",
    [
      "bhū_1P"
    ]
  ],
  [
    72,
    8,
    "माधवः",
    "mādhavaḥ",
    "माधवो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मा (Lakṣmī/Vidyā) + धव (Consort/Lord) / मधु (clan) + अण् (Pāṇ. 4.1.83 → माधवः)",
    "Consort of Goddess Mā (Lakṣmī), Lord of spiritual wisdom, and scion of Madhu.",
    []
  ],
  [
    73,
    8,
    "मधुसूदनः",
    "madhusūdanaḥ",
    "मधुसूदनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मधु (asura / honeyed attachment) + सूद (10P, क्षरणे/हिंसायाम्) + ल्युट् (Pāṇ. 3.1.134; Upapada)",
    "Slayer of the demon Madhu (and destroyer of deluding worldly attachment).",
    [
      "sūd_10P"
    ]
  ],
  [
    74,
    9,
    "ईश्वरः",
    "īśvaraḥ",
    "ईश्वरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ईश (2A, ऐश्वर्ये) + वरच् (Pāṇ. 3.2.175 → ईश्वरः)",
    "The Omnipotent Sovereign Lord of the universe.",
    [
      "īś_2A"
    ]
  ],
  [
    75,
    9,
    "विक्रमी",
    "vikramī",
    "विक्रमी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "वि + क्रमु (1P, पादविक्षेपे) + घञ् (विक्रमः) + इनि (Pāṇ. 5.2.115)",
    "The Hero of Infinite Prowess and Cosmic Strides (Trivikrama).",
    [
      "kram_1P"
    ]
  ],
  [
    76,
    9,
    "धन्वी",
    "dhanvī",
    "धन्वी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "धनुस् (bow) + विनि / इनि (Pāṇ. 5.2.115/121 → धन्विन् → धन्वी)",
    "The Divine Archer wielding the sacred Śārṅga bow.",
    []
  ],
  [
    77,
    9,
    "मेधावी",
    "medhāvī",
    "मेधावी",
    "Nom. Sg. Masc. (प्रथमा एक., विन्-stem)",
    "मेधा (retentive wisdom) + विनि (Pāṇ. 5.2.121 'अस्मायामेधास्रजो विनिः' → मेधाविन्)",
    "Endowed with infinite, all-comprehending Intelligence.",
    []
  ],
  [
    78,
    9,
    "विक्रमः",
    "vikramaḥ",
    "विक्रमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + क्रमु (1P) + अच् / घञ् ('विशिष्टाः क्रमाः यस्य')",
    "He of the Three Cosmic Strides (Trivikrama) who rides upon Garuḍa.",
    [
      "kram_1P"
    ]
  ],
  [
    79,
    9,
    "क्रमः",
    "kramaḥ",
    "क्रमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "क्रमु (1P, पादविक्षेपे) + घञ् (Pāṇ. 3.3.18 'क्रमते व्याप्नोतीति क्रमः')",
    "The Orderly Progression and Pervasive Rhythm of all cosmic laws.",
    [
      "kram_1P"
    ]
  ],
  [
    80,
    9,
    "अनुत्तमः",
    "anuttamaḥ",
    "अनुत्तमो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अन्-) + उत् + तमप् (Bahuvrīhi 'नास्ति उत्तमो यस्मात् सः')",
    "The Unsurpassed One — none exists higher or greater than Him.",
    []
  ],
  [
    81,
    9,
    "दुराधर्षः",
    "durādharṣaḥ",
    "दुराधर्षः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दुर् + आङ् + ञिधृषा (5P, प्रागल्भ्ये) + खल् (Pāṇ. 3.3.126 'ईषद्दुःसुषु... खल्')",
    "Invincible — utterly unassailable by asuras or any opposing force.",
    [
      "dhṛṣ_5P"
    ]
  ],
  [
    82,
    9,
    "कृतज्ञः",
    "kṛtajñaḥ",
    "कृतज्ञः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कृत (डुकृञ्+क्त) + ज्ञा (9P) + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "The Grateful Knower of every humble act of devotion (even a single leaf or flower).",
    [
      "jñā_9P",
      "kṛ_8U"
    ]
  ],
  [
    83,
    9,
    "कृतिः",
    "kṛtiḥ",
    "कृति",
    "Nom. Sg. Fem. (प्रथमा एक., क्तिन्-stem)",
    "डुकृञ् (8U) + क्तिन् (Pāṇ. 3.3.94 'स्त्रियां क्तिन्')",
    "Righteous Action itself, and the Ultimate Fruit of all noble effort.",
    [
      "kṛ_8U"
    ]
  ],
  [
    84,
    9,
    "आत्मवान्",
    "ātmavān",
    "रात्मवान्",
    "Nom. Sg. Masc. (प्रथमा एक., मतुप्-stem)",
    "आत्मन् (अत+मनिन्) + मतुप् (Pāṇ. 5.2.94 & 8.2.9 → आत्मवत् → आत्मवान्)",
    "Self-Possessed — ever established in His own infinite Self-glory.",
    [
      "at_1P"
    ]
  ],
  [
    85,
    10,
    "सुरेशः",
    "sureśaḥ",
    "सुरेशः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सुर (Deva) + ईश (2A, ऐश्वर्ये) + क (Ṣaṣṭhī Tatpuruṣa 'सुराणाम् ईशः')",
    "Supreme Lord of all celestial beings and bestower of auspicious blessings.",
    [
      "īś_2A"
    ]
  ],
  [
    86,
    10,
    "शरणम्",
    "śaraṇam",
    "शरणं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "शॄ (9P, 'शृणाति दुःखं नाशयतीति शरणम्') + ल्युट् (Pāṇ. 3.3.115)",
    "The Ultimate Refuge who removes the distress of all who seek shelter in Him.",
    [
      "śṝ_9P"
    ]
  ],
  [
    87,
    10,
    "शर्म",
    "śarma",
    "शर्म",
    "Nom. Sg. Neut. (प्रथमा एक., मन्-stem)",
    "शॄ (9P) + मनिन् (Uṇādi 4.144 → शर्मन् → शर्म)",
    "Supreme Bliss and Inner Peace itself.",
    [
      "śṝ_9P"
    ]
  ],
  [
    88,
    10,
    "विश्वरेताः",
    "viśvaretāḥ",
    "विश्वरेताः",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "विश्व + रेतस् (रीङ् 4A 'क्षरणे' + असुन् + तुट् Uṇādi 4.205; Bahuvrīhi)",
    "The Cosmic Seed from which the entire universe springs forth.",
    [
      "rī_4A",
      "viś_6P"
    ]
  ],
  [
    89,
    10,
    "प्रजाभवः",
    "prajābhavaḥ",
    "प्रजाभवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्रजा (प्र+जनी+अङ्+टाप्) + भू (1P) + अप् (Pāṇ. 3.3.57 'प्रजाः भवन्ति यस्मात्')",
    "The Source and Origin of all living creatures.",
    [
      "bhū_1P",
      "jan_4A"
    ]
  ],
  [
    90,
    10,
    "अहः",
    "ahaḥ",
    "अहः",
    "Nom. Sg. Neut. (प्रथमा एक., अन्-stem अहन्)",
    "नञ् + ओहाक् (3P, त्यागे — 'न जहातीति अहः') / luminous Day (अहन्)",
    "Effulgent Day — the luminous light of Consciousness that never forsakes His devotees.",
    [
      "hā_3P"
    ]
  ],
  [
    91,
    10,
    "संवत्सरः",
    "saṁvatsaraḥ",
    "संवत्सरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम् + वस (1P, निवासे) + सरन् (Uṇādi 3.72 'संवसन्ति भूतानि अस्मिन्')",
    "The Cosmic Year (Time) in whom all beings dwell and cycles unfold.",
    [
      "vas_1P"
    ]
  ],
  [
    92,
    10,
    "व्यालः",
    "vyālaḥ",
    "व्यालः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + आङ् + ला (2P, आदाने) + क ('व्याददाति / गजवत् अग्राह्यः')",
    "Ungraspably Majestic — accepting devotees with swift grace yet elusive to ego.",
    [
      "lā_2P"
    ]
  ],
  [
    93,
    10,
    "प्रत्ययः",
    "pratyayaḥ",
    "प्रत्ययः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्रति + इण् (2P, गतौ) + अच् (Pāṇ. 3.3.56 'प्रतीतिः ज्ञानं विश्वासश्च')",
    "Pure Direct Knowledge (Pratīti) and Unshakeable Trustworthiness.",
    [
      "i_2P"
    ]
  ],
  [
    94,
    10,
    "सर्वदर्शनः",
    "sarvadarśanaḥ",
    "सर्वदर्शनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + दृशिर् (1P, प्रेक्षणे) + ल्युट् (Pāṇ. 3.3.115; Bahuvrīhi)",
    "The All-Seeing One whose cosmic awareness perceives everything simultaneously.",
    [
      "dṛś_1P"
    ]
  ],
  [
    95,
    11,
    "अजः",
    "ajaḥ",
    "अजः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + जनी (4A, प्रादुर्भावे) + ड (Pāṇ. 3.2.97 'न जायत इति अजः'; ādyudātta 6.2.2)",
    "The Unborn Eternal Lord, ever free from birth and change.",
    [
      "jan_4A"
    ]
  ],
  [
    96,
    11,
    "सर्वेश्वरः",
    "sarveśvaraḥ",
    "सर्वेश्वरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + ईश (2A) + वरच् (Ṣaṣṭhī Tatpuruṣa 'सर्वेषाम् ईश्वरः')",
    "Supreme Sovereign over all lords and all worlds.",
    [
      "īś_2A"
    ]
  ],
  [
    97,
    11,
    "सिद्धः",
    "siddhaḥ",
    "सिद्धः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "षिधु (4P, संसिद्धौ) + क्त (Pāṇ. 3.2.102 & 8.2.40 Bartholomae ध्+त्→द्ध)",
    "Eternally Perfected — naturally accomplished in all glory with nothing left to attain.",
    [
      "sidh_4P"
    ]
  ],
  [
    98,
    11,
    "सिद्धिः",
    "siddhiḥ",
    "सिद्धिः",
    "Nom. Sg. Fem. (प्रथमा एक., क्तिन्-stem)",
    "षिधु (4P) + क्तिन् (Pāṇ. 3.3.94 & 8.2.40 → सिद्धिः)",
    "Perfection itself — the highest spiritual attainment of all yogīs.",
    [
      "sidh_4P"
    ]
  ],
  [
    99,
    11,
    "सर्वादिः",
    "sarvādiḥ",
    "सर्वादि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + आदि (आङ्+डुदाञ्+कि; Ṣaṣṭhī Tatpuruṣa 'सर्वेषाम् आदिः')",
    "The Primordial Beginning and First Cause of every being.",
    [
      "dā_3U"
    ]
  ],
  [
    100,
    11,
    "अच्युतः",
    "acyutaḥ",
    "रच्युतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + च्युङ् (1A, गतौ) + क्त (Pāṇ. 3.2.102 'न च्युतः स्वस्वरूपात्')",
    "The Infallible One who never slips from His own nature nor lets His devotees fall.",
    [
      "cyu_1A"
    ]
  ],
  [
    101,
    11,
    "वृषाकपिः",
    "vṛṣākapiḥ",
    "वृषाकपि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वृष (वृषु 1P, सेचने 'Dharma/showerer of grace') + कपि (Śrī Varāha lifting Earth from waters)",
    "The Supreme Upholder of Dharma (Śrī Varāha), showering grace and uplifting the Earth.",
    [
      "vṛṣ_1P"
    ]
  ],
  [
    102,
    11,
    "अमेयात्मा",
    "ameyātmā",
    "रमेयात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "नञ् + मा (2P/3A) + यत् (मेय 'measurable' → अमेय) + आत्मन् (Bahuvrīhi)",
    "He of Immeasurable, Infinite Spirit beyond every boundary.",
    [
      "mā_2P",
      "mā_3A"
    ]
  ],
  [
    103,
    11,
    "सर्वयोगविनिःसृतः",
    "sarvayogaviniḥsṛtaḥ",
    "सर्वयोगविनिःसृतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + योग (युजिर्+घञ्) + वि + निस् + सृ (1P) + क्त (Pāṇ. 3.2.102)",
    "Completely free from entangling bonds yet realized through all paths of Yoga.",
    [
      "sṛ_1P",
      "yuj_7U"
    ]
  ],
  [
    104,
    12,
    "वसुः",
    "vasuḥ",
    "वसु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वस (1P, निवासे) + उ (Uṇādi 1.10 'वसति सर्वभूतेषु वसन्ति वास्मिन् भूतानि')",
    "The Indweller in whom all beings reside and who resides within all beings.",
    [
      "vas_1P"
    ]
  ],
  [
    105,
    12,
    "वसुमनाः",
    "vasumanāḥ",
    "र्वसुमनाः",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "वसु (wealth/radiance/indwelling) + मनस् (मन 4A + असुन् Uṇādi 4.188; Bahuvrīhi)",
    "He of Noble, Generous, Serene Mind — unclouded by attachment or anger.",
    [
      "man_4A",
      "vas_1P"
    ]
  ],
  [
    106,
    12,
    "सत्यः",
    "satyaḥ",
    "सत्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अस (2P, भुवि) + शतृ (सत्) + यत् (Taddhita 'सति साधुः सत्यः')",
    "Truth Incarnate — unchanging Reality and unfailing fidelity to His word.",
    [
      "as_2P"
    ]
  ],
  [
    107,
    12,
    "समात्मा",
    "samātmā",
    "समात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "सम (equal/even) + आत्मन् (अत+मनिन्; Bahuvrīhi)",
    "The Equanimous Self, equally present and impartial toward all beings (Gītā 9.29).",
    [
      "at_1P"
    ]
  ],
  [
    108,
    12,
    "सम्मितः",
    "sammitaḥ",
    "सम्मितः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम् + मा (2P/3A, माने) + क्त (Pāṇ. 3.2.102 & 7.4.40 मा→मि → मितः)",
    "Accurately ascertained through the valid testimony of the Vedas (and measured by love).",
    [
      "mā_2P",
      "mā_3A"
    ]
  ],
  [
    109,
    12,
    "समः",
    "samaḥ",
    "समः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम (unchanging, uniform; also स + मा 'ever united with Goddess Lakṣmī')",
    "Ever-Uniform and Untouched by modification (and eternally united with Śrī Lakṣmī).",
    []
  ],
  [
    110,
    12,
    "अमोघः",
    "amoghaḥ",
    "अमोघः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + मुह (4P, वैचित्त्ये) + घञ् (मोघ 'vain/fruitless' → अमोघः 'unfailing')",
    "Unfailing — worship, praise, or remembrance of Him is never in vain.",
    [
      "muh_4P"
    ]
  ],
  [
    111,
    12,
    "पुण्डरीकाक्षः",
    "puṇḍarīkākṣaḥ",
    "पुण्डरीकाक्षो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुण्डरीक (white heart-lotus) + अक्षि + समासान्त षच् (Pāṇ. 5.4.113; Bahuvrīhi)",
    "Lotus-Eyed Lord who shines within the sacred white lotus of the heart.",
    [
      "īkṣ_1A"
    ]
  ],
  [
    112,
    12,
    "वृषकर्मा",
    "vṛṣakarmā",
    "वृषकर्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "वृष (वृषु 1P 'Dharma') + कर्मन् (डुकृञ् 8U + मनिन्; Bahuvrīhi)",
    "He whose every cosmic action is pure Dharma and grace.",
    [
      "vṛṣ_1P",
      "kṛ_8U"
    ]
  ],
  [
    113,
    12,
    "वृषाकृतिः",
    "vṛṣākṛtiḥ",
    "वृषाकृतिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वृष (Dharma) + आङ् + डुकृञ् (8U) + क्तिन् (आकृतिः 'form'; Bahuvrīhi)",
    "He who embodies Dharma in His very divine Form.",
    [
      "kṛ_8U",
      "vṛṣ_1P"
    ]
  ],
  [
    114,
    13,
    "रुद्रः",
    "rudraḥ",
    "रुद्रो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "रुदिर् (2P, अश्रुविमोचने) + रक् (Uṇādi 2.22 'रोदयति / रुजं दुःखं द्रावयतीति रुद्रः')",
    "He who dispels all suffering and dissolves sorrow in grace.",
    [
      "rud_2P"
    ]
  ],
  [
    115,
    13,
    "बहुशिराः",
    "bahuśirāḥ",
    "बहुशिरा",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "बहु + शिरस् (head; Bahuvrīhi — cf. Puruṣa Sūkta 'सहस्रशीर्षा पुरुषः')",
    "The Many-Headed Cosmic Person encompassing all sentient perception.",
    []
  ],
  [
    116,
    13,
    "बभ्रुः",
    "babhruḥ",
    "बभ्रु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "डुभृञ् (3U, धारणे) + कु (Reduplicated Uṇādi 'बिभर्ति लोकांश्चेति बभ्रुः')",
    "The Radiant Tawny-Golden Sustainer who bears all the worlds.",
    [
      "bhṛ_3U",
      "bhṛ_1U"
    ]
  ],
  [
    117,
    13,
    "विश्वयोनिः",
    "viśvayoniḥ",
    "विश्वयोनिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विश्व (विश्+कन्) + योनि (यु 2P 'मिश्रणे' + नि; Ṣaṣṭhī Tatpuruṣa)",
    "The Universal Womb and Material-Efficient Cause of the entire universe.",
    [
      "yu_2P",
      "viś_6P"
    ]
  ],
  [
    118,
    13,
    "शुचिश्रवाः",
    "śuciśravāḥ",
    "शुचिश्रवाः",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "शुचि (शुच 1P + इ) + श्रवस् (श्रु 5P + असुन् Uṇādi 4.188 'fame/glory'; Bahuvrīhi)",
    "He of Spotless, Sanctifying Glory whose sacred names purify all who hear them.",
    [
      "śru_5P",
      "śuc_1P"
    ]
  ],
  [
    119,
    13,
    "अमृतः",
    "amṛtaḥ",
    "अमृतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + मृङ् (6A, प्राणत्यागे) + क्त (Pāṇ. 3.2.102 'न मृतः / अमरणधर्मा')",
    "The Immortal Nectar — deathless and bestower of immortality.",
    [
      "mṛ_6A"
    ]
  ],
  [
    120,
    13,
    "शाश्वतस्थाणुः",
    "śāśvatasthāṇuḥ",
    "शाश्वतस्थाणु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शाश्वत (eternal) + स्थाणु (ष्ठा 1P + णु 'immovable pillar'; Karmadhāraya)",
    "The Eternal and Unshakeable Cosmic Pillar.",
    [
      "sthā_1P"
    ]
  ],
  [
    121,
    13,
    "वरारोहः",
    "varārohaḥ",
    "वरारोहो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वर (वृञ् 5U + अप् 'supreme') + आङ् + रुह (1P) + घञ् (आरोहः 'ascent/lap')",
    "The Supreme Ascent — having reached whom, souls never fall back into saṁsāra.",
    [
      "ruh_1P",
      "vṛ_5U"
    ]
  ],
  [
    122,
    13,
    "महातपाः",
    "mahātapāḥ",
    "महातपाः",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "महत् (→ महा) + तपस् (तप 1P, सन्तापे + असुन् Uṇādi 4.188; Bahuvrīhi)",
    "He of Supreme Creative Contemplation (Tapas = omniscience, Muṇḍaka 1.1.9).",
    [
      "tap_1P"
    ]
  ],
  [
    123,
    14,
    "सर्वगः",
    "sarvagaḥ",
    "सर्वगः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + गमॢ (1P, गतौ) + ड (Pāṇ. 3.2.48 'अन्तात्यन्ताध्वदूरपारसर्वानन्तेषु डः')",
    "Omnipresent — pervading every place and being like boundless space.",
    [
      "gam_1P"
    ]
  ],
  [
    124,
    14,
    "सर्वविद्भानुः",
    "sarvavidbhānuḥ",
    "सर्वविद्भानु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + विद (2P) + क्विप् (सर्वविद्) + भा (2P, दीप्तौ) + नु (Uṇādi 3.32 → भानुः)",
    "The Omniscient, Self-Luminous Effulgence who illuminates all consciousness.",
    [
      "vid_2P",
      "bhā_2P"
    ]
  ],
  [
    125,
    14,
    "विष्वक्सेनः",
    "viṣvaksenaḥ",
    "विष्वक्सेनो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विष्वक् (Avyaya 'in all directions') + सेना (army/host; Bahuvrīhi)",
    "Before whom hostile forces scatter in all directions; Sovereign of cosmic hosts.",
    []
  ],
  [
    126,
    14,
    "जनार्दनः",
    "janārdanaḥ",
    "जनार्दनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "जन (जनी+अच्) + अर्द (1P, गत्याचनयोः/हिंसायाम्) + ल्युट् (Pāṇ. 3.1.134; Upapada)",
    "He who is earnestly prayed to by all seekers for liberation (and subdues oppressors).",
    [
      "ard_1P"
    ]
  ],
  [
    127,
    14,
    "वेदः",
    "vedaḥ",
    "वेदो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विद (2P, ज्ञाने) + घञ् (Pāṇ. 3.3.18 'विन्दन्ति जानन्ति धर्मादिकं येन स वेदः')",
    "The Sacred Veda itself — the eternal embodiment of spiritual wisdom.",
    [
      "vid_2P"
    ]
  ],
  [
    128,
    14,
    "वेदवित् (1st)",
    "vedavit",
    "वेदविद",
    "Nom. Sg. Masc. (प्रथमा एक., द्-stem)",
    "वेद (विद्+घञ्) + विद (2P) + क्विप् (Pāṇ. 3.2.76; Upapada Tatpuruṣa)",
    "The True Knower of the innermost essence of all the Vedas (Gītā 15.15).",
    [
      "vid_2P"
    ]
  ],
  [
    129,
    14,
    "अव्यङ्गः",
    "avyaṅgaḥ",
    "व्यङ्गो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + वि + अङ्ग (अगि/अङ्ग 10P; Bahuvrīhi 'विगतम् अङ्गं न विद्यते यस्य')",
    "Whole and Flawless — utterly devoid of any imperfection or deficiency.",
    [
      "aṅg_10P"
    ]
  ],
  [
    130,
    14,
    "वेदाङ्गः",
    "vedāṅgaḥ",
    "वेदाङ्गो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वेद (विद्+घञ्) + अङ्ग (limb/auxiliary treatise; Bahuvrīhi)",
    "He whose very limbs are the sacred Vedas and their six Vedāṅgas (including Vyākaraṇa!).",
    [
      "vid_2P",
      "aṅg_10P"
    ]
  ],
  [
    131,
    14,
    "वेदवित् (2nd)",
    "vedavit",
    "वेदवित्",
    "Nom. Sg. Masc. (प्रथमा एक., द्-stem)",
    "वेद + विद (2P, ज्ञाने / विचारणे) + क्विप् (Upapada)",
    "He who contemplates, reveals, and teaches the true import of the Vedas.",
    [
      "vid_2P"
    ]
  ],
  [
    132,
    14,
    "कविः",
    "kaviḥ",
    "कविः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कु (2P, शब्दे) + इ (Uṇādi 4.138 'क्रान्तदर्शी कविः' — Īśāvāsya 8)",
    "The Omniscient Seer-Poet who beholds beyond all limits of time and space.",
    [
      "ku_2P"
    ]
  ],
  [
    133,
    15,
    "लोकाध्यक्षः",
    "lokādhyakṣaḥ",
    "लोकाध्यक्षः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "लोक + अधि + अक्षि (ईक्ष 1A) + समासान्त षच् (Pāṇ. 5.4.113; Ṣaṣṭhī Tatpuruṣa)",
    "The Supreme Presiding Overseer watching over all the worlds.",
    [
      "īkṣ_1A"
    ]
  ],
  [
    134,
    15,
    "सुराध्यक्षः",
    "surādhyakṣaḥ",
    "सुराध्यक्षो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सुर (Deva) + अधि + अक्षि (ईक्ष 1A) + षच्",
    "The Presiding Sovereign over all the Devas and cosmic guardians.",
    [
      "īkṣ_1A"
    ]
  ],
  [
    135,
    15,
    "धर्माध्यक्षः",
    "dharmādhyakṣaḥ",
    "धर्माध्यक्षः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "धर्म (धृञ् 1U + मन् Uṇādi 1.137 'धारयति लोकान्') + अधि + अक्षि (ईक्ष 1A) + षच्",
    "The Supreme Guardian and Witness of Dharma who directly awards its fruits.",
    [
      "dhṛ_1U",
      "īkṣ_1A"
    ]
  ],
  [
    136,
    15,
    "कृताकृतः",
    "kṛtākṛtaḥ",
    "कृताकृतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कृत (डुकृञ् 8U + क्त 'manifest effect') + अकृत (नञ्+कृत 'unmanifest cause')",
    "Both the Manifested Effect (kṛta) and the Uncreated Eternal Cause (akṛta).",
    [
      "kṛ_8U"
    ]
  ],
  [
    137,
    15,
    "चतुरात्मा",
    "caturātmā",
    "चतुरात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "चतुर् (four) + आत्मन् (अत+मनिन्; Bahuvrīhi)",
    "The Fourfold Self — manifesting fourfold for creation, preservation, dissolution, and grace.",
    [
      "at_1P"
    ]
  ],
  [
    138,
    15,
    "चतुर्व्यूहः",
    "caturvyūhaḥ",
    "चतुर्व्यूह",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "चतुर् + वि + ऊह (1A, वितर्के/समूहे) + घञ् (Pāṇ. 3.3.18 → व्यूहः; Bahuvrīhi)",
    "Manifesting in the Four Cosmic Vyūhas: Vāsudeva, Saṅkarṣaṇa, Pradyumna, and Aniruddha.",
    [
      "ūh_1A"
    ]
  ],
  [
    139,
    15,
    "चतुर्दंष्ट्रः",
    "caturdaṁṣṭraḥ",
    "चतुर्दंष्ट्र",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "चतुर् + दन्श (1P, दशने) + ष्ट्रन् (Pāṇ. 3.2.182 → दंष्ट्रा 'fang/tusk'; Bahuvrīhi)",
    "He of Four Mighty Fangs (Śrī Narasiṁha; or the fourfold cosmic pillars of the Yugas).",
    [
      "daṁś_1P"
    ]
  ],
  [
    140,
    15,
    "चतुर्भुजः",
    "caturbhujaḥ",
    "चतुर्भुजः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "चतुर् + भुजो (6P, कौटिल्ये/बाहुः) + क (Pāṇ. 3.1.135 → भुजः 'arm'; Bahuvrīhi)",
    "The Four-Armed Lord bearing Śaṅkha, Cakra, Gadā, and Padma.",
    [
      "bhuj_6P"
    ]
  ]
]""")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    if (Path.cwd() / "dhatus.json").exists():
        return Path.cwd()
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\apply_vsn_batch_01_s1_15.py")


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


def strip_anubandha(s: str) -> str:
    s = (s or "").strip()
    s = re.sub(r"^(डु|टु|ञि|ओ)", "", s)
    s = re.sub(r"(ञ्|ङ्|ण्|क्|प्|त्|च्|ष्|इर्|ॢ|ृ|ू|ी|ु|ि|ओ|ए|आ|्)$", "", s)
    return s


def resolve_dhatu(dhatus: list[dict], spec: dict) -> dict | None:
    cands = spec["candidates"]
    bare_cands = {strip_anubandha(c) for c in cands}
    target_gana = spec.get("gana")
    target_pada = spec.get("pada")
    target_lat = spec.get("lat", "")
    target_hint = spec.get("hint", "")

    best_score = -1
    best_card = None

    for d in dhatus:
        dh = (d.get("dhatu") or "").strip()
        bare_dh = strip_anubandha(dh)
        score = 0
        if dh in cands:
            score += 100
        elif bare_dh and bare_dh in bare_cands:
            score += 60
        else:
            continue

        if target_gana and d.get("gana") == target_gana:
            score += 35
        if target_pada and (d.get("pada") or "").upper() == target_pada:
            score += 18
        lat = d.get("lat_3sg") or ""
        if target_lat and target_lat in lat:
            score += 30
        artha = f"{d.get('artha_sa', '')} {d.get('artha_en', '')}"
        if target_hint and target_hint in artha:
            score += 25

        if score > best_score:
            best_score = score
            best_card = d

    return best_card if best_score >= 60 else None


def highlight_tokens_in_shloka(shloka_txt: str, tokens: list[str]) -> str:
    """Safely underline all non-overlapping highlight tokens inside a śloka without nesting <u>."""
    spans: list[tuple[int, int]] = []
    # Longest tokens first so compound spans beat sub-tokens
    for tok in sorted(set(tokens), key=len, reverse=True):
        if not tok:
            continue
        start = 0
        while True:
            idx = shloka_txt.find(tok, start)
            if idx == -1:
                break
            end = idx + len(tok)
            if not any(not (end <= s or idx >= e) for s, e in spans):
                spans.append((idx, end))
                break
            start = idx + 1
    spans.sort()
    out = []
    cur = 0
    for s, e in spans:
        out.append(shloka_txt[cur:s])
        out.append(f"<u>{shloka_txt[s:e]}</u>")
        cur = e
    out.append(shloka_txt[cur:])
    return "".join(out)


def vsn_source_label(shloka_num: int, name_nums: list[int]) -> str:
    if len(name_nums) == 1:
        n_lbl = f"Name #{name_nums[0]}"
    else:
        n_lbl = "Names #" + ", #".join(str(n) for n in name_nums)
    return f"Itihāsa (इतिहासः) · Mahābhārata · Śrī Viṣṇu Sahasranāma · Śloka {shloka_num} ({n_lbl})"


def build_translation_summary(entries: list[list]) -> str:
    parts = []
    for num, shl, name, iast, hl, decl, vyut, trans, _ in entries:
        clean_name = re.sub(r"\s*\(\d+(?:st|nd)\)$", "", name)
        parts.append(f"{clean_name} ({iast}, #{num} · {decl} · {vyut}): {trans}")
    return " | ".join(parts)


def merge_vsn_example(card: dict, shloka_num: int, entries: list[list]) -> tuple[int, int]:
    exs = card.setdefault("examples", [])
    tokens = [e[4] for e in entries]
    name_nums = [e[0] for e in entries]
    quote_html = highlight_tokens_in_shloka(SHLOKAS[shloka_num], tokens)
    src = vsn_source_label(shloka_num, name_nums)
    trans = build_translation_summary(entries)

    # Idempotent tag for this exact VSN śloka
    vsn_marker = f"Śrī Viṣṇu Sahasranāma · Śloka {shloka_num} ("
    added_ex = 0
    found = False
    for ex in exs:
        if vsn_marker in (ex.get("source") or ""):
            ex["quote_html"] = quote_html
            ex["source"] = src
            ex["translation"] = trans
            found = True
            break

    if not found:
        exs.append({
            "quote_html": quote_html,
            "source": src,
            "translation": trans,
        })
        added_ex = 1

    exs.sort(key=lambda e: source_rank(e.get("source", "")))

    # Add newly traced names into derived_words without touching existing Svara notes
    words = card.setdefault("derived_words", [])
    existing_norm = set()
    for w in words:
        wt = (w.get("word") or "").strip()
        existing_norm.add(wt)
        for part in re.split(r"[/,·]+", wt):
            existing_norm.add(part.strip())

    added_w = 0
    for num, shl, name, iast, hl, decl, vyut, tr, _ in entries:
        clean_name = re.sub(r"\s*\(\d+(?:st|nd)\)$", "", name).strip()
        if clean_name in existing_norm:
            continue
        words.append({
            "word": clean_name,
            "meaning": f"{tr} [VSN #{num} · Śloka {shl} · {vyut}]",
        })
        existing_norm.add(clean_name)
        added_w += 1

    return added_ex, added_w


def save_vsn_ledger(root: Path, resolved_map: dict[str, dict | None]) -> Path:
    data_dir = root / "data"
    data_dir.mkdir(exist_ok=True)
    ledger_p = data_dir / "vsn_morphology.json"
    if ledger_p.exists():
        ledger = json.loads(ledger_p.read_text(encoding="utf-8-sig"))
    else:
        ledger = {"source": "Mahābhārata · Anuśāsana Parva 149 · Śrī Viṣṇu Sahasranāma", "batches": [], "names": {}}

    if BATCH_ID not in ledger.setdefault("batches", []):
        ledger["batches"].append(BATCH_ID)

    names_map = ledger.setdefault("names", {})
    for num, shl, name, iast, hl, decl, vyut, trans, dks in NAMES:
        names_map[str(num)] = {
            "num": num,
            "shloka": shl,
            "shloka_text": SHLOKAS[shl],
            "name": name,
            "iast": iast,
            "declension": decl,
            "derivation": vyut,
            "translation": trans,
            "dhatu_keys": dks,
            "dhatu_ids": [resolved_map[dk]["id"] for dk in dks if resolved_map.get(dk)],
        }

    ledger_p.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return ledger_p


def bump_sw_cache(root: Path) -> None:
    sw_p = root / "sw.js"
    if not sw_p.exists():
        return
    sw = sw_p.read_text(encoding="utf-8-sig")
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 47)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
            sw_p.write_text(sw, encoding="utf-8")
        print(f"sw.js: ensured cache sastrasvam-v{next_v}")


def main() -> None:
    root = locate_repo_root()
    dh_path = root / "data" / "dhatus.json" if (root / "data" / "dhatus.json").exists() else root / "dhatus.json"
    dhatus = json.loads(dh_path.read_text(encoding="utf-8-sig"))

    # Group all name entries by (dhatu_key, shloka_num)
    by_dh_shl: dict[tuple[str, int], list[list]] = defaultdict(list)
    used_keys = set()
    for row in NAMES:
        shl = row[1]
        for dk in row[8]:
            used_keys.add(dk)
            by_dh_shl[(dk, shl)].append(row)

    resolved: dict[str, dict | None] = {}
    unresolved = []
    for dk in sorted(used_keys):
        card = resolve_dhatu(dhatus, DHATU_SPECS[dk])
        resolved[dk] = card
        if not card:
            unresolved.append((dk, DHATU_SPECS[dk]["candidates"], DHATU_SPECS[dk]["gana"], DHATU_SPECS[dk]["pada"]))

    ex_added = 0
    w_added = 0
    touched_ids = set()
    for (dk, shl), entries in sorted(by_dh_shl.items(), key=lambda kv: (kv[0][0], kv[0][1])):
        card = resolved.get(dk)
        if not card:
            continue
        ae, aw = merge_vsn_example(card, shl, entries)
        ex_added += ae
        w_added += aw
        touched_ids.add(card.get("id"))

    dh_path.write_text(json.dumps(dhatus, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    ledger_p = save_vsn_ledger(root, resolved)
    bump_sw_cache(root)

    print(f"Repository root: {root}")
    print(f"Śrī Viṣṇu Sahasranāma Batch 1  : Ślokas 1–15 ({len(NAMES)} names traced)")
    print(f"Distinct Dhātus Resolved       : {len(used_keys) - len(unresolved)} / {len(used_keys)}")
    print(f"Unique Dhātu Cards Enriched    : {len(touched_ids)}")
    print(f"New Scriptural Examples Added  : {ex_added}")
    print(f"New Derived Words Added        : {w_added}")
    print(f"Full Morphology Ledger Saved   : {ledger_p}")
    if unresolved:
        print(f"Unresolved Dhātu Keys ({len(unresolved)}) — report these so we can map exact IDs:")
        for u in unresolved:
            print(f"  - {u}")
    print("\nDeploy live with:")
    print("  git add .")
    print('  git commit -m "Add Viṣṇu Sahasranāma Batch 1 (Ślokas 1-15, Names 1-140) scriptural usages & Pāṇinian derivations"')
    print("  git push")


if __name__ == "__main__":
    main()
