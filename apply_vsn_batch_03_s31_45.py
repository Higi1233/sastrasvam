#!/usr/bin/env python3
r"""
Śāstrasvam — Śrī Viṣṇu Sahasranāma Batch 3 (Ślokas 31–45 · Names 283–425)
=========================================================================
Traces every single word across Ślokas 31–45 of the Śrī Viṣṇu Sahasranāma
Stotram (Mahābhārata · Anuśāsana Parva 149) with its exact:
  • Padaccheda & Declension (Vibhakti / Vacana / Liṅga / Stem)
  • Pāṇinian Derivation (Upasarga + Dhātu + Kṛt/Taddhita/Uṇādi Pratyaya + Samāsa)
  • Translation (harmonized with Ādi Śaṅkara Bhāṣya & Parāśara Bhaṭṭa)

Merges cleanly into `data/dhatus.json` and appends into `data/vsn_morphology.json`:
  • Resolves all 98 distinct Pāṇinian Dhātus safely using candidate roots +
    Gaṇa + Pada + Laṭ 3sg + Artha disambiguation (zero homonym collision).
  • Groups multiple names from the same śloka for a given Dhātu into ONE rich,
    multi-highlighted `Itihāsa (इतिहासः) · Mahābhārata · Śrī Viṣṇu Sahasranāma`
    Scriptural Usage card.
  • Maintains canonical source rank order (Dhātuvṛtti → Śruti → Brahma Sūtra →
    Itihāsa → Purāṇa → Smṛti → Śāstra → Kāvya).
  • Preserves all existing Svara notes and Batch 1–2 entries untouched.
  • Ensures `sw.js` cache is bumped cleanly (`sastrasvam-v49+`).

Safe, non-destructive, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\apply_vsn_batch_03_s31_45.py
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

BATCH_ID = "vsn_batch_03_s31_45"
SHLOKAS: dict[int, str] = {int(k): v for k, v in json.loads(r"""{
  "31": "अमृतांशूद्भवो भानुः शशबिन्दुः सुरेश्वरः । औषधं जगतः सेतुः सत्यधर्मपराक्रमः ॥ ३१ ॥",
  "32": "भूतभव्यभवन्नाथः पवनः पावनोऽनलः । कामहा कामकृत्कान्तः कामः कामप्रदः प्रभुः ॥ ३२ ॥",
  "33": "युगादिकृद्युगावर्तो नैकमायो महाशनः । अदृश्यो व्यक्तरूपश्च सहस्रजिदनन्तजित् ॥ ३३ ॥",
  "34": "इष्टोऽविशिष्टः शिष्टेष्टः शिखण्डी नहुषो वृषः । क्रोधहा क्रोधकृत्कर्ता विश्वबाहुर्महीधरः ॥ ३४ ॥",
  "35": "अच्युतः प्रथितः प्राणः प्राणदो वासवानुजः । अपांनिधिरधिष्ठानमप्रमत्तः प्रतिष्ठितः ॥ ३५ ॥",
  "36": "स्कन्दः स्कन्दधरो धुर्यो वरदो वायुवाहनः । वासुदेवो बृहद्भानुरादिदेवः पुरन्दरः ॥ ३६ ॥",
  "37": "अशोकस्तारणस्तारः शूरः शौरिर्जनेश्वरः । अनुकूलः शतावर्तः पद्मी पद्मनिभेक्षणः ॥ ३७ ॥",
  "38": "पद्मनाभोऽरविन्दाक्षः पद्मगर्भः शरीरभृत् । महर्द्धिरृद्धो वृद्धात्मा महाक्षो गरुडध्वजः ॥ ३८ ॥",
  "39": "अतुलः शरभो भीमः समयज्ञो हविर्हरिः । सर्वलक्षणलक्षण्यो लक्ष्मीवान् समितिञ्जयः ॥ ३९ ॥",
  "40": "विक्षरो रोहितो मार्गो हेतुर्दामोदरः सहः । महीधरो महाभागो वेगवानमिताशनः ॥ ४० ॥",
  "41": "उद्भवः क्षोभणो देवः श्रीगर्भः परमेश्वरः । करणं कारणं कर्ता विकर्ता गहनो गुहः ॥ ४१ ॥",
  "42": "व्यवसायो व्यवस्थानः संस्थानः स्थानदो ध्रुवः । परर्द्धिः परमस्पष्टस्तुष्टः पुष्टः शुभेक्षणः ॥ ४२ ॥",
  "43": "रामो विरामो विरजो मार्गो नेयो नयोऽनयः । वीरः शक्तिमतां श्रेष्ठो धर्मो धर्मविदुत्तमः ॥ ४३ ॥",
  "44": "वैकुण्ठः पुरुषः प्राणः प्राणदः प्रणवः पृथुः । हिरण्यगर्भः शत्रुघ्नो व्याप्तो वायुरधोक्षजः ॥ ४४ ॥",
  "45": "ऋतुः सुदर्शनः कालः परमेष्ठी परिग्रहः । उग्रः संवत्सरो दक्षो विश्रामो विश्वदक्षिणः ॥ ४५ ॥"
}""").items()}
DHATU_SPECS: dict[str, dict] = json.loads(r"""{
  "bhū_1P": {
    "candidates": [
      "भू"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "भवति",
    "hint": "सत्ता"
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
  "bhā_2P": {
    "candidates": [
      "भा"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "भाति",
    "hint": "दीप्त"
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
  "si_5U": {
    "candidates": [
      "षिञ्",
      "सिञ्",
      "सि"
    ],
    "gana": 5,
    "pada": "U",
    "lat": "सिनोति",
    "hint": "बन्धन"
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
  "nāth_1A": {
    "candidates": [
      "नाथृ",
      "नाथ",
      "नाथ्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "नाथते",
    "hint": "याच्ञ"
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
  "kam_1A": {
    "candidates": [
      "कमु",
      "कम",
      "कम्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "कामयते",
    "hint": "कान्तौ"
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
  "aś_9P": {
    "candidates": [
      "अश",
      "अश्"
    ],
    "gana": 9,
    "pada": "P",
    "lat": "अश्नाति",
    "hint": "भोजने"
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
  "añj_7P": {
    "candidates": [
      "अञ्जू",
      "अञ्ज",
      "अञ्ज्"
    ],
    "gana": 7,
    "pada": "P",
    "lat": "अनक्ति",
    "hint": "व्यक्ति"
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
  "ji_1P": {
    "candidates": [
      "जि"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "जयति",
    "hint": "जये"
  },
  "yaj_1U": {
    "candidates": [
      "यज",
      "यज्"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "यजति",
    "hint": "देवपूजा"
  },
  "iṣ_6P": {
    "candidates": [
      "इषु",
      "इष",
      "इष्"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "इच्छति",
    "hint": "इच्छा"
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
  "nah_4U": {
    "candidates": [
      "णह",
      "नह",
      "नह्"
    ],
    "gana": 4,
    "pada": "U",
    "lat": "नह्यति",
    "hint": "बन्धन"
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
  "krudh_4P": {
    "candidates": [
      "क्रुध",
      "क्रुध्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "क्रुध्यति",
    "hint": "कोप"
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
  "prath_1A": {
    "candidates": [
      "प्रथ",
      "प्रथ्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "प्रथते",
    "hint": "प्रख्यान"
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
  "mad_4P": {
    "candidates": [
      "मदी",
      "मद",
      "मद्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "माद्यति",
    "hint": "हर्ष"
  },
  "skand_1P": {
    "candidates": [
      "स्कन्दिर्",
      "स्कन्द",
      "स्कन्द्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "स्कन्दति",
    "hint": "गतिशोषण"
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
  "vā_2P": {
    "candidates": [
      "वा"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "वाति",
    "hint": "गतिगन्धन"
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
  "div_4P": {
    "candidates": [
      "दिवु",
      "दिव",
      "दिव्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "दीव्यति",
    "hint": "क्रीडा"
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
  "dṝ_9P": {
    "candidates": [
      "दॄ",
      "दॄणाति",
      "दृ"
    ],
    "gana": 9,
    "pada": "P",
    "lat": "दृणाति",
    "hint": "विदारण"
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
  "tṝ_1P": {
    "candidates": [
      "तॄ",
      "तृ"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "तरति",
    "hint": "प्लवन"
  },
  "śūr_10A": {
    "candidates": [
      "शूर",
      "शूर्"
    ],
    "gana": 10,
    "pada": "A",
    "lat": "शूरयते",
    "hint": "विक्रान्त"
  },
  "kūl_1P": {
    "candidates": [
      "कूल",
      "कूल्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "कूलति",
    "hint": "आवरणे"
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
  "tul_10P": {
    "candidates": [
      "तुल",
      "तुल्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "तोलयति",
    "hint": "उन्माने"
  },
  "bhī_3P": {
    "candidates": [
      "ञिभी",
      "भी"
    ],
    "gana": 3,
    "pada": "P",
    "lat": "बिभेति",
    "hint": "भये"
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
  "jñā_9P": {
    "candidates": [
      "ज्ञा"
    ],
    "gana": 9,
    "pada": "P",
    "lat": "जानाति",
    "hint": "अवबोध"
  },
  "hu_3P": {
    "candidates": [
      "हु"
    ],
    "gana": 3,
    "pada": "P",
    "lat": "जुहोति",
    "hint": "दानादन"
  },
  "hṛ_1U": {
    "candidates": [
      "हृञ्",
      "हृ"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "हरति",
    "hint": "हरण"
  },
  "lakṣ_10P": {
    "candidates": [
      "लक्ष",
      "लक्ष्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "लक्षयति",
    "hint": "दर्शनाङ्कन"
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
  "mṛg_10A": {
    "candidates": [
      "मृग",
      "मृग्"
    ],
    "gana": 10,
    "pada": "A",
    "lat": "मृगयते",
    "hint": "अन्वेषण"
  },
  "hi_5P": {
    "candidates": [
      "हि"
    ],
    "gana": 5,
    "pada": "P",
    "lat": "हिनोति",
    "hint": "गतौ"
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
  "bhaj_1U": {
    "candidates": [
      "भज",
      "भज्"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "भजति",
    "hint": "सेवा"
  },
  "vij_6A": {
    "candidates": [
      "ओविजी",
      "विजी",
      "विज"
    ],
    "gana": 6,
    "pada": "A",
    "lat": "विजते",
    "hint": "भयचलन"
  },
  "kṣubh_4P": {
    "candidates": [
      "क्षुभ",
      "क्षुभ्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "क्षुभ्यति",
    "hint": "सञ्चलन"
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
  "gāh_1A": {
    "candidates": [
      "गाहू",
      "गाह",
      "गाह्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "गाहते",
    "hint": "विलोडन"
  },
  "guh_1U": {
    "candidates": [
      "गुहू",
      "गुह",
      "गुह्"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "गूहति",
    "hint": "संवरणे"
  },
  "so_4P": {
    "candidates": [
      "षो",
      "सो"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "स्यति",
    "hint": "अन्तकर्मणि"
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
  "tuṣ_4P": {
    "candidates": [
      "तुष",
      "तुष्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "तुष्यति",
    "hint": "प्रीतौ"
  },
  "puṣ_4P": {
    "candidates": [
      "पुष",
      "पुष्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "पुष्यति",
    "hint": "पुष्टौ"
  },
  "śubh_6P": {
    "candidates": [
      "शुभ",
      "शुभ्"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "शुम्भति",
    "hint": "शोभा"
  },
  "ram_1A": {
    "candidates": [
      "रमु",
      "रम",
      "रम्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "रमते",
    "hint": "क्रीडा"
  },
  "rañj_4U": {
    "candidates": [
      "रञ्ज",
      "रञ्ज्"
    ],
    "gana": 4,
    "pada": "U",
    "lat": "रज्यति",
    "hint": "रागे"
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
  "vī_2P": {
    "candidates": [
      "वी"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "वेति",
    "hint": "गतिव्याप्ति"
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
  "kuṭh_1P": {
    "candidates": [
      "कुठि",
      "कुण्ठ",
      "कुठ"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "कुण्ठति",
    "hint": "प्रतिघाते"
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
  "nu_2P": {
    "candidates": [
      "णु",
      "नु"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "नौति",
    "hint": "स्तुतौ"
  },
  "āp_5P": {
    "candidates": [
      "आपॢ",
      "आप",
      "आप्"
    ],
    "gana": 5,
    "pada": "P",
    "lat": "आप्नोति",
    "hint": "व्याप्त"
  },
  "ṛ_1P": {
    "candidates": [
      "ऋ"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "ऋच्छति",
    "hint": "गतौ"
  },
  "kal_10P": {
    "candidates": [
      "कल",
      "कल्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "कालयति",
    "hint": "क्षेपे"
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
  "uc_4P": {
    "candidates": [
      "उच",
      "उच्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "उच्यति",
    "hint": "समवाये"
  },
  "dakṣ_1A": {
    "candidates": [
      "दक्ष",
      "दक्ष्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "दक्षते",
    "hint": "वृद्ध"
  },
  "śram_4P": {
    "candidates": [
      "श्रमु",
      "श्रम",
      "श्रम्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "श्राम्यति",
    "hint": "तपसि"
  }
}""")
NAMES: list[list] = json.loads(r"""[
  [
    283,
    31,
    "अमृतांशूद्भवः",
    "amṛtāṁśūdbhavaḥ",
    "अमृतांशूद्भवो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अमृत (नञ्+मृङ् 6A+क्त) + अंशु (ray → Moon) + उत् + भू (1P) + अप् (Pāṇ. 3.3.57; Bahuvrīhi)",
    "Source of the Nectar-Rayed Moon (born during the Churning of the Milk Ocean, Kūrma Avatāra).",
    [
      "bhū_1P",
      "mṛ_6A"
    ]
  ],
  [
    284,
    31,
    "भानुः",
    "bhānuḥ",
    "भानुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भा (2P, दीप्तौ) + नु (Uṇādi 3.32 'भाति दीप्यते इति भानुः')",
    "The Self-Effulgent Radiant One shining as the Sun and inner illumination.",
    [
      "bhā_2P"
    ]
  ],
  [
    285,
    31,
    "शशबिन्दुः",
    "śaśabinduḥ",
    "शशबिन्दुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शश (hare-mark) + बिन्दु (spot/Moon; Bahuvrīhi 'nourisher like the cool Moon')",
    "Cool and Nourishing like the Moon — soothing devotees' hearts.",
    []
  ],
  [
    286,
    31,
    "सुरेश्वरः",
    "sureśvaraḥ",
    "सुरेश्वरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सुर (Deva) + ईश (2A, ऐश्वर्ये) + वरच् (Pāṇ. 3.2.175; Ṣaṣṭhī Tatpuruṣa)",
    "Supreme Sovereign of all Devas and bestower of auspicious blessings.",
    [
      "īś_2A"
    ]
  ],
  [
    287,
    31,
    "औषधम्",
    "auṣadham",
    "औषधं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "ओषधि (healing herb) + अण् (Taddhita Pāṇ. 4.3.134/5.4.38 → औषधम्)",
    "The Supreme Spiritual Medicine curing the timeless malady of saṁsāra.",
    []
  ],
  [
    288,
    31,
    "जगतः सेतुः",
    "jagataḥ setuḥ",
    "जगतः सेतुः",
    "Gen. Sg. Neut. (षष्ठी एक.) + Nom. Sg. Masc. (प्रथमा एक.)",
    "जगत् (गमॢ 1P redup.+क्विप्, Gen. जगतः) · षिञ् (5U/9U, बन्धने) + तु (Uṇādi 1.70 → सेतुः 'bridge')",
    "The Sacred Bridge carrying seekers safely across the ocean of worldly existence (Chāndogya 8.4.1).",
    [
      "si_5U",
      "gam_1P"
    ]
  ],
  [
    289,
    31,
    "सत्यधर्मपराक्रमः",
    "satyadharmaparākramaḥ",
    "सत्यधर्मपराक्रमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सत्य (अस 2P+शतृ+यत्) + धर्म (धृञ् 1U+मन्) + परा + क्रमु (1P) + घञ् (Bahuvrīhi)",
    "Whose Truth, Dharma, and Valor are all unfailingly genuine and supreme.",
    [
      "as_2P",
      "dhṛ_1U",
      "kram_1P"
    ]
  ],
  [
    290,
    32,
    "भूतभव्यभवन्नाथः",
    "bhūtabhavyabhavannāthaḥ",
    "भूतभव्यभवन्नाथः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भू (1P) + क्त/यत्/शतृ (भूत·भव्य·भवत्) + नाथृ (1A, याच्ञायाम्/ऐश्वर्ये) + घञ्",
    "Compassionate Sovereign prayed to by all beings of Past, Future, and Present.",
    [
      "nāth_1A",
      "bhū_1P"
    ]
  ],
  [
    291,
    32,
    "पवनः",
    "pavanaḥ",
    "पवनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पूञ् (9U, पवने) + ल्युट् (Pāṇ. 3.1.134/3.3.115 → पवनः 'purifying wind')",
    "The Purifying Cosmic Wind (Vāyu) who moves and sanctifies all worlds (Gītā 10.31).",
    [
      "pū_9U"
    ]
  ],
  [
    292,
    32,
    "पावनः",
    "pāvanaḥ",
    "पावनो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पूञ् (9U) + णिच् (Caus.) + ल्युट् (Pāṇ. 3.1.134, vṛddhi ऊ→आव् → पावनः)",
    "The Supreme Sanctifier — who gives even the wind and sacred rivers their purifying power.",
    [
      "pū_9U"
    ]
  ],
  [
    293,
    32,
    "अनलः",
    "analaḥ",
    "ऽनलः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अन (2P, प्राणने) + अलच् (Uṇādi 'अनं प्राणं लातीति / न अलम् = never limited in grace')",
    "Radiant Cosmic Fire and Sustainer of life-breath whose grace knows no bounds.",
    [
      "an_2P"
    ]
  ],
  [
    294,
    32,
    "कामहा",
    "kāmahā",
    "कामहा",
    "Nom. Sg. Masc. (प्रथमा एक., हन्-stem)",
    "काम (कमु 1A + घञ्) + हन (2P) + क्विप् (Pāṇ. 3.2.87 → हन् → हा)",
    "Gentle Dissolver of binding lower cravings in the hearts of seekers.",
    [
      "kam_1A",
      "han_2P"
    ]
  ],
  [
    295,
    32,
    "कामकृत्",
    "kāmakṛt",
    "कामकृत्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "काम (कमु+घञ्) + डुकृञ् (8U) + क्विप् + तुक् (Pāṇ. 3.2.76 & 6.1.71)",
    "Fulfiller of every noble, sāttvika aspiration of His devotees.",
    [
      "kṛ_8U",
      "kam_1A"
    ]
  ],
  [
    296,
    32,
    "कान्तः",
    "kāntaḥ",
    "कान्तः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कमु (1A, कान्तौ) + क्त (Pāṇ. 3.2.102 & 6.4.15 दीर्घ → कान्तः 'supremely lovely/beloved')",
    "Supremely Beautiful and Beloved — enchanting every heart with divine charm.",
    [
      "kam_1A"
    ]
  ],
  [
    297,
    32,
    "कामः",
    "kāmaḥ",
    "कामः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कमु (1A, कान्तौ) + घञ् (Pāṇ. 3.3.18 'काम्यते मुमुक्षुभिरिति कामः')",
    "The Ultimate Desired Goal cherished by all seekers of Dharma, Artha, Kāma, and Mokṣa.",
    [
      "kam_1A"
    ]
  ],
  [
    298,
    32,
    "कामप्रदः",
    "kāmapradaḥ",
    "कामप्रदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "काम + प्र + डुदाञ् (3U) + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "Generous Bestower of all rightful wishes and spiritual attainments.",
    [
      "dā_3U",
      "kam_1A"
    ]
  ],
  [
    299,
    32,
    "प्रभुः",
    "prabhuḥ",
    "प्रभुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + भू (1P) + डु (Pāṇ. 3.2.180 → प्रभुः)",
    "The Supreme Sovereign excelling all in majesty and grace.",
    [
      "bhū_1P"
    ]
  ],
  [
    300,
    33,
    "युगादिकृत्",
    "yugādikṛt",
    "युगादिकृद्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "युग (युजिर् 7U + घञ् 'cosmic age') + आदि (आ+दा+कि) + डुकृञ् (8U) + क्विप् + तुक्",
    "Ordainer of the Dawn of every Yuga (Kṛta, Tretā, Dvāpara, Kali).",
    [
      "kṛ_8U",
      "yuj_7U",
      "dā_3U"
    ]
  ],
  [
    301,
    33,
    "युगावर्तः",
    "yugāvartaḥ",
    "युगावर्तो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "युग (युजिर्+घञ्) + आङ् + वृतु (1A, वर्तने) + घञ् (Pāṇ. 3.3.18 → आवर्तः)",
    "The Cosmic Wheel-Turner who revolves the four Yugas in unceasing rhythm.",
    [
      "vṛt_1A",
      "yuj_7U"
    ]
  ],
  [
    302,
    33,
    "नैकमायः",
    "naikamāyaḥ",
    "नैकमायो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "न + एक + माया (मा 2P/3A + य; Bahuvrīhi 'wielder of countless wondrous powers')",
    "Master of Manifold Divine Māyā — manifesting countless wondrous forms for cosmic grace.",
    [
      "mā_2P",
      "mā_3A"
    ]
  ],
  [
    303,
    33,
    "महाशनः",
    "mahāśanaḥ",
    "महाशनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् (→ महा) + अश (9P, भोजने) + ल्युट् (Pāṇ. 3.3.115 → अशनम्; Bahuvrīhi)",
    "The Cosmic Dissolver who gracefully absorbs the universe back into Himself at pralaya.",
    [
      "aś_9P"
    ]
  ],
  [
    304,
    33,
    "अदृश्यः",
    "adṛśyaḥ",
    "अदृश्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + दृशिर् (1P, प्रेक्षणे) + क्यप्/ण्यत् (Pāṇ. 3.1.109/124 → दृश्यः)",
    "Imperceptible to physical senses — realized through pure contemplative awareness (Muṇḍaka 1.1.6).",
    [
      "dṛś_1P"
    ]
  ],
  [
    305,
    33,
    "व्यक्तरूपः",
    "vyaktarūpaḥ",
    "व्यक्तरूप",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + अञ्जू (7P, व्यक्तिम्रक्षणकान्तिगतिषु) + क्त (व्यक्त 'clearly manifest') + रूप (रूप 10P) + च",
    "Clearly Manifest in Luminous Divine Form to pure-hearted devotees (and as the cosmos).",
    [
      "añj_7P",
      "rūp_10P"
    ]
  ],
  [
    306,
    33,
    "सहस्रजित्",
    "sahasrajit",
    "सहस्रजिद",
    "Nom. Sg. Masc. (प्रथमा एक., त्-stem)",
    "सहस्र (thousands) + जि (1P, जये) + क्विप् + तुक् (Pāṇ. 3.2.76 & 6.1.71; sandhi सहस्रजित्+अनन्तजित्)",
    "Conqueror of Thousands of adharmic forces effortlessly.",
    [
      "ji_1P"
    ]
  ],
  [
    307,
    33,
    "अनन्तजित्",
    "anantajit",
    "नन्तजित्",
    "Nom. Sg. Masc. (प्रथमा एक., त्-stem)",
    "अनन्त (infinite) + जि (1P, जये) + क्विप् + तुक् (Pāṇ. 3.2.76 & 6.1.71)",
    "Ever-Victorious Infinite One — triumphant in every realm and age.",
    [
      "ji_1P"
    ]
  ],
  [
    308,
    34,
    "इष्टः",
    "iṣṭaḥ",
    "इष्टो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "इषु (6P, इच्छायाम्) + क्त (beloved) / यज (1U, देवपूजायाम्) + क्त (Samprasāraṇa 6.1.15 'worshipped in Yajña')",
    "Supremely Beloved (pure Bliss) and Worshipped through all sacred Yajñas.",
    [
      "iṣ_6P",
      "yaj_1U"
    ]
  ],
  [
    309,
    34,
    "अविशिष्टः",
    "aviśiṣṭaḥ",
    "ऽविशिष्टः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + वि + शिषॢ (7P, विशेषणे) + क्त (also read विशिष्टः 'all-pervading without partiality')",
    "Equally and Impartially Indwelling all beings without favoritism.",
    [
      "śiṣ_7P"
    ]
  ],
  [
    310,
    34,
    "शिष्टेष्टः",
    "śiṣṭeṣṭaḥ",
    "शिष्टेष्टः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शिष्ट (शासु 2P + क्त 'the wise/disciplined') + इष्ट (इषु 6P + क्त 'beloved')",
    "Dearest Beloved of all wise, disciplined sages.",
    [
      "śās_2P",
      "iṣ_6P"
    ]
  ],
  [
    311,
    34,
    "शिखण्डी",
    "śikhaṇḍī",
    "शिखण्डी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "शिखण्ड (peacock-feather crest) + इनि (Pāṇ. 5.2.115 → शिखण्डिन् → शिखण्डी)",
    "Adorned with the graceful Peacock-Feather Crest (Śrī Kṛṣṇa).",
    []
  ],
  [
    312,
    34,
    "नहुषः",
    "nahuṣaḥ",
    "नहुषो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "णह (4U, बन्धने) + उष (Uṇādi 'नह्यति बध्नाति भूतानि मायया इति नहुषः')",
    "He who binds the cosmos together harmoniously through His Māyā.",
    [
      "nah_4U"
    ]
  ],
  [
    313,
    34,
    "वृषः",
    "vṛṣaḥ",
    "वृषः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वृषु (1P, सेचने) + क (Pāṇ. 3.1.135 'वर्षति कामान् / धर्मस्वरूपः')",
    "The Embodiment of Dharma — showering grace like rain.",
    [
      "vṛṣ_1P"
    ]
  ],
  [
    314,
    34,
    "क्रोधहा",
    "krodhahā",
    "क्रोधहा",
    "Nom. Sg. Masc. (प्रथमा एक., हन्-stem)",
    "क्रोध (क्रुध 4P, कोपे + घञ्) + हन (2P) + क्विप् (Pāṇ. 3.2.87 → हा)",
    "Gentle Dispeller of anger from the minds of sincere seekers.",
    [
      "krudh_4P",
      "han_2P"
    ]
  ],
  [
    315,
    34,
    "क्रोधकृत्कर्ता",
    "krodhakṛtkartā",
    "क्रोधकृत्कर्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "क्रोधकृत् (क्रुध+घञ् + डुकृञ्+क्विप् 'wrathful ones') + डुकृञ् (8U) + तृच् ('कर्ता' / कृती 'छेदने')",
    "Subduer of the wrathful and Supreme Creator of the cosmos.",
    [
      "kṛ_8U",
      "krudh_4P"
    ]
  ],
  [
    316,
    34,
    "विश्वबाहुः",
    "viśvabāhuḥ",
    "विश्वबाहु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विश्व (विश 6P + कन्) + बाहु (arm; Bahuvrīhi 'whose protective arms embrace all worlds')",
    "Whose Countless Protective Arms shelter and uphold the entire universe.",
    [
      "viś_6P"
    ]
  ],
  [
    317,
    34,
    "महीधरः",
    "mahīdharaḥ",
    "र्महीधरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मही (Earth) + धृञ् (1U, धारणे) + अच् (Upapada Tatpuruṣa)",
    "The Mighty Upholder of Mother Earth (and worshipped upon sacred hills).",
    [
      "dhṛ_1U"
    ]
  ],
  [
    318,
    35,
    "अच्युतः",
    "acyutaḥ",
    "अच्युतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + च्युङ् (1A, गतौ) + क्त (Pāṇ. 3.2.102 'षड्भावविकारशून्यः')",
    "The Infallible One — untouched by the six worldly modifications of birth and decay.",
    [
      "cyu_1A"
    ]
  ],
  [
    319,
    35,
    "प्रथितः",
    "prathitaḥ",
    "प्रथितः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्रथ (1A, प्रख्याने) + क्त (Pāṇ. 3.2.102 → प्रथितः 'renowned')",
    "Universally Celebrated and Renowned for His wondrous cosmic deeds.",
    [
      "prath_1A"
    ]
  ],
  [
    320,
    35,
    "प्राणः",
    "prāṇaḥ",
    "प्राणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + अन (2P, प्राणने) + घञ् (णत्व Pāṇ. 8.4.19 'प्राणयति प्रजाः')",
    "The Living Breath sustaining every creature (Hiraṇyagarbha).",
    [
      "an_2P"
    ]
  ],
  [
    321,
    35,
    "प्राणदः",
    "prāṇadaḥ",
    "प्राणदो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्राण (प्र+अन+घञ्) + डुदाञ् (3U) + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "Bestower of vital energy and life-breath to all beings.",
    [
      "dā_3U",
      "an_2P"
    ]
  ],
  [
    322,
    35,
    "वासवानुजः",
    "vāsavānujaḥ",
    "वासवानुजः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वासव (Indra) + अनु + जनी (4A) + ड (Pāṇ. 3.2.97 → अनुजः 'younger brother')",
    "Younger Brother of Vāsava (Indra) — incarnate as Śrī Vāmana.",
    [
      "jan_4A"
    ]
  ],
  [
    323,
    35,
    "अपांनिधिः",
    "apāṁnidhiḥ",
    "अपांनिधि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अप् (water, Gen. Pl. अपाम्) + नि + डुधाञ् (3U) + कि (निधिः 'treasury'; Aluk Ṣaṣṭhī Tatpuruṣa)",
    "The Infinite Ocean — supreme reservoir of all cosmic waters (Gītā 10.24).",
    [
      "dhā_3U"
    ]
  ],
  [
    324,
    35,
    "अधिष्ठानम्",
    "adhiṣṭhānam",
    "रधिष्ठानम",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "अधि + ष्ठा (1P, गतिनिवृत्तौ) + ल्युट् (Pāṇ. 3.3.117 & 8.3.65 षत्व → अधिष्ठानम्)",
    "The Supreme Substratum in which all elements and worlds abide.",
    [
      "sthā_1P"
    ]
  ],
  [
    325,
    35,
    "अप्रमत्तः",
    "apramattaḥ",
    "प्रमत्तः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + प्र + मदी (4P, हर्षे) + क्त (Pāṇ. 3.2.102 → प्रमत्तः; sandhi अधिष्ठानम्+अप्रमत्तः)",
    "Ever-Vigilant — unfailingly attentive in dispensing justice and grace.",
    [
      "mad_4P"
    ]
  ],
  [
    326,
    35,
    "प्रतिष्ठितः",
    "pratiṣṭhitaḥ",
    "प्रतिष्ठितः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्रति + ष्ठा (1P) + क्त (Pāṇ. 3.2.102 & 8.3.65 षत्व → प्रतिष्ठितः)",
    "Firmly Established in His own infinite Self-majesty (Chāndogya 7.24.1).",
    [
      "sthā_1P"
    ]
  ],
  [
    327,
    36,
    "स्कन्दः",
    "skandaḥ",
    "स्कन्दः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्कन्दिर् (1P, गतिशोषणयोः) + अच् ('स्कन्दति अमृतरूपेण स्रवति / शोषयति दुष्टान्')",
    "Flowing as divine nectar of grace and drying up all adharma.",
    [
      "skand_1P"
    ]
  ],
  [
    328,
    36,
    "स्कन्दधरः",
    "skandadharaḥ",
    "स्कन्दधरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्कन्द (the righteous path of Dharma) + धृञ् (1U, धारणे) + अच् (Upapada)",
    "Upholder of the righteous path and spiritual discipline.",
    [
      "dhṛ_1U",
      "skand_1P"
    ]
  ],
  [
    329,
    36,
    "धुर्यः",
    "dhuryaḥ",
    "धुर्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "धुर् (cosmic yoke/responsibility) + यत् (Taddhita Pāṇ. 4.4.77 'धुरो यड्ढकौ' → धुर्यः)",
    "Foremost Bearer of the cosmic yoke of creation, sustenance, and liberation.",
    []
  ],
  [
    330,
    36,
    "वरदः",
    "varadaḥ",
    "वरदो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वर (वृञ् 5U + अप् 'boon') + डुदाञ् (3U) + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "The Generous Bestower of every auspicious boon.",
    [
      "dā_3U",
      "vṛ_5U"
    ]
  ],
  [
    331,
    36,
    "वायुवाहनः",
    "vāyuvāhanaḥ",
    "वायुवाहनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वायु (वा 2P, गतिगन्धनयोः + उण्) + वह (1U) + णिच् + ल्युट् (Pāṇ. 3.1.134)",
    "The Sovereign Mover of the seven cosmic winds (Āvaha, Pravaha, etc.).",
    [
      "vā_2P",
      "vah_1U"
    ]
  ],
  [
    332,
    36,
    "वासुदेवः",
    "vāsudevaḥ",
    "वासुदेवो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वसु (वस 1P + उ 'all-indwelling') + अण् (वासु) + देव (दिवु 4P 'क्रीडादीप्तिद्युतिस्तुतिषु' + अच्)",
    "Śrī Vāsudeva — the All-Indwelling, Self-Luminous Supreme Lord (Son of Vasudeva).",
    [
      "vas_1P",
      "div_4P"
    ]
  ],
  [
    333,
    36,
    "बृहद्भानुः",
    "bṛhadbhānuḥ",
    "बृहद्भानु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "बृहत् (बृहि 1P, वृद्धौ + शतृ) + भानु (भा 2P + नु 'radiant ray'; Bahuvrīhi)",
    "Of Vast, Cosmic Effulgence illuminating all worlds through sun, moon, and stars.",
    [
      "bṛh_1P",
      "bhā_2P"
    ]
  ],
  [
    334,
    36,
    "आदिदेवः",
    "ādidevaḥ",
    "रादिदेवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "आदि (आङ्+डुदाञ् 3U+कि) + देव (दिवु 4P + अच्; Karmadhāraya)",
    "The Primordial Deity — first cause and radiant source of all celestial beings.",
    [
      "div_4P",
      "dā_3U"
    ]
  ],
  [
    335,
    36,
    "पुरन्दरः",
    "purandaraḥ",
    "पुरन्दरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुर (citadel of asuras / ego) + दॄ (9P, विदारणे) + खच् (Pāṇ. 3.2.41 'पूःसर्वयोर्दारिसहोः' + मुम् → पुरन्दरः)",
    "Shatterer of the citadels of adharma and ego-illusion.",
    [
      "dṝ_9P"
    ]
  ],
  [
    336,
    37,
    "अशोकः",
    "aśokaḥ",
    "अशोक",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + शुच (1P, शोके) + घञ् (Pāṇ. 3.3.18; कुत्व च्→क् 7.3.52 → शोकः; Bahuvrīhi)",
    "Utterly Free from Sorrow — untouched by grief, delusion, hunger, or decay.",
    [
      "śuc_1P"
    ]
  ],
  [
    337,
    37,
    "तारणः",
    "tāraṇaḥ",
    "स्तारण",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "तॄ (1P, प्लवनतरणयोः) + णिच् (Caus.) + ल्युट् (Pāṇ. 3.1.134 'तारयति संसारसागरात्')",
    "The Compassionate Ferryman who carries devotees across the ocean of saṁsāra.",
    [
      "tṝ_1P"
    ]
  ],
  [
    338,
    37,
    "तारः",
    "tāraḥ",
    "स्तारः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "तॄ (1P, तरणे) + घञ् (Pāṇ. 3.3.18 → तारः 'deliverer / Praṇava Oṁ')",
    "The Liberator from fear of birth and death (and the sacred syllable Oṁ).",
    [
      "tṝ_1P"
    ]
  ],
  [
    339,
    37,
    "शूरः",
    "śūraḥ",
    "शूरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शूर (10A, विक्रान्तौ) + अच् ('शूरयते विक्रमते इति शूरः')",
    "The Fearless Hero of supreme spiritual and martial valor.",
    [
      "śūr_10A"
    ]
  ],
  [
    340,
    37,
    "शौरिः",
    "śauriḥ",
    "शौरि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शूर (grandfather of Śrī Kṛṣṇa) + इञ् (Taddhita Apatya Pāṇ. 4.1.95 'अत इञ्' → शौरिः)",
    "Śauri — illustrious Scion of King Śūra (Śrī Kṛṣṇa).",
    [
      "śūr_10A"
    ]
  ],
  [
    341,
    37,
    "जनेश्वरः",
    "janeśvaraḥ",
    "र्जनेश्वरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "जन (जनी 4A + अच्) + ईश (2A, ऐश्वर्ये) + वरच् (Ṣaṣṭhī Tatpuruṣa)",
    "Sovereign Lord of all living beings.",
    [
      "īś_2A",
      "jan_4A"
    ]
  ],
  [
    342,
    37,
    "अनुकूलः",
    "anukūlaḥ",
    "अनुकूलः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अनु + कूल (कूल 1P, आवरणे 'bank/support' → 'ever favorable, acting in harmony')",
    "Ever-Gracious Friend — abiding as the innermost Self, never contrary to any being.",
    [
      "kūl_1P"
    ]
  ],
  [
    343,
    37,
    "शतावर्तः",
    "śatāvartaḥ",
    "शतावर्तः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शत (hundreds/countless) + आङ् + वृतु (1A, वर्तने) + घञ् (Bahuvrīhi)",
    "Revolving through hundreds of cosmic cycles and Avatāras to protect Dharma.",
    [
      "vṛt_1A"
    ]
  ],
  [
    344,
    37,
    "पद्मी",
    "padmī",
    "पद्मी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "पद्म (lotus) + इनि (Pāṇ. 5.2.115 → पद्मिन् → पद्मी)",
    "Holder of the Sacred Lotus in His gracious hand.",
    []
  ],
  [
    345,
    37,
    "पद्मनिभेक्षणः",
    "padmanibhekṣaṇaḥ",
    "पद्मनिभेक्षणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पद्म + निभ (resembling) + ईक्ष (1A, दर्शने) + ल्युट् (ईक्षणम् 'eye'; Bahuvrīhi)",
    "Whose serene, compassionate Eyes resemble blooming lotuses.",
    [
      "īkṣ_1A"
    ]
  ],
  [
    346,
    38,
    "पद्मनाभः",
    "padmanābhaḥ",
    "पद्मनाभो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पद्म (lotus) + नाभि + समासान्त अच् (Pāṇ. 5.4.75; Bahuvrīhi)",
    "He from whose navel blossoms the lotus supporting all worlds.",
    []
  ],
  [
    347,
    38,
    "अरविन्दाक्षः",
    "aravindākṣaḥ",
    "ऽरविन्दाक्षः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अरविन्द (radiant lotus) + अक्षि (ईक्ष 1A) + समासान्त षच् (Pāṇ. 5.4.113; Bahuvrīhi)",
    "The Lotus-Eyed Lord of radiant, comforting gaze.",
    [
      "īkṣ_1A"
    ]
  ],
  [
    348,
    38,
    "पद्मगर्भः",
    "padmagarbhaḥ",
    "पद्मगर्भः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पद्म (heart-lotus) + गर्भ (interior/center; Bahuvrīhi 'meditated upon inside the heart-lotus')",
    "Enshrined within the sacred lotus of the devotee's heart.",
    []
  ],
  [
    349,
    38,
    "शरीरभृत्",
    "śarīrabhṛt",
    "शरीरभृत्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शरीर (शॄ 9P + ईरन् Uṇādi 4.30) + डुभृञ् (3U, धारणे) + क्विप् + तुक् (Pāṇ. 3.2.76)",
    "Sustainer of all living bodies through vital Prāṇa and nourishment.",
    [
      "bhṛ_3U",
      "śṝ_9P"
    ]
  ],
  [
    350,
    38,
    "महर्द्धिः",
    "maharddhiḥ",
    "महर्द्धि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + ऋद्धि (ऋधु 4P, वृद्धौ + क्तिन्, Bartholomae 8.2.40 ध्+त्→द्ध; Bahuvrīhi)",
    "Of Supreme Spiritual Prosperity and Cosmic Glory.",
    [
      "ṛdh_4P"
    ]
  ],
  [
    351,
    38,
    "ऋद्धः",
    "ṛddhaḥ",
    "रृद्धो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ऋधु (4P, वृद्धौ) + क्त (Pāṇ. 3.2.102 & 8.2.40 → ऋद्धः)",
    "Ever-Full and Expanding as the majesty of the cosmos.",
    [
      "ṛdh_4P"
    ]
  ],
  [
    352,
    38,
    "वृद्धात्मा",
    "vṛddhātmā",
    "वृद्धात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "वृधु (1A, वृद्धौ) + क्त (वृद्ध 'ancient/primordial', 8.2.40) + आत्मन् (अत+मनिन्)",
    "The Most Ancient, Primordial Self existing before time began.",
    [
      "vṛdh_1A",
      "at_1P"
    ]
  ],
  [
    353,
    38,
    "महाक्षः",
    "mahākṣaḥ",
    "महाक्षो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + अक्षि (ईक्ष 1A) + समासान्त षच् (Pāṇ. 5.4.113; Bahuvrīhi)",
    "Of Great, All-Perceiving Eyes (and Master of the cosmic chariot wheels).",
    [
      "īkṣ_1A"
    ]
  ],
  [
    354,
    38,
    "गरुडध्वजः",
    "garuḍadhvajaḥ",
    "गरुडध्वजः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गरुड (Vedic eagle-mount) + ध्वज (banner; Bahuvrīhi)",
    "Bearing the sacred eagle Garuḍa (embodiment of the Vedas) upon His banner.",
    []
  ],
  [
    355,
    39,
    "अतुलः",
    "atulaḥ",
    "अतुलः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + तुल (10P, उन्माने) + अच् (Bahuvrīhi 'नास्ति तुला उपमा यस्य सः')",
    "Incomparable — beyond all earthly comparison or parallel (Gītā 11.43).",
    [
      "tul_10P"
    ]
  ],
  [
    356,
    39,
    "शरभः",
    "śarabhaḥ",
    "शरभो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शर (perishable body, शॄ 9P) + भा (2P, दीप्तौ) + क ('शरेषु शरीरेषु भाति प्रत्यगात्मतया')",
    "Shining forth as the luminous Indwelling Self within every living body.",
    [
      "bhā_2P",
      "śṝ_9P"
    ]
  ],
  [
    357,
    39,
    "भीमः",
    "bhīmaḥ",
    "भीमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ञिभी (3P, भये) + मक् (Uṇādi 1.145 'बिभ्यति अस्मात् लोकाः — Taittirīya 2.8.1')",
    "Awe-Inspiring — out of reverence for whom wind, sun, and cosmic laws stay in order.",
    [
      "bhī_3P"
    ]
  ],
  [
    358,
    39,
    "समयज्ञः",
    "samayajñaḥ",
    "समयज्ञो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "समय (सम्+इण् 2P+अच् 'right season/covenant/impartiality') + ज्ञा (9P) + क (Pāṇ. 3.2.3)",
    "Knower of Every Right Season for creation and grace (and Knower of inner equanimity).",
    [
      "jñā_9P",
      "i_2P"
    ]
  ],
  [
    359,
    39,
    "हविर्हरिः",
    "havirhariḥ",
    "हविर्हरिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "हविस् (हु 3P, दानादनयोः + इसि Uṇādi 2.107 'oblation') + हृञ् (1U, हरणे) + इ (हरिः)",
    "Gracious Receiver of all sacred offerings — and Remover of every sorrow (Hari).",
    [
      "hu_3P",
      "hṛ_1U"
    ]
  ],
  [
    360,
    39,
    "सर्वलक्षणलक्षण्यः",
    "sarvalakṣaṇalakṣaṇyaḥ",
    "सर्वलक्षणलक्षण्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + लक्ष (10P, दर्शनाङ्कनयोः) + ल्युट् (लक्षणम्) + यत् (लक्षण्यः 'known by all valid proofs')",
    "The Supreme Truth directly indicated by all authentic scriptural and intuitive signs.",
    [
      "lakṣ_10P"
    ]
  ],
  [
    361,
    39,
    "लक्ष्मीवान्",
    "lakṣmīvān",
    "लक्ष्मीवान्",
    "Nom. Sg. Masc. (प्रथमा एक., मतुप्-stem)",
    "लक्ष (10P) + ई (लक्ष्मीः Uṇādi 3.160) + मतुप् (Pāṇ. 5.2.94 & 8.2.9 → लक्ष्मीवान्)",
    "Eternally United with Goddess Lakṣmī upon His heart.",
    [
      "lakṣ_10P"
    ]
  ],
  [
    362,
    39,
    "समितिञ्जयः",
    "samitiñjayaḥ",
    "समितिञ्जयः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "समिति (सम्+इण् 2P+क्तिन् 'battle/assembly') + जि (1P, जये) + खच् (Pāṇ. 3.2.46 + मुम्)",
    "Ever-Victorious in every spiritual and cosmic conflict.",
    [
      "ji_1P",
      "i_2P"
    ]
  ],
  [
    363,
    40,
    "विक्षरः",
    "vikṣaraḥ",
    "विक्षरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि (विगतः 'devoid of') + क्षर (1P, सञ्चलने) + अच् (Bahuvrīhi 'विगतः क्षरः नाशः यस्मात्')",
    "Imperishable — utterly untouched by decay, waning, or loss.",
    [
      "kṣar_1P"
    ]
  ],
  [
    364,
    40,
    "रोहितः",
    "rohitaḥ",
    "रोहितो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "रुह (1P, बीजजन्मनि) + इत (radiant rose-gold / Matsya Avatāra 'रोहितो मत्स्यविशेषः')",
    "Radiant Dawn-Hued Lord (and the Divine Fish Matsya saving the Vedas).",
    [
      "ruh_1P"
    ]
  ],
  [
    365,
    40,
    "मार्गः",
    "mārgaḥ",
    "मार्गो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मृग (10A, अन्वेषणे) + घञ् (Pāṇ. 3.3.18 'मृग्यते अन्विष्यते मुमुक्षुभिः इति मार्गः')",
    "The Luminous Path sought and walked by all seekers of liberation.",
    [
      "mṛg_10A"
    ]
  ],
  [
    366,
    40,
    "हेतुः",
    "hetuḥ",
    "हेतु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "हि (5P, गतौ वृद्धौ च) + तुन् (Uṇādi 1.72 → हेतुः 'cause/mover')",
    "The Ultimate Cause — both material and efficient source of the entire universe.",
    [
      "hi_5P"
    ]
  ],
  [
    367,
    40,
    "दामोदरः",
    "dāmodaraḥ",
    "र्दामोदरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दामन् (self-restraint / Yaśodā's loving cord) + उदर (belly/heart; Bahuvrīhi)",
    "Known through serene self-restraint (dama), and lovingly bound by Mother Yaśodā's cord.",
    []
  ],
  [
    368,
    40,
    "सहः",
    "sahaḥ",
    "सहः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "षह (1A, मर्षणे) + अच् ('सहते अभिभवति सर्वान् दोषान् / क्षमते')",
    "All-Forbearing and All-Surpassing in patient strength.",
    [
      "sah_1A"
    ]
  ],
  [
    369,
    40,
    "महीधरः",
    "mahīdharaḥ",
    "महीधरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मही (Earth) + धृञ् (1U, धारणे) + अच् (Upapada Tatpuruṣa)",
    "Upholder of the Earth in the form of majestic mountains and Ādiśeṣa.",
    [
      "dhṛ_1U"
    ]
  ],
  [
    370,
    40,
    "महाभागः",
    "mahābhāgaḥ",
    "महाभागो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + भाग (भज 1U + घञ् 'fortune/divine share'; Bahuvrīhi)",
    "Supremely Fortunate and Glorious — recipient of the highest offerings and love.",
    [
      "bhaj_1U"
    ]
  ],
  [
    371,
    40,
    "वेगवान्",
    "vegavān",
    "वेगवान",
    "Nom. Sg. Masc. (प्रथमा एक., मतुप्-stem)",
    "ओविजी (6A, भयचलनयोः) + घञ् (वेगः 'swiftness', कुत्व ज्→ग् 7.3.52) + मतुप् (5.2.94)",
    "Swifter than Mind — arriving instantaneously wherever a devotee calls (Īśāvāsya 4).",
    [
      "vij_6A"
    ]
  ],
  [
    372,
    40,
    "अमिताशनः",
    "amitāśanaḥ",
    "मिताशनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + मा (2P/3A) + क्त (अमित 'boundless') + अश (9P, भोजने) + ल्युट् (sandhi वेगवान्+अमिताशनः)",
    "Of Boundless Cosmic Absorption — peacefully drawing the cosmos back at pralaya.",
    [
      "aś_9P",
      "mā_2P"
    ]
  ],
  [
    373,
    41,
    "उद्भवः",
    "udbhavaḥ",
    "उद्भवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "उत् + भू (1P, सत्तायाम्) + अप् (Pāṇ. 3.3.57 'उत्कृष्टं भवनम् / संसारोद्भवहेतुः')",
    "Transcendent Origin of the cosmos, Himself above mundane birth.",
    [
      "bhū_1P"
    ]
  ],
  [
    374,
    41,
    "क्षोभणः",
    "kṣobhaṇaḥ",
    "क्षोभणो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "क्षुभ (4P/9P, सञ्चलने) + णिच् + ल्युट् (Pāṇ. 3.1.134 'क्षोभयति प्रकृतिं सर्गकाले')",
    "The Cosmic Awakener who gently stirs Prakṛti and Puruṣa into creation.",
    [
      "kṣubh_4P"
    ]
  ],
  [
    375,
    41,
    "देवः",
    "devaḥ",
    "देवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दिवु (4P, क्रीडाविजिगीषाव्यवहारद्युतिस्तुतिषु) + अच् (→ देवः 'radiant playful Lord')",
    "The Luminous, Playful Divine Being shining in every heart.",
    [
      "div_4P"
    ]
  ],
  [
    376,
    41,
    "श्रीगर्भः",
    "śrīgarbhaḥ",
    "श्रीगर्भः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "श्री (श्रिञ् 1U + क्विप् 'glory/prosperity') + गर्भ (interior; Bahuvrīhi)",
    "Holding all auspicious glory and abundance within His own being.",
    [
      "śri_1U"
    ]
  ],
  [
    377,
    41,
    "परमेश्वरः",
    "parameśvaraḥ",
    "परमेश्वरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "परम + ईश (2A, ऐश्वर्ये) + वरच् (Karmadhāraya)",
    "The Supreme Sovereign Lord above all rulers.",
    [
      "īś_2A"
    ]
  ],
  [
    378,
    41,
    "करणम्",
    "karaṇam",
    "करणं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "डुकृञ् (8U, करणे) + ल्युट् (Pāṇ. 3.3.117 'साधकतमं करणम्')",
    "The Supreme Instrument through which the entire cosmos is fashioned.",
    [
      "kṛ_8U"
    ]
  ],
  [
    379,
    41,
    "कारणम्",
    "kāraṇam",
    "कारणं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "डुकृञ् (8U) + णिच् + ल्युट् (Pāṇ. 3.3.115 'कारयतीति कारणम्')",
    "The Primal Cause — both material and efficient ground of all existence.",
    [
      "kṛ_8U"
    ]
  ],
  [
    380,
    41,
    "कर्ता",
    "kartā",
    "कर्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "डुकृञ् (8U, करणे) + तृच् (Pāṇ. 3.1.133 → कर्तृ → कर्ता)",
    "The Independent Creator acting freely without external compulsion.",
    [
      "kṛ_8U"
    ]
  ],
  [
    381,
    41,
    "विकर्ता",
    "vikartā",
    "विकर्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "वि + डुकृञ् (8U) + तृच् (Pāṇ. 3.1.133 'विचित्रं विश्वं करोतीति विकर्ता')",
    "The Wondrous Artisan fashioning the infinite variety of the universe.",
    [
      "kṛ_8U"
    ]
  ],
  [
    382,
    41,
    "गहनः",
    "gahanaḥ",
    "गहनो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गाहू (1A, विलोडने 'depth') + युच्/अन (deep, unfathomable)",
    "Unfathomably Deep — whose true nature, power, and compassion exceed finite reach.",
    [
      "gāh_1A"
    ]
  ],
  [
    383,
    41,
    "गुहः",
    "guhaḥ",
    "गुहः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गुहू (1U, संवरणे) + क (Pāṇ. 3.1.135 'गूहति स्वस्वरूपं मायया / गुहायां हृदये वसति')",
    "Abiding quietly within the secret cave of the heart (and veiled from ego).",
    [
      "guh_1U"
    ]
  ],
  [
    384,
    42,
    "व्यवसायः",
    "vyavasāyaḥ",
    "व्यवसायो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + अव + षो (4P, अन्तकर्मणि) + घञ् (Pāṇ. 3.3.18 → व्यवसायः 'resolute wisdom')",
    "Pure Resolute Determination and Unwavering Awareness.",
    [
      "so_4P"
    ]
  ],
  [
    385,
    42,
    "व्यवस्थानः",
    "vyavasthānaḥ",
    "व्यवस्थानः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + अव + ष्ठा (1P, गतिनिवृत्तौ) + ल्युट् (Pāṇ. 3.3.115 'cosmic order/arrangement')",
    "The Architect of Cosmic Order keeping planets, seasons, and Dharma in harmony.",
    [
      "sthā_1P"
    ]
  ],
  [
    386,
    42,
    "संस्थानः",
    "saṁsthānaḥ",
    "संस्थानः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम् + ष्ठा (1P) + ल्युट् (Pāṇ. 3.3.117 'ultimate resting place')",
    "The Final Resting Place wherein all beings repose in peace.",
    [
      "sthā_1P"
    ]
  ],
  [
    387,
    42,
    "स्थानदः",
    "sthānadaḥ",
    "स्थानदो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्थान (ष्ठा 1P + ल्युट्) + डुदाञ् (3U) + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "Bestower of exalted spiritual stations (as He granted Dhruva the eternal pole-star).",
    [
      "sthā_1P",
      "dā_3U"
    ]
  ],
  [
    388,
    42,
    "ध्रुवः",
    "dhruvaḥ",
    "ध्रुवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ध्रु (6P, गतिस्थैर्ययोः) + क (Pāṇ. 3.1.135 → ध्रुवः 'immutable')",
    "Immutable and Unshakeable — remaining steady forever.",
    [
      "dhru_6P"
    ]
  ],
  [
    389,
    42,
    "परर्द्धिः",
    "pararddhiḥ",
    "परर्द्धिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पर (supreme) + ऋद्धि (ऋधु 4P + क्तिन्, 8.2.40; Bahuvrīhi)",
    "Endowed with Supreme Spiritual Grandeur and Perfection.",
    [
      "ṛdh_4P"
    ]
  ],
  [
    390,
    42,
    "परमस्पष्टः",
    "paramaspaṣṭaḥ",
    "परमस्पष्ट",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "परम + ष्पश (1U) + क्त (स्पष्ट 'crystal-clear / self-evident')",
    "Supremely Clear and Self-Luminous — needing no outside light to reveal Him.",
    [
      "spaś_1U"
    ]
  ],
  [
    391,
    42,
    "तुष्टः",
    "tuṣṭaḥ",
    "स्तुष्टः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "तुष (4P, प्रीतौ) + क्त (Pāṇ. 3.2.102 → तुष्टः 'ever-contented')",
    "Eternally Contented in His own infinite Bliss (and easily pleased by simple love).",
    [
      "tuṣ_4P"
    ]
  ],
  [
    392,
    42,
    "पुष्टः",
    "puṣṭaḥ",
    "पुष्टः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुष (4P, पुष्टौ) + क्त (Pāṇ. 3.2.102 → पुष्टः 'complete/full')",
    "Eternally Complete and Overflowing — lacking nothing in any respect.",
    [
      "puṣ_4P"
    ]
  ],
  [
    393,
    42,
    "शुभेक्षणः",
    "śubhekṣaṇaḥ",
    "शुभेक्षणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शुभ (शुभ 6P, शोभायाम् + क) + ईक्ष (1A, दर्शने) + ल्युट् (ईक्षणम्; Bahuvrīhi)",
    "Whose Auspicious Glance immediately bestows serenity, wisdom, and liberation.",
    [
      "īkṣ_1A",
      "śubh_6P"
    ]
  ],
  [
    394,
    43,
    "रामः",
    "rāmaḥ",
    "रामो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "रमु (1A, क्रीडायाम्) + घञ् (Pāṇ. 3.3.18 'रमन्ते योगिनोऽनन्ते सत्यानन्दे चिदात्मनि — इति रामः')",
    "Śrī Rāma — the Infinite Bliss in whom yogīs delight and the ideal embodiment of Dharma.",
    [
      "ram_1A"
    ]
  ],
  [
    395,
    43,
    "विरामः",
    "virāmaḥ",
    "विरामो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + रमु (1A, उपरमे) + घञ् (Pāṇ. 3.3.18 → विरामः 'ultimate repose')",
    "The Supreme Repose where all wandering, sorrow, and cosmic cycles find peace.",
    [
      "ram_1A"
    ]
  ],
  [
    396,
    43,
    "विरजः",
    "virajaḥ",
    "विरजो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + रञ्ज (4U, रागे) + असुन् (रजस् 'passion/dust' → विरजः 'spotless'; variant विरतः वि+रमु+क्त)",
    "Completely Free from Passion and Blemish (or utterly detached from worldly cravings).",
    [
      "rañj_4U",
      "ram_1A"
    ]
  ],
  [
    397,
    43,
    "मार्गः",
    "mārgaḥ",
    "मार्गो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मृग (10A, अन्वेषणे) + घञ् (Pāṇ. 3.3.18 'सत्यं ज्ञानमनन्तं मार्गः')",
    "The True Royal Road to immortality (Śvetāśvatara 3.8 'नान्यः पन्था विद्यतेऽयनाय').",
    [
      "mṛg_10A"
    ]
  ],
  [
    398,
    43,
    "नेयः",
    "neyaḥ",
    "नेयो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "णीञ् (1U, प्रापणे) + यत् (Pāṇ. 3.1.97 & 6.4.65 → नेयः 'to be attained / lovingly led')",
    "Attained by pure souls — and affectionately led by the devotion of His bhaktas.",
    [
      "nī_1U"
    ]
  ],
  [
    399,
    43,
    "नयः",
    "nayaḥ",
    "नयो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "णीञ् (1U, प्रापणे) + अच् (Pāṇ. 3.3.56 → नयः 'wise leadership/guidance')",
    "The Supreme Guide who leads seekers smoothly from darkness to Light.",
    [
      "nī_1U"
    ]
  ],
  [
    400,
    43,
    "अनयः",
    "anayaḥ",
    "ऽनयः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + णीञ् (1U) + अच् (Bahuvrīhi 'नास्ति नेता यस्य सः — guided by none above Him')",
    "Self-Sovereign — having no superior ruler or controller above Him.",
    [
      "nī_1U"
    ]
  ],
  [
    401,
    43,
    "वीरः",
    "vīraḥ",
    "वीरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वी (2P, गतिव्याप्तिप्रजनकान्त्यसनखादनेषु) + रक् (Uṇādi 2.13 → वीरः 'heroic')",
    "The Supremely Valiant Hero of boundless spiritual courage.",
    [
      "vī_2P"
    ]
  ],
  [
    402,
    43,
    "शक्तिमतां श्रेष्ठः",
    "śaktimatāṁ śreṣṭhaḥ",
    "शक्तिमतां श्रेष्ठो",
    "Gen. Pl. Masc. (षष्ठी बहु.) + Nom. Sg. Masc. (प्रथमा एक.)",
    "शक्ति (शकॢ 5P + क्तिन्) + मतुप् (शक्तिमत्, Gen. Pl. शक्तिमताम्) · श्रेष्ठः (प्रशस्य+इष्ठन् 5.3.60)",
    "Foremost and Most Glorious among all beings endowed with power.",
    [
      "śak_5P"
    ]
  ],
  [
    403,
    43,
    "धर्मः",
    "dharmaḥ",
    "धर्मो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "धृञ् (1U, धारणे) + मन् (Uṇādi 1.137 'धारयति सर्वभूतानि इति धर्मः')",
    "Dharma Itself — the sustaining moral and spiritual harmony of the cosmos.",
    [
      "dhṛ_1U"
    ]
  ],
  [
    404,
    43,
    "धर्मविदुत्तमः",
    "dharmaviduttamaḥ",
    "धर्मविदुत्तमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "धर्म (धृञ्+मन्) + विद (2P) + क्विप् (धर्मविद्) + उत्तमः (उत्+तमप्)",
    "Supreme among all knowers and teachers of Dharma.",
    [
      "vid_2P",
      "dhṛ_1U"
    ]
  ],
  [
    405,
    44,
    "वैकुण्ठः",
    "vaikuṇṭhaḥ",
    "वैकुण्ठः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + कुठि (1P, प्रतिघाते 'विकुण्ठ = uniter/unobstructed') + अण् (Taddhita → वैकुण्ठः)",
    "Śrī Vaikuṇṭha — Uniter of the five elements and Lord of the unobstructed Supreme Abode.",
    [
      "kuṭh_1P"
    ]
  ],
  [
    406,
    44,
    "पुरुषः",
    "puruṣaḥ",
    "पुरुषः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पृ (3P, पूरणे) + कुषन् / पुरि + शीङ् (2A) + ड ('पूर्वमेव असत् सर्वम् — existing prior to all')",
    "The Primordial Cosmic Person existing before all creation.",
    [
      "pṛ_3P",
      "śī_2A"
    ]
  ],
  [
    407,
    44,
    "प्राणः",
    "prāṇaḥ",
    "प्राणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + अन (2P, प्राणने) + घञ् (णत्व Pāṇ. 8.4.19)",
    "The Vital Life-Force animating every living being.",
    [
      "an_2P"
    ]
  ],
  [
    408,
    44,
    "प्राणदः",
    "prāṇadaḥ",
    "प्राणदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्राण (प्र+अन+घञ्) + डुदाञ् (3U) + क (Pāṇ. 3.2.3; Upapada)",
    "Bestower of life-energy, vigor, and renewal to all beings.",
    [
      "dā_3U",
      "an_2P"
    ]
  ],
  [
    409,
    44,
    "प्रणवः",
    "praṇavaḥ",
    "प्रणवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + णु (2P, स्तुतौ) + अप् (Pāṇ. 3.3.57 & 8.4.14 णत्व → प्रणवः 'sacred Oṁ')",
    "Praṇava (Oṁ) — the primordial sacred resonance through which the Vedas praise Brahman.",
    [
      "nu_2P"
    ]
  ],
  [
    410,
    44,
    "पृथुः",
    "pṛthuḥ",
    "पृथुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्रथ (1A, प्रख्याने) + कु (Uṇādi 1.28 Samprasāraṇa प्र→पृ → पृथुः 'vast/King Pṛthu')",
    "Boundlessly Vast — expanding as the cosmos and incarnate as the righteous King Pṛthu.",
    [
      "prath_1A"
    ]
  ],
  [
    411,
    44,
    "हिरण्यगर्भः",
    "hiraṇyagarbhaḥ",
    "हिरण्यगर्भः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "हिरण्य (golden/effulgent) + गर्भ (source/womb; Bahuvrīhi)",
    "The Golden Cosmic Source from whom the luminous universe unfolds.",
    []
  ],
  [
    412,
    44,
    "शत्रुघ्नः",
    "śatrughnaḥ",
    "शत्रुघ्नो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शत्रु (foe) + हन (2P, हिंसायाम्) + टक् (Pāṇ. 3.2.52 'लक्षणे जायापत्योष्टक्' / हन→घ्न)",
    "Vanquisher of internal and external enemies of Dharma.",
    [
      "han_2P"
    ]
  ],
  [
    413,
    44,
    "व्याप्तः",
    "vyāptaḥ",
    "व्याप्तो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + आपॢ (5P, व्याप्तौ) + क्त (Pāṇ. 3.2.102 → व्याप्तः 'all-pervading')",
    "All-Pervading — saturating every effect seamlessly as its indwelling Cause.",
    [
      "āp_5P"
    ]
  ],
  [
    414,
    44,
    "वायुः",
    "vāyuḥ",
    "वायु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वा (2P, गतिगन्धनयोः) + उण् (Uṇādi 1.1 → वायुः 'life-giving wind')",
    "The Sustaining Wind — ever-present, subtle, and free.",
    [
      "vā_2P"
    ]
  ],
  [
    415,
    44,
    "अधोक्षजः",
    "adhokṣajaḥ",
    "रधोक्षजः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अधः (downward) + अक्षि (ईक्ष 1A 'senses') + जनी (4A) + ड ('beyond outward senses; never diminished')",
    "Adhokṣaja — transcending outward-facing senses and never diminishing in fullness.",
    [
      "īkṣ_1A",
      "jan_4A"
    ]
  ],
  [
    416,
    45,
    "ऋतुः",
    "ṛtuḥ",
    "ऋतुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ऋ (1P/3P, गतौ) + तु (Uṇādi 1.72 → ऋतुः 'season/orderly cycle')",
    "The Seasons — manifesting the beauty and cadence of cosmic Time.",
    [
      "ṛ_1P"
    ]
  ],
  [
    417,
    45,
    "सुदर्शनः",
    "sudarśanaḥ",
    "सुदर्शनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + दृशिर् (1P, प्रेक्षणे) + ल्युट् (Pāṇ. 3.3.115 'whose vision grants liberation')",
    "Of Auspicious, Liberating Vision — and wielder of the radiant Sudarśana discus.",
    [
      "dṛś_1P"
    ]
  ],
  [
    418,
    45,
    "कालः",
    "kālaḥ",
    "कालः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कल (10P, क्षेपे/सङ्ख्याने) + घञ् (Pāṇ. 3.3.18 'कलयति गणयति सर्वमिति कालः')",
    "Cosmic Time — measuring and harmonizing all epochs (Gītā 10.30).",
    [
      "kal_10P"
    ]
  ],
  [
    419,
    45,
    "परमेष्ठी",
    "parameṣṭhī",
    "परमेष्ठी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "परमे (Loc. Sg. 'in the supreme heart-ether') + ष्ठा (1P) + इनि (Aluk Loc. & षत्व 8.3.97)",
    "Abiding in the Supreme Ether of the heart and in His own highest majesty.",
    [
      "sthā_1P"
    ]
  ],
  [
    420,
    45,
    "परिग्रहः",
    "parigrahaḥ",
    "परिग्रहः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "परि + ग्रह (9U, उपादाने) + अप् (Pāṇ. 3.3.58 'परिगृह्यते शरणागतैः / परिगृह्णाति पत्रं पुष्पम्')",
    "Graciously Accessible — lovingly accepting even a leaf, flower, or drop of water (Gītā 9.26).",
    [
      "grah_9U"
    ]
  ],
  [
    421,
    45,
    "उग्रः",
    "ugraḥ",
    "उग्रः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "उच (4P, समवाये) + रक् (Uṇādi 2.28 च्→ग् → उग्रः 'awe-inspiring/mighty')",
    "Awe-Inspiring Guardian of cosmic law before whom chaos retreats.",
    [
      "uc_4P"
    ]
  ],
  [
    422,
    45,
    "संवत्सरः",
    "saṁvatsaraḥ",
    "संवत्सरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम् + वस (1P, निवासे) + सरन् (Uṇādi 3.72 'संवसन्ति भूतानि अस्मिन्')",
    "The Cosmic Year in whom all living beings dwell.",
    [
      "vas_1P"
    ]
  ],
  [
    423,
    45,
    "दक्षः",
    "dakṣaḥ",
    "दक्षो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दक्ष (1A, वृद्धौ शीघ्रार्थे च) + अच् ('दक्षते शीघ्रं निष्पादयति सर्वकार्यम्')",
    "Supremely Skilful and Swift in accomplishing the cosmic welfare effortlessly.",
    [
      "dakṣ_1A"
    ]
  ],
  [
    424,
    45,
    "विश्रामः",
    "viśrāmaḥ",
    "विश्रामो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + श्रमु (4P, तपसि खेदे च) + घञ् (Pāṇ. 3.3.18 & 7.3.34 → विश्रामः)",
    "The Serene Haven of Rest for all weary souls seeking peace from saṁsāra.",
    [
      "śram_4P"
    ]
  ],
  [
    425,
    45,
    "विश्वदक्षिणः",
    "viśvadakṣiṇaḥ",
    "विश्वदक्षिणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विश्व (विश 6P + कन्) + दक्ष (1A) + इनच् (दक्षिणः 'most skilled & generous')",
    "Most Skilful and Generous in the entire universe — surpassing all in benevolence.",
    [
      "dakṣ_1A",
      "viś_6P"
    ]
  ]
]""")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    if (Path.cwd() / "dhatus.json").exists():
        return Path.cwd()
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\apply_vsn_batch_03_s31_45.py")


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
        next_v = max(cur_v, 49)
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
    print(f"Śrī Viṣṇu Sahasranāma Batch 3  : Ślokas 31–45 ({len(NAMES)} names traced · #283–#425)")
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
    print('  git commit -m "Add Viṣṇu Sahasranāma Batch 3 (Ślokas 31-45, Names 283-425) scriptural usages & Pāṇinian derivations"')
    print("  git push")


if __name__ == "__main__":
    main()
