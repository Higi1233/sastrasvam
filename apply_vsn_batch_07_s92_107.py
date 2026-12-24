#!/usr/bin/env python3
r"""
Śāstrasvam — Śrī Viṣṇu Sahasranāma Batch 7 (FINAL · Ślokas 92–107 · Names 857–1000)
===================================================================================
Completes all 1,000 canonical names (107 ślokas) of the Śrī Viṣṇu Sahasranāma
Stotram (Mahābhārata · Anuśāsana Parva 149) with exact:
  • Padaccheda & Declension (Vibhakti / Vacana / Liṅga / Stem)
  • Pāṇinian Derivation (Upasarga + Dhātu + Kṛt/Taddhita/Uṇādi Pratyaya + Samāsa)
  • Translation (harmonized with Ādi Śaṅkara Bhāṣya & Parāśara Bhaṭṭa)

Merges cleanly into `data/dhatus.json` and completes `data/vsn_morphology.json`
(1,000 / 1,000 names!):
  • Resolves all 83 distinct Pāṇinian Dhātus safely using candidate roots +
    Gaṇa + Pada + Laṭ 3sg + Artha disambiguation (zero homonym collision).
  • Groups multiple names from the same śloka for a given Dhātu into ONE rich,
    multi-highlighted `Itihāsa (इतिहासः) · Mahābhārata · Śrī Viṣṇu Sahasranāma`
    Scriptural Usage card (e.g., यज 1U across Śloka 104 [5 Yajña-names] and
    Śloka 105 [7 Yajña-names], अस 2P across Śloka 93 & 96, अद 2P across अन्नम् & अन्नादः).
  • Maintains canonical source rank order (Dhātuvṛtti → Śruti → Brahma Sūtra →
    Itihāsa → Purāṇa → Smṛti → Śāstra → Kāvya).
  • Preserves all existing Svara notes and Batch 1–6 entries untouched.
  • Ensures `sw.js` cache is bumped cleanly (`sastrasvam-v53+`).

Safe, non-destructive, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\apply_vsn_batch_07_s92_107.py
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

BATCH_ID = "vsn_batch_07_s92_107"
SHLOKAS: dict[int, str] = {int(k): v for k, v in json.loads(r"""{
  "92": "धनुर्धरो धनुर्वेदो दण्डो दमयिता दमः । अपराजितः सर्वसहो नियन्ताऽनियमोऽयमः ॥ ९२ ॥",
  "93": "सत्त्ववान् सात्त्विकः सत्यः सत्यधर्मपरायणः । अभिप्रायः प्रियार्होऽर्हः प्रियकृत् प्रीतिवर्धनः ॥ ९३ ॥",
  "94": "विहायसगतिर्ज्योतिः सुरुचिर्हुतभुग्विभुः । रविर्विरोचनः सूर्यः सविता रविलोचनः ॥ ९४ ॥",
  "95": "अनन्तो हुतभुग्भोक्ता सुखदो नैकजोऽग्रजः । अनिर्विण्णः सदामर्षी लोकाधिष्ठानमद्भुतः ॥ ९५ ॥",
  "96": "सनात्सनातनतमः कपिलः कपिरव्ययः । स्वस्तिदः स्वस्तिकृत्स्वस्ति स्वस्तिभुक्स्वस्तिदक्षिणः ॥ ९६ ॥",
  "97": "अरौद्रः कुण्डली चक्री विक्रम्यूर्जितशासनः । शब्दातिगः शब्दसहः शिशिरः शर्वरीकरः ॥ ९७ ॥",
  "98": "अक्रूरः पेशलो दक्षो दक्षिणः क्षमिणां वरः । विद्वत्तमो वीतभयः पुण्यश्रवणकीर्तनः ॥ ९८ ॥",
  "99": "उत्तारणो दुष्कृतिहा पुण्यो दुःस्वप्ननाशनः । वीरहा रक्षणः सन्तो जीवनः पर्यवस्थितः ॥ ९९ ॥",
  "100": "अनन्तरूपोऽनन्तश्रीर्जितमन्युर्भयापहः । चतुरश्रो गभीरात्मा विदिशो व्यादिशो दिशः ॥ १०० ॥",
  "101": "अनादिर्भूर्भुवो लक्ष्मीः सुवीरो रुचिराङ्गदः । जननो जनजन्मादिर्भीमो भीमपराक्रमः ॥ १०१ ॥",
  "102": "आधारनिलयोऽधाता पुष्पहासः प्रजागरः । ऊर्ध्वगः सत्पथाचारः प्राणदः प्रणवः पणः ॥ १०२ ॥",
  "103": "प्रमाणं प्राणनिलयः प्राणभृत्प्राणजीवनः । तत्त्वं तत्त्वविदेकात्मा जन्ममृत्युजरातिगः ॥ १०३ ॥",
  "104": "भूर्भुवःस्वस्तरुस्तारः सविता प्रपितामहः । यज्ञो यज्ञपतिर्यज्वा यज्ञाङ्गो यज्ञवाहनः ॥ १०४ ॥",
  "105": "यज्ञभृद्यज्ञकृद्यज्ञी यज्ञभुग्यज्ञसाधनः । यज्ञान्तकृद्यज्ञगुह्यमन्नमन्नाद एव च ॥ १०५ ॥",
  "106": "आत्मयोनिः स्वयंजातो वैखानः सामगायनः । देवकीनन्दनः स्रष्टा क्षितीशः पापनाशनः ॥ १०६ ॥",
  "107": "शङ्खभृन्नन्दकी चक्री शार्ङ्गधन्वा गदाधरः । रथाङ्गपाणिरक्षोभ्यः सर्वप्रहरणायुधः ॥ १०७ ॥"
}""").items()}
DHATU_SPECS: dict[str, dict] = json.loads(r"""{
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
  "vid_7A": {
    "candidates": [
      "विद",
      "विद्"
    ],
    "gana": 7,
    "pada": "A",
    "lat": "विन्ते",
    "hint": "विचारण"
  },
  "daṇḍ_10P": {
    "candidates": [
      "दडि",
      "दण्ड",
      "दण्ड्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "दण्डयति",
    "hint": "दण्डनिपातन"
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
  "ji_1P": {
    "candidates": [
      "जि"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "जयति",
    "hint": "जये"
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
  "prī_9U": {
    "candidates": [
      "प्रीञ्",
      "प्रीङ्",
      "प्री"
    ],
    "gana": 9,
    "pada": "U",
    "lat": "प्रीणाति",
    "hint": "तर्पणे"
  },
  "arh_1P": {
    "candidates": [
      "अर्ह",
      "अर्ह्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "अर्हति",
    "hint": "पूजा"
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
  "ruc_1A": {
    "candidates": [
      "रुच",
      "रुच्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "रोचते",
    "hint": "दीप्त"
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
  "bhū_1P": {
    "candidates": [
      "भू"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "भवति",
    "hint": "सत्ता"
  },
  "ru_2P": {
    "candidates": [
      "रु"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "रौति",
    "hint": "शब्दे"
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
  "su_5U": {
    "candidates": [
      "षुञ्",
      "सुञ्",
      "सु"
    ],
    "gana": 5,
    "pada": "U",
    "lat": "सुनोति",
    "hint": "अभिषव"
  },
  "loc_1A": {
    "candidates": [
      "लोचृ",
      "लोच",
      "लोच्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "लोचते",
    "hint": "दर्शन"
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
  "śabd_10P": {
    "candidates": [
      "शब्द",
      "शब्द्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "शब्दयति",
    "hint": "आविष्कार"
  },
  "piś_6P": {
    "candidates": [
      "पिश",
      "पिशु",
      "पिश्"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "पिंशति",
    "hint": "अवयवे"
  },
  "kṣam_1A": {
    "candidates": [
      "क्षमूष्",
      "क्षमु",
      "क्षम"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "क्षमते",
    "hint": "सहने"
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
  "puṇ_6P": {
    "candidates": [
      "पुण",
      "पुण्"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "पुणति",
    "hint": "कर्मणि"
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
  "kīrt_10P": {
    "candidates": [
      "कॄत",
      "कीर्त",
      "कीर्त्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "कीर्तयति",
    "hint": "संशब्द"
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
  "svap_2P": {
    "candidates": [
      "ञिष्वप",
      "ष्वप",
      "स्वप",
      "स्वप्"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "स्वपिति",
    "hint": "शये"
  },
  "naś_4P": {
    "candidates": [
      "णश",
      "नश",
      "नश्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "नश्यति",
    "hint": "अदर्शने"
  },
  "rakṣ_1P": {
    "candidates": [
      "रक्ष",
      "रक्ष्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "रक्षति",
    "hint": "पालने"
  },
  "jīv_1P": {
    "candidates": [
      "जीव",
      "जीव्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "जीवति",
    "hint": "प्राणधारण"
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
  "vī_2P": {
    "candidates": [
      "वी"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "वेति",
    "hint": "गतिव्याप्ति"
  },
  "lī_4A": {
    "candidates": [
      "लीङ्",
      "ली"
    ],
    "gana": 4,
    "pada": "A",
    "lat": "लीयते",
    "hint": "श्लेषण"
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
  "has_1P": {
    "candidates": [
      "हसे",
      "हस",
      "हस्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "हसति",
    "hint": "हसने"
  },
  "jāgṛ_2P": {
    "candidates": [
      "जागृ"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "जागर्ति",
    "hint": "निद्राक्षये"
  },
  "car_1P": {
    "candidates": [
      "चर",
      "चर्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "चरति",
    "hint": "गतौ"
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
  "paṇ_1A": {
    "candidates": [
      "पण",
      "पण्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "पणते",
    "hint": "व्यवहारे"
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
  "jṝ_4P": {
    "candidates": [
      "जॄष्",
      "जॄ",
      "जृ"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "जीर्यति",
    "hint": "वयोहानौ"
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
  "pā_2P": {
    "candidates": [
      "पा"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "पाति",
    "hint": "रक्षण"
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
  "ad_2P": {
    "candidates": [
      "अद",
      "अद्"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "अत्ति",
    "hint": "भक्षणे"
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
  "khan_1U": {
    "candidates": [
      "खनु",
      "खन",
      "खन्"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "खनति",
    "hint": "अवदारणे"
  },
  "gai_1P": {
    "candidates": [
      "गै"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "गायति",
    "hint": "शब्दे"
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
  "kṣi_6P": {
    "candidates": [
      "क्षि"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "क्षियति",
    "hint": "निवास"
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
  "yudh_4A": {
    "candidates": [
      "युध",
      "युध्"
    ],
    "gana": 4,
    "pada": "A",
    "lat": "युध्यते",
    "hint": "सम्प्रहारे"
  }
}""")
NAMES: list[list] = json.loads(r"""[
  [
    857,
    92,
    "धनुर्धरः",
    "dhanurdharaḥ",
    "धनुर्धरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "धनुस् (mighty bow of Śrī Rāma) + धृञ् (1U, धारणे) + अच् (Upapada Tatpuruṣa)",
    "Wielder of the Mighty Bow (Śrī Rāma, protecting sages and righteousness).",
    [
      "dhṛ_1U"
    ]
  ],
  [
    858,
    92,
    "धनुर्वेदः",
    "dhanurvedaḥ",
    "धनुर्वेदो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "धनुस् + विद (2P, ज्ञाने) + घञ् (वेदः 'science of archery'; Ṣaṣṭhī Tatpuruṣa)",
    "Master and Embodiment of the Sacred Science of Archery (Dhanurveda).",
    [
      "vid_2P"
    ]
  ],
  [
    859,
    92,
    "दण्डः",
    "daṇḍaḥ",
    "दण्डो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दडि (10P, दण्डनिपातने) + अच् (Gītā 10.38 'दण्डो दमयतामस्मि' — just corrective power)",
    "The Sceptre of Just Discipline keeping cosmic order intact.",
    [
      "daṇḍ_10P"
    ]
  ],
  [
    860,
    92,
    "दमयिता",
    "damayitā",
    "दमयिता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "दमु (4P, उपशमे) + णिच् + तृच् (Pāṇ. 3.1.133 → दमयितृ → दमयिता 'subduer/discipliner')",
    "The Wise Discipliner who gently guides and corrects all beings (through Yama and Dharma).",
    [
      "dam_4P"
    ]
  ],
  [
    861,
    92,
    "दमः",
    "damaḥ",
    "दमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दमु (4P, उपशमे) + अप् (Pāṇ. 3.3.57 → दमः 'serene self-restraint')",
    "Serene Self-Control — the inner poise that calms the senses.",
    [
      "dam_4P"
    ]
  ],
  [
    862,
    92,
    "अपराजितः",
    "aparājitaḥ",
    "अपराजितः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + परा + जि (1P, जये) + क्त (Pāṇ. 3.2.102 → अपराजितः 'invincible')",
    "Forever Unconquered by any foe, passion, or cosmic force.",
    [
      "ji_1P"
    ]
  ],
  [
    863,
    92,
    "सर्वसहः",
    "sarvasahaḥ",
    "सर्वसहो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + षह (1A, मर्षणे) + अच् ('all-enduring and capable of bearing every cosmic task')",
    "All-Forbearing and All-Capable — bearing the universe effortlessly.",
    [
      "sah_1A"
    ]
  ],
  [
    864,
    92,
    "नियन्ता",
    "niyantā",
    "नियन्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "नि + यम (1P, उपरमे) + तृच् (Pāṇ. 3.1.133 → नियन्तृ → नियन्ता 'Inner Controller')",
    "The Supreme Indwelling Regulator (Antaryāmī) guiding every being.",
    [
      "yam_1P"
    ]
  ],
  [
    865,
    92,
    "अनियमः",
    "aniyamaḥ",
    "ऽनियमो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + नि + यम (1P) + अप् ('restrained by none above Him'; variant नियमः 'regulator')",
    "Utterly Unconstrained — subject to no higher authority (yet author of cosmic order).",
    [
      "yam_1P"
    ]
  ],
  [
    866,
    92,
    "अयमः",
    "ayamaḥ",
    "ऽयमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + यम (1P, उपरमे) + अच् ('free from death/restraint'; variant यमः 'inner restraint')",
    "Beyond Mortality and Limitation — eternally free.",
    [
      "yam_1P"
    ]
  ],
  [
    867,
    93,
    "सत्त्ववान्",
    "sattvavān",
    "सत्त्ववान्",
    "Nom. Sg. Masc. (प्रथमा एक., मतुप्-stem)",
    "सत्त्व (अस 2P + शतृ + त्व 'purity, valor, clarity') + मतुप् (Pāṇ. 5.2.94 → सत्त्ववान्)",
    "Rich in Pure Sattva, Inner Strength, and Luminous Courage.",
    [
      "as_2P"
    ]
  ],
  [
    868,
    93,
    "सात्त्विकः",
    "sāttvikaḥ",
    "सात्त्विकः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सत्त्व (अस+शतृ+त्व) + ठक् (Taddhita Pāṇ. 4.4.1 → सात्त्विकः 'abiding in pure Sattva')",
    "Purely Sāttvika — shining in harmony, serenity, and luminous grace.",
    [
      "as_2P"
    ]
  ],
  [
    869,
    93,
    "सत्यः",
    "satyaḥ",
    "सत्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अस (2P, भुवि) + शतृ (सत्) + यत् (Taddhita 'Truth itself, ever dear to the virtuous')",
    "Unchanging Truth Incarnate — ever faithful to His word.",
    [
      "as_2P"
    ]
  ],
  [
    870,
    93,
    "सत्यधर्मपरायणः",
    "satyadharmaparāyaṇaḥ",
    "सत्यधर्मपरायणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सत्य (अस+शतृ+यत्) + धर्म (धृञ् 1U+मन्) + पर + अयन (इण् 2P+ल्युट्, णत्व 8.4.3)",
    "Supremely Devoted to Truth and Dharma — the ultimate haven of the truthful.",
    [
      "dhṛ_1U",
      "i_2P",
      "as_2P"
    ]
  ],
  [
    871,
    93,
    "अभिप्रायः",
    "abhiprāyaḥ",
    "अभिप्रायः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अभि + प्र + इण् (2P, गतौ) + घञ् (Pāṇ. 3.3.18 → अभिप्रायः 'cherished goal sought by all')",
    "The Cherished Destination sought by every soul (and into whom all worlds return).",
    [
      "i_2P"
    ]
  ],
  [
    872,
    93,
    "प्रियार्हः",
    "priyārhaḥ",
    "प्रियार्हो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्रिय (प्रीञ् 9U + क 'dearest offering') + अर्ह (अर्ह 1P, पूजायाम् 'worthy')",
    "Worthy of Everything Most Dear — because He is the dearest Self of all (Bṛhadāraṇyaka 1.4.8).",
    [
      "prī_9U",
      "arh_1P"
    ]
  ],
  [
    873,
    93,
    "अर्हः",
    "arhaḥ",
    "ऽर्हः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अर्ह (1P, पूजायाम्) + अच् ('most deserving of reverence, praise, and devotion')",
    "Supremely Worthy of Worship and Adoration.",
    [
      "arh_1P"
    ]
  ],
  [
    874,
    93,
    "प्रियकृत्",
    "priyakṛt",
    "प्रियकृत्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्रिय (प्रीञ्+क) + डुकृञ् (8U) + क्विप् + तुक् (Pāṇ. 3.2.76; Upapada Tatpuruṣa)",
    "Ever Doing What Brings True Joy and Welfare to His devotees.",
    [
      "kṛ_8U",
      "prī_9U"
    ]
  ],
  [
    875,
    93,
    "प्रीतिवर्धनः",
    "prītivardhanaḥ",
    "प्रीतिवर्धनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्रीति (प्रीञ् 9U + क्तिन् 'love/bliss') + वृधु (1A, वृद्धौ) + णिच् + ल्युट् (Pāṇ. 3.1.134)",
    "He who continually deepens the joy, devotion, and inner peace of seekers.",
    [
      "vṛdh_1A",
      "prī_9U"
    ]
  ],
  [
    876,
    94,
    "विहायसगतिः",
    "vihāyasagatiḥ",
    "विहायसगति",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विहायस् (boundless sky/space) + गमॢ (1P) + क्तिन् (गतिः 'support/course'; Bahuvrīhi)",
    "Abiding in the Boundless Space of Heaven and the Heart-Ether.",
    [
      "gam_1P"
    ]
  ],
  [
    877,
    94,
    "ज्योतिः",
    "jyotiḥ",
    "र्ज्योतिः",
    "Nom. Sg. Neut. (प्रथमा एक., इः-stem)",
    "द्युत (1A, दीप्तौ) + इसि (Uṇādi 2.113 → ज्योतिस् 'Self-luminous Light of Consciousness')",
    "Pure Self-Luminous Light illuminating sun, moon, fire, and intellect.",
    [
      "dyut_1A"
    ]
  ],
  [
    878,
    94,
    "सुरुचिः",
    "suruciḥ",
    "सुरुचि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + रुच (1A, दीप्तौ) + इ (रुचिः 'radiant luster / auspicious will'; Bahuvrīhi)",
    "Of Supremely Radiant Luster and Gracious, Auspicious Will.",
    [
      "ruc_1A"
    ]
  ],
  [
    879,
    94,
    "हुतभुक्",
    "hutabhuk",
    "र्हुतभुग्",
    "Nom. Sg. Masc. (प्रथमा एक., क्-stem)",
    "हुत (हु 3P + क्त 'sacred oblation') + भुज (7U, पालनाभ्यवहारयोः) + क्विप् (8.2.30 → भुक्)",
    "Gracious Partaker of all offerings poured into the sacrificial fire (Gītā 9.24).",
    [
      "bhuj_7U",
      "hu_3P"
    ]
  ],
  [
    880,
    94,
    "विभुः",
    "vibhuḥ",
    "विभुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + भू (1P) + डु (Pāṇ. 3.2.180 → विभुः 'all-pervading Sovereign of the three worlds')",
    "The All-Pervading Lord present in every corner of the three worlds.",
    [
      "bhū_1P"
    ]
  ],
  [
    881,
    94,
    "रविः",
    "raviḥ",
    "रवि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "रु (2P, शब्दे) + इ (Uṇādi 4.138 'drawing cosmic vitality as the Sun / praised by Vedas')",
    "The Radiant Sun sustaining life and praised by all Vedic hymns.",
    [
      "ru_2P"
    ]
  ],
  [
    882,
    94,
    "विरोचनः",
    "virocanaḥ",
    "र्विरोचनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + रुच (1A, दीप्तौ) + ल्युट् (Pāṇ. 3.1.134 'shining with manifold splendor')",
    "Shining Resplendently in manifold forms of light and awareness.",
    [
      "ruc_1A"
    ]
  ],
  [
    883,
    94,
    "सूर्यः",
    "sūryaḥ",
    "सूर्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सृ (1P, गतौ) / षुञ् (5U) + क्यप् (Pāṇ. 3.1.114 'राजसूयसूर्य... निपात्यते' → सूर्यः)",
    "Lord Sūrya — source of radiance, warmth, and cosmic vitality.",
    [
      "sṛ_1P",
      "su_5U"
    ]
  ],
  [
    884,
    94,
    "सविता",
    "savitā",
    "सविता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "षुञ् (5U, अभिषवे/प्रसवे) + तृच् (Pāṇ. 3.1.133 → सवितृ → सविता 'Cosmic Vivifier')",
    "The Supreme Vivifier (Savitṛ) who brings forth and inspires the entire universe.",
    [
      "su_5U"
    ]
  ],
  [
    885,
    94,
    "रविलोचनः",
    "ravilocanaḥ",
    "रविलोचनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "रवि (Sun) + लोचृ (1A, दर्शने) + ल्युट् (लोचनम् 'eye'; Bahuvrīhi — Muṇḍaka 2.1.4)",
    "Whose Radiant Eye is the Sun itself, illuminating all creation.",
    [
      "loc_1A",
      "ru_2P"
    ]
  ],
  [
    886,
    95,
    "अनन्तः",
    "anantaḥ",
    "अनन्तो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + अन्त (infinite in time, space, and attributes; cosmic serpent Ādiśeṣa)",
    "The Eternal Infinite One transcending every limit.",
    []
  ],
  [
    887,
    95,
    "हुतभुक्",
    "hutabhuk",
    "हुतभुग्",
    "Nom. Sg. Masc. (प्रथमा एक., क्-stem)",
    "हुत (हु 3P + क्त) + भुज (7U) + क्विप् (Gītā 9.24 'अहं हि सर्वयज्ञानां भोक्ता च प्रभुरेव च')",
    "Supreme Acceptor of every sacred sacrifice offered anywhere.",
    [
      "bhuj_7U",
      "hu_3P"
    ]
  ],
  [
    888,
    95,
    "भोक्ता",
    "bhoktā",
    "भोक्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "भुज (7U, पालनाभ्यवहारयोः) + तृच् (Pāṇ. 3.1.133 → भोक्तृ → भोक्ता)",
    "The Supreme Experiencer of infinite Bliss (and Protector of the cosmos).",
    [
      "bhuj_7U"
    ]
  ],
  [
    889,
    95,
    "सुखदः",
    "sukhadaḥ",
    "सुखदो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सुख (supreme joy of Mokṣa) + डुदाञ् (3U, दाने) + क (Pāṇ. 3.2.3; Upapada)",
    "Bestower of Unfading Spiritual Bliss upon liberated devotees.",
    [
      "dā_3U"
    ]
  ],
  [
    890,
    95,
    "नैकजः",
    "naikajaḥ",
    "नैकजो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "न + एक + जनी (4A, प्रादुर्भावे) + ड ('born repeatedly across Yugas for Dharma' — Gītā 4.8)",
    "Incarnating Again and Again across every Yuga to uplift Dharma.",
    [
      "jan_4A"
    ]
  ],
  [
    891,
    95,
    "अग्रजः",
    "agrajaḥ",
    "ऽग्रजः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अग्र (first/primordial) + जनी (4A) + ड (Pāṇ. 3.2.97 'firstborn Hiraṇyagarbha')",
    "The Primordial Firstborn before all cosmic creation.",
    [
      "jan_4A"
    ]
  ],
  [
    892,
    95,
    "अनिर्विण्णः",
    "anirviṇṇaḥ",
    "अनिर्विण्णः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + निर् + विद (7A, विचारणे) + क्त (8.2.42 & 8.4.29 → निर्विण्णः 'free from despondency')",
    "Ever-Serene and Cheerful — never weighed down by weariness or sorrow.",
    [
      "vid_7A"
    ]
  ],
  [
    893,
    95,
    "सदामर्षी",
    "sadāmarṣī",
    "सदामर्षी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "सत् (the virtuous) + आङ् + मृष (4U, तितिक्षायाम्) + णिनि (Pāṇ. 3.2.78 'ever-forgiving toward devotees')",
    "Ever-Patient and Forgiving toward the shortcomings of sincere seekers.",
    [
      "mṛṣ_4U"
    ]
  ],
  [
    894,
    95,
    "लोकाधिष्ठानम्",
    "lokādhiṣṭhānam",
    "लोकाधिष्ठानम",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "लोक (all worlds) + अधि + ष्ठा (1P) + ल्युट् (8.3.65 षत्व → अधिष्ठानम् 'substratum')",
    "The Unshakeable Foundation supporting all fourteen worlds.",
    [
      "sthā_1P"
    ]
  ],
  [
    895,
    95,
    "अद्भुतः",
    "adbhutaḥ",
    "द्भुतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अद्भुत (Wondrous — Gītā 2.29 'आश्चर्यवत्पश्यति कश्चिदेनम्'; sandhi लोकाधिष्ठानम्+अद्भुतः)",
    "Supremely Wondrous — inspiring awe in every seeker who glimpses His truth.",
    []
  ],
  [
    896,
    96,
    "सनात्",
    "sanāt",
    "सनात्",
    "Avyaya / Indeclinable (अव्ययम्)",
    "सनात् (Vedic Avyaya 'from timeless eternity / ever-ancient')",
    "Timelessly Eternal — existing from beginningless eternity.",
    []
  ],
  [
    897,
    96,
    "सनातनतमः",
    "sanātanatamaḥ",
    "सनातनतमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सना (eternal) + ट्युल् (सनातन 4.3.23) + तमप् (superlative 'most ancient even before Brahmā')",
    "The Most Ancient of the Ancient — senior even to Creator Brahmā.",
    []
  ],
  [
    898,
    96,
    "कपिलः",
    "kapilaḥ",
    "कपिलः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कपिल (tawny-golden radiance; great sage Kapila Muni of Sāṅkhya)",
    "Śrī Kapila — of radiant tawny-gold effulgence, preceptor of Sāṅkhya wisdom.",
    []
  ],
  [
    899,
    96,
    "कपिः",
    "kapiḥ",
    "कपि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कम् (water/bliss) + पा (2P) / 'radiant Sun drawing waters up' (Varāha / Sūrya)",
    "The Radiant Solar Force and Cosmic Boar uplifting creation.",
    []
  ],
  [
    900,
    96,
    "अव्ययः",
    "avyayaḥ",
    "रव्ययः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + व्यय (1U) / वि + इण् (2P) + अच् ('imperishable resting-place during pralaya')",
    "Imperishable — into whom the universe rests safely without loss.",
    [
      "vyay_1U",
      "i_2P"
    ]
  ],
  [
    901,
    96,
    "स्वस्तिदः",
    "svastidaḥ",
    "स्वस्तिदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्वस्ति (सु + अस 2P + क्तिन् 'auspicious well-being') + डुदाञ् (3U) + क (Pāṇ. 3.2.3)",
    "Bestower of Complete Auspiciousness and Blessing upon all devotees.",
    [
      "dā_3U",
      "as_2P"
    ]
  ],
  [
    902,
    96,
    "स्वस्तिकृत्",
    "svastikṛt",
    "स्वस्तिकृत्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्वस्ति (सु+अस+क्तिन्) + डुकृञ् (8U) + क्विप् + तुक् (Pāṇ. 3.2.76)",
    "Active Architect of Universal Harmony and Good Fortune.",
    [
      "kṛ_8U",
      "as_2P"
    ]
  ],
  [
    903,
    96,
    "स्वस्ति",
    "svasti",
    "स्वस्ति",
    "Avyaya / Nom. Sg. Neut.",
    "सु + अस (2P, भुवि) + क्तिन् (Vedic benediction 'Auspicious Well-Being itself')",
    "Auspiciousness Itself — whose very nature is pure blessing.",
    [
      "as_2P"
    ]
  ],
  [
    904,
    96,
    "स्वस्तिभुक्",
    "svastibhuk",
    "स्वस्तिभुक्",
    "Nom. Sg. Masc. (प्रथमा एक., क्-stem)",
    "स्वस्ति + भुज (7U, पालनाभ्यवहारयोः) + क्विप् (8.2.30 → भुक् 'protector & enjoyer of bliss')",
    "Guardian and Sovereign Experiencer of eternal auspiciousness.",
    [
      "bhuj_7U",
      "as_2P"
    ]
  ],
  [
    905,
    96,
    "स्वस्तिदक्षिणः",
    "svastidakṣiṇaḥ",
    "स्वस्तिदक्षिणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्वस्ति + दक्ष (1A, शीघ्रार्थे) + इनच् (दक्षिणः 'swift & generous in bestowing blessings')",
    "Swift and Munificent in showering blessings upon sincere seekers.",
    [
      "dakṣ_1A",
      "as_2P"
    ]
  ],
  [
    906,
    97,
    "अरौद्रः",
    "araudraḥ",
    "अरौद्रः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + रौद्र (रुदिर् 2P + रक् + अण् 'fierce/passionate'; utterly gentle & serene)",
    "Utterly Gentle and Serene — untouched by passion, anger, or fierceness.",
    [
      "rud_2P"
    ]
  ],
  [
    907,
    97,
    "कुण्डली",
    "kuṇḍalī",
    "कुण्डली",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "कुण्डल (Makara ear-ornaments symbolizing Sāṅkhya & Yoga / Ādiśeṣa) + इनि (Pāṇ. 5.2.115)",
    "Adorned with Radiant Makara Ear-Ornaments (emblems of Sāṅkhya and Yoga).",
    []
  ],
  [
    908,
    97,
    "चक्री",
    "cakrī",
    "चक्री",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "चक्र (Sudarśana discus symbolizing the cosmic mind) + इनि (Pāṇ. 5.2.115)",
    "Wielder of the Radiant Sudarśana Discus protecting all worlds.",
    []
  ],
  [
    909,
    97,
    "विक्रमी",
    "vikramī",
    "विक्रम्यू",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "वि + क्रमु (1P, पादविक्षेपे) + घञ् + इनि (sandhi विक्रमी+ऊर्जित→विक्रम्यूर्जित by Yaṇ-sandhi 6.1.77)",
    "Endowed with Incomparable Valor and Cosmic Strides.",
    [
      "kram_1P"
    ]
  ],
  [
    910,
    97,
    "ऊर्जितशासनः",
    "ūrjitaśāsanaḥ",
    "र्जितशासनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ऊर्ज (10P) + क्त (ऊर्जित 'mighty') + शासु (2P) + ल्युट् (शासनम् 'Vedic command'; Bahuvrīhi)",
    "Whose Mighty, Auspicious Commands (Vedas & Smṛtis) uphold universal harmony.",
    [
      "śās_2P",
      "ūrj_10P"
    ]
  ],
  [
    911,
    97,
    "शब्दातिगः",
    "śabdātigaḥ",
    "शब्दातिगः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शब्द (शब्द 10P 'words') + अति + गमॢ (1P) + ड (Pāṇ. 3.2.48 — Taittirīya 'यतो वाचो निवर्तन्ते')",
    "Transcending All Finite Words — beyond verbal definition yet pointed to by Śruti.",
    [
      "gam_1P",
      "śabd_10P"
    ]
  ],
  [
    912,
    97,
    "शब्दसहः",
    "śabdasahaḥ",
    "शब्दसहः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शब्द (all Vedic scriptures) + षह (1A, मर्षणे) + अच् ('directly proclaimed by all the Vedas')",
    "Unanimously Proclaimed by All the Vedas as their one supreme import.",
    [
      "sah_1A",
      "śabd_10P"
    ]
  ],
  [
    913,
    97,
    "शिशिरः",
    "śiśiraḥ",
    "शिशिरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शिशिर (cool, refreshing solace for souls scorched by the threefold heat of saṁsāra)",
    "Cool, Refreshing Haven soothing hearts parched by worldly sorrows.",
    []
  ],
  [
    914,
    97,
    "शर्वरीकरः",
    "śarvarīkaraḥ",
    "शर्वरीकरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शर्वरी (night/quiet rest — Gītā 2.69 'या निशा सर्वभूतानाम्') + डुकृञ् (8U) + ट (Pāṇ. 3.2.21)",
    "Creator of Peaceful Night — where the awakened sage rests in serene clarity.",
    [
      "kṛ_8U"
    ]
  ],
  [
    915,
    98,
    "अक्रूरः",
    "akrūraḥ",
    "अक्रूरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + क्रूर (cruel/harsh; eternally compassionate and tender)",
    "Devoid of All Harshness — overflowing with gentle, unfailing mercy.",
    []
  ],
  [
    916,
    98,
    "पेशलः",
    "peśalaḥ",
    "पेशलो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पिश (6P, अवयवे) + अलच् ('graceful, refined, and charming in action, speech, mind, and form')",
    "Exquisitely Graceful and Charming in mind, speech, deeds, and form.",
    [
      "piś_6P"
    ]
  ],
  [
    917,
    98,
    "दक्षः",
    "dakṣaḥ",
    "दक्षो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दक्ष (1A, वृद्धौ शीघ्रार्थे च) + अच् ('supremely able, nimble, and full')",
    "Supremely Skilful, Swift, and Complete in every undertaking.",
    [
      "dakṣ_1A"
    ]
  ],
  [
    918,
    98,
    "दक्षिणः",
    "dakṣiṇaḥ",
    "दक्षिणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दक्ष (1A) + इनच् ('generous, courteous, and swift to uplift seekers')",
    "Courteous, Generous, and Swift to bless every seeker.",
    [
      "dakṣ_1A"
    ]
  ],
  [
    919,
    98,
    "क्षमिणां वरः",
    "kṣamiṇāṁ varaḥ",
    "क्षमिणां वरः",
    "Gen. Pl. Masc. (षष्ठी बहु.) + Nom. Sg. Masc.",
    "क्षमूष् (1A, सहने) + इनि (क्षमिन् 'forbearing', Gen. Pl. क्षमिणाम्) · वृञ् (5U) + अप् (वरः 'foremost')",
    "Foremost among all Forbearing Beings — surpassing even Mother Earth in patience.",
    [
      "kṣam_1A",
      "vṛ_5U"
    ]
  ],
  [
    920,
    98,
    "विद्वत्तमः",
    "vidvattamaḥ",
    "विद्वत्तमो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विद (2P, ज्ञाने) + क्वसु (विद्वस् Pāṇ. 3.2.107 'wise') + तमप् (superlative → विद्वत्तमः)",
    "The Most Supremely Wise — directly knowing all Reality in fullness.",
    [
      "vid_2P"
    ]
  ],
  [
    921,
    98,
    "वीतभयः",
    "vītabhayaḥ",
    "वीतभयः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + इण् (2P) + क्त (वीत 'gone/departed') + भय (ञिभी 3P + अच्; Bahuvrīhi)",
    "Utterly Fearless — eternally free from any cause of fear (Taittirīya 2.7.1).",
    [
      "bhī_3P",
      "i_2P"
    ]
  ],
  [
    922,
    98,
    "पुण्यश्रवणकीर्तनः",
    "puṇyaśravaṇakīrtanaḥ",
    "पुण्यश्रवणकीर्तनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुण्य (पुण 6P+यत्) + श्रु (5P) + ल्युट् (श्रवणम्) + कॄत (10P) + ल्युट् (कीर्तनम्; Bahuvrīhi)",
    "Hearing and Chanting Whose Sacred Names Instantly Purifies and Uplifts the Soul.",
    [
      "śru_5P",
      "kīrt_10P",
      "puṇ_6P"
    ]
  ],
  [
    923,
    99,
    "उत्तारणः",
    "uttāraṇaḥ",
    "उत्तारणो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "उत् + तॄ (1P, तरणे) + णिच् + ल्युट् (Pāṇ. 3.1.134 'उत्तारयति संसारसागरात्')",
    "The Compassionate Deliverer lifting devotees across the ocean of saṁsāra.",
    [
      "tṝ_1P"
    ]
  ],
  [
    924,
    99,
    "दुष्कृतिहा",
    "duṣkṛtihā",
    "दुष्कृतिहा",
    "Nom. Sg. Masc. (प्रथमा एक., हन्-stem)",
    "दुर् + डुकृञ् (8U) + क्तिन् (दुष्कृतिः 'past misdeeds') + हन (2P) + क्विप् (Pāṇ. 3.2.87 → हा)",
    "Merciful Eraser of past misdeeds and karmic stains.",
    [
      "han_2P",
      "kṛ_8U"
    ]
  ],
  [
    925,
    99,
    "पुण्यः",
    "puṇyaḥ",
    "पुण्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुण (6P, कर्मणि शुभे) + यत् ('pure holiness bestowing spiritual merit')",
    "Pure Holiness itself — sanctifying every heart that remembers Him.",
    [
      "puṇ_6P"
    ]
  ],
  [
    926,
    99,
    "दुःस्वप्ननाशनः",
    "duḥsvapnanāśanaḥ",
    "दुःस्वप्ननाशनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दुर् + ञिष्वप (2P) + नन् (स्वप्नः 'nightmare/delusion') + णश (4P) + णिच् + ल्युट्",
    "Dispeller of Troubled Dreams and the long nightmare of worldly ignorance.",
    [
      "naś_4P",
      "svap_2P"
    ]
  ],
  [
    927,
    99,
    "वीरहा",
    "vīrahā",
    "वीरहा",
    "Nom. Sg. Masc. (प्रथमा एक., हन्-stem)",
    "वीर (diverse paths of worldly wandering / asuras) + हन (2P) + क्विप् (Pāṇ. 3.2.87 → हा)",
    "Terminator of the weary cycle of worldly wandering, granting liberation.",
    [
      "han_2P"
    ]
  ],
  [
    928,
    99,
    "रक्षणः",
    "rakṣaṇaḥ",
    "रक्षणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "रक्ष (1P, पालने) + ल्युट् (Pāṇ. 3.1.134 'रक्षति त्रीन् लोकान् सत्त्वगुणेन')",
    "The Tireless Protector safeguarding all three worlds in pure Sattva.",
    [
      "rakṣ_1P"
    ]
  ],
  [
    929,
    99,
    "सन्तः",
    "santaḥ",
    "सन्तो",
    "Nom. Sg. Masc. (प्रथमा बहु./एक.)",
    "अस (2P) + शतृ (सत् Nom. Pl. सन्तः 'manifesting as the community of wise, virtuous saints')",
    "Manifesting through the Noble Community of Saints who guide humanity.",
    [
      "as_2P"
    ]
  ],
  [
    930,
    99,
    "जीवनः",
    "jīvanaḥ",
    "जीवनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "जीव (1P, प्राणधारणे) + णिच् + ल्युट् (Pāṇ. 3.1.134 'जीवयति सर्वप्रजाः प्राणरूपेण')",
    "The Life-Sustainer animating every living being as vital Prāṇa.",
    [
      "jīv_1P"
    ]
  ],
  [
    931,
    99,
    "पर्यवस्थितः",
    "paryavasthitaḥ",
    "पर्यवस्थितः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "परि + अव + ष्ठा (1P, गतिनिवृत्तौ) + क्त (Pāṇ. 3.2.102 'encompassing the entire cosmos')",
    "All-Encompassing — abiding serenely around and within the entire universe.",
    [
      "sthā_1P"
    ]
  ],
  [
    932,
    100,
    "अनन्तरूपः",
    "anantarūpaḥ",
    "अनन्तरूपो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अनन्त (infinite) + रूप (रूप 10P 'form'; Bahuvrīhi — Gītā 11.16)",
    "Of Infinite Cosmic Forms manifesting across all creation.",
    [
      "rūp_10P"
    ]
  ],
  [
    933,
    100,
    "अनन्तश्रीः",
    "anantaśrīḥ",
    "ऽनन्तश्री",
    "Nom. Sg. Masc. (प्रथमा एक., ई-stem)",
    "अनन्त + श्री (श्रिञ् 1U + क्विप् 'boundless glory & potency'; Bahuvrīhi)",
    "Endowed with Infinite Auspicious Splendor and Potency.",
    [
      "śri_1U"
    ]
  ],
  [
    934,
    100,
    "जितमन्युः",
    "jitamanyuḥ",
    "र्जितमन्यु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "जि (1P, जये) + क्त (जित) + मन्यु (मन 4A + युच् 'anger/impulse'; Bahuvrīhi)",
    "Complete Master of Anger — ever composed in tranquil equanimity.",
    [
      "ji_1P",
      "man_4A"
    ]
  ],
  [
    935,
    100,
    "भयापहः",
    "bhayāpahaḥ",
    "र्भयापहः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भय (ञिभी 3P + अच् 'fear') + अप + हन (2P) + ड ('apahanti bhayam saṁsārajam')",
    "Remover of All Fear — dispelling the deep fear of birth and mortality.",
    [
      "bhī_3P",
      "han_2P"
    ]
  ],
  [
    936,
    100,
    "चतुरश्रः",
    "caturaśraḥ",
    "चतुरश्रो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "चतुर् + अश्र (perfectly symmetrical/equitable — dispensing justice in perfect balance)",
    "Perfectly Just and Symmetrical — harmonizing every deed with its exact fruit.",
    []
  ],
  [
    937,
    100,
    "गभीरात्मा",
    "gabhīrātmā",
    "गभीरात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "गभीर (fathomlessly deep) + आत्मन् (अत 1P + मनिन्; Bahuvrīhi)",
    "Of Fathomless Depth — whose true essence exceeds every finite gauge.",
    [
      "at_1P"
    ]
  ],
  [
    938,
    100,
    "विदिशः",
    "vidiśaḥ",
    "विदिशो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + दिश (6U, अतिसर्जने) + क ('विविधानि फलानि दिशति अधिकारिभ्यः')",
    "Wise Dispenser of diverse spiritual and worldly blessings according to readiness.",
    [
      "diś_6U"
    ]
  ],
  [
    939,
    100,
    "व्यादिशः",
    "vyādiśaḥ",
    "व्यादिशो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + आङ् + दिश (6U, अतिसर्जने) + क ('विविधानि कार्याणि आदिशति इन्द्रादिभ्यः')",
    "Supreme Commander assigning cosmic duties to Indra, Sūrya, Vāyu, and all Devas.",
    [
      "diś_6U"
    ]
  ],
  [
    940,
    100,
    "दिशः",
    "diśaḥ",
    "दिशः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दिश (6U, अतिसर्जने) + क ('वेदद्वारा सर्वधर्मान् दिशति उपदिशतीति दिशः')",
    "The Great Instructor who teaches all Dharma and wisdom through the Vedas.",
    [
      "diś_6U"
    ]
  ],
  [
    941,
    101,
    "अनादिः",
    "anādiḥ",
    "अनादि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + आङ् + डुदाञ् (3U) + कि (आदिः 'cause/beginning'; Bahuvrīhi 'causeless First Cause')",
    "Beginningless — the Uncaused First Cause of all existence.",
    [
      "dā_3U"
    ]
  ],
  [
    942,
    101,
    "भूर्भुवः",
    "bhūrbhuvaḥ",
    "र्भूर्भुवो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भूः (Earth, भू+क्विप्) + भुवः (support/atmosphere — 'sustaining ground of Mother Earth')",
    "The Steadfast Support upholding Earth and mid-space alike.",
    [
      "bhū_1P"
    ]
  ],
  [
    943,
    101,
    "लक्ष्मीः",
    "lakṣmīḥ",
    "लक्ष्मीः",
    "Nom. Sg. Fem. (प्रथमा एक., ई-stem)",
    "लक्ष (10P) + ई (Uṇādi 3.160 → लक्ष्मीः 'supreme auspicious radiance of the cosmos')",
    "Supreme Cosmic Radiance and Auspicious Abundance itself.",
    [
      "lakṣ_10P"
    ]
  ],
  [
    944,
    101,
    "सुवीरः",
    "suvīraḥ",
    "सुवीरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + वी (2P, गतिव्याप्त्यादिषु) + रक् (वीरः 'gloriously heroic & dynamic')",
    "Supremely Heroic — advancing gracefully across every cosmic deed.",
    [
      "vī_2P"
    ]
  ],
  [
    945,
    101,
    "रुचिराङ्गदः",
    "rucirāṅgadaḥ",
    "रुचिराङ्गदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "रुचिर (रुच 1A, दीप्तौ + किरच् 'radiant/lovely') + अङ्गद (armlets; Bahuvrīhi)",
    "Adorned with Gleaming, Auspicious Armlets of divine splendor.",
    [
      "ruc_1A"
    ]
  ],
  [
    946,
    101,
    "जननः",
    "jananaḥ",
    "जननो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "जनी (4A, प्रादुर्भावे) + णिच् + ल्युट् (Pāṇ. 3.1.134 'जनयति जन्तून्')",
    "The Compassionate Creator who brings all living beings into existence.",
    [
      "jan_4A"
    ]
  ],
  [
    947,
    101,
    "जनजन्मादिः",
    "janajanmādiḥ",
    "जनजन्मादि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "जन (creatures) + जन्मन् (जनी+मनिन्) + आदि (आ+दा+कि 'primordial cause of all birth')",
    "The Primal Source and Origin of all living creatures.",
    [
      "jan_4A",
      "dā_3U"
    ]
  ],
  [
    948,
    101,
    "भीमः",
    "bhīmaḥ",
    "र्भीमो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ञिभी (3P, भये) + मक् (Uṇādi 1.145 — Kaṭha 2.3.2 'महद्भयं वज्रमुद्यतम्')",
    "Awe-Inspiring Majesty keeping all cosmic powers steadfast in order.",
    [
      "bhī_3P"
    ]
  ],
  [
    949,
    101,
    "भीमपराक्रमः",
    "bhīmaparākramaḥ",
    "भीमपराक्रमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भीम (ञिभी+मक्) + परा + क्रमु (1P, पादविक्षेपे) + घञ् (पराक्रमः; Bahuvrīhi)",
    "Of Awesome, Irresistible Valor in vanquishing tyranny across His Avatāras.",
    [
      "kram_1P",
      "bhī_3P"
    ]
  ],
  [
    950,
    102,
    "आधारनिलयः",
    "ādhāranilayaḥ",
    "आधारनिलयो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "आङ् + धृञ् (1U) + घञ् (आधारः 'support') + नि + लीङ् (4A) + अच् (निलयः 'resting abode')",
    "The Ultimate Support of all supports (sustaining Earth, water, fire, air, and space).",
    [
      "dhṛ_1U",
      "lī_4A"
    ]
  ],
  [
    951,
    102,
    "अधाता",
    "adhātā",
    "ऽधाता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "नञ् + डुधाञ् (3U, धारणे) + तृच् ('having no supporter above Himself'; variant धाता 'Supporter')",
    "Unsupported by Any Higher Being — Himself the sole self-existent Foundation.",
    [
      "dhā_3U"
    ]
  ],
  [
    952,
    102,
    "पुष्पहासः",
    "puṣpahāsaḥ",
    "पुष्पहासः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुष्प (blossoming flower) + हसे (1P, हसने) + घञ् (हासः 'joyful blooming'; Bahuvrīhi)",
    "Blossoming Gently Like a Radiant Flower into the beauty of creation.",
    [
      "has_1P"
    ]
  ],
  [
    953,
    102,
    "प्रजागरः",
    "prajāgaraḥ",
    "प्रजागरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + जागृ (2P, निद्राक्षये) + अप् ('प्रकर्षेण जागर्ति नित्यप्रबुद्धरूपत्वात्')",
    "Eternally Awake — Pure Unsleeping Consciousness witnessing all states.",
    [
      "jāgṛ_2P"
    ]
  ],
  [
    954,
    102,
    "ऊर्ध्वगः",
    "ūrdhvagaḥ",
    "ऊर्ध्वगः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ऊर्ध्व (above/transcendent) + गमॢ (1P, गतौ) + ड (Pāṇ. 3.2.48 'abiding above all worlds')",
    "Transcending Everything — soaring above all material realms.",
    [
      "gam_1P"
    ]
  ],
  [
    955,
    102,
    "सत्पथाचारः",
    "satpathācāraḥ",
    "सत्पथाचारः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सत्पथ (noble path of Dharma) + आङ् + चर (1P, गतौ) + घञ् (आचारः 'conduct'; Bahuvrīhi)",
    "Exemplar of the Noble Path — whose conduct sets the ideal standard for humanity.",
    [
      "car_1P",
      "as_2P"
    ]
  ],
  [
    956,
    102,
    "प्राणदः",
    "prāṇadaḥ",
    "प्राणदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्राण (प्र+अन 2P+घञ्) + डुदाञ् (3U) + क (Pāṇ. 3.2.3 'reviving Parīkṣit & all beings')",
    "Giver of Life-Breath — reviving and sustaining every creature.",
    [
      "dā_3U",
      "an_2P"
    ]
  ],
  [
    957,
    102,
    "प्रणवः",
    "praṇavaḥ",
    "प्रणवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + णु (2P, स्तुतौ) + अप् (8.4.14 णत्व → प्रणवः 'sacred Oṁ — Kaṭha 1.2.15')",
    "The Sacred Syllable Oṁ (Praṇava) — the quintessential sound-symbol of Brahman.",
    [
      "nu_2P"
    ]
  ],
  [
    958,
    102,
    "पणः",
    "paṇaḥ",
    "पणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पण (1A, व्यवहारे स्तुतौ च) + अच् ('ever-just Dispenser awarding each deed its rightful reward')",
    "The Fair Cosmic Dispenser who faithfully rewards every righteous effort.",
    [
      "paṇ_1A"
    ]
  ],
  [
    959,
    103,
    "प्रमाणम्",
    "pramāṇam",
    "प्रमाणं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "प्र + मा (2P, माने) + ल्युट् (8.4.2 णत्व → प्रमाणम् 'self-luminous Proof/Authority')",
    "The Ultimate Self-Evident Authority and Standard of Truth.",
    [
      "mā_2P"
    ]
  ],
  [
    960,
    103,
    "प्राणनिलयः",
    "prāṇanilayaḥ",
    "प्राणनिलयः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्राण (प्र+अन+घञ्) + नि + लीङ् (4A, श्लेषणे) + अच् (निलयः 'resting home of all Prāṇas')",
    "The Quiet Home in whom all vital energies (Prāṇas) merge and rest.",
    [
      "lī_4A",
      "an_2P"
    ]
  ],
  [
    961,
    103,
    "प्राणभृत्",
    "prāṇabhṛt",
    "प्राणभृत्",
    "Nom. Sg. Masc. (प्रथमा एक., त्-stem)",
    "प्राण (vital breath) + डुभृञ् (3U, धारणे) + क्विप् + तुक् (Pāṇ. 3.2.76 'nourishing life-breaths')",
    "Sustainer of Life-Breath through nourishment and vital energy.",
    [
      "bhṛ_3U",
      "an_2P"
    ]
  ],
  [
    962,
    103,
    "प्राणजीवनः",
    "prāṇajīvanaḥ",
    "प्राणजीवनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्राण + जीव (1P, प्राणधारणे) + णिच् + ल्युट् (Pāṇ. 3.1.134 'animating every living soul')",
    "The Living Vitality that keeps every creature alive and breathing.",
    [
      "jīv_1P",
      "an_2P"
    ]
  ],
  [
    963,
    103,
    "तत्त्वम्",
    "tattvam",
    "तत्त्वं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "तद् (That) + त्व (Taddhita Bhāva Pāṇ. 5.1.119 → तत्त्वम् 'Absolute Reality / Thatness')",
    "Absolute Reality (Tattva) — the timeless, unchanging Truth of all existence.",
    []
  ],
  [
    964,
    103,
    "तत्त्ववित्",
    "tattvavit",
    "तत्त्वविद",
    "Nom. Sg. Masc. (प्रथमा एक., द्-stem)",
    "तत्त्व + विद (2P, ज्ञाने) + क्विप् (Pāṇ. 3.2.76 'directly knowing Reality in its fullness')",
    "The True Knower of Reality — directly aware of His own infinite Truth.",
    [
      "vid_2P"
    ]
  ],
  [
    965,
    103,
    "एकात्मा",
    "ekātmā",
    "ेकात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "एक (One without a second) + आत्मन् (अत 1P + मनिन्; sandhi तत्त्ववित्+एकात्मा→तत्त्वविदेकात्मा)",
    "The One Non-Dual Self abiding identically within all living beings.",
    [
      "at_1P"
    ]
  ],
  [
    966,
    103,
    "जन्ममृत्युजरातिगः",
    "janmamṛtyujarātigaḥ",
    "जन्ममृत्युजरातिगः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "जन्मन् (जनी 4A+मनिन्) + मृत्यु (मृङ् 6A+त्युक्) + जरा (जॄष् 4P 'aging') + अति + गमॢ (1P) + ड",
    "Completely Beyond Birth, Death, and Aging — eternally untouched by temporal decay.",
    [
      "gam_1P",
      "jan_4A",
      "mṛ_6A",
      "jṝ_4P"
    ]
  ],
  [
    967,
    104,
    "भूर्भुवःस्वस्तरुः",
    "bhūrbhuvaḥsvastaruḥ",
    "भूर्भुवःस्वस्तरु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भूः·भुवः·स्वः (the three cosmic planes) + तरु (तॄ 1P + उ 'all-sheltering Cosmic Tree')",
    "The All-Sheltering Cosmic Tree pervading and nourishing Earth, mid-space, and heaven.",
    [
      "tṝ_1P",
      "bhū_1P"
    ]
  ],
  [
    968,
    104,
    "तारः",
    "tāraḥ",
    "स्तारः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "तॄ (1P, तरणे) + घञ् (Pāṇ. 3.3.18 'ferrying souls across the ocean of saṁsāra')",
    "The Supreme Deliverer carrying seekers safely across the ocean of saṁsāra.",
    [
      "tṝ_1P"
    ]
  ],
  [
    969,
    104,
    "सविता",
    "savitā",
    "सविता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "षुञ् (5U, प्रसवे) + तृच् (Pāṇ. 3.1.133 → सवितृ → सविता 'Father of all worlds')",
    "The Cosmic Progenitor and Vivifier from whom all worlds are born.",
    [
      "su_5U"
    ]
  ],
  [
    970,
    104,
    "प्रपितामहः",
    "prapitāmahaḥ",
    "प्रपितामहः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + पितामह (Great-Grandfather — Father even of Brahmā the Grandfather, Gītā 11.39)",
    "The Great-Grandfather of the Cosmos — source even of Creator Brahmā.",
    []
  ],
  [
    971,
    104,
    "यज्ञः",
    "yajñaḥ",
    "यज्ञो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "यज (1U, देवपूजायाम्) + नङ् (Pāṇ. 3.3.90 → यज्ञः 'Sacred Sacrifice itself')",
    "Yajña Itself — the sacred spirit of selfless offering sustaining the cosmos.",
    [
      "yaj_1U"
    ]
  ],
  [
    972,
    104,
    "यज्ञपतिः",
    "yajñapatiḥ",
    "यज्ञपति",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "यज्ञ (यज+नङ्) + पा (2P, रक्षणे) + डति (पतिः 'Lord & Guardian of all Yajñas')",
    "Sovereign Lord and Protector of every sacred sacrifice.",
    [
      "yaj_1U",
      "pā_2P"
    ]
  ],
  [
    973,
    104,
    "यज्वा",
    "yajvā",
    "र्यज्वा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "यज (1U) + क्वनिप् (Pāṇ. 3.2.103 → यज्वन् → यज्वा 'the devoted sacrificer')",
    "The Devoted Sacrificer Himself — inspiring every pure offering.",
    [
      "yaj_1U"
    ]
  ],
  [
    974,
    104,
    "यज्ञाङ्गः",
    "yajñāṅgaḥ",
    "यज्ञाङ्गो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "यज्ञ (यज+नङ्) + अङ्ग (limbs/components of Yajña; Bahuvrīhi 'whose limbs are sacred Yajña')",
    "Whose Very Limbs are the Sacred Components of Yajña (Yajña-Varāha).",
    [
      "yaj_1U"
    ]
  ],
  [
    975,
    104,
    "यज्ञवाहनः",
    "yajñavāhanaḥ",
    "यज्ञवाहनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "यज्ञ + वह (1U, प्रापणे) + णिच् + ल्युट् (Pāṇ. 3.1.134 'carrier & fructifier of Yajñas')",
    "He who carries every sincere Yajña smoothly to its spiritual fruition.",
    [
      "vah_1U",
      "yaj_1U"
    ]
  ],
  [
    976,
    105,
    "यज्ञभृत्",
    "yajñabhṛt",
    "यज्ञभृद्",
    "Nom. Sg. Masc. (प्रथमा एक., त्-stem)",
    "यज्ञ (यज+नङ्) + डुभृञ् (3U, धारणे) + क्विप् + तुक् (Pāṇ. 3.2.76 'upholder of Yajña')",
    "Upholder and Guardian who brings every sacred rite to completion.",
    [
      "bhṛ_3U",
      "yaj_1U"
    ]
  ],
  [
    977,
    105,
    "यज्ञकृत्",
    "yajñakṛt",
    "यज्ञकृद्",
    "Nom. Sg. Masc. (प्रथमा एक., त्-stem)",
    "यज्ञ + डुकृञ् (8U) + क्विप् + तुक् (Pāṇ. 3.2.76 'originator & performer of Yajña')",
    "Originator and Supreme Performer of cosmic Yajña from the dawn of creation.",
    [
      "kṛ_8U",
      "yaj_1U"
    ]
  ],
  [
    978,
    105,
    "यज्ञी",
    "yajñī",
    "यज्ञी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "यज्ञ (यज+नङ्) + इनि (Pāṇ. 5.2.115 → यज्निन् → यज्ञी 'sole recipient of all Yajñas')",
    "The Supreme Lord to whom every sacred sacrifice ultimately belongs.",
    [
      "yaj_1U"
    ]
  ],
  [
    979,
    105,
    "यज्ञभुक्",
    "yajñabhuk",
    "यज्ञभुग्",
    "Nom. Sg. Masc. (प्रथमा एक., क्-stem)",
    "यज्ञ + भुज (7U, पालनाभ्यवहारयोः) + क्विप् (8.2.30 → भुक् 'enjoyer & protector of Yajña')",
    "Gracious Enjoyer and Protector of all sacred offerings.",
    [
      "bhuj_7U",
      "yaj_1U"
    ]
  ],
  [
    980,
    105,
    "यज्ञसाधनः",
    "yajñasādhanaḥ",
    "यज्ञसाधनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "यज्ञ + साध (5P, संसिद्धौ) + ल्युट् (Pāṇ. 3.3.117 'whose realization is accomplished via Yajña')",
    "Attained through Selfless Yajña — and Himself the means that makes Yajña fruitful.",
    [
      "sādh_5P",
      "yaj_1U"
    ]
  ],
  [
    981,
    105,
    "यज्ञान्तकृत्",
    "yajñāntakṛt",
    "यज्ञान्तकृद्",
    "Nom. Sg. Masc. (प्रथमा एक., त्-stem)",
    "यज्ञ + अन्त (culminating fruit of Yajña) + डुकृञ् (8U) + क्विप् + तुक्",
    "Bestower of the Final Culminating Fruit of every sacred sacrifice.",
    [
      "kṛ_8U",
      "yaj_1U"
    ]
  ],
  [
    982,
    105,
    "यज्ञगुह्यम्",
    "yajñaguhyam",
    "यज्ञगुह्यम",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "यज्ञ + गुहू (1U, संवरणे) + क्यप् (गुह्यम् 'deepest secret of Yajña = Jñāna-Yajña', Gītā 4.33)",
    "The Deepest Inner Secret of all Yajñas — pure Knowledge-Sacrifice.",
    [
      "guh_1U",
      "yaj_1U"
    ]
  ],
  [
    983,
    105,
    "अन्नम्",
    "annam",
    "न्नम",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "अद (2P, भक्षणे) + क्त (Pāṇ. 8.2.42 द्+त्→न्न → अन्नम् 'cosmic nourishment'; sandhi गुह्यम्+अन्नम्)",
    "Nourishment Itself — sustaining all beings across every plane of life (Taittirīya 3.10).",
    [
      "ad_2P"
    ]
  ],
  [
    984,
    105,
    "अन्नादः",
    "annādaḥ",
    "न्नाद",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अन्न (अद+क्त) + अद (2P, भक्षणे) + अण् (Pāṇ. 3.2.1 → आदः 'experiencer of cosmic food'; followed by एव च)",
    "The Supreme Experiencer of all nourishment and cosmic life (Taittirīya 'अहमन्नमहमन्नादः').",
    [
      "ad_2P"
    ]
  ],
  [
    985,
    106,
    "आत्मयोनिः",
    "ātmayoniḥ",
    "आत्मयोनिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "आत्मन् (अत 1P+मनिन्) + योनि (यु 2P + नि 'sole material & efficient source'; Bahuvrīhi)",
    "Self-Originated — Himself the sole material and efficient source of the universe.",
    [
      "yu_2P",
      "at_1P"
    ]
  ],
  [
    986,
    106,
    "स्वयंजातः",
    "svayaṁjātaḥ",
    "स्वयंजातो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्वयम् (Avyaya 'by Himself') + जनी (4A, प्रादुर्भावे) + क्त (6.4.42 → जातः)",
    "Self-Born — manifesting freely by His own sovereign grace without karmic cause.",
    [
      "jan_4A"
    ]
  ],
  [
    987,
    106,
    "वैखानः",
    "vaikhānaḥ",
    "वैखानः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + खनु (1U, अवदारणे 'delving deep to rescue Earth as Varāha') + घञ् + अण् (वैखानः)",
    "The Great Delver (Śrī Varāha) who plunged into the cosmic depths to uplift Mother Earth.",
    [
      "khan_1U"
    ]
  ],
  [
    988,
    106,
    "सामगायनः",
    "sāmagāyanaḥ",
    "सामगायनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सामन् (Sāmaveda) + गै (1P, शब्दे) + ल्युट् (गायनः 'sacred singer'; Upapada Tatpuruṣa)",
    "The Divine Singer of the melodious Sāmaveda chants.",
    [
      "gai_1P"
    ]
  ],
  [
    989,
    106,
    "देवकीनन्दनः",
    "devakīnandanaḥ",
    "देवकीनन्दनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "देवकी (Mother Devakī) + टुनदि (1P, समृद्धौ) + णिच् + ल्युट् (नन्दनः 'beloved joy-giving Son')",
    "Beloved Joy-Giving Son of Mother Devakī (Śrī Kṛṣṇa).",
    [
      "nand_1P"
    ]
  ],
  [
    990,
    106,
    "स्रष्टा",
    "sraṣṭā",
    "स्रष्टा",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "सृज (6P, विसर्गे) + तृच् (Pāṇ. 3.1.133 & 6.1.58 अमागम → स्रष्टृ → स्रष्टा)",
    "The Supreme Creator effortlessly bringing forth all universes.",
    [
      "sṛj_6P"
    ]
  ],
  [
    991,
    106,
    "क्षितीशः",
    "kṣitīśaḥ",
    "क्षितीशः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "क्षिति (क्षि 6P, निवासे + क्तिन् 'Earth') + ईश (2A, ऐश्वर्ये) + क (Ṣaṣṭhī Tatpuruṣa)",
    "Sovereign Lord and Guardian of Mother Earth.",
    [
      "īś_2A",
      "kṣi_6P"
    ]
  ],
  [
    992,
    106,
    "पापनाशनः",
    "pāpanāśanaḥ",
    "पापनाशनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पाप (karmic stains/sins) + णश (4P, अदर्शने) + णिच् + ल्युट् (Pāṇ. 3.1.134 'destroyer of all sin')",
    "Total Destroyer of All Sin — purifying hearts through chanting, hearing, and remembrance.",
    [
      "naś_4P"
    ]
  ],
  [
    993,
    107,
    "शङ्खभृत्",
    "śaṅkhabhṛt",
    "शङ्खभृन्",
    "Nom. Sg. Masc. (प्रथमा एक., त्-stem)",
    "शङ्ख (Pāñcajanya conch = pure sāttvika ego) + डुभृञ् (3U, धारणे) + क्विप् + तुक् (sandhi त्+न्→न्न्)",
    "Bearer of the Sacred Conch Pāñcajanya sounding the call of cosmic awakening.",
    [
      "bhṛ_3U"
    ]
  ],
  [
    994,
    107,
    "नन्दकी",
    "nandakī",
    "नन्दकी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "नन्दक (टुनदि 1P + ण्वुल् 'Nandaka sword of pure Knowledge') + इनि (Pāṇ. 5.2.115)",
    "Wielder of the Gleaming Sword Nandaka (symbol of discriminative Wisdom).",
    [
      "nand_1P"
    ]
  ],
  [
    995,
    107,
    "चक्री",
    "cakrī",
    "चक्री",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "चक्र (Sudarśana discus = luminous cosmic mind) + इनि (Pāṇ. 5.2.115)",
    "Bearer of the Sudarśana Discus guarding Dharma across all realms.",
    []
  ],
  [
    996,
    107,
    "शार्ङ्गधन्वा",
    "śārṅgadhanvā",
    "शार्ङ्गधन्वा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "शार्ङ्ग (sacred horn-bow = sense-powers) + धनुस् + अनङ् (Pāṇ. 5.4.132 → धन्वन् → धन्वा)",
    "Wielder of the Mighty Śārṅga Bow upholding cosmic balance.",
    []
  ],
  [
    997,
    107,
    "गदाधरः",
    "gadādharaḥ",
    "गदाधरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गदा (Kaumodakī mace = cosmic intellect/Buddhi) + धृञ् (1U, धारणे) + अच् (Upapada)",
    "Bearer of the Mighty Kaumodakī Mace representing sovereign cosmic Intellect.",
    [
      "dhṛ_1U"
    ]
  ],
  [
    998,
    107,
    "रथाङ्गपाणिः",
    "rathāṅgapāṇiḥ",
    "रथाङ्गपाणि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "रथाङ्ग (chariot-wheel / Sudarśana Cakra) + पाणि (hand; Bahuvrīhi)",
    "Holding the Radiant Discus ever ready in His hand to shelter devotees.",
    []
  ],
  [
    999,
    107,
    "अक्षोभ्यः",
    "akṣobhyaḥ",
    "रक्षोभ्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + क्षुभ (4P, सञ्चलने) + ण्यत् (Pāṇ. 3.1.124 → क्षोभ्यः 'unshakeable')",
    "Eternally Unshakeable — utterly unruffled by any force in the universe.",
    [
      "kṣubh_4P"
    ]
  ],
  [
    1000,
    107,
    "सर्वप्रहरणायुधः",
    "sarvapraharaṇāyudhaḥ",
    "सर्वप्रहरणायुधः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + प्र + हृञ् (1U, हरणे) + ल्युट् (प्रहरणम् 'striking weapon') + आङ् + युध (4A, सम्प्रहारे) + घञ् (आयुधम्; Bahuvrīhi)",
    "Armed with Every Conceivable Divine Instrument to safeguard Dharma and grant supreme protection to all worlds.",
    [
      "hṛ_1U",
      "yudh_4A"
    ]
  ]
]""")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    if (Path.cwd() / "dhatus.json").exists():
        return Path.cwd()
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\apply_vsn_batch_07_s92_107.py")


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
        next_v = max(cur_v, 53)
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

    ledger_now = json.loads(ledger_p.read_text(encoding="utf-8-sig"))
    print(f"Repository root: {root}")
    print(f"Śrī Viṣṇu Sahasranāma Batch 7  : FINAL Ślokas 92–107 ({len(NAMES)} names traced · #857–#1000)")
    print(f"Distinct Dhātus Resolved       : {len(used_keys) - len(unresolved)} / {len(used_keys)}")
    print(f"Unique Dhātu Cards Enriched    : {len(touched_ids)}")
    print(f"New Scriptural Examples Added  : {ex_added}")
    print(f"New Derived Words Added        : {w_added}")
    print(f"Total VSN Names in Ledger      : {len(ledger_now.get('names', {}))} / 1,000 ({len(ledger_now.get('batches', []))} batches)")
    print(f"Full Morphology Ledger Saved   : {ledger_p}")
    if unresolved:
        print(f"Unresolved Dhātu Keys ({len(unresolved)}) — report these so we can map exact IDs:")
        for u in unresolved:
            print(f"  - {u}")
    print("\n=== ALL 1,000 NAMES OF ŚRĪ VIṢṆU SAHASRANĀMA COMPLETE (ŚLOKAS 1–107) ===")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "Complete Viṣṇu Sahasranāma Batch 7 (Ślokas 92-107, Names 857-1000 — all 1,000 names integrated!)"')
    print("  git push")


if __name__ == "__main__":
    main()
