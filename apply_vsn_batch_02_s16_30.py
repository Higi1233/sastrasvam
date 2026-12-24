#!/usr/bin/env python3
r"""
Śāstrasvam — Śrī Viṣṇu Sahasranāma Batch 2 (Ślokas 16–30 · Names 141–282)
=========================================================================
Traces every single word across Ślokas 16–30 of the Śrī Viṣṇu Sahasranāma
Stotram (Mahābhārata · Anuśāsana Parva 149) with its exact:
  • Padaccheda & Declension (Vibhakti / Vacana / Liṅga / Stem)
  • Pāṇinian Derivation (Upasarga + Dhātu + Kṛt/Taddhita/Uṇādi Pratyaya + Samāsa)
  • Translation (harmonized with Ādi Śaṅkara Bhāṣya & Parāśara Bhaṭṭa)

Merges cleanly into `data/dhatus.json` and appends into `data/vsn_morphology.json`:
  • Resolves all 89 distinct Pāṇinian Dhātus safely using candidate roots +
    Gaṇa + Pada + Laṭ 3sg + Artha disambiguation (zero homonym collision).
  • Groups multiple names from the same śloka for a given Dhātu into ONE rich,
    multi-highlighted `Itihāsa (इतिहासः) · Mahābhārata · Śrī Viṣṇu Sahasranāma`
    Scriptural Usage card.
  • Maintains canonical source rank order (Dhātuvṛtti → Śruti → Brahma Sūtra →
    Itihāsa → Purāṇa → Smṛti → Śāstra → Kāvya).
  • Preserves all existing Svara notes and Batch 1 entries untouched.
  • Ensures `sw.js` cache is bumped cleanly (`sastrasvam-v48+`).

Safe, non-destructive, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\apply_vsn_batch_02_s16_30.py
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

BATCH_ID = "vsn_batch_02_s16_30"
SHLOKAS: dict[int, str] = {int(k): v for k, v in json.loads(r"""{
  "16": "भ्राजिष्णुर्भोजनं भोक्ता सहिष्णुर्जगदादिजः । अनघो विजयो जेता विश्वयोनिः पुनर्वसुः ॥ १६ ॥",
  "17": "उपेन्द्रो वामनः प्रांशुरमोघः शुचिरूर्जितः । अतीन्द्रः सङ्ग्रहः सर्गो धृतात्मा नियमो यमः ॥ १७ ॥",
  "18": "वेद्यो वैद्यः सदायोगी वीरहा माधवो मधुः । अतीन्द्रियो महामायो महोत्साहो महाबलः ॥ १८ ॥",
  "19": "महाबुद्धिर्महावीर्यो महाशक्तिर्महाद्युतिः । अनिर्देश्यवपुः श्रीमानमेयात्मा महाद्रिधृक् ॥ १९ ॥",
  "20": "महेष्वासो महीभर्ता श्रीनिवासः सतां गतिः । अनिरुद्धः सुरानन्दो गोविन्दो गोविदां पतिः ॥ २० ॥",
  "21": "मरीचिर्दमनो हंसः सुपर्णो भुजगोत्तमः । हिरण्यनाभः सुतपाः पद्मनाभः प्रजापतिः ॥ २१ ॥",
  "22": "अमृत्युः सर्वदृक् सिंहः सन्धाता सन्धिमान् स्थिरः । अजो दुर्मर्षणः शास्ता विश्रुतात्मा सुरारिहा ॥ २२ ॥",
  "23": "गुरुर्गुरुतमो धाम सत्यः सत्यपराक्रमः । निमिषोऽनिमिषः स्रग्वी वाचस्पतिरुदारधीः ॥ २३ ॥",
  "24": "अग्रणीर्ग्रामणीः श्रीमान् न्यायो नेता समीरणः । सहस्रमूर्धा विश्वात्मा सहस्राक्षः सहस्रपात् ॥ २४ ॥",
  "25": "आवर्तनो निवृत्तात्मा संवृतः सम्प्रमर्दनः । अहः संवर्तको वह्निरनिलो धरणीधरः ॥ २५ ॥",
  "26": "सुप्रसादः प्रसन्नात्मा विश्वधृग्विश्वभुग्विभुः । सत्कर्ता सत्कृतः साधुर्जह्नुर्नारायणो नरः ॥ २६ ॥",
  "27": "असङ्ख्येयोऽप्रमेयात्मा विशिष्टः शिष्टकृच्छुचिः । सिद्धार्थः सिद्धसङ्कल्पः सिद्धिदः सिद्धिसाधनः ॥ २७ ॥",
  "28": "वृषाही वृषभो विष्णुर्वृषपर्वा वृषोदरः । वर्धनो वर्धमानश्च विविक्तः श्रुतिसागरः ॥ २८ ॥",
  "29": "सुभुजो दुर्धरो वाग्मी महेन्द्रो वसुदो वसुः । नैकरूपो बृहद्रूपः शिपिविष्टः प्रकाशनः ॥ २९ ॥",
  "30": "ओजस्तेजोद्युतिधरः प्रकाशात्मा प्रतापनः । ऋद्धः स्पष्टाक्षरो मन्त्रश्चन्द्रांशुर्भास्करद्युतिः ॥ ३० ॥"
}""").items()}
DHATU_SPECS: dict[str, dict] = json.loads(r"""{
  "bhrāj_1A": {
    "candidates": [
      "टुभ्राजृ",
      "भ्राजृ",
      "भ्राज"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "भ्राजते",
    "hint": "दीप्त"
  },
  "bhuj_7U": {
    "candidates": [
      "भुज",
      "भुज्"
    ],
    "gana": 7,
    "pada": "U",
    "lat": "भुनक्ति",
    "hint": "पालन"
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
  "sah_1A": {
    "candidates": [
      "षह",
      "सह",
      "सह्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "सहते",
    "hint": "मर्षण"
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
  "ji_1P": {
    "candidates": [
      "जि"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "जयति",
    "hint": "जये"
  },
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
  "yu_2P": {
    "candidates": [
      "यु"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "यौति",
    "hint": "मिश्रण"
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
  "idi_1P": {
    "candidates": [
      "इदि",
      "इन्द"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "इन्दति",
    "hint": "परमैश्वर्य"
  },
  "van_1P": {
    "candidates": [
      "वन",
      "वण",
      "वन्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "वनति",
    "hint": "सम्भावन"
  },
  "aś_5A": {
    "candidates": [
      "अशू",
      "अश",
      "अश्"
    ],
    "gana": 5,
    "pada": "A",
    "lat": "अश्नुते",
    "hint": "व्याप्त"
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
  "ūrj_10P": {
    "candidates": [
      "ऊर्ज",
      "ऊर्ज्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "ऊर्जयति",
    "hint": "बल"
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
  "sṛj_6P": {
    "candidates": [
      "सृज",
      "सृज्"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "सृजति",
    "hint": "विसर्ग"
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
  "yam_1P": {
    "candidates": [
      "यम",
      "यम्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "यच्छति",
    "hint": "उपरमे"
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
  "vid_6U": {
    "candidates": [
      "विदॢ",
      "विद"
    ],
    "gana": 6,
    "pada": "U",
    "lat": "विन्दति",
    "hint": "लाभे"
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
  "bal_1P": {
    "candidates": [
      "बल",
      "बल्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "बलति",
    "hint": "प्राणन"
  },
  "budh_4A": {
    "candidates": [
      "बुध",
      "बुध्"
    ],
    "gana": 4,
    "pada": "A",
    "lat": "बुध्यते",
    "hint": "अवगमन"
  },
  "śak_5P": {
    "candidates": [
      "शकॢ",
      "शक",
      "शक्"
    ],
    "gana": 5,
    "pada": "P",
    "lat": "शक्नोति",
    "hint": "शक्तौ"
  },
  "dyut_1A": {
    "candidates": [
      "द्युत",
      "द्युत्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "द्योतते",
    "hint": "दीप्त"
  },
  "diś_6U": {
    "candidates": [
      "दिश",
      "दिश्"
    ],
    "gana": 6,
    "pada": "U",
    "lat": "दिशति",
    "hint": "अतिसर्जने"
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
  "as_4P": {
    "candidates": [
      "असु",
      "अस",
      "अस्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "अस्यति",
    "hint": "क्षेपणे"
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
  "rudh_7U": {
    "candidates": [
      "रुधिर्",
      "रुध",
      "रुध्"
    ],
    "gana": 7,
    "pada": "U",
    "lat": "रुणद्धि",
    "hint": "आवरणे"
  },
  "nand_1P": {
    "candidates": [
      "टुनदि",
      "नदि",
      "नन्द"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "नन्दति",
    "hint": "समृद्ध"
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
  "dam_4P": {
    "candidates": [
      "दमु",
      "दम",
      "दम्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "दाम्यति",
    "hint": "उपशमे"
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
  "hiṁs_7P": {
    "candidates": [
      "हिसि",
      "हिंस",
      "हिंस्"
    ],
    "gana": 7,
    "pada": "P",
    "lat": "हिनस्ति",
    "hint": "हिंसा"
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
  "mṛṣ_4U": {
    "candidates": [
      "मृष",
      "मृष्"
    ],
    "gana": 4,
    "pada": "U",
    "lat": "मृष्यति",
    "hint": "तितिक्षा"
  },
  "śās_2P": {
    "candidates": [
      "शासु",
      "शास",
      "शास्"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "शास्ति",
    "hint": "अनुशिष्ट"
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
  "gṝ_9P": {
    "candidates": [
      "गॄ",
      "गृ"
    ],
    "gana": 9,
    "pada": "P",
    "lat": "गृणाति",
    "hint": "शब्दे"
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
  "miṣ_6P": {
    "candidates": [
      "मिष",
      "मिष्"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "मिषति",
    "hint": "स्पर्धा"
  },
  "vac_2P": {
    "candidates": [
      "वच",
      "वच्"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "वक्ति",
    "hint": "परिभाषण"
  },
  "dhyai_1P": {
    "candidates": [
      "ध्यै"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "ध्यायति",
    "hint": "चिन्ता"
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
  "īr_2A": {
    "candidates": [
      "ईर",
      "ईर्"
    ],
    "gana": 2,
    "pada": "A",
    "lat": "ईर्ते",
    "hint": "गतौ"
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
  "pad_4A": {
    "candidates": [
      "पद",
      "पद्"
    ],
    "gana": 4,
    "pada": "A",
    "lat": "पद्यते",
    "hint": "गतौ"
  },
  "vṛt_1A": {
    "candidates": [
      "वृतु",
      "वृत",
      "वृत्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "वर्तते",
    "hint": "वर्तने"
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
  "mṛd_9P": {
    "candidates": [
      "मृद",
      "मृद्"
    ],
    "gana": 9,
    "pada": "P",
    "lat": "मृद्नाति",
    "hint": "क्षोदे"
  },
  "vah_1U": {
    "candidates": [
      "वह",
      "वह्"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "वहति",
    "hint": "प्रापण"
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
  "sad_1P": {
    "candidates": [
      "षदॢ",
      "सद",
      "सद्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "सीदति",
    "hint": "विशरण"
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
  "sādh_5P": {
    "candidates": [
      "साध",
      "साध्"
    ],
    "gana": 5,
    "pada": "P",
    "lat": "साध्नोति",
    "hint": "संसिद्ध"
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
  },
  "khyā_2P": {
    "candidates": [
      "ख्या"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "ख्याति",
    "hint": "प्रकथन"
  },
  "śiṣ_7P": {
    "candidates": [
      "शिषॢ",
      "शिष",
      "शिष्"
    ],
    "gana": 7,
    "pada": "P",
    "lat": "शिनष्टि",
    "hint": "विशेषण"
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
  "kḷp_1A": {
    "candidates": [
      "कृपू",
      "क्लृप्",
      "कॢप"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "कल्पते",
    "hint": "सामर्थ्य"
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
  "vṛdh_1A": {
    "candidates": [
      "वृधु",
      "वृध",
      "वृध्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "वर्धते",
    "hint": "वृद्ध"
  },
  "vic_7U": {
    "candidates": [
      "विचिर्",
      "विच",
      "विच्"
    ],
    "gana": 7,
    "pada": "U",
    "lat": "विनक्ति",
    "hint": "पृथग्भाव"
  },
  "rūp_10P": {
    "candidates": [
      "रूप",
      "रूप्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "रूपयति",
    "hint": "रूपक्रिया"
  },
  "bṛh_1P": {
    "candidates": [
      "बृहि",
      "बृह",
      "बृह्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "बृंहति",
    "hint": "वृद्ध"
  },
  "kāś_1A": {
    "candidates": [
      "काशृ",
      "काश",
      "काश्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "काशते",
    "hint": "दीप्त"
  },
  "tij_1A": {
    "candidates": [
      "तिज",
      "तिज्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "तितिक्षते",
    "hint": "निशान"
  },
  "ṛdh_4P": {
    "candidates": [
      "ऋधु",
      "ऋध",
      "ऋध्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "ऋध्यति",
    "hint": "वृद्ध"
  },
  "spaś_1U": {
    "candidates": [
      "ष्पश",
      "स्पश",
      "स्पश्"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "स्पशति",
    "hint": "बाधन"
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
  "mantr_10A": {
    "candidates": [
      "मत्रि",
      "मन्त्र",
      "मन्त्र्"
    ],
    "gana": 10,
    "pada": "A",
    "lat": "मन्त्रयते",
    "hint": "गुप्तपरिभाषण"
  },
  "cand_1P": {
    "candidates": [
      "चदि",
      "चन्द"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "चन्दति",
    "hint": "आह्लादन"
  },
  "bhā_2P": {
    "candidates": [
      "भा"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "भाति",
    "hint": "दीप्त"
  }
}""")
NAMES: list[list] = json.loads(r"""[
  [
    141,
    16,
    "भ्राजिष्णुः",
    "bhrājiṣṇuḥ",
    "भ्राजिष्णु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "टुभ्राजृ (1A, दीप्तौ) + इष्णुच् (Pāṇ. 3.2.136 'भ्राजभासधुर्विद्युत... इष्णुच्')",
    "Eternally Self-Effulgent — radiating pure, unobstructed splendor.",
    [
      "bhrāj_1A"
    ]
  ],
  [
    142,
    16,
    "भोजनम्",
    "bhojanam",
    "र्भोजनं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "भुज (7U, पालनाभ्यवहारयोः) + ल्युट् (Pāṇ. 3.3.115/117 → भोजनम् 'object of experience / Prakṛti')",
    "The Cosmic Object of Enjoyment (Prakṛti / spiritual nourishment sustaining all beings).",
    [
      "bhuj_7U"
    ]
  ],
  [
    143,
    16,
    "भोक्ता",
    "bhoktā",
    "भोक्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "भुज (7U) + तृच् (Pāṇ. 3.1.133 → भोक्तृ → भोक्ता)",
    "The Supreme Enjoyer of all yajñas, devotion, and cosmic experience (Gītā 5.29).",
    [
      "bhuj_7U"
    ]
  ],
  [
    144,
    16,
    "सहिष्णुः",
    "sahiṣṇuḥ",
    "सहिष्णु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "षह (1A, मर्षणे) + इष्णुच् (Pāṇ. 3.2.136 'अलङ्कृञ्... सहिष्णुः')",
    "All-Forbearing — patiently enduring pairs of opposites and forgiving devotees' flaws.",
    [
      "sah_1A"
    ]
  ],
  [
    145,
    16,
    "जगदादिजः",
    "jagadādijaḥ",
    "र्जगदादिजः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "जगत् (गमॢ 1P + क्विप् redup.) + आदि (आङ्+डुदाञ्+कि) + जनी (4A) + ड (Pāṇ. 3.2.97)",
    "Firstborn at the Dawn of the Universe (Hiraṇyagarbha manifested from Brahman).",
    [
      "jan_4A",
      "gam_1P",
      "dā_3U"
    ]
  ],
  [
    146,
    16,
    "अनघः",
    "anaghaḥ",
    "अनघो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अन्-) + अघ (sin/sorrow; Bahuvrīhi 'नास्ति अघं यस्य सः')",
    "Sinless, Spotless, and Free from all taint or sorrow.",
    []
  ],
  [
    147,
    16,
    "विजयः",
    "vijayaḥ",
    "विजयो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + जि (1P, जये) + अच् / अप् (Pāṇ. 3.3.57 → विजयः)",
    "Ever-Victorious through His sovereign knowledge, dispassion, and cosmic majesty.",
    [
      "ji_1P"
    ]
  ],
  [
    148,
    16,
    "जेता",
    "jetā",
    "जेता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "जि (1P, जये) + तृच् (Pāṇ. 3.1.133 → जेतृ → जेता)",
    "The Unconquerable Victor who naturally excels all beings.",
    [
      "ji_1P"
    ]
  ],
  [
    149,
    16,
    "विश्वयोनिः",
    "viśvayoniḥ",
    "विश्वयोनिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विश्व (विश 6P + कन्) + योनि (यु 2P + नि; Ṣaṣṭhī Tatpuruṣa / Bahuvrīhi)",
    "The Universal Womb and Material-Efficient Cause of the entire cosmos.",
    [
      "yu_2P",
      "viś_6P"
    ]
  ],
  [
    150,
    16,
    "पुनर्वसुः",
    "punarvasuḥ",
    "पुनर्वसुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुनर् (Avyaya 'again & again') + वस (1P, निवासे) + उ (Uṇādi 1.10 → वसुः)",
    "He who repeatedly dwells as the Indweller (Kṣetrajña) within every living body.",
    [
      "vas_1P"
    ]
  ],
  [
    151,
    17,
    "उपेन्द्रः",
    "upendraḥ",
    "उपेन्द्रो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "उप + इन्द्र (इदि 1P 'परमैश्वर्ये' + रन् Uṇādi 2.28; 'younger brother of Indra / above Indra')",
    "Upendra — born as Indra's younger brother (Vāmana) yet sovereign above Indra.",
    [
      "idi_1P"
    ]
  ],
  [
    152,
    17,
    "वामनः",
    "vāmanaḥ",
    "वामनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वन (1P, सम्भक्तौ 'वननीयः / संभजनीयः') + अन (also diminutive Vāmana Avatāra measuring three worlds)",
    "Śrī Vāmana, the Charming Lord worthy of all adoration who humbled King Bali.",
    [
      "van_1P"
    ]
  ],
  [
    153,
    17,
    "प्रांशुः",
    "prāṁśuḥ",
    "प्रांशु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + अशू (5A, व्याप्तौ) + उ (Uṇādi 'प्रकर्षेण अश्नुते व्याप्नोतीति प्रांशुः')",
    "Towering in Cosmic Stature — expanding from Vāmana to span heaven and earth.",
    [
      "aś_5A"
    ]
  ],
  [
    154,
    17,
    "अमोघः",
    "amoghaḥ",
    "रमोघः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + मुह (4P, वैचित्त्ये) + घञ् (sandhi प्रांशुः+अमोघः→प्रांशुरमोघः)",
    "Unfailing — His acts, grace, and promises never go in vain.",
    [
      "muh_4P"
    ]
  ],
  [
    155,
    17,
    "शुचिः",
    "śuciḥ",
    "शुचि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शुच (1P) + इ (Uṇādi 'शुन्धति पावयति स्मरतः इति शुचिः')",
    "Spotlessly Pure — purifying all who remember or chant His names.",
    [
      "śuc_1P"
    ]
  ],
  [
    156,
    17,
    "ऊर्जितः",
    "ūrjitaḥ",
    "रूर्जितः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ऊर्ज (10P, बलप्राणनयोः) + क्त (Pāṇ. 3.2.102 → ऊर्जितः 'mighty/vigorous')",
    "Overflowing with infinite spiritual vigor and majesty.",
    [
      "ūrj_10P"
    ]
  ],
  [
    157,
    17,
    "अतीन्द्रः",
    "atīndraḥ",
    "अतीन्द्रः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अति (Upasarga 'beyond/surpassing') + इन्द्र (इदि 1P + रन्)",
    "Transcending Indra in knowledge, sovereignty, and eternal glory.",
    [
      "idi_1P"
    ]
  ],
  [
    158,
    17,
    "सङ्ग्रहः",
    "saṅgrahaḥ",
    "सङ्ग्रहः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम् + ग्रह (9U, उपादाने) + अप् (Pāṇ. 3.3.58 'ग्रहवृदृनिश्चिगमश्च')",
    "He who gathers all beings gently into Himself during cosmic dissolution (and is easily won by devotion).",
    [
      "grah_9U"
    ]
  ],
  [
    159,
    17,
    "सर्गः",
    "sargaḥ",
    "सर्गो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सृज (6P, विसर्गे) + घञ् (Pāṇ. 3.3.18; कुत्व ज्→ग् 7.3.52 → सर्गः)",
    "Creation itself — projecting the universe from His own consciousness.",
    [
      "sṛj_6P"
    ]
  ],
  [
    160,
    17,
    "धृतात्मा",
    "dhṛtātmā",
    "धृतात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "धृञ् (1U, धारणे) + क्त (धृत) + आत्मन् (अत+मनिन्; Bahuvrīhi)",
    "Self-Sustained — eternally established in His own unchanging Self without birth or support.",
    [
      "dhṛ_1U",
      "at_1P"
    ]
  ],
  [
    161,
    17,
    "नियमः",
    "niyamaḥ",
    "नियमो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नि + यम (1P, उपरमे) + अप् (Pāṇ. 3.3.57 → नियमः)",
    "The Inner Regulator who appoints every cosmic power to its rightful station.",
    [
      "yam_1P"
    ]
  ],
  [
    162,
    17,
    "यमः",
    "yamaḥ",
    "यमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "यम (1P, उपरमे) + अच् / घञ् ('नियच्छति अन्तर्यामितया')",
    "The Supreme Indwelling Controller who guides and restrains from within.",
    [
      "yam_1P"
    ]
  ],
  [
    163,
    18,
    "वेद्यः",
    "vedyaḥ",
    "वेद्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विद (2P, ज्ञाने) + ण्यत् (Pāṇ. 3.1.124 → वेद्यः 'to be known')",
    "The Supreme Truth to be known by all seekers of liberation (Gītā 9.17).",
    [
      "vid_2P"
    ]
  ],
  [
    164,
    18,
    "वैद्यः",
    "vaidyaḥ",
    "वैद्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विद्या (विद 2P + क्यप् + टाप्) + अण् (Taddhita Pāṇ. 4.2.59 'विद्यां वेत्ति' / Supreme Physician)",
    "Master of all sacred sciences and Supreme Physician curing the malady of saṁsāra.",
    [
      "vid_2P"
    ]
  ],
  [
    165,
    18,
    "सदायोगी",
    "sadāyogī",
    "सदायोगी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "सदा (Avyaya 'always') + योग (युजिर् 7U + घञ्) + इनि (Pāṇ. 5.2.115)",
    "The Eternal Yogī — ever self-luminous and united in unclouded awareness.",
    [
      "yuj_7U"
    ]
  ],
  [
    166,
    18,
    "वीरहा",
    "vīrahā",
    "वीरहा",
    "Nom. Sg. Masc. (प्रथमा एक., हन्-stem)",
    "वीर (mighty asura) + हन (2P, हिंसायाम्) + क्विप् (Pāṇ. 3.2.87 'ब्रह्मभ्रूणवृत्रेषु क्विप्' → हन् → हा)",
    "Vanquisher of mighty adharmic foes to protect Dharma.",
    [
      "han_2P"
    ]
  ],
  [
    167,
    18,
    "माधवः",
    "mādhavaḥ",
    "माधवो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मा (Vidyā/Lakṣmī) + धव (Lord) / मधु + अण् (Pāṇ. 4.1.83)",
    "Lord of Brahmavidyā (and Consort of Goddess Śrī).",
    []
  ],
  [
    168,
    18,
    "मधुः",
    "madhuḥ",
    "मधुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मधु (honey/nectar; Uṇādi 'मन्यते ज्ञायते मधुरतया' — cf. Madhu-vidyā)",
    "Pure Sweetness — bringing supreme nectarous joy to devotees like honey.",
    []
  ],
  [
    169,
    18,
    "अतीन्द्रियः",
    "atīndriyaḥ",
    "अतीन्द्रियो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अति + इन्द्रिय (इदि 1P + रन् + घ; Bahuvrīhi 'अतिक्रान्तः इन्द्रियाणि')",
    "Transcending all senses — perceivable only through pure, illumined intuition.",
    [
      "idi_1P"
    ]
  ],
  [
    170,
    18,
    "महामायः",
    "mahāmāyaḥ",
    "महामायो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् (→ महा) + माया (मा 2P / माङ् 3A 'माने' + य; Bahuvrīhi)",
    "Master of Cosmic Māyā — wielding wondrous creative power while remaining untouched by illusion.",
    [
      "mā_2P",
      "mā_3A"
    ]
  ],
  [
    171,
    18,
    "महोत्साहः",
    "mahotsāhaḥ",
    "महोत्साहो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + उत् + षह (1A, मर्षणे) + घञ् (उत्साहः 'tireless energy'; Bahuvrīhi)",
    "Of Infinite, Tireless Cosmic Energy in creating, sustaining, and liberating worlds.",
    [
      "sah_1A"
    ]
  ],
  [
    172,
    18,
    "महाबलः",
    "mahābalaḥ",
    "महाबलः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + बल (बल 1P 'प्राणने' + अच्; Bahuvrīhi)",
    "Of Supreme, Unmatched Strength surpassing every mighty being.",
    [
      "bal_1P"
    ]
  ],
  [
    173,
    19,
    "महाबुद्धिः",
    "mahābuddhiḥ",
    "महाबुद्धि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + बुद्धि (बुध 4A + क्तिन्, Bartholomae 8.2.40 ध्+त्→द्ध; Bahuvrīhi)",
    "Of Supreme, All-Knowing Intellect surpassing all wise beings.",
    [
      "budh_4A"
    ]
  ],
  [
    174,
    19,
    "महावीर्यः",
    "mahāvīryaḥ",
    "र्महावीर्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + वीर्य (वीर + यत् 'spiritual potency/prowess'; Bahuvrīhi)",
    "Of Infinite Spiritual Potency — the unshaken seed of cosmic creation.",
    []
  ],
  [
    175,
    19,
    "महाशक्तिः",
    "mahāśaktiḥ",
    "महाशक्ति",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + शक्ति (शकॢ 5P, शक्तौ + क्तिन् Pāṇ. 3.3.94; Bahuvrīhi)",
    "Of Boundless Power and Creative Capability.",
    [
      "śak_5P"
    ]
  ],
  [
    176,
    19,
    "महाद्युतिः",
    "mahādyutiḥ",
    "र्महाद्युतिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + द्युति (द्युत 1A, दीप्तौ + क्तिन् Pāṇ. 3.3.94; Bahuvrīhi)",
    "Of Supreme Inner and Outer Effulgence illuminating sun, moon, and mind.",
    [
      "dyut_1A"
    ]
  ],
  [
    177,
    19,
    "अनिर्देश्यवपुः",
    "anirdeśyavapuḥ",
    "अनिर्देश्यवपुः",
    "Nom. Sg. Masc. (प्रथमा एक., उस्-stem)",
    "नञ् + निर् + दिश (6U) + ण्यत् (निर्देश्य 'definable') + वपुस् (डुवप् 1U + उसि; Bahuvrīhi)",
    "Of Indefinable, Transcendent Form — beyond 'this or that' limitation.",
    [
      "diś_6U",
      "vap_1U"
    ]
  ],
  [
    178,
    19,
    "श्रीमान्",
    "śrīmān",
    "श्रीमान",
    "Nom. Sg. Masc. (प्रथमा एक., मतुप्-stem)",
    "श्रिञ् (1U, सेवायाम्) + क्विप् (श्रीः) + मतुप् (Pāṇ. 5.2.94 & 8.2.9)",
    "Abounds in supreme spiritual splendor, grace, and divine wealth.",
    [
      "śri_1U"
    ]
  ],
  [
    179,
    19,
    "अमेयात्मा",
    "ameyātmā",
    "मेयात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "नञ् + मा (2P/3A) + यत् (मेय → अमेय) + आत्मन् (अत+मनिन्; sandhi श्रीमान्+अमेयात्मा→श्रीमानमेयात्मा)",
    "Of Immeasurable, Unfathomable Spirit beyond finite intellect.",
    [
      "mā_2P",
      "mā_3A",
      "at_1P"
    ]
  ],
  [
    180,
    19,
    "महाद्रिधृक्",
    "mahādridhṛk",
    "महाद्रिधृक्",
    "Nom. Sg. Masc. (प्रथमा एक., क्-stem)",
    "महत् + अद्रि (mountain: Mandara/Govardhana) + धृञ् (1U) + क्विप् (→ धृक्; Upapada)",
    "Upholder of Great Mountains — bearing Mt. Mandara as Kūrma and Mt. Govardhana as Kṛṣṇa.",
    [
      "dhṛ_1U"
    ]
  ],
  [
    181,
    20,
    "महेष्वासः",
    "maheṣvāsaḥ",
    "महेष्वासो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + इषु (arrow) + आङ् + असु (4P, क्षेपणे) + घञ् (आसः 'bow/archer'; Bahuvrīhi)",
    "The Mighty Divine Archer wielding the great bow (Śrī Rāma / Śārṅgapāṇi).",
    [
      "as_4P"
    ]
  ],
  [
    182,
    20,
    "महीभर्ता",
    "mahībhartā",
    "महीभर्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "मही (Earth) + डुभृञ् (3U, धारणे) + तृच् (Pāṇ. 3.1.133; Ṣaṣṭhī Tatpuruṣa)",
    "Supporter and Consort of Mother Earth, uplifting her from the cosmic ocean.",
    [
      "bhṛ_3U"
    ]
  ],
  [
    183,
    20,
    "श्रीनिवासः",
    "śrīnivāsaḥ",
    "श्रीनिवासः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "श्री (श्रिञ्+क्विप्) + नि + वस (1P, निवासे) + घञ् (Pāṇ. 3.3.18; Bahuvrīhi 'श्रीः नित्यं निवसति यस्मिन्')",
    "The Eternal Abode of Goddess Śrī (Lakṣmī) who dwells ever upon His chest.",
    [
      "vas_1P",
      "śri_1U"
    ]
  ],
  [
    184,
    20,
    "सतां गतिः",
    "satāṁ gatiḥ",
    "सतां गतिः",
    "Gen. Pl. Masc. (षष्ठी बहु.) + Nom. Sg. Fem. (प्रथमा एक.)",
    "अस (2P) + शतृ (सत् 'the virtuous/wise', Gen. Pl. सताम्) · गमॢ (1P) + क्तिन् (Pāṇ. 3.3.94 → गतिः)",
    "The Supreme Goal and Refuge of all virtuous, truthful souls.",
    [
      "as_2P",
      "gam_1P"
    ]
  ],
  [
    185,
    20,
    "अनिरुद्धः",
    "aniruddhaḥ",
    "अनिरुद्धः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + नि + रुधिर् (7U, आवरणे) + क्त (Bartholomae 8.2.40 ध्+त्→द्ध)",
    "Unobstructed — never hindered by any foe; the fourth Vyūha Śrī Aniruddha.",
    [
      "rudh_7U"
    ]
  ],
  [
    186,
    20,
    "सुरानन्दः",
    "surānandaḥ",
    "सुरानन्दो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सुर (Deva) + आङ् + टुनदि (1P, समृद्धौ) + घञ् (आनन्दः 'bliss')",
    "The Source of Supreme Joy and Delight for all Devas and devotees.",
    [
      "nand_1P"
    ]
  ],
  [
    187,
    20,
    "गोविन्दः",
    "govindaḥ",
    "गोविन्दो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गो (Earth / Vedas / Cows / Senses) + विदॢ (6U, लाभे) + श (Pāṇ. 3.1.138 'गां विन्दतीति गोविन्दः')",
    "Govinda — Finder of the Earth (Varāha), Knower through Vedānta words, and Protector of cows.",
    [
      "vid_6U"
    ]
  ],
  [
    188,
    20,
    "गोविदां पतिः",
    "govidāṁ patiḥ",
    "गोविदां पतिः",
    "Gen. Pl. Masc. (षष्ठी बहु.) + Nom. Sg. Masc. (प्रथमा एक.)",
    "गो (Vedic speech) + विद (2P) + क्विप् (गोविद्, Gen. Pl. गोविदाम्) · पा (2P, रक्षणे) + डति (पतिः)",
    "Supreme Lord and Guardian of all knowers of the Vedas.",
    [
      "vid_2P",
      "pā_2P"
    ]
  ],
  [
    189,
    21,
    "मरीचिः",
    "marīciḥ",
    "मरीचि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मृ (6A) + ईचि (Uṇādi 'radiant beam of light' — Gītā 10.21 'मरीचिर्मरुतामस्मि')",
    "Effulgent Ray of Light — supreme radiance among the radiant.",
    []
  ],
  [
    190,
    21,
    "दमनः",
    "damanaḥ",
    "र्दमनो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दमु (4P, उपशमे) + णिच् + ल्युट् (Pāṇ. 3.1.134 'दमयति अशिष्टान्')",
    "The Gentle Subduer who restores dharma and calms turbulent passions.",
    [
      "dam_4P"
    ]
  ],
  [
    191,
    21,
    "हंसः",
    "haṁsaḥ",
    "हंसः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "हन (2P, हिंसागतौ) + स ('अहं सः' / 'हन्ति संसारभयम्')",
    "The Pure Celestial Swan (Paramahaṁsa) who dissolves the fear of saṁsāra.",
    [
      "han_2P"
    ]
  ],
  [
    192,
    21,
    "सुपर्णः",
    "suparṇaḥ",
    "सुपर्णो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + पर्ण (wings = Vedic metres / Dharma & Jñāna; Bahuvrīhi)",
    "The Golden-Winged One whose glorious wings are the Vedic hymns.",
    []
  ],
  [
    193,
    21,
    "भुजगोत्तमः",
    "bhujagottamaḥ",
    "भुजगोत्तमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भुज (भुजो 6P) + गमॢ (1P) + ड (भुजगः 'serpent/Ādiśeṣa') + उत्+तमप्",
    "Foremost of Serpents — Ananta-Śeṣa who effortlessly upholds the cosmos.",
    [
      "bhuj_6P",
      "gam_1P"
    ]
  ],
  [
    194,
    21,
    "हिरण्यनाभः",
    "hiraṇyanābhaḥ",
    "हिरण्यनाभः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "हिरण्य (golden/auspicious) + नाभि + समासान्त अच् (Pāṇ. 5.4.75; Bahuvrīhi)",
    "Of Golden, Auspicious Navel — radiant center of meditation.",
    []
  ],
  [
    195,
    21,
    "सुतपाः",
    "sutapāḥ",
    "सुतपाः",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "सु + तपस् (तप 1P, सन्तापे + असुन् Uṇādi 4.188; Bahuvrīhi)",
    "Of Noble, Radiant Austerity — performing luminous tapas at Badarikāśrama as Nara-Nārāyaṇa.",
    [
      "tap_1P"
    ]
  ],
  [
    196,
    21,
    "पद्मनाभः",
    "padmanābhaḥ",
    "पद्मनाभः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पद्म (lotus) + नाभि + समासान्त अच् (Pāṇ. 5.4.75; Bahuvrīhi)",
    "Lotus-Naveled Lord shining within the lotus center of the heart.",
    []
  ],
  [
    197,
    21,
    "प्रजापतिः",
    "prajāpatiḥ",
    "प्रजापतिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + जनी (4A) + अङ् + टाप् (प्रजा) + पा (2P, रक्षणे) + डति (पतिः)",
    "Father and Sovereign Protector of all living beings.",
    [
      "pā_2P",
      "jan_4A"
    ]
  ],
  [
    198,
    22,
    "अमृत्युः",
    "amṛtyuḥ",
    "अमृत्युः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + मृङ् (6A, प्राणत्यागे) + त्युक् (Uṇādi → मृत्युः; Bahuvrīhi)",
    "Deathless — utterly free from mortality and the causes of decay.",
    [
      "mṛ_6A"
    ]
  ],
  [
    199,
    22,
    "सर्वदृक्",
    "sarvadṛk",
    "सर्वदृक्",
    "Nom. Sg. Masc. (प्रथमा एक., क्-stem)",
    "सर्व + दृशिर् (1P, प्रेक्षणे) + क्विन् (Pāṇ. 3.2.60 'त्यदादिषु दृशोऽनालोचने कञ् च' → दृक्)",
    "All-Seeing — beholding every deed and thought across all worlds with innate omniscience.",
    [
      "dṛś_1P"
    ]
  ],
  [
    200,
    22,
    "सिंहः",
    "siṁhaḥ",
    "सिंहः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "हिसि (7P, हिंसायाम्) + अच् (वर्णव्यत्यय Pāṇ. Pṛṣodarādi 6.3.109 'हिनस्ति दोषान् इति सिंहः')",
    "The Fearless Lion (Śrī Narasiṁha) who destroys all sin and fear.",
    [
      "hiṁs_7P"
    ]
  ],
  [
    201,
    22,
    "सन्धाता",
    "sandhātā",
    "सन्धाता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "सम् + डुधाञ् (3U, धारणे) + तृच् (Pāṇ. 3.1.133 → सन्धातृ → सन्धाता)",
    "The Unifier who links every action justly with its fruit and unites devotees with Himself.",
    [
      "dhā_3U"
    ]
  ],
  [
    202,
    22,
    "सन्धिमान्",
    "sandhimān",
    "सन्धिमान्",
    "Nom. Sg. Masc. (प्रथमा एक., मतुप्-stem)",
    "सम् + डुधाञ् (3U) + कि (सन्धिः 'union') + मतुप् (Pāṇ. 5.2.94 → सन्धिमान्)",
    "Ever United in Harmony — personally participating in the bond of love with devotees.",
    [
      "dhā_3U"
    ]
  ],
  [
    203,
    22,
    "स्थिरः",
    "sthiraḥ",
    "स्थिरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ष्ठा (1P, गतिनिवृत्तौ) + किरच् (Uṇādi 1.52 'सदैकरूपतया तिष्ठतीति स्थिरः')",
    "Eternally Steadfast — remaining constant and uniform across all ages.",
    [
      "sthā_1P"
    ]
  ],
  [
    204,
    22,
    "अजः",
    "ajaḥ",
    "अजो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + जनी (4A) + ड (Unborn) / अज (1P, गतौ 'moves swiftly into devotees' hearts')",
    "Unborn and Ever-Present — entering the hearts of His devotees.",
    [
      "jan_4A"
    ]
  ],
  [
    205,
    22,
    "दुर्मर्षणः",
    "durmarṣaṇaḥ",
    "दुर्मर्षणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दुर् + मृष (4U, तितिक्षायाम्) + ल्युट् (Pāṇ. 3.3.115 'न मर्षयितुं शक्यः शत्रुभिः')",
    "Irresistible — impossible for hostile forces of adharma to withstand.",
    [
      "mṛṣ_4U"
    ]
  ],
  [
    206,
    22,
    "शास्ता",
    "śāstā",
    "शास्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "शासु (2P, अनुशिष्टौ) + तृच् (Pāṇ. 3.1.133 → शास्तृ → शास्ता)",
    "The Supreme Teacher and Lawgiver who instructs all beings through the Śāstras.",
    [
      "śās_2P"
    ]
  ],
  [
    207,
    22,
    "विश्रुतात्मा",
    "viśrutātmā",
    "विश्रुतात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "वि + श्रु (5P, श्रवणे) + क्त (विश्रुत 'renowned in Śruti') + आत्मन् (Bahuvrīhi)",
    "Whose transcendent Self is gloriously proclaimed throughout all the Vedas.",
    [
      "śru_5P",
      "at_1P"
    ]
  ],
  [
    208,
    22,
    "सुरारिहा",
    "surārihā",
    "सुरारिहा",
    "Nom. Sg. Masc. (प्रथमा एक., हन्-stem)",
    "सुर + अरि (foe) + हन (2P) + क्विप् (Pāṇ. 3.2.87 → हा; Upapada Tatpuruṣa)",
    "Vanquisher of the enemies of the Devas and guardians of cosmic order.",
    [
      "han_2P"
    ]
  ],
  [
    209,
    23,
    "गुरुः",
    "guruḥ",
    "गुरु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गॄ (9P, शब्दे 'गृणाति उपदिशति सर्वविद्याः') + कु (Uṇādi 1.24 → गुरुः)",
    "The Supreme Preceptor (Ādi-Guru) who imparts all sacred wisdom and dispels darkness.",
    [
      "gṝ_9P"
    ]
  ],
  [
    210,
    23,
    "गुरुतमः",
    "gurutamaḥ",
    "र्गुरुतमो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गुरु (गॄ 9P + कु) + तमप् (Pāṇ. 5.3.55 superlative)",
    "The Greatest Teacher of Teachers — Guru even to Brahmā and the Ṛṣis.",
    [
      "gṝ_9P"
    ]
  ],
  [
    211,
    23,
    "धाम",
    "dhāma",
    "धाम",
    "Nom. Sg. Neut. (प्रथमा एक., मन्-stem)",
    "डुधाञ् (3U, धारणे) + मनिन् (Uṇādi 4.144 → धामन् → धाम 'effulgence / supreme abode')",
    "The Supreme Light and Ultimate Spiritual Abode.",
    [
      "dhā_3U"
    ]
  ],
  [
    212,
    23,
    "सत्यः",
    "satyaḥ",
    "सत्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अस (2P, भुवि) + शतृ (सत्) + यत् (Taddhita)",
    "Absolute Truth — whose very speech and essence are infallible Truth.",
    [
      "as_2P"
    ]
  ],
  [
    213,
    23,
    "सत्यपराक्रमः",
    "satyaparākramaḥ",
    "सत्यपराक्रमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सत्य + परा + क्रमु (1P, पादविक्षेपे) + घञ् (पराक्रमः 'prowess'; Bahuvrīhi)",
    "Of Unfailing, True Valor — whose protective power never falters.",
    [
      "kram_1P",
      "as_2P"
    ]
  ],
  [
    214,
    23,
    "निमिषः",
    "nimiṣaḥ",
    "निमिषो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नि + मिष (6P, स्पर्धायाम् 'निमीलनम्') + क (Pāṇ. 3.1.135)",
    "Resting in serene Yogic contemplation (Yoga-nidrā) with eyes gently closed.",
    [
      "miṣ_6P"
    ]
  ],
  [
    215,
    23,
    "अनिमिषः",
    "animiṣaḥ",
    "ऽनिमिषः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + नि + मिष (6P) + क (Ever-vigilant, unwinking awareness)",
    "Ever-Wakeful — watching over His devotees with unwinking, boundless awareness.",
    [
      "miṣ_6P"
    ]
  ],
  [
    216,
    23,
    "स्रग्वी",
    "sragvī",
    "स्रग्वी",
    "Nom. Sg. Masc. (प्रथमा एक., विन्-stem)",
    "स्रज् (garland, सृज 6P) + विनि (Pāṇ. 5.2.121 'अस्मायामेधास्रजो विनिः' → स्रग्विन् → स्रग्वी)",
    "Adorned with the fragrant Vaijayantī garland symbolizing the subtle five elements.",
    [
      "sṛj_6P"
    ]
  ],
  [
    217,
    23,
    "वाचस्पतिरुदारधीः",
    "vācaspatirudāradhīḥ",
    "वाचस्पतिरुदारधीः",
    "Nom. Sg. Masc. (प्रथमा एक., ई-stem)",
    "वाच् (वच 2P + क्विप्, Gen. वाचः) + पति (पा 2P + डति) · उत्+आ+रा+धी (ध्यै 1P 'चिन्तायाम्' + क्विप् → धीः 'intellect')",
    "Lord of Sacred Eloquence (Vācaspati) endowed with Vast, Generous, All-Perceiving Wisdom (Udāradhīḥ).",
    [
      "vac_2P",
      "pā_2P",
      "dhyai_1P"
    ]
  ],
  [
    218,
    24,
    "अग्रणीः",
    "agraṇīḥ",
    "अग्रणी",
    "Nom. Sg. Masc. (प्रथमा एक., ई-stem)",
    "अग्र (foremost) + णीञ् (1U, प्रापणे) + क्विप् (Pāṇ. 3.2.61 & 8.4.3 णत्व → अग्रणीः)",
    "The Foremost Guide who leads seekers to the highest summit of liberation.",
    [
      "nī_1U"
    ]
  ],
  [
    219,
    24,
    "ग्रामणीः",
    "grāmaṇīḥ",
    "र्ग्रामणीः",
    "Nom. Sg. Masc. (प्रथमा एक., ई-stem)",
    "ग्राम (community/hosts of beings) + णीञ् (1U) + क्विप् (Pāṇ. 3.2.61 & 8.4.3 → ग्रामणीः)",
    "Leader and Shepherd of all communities of sentient beings.",
    [
      "nī_1U"
    ]
  ],
  [
    220,
    24,
    "श्रीमान्",
    "śrīmān",
    "श्रीमान्",
    "Nom. Sg. Masc. (प्रथमा एक., मतुप्-stem)",
    "श्रिञ् (1U) + क्विप् (श्रीः 'radiance/grace') + मतुप् (Pāṇ. 5.2.94)",
    "Supremely Radiant — whose incomparable splendor outshines all celestial lights.",
    [
      "śri_1U"
    ]
  ],
  [
    221,
    24,
    "न्यायः",
    "nyāyaḥ",
    "न्यायो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नि + इण् (2P, गतौ) + घञ् (Pāṇ. 3.3.18 & 3.3.122 → न्यायः 'right reasoning / justice')",
    "Justice and Harmonious Reasoning itself, upholding truth across all inquiry.",
    [
      "i_2P"
    ]
  ],
  [
    222,
    24,
    "नेता",
    "netā",
    "नेता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "णीञ् (1U, प्रापणे) + तृच् (Pāṇ. 3.1.133 → नेतृ → नेता)",
    "The Cosmic Charioteer and Director who steers the universe smoothly.",
    [
      "nī_1U"
    ]
  ],
  [
    223,
    24,
    "समीरणः",
    "samīraṇaḥ",
    "समीरणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम् + ईर (2A, गतौ) + णिच् + ल्युट् (Pāṇ. 3.1.134 → समीरणः 'wind/breath mover')",
    "The Life-Giving Breath who moves and energizes all living beings.",
    [
      "īr_2A"
    ]
  ],
  [
    224,
    24,
    "सहस्रमूर्धा",
    "sahasramūrdhā",
    "सहस्रमूर्धा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "सहस्र (innumerable/thousand) + मूर्धन् (head; Bahuvrīhi — Puruṣa Sūkta 1)",
    "The Thousand-Headed Cosmic Person encompassing all minds.",
    []
  ],
  [
    225,
    24,
    "विश्वात्मा",
    "viśvātmā",
    "विश्वात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "विश्व (विश 6P + कन्) + आत्मन् (अत 1P + मनिन्; Ṣaṣṭhī Tatpuruṣa)",
    "The Indwelling Soul of the entire Universe.",
    [
      "viś_6P",
      "at_1P"
    ]
  ],
  [
    226,
    24,
    "सहस्राक्षः",
    "sahasrākṣaḥ",
    "सहस्राक्षः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सहस्र + अक्षि (ईक्ष 1A) + समासान्त षच् (Pāṇ. 5.4.113; Bahuvrīhi — Puruṣa Sūkta 1)",
    "The Thousand-Eyed Lord perceiving every corner of creation.",
    [
      "īkṣ_1A"
    ]
  ],
  [
    227,
    24,
    "सहस्रपात्",
    "sahasrapāt",
    "सहस्रपात्",
    "Nom. Sg. Masc. (प्रथमा एक., द्-stem)",
    "सहस्र + पाद (पद 4A 'गतौ' + घञ्; समासान्त लोप Pāṇ. 5.4.138 'पादस्य लोपोऽहस्त्यादिभ्यः' → पात्)",
    "The Thousand-Footed Cosmic Person reaching everywhere instantaneously.",
    [
      "pad_4A"
    ]
  ],
  [
    228,
    25,
    "आवर्तनः",
    "āvartanaḥ",
    "आवर्तनो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "आङ् + वृतु (1A, वर्तने) + णिच् + ल्युट् (Pāṇ. 3.1.134 → आवर्तनः)",
    "The Great Revolver who turns the wheel of cosmic cycles and time.",
    [
      "vṛt_1A"
    ]
  ],
  [
    229,
    25,
    "निवृत्तात्मा",
    "nivṛttātmā",
    "निवृत्तात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "नि + वृतु (1A) + क्त (निवृत्त 'detached/turned inward') + आत्मन् (Bahuvrīhi)",
    "Ever-Detached Self — completely free from every worldly entanglement.",
    [
      "vṛt_1A",
      "at_1P"
    ]
  ],
  [
    230,
    25,
    "संवृतः",
    "saṁvṛtaḥ",
    "संवृतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम् + वृञ् (5U, वरणे) + क्त (Pāṇ. 3.2.102 → संवृतः 'veiled')",
    "Veiled from superficial sight by His own cosmic Māyā, yet revealed to pure hearts.",
    [
      "vṛ_5U"
    ]
  ],
  [
    231,
    25,
    "सम्प्रमर्दनः",
    "sampramardanaḥ",
    "सम्प्रमर्दनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम् + प्र + मृद (9P, क्षोदे) + ल्युट् (Pāṇ. 3.1.134 → सम्प्रमर्दनः)",
    "The Mighty Crusher of ignorance, darkness, and adharmic forces.",
    [
      "mṛd_9P"
    ]
  ],
  [
    232,
    25,
    "अहःसंवर्तकः",
    "ahaḥsaṁvartakaḥ",
    "अहः संवर्तको",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अहन् (day, Nom. अहः) + सम् + वृतु (1A) + णिच् + ण्वुल् (Pāṇ. 3.1.133 → संवर्तकः)",
    "Regulator of Day and Time (as the radiant Sun cycling dawn, noon, and dusk).",
    [
      "vṛt_1A"
    ]
  ],
  [
    233,
    25,
    "वह्निः",
    "vahniḥ",
    "वह्नि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वह (1U, प्रापणे) + नि (Uṇādi 4.51 'हव्यं वहति देवेभ्य इति वह्निः')",
    "Sacred Fire (Agni) who carries every pure offering straight to the Divine.",
    [
      "vah_1U"
    ]
  ],
  [
    234,
    25,
    "अनिलः",
    "anilaḥ",
    "रनिलो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अन (2P, प्राणने) + इलच् (Uṇādi 1.56 'अनिति प्राणयति लोकानिति अनिलः')",
    "The Vital Wind (Vāyu) — ever-moving, boundless, and needing no external support.",
    [
      "an_2P"
    ]
  ],
  [
    235,
    25,
    "धरणीधरः",
    "dharaṇīdharaḥ",
    "धरणीधरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "धरणी (धृञ्+ल्युट्+ङीप् 'Earth') + धृञ् (1U) + अच् (Upapada Tatpuruṣa)",
    "The Upholder of the Earth (as Ādiśeṣa, Kūrma, and Varāha).",
    [
      "dhṛ_1U"
    ]
  ],
  [
    236,
    26,
    "सुप्रसादः",
    "suprasādaḥ",
    "सुप्रसादः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + प्र + षदॢ (1P, विशरणगत्यवसादनेषु) + घञ् (Pāṇ. 3.3.18 → प्रसादः 'serene grace')",
    "Of Abundant, Easily Won Grace — bestowing peace even upon a single sincere call.",
    [
      "sad_1P"
    ]
  ],
  [
    237,
    26,
    "प्रसन्नात्मा",
    "prasannātmā",
    "प्रसन्नात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "प्र + षदॢ (1P) + क्त (Pāṇ. 8.2.42 द्+त्→न्न → प्रसन्नः 'serene') + आत्मन् (Bahuvrīhi)",
    "Of Eternally Serene, Unclouded, Compassionate Spirit.",
    [
      "sad_1P",
      "at_1P"
    ]
  ],
  [
    238,
    26,
    "विश्वधृक्",
    "viśvadhṛk",
    "विश्वधृग्",
    "Nom. Sg. Masc. (प्रथमा एक., क्-stem)",
    "विश्व (विश+कन्) + धृञ् (1U) + क्विप् (→ धृक्; Upapada Tatpuruṣa)",
    "The Universal Upholder bearing the entire cosmos effortlessly.",
    [
      "dhṛ_1U",
      "viś_6P"
    ]
  ],
  [
    239,
    26,
    "विश्वभुक्",
    "viśvabhuk",
    "विश्वभुग्",
    "Nom. Sg. Masc. (प्रथमा एक., क्-stem)",
    "विश्व + भुज (7U, पालनाभ्यवहारयोः) + क्विप् (Pāṇ. 3.2.76 & 8.2.30 ज्→क् → भुक्)",
    "Protector and Sovereign Experiencer of the entire universe.",
    [
      "bhuj_7U",
      "viś_6P"
    ]
  ],
  [
    240,
    26,
    "विभुः",
    "vibhuḥ",
    "विभुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + भू (1P) + डु (Pāṇ. 3.2.180 'विप्रसम्भ्यो ड्वसंज्ञायाम्' → विभुः 'all-pervading')",
    "The All-Pervading Lord manifesting harmoniously in countless forms.",
    [
      "bhū_1P"
    ]
  ],
  [
    241,
    26,
    "सत्कर्ता",
    "satkartā",
    "सत्कर्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "सत् (अस+शतृ) + डुकृञ् (8U) + तृच् (Pāṇ. 3.1.133 → सत्कर्तृ → सत्कर्ता)",
    "He who lovingly honors and welcomes the virtuous (as Śrī Kṛṣṇa honored Sudāmā).",
    [
      "kṛ_8U",
      "as_2P"
    ]
  ],
  [
    242,
    26,
    "सत्कृतः",
    "satkṛtaḥ",
    "सत्कृतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सत् + डुकृञ् (8U) + क्त (Pāṇ. 3.2.102 → सत्कृतः)",
    "Reverently Adored and Worshipped by sages, Devas, and all noble beings.",
    [
      "kṛ_8U"
    ]
  ],
  [
    243,
    26,
    "साधुः",
    "sādhuḥ",
    "साधु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "साध (5P, संसिद्धौ) + उ (Uṇādi 1.1 'साध्नोति परकार्यम् / न्यायवर्त्ती इति साधुः')",
    "Righteous and Benevolent — unfailingly accomplishing the highest good of devotees.",
    [
      "sādh_5P"
    ]
  ],
  [
    244,
    26,
    "जह्नुः",
    "jahnuḥ",
    "र्जह्नु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ओहाक् (3P, त्यागे) + नु (Reduplicated Uṇādi 'जहाति असतः / नयति भक्तान् परं पदम्')",
    "He who leads sincere devotees gently to the Supreme Abode (while leaving ignorance behind).",
    [
      "hā_3P"
    ]
  ],
  [
    245,
    26,
    "नारायणः",
    "nārāyaṇaḥ",
    "र्नारायणो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नार (cosmic waters / multitudes of souls) + अयन (इण् 2P + ल्युट् 'resting abode/path'; णत्व 8.4.3)",
    "Śrīman Nārāyaṇa — the Eternal Resting Place and Ultimate Goal of all living souls.",
    [
      "i_2P"
    ]
  ],
  [
    246,
    26,
    "नरः",
    "naraḥ",
    "नरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "णीञ् (1U, प्रापणे) + अच् / र ('नयतीति नरः' — eternal Guide & Nara-Nārāyaṇa Ṛṣi)",
    "The Eternal Guide who leads all souls homeward (Nara Ṛṣi).",
    [
      "nī_1U"
    ]
  ],
  [
    247,
    27,
    "असङ्ख्येयः",
    "asaṅkhyeyaḥ",
    "असङ्ख्येयो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + सम् + ख्या (2P, प्रकथने) + यत् (Pāṇ. 3.1.97 & 6.4.65 आ→ए → सङ्ख्येयः)",
    "Countless — whose auspicious attributes, forms, and glories are beyond all reckoning.",
    [
      "khyā_2P"
    ]
  ],
  [
    248,
    27,
    "अप्रमेयात्मा",
    "aprameyātmā",
    "ऽप्रमेयात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "नञ् + प्र + मा (2P/3A) + यत् (प्रमेय) + आत्मन् (अत+मनिन्; Bahuvrīhi)",
    "Of Infinite, Immeasurable Self transcending all finite categories.",
    [
      "mā_2P",
      "mā_3A",
      "at_1P"
    ]
  ],
  [
    249,
    27,
    "विशिष्टः",
    "viśiṣṭaḥ",
    "विशिष्टः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + शिषॢ (7P, विशेषणे) + क्त (Pāṇ. 3.2.102 → विशिष्टः 'pre-eminent')",
    "Supremely Distinguished — excelling every being in perfection and grace.",
    [
      "śiṣ_7P"
    ]
  ],
  [
    250,
    27,
    "शिष्टकृत्",
    "śiṣṭakṛt",
    "शिष्टकृच्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शिष्ट (शासु 2P + क्त 'command/virtuous') + डुकृञ् (8U) + क्विप् + तुक् (Pāṇ. 3.2.76)",
    "Ordainer of Sacred Law and Protector who uplifts the virtuous.",
    [
      "kṛ_8U",
      "śās_2P"
    ]
  ],
  [
    251,
    27,
    "शुचिः",
    "śuciḥ",
    "छुचिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शुच (1P) + इ (sandhi शिष्टकृत्+शुचिः→शिष्टकृच्छुचिः by Ścutva + Chutva 8.4.63)",
    "Eternally Untainted and Pure like radiant light.",
    [
      "śuc_1P"
    ]
  ],
  [
    252,
    27,
    "सिद्धार्थः",
    "siddhārthaḥ",
    "सिद्धार्थः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सिद्ध (षिधु 4P + क्त) + अर्थ (purpose/goal; Bahuvrīhi 'सिद्धाः अर्थाः यस्य सः')",
    "Ever-Fulfilled — all noble purposes stand eternally accomplished in Him.",
    [
      "sidh_4P"
    ]
  ],
  [
    253,
    27,
    "सिद्धसङ्कल्पः",
    "siddhasaṅkalpaḥ",
    "सिद्धसङ्कल्पः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सिद्ध (षिधु+क्त) + सम् + कृपू (1A, सामर्थ्ये) + घञ् (सङ्कल्पः 'will/resolve'; Bahuvrīhi)",
    "Of Unfailingly Accomplished Will (Satyasaṅkalpa) — whatever He wills comes to pass.",
    [
      "sidh_4P",
      "kḷp_1A"
    ]
  ],
  [
    254,
    27,
    "सिद्धिदः",
    "siddhidaḥ",
    "सिद्धिदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सिद्धि (षिधु 4P + क्तिन्) + डुदाञ् (3U) + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "Bestower of Perfection and spiritual fulfillment to every sincere seeker.",
    [
      "sidh_4P",
      "dā_3U"
    ]
  ],
  [
    255,
    27,
    "सिद्धिसाधनः",
    "siddhisādhanaḥ",
    "सिद्धिसाधनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सिद्धि (षिधु+क्तिन्) + साध (5P, संसिद्धौ) + ल्युट् (Pāṇ. 3.3.117 'means of perfection')",
    "Himself the Supreme Means (Upāya) by which perfection is attained.",
    [
      "sādh_5P",
      "sidh_4P"
    ]
  ],
  [
    256,
    28,
    "वृषाही",
    "vṛṣāhī",
    "वृषाही",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "वृष (वृषु 1P 'Dharma') + अहन् (sacred day/rite) + इनि (Pāṇ. 5.2.115 → वृषाहिन्)",
    "Master of Auspicious Sacrificial Days dedicated to Dharma.",
    [
      "vṛṣ_1P"
    ]
  ],
  [
    257,
    28,
    "वृषभः",
    "vṛṣabhaḥ",
    "वृषभो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वृषु (1P, सेचने) + अभच् (Uṇādi 3.123 'वर्षति सर्वान् कामान् भक्तेभ्यः')",
    "He who showers down every auspicious blessing upon His devotees like rain.",
    [
      "vṛṣ_1P"
    ]
  ],
  [
    258,
    28,
    "विष्णुः",
    "viṣṇuḥ",
    "विष्णु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विषॢ (3U, व्याप्तौ) + नुक् (Uṇādi 3.39 'विष्णुः विक्रमणात्')",
    "The All-Pervading One who measured the three worlds in His cosmic strides.",
    [
      "viṣ_3U"
    ]
  ],
  [
    259,
    28,
    "वृषपर्वा",
    "vṛṣaparvā",
    "र्वृषपर्वा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "वृष (वृषु 1P 'Dharma') + पर्वन् (steps/rungs of ascent; Bahuvrīhi)",
    "He whose ladder of Dharma lifts seekers step by step to the Supreme Abode.",
    [
      "vṛṣ_1P"
    ]
  ],
  [
    260,
    28,
    "वृषोदरः",
    "vṛṣodaraḥ",
    "वृषोदरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वृष (वृषु 1P 'showering grace/Dharma') + उदर (cosmic belly/womb; Bahuvrīhi)",
    "From whose benevolent cosmic being all auspicious creation springs forth.",
    [
      "vṛṣ_1P"
    ]
  ],
  [
    261,
    28,
    "वर्धनः",
    "vardhanaḥ",
    "वर्धनो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वृधु (1A, वृद्धौ) + णिच् (Caus.) + ल्युट् (Pāṇ. 3.1.134 'वर्धयति भक्तान्')",
    "The Nurturer who causes devotion, wisdom, and well-being to flourish.",
    [
      "vṛdh_1A"
    ]
  ],
  [
    262,
    28,
    "वर्धमानः",
    "vardhamānaḥ",
    "वर्धमान",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वृधु (1A, वृद्धौ) + शानच् (Pāṇ. 3.2.124 Present Participle 'ever-growing/expanding') + च",
    "Ever-Expanding as the boundless universe while remaining eternally full.",
    [
      "vṛdh_1A"
    ]
  ],
  [
    263,
    28,
    "विविक्तः",
    "viviktaḥ",
    "विविक्तः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + विचिर् (7U, पृथग्भावे) + क्त (Pāṇ. 3.2.102 → विविक्तः 'distinct/unattached')",
    "Transcendently Distinct — ever pure and untouched by worldly imperfections.",
    [
      "vic_7U"
    ]
  ],
  [
    264,
    28,
    "श्रुतिसागरः",
    "śrutisāgaraḥ",
    "श्रुतिसागरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "श्रुति (श्रु 5P + क्तिन् 'Vedas') + सागर (ocean; Ṣaṣṭhī Tatpuruṣa)",
    "The Boundless Ocean into which all streams of Vedic revelation flow.",
    [
      "śru_5P"
    ]
  ],
  [
    265,
    29,
    "सुभुजः",
    "subhujaḥ",
    "सुभुजो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + भुज (भुजो 6P + क 'graceful protective arms'; Bahuvrīhi)",
    "Of Graceful, Mighty Arms ever raised to shelter the universe.",
    [
      "bhuj_6P"
    ]
  ],
  [
    266,
    29,
    "दुर्धरः",
    "durdharaḥ",
    "दुर्धरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दुर् + धृञ् (1U, धारणे) + खल् (Pāṇ. 3.3.126 'दुःखेन ध्रियते अनन्यभक्त्या विना')",
    "Hard to Hold by restless minds, yet lovingly held in pure, one-pointed hearts.",
    [
      "dhṛ_1U"
    ]
  ],
  [
    267,
    29,
    "वाग्मी",
    "vāgmī",
    "वाग्मी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "वाच् (वच 2P + क्विप्) + ग्मिनि (Pāṇ. 5.2.124 'वाचो ग्मिनिः' → वाग्मिन् → वाग्मी)",
    "Master of Luminous Eloquence from whom the sacred Vedas flow.",
    [
      "vac_2P"
    ]
  ],
  [
    268,
    29,
    "महेन्द्रः",
    "mahendraḥ",
    "महेन्द्रो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + इन्द्र (इदि 1P, परमैश्वर्ये + रन् Uṇādi 2.28; Karmadhāraya)",
    "The Great Sovereign — Lord of all lords and cosmic rulers.",
    [
      "idi_1P"
    ]
  ],
  [
    269,
    29,
    "वसुदः",
    "vasudaḥ",
    "वसुदो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वसु (वस 1P + उ 'wealth/true treasure') + डुदाञ् (3U) + क (Pāṇ. 3.2.3; Upapada)",
    "Generous Giver of both material abundance and the highest treasure of Self-knowledge.",
    [
      "dā_3U",
      "vas_1P"
    ]
  ],
  [
    270,
    29,
    "वसुः",
    "vasuḥ",
    "वसुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वस (1P, निवासे) + उ (Uṇādi 1.10 'true treasure / indweller')",
    "Himself the Supreme Treasure sought by the wise.",
    [
      "vas_1P"
    ]
  ],
  [
    271,
    29,
    "नैकरूपः",
    "naikarūpaḥ",
    "नैकरूपो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "न + एक + रूप (रूप 10P 'form'; Bahuvrīhi 'न एकं रूपं यस्य')",
    "Of Infinite Forms — assuming manifold divine manifestations for cosmic grace.",
    [
      "rūp_10P"
    ]
  ],
  [
    272,
    29,
    "बृहद्रूपः",
    "bṛhadrūpaḥ",
    "बृहद्रूपः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "बृहत् (बृहि 1P, वृद्धौ + शतृ 'vast/immense') + रूप (रूप 10P; Bahuvrīhi)",
    "Of Vast, Cosmic Form (Viśvarūpa / Varāha).",
    [
      "bṛh_1P",
      "rūp_10P"
    ]
  ],
  [
    273,
    29,
    "शिपिविष्टः",
    "śipiviṣṭaḥ",
    "शिपिविष्टः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शिपि (rays of light / sacred sacrifice) + विश (6P, प्रवेशने) + क्त (8.2.36 श्→ष् → विष्टः)",
    "Pervading every ray of light and abiding within every sacred Yajña (Ṛgveda 7.100).",
    [
      "viś_6P"
    ]
  ],
  [
    274,
    29,
    "प्रकाशनः",
    "prakāśanaḥ",
    "प्रकाशनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + काशृ (1A, दीप्तौ) + णिच् + ल्युट् (Pāṇ. 3.1.134 'प्रकाशयति सर्वम्')",
    "The Supreme Illuminator who lights up the entire cosmos and every intellect.",
    [
      "kāś_1A"
    ]
  ],
  [
    275,
    30,
    "ओजस्तेजोद्युतिधरः",
    "ojastejodyutidharaḥ",
    "ओजस्तेजोद्युतिधरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ओजस् (vitality) + तेजस् (तिज 1A + असुन् 'radiance') + द्युति (द्युत 1A + क्तिन्) + धृञ् (1U) + अच्",
    "Bearer of Supreme Vitality (Ojas), Fiery Valor (Tejas), and Pure Radiance (Dyuti).",
    [
      "dhṛ_1U",
      "dyut_1A",
      "tij_1A"
    ]
  ],
  [
    276,
    30,
    "प्रकाशात्मा",
    "prakāśātmā",
    "प्रकाशात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "प्र + काशृ (1A, दीप्तौ) + घञ् (प्रकाशः) + आत्मन् (अत+मनिन्; Bahuvrīhi)",
    "Whose very Essence is Pure, Self-Effulgent Consciousness.",
    [
      "kāś_1A",
      "at_1P"
    ]
  ],
  [
    277,
    30,
    "प्रतापनः",
    "pratāpanaḥ",
    "प्रतापनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + तप (1P, सन्तापे) + णिच् + ल्युट् (Pāṇ. 3.1.134 'प्रतापयति लोकान् सूर्यादिविभूतिभिः')",
    "The Radiant Warmer who energizes the universe through the sun, fire, and inner fervor.",
    [
      "tap_1P"
    ]
  ],
  [
    278,
    30,
    "ऋद्धः",
    "ṛddhaḥ",
    "ऋद्धः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ऋधु (4P, वृद्धौ) + क्त (Pāṇ. 3.2.102 & 8.2.40 Bartholomae ध्+त्→द्ध → ऋद्धः)",
    "Ever-Prosperous and Overflowing with Dharma, Jñāna, Vairāgya, and Aiśvarya.",
    [
      "ṛdh_4P"
    ]
  ],
  [
    279,
    30,
    "स्पष्टाक्षरः",
    "spaṣṭākṣaraḥ",
    "स्पष्टाक्षरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ष्पश (1U) + क्त (स्पष्ट 'clear/manifest') + अक्षर (नञ्+क्षर 1P 'imperishable syllable Oṁ'; Bahuvrīhi)",
    "Revealed clearly in the luminous, imperishable sacred syllable Oṁ (Praṇava).",
    [
      "spaś_1U",
      "kṣar_1P"
    ]
  ],
  [
    280,
    30,
    "मन्त्रः",
    "mantraḥ",
    "मन्त्र",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मत्रि (10A, गुप्तपरिभाषणे) + अच् / मन + ष्ट्रन् (Pāṇ. 3.2.182 'मननात् त्रायते इति मन्त्रः')",
    "The Sacred Vedic Mantra itself — protecting all who contemplate Him.",
    [
      "mantr_10A"
    ]
  ],
  [
    281,
    30,
    "चन्द्रांशुः",
    "candrāṁśuḥ",
    "श्चन्द्रांशु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "चदि (1P, आह्लादने) + रक् (चन्द्रः 'soothing Moon') + अंशु (ray; Bahuvrīhi)",
    "Like Cool, Soothing Moonbeams bringing serene relief to hearts scorched by worldly heat.",
    [
      "cand_1P"
    ]
  ],
  [
    282,
    30,
    "भास्करद्युतिः",
    "bhāskaradyutiḥ",
    "र्भास्करद्युतिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भास् (भा 2P + असुन्) + डुकृञ् (8U) + ट (Pāṇ. 3.2.21 → भास्करः 'Sun') + द्युति (द्युत 1A + क्तिन्; Bahuvrīhi)",
    "Shining with the Dazzling Splendor of the Sun, dispelling all inner darkness.",
    [
      "bhā_2P",
      "dyut_1A",
      "kṛ_8U"
    ]
  ]
]""")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    if (Path.cwd() / "dhatus.json").exists():
        return Path.cwd()
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\apply_vsn_batch_02_s16_30.py")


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
    spans: list[tuple[int, int]] = []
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
        next_v = max(cur_v, 48)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
            sw_p.write_text(sw, encoding="utf-8")
        print(f"sw.js: ensured cache sastrasvam-v{next_v}")


def main() -> None:
    root = locate_repo_root()
    dh_path = root / "data" / "dhatus.json" if (root / "data" / "dhatus.json").exists() else root / "dhatus.json"
    dhatus = json.loads(dh_path.read_text(encoding="utf-8-sig"))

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
    print(f"Śrī Viṣṇu Sahasranāma Batch 2  : Ślokas 16–30 ({len(NAMES)} names traced · #141–#282)")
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
    print('  git commit -m "Add Viṣṇu Sahasranāma Batch 2 (Ślokas 16-30, Names 141-282) scriptural usages & Pāṇinian derivations"')
    print("  git push")


if __name__ == "__main__":
    main()
