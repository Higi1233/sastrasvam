#!/usr/bin/env python3
r"""
Śāstrasvam — Śrī Viṣṇu Sahasranāma Batch 5 (Ślokas 61–75 · Names 567–707)
=========================================================================
Traces every single word across Ślokas 61–75 of the Śrī Viṣṇu Sahasranāma
Stotram (Mahābhārata · Anuśāsana Parva 149) with its exact:
  • Padaccheda & Declension (Vibhakti / Vacana / Liṅga / Stem)
  • Pāṇinian Derivation (Upasarga + Dhātu + Kṛt/Taddhita/Uṇādi Pratyaya + Samāsa)
  • Translation (harmonized with Ādi Śaṅkara Bhāṣya & Parāśara Bhaṭṭa)

Merges cleanly into `data/dhatus.json` and appends into `data/vsn_morphology.json`:
  • Resolves all 78 distinct Pāṇinian Dhātus safely using candidate roots +
    Gaṇa + Pada + Laṭ 3sg + Artha disambiguation (explicitly distinguishing
    असु 4P 'क्षेपणे' in व्यासः/संन्यासकृत् from अस 2P 'भुवि' in सत्कीर्तिः/सत्ता,
    and पॄ 9P 'पूर्णः' from पूरी 10P 'पूरयिता').
  • Groups multiple names from the same śloka for a given Dhātu into ONE rich,
    multi-highlighted `Itihāsa (इतिहासः) · Mahābhārata · Śrī Viṣṇu Sahasranāma`
    Scriptural Usage card (e.g., श्रिञ् on Śloka 65 across 9 Śrī-names, बृहि
    on Śloka 71 across all 10 Brahma-names, ष्टुञ् on Śloka 73 across 5 Stuti-names!).
  • Maintains canonical source rank order (Dhātuvṛtti → Śruti → Brahma Sūtra →
    Itihāsa → Purāṇa → Smṛti → Śāstra → Kāvya).
  • Preserves all existing Svara notes and Batch 1–4 entries untouched.
  • Ensures `sw.js` cache is bumped cleanly (`sastrasvam-v51+`).

Safe, non-destructive, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\apply_vsn_batch_05_s61_75.py
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

BATCH_ID = "vsn_batch_05_s61_75"
SHLOKAS: dict[int, str] = {int(k): v for k, v in json.loads(r"""{
  "61": "सुधन्वा खण्डपरशुर्दारुणो द्रविणप्रदः । दिवःस्पृक् सर्वदृग्व्यासो वाचस्पतिरयोनिजः ॥ ६१ ॥",
  "62": "त्रिसामा सामगः साम निर्वाणं भेषजं भिषक् । संन्यासकृच्छमः शान्तो निष्ठा शान्तिः परायणम् ॥ ६२ ॥",
  "63": "शुभाङ्गः शान्तिदः स्रष्टा कुमुदः कुवलेशयः । गोहितो गोपतिर्गोप्ता वृषभाक्षो वृषप्रियः ॥ ६३ ॥",
  "64": "अनिवर्ती निवृत्तात्मा संक्षेप्ता क्षेमकृच्छिवः । श्रीवत्सवक्षाः श्रीवासः श्रीपतिः श्रीमतां वरः ॥ ६४ ॥",
  "65": "श्रीदः श्रीशः श्रीनिवासः श्रीनिधिः श्रीविभावनः । श्रीधरः श्रीकरः श्रेयः श्रीमाँल्लोकत्रयाश्रयः ॥ ६५ ॥",
  "66": "स्वक्षः स्वङ्गः शतानन्दो नन्दिर्ज्योतिर्गणेश्वरः । विजितात्माऽविधेयात्मा सत्कीर्तिश्छिन्नसंशयः ॥ ६६ ॥",
  "67": "उदीर्णः सर्वतश्चक्षुरनीशः शाश्वतस्थिरः । भूशयो भूषणो भूतिर्विशोकः शोकनाशनः ॥ ६७ ॥",
  "68": "अर्चिष्मानर्चितः कुम्भो विशुद्धात्मा विशोधनः । अनिरुद्धोऽप्रतिरथः प्रद्युम्नोऽमितविक्रमः ॥ ६८ ॥",
  "69": "कालनेमिनिहा वीरः शौरिः शूरजनेश्वरः । त्रिलोकात्मा त्रिलोकेशः केशवः केशिहा हरिः ॥ ६९ ॥",
  "70": "कामदेवः कामपालः कामी कान्तः कृतागमः । अनिर्देश्यवपुर्विष्णुर्वीरोऽनन्तो धनञ्जयः ॥ ७० ॥",
  "71": "ब्रह्मण्यो ब्रह्मकृद्ब्रह्मा ब्रह्म ब्रह्मविवर्धनः । ब्रह्मविद्ब्राह्मणो ब्रह्मी ब्रह्मज्ञो ब्राह्मणप्रियः ॥ ७१ ॥",
  "72": "महाक्रमो महाकर्मा महातेजा महोरगः । महाक्रतुर्महायज्वा महायज्ञो महाहविः ॥ ७२ ॥",
  "73": "स्तव्यः स्तवप्रियः स्तोत्रं स्तुतिः स्तोता रणप्रियः । पूर्णः पूरयिता पुण्यः पुण्यकीर्तिरनामयः ॥ ७३ ॥",
  "74": "मनोजवस्तीर्थकरो वसुरेता वसुप्रदः । वसुप्रदो वासुदेवो वसुर्वसुमना हविः ॥ ७४ ॥",
  "75": "सद्गतिः सत्कृतिः सत्ता सद्भूतिः सत्परायणः । शूरसेनो यदुश्रेष्ठः सन्निवासः सुयामुनः ॥ ७५ ॥"
}""").items()}
DHATU_SPECS: dict[str, dict] = json.loads(r"""{
  "khaṇḍ_10P": {
    "candidates": [
      "खडि",
      "खण्ड",
      "खण्ड्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "खण्डयति",
    "hint": "भेदने"
  },
  "dṝ_9P": {
    "candidates": [
      "दॄ",
      "दृ"
    ],
    "gana": 9,
    "pada": "P",
    "lat": "दृणाति",
    "hint": "विदारण"
  },
  "dru_1P": {
    "candidates": [
      "द्रु"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "द्रवति",
    "hint": "गतौ"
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
  "spṛś_6P": {
    "candidates": [
      "स्पृश",
      "स्पृश्"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "स्पृशति",
    "hint": "संस्पर्श"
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
  "pā_2P": {
    "candidates": [
      "पा"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "पाति",
    "hint": "रक्षण"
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
  "gai_1P": {
    "candidates": [
      "गै"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "गायति",
    "hint": "शब्दे"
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
  "śam_4P": {
    "candidates": [
      "शमु",
      "शम",
      "शम्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "शाम्यति",
    "hint": "उपशमे"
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
  "mud_1A": {
    "candidates": [
      "मुद",
      "मुद्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "मोदते",
    "hint": "हर्षे"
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
  "gup_1P": {
    "candidates": [
      "गुपू",
      "गुप",
      "गुप्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "गोपायति",
    "hint": "रक्षण"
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
  "kṣip_6U": {
    "candidates": [
      "क्षिप",
      "क्षिप्"
    ],
    "gana": 6,
    "pada": "U",
    "lat": "क्षिपति",
    "hint": "प्रेरणे"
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
  "bhū_1P": {
    "candidates": [
      "भू"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "भवति",
    "hint": "सत्ता"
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
  "ji_1P": {
    "candidates": [
      "जि"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "जयति",
    "hint": "जये"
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
  "chid_7U": {
    "candidates": [
      "छिदिर्",
      "छिद",
      "छिद्"
    ],
    "gana": 7,
    "pada": "U",
    "lat": "छिनत्ति",
    "hint": "द्वैधीकरण"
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
  "cakṣ_2A": {
    "candidates": [
      "चक्षिङ्",
      "चक्ष",
      "चक्ष्"
    ],
    "gana": 2,
    "pada": "A",
    "lat": "चष्टे",
    "hint": "व्यक्तायां"
  },
  "bhūṣ_1P": {
    "candidates": [
      "भूष",
      "भूष्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "भूषति",
    "hint": "अलंकारे"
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
  "arc_1P": {
    "candidates": [
      "अर्च",
      "अर्च्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "अर्चति",
    "hint": "पूजा"
  },
  "śudh_4P": {
    "candidates": [
      "शुध",
      "शुध्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "शुध्यति",
    "hint": "शौचे"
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
  "mā_2P": {
    "candidates": [
      "मा"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "माति",
    "hint": "माने"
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
  "vī_2P": {
    "candidates": [
      "वी"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "वेति",
    "hint": "गतिव्याप्ति"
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
  "pāl_10P": {
    "candidates": [
      "पाल",
      "पाल्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "पालयति",
    "hint": "रक्षण"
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
  "jñā_9P": {
    "candidates": [
      "ज्ञा"
    ],
    "gana": 9,
    "pada": "P",
    "lat": "जानाति",
    "hint": "अवबोध"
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
  "hu_3P": {
    "candidates": [
      "हु"
    ],
    "gana": 3,
    "pada": "P",
    "lat": "जुहोति",
    "hint": "दानादन"
  },
  "stu_2U": {
    "candidates": [
      "ष्टुञ्",
      "स्तुञ्",
      "स्तु"
    ],
    "gana": 2,
    "pada": "U",
    "lat": "स्तौति",
    "hint": "स्तुतौ"
  },
  "raṇ_1P": {
    "candidates": [
      "रण",
      "रण्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "रणति",
    "hint": "शब्दे"
  },
  "pṝ_9P": {
    "candidates": [
      "पॄ",
      "पृ"
    ],
    "gana": 9,
    "pada": "P",
    "lat": "पृणाति",
    "hint": "पालन"
  },
  "pūr_10P": {
    "candidates": [
      "पूरी",
      "पूर",
      "पूर्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "पूरयति",
    "hint": "आप्यायने"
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
  "am_1P": {
    "candidates": [
      "अम",
      "अम्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "अमति",
    "hint": "गत्यादि"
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
  "ju_1P": {
    "candidates": [
      "जु",
      "जव"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "जवति",
    "hint": "वेगे"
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
  "rī_4A": {
    "candidates": [
      "रीङ्",
      "री"
    ],
    "gana": 4,
    "pada": "A",
    "lat": "रीयते",
    "hint": "क्षरण"
  }
}""")
NAMES: list[list] = json.loads(r"""[
  [
    567,
    61,
    "सुधन्वा",
    "sudhanvā",
    "सुधन्वा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "सु + धनुस् + समासान्त अनङ् (Pāṇ. 5.4.132 'धनुषश्च' → सुधन्वन् → सुधन्वा; Bahuvrīhi)",
    "Bearer of the Glorious Śārṅga Bow (emblem of the subtle sense-powers).",
    []
  ],
  [
    568,
    61,
    "खण्डपरशुः",
    "khaṇḍaparaśuḥ",
    "खण्डपरशु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "खण्ड (खडि 10P, भेदने + अच्) + परशु (battle-axe of Śrī Paraśurāma; Bahuvrīhi)",
    "Wielder of the Unstoppable Battle-Axe (Śrī Paraśurāma) cutting down adharma.",
    [
      "khaṇḍ_10P"
    ]
  ],
  [
    569,
    61,
    "दारुणः",
    "dāruṇaḥ",
    "र्दारुणो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दॄ (9P, विदारणे) + उनन् (Uṇādi 'दारयति सन्मार्गविरोधिनः इति दारुणः')",
    "Formidable to the Unrighteous — stern toward tyranny yet tender to devotees.",
    [
      "dṝ_9P"
    ]
  ],
  [
    570,
    61,
    "द्रविणप्रदः",
    "draviṇapradaḥ",
    "द्रविणप्रदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "द्रविण (द्रु 1P + इनच् 'treasure/spiritual strength') + प्र + डुदाञ् (3U) + क (Upapada)",
    "Generous Bestower of spiritual and material abundance upon sincere seekers.",
    [
      "dā_3U",
      "dru_1P"
    ]
  ],
  [
    571,
    61,
    "दिवःस्पृक्",
    "divaḥspṛk",
    "दिवःस्पृक्",
    "Nom. Sg. Masc. (प्रथमा एक., क्-stem)",
    "दिव् (heaven, Gen./Acc. दिवः) + स्पृश (6P, संस्पर्शे) + क्विन् (Pāṇ. 3.2.58 'स्पृशोऽनुदके क्विन्' → स्पृक्)",
    "Reaching and Touching the Highest Heaven in His all-pervading Cosmic Form.",
    [
      "spṛś_6P"
    ]
  ],
  [
    572,
    61,
    "सर्वदृग्व्यासः",
    "sarvadṛgvyāsaḥ",
    "सर्वदृग्व्यासो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + दृशिर् (1P) + क्विन् (सर्वदृक्) · वि + असु (4P, क्षेपणे) + घञ् (व्यासः 'arranger of the Vedas')",
    "The All-Seeing Sage Veda-Vyāsa who arranged the eternal Vedas and composed the Mahābhārata.",
    [
      "dṛś_1P",
      "as_4P"
    ]
  ],
  [
    573,
    61,
    "वाचस्पतिरयोनिजः",
    "vācaspatirayonijaḥ",
    "वाचस्पतिरयोनिजः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वाच् (वच 2P+क्विप्, Gen. वाचः) + पति (पा 2P+डति) · नञ् + योनि + जनी (4A) + ड (अयोनिजः 'unborn of womb')",
    "Lord of Sacred Knowledge (Vācaspati) who is Self-Born, never bound by mortal birth (Ayonijaḥ).",
    [
      "vac_2P",
      "pā_2P",
      "jan_4A"
    ]
  ],
  [
    574,
    62,
    "त्रिसामा",
    "trisāmā",
    "त्रिसामा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "त्रि (three sacred Sāman hymns: Devavrata) + सामन् (Vedic chant; Bahuvrīhi)",
    "Praised through the three sacred Sāman chants by Vedic chanters.",
    []
  ],
  [
    575,
    62,
    "सामगः",
    "sāmagaḥ",
    "सामगः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सामन् (Sāmaveda) + गै (1P, शब्दे) + ट / क (Pāṇ. 3.2.8 'गापोष्टक्' → गः 'chanter')",
    "The Melodious Chanter of the Sāmaveda hymns.",
    [
      "gai_1P"
    ]
  ],
  [
    576,
    62,
    "साम",
    "sāma",
    "साम",
    "Nom. Sg. Neut. (प्रथमा एक., अन्-stem)",
    "सामन् (Nom. Sg. साम — Gītā 10.22 'वेदानां सामवेदोऽस्मि')",
    "The Sacred Sāmaveda itself — foremost among the Vedas.",
    []
  ],
  [
    577,
    62,
    "निर्वाणम्",
    "nirvāṇam",
    "निर्वाणं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "निर् + वा (2P, गतिगन्धनयोः) + क्त (Pāṇ. 8.2.50 'निर्वाणोऽवाते' → निर्वाणम् 'serene cessation of all sorrow')",
    "Supreme Nirvāṇa — the serene, unconditioned Bliss beyond every worldly agitation.",
    [
      "vā_2P"
    ]
  ],
  [
    578,
    62,
    "भेषजम्",
    "bheṣajam",
    "भेषजं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "भिषज् (healer) + अण् (Taddhita → भेषजम् 'healing remedy')",
    "The Unfailing Remedy healing the root malady of ignorance.",
    []
  ],
  [
    579,
    62,
    "भिषक्",
    "bhiṣak",
    "भिषक्",
    "Nom. Sg. Masc. (प्रथमा एक., ज्-stem)",
    "भिषज् (Nom. Sg. भिषक् 'Divine Physician' — cf. Śruti 'भिषक्तमं त्वा भिषजां शृणोमि')",
    "The Supreme Physician who cures saṁsāra through the medicine of Brahmavidyā.",
    []
  ],
  [
    580,
    62,
    "संन्यासकृत्",
    "saṁnyāsakṛt",
    "संन्यासकृच्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम् + नि + असु (4P) + घञ् (संन्यासः 'renunciation') + डुकृञ् (8U) + क्विप्+तुक्",
    "Institutor of the Sacred Path of Renunciation (Saṁnyāsa) for liberation.",
    [
      "kṛ_8U",
      "as_4P"
    ]
  ],
  [
    581,
    62,
    "शमः",
    "śamaḥ",
    "छमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शमु (4P, उपशमे) + घञ् (sandhi संन्यासकृत्+शमः→संन्यासकृच्छमः by 8.4.63)",
    "Inner Serenity and Calmness of Mind — foremost ornament of a seeker.",
    [
      "śam_4P"
    ]
  ],
  [
    582,
    62,
    "शान्तः",
    "śāntaḥ",
    "शान्तो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शमु (4P, उपशमे) + क्त (Pāṇ. 6.4.15 दीर्घ → शान्तः 'ever-peaceful')",
    "Eternally Tranquil — utterly untouched by sensory restlessness (Śvetāśvatara 6.19).",
    [
      "śam_4P"
    ]
  ],
  [
    583,
    62,
    "निष्ठा",
    "niṣṭhā",
    "निष्ठा",
    "Nom. Sg. Fem. (प्रथमा एक., आ-stem)",
    "नि + ष्ठा (1P, गतिनिवृत्तौ) + अङ् + टाप् (Pāṇ. 3.3.106 & 8.3.65 षत्व → निष्ठा)",
    "Steadfast Spiritual Abiding — the final resting point of all beings.",
    [
      "sthā_1P"
    ]
  ],
  [
    584,
    62,
    "शान्तिः",
    "śāntiḥ",
    "शान्तिः",
    "Nom. Sg. Fem. (प्रथमा एक., क्तिन्-stem)",
    "शमु (4P, उपशमे) + क्तिन् (Pāṇ. 3.3.94 & 6.4.15 → शान्तिः 'supreme peace')",
    "Absolute Peace — complete quietude free from every trace of ignorance.",
    [
      "śam_4P"
    ]
  ],
  [
    585,
    62,
    "परायणम्",
    "parāyaṇam",
    "परायणम्",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "पर (supreme) + अयन (इण् 2P + ल्युट् 'goal/refuge'; णत्व 8.4.3 → परायणम्)",
    "The Highest Refuge and Ultimate Goal from which there is no return to sorrow.",
    [
      "i_2P"
    ]
  ],
  [
    586,
    63,
    "शुभाङ्गः",
    "śubhāṅgaḥ",
    "शुभाङ्गः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शुभ (शुभ 6P, शोभायाम् + क) + अङ्ग (limb/form; Bahuvrīhi)",
    "Of Auspicious, Enchantingly Graceful Form for serene meditation.",
    [
      "śubh_6P"
    ]
  ],
  [
    587,
    63,
    "शान्तिदः",
    "śāntidaḥ",
    "शान्तिदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शान्ति (शमु 4P + क्तिन्) + डुदाञ् (3U) + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "Bestower of Deep Inner Peace and Freedom from anxiety.",
    [
      "śam_4P",
      "dā_3U"
    ]
  ],
  [
    588,
    63,
    "स्रष्टा",
    "sraṣṭā",
    "स्रष्टा",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "सृज (6P, विसर्गे) + तृच् (Pāṇ. 3.1.133 & 6.1.58 अमागम → स्रष्टृ → स्रष्टा)",
    "The Cosmic Creator bringing forth all worlds at the dawn of every Kalpa.",
    [
      "sṛj_6P"
    ]
  ],
  [
    589,
    63,
    "कुमुदः",
    "kumudaḥ",
    "कुमुदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कु (Earth) + मुद (1A, हर्षे) + क ('कुं भूमिं मोदयति / कुयां मोदते इति कुमुदः')",
    "Delighting the Earth by His compassionate Avatāras (like a blooming night-lotus).",
    [
      "mud_1A"
    ]
  ],
  [
    590,
    63,
    "कुवलेशयः",
    "kuvaleśayaḥ",
    "कुवलेशयः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कुवल (waters encompassing Earth, Loc. कुवले) + शीङ् (2A, स्वप्ने) + अच् (Pāṇ. 3.2.15; Aluk Loc.)",
    "Reclining serenely upon the cosmic waters (and abiding inside the subtle nāḍīs of the heart).",
    [
      "śī_2A"
    ]
  ],
  [
    591,
    63,
    "गोहितः",
    "gohitaḥ",
    "गोहितो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गो (Earth / Cows / Vedas) + डुधाञ् (3U) + क्त (7.4.42 दधातेर्हिः → हितः 'benefactor')",
    "Ever-Devoted Benefactor of the Earth, gentle creatures, and Vedic wisdom.",
    [
      "dhā_3U"
    ]
  ],
  [
    592,
    63,
    "गोपतिः",
    "gopatiḥ",
    "गोपति",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गो (Earth / Cows / Senses) + पा (2P, रक्षणे) + डति (पतिः)",
    "Guardian Lord of Mother Earth and Sovereign of all living senses.",
    [
      "pā_2P"
    ]
  ],
  [
    593,
    63,
    "गोप्ता",
    "goptā",
    "र्गोप्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "गुपू (1P, रक्षणे) + तृच् (Pāṇ. 3.1.133 → गोप्तृ → गोप्ता)",
    "The Tireless Protector shielding the universe (and veiling Himself by Māyā from ego).",
    [
      "gup_1P"
    ]
  ],
  [
    594,
    63,
    "वृषभाक्षः",
    "vṛṣabhākṣaḥ",
    "वृषभाक्षो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वृषभ (वृषु 1P + अभच् 'showerer of Dharma/blessings') + अक्षि (ईक्ष 1A) + षच् (5.4.113)",
    "Whose Compassionate Eyes shower down Dharma and grace upon all who behold Him.",
    [
      "vṛṣ_1P",
      "īkṣ_1A"
    ]
  ],
  [
    595,
    63,
    "वृषप्रियः",
    "vṛṣapriyaḥ",
    "वृषप्रियः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वृष (वृषु 1P 'Dharma') + प्रिय (प्रीञ् 9U + क 'beloved'; Bahuvrīhi)",
    "Lover of Dharma — to whom righteousness is dearest, and who is dearest to the righteous.",
    [
      "prī_9U",
      "vṛṣ_1P"
    ]
  ],
  [
    596,
    64,
    "अनिवर्ती",
    "anivartī",
    "अनिवर्ती",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "नञ् + नि + वृतु (1A, वर्तने) + णिनि (Pāṇ. 3.2.78 → अनिवर्तिन् → अनिवर्ती)",
    "Never Retreating from protecting Dharma and sheltering His devotees.",
    [
      "vṛt_1A"
    ]
  ],
  [
    597,
    64,
    "निवृत्तात्मा",
    "nivṛttātmā",
    "निवृत्तात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "नि + वृतु (1A) + क्त (निवृत्त 'serenely turned inward') + आत्मन् (अत+मनिन्; Bahuvrīhi)",
    "Whose Mind is Eternally Turned Inward, completely free from outward sensory cravings.",
    [
      "vṛt_1A",
      "at_1P"
    ]
  ],
  [
    598,
    64,
    "संक्षेप्ता",
    "saṁkṣeptā",
    "संक्षेप्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "सम् + क्षिप (6U, प्रेरणे) + तृच् (Pāṇ. 3.1.133 → संक्षेप्तृ → संक्षेप्ता)",
    "He who gently folds the vast expanded universe back into subtle stillness at pralaya.",
    [
      "kṣip_6U"
    ]
  ],
  [
    599,
    64,
    "क्षेमकृत्",
    "kṣemakṛt",
    "क्षेमकृच्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "क्षेम (well-being/safekeeping) + डुकृञ् (8U) + क्विप् + तुक् (Pāṇ. 3.2.76; Upapada)",
    "Guardian of True Well-Being — safeguarding what devotees have gained (Gītā 9.22).",
    [
      "kṛ_8U"
    ]
  ],
  [
    600,
    64,
    "शिवः",
    "śivaḥ",
    "छिवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शीङ् (2A) + वन् (sandhi क्षेमकृत्+शिवः→क्षेमकृच्छिवः by 8.4.63; 'auspicious purifier')",
    "Supremely Auspicious — sanctifying hearts merely through remembrance of His name.",
    [
      "śī_2A"
    ]
  ],
  [
    601,
    64,
    "श्रीवत्सवक्षाः",
    "śrīvatsavakṣāḥ",
    "श्रीवत्सवक्षाः",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "श्रीवत्स (sacred auspicious curl on Viṣṇu's chest) + वक्षस् (chest; Bahuvrīhi)",
    "Bearing the Auspicious Śrīvatsa Emblem upon His radiant chest.",
    [
      "śri_1U"
    ]
  ],
  [
    602,
    64,
    "श्रीवासः",
    "śrīvāsaḥ",
    "श्रीवासः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "श्री (श्रिञ् 1U + क्विप्) + वस (1P, निवासे) + घञ् (वासः 'abode'; Bahuvrīhi)",
    "The Eternal Home where Goddess Śrī (Lakṣmī) joyfully abides forever.",
    [
      "vas_1P",
      "śri_1U"
    ]
  ],
  [
    603,
    64,
    "श्रीपतिः",
    "śrīpatiḥ",
    "श्रीपतिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "श्री (श्रिञ्+क्विप्) + पा (2P, रक्षणे) + डति (पतिः; Ṣaṣṭhī Tatpuruṣa)",
    "Beloved Consort of Goddess Śrī (Lakṣmī) and Lord of all auspiciousness.",
    [
      "pā_2P",
      "śri_1U"
    ]
  ],
  [
    604,
    64,
    "श्रीमतां वरः",
    "śrīmatāṁ varaḥ",
    "श्रीमतां वरः",
    "Gen. Pl. Masc. (षष्ठी बहु.) + Nom. Sg. Masc. (प्रथमा एक.)",
    "श्री + मतुप् (श्रीमत्, Gen. Pl. श्रीमताम्) · वृञ् (5U, वरणे) + अप् (वरः 'foremost/best')",
    "Foremost and Most Glorious among all beings endowed with spiritual splendor.",
    [
      "vṛ_5U",
      "śri_1U"
    ]
  ],
  [
    605,
    65,
    "श्रीदः",
    "śrīdaḥ",
    "श्रीदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "श्री (श्रिञ्+क्विप्) + डुदाञ् (3U, दाने) + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "Bestower of Spiritual Grace and True Prosperity upon devotees.",
    [
      "dā_3U",
      "śri_1U"
    ]
  ],
  [
    606,
    65,
    "श्रीशः",
    "śrīśaḥ",
    "श्रीशः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "श्री + ईश (2A, ऐश्वर्ये) + क (Ṣaṣṭhī Tatpuruṣa 'श्रियाः ईशः')",
    "Sovereign Lord of Goddess Śrī and all cosmic abundance.",
    [
      "īś_2A",
      "śri_1U"
    ]
  ],
  [
    607,
    65,
    "श्रीनिवासः",
    "śrīnivāsaḥ",
    "श्रीनिवासः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "श्री + नि + वस (1P, निवासे) + घञ् (Bahuvrīhi 'dwelling in glorious devotees / abode of Śrī')",
    "Abiding lovingly within noble, spiritually rich devotees — and the resting place of Śrī.",
    [
      "vas_1P",
      "śri_1U"
    ]
  ],
  [
    608,
    65,
    "श्रीनिधिः",
    "śrīnidhiḥ",
    "श्रीनिधिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "श्री + नि + डुधाञ् (3U) + कि (निधिः 'treasury'; Ṣaṣṭhī Tatpuruṣa)",
    "The Inexhaustible Treasury of all divine virtues and auspiciousness.",
    [
      "dhā_3U",
      "śri_1U"
    ]
  ],
  [
    609,
    65,
    "श्रीविभावनः",
    "śrīvibhāvanaḥ",
    "श्रीविभावनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "श्री + वि + भू (1P) + णिच् + ल्युट् (Pāṇ. 3.1.134 'distributing diverse blessings according to merit')",
    "Wise Dispenser of diverse blessings and spiritual growth to all beings.",
    [
      "bhū_1P",
      "śri_1U"
    ]
  ],
  [
    610,
    65,
    "श्रीधरः",
    "śrīdharaḥ",
    "श्रीधरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "श्री + धृञ् (1U, धारणे) + अच् (Upapada Tatpuruṣa 'bearing Goddess Śrī upon His heart')",
    "Bearer of Mother Śrī upon His chest, forever united with grace.",
    [
      "dhṛ_1U",
      "śri_1U"
    ]
  ],
  [
    611,
    65,
    "श्रीकरः",
    "śrīkaraḥ",
    "श्रीकरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "श्री + डुकृञ् (8U) + ट (Pāṇ. 3.2.21 'करोति श्रियं भक्तानाम्')",
    "Creator of Auspiciousness and Blessing for all who listen to or praise Him.",
    [
      "kṛ_8U",
      "śri_1U"
    ]
  ],
  [
    612,
    65,
    "श्रेयः",
    "śreyaḥ",
    "श्रेयः",
    "Nom. Sg. Neut. (प्रथमा एक., अस्-stem)",
    "प्रशस्य + ईयसुन् (Pāṇ. 5.3.60 'प्रशस्यस्य श्रः' → श्रेयस् → श्रेयः 'Highest Good / Mokṣa')",
    "The Highest Good (Śreyas) — eternal freedom and spiritual fulfillment (Kaṭha 1.2.1).",
    []
  ],
  [
    613,
    65,
    "श्रीमान्",
    "śrīmān",
    "श्रीमाँ",
    "Nom. Sg. Masc. (प्रथमा एक., मतुप्-stem)",
    "श्रिञ् (1U) + क्विप् (श्रीः) + मतुप् (sandhi श्रीमान्+लोक→श्रीमाँल्लोक by Pāṇ. 8.4.60 तोर्लि)",
    "Abundant in every supreme spiritual perfection.",
    [
      "śri_1U"
    ]
  ],
  [
    614,
    65,
    "लोकत्रयाश्रयः",
    "lokatrayāśrayaḥ",
    "ल्लोकत्रयाश्रयः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "लोकत्रय (three worlds) + आङ् + श्रिञ् (1U, सेवायाम्) + अच् (आश्रयः 'refuge/support')",
    "The Safe Refuge and Support of all three worlds (earth, mid-space, and heaven).",
    [
      "śri_1U"
    ]
  ],
  [
    615,
    66,
    "स्वक्षः",
    "svakṣaḥ",
    "स्वक्षः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + अक्षि (ईक्ष 1A) + समासान्त षच् (Pāṇ. 5.4.113; Bahuvrīhi 'of lovely lotus-eyes')",
    "Of Serene, Beautiful Eyes radiating compassion.",
    [
      "īkṣ_1A"
    ]
  ],
  [
    616,
    66,
    "स्वङ्गः",
    "svaṅgaḥ",
    "स्वङ्गः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + अङ्ग (graceful, symmetrical divine form; Bahuvrīhi)",
    "Of Harmonious, Supremely Graceful Form.",
    []
  ],
  [
    617,
    66,
    "शतानन्दः",
    "śatānandaḥ",
    "शतानन्दो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शत (countless/hundredfold) + आङ् + टुनदि (1P, समृद्धौ) + घञ् (आनन्दः; Bahuvrīhi)",
    "Manifesting Infinite Varieties of Bliss across every level of existence (Bṛhadāraṇyaka 4.3.32).",
    [
      "nand_1P"
    ]
  ],
  [
    618,
    66,
    "नन्दिः",
    "nandiḥ",
    "नन्दि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "टुनदि (1P, समृद्धौ) + इन् (Uṇādi → नन्दिः 'Pure Unalloyed Delight')",
    "Pure Delight Itself — the very essence of supreme spiritual joy.",
    [
      "nand_1P"
    ]
  ],
  [
    619,
    66,
    "ज्योतिर्गणेश्वरः",
    "jyotirgaṇeśvaraḥ",
    "र्ज्योतिर्गणेश्वरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ज्योतिस् (द्युत 1A + इसि) + गण (hosts of stars & celestial lights) + ईश (2A) + वरच्",
    "Sovereign Ruler of all hosts of luminous stars, suns, and celestial lights.",
    [
      "dyut_1A",
      "īś_2A"
    ]
  ],
  [
    620,
    66,
    "विजितात्मा",
    "vijitātmā",
    "विजितात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "वि + जि (1P, जये) + क्त (विजित 'completely mastered') + आत्मन् (अत+मनिन्; Bahuvrīhi)",
    "Perfectly Self-Mastered — sovereign over mind and faculties.",
    [
      "ji_1P",
      "at_1P"
    ]
  ],
  [
    621,
    66,
    "अविधेयात्मा",
    "avidheyātmā",
    "ऽविधेयात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "नञ् + वि + डुधाञ् (3U) + यत् (विधेय 'commanded' → अविधेय 'commanded by none') + आत्मन्",
    "Utterly Independent Self — subject to no external command (yet lovingly responsive to pure devotion).",
    [
      "dhā_3U",
      "at_1P"
    ]
  ],
  [
    622,
    66,
    "सत्कीर्तिः",
    "satkīrtiḥ",
    "सत्कीर्ति",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सत् (अस 2P + शतृ 'true/eternal') + कीर्ति (कॄत 10P, संशब्दने + क्तिन् 'glory'; Bahuvrīhi)",
    "Of Spotless, Eternal Glory sung across all ages.",
    [
      "kīrt_10P",
      "as_2P"
    ]
  ],
  [
    623,
    66,
    "छिन्नसंशयः",
    "chinnasaṁśayaḥ",
    "श्छिन्नसंशयः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "छिदिर् (7U, द्वैधीकरणे) + क्त (8.2.42 द्+त्→न्न → छिन्न) + सम् + शीङ् (2A) + अच् (संशयः 'doubt')",
    "Free from Every Doubt — directly knowing all Reality with crystal clarity (and dispelling seekers' doubts).",
    [
      "chid_7U",
      "śī_2A"
    ]
  ],
  [
    624,
    67,
    "उदीर्णः",
    "udīrṇaḥ",
    "उदीर्णः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "उत् + ईर (2A, गतौ) + क्त (Pāṇ. 8.2.42 & 8.4.2 णत्व → उदीर्णः 'exalted/transcendent')",
    "Supremely Exalted — rising high above every created being.",
    [
      "īr_2A"
    ]
  ],
  [
    625,
    67,
    "सर्वतश्चक्षुः",
    "sarvataścakṣuḥ",
    "सर्वतश्चक्षु",
    "Nom. Sg. Masc. (प्रथमा एक., उस्-stem)",
    "सर्वतः (Avyaya 'everywhere') + चक्षुस् (चक्षिङ् 2A + उसि Uṇādi 2.117 'eye'; Bahuvrīhi — Gītā 13.13)",
    "Whose All-Seeing Eyes face every direction simultaneously.",
    [
      "cakṣ_2A"
    ]
  ],
  [
    626,
    67,
    "अनीशः",
    "anīśaḥ",
    "रनीशः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अन्-) + ईश (2A, ऐश्वर्ये) + क (Bahuvrīhi 'नास्ति ईशः स्वामी यस्य सः')",
    "Having No Superior Master above Him — the Ultimate Sovereign.",
    [
      "īś_2A"
    ]
  ],
  [
    627,
    67,
    "शाश्वतस्थिरः",
    "śāśvatasthiraḥ",
    "शाश्वतस्थिरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शाश्वत (eternal) + स्थिर (ष्ठा 1P + किरच् 'immovable/unchanging'; Karmadhāraya)",
    "Eternally Unchanging — ever constant without a single trace of modification.",
    [
      "sthā_1P"
    ]
  ],
  [
    628,
    67,
    "भूशयः",
    "bhūśayaḥ",
    "भूशयो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भूः (Earth/shore) + शीङ् (2A, स्वप्ने) + अच् (Pāṇ. 3.2.15 'Śrī Rāma resting on Darbha grass by the ocean')",
    "Resting serenely on the Earth (as Śrī Rāma on the seashore awaiting the Ocean-god).",
    [
      "śī_2A",
      "bhū_1P"
    ]
  ],
  [
    629,
    67,
    "भूषणः",
    "bhūṣaṇaḥ",
    "भूषणो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भूष (1P, अलंकारे) + ल्युट् (Pāṇ. 3.1.134 'भूषयति जगत् स्वावतारैः')",
    "The Supreme Ornament who adorns and beautifies the entire cosmos through His Avatāras.",
    [
      "bhūṣ_1P"
    ]
  ],
  [
    630,
    67,
    "भूतिः",
    "bhūtiḥ",
    "भूति",
    "Nom. Sg. Fem. (प्रथमा एक., क्तिन्-stem)",
    "भू (1P, सत्तायाम्) + क्तिन् (Pāṇ. 3.3.94 → भूतिः 'Pure Existence / All-encompassing Glory')",
    "Pure Existence and the Fountain of all spiritual wealth and glory.",
    [
      "bhū_1P"
    ]
  ],
  [
    631,
    67,
    "विशोकः",
    "viśokaḥ",
    "र्विशोकः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि (विगतः) + शुच (1P, शोके) + घञ् (शोकः; Bahuvrīhi 'utterly free from grief')",
    "Completely Free from Sorrow — ever abiding in unbroken Bliss.",
    [
      "śuc_1P"
    ]
  ],
  [
    632,
    67,
    "शोकनाशनः",
    "śokanāśanaḥ",
    "शोकनाशनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शोक (शुच+घञ्) + णश (4P, अदर्शने) + णिच् + ल्युट् (Pāṇ. 3.1.134 'नाशयति शोकं भक्तानाम्')",
    "Gentle Dispeller of Grief — wiping away every sorrow of those who remember Him.",
    [
      "naś_4P",
      "śuc_1P"
    ]
  ],
  [
    633,
    68,
    "अर्चिष्मान्",
    "arciṣmān",
    "अर्चिष्मान",
    "Nom. Sg. Masc. (प्रथमा एक., मतुप्-stem)",
    "अर्च (1P, पूजायाम्/दीप्तौ) + इसि (अर्चिस् 'beam of light') + मतुप् (8.3.59 षत्व → अर्चिष्मान्)",
    "Radiant with Effulgent Beams — by whose light sun, moon, and stars shine (Kaṭha 2.2.15).",
    [
      "arc_1P"
    ]
  ],
  [
    634,
    68,
    "अर्चितः",
    "arcitaḥ",
    "र्चितः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अर्च (1P, पूजायाम्) + क्त (Pāṇ. 3.2.102 → अर्चितः 'reverently worshipped'; sandhi अर्चिष्मान्+अर्चितः)",
    "Reverently Worshipped by Brahmā, Śiva, and all seekers across the three worlds.",
    [
      "arc_1P"
    ]
  ],
  [
    635,
    68,
    "कुम्भः",
    "kumbhaḥ",
    "कुम्भो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कुम्भ (sacred vessel containing all creation 'कुम्भवत् सर्वमस्मिन् स्थितम्')",
    "The Sacred Cosmic Vessel in whom all worlds and treasures are safely contained.",
    []
  ],
  [
    636,
    68,
    "विशुद्धात्मा",
    "viśuddhātmā",
    "विशुद्धात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "वि + शुध (4P, शौचे) + क्त (8.2.40 ध्+त्→द्ध → विशुद्ध 'spotlessly pure') + आत्मन् (Bahuvrīhi)",
    "The Spotlessly Pure Self untouched by any blemish of the three guṇas.",
    [
      "śudh_4P",
      "at_1P"
    ]
  ],
  [
    637,
    68,
    "विशोधनः",
    "viśodhanaḥ",
    "विशोधनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + शुध (4P) + णिच् (Caus.) + ल्युट् (Pāṇ. 3.1.134 'विशोधयति पापानीति विशोधनः')",
    "The Supreme Purifier cleansing the heart instantly through remembrance.",
    [
      "śudh_4P"
    ]
  ],
  [
    638,
    68,
    "अनिरुद्धः",
    "aniruddhaḥ",
    "अनिरुद्धो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + नि + रुधिर् (7U, आवरणे) + क्त (8.2.40 → अनिरुद्धः 'never obstructed')",
    "The Unobstructed One — whose grace and will no obstacle can ever block.",
    [
      "rudh_7U"
    ]
  ],
  [
    639,
    68,
    "अप्रतिरथः",
    "apratirathaḥ",
    "ऽप्रतिरथः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + प्रति + रथ (rival charioteer; Bahuvrīhi 'without any rival or match')",
    "Matchless Sovereign Warrior without an equal or rival anywhere.",
    []
  ],
  [
    640,
    68,
    "प्रद्युम्नः",
    "pradyumnaḥ",
    "प्रद्युम्नो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + द्युम्न (द्युत 1A 'effulgence/spiritual wealth'; third Cosmic Vyūha Śrī Pradyumna)",
    "Śrī Pradyumna — overflowing with supreme spiritual splendor and wisdom.",
    [
      "dyut_1A"
    ]
  ],
  [
    641,
    68,
    "अमितविक्रमः",
    "amitavikramaḥ",
    "ऽमितविक्रमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + मा (2P) + क्त (अमित 'immeasurable') + वि + क्रमु (1P) + घञ् (Bahuvrīhi)",
    "Of Immeasurable Prowess and Cosmic Strides.",
    [
      "kram_1P",
      "mā_2P"
    ]
  ],
  [
    642,
    69,
    "कालनेमिनिहा",
    "kālaneminihā",
    "कालनेमिनिहा",
    "Nom. Sg. Masc. (प्रथमा एक., हन्-stem)",
    "कालनेमि (mighty asura / wheel of time) + नि + हन (2P) + क्विप् (Pāṇ. 3.2.87 → निहा)",
    "Vanquisher of the tyrant Kālanemi (and liberator from the binding wheel of Time).",
    [
      "han_2P"
    ]
  ],
  [
    643,
    69,
    "वीरः",
    "vīraḥ",
    "वीरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वी (2P, गतिव्याप्त्यादिषु) + रक् (Uṇādi 2.13 → वीरः 'fearless hero')",
    "The Fearless Hero defending righteousness in every age.",
    [
      "vī_2P"
    ]
  ],
  [
    644,
    69,
    "शौरिः",
    "śauriḥ",
    "शौरिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शूर (शूर 10A) + इञ् (Taddhita Apatya Pāṇ. 4.1.95 'born in the noble lineage of Śūra')",
    "Śrī Śauri — illustrious Scion of the Śūra dynasty (Śrī Kṛṣṇa).",
    [
      "śūr_10A"
    ]
  ],
  [
    645,
    69,
    "शूरजनेश्वरः",
    "śūrajaneśvaraḥ",
    "शूरजनेश्वरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शूर (valiant) + जन (जनी 4A + अच्) + ईश (2A) + वरच् (Ṣaṣṭhī Tatpuruṣa)",
    "Sovereign Lord of all valiant heroes and celestial guardians (Indra, etc.).",
    [
      "īś_2A",
      "śūr_10A",
      "jan_4A"
    ]
  ],
  [
    646,
    69,
    "त्रिलोकात्मा",
    "trilokātmā",
    "त्रिलोकात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "त्रिलोक (the three worlds) + आत्मन् (अत 1P + मनिन्; Ṣaṣṭhī Tatpuruṣa)",
    "The Indwelling Self permeating all three worlds non-differently.",
    [
      "at_1P"
    ]
  ],
  [
    647,
    69,
    "त्रिलोकेशः",
    "trilokeśaḥ",
    "त्रिलोकेशः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "त्रिलोक + ईश (2A, ऐश्वर्ये) + क (Ṣaṣṭhī Tatpuruṣa)",
    "Supreme Ruler who sustains and governs all three worlds.",
    [
      "īś_2A"
    ]
  ],
  [
    648,
    69,
    "केशवः",
    "keśavaḥ",
    "केशवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "केश (radiant solar/cosmic rays) + व (Taddhita Pāṇ. 5.2.109 'whose rays illuminate the cosmos')",
    "Śrī Keśava — whose luminous rays sustain the cosmos (and Sovereign of Brahmā & Śiva).",
    []
  ],
  [
    649,
    69,
    "केशिहा",
    "keśihā",
    "केशिहा",
    "Nom. Sg. Masc. (प्रथमा एक., हन्-stem)",
    "केशिन् (asura Keśī) + हन (2P) + क्विप् (Pāṇ. 3.2.87 → हा; Upapada)",
    "Slayer of the asura Keśī in Vṛndāvana, freeing the land from terror.",
    [
      "han_2P"
    ]
  ],
  [
    650,
    69,
    "हरिः",
    "hariḥ",
    "हरिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "हृञ् (1U, हरणे) + इ (Uṇādi 4.119 'हरति संसारं सकारणं पापानि च इति हरिः')",
    "Śrī Hari — the Compassionate Remover of all sorrow, karma, and worldly bondage.",
    [
      "hṛ_1U"
    ]
  ],
  [
    651,
    70,
    "कामदेवः",
    "kāmadevaḥ",
    "कामदेवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "काम (कमु 1A + घञ् 'cherished') + देव (दिवु 4P + अच्; Karmadhāraya)",
    "The Beloved Radiant Lord earnestly sought by all seekers of the four Puruṣārthas.",
    [
      "kam_1A",
      "div_4P"
    ]
  ],
  [
    652,
    70,
    "कामपालः",
    "kāmapālaḥ",
    "कामपालः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "काम (noble aspirations) + पाल (10P, रक्षणे) + अच् (Upapada Tatpuruṣa)",
    "Protector and Fulfiller of the righteous aspirations of His devotees.",
    [
      "pāl_10P",
      "kam_1A"
    ]
  ],
  [
    653,
    70,
    "कामी",
    "kāmī",
    "कामी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "काम (कमु 1A + घञ्) + इनि (Pāṇ. 5.2.115 → कामिन् 'full of fulfilled bliss')",
    "Eternally Fulfilled in His own infinite Bliss (Āptakāma).",
    [
      "kam_1A"
    ]
  ],
  [
    654,
    70,
    "कान्तः",
    "kāntaḥ",
    "कान्तः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कमु (1A, कान्तौ) + क्त (Pāṇ. 6.4.15 → कान्तः 'supremely enchanting')",
    "Of Supreme, Enchanting Beauty capturing the hearts of all.",
    [
      "kam_1A"
    ]
  ],
  [
    655,
    70,
    "कृतागमः",
    "kṛtāgamaḥ",
    "कृतागमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कृत (डुकृञ्+क्त) + आङ् + गमॢ (1P) + अच् (आगमः 'sacred scripture/Veda'; Bahuvrīhi)",
    "Author and Revealer of the sacred Vedas, Āgamas, and Smṛtis.",
    [
      "gam_1P",
      "kṛ_8U"
    ]
  ],
  [
    656,
    70,
    "अनिर्देश्यवपुः",
    "anirdeśyavapuḥ",
    "अनिर्देश्यवपु",
    "Nom. Sg. Masc. (प्रथमा एक., उस्-stem)",
    "नञ् + निर् + दिश (6U) + ण्यत् + वपुस् (डुवप् 1U + उसि; Bahuvrīhi)",
    "Of Transcendent, Indefinable Form beyond finite description.",
    [
      "diś_6U",
      "vap_1U"
    ]
  ],
  [
    657,
    70,
    "विष्णुः",
    "viṣṇuḥ",
    "र्विष्णु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विषॢ (3U, व्याप्तौ) + नुक् (Uṇādi 3.39 'वेवेष्टि व्याप्नोति रोदसी')",
    "Śrī Viṣṇu — pervading heaven, earth, and every conscious heart.",
    [
      "viṣ_3U"
    ]
  ],
  [
    658,
    70,
    "वीरः",
    "vīraḥ",
    "र्वीरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वी (2P, गतिव्याप्त्यादिषु) + रक् (Uṇādi 2.13 → वीरः)",
    "The Dynamic, Ever-Moving Hero of boundless spiritual vitality.",
    [
      "vī_2P"
    ]
  ],
  [
    659,
    70,
    "अनन्तः",
    "anantaḥ",
    "ऽनन्तो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + अन्त (free from limits of space, time & substance — Taittirīya 2.1.1)",
    "The Infinite One — utterly boundless in time, space, and attributes.",
    []
  ],
  [
    660,
    70,
    "धनञ्जयः",
    "dhanañjayaḥ",
    "धनञ्जयः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "धन (treasure/spiritual wealth) + जि (1P, जये) + खच् (Pāṇ. 3.2.46 + मुम् → धनञ्जयः)",
    "Conqueror of True Spiritual Wealth (manifested as Arjuna among Pāṇḍavas, Gītā 10.37).",
    [
      "ji_1P"
    ]
  ],
  [
    661,
    71,
    "ब्रह्मण्यः",
    "brahmaṇyaḥ",
    "ब्रह्मण्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ब्रह्मन् (बृहि 1P, वृद्धौ + मनिन् 'Vedas, Tapas, Truth, Sages') + यत् (Pāṇ. 5.1.5 'तस्मै हितम्')",
    "Ever-Gracious Patron and Protector of the Vedas, Tapas, Truth, and wise seekers.",
    [
      "bṛh_1P"
    ]
  ],
  [
    662,
    71,
    "ब्रह्मकृत्",
    "brahmakṛt",
    "ब्रह्मकृद्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ब्रह्मन् (बृहि+मनिन्) + डुकृञ् (8U) + क्विप् + तुक् (Pāṇ. 3.2.76)",
    "Originator of the Vedas, Creator of Tapas, and Inspirer of sacred contemplation.",
    [
      "kṛ_8U",
      "bṛh_1P"
    ]
  ],
  [
    663,
    71,
    "ब्रह्मा",
    "brahmā",
    "ब्रह्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "बृहि (1P, वृद्धौ) + मनिन् (Uṇādi 4.145 → ब्रह्मन् Masc. 'Creator Brahmā')",
    "Manifesting as the Four-Faced Creator Brahmā to bring forth the worlds.",
    [
      "bṛh_1P"
    ]
  ],
  [
    664,
    71,
    "ब्रह्म",
    "brahma",
    "ब्रह्म",
    "Nom. Sg. Neut. (प्रथमा एक., अन्-stem)",
    "बृहि (1P, वृद्धौ) + मनिन् (Uṇādi 4.145 → ब्रह्मन् Neut. 'The Infinite Absolute')",
    "The Infinite Absolute Reality itself — Satyam, Jñānam, Anantam.",
    [
      "bṛh_1P"
    ]
  ],
  [
    665,
    71,
    "ब्रह्मविवर्धनः",
    "brahmavivardhanaḥ",
    "ब्रह्मविवर्धनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ब्रह्मन् (Vedas/Tapas/Knowledge) + वि + वृधु (1A, वृद्धौ) + णिच् + ल्युट् (Pāṇ. 3.1.134)",
    "He who nurtures and expands Vedic wisdom, spiritual discipline, and inner clarity.",
    [
      "vṛdh_1A",
      "bṛh_1P"
    ]
  ],
  [
    666,
    71,
    "ब्रह्मवित्",
    "brahmavit",
    "ब्रह्मविद्",
    "Nom. Sg. Masc. (प्रथमा एक., द्-stem)",
    "ब्रह्मन् (Vedas/Absolute) + विद (2P, ज्ञाने) + क्विप् (Pāṇ. 3.2.76 → विद्)",
    "The True Knower of the innermost meaning of the Vedas.",
    [
      "vid_2P",
      "bṛh_1P"
    ]
  ],
  [
    667,
    71,
    "ब्राह्मणः",
    "brāhmaṇaḥ",
    "ब्राह्मणो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ब्रह्मन् (बृहि+मनिन्) + अण् (Taddhita → ब्राह्मणः 'teacher of Vedic wisdom')",
    "Illuminating the world through the lineage of wise Vedic teachers.",
    [
      "bṛh_1P"
    ]
  ],
  [
    668,
    71,
    "ब्रह्मी",
    "brahmī",
    "ब्रह्मी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "ब्रह्मन् + इनि (Pāṇ. 5.2.115 → ब्रह्मिन् → ब्रह्मी 'possessor of all Vedic glories')",
    "Ever Endowed with the full radiance of Vedic knowledge, austerity, and truth.",
    [
      "bṛh_1P"
    ]
  ],
  [
    669,
    71,
    "ब्रह्मज्ञः",
    "brahmajñaḥ",
    "ब्रह्मज्ञो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ब्रह्मन् + ज्ञा (9P, अवबोधने) + क (Pāṇ. 3.2.3 'आत्मभूतं वेदं जानाति')",
    "Intimately Knowing the Vedas as His own very Self.",
    [
      "jñā_9P",
      "bṛh_1P"
    ]
  ],
  [
    670,
    71,
    "ब्राह्मणप्रियः",
    "brāhmaṇapriyaḥ",
    "ब्राह्मणप्रियः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ब्राह्मण (knowers of Brahman) + प्रिय (प्रीञ् 9U + क 'beloved'; Bahuvrīhi)",
    "Deeply Beloved by all knowers of Brahman — and loving them as His own heart.",
    [
      "prī_9U",
      "bṛh_1P"
    ]
  ],
  [
    671,
    72,
    "महाक्रमः",
    "mahākramaḥ",
    "महाक्रमो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + क्रमु (1P, पादविक्षेपे) + घञ् (क्रमः 'mighty stride/cosmic order'; Bahuvrīhi)",
    "Of Majestic Cosmic Strides and Grand Universal Rhythm.",
    [
      "kram_1P"
    ]
  ],
  [
    672,
    72,
    "महाकर्मा",
    "mahākarmā",
    "महाकर्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "महत् + कर्मन् (डुकृञ् 8U + मनिन् 'grand cosmic works'; Bahuvrīhi)",
    "Performer of Monumental Cosmic Works — creating and sustaining entire universes.",
    [
      "kṛ_8U"
    ]
  ],
  [
    673,
    72,
    "महातेजाः",
    "mahātejāḥ",
    "महातेजा",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "महत् + तेजस् (तिज 1A + असुन् 'radiant splendor'; Bahuvrīhi)",
    "Of Supreme, Dazzling Effulgence illuminating the sun, moon, and stars.",
    [
      "tij_1A"
    ]
  ],
  [
    674,
    72,
    "महोरगः",
    "mahoragaḥ",
    "महोरगः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + उरस् (chest) + गमॢ (1P) + ड (उरगः 'great serpent' — Vāsuki/Ananta, Gītā 10.28)",
    "Manifesting as the Great Cosmic Serpent Ananta-Śeṣa.",
    [
      "gam_1P"
    ]
  ],
  [
    675,
    72,
    "महाक्रतुः",
    "mahākratuḥ",
    "महाक्रतु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + क्रतु (डुकृञ् 8U + कतु 'great Vedic sacrifice'; Karmadhāraya)",
    "The Great Sacred Sacrifice (like Aśvamedha) sanctifying all creation.",
    [
      "kṛ_8U"
    ]
  ],
  [
    676,
    72,
    "महायज्वा",
    "mahāyajvā",
    "र्महायज्वा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "महत् + यज (1U, देवपूजायाम्) + क्वनिप् (Pāṇ. 3.2.103 'सुयजोर्ङ्वनिप्' → यज्वन् → यज्वा)",
    "The Foremost Sacrificer performing noble Yajñas for universal welfare (Lokasaṅgraha).",
    [
      "yaj_1U"
    ]
  ],
  [
    677,
    72,
    "महायज्ञः",
    "mahāyajñaḥ",
    "महायज्ञो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + यज्ञ (यज 1U + नङ् 3.3.90; Gītā 10.25 'यज्ञानां जपयज्ञोऽस्मि')",
    "The Supreme Sacrifice of Sacred Contemplation and Japa.",
    [
      "yaj_1U"
    ]
  ],
  [
    678,
    72,
    "महाहविः",
    "mahāhaviḥ",
    "महाहविः",
    "Nom. Sg. Neut. (प्रथमा एक., इः-stem)",
    "महत् + हविस् (हु 3P, दानादनयोः + इसि Uṇādi 2.107 'oblation'; Gītā 4.24 'ब्रह्मार्पणं ब्रह्म हविः')",
    "The Supreme Sacred Oblation offered into the fire of pure Consciousness.",
    [
      "hu_3P"
    ]
  ],
  [
    679,
    73,
    "स्तव्यः",
    "stavyaḥ",
    "स्तव्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ष्टुञ् (2U, स्तुतौ) + यत् (Pāṇ. 3.1.97 → स्तव्यः 'supremely worthy of praise')",
    "Supremely Worthy of Praise by all sages, Devas, and devotees.",
    [
      "stu_2U"
    ]
  ],
  [
    680,
    73,
    "स्तवप्रियः",
    "stavapriyaḥ",
    "स्तवप्रियः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्तव (ष्टुञ् 2U + अप्) + प्रिय (प्रीञ् 9U + क; Bahuvrīhi)",
    "Delighting in Sincere Hymns of Devotion from humble hearts.",
    [
      "stu_2U",
      "prī_9U"
    ]
  ],
  [
    681,
    73,
    "स्तोत्रम्",
    "stotram",
    "स्तोत्रं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "ष्टुञ् (2U, स्तुतौ) + ष्ट्रन् (Pāṇ. 3.2.182 → स्तोत्रम् 'sacred hymn of praise')",
    "Himself the Sacred Hymn that celebrates His luminous attributes.",
    [
      "stu_2U"
    ]
  ],
  [
    682,
    73,
    "स्तुतिः",
    "stutiḥ",
    "स्तुतिः",
    "Nom. Sg. Fem. (प्रथमा एक., क्तिन्-stem)",
    "ष्टुञ् (2U, स्तुतौ) + क्तिन् (Pāṇ. 3.3.94 → स्तुतिः 'act of heartfelt praise')",
    "The Very Act of Loving Adoration and Praise.",
    [
      "stu_2U"
    ]
  ],
  [
    683,
    73,
    "स्तोता",
    "stotā",
    "स्तोता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "ष्टुञ् (2U, स्तुतौ) + तृच् (Pāṇ. 3.1.133 → स्तोतृ → स्तोता 'the praiser')",
    "Even the Praiser Himself — abiding as the innermost voice of every devotee.",
    [
      "stu_2U"
    ]
  ],
  [
    684,
    73,
    "रणप्रियः",
    "raṇapriyaḥ",
    "रणप्रियः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "रण (रण 1P, शब्दे 'battle for Dharma') + प्रिय (प्रीञ् 9U + क; Bahuvrīhi)",
    "Eager Champion in Every Battle for Dharma, wielding divine weapons for universal peace.",
    [
      "raṇ_1P",
      "prī_9U"
    ]
  ],
  [
    685,
    73,
    "पूर्णः",
    "pūrṇaḥ",
    "पूर्णः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पॄ (9P, पालनपूरणयोः) + क्त (Pāṇ. 8.2.42 & 7.1.102 → पूर्णः 'eternally full')",
    "Eternally Full and Complete (Īśāvāsya Śānti 'पूर्णमदः पूर्णमिदम्').",
    [
      "pṝ_9P"
    ]
  ],
  [
    686,
    73,
    "पूरयिता",
    "pūrayitā",
    "पूरयिता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "पूरी (10P, आप्यायने) + तृच् (Pāṇ. 3.1.133 → पूरयितृ → पूरयिता 'fulfiller')",
    "The Generous Fulfiller who fills every sincere devotee's heart with joy and abundance.",
    [
      "pūr_10P"
    ]
  ],
  [
    687,
    73,
    "पुण्यः",
    "puṇyaḥ",
    "पुण्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुण (6P, कर्मणि शुभे) + यत् ('पुण्यं करोति स्मरताम् / स्वयं पावनः')",
    "Supremely Sanctifying — bestowing merit and inner purity upon mere remembrance.",
    [
      "puṇ_6P"
    ]
  ],
  [
    688,
    73,
    "पुण्यकीर्तिः",
    "puṇyakīrtiḥ",
    "पुण्यकीर्ति",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुण्य (पुण 6P + यत्) + कीर्ति (कॄत 10P + क्तिन् 'glory/fame'; Bahuvrīhi)",
    "Of Sanctifying Fame — whose sacred stories purify all who hear or tell them.",
    [
      "kīrt_10P",
      "puṇ_6P"
    ]
  ],
  [
    689,
    73,
    "अनामयः",
    "anāmayaḥ",
    "रनामयः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + आङ् + अम (1P, रोगे) + अच् (आमयः 'ailment/distress'; Bahuvrīhi)",
    "Ever-Healthy and Untouched by Affliction — free from physical or mental distress.",
    [
      "am_1P"
    ]
  ],
  [
    690,
    74,
    "मनोजवः",
    "manojavaḥ",
    "मनोजव",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मनस् (मन 4A + असुन्) + जु (1P, वेगे) + अच् (जवः 'swiftness' — Bahuvrīhi 'swift as thought')",
    "Swift as Mind — omnipresent everywhere in the very instant of a thought.",
    [
      "man_4A",
      "ju_1P"
    ]
  ],
  [
    691,
    74,
    "तीर्थकरः",
    "tīrthakaraḥ",
    "स्तीर्थकरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "तीर्थ (तॄ 1P + थक् 'sacred wisdom/crossing') + डुकृञ् (8U) + ट (Pāṇ. 3.2.21)",
    "Creator and Teacher of all Fourteen Sacred Sciences (Vidyās) that carry souls across saṁsāra.",
    [
      "tṝ_1P",
      "kṛ_8U"
    ]
  ],
  [
    692,
    74,
    "वसुरेताः",
    "vasuretāḥ",
    "वसुरेता",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "वसु (golden/effulgent, वस 1P) + रेतस् (रीङ् 4A + असुन्+तुट् 'seed'; Bahuvrīhi)",
    "Of Golden Cosmic Seed — source of the radiant universe (Hiraṇyagarbha).",
    [
      "rī_4A",
      "vas_1P"
    ]
  ],
  [
    693,
    74,
    "वसुप्रदः (1st)",
    "vasupradaḥ",
    "वसुप्रदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वसु (वस 1P + उ 'prosperity/treasure') + प्र + डुदाञ् (3U) + क (Pāṇ. 3.2.3)",
    "Generous Giver of rightful prosperity and abundance to all householders and devotees.",
    [
      "dā_3U",
      "vas_1P"
    ]
  ],
  [
    694,
    74,
    "वसुप्रदः (2nd)",
    "vasupradaḥ",
    "वसुप्रदो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वसु (the highest treasure = Mokṣa) + प्र + डुदाञ् (3U) + क (Upapada Tatpuruṣa)",
    "Bestower of the Ultimate Treasure — Supreme Liberation (Mokṣa) itself.",
    [
      "dā_3U",
      "vas_1P"
    ]
  ],
  [
    695,
    74,
    "वासुदेवः",
    "vāsudevaḥ",
    "वासुदेवो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वसु (वस 1P + उ) + अण् (वासु) + देव (दिवु 4P + अच्; Son of Vasudeva & All-Indwelling Lord)",
    "Śrī Vāsudeva — beloved Son of Vasudeva and the All-Pervading Luminous Lord.",
    [
      "vas_1P",
      "div_4P"
    ]
  ],
  [
    696,
    74,
    "वसुः",
    "vasuḥ",
    "वसु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वस (1P, निवासे) + उ (Uṇādi 1.10 'वसन्ति अस्मिन् सर्वाणि भूतानि')",
    "The Universal Home in whom every creature dwells securely.",
    [
      "vas_1P"
    ]
  ],
  [
    697,
    74,
    "वसुमनाः",
    "vasumanāḥ",
    "र्वसुमना",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "वसु (treasure/all beings) + मनस् (मन 4A + असुन्; Bahuvrīhi 'equanimous, noble mind')",
    "Of Noble, Serene, Equanimous Mind beholding all beings impartially.",
    [
      "man_4A",
      "vas_1P"
    ]
  ],
  [
    698,
    74,
    "हविः",
    "haviḥ",
    "हविः",
    "Nom. Sg. Neut. (प्रथमा एक., इः-stem)",
    "हु (3P, दानादनयोः) + इसि (Uṇādi 2.107 → हविस् 'sacred oblation')",
    "The Sacred Oblation itself, sanctifying every offering made in love.",
    [
      "hu_3P"
    ]
  ],
  [
    699,
    75,
    "सद्गतिः",
    "sadgatiḥ",
    "सद्गतिः",
    "Nom. Sg. Fem. (प्रथमा एक., क्तिन्-stem)",
    "सत् (अस 2P + शतृ 'the wise/good') + गमॢ (1P) + क्तिन् (Pāṇ. 3.3.94 → गतिः 'goal/path')",
    "The Highest Goal attained by the wise — and the Pure Noble Path itself.",
    [
      "gam_1P",
      "as_2P"
    ]
  ],
  [
    700,
    75,
    "सत्कृतिः",
    "satkṛtiḥ",
    "सत्कृतिः",
    "Nom. Sg. Fem. (प्रथमा एक., क्तिन्-stem)",
    "सत् (noble/good) + डुकृञ् (8U) + क्तिन् (Pāṇ. 3.3.94 → कृतिः 'righteous deed')",
    "Pure Righteous Action — whose cosmic deeds uplift the entire universe.",
    [
      "kṛ_8U",
      "as_2P"
    ]
  ],
  [
    701,
    75,
    "सत्ता",
    "sattā",
    "सत्ता",
    "Nom. Sg. Fem. (प्रथमा एक., आ-stem)",
    "अस (2P, भुवि) + शतृ (सत्) + तल् + टाप् (Taddhita Bhāva Pāṇ. 5.1.119 → सत्ता 'Pure Beingness')",
    "Pure Existence (Sattā) — the one non-dual Beingness underlying all diversity.",
    [
      "as_2P"
    ]
  ],
  [
    702,
    75,
    "सद्भूतिः",
    "sadbhūtiḥ",
    "सद्भूतिः",
    "Nom. Sg. Fem. (प्रथमा एक., क्तिन्-stem)",
    "सत् (unchanging Truth) + भू (1P) + क्तिन् (भूतिः 'unbroken Conscious Existence/Glory')",
    "Unbroken, Eternal Conscious Splendor — ever-shining Reality.",
    [
      "bhū_1P",
      "as_2P"
    ]
  ],
  [
    703,
    75,
    "सत्परायणः",
    "satparāyaṇaḥ",
    "सत्परायणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सत् (the virtuous/wise) + पर + अयन (इण् 2P + ल्युट् 'supreme refuge'; णत्व 8.4.3)",
    "The Supreme Refuge cherished above all else by the wise and truthful.",
    [
      "i_2P",
      "as_2P"
    ]
  ],
  [
    704,
    75,
    "शूरसेनः",
    "śūrasenaḥ",
    "शूरसेनो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शूर (शूर 10A 'valiant') + सेना (army of heroic devotees like Hanumān & Arjuna; Bahuvrīhi)",
    "Commander of Valiant, Heroic Forces defending righteousness.",
    [
      "śūr_10A"
    ]
  ],
  [
    705,
    75,
    "यदुश्रेष्ठः",
    "yaduśreṣṭhaḥ",
    "यदुश्रेष्ठः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "यदु (Yadu dynasty) + श्रेष्ठ (प्रशस्य + इष्ठन् Pāṇ. 5.3.60 'foremost')",
    "Foremost Jewel of the Yadu Dynasty (Śrī Kṛṣṇa).",
    []
  ],
  [
    706,
    75,
    "सन्निवासः",
    "sannivāsaḥ",
    "सन्निवासः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सत् (the wise/good) + नि + वस (1P, निवासे) + घञ् (Pāṇ. 3.3.18 'home of the virtuous')",
    "The Serene Sanctuary and Abode where all noble souls dwell in peace.",
    [
      "vas_1P",
      "as_2P"
    ]
  ],
  [
    707,
    75,
    "सुयामुनः",
    "suyāmunaḥ",
    "सुयामुनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + यमुना (sacred river Yamunā) + अण् (Taddhita 'gracing the sacred banks of the Yamunā')",
    "Surrounded by Devoted Companions on the serene banks of the sacred Yamunā (Vṛndāvana).",
    []
  ]
]""")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    if (Path.cwd() / "dhatus.json").exists():
        return Path.cwd()
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\apply_vsn_batch_05_s61_75.py")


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
        next_v = max(cur_v, 51)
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
    print(f"Śrī Viṣṇu Sahasranāma Batch 5  : Ślokas 61–75 ({len(NAMES)} names traced · #567–#707)")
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
    print('  git commit -m "Add Viṣṇu Sahasranāma Batch 5 (Ślokas 61-75, Names 567-707) scriptural usages & Pāṇinian derivations"')
    print("  git push")


if __name__ == "__main__":
    main()
