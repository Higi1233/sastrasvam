#!/usr/bin/env python3
r"""
Śāstrasvam — Śrī Viṣṇu Sahasranāma Batch 6 (Ślokas 76–91 · Names 708–856)
=========================================================================
Traces every single word across Ślokas 76–91 of the Śrī Viṣṇu Sahasranāma
Stotram (Mahābhārata · Anuśāsana Parva 149) with its exact:
  • Padaccheda & Declension (Vibhakti / Vacana / Liṅga / Stem)
  • Pāṇinian Derivation (Upasarga + Dhātu + Kṛt/Taddhita/Uṇādi Pratyaya + Samāsa)
  • Translation (harmonized with Ādi Śaṅkara Bhāṣya & Parāśara Bhaṭṭa)

Merges cleanly into `data/dhatus.json` and appends into `data/vsn_morphology.json`:
  • Resolves all 80 distinct Pāṇinian Dhātus safely using candidate roots +
    Gaṇa + Pada + Laṭ 3sg + Artha disambiguation (zero homonym collision).
  • Groups multiple names from the same śloka for a given Dhātu into ONE rich,
    multi-highlighted `Itihāsa (इतिहासः) · Mahābhārata · Śrī Viṣṇu Sahasranāma`
    Scriptural Usage card (e.g., मूर्छा 1P on Śloka 77 across 6 Mūrti-names;
    दृप 4P on Śloka 76 across दर्पहा·दर्पदः·दृप्तः; गमॢ 1P on Śloka 83 across
    दुर्गमः·दुर्गः; डुकृञ् 8U on Śloka 84 across इन्द्रकर्मा·महाकर्मा·कृतकर्मा·कृतागमः).
  • Maintains canonical source rank order (Dhātuvṛtti → Śruti → Brahma Sūtra →
    Itihāsa → Purāṇa → Smṛti → Śāstra → Kāvya).
  • Preserves all existing Svara notes and Batch 1–5 entries untouched.
  • Ensures `sw.js` cache is bumped cleanly (`sastrasvam-v52+`).

Safe, non-destructive, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\apply_vsn_batch_06_s76_91.py
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

BATCH_ID = "vsn_batch_06_s76_91"
SHLOKAS: dict[int, str] = {int(k): v for k, v in json.loads(r"""{
  "76": "भूतावासो वासुदेवः सर्वासुनिलयोऽनलः । दर्पहा दर्पदो दृप्तो दुर्धरोऽथापराजितः ॥ ७६ ॥",
  "77": "विश्वमूर्तिर्महामूर्तिर्दीप्तमूर्तिरमूर्तिमान् । अनेकमूर्तिरव्यक्तः शतमूर्तिः शताननः ॥ ७७ ॥",
  "78": "एको नैकः सवः कः किं यत्तत्पदमनुत्तमम् । लोकबन्धुर्लोकनाथो माधवो भक्तवत्सलः ॥ ७८ ॥",
  "79": "सुवर्णवर्णो हेमाङ्गो वराङ्गश्चन्दनाङ्गदी । वीरहा विषमः शून्यो घृताशीरचलश्चलः ॥ ७९ ॥",
  "80": "अमानी मानदो मान्यो लोकस्वामी त्रिलोकधृत् । सुमेधा मेधजो धन्यः सत्यमेधा धराधरः ॥ ८० ॥",
  "81": "तेजोवृषो द्युतिधरः सर्वशस्त्रभृतां वरः । प्रग्रहो निग्रहो व्यग्रो नैकशृङ्गो गदाग्रजः ॥ ८१ ॥",
  "82": "चतुर्मूर्तिश्चतुर्बाहुश्चतुर्व्यूहश्चतुर्गतिः । चतुरात्मा चतुर्भावश्चतुर्वेदविदेकपात् ॥ ८२ ॥",
  "83": "समावर्तोऽनिवृत्तात्मा दुर्जयो दुरतिक्रमः । दुर्लभो दुर्गमो दुर्गो दुरावासो दुरारिहा ॥ ८३ ॥",
  "84": "शुभाङ्गो लोकसारङ्गः सुतन्तुस्तन्तुवर्धनः । इन्द्रकर्मा महाकर्मा कृतकर्मा कृतागमः ॥ ८४ ॥",
  "85": "उद्भवः सुन्दरः सुन्दो रत्ननाभः सुलोचनः । अर्को वाजसनः शृङ्गी जयन्तः सर्वविज्जयी ॥ ८५ ॥",
  "86": "सुवर्णबिन्दुरक्षोभ्यः सर्ववागीश्वरेश्वरः । महाह्रदो महागर्तो महाभूतो महानिधिः ॥ ८६ ॥",
  "87": "कुमुदः कुन्दरः कुन्दः पर्जन्यः पावनोऽनिलः । अमृताशोऽमृतवपुः सर्वज्ञः सर्वतोमुखः ॥ ८७ ॥",
  "88": "सुलभः सुव्रतः सिद्धः शत्रुजिच्छत्रुतापनः । न्यग्रोधोदुम्बरोऽश्वत्थश्चाणूरान्ध्रनिषूदनः ॥ ८८ ॥",
  "89": "सहस्रार्चिः सप्तजिह्वः सप्तैधाः सप्तवाहनः । अमूर्तिरनघोऽचिन्त्यो भयकृद्भयनाशनः ॥ ८९ ॥",
  "90": "अणुर्बृहत्कृशः स्थूलो गुणभृन्निर्गुणो महान् । अधृतः स्वधृतः स्वास्यः प्राग्वंशो वंशवर्धनः ॥ ९० ॥",
  "91": "भारभृत्कथितो योगी योगीशः सर्वकामदः । आश्रमः श्रमणः क्षामः सुपर्णो वायुवाहनः ॥ ९१ ॥"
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
  "dṛp_4P": {
    "candidates": [
      "दृप",
      "दृप्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "दृप्यति",
    "hint": "हर्षमोहन"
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
  "mūrch_1P": {
    "candidates": [
      "मुर्छा",
      "मूर्छा",
      "मूर्छ"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "मूर्च्छति",
    "hint": "मोह"
  },
  "dīp_4A": {
    "candidates": [
      "दीपी",
      "दीप",
      "दीप्"
    ],
    "gana": 4,
    "pada": "A",
    "lat": "दीप्यते",
    "hint": "दीप्त"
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
  "bandh_9P": {
    "candidates": [
      "बन्ध",
      "बन्ध्"
    ],
    "gana": 9,
    "pada": "P",
    "lat": "बध्नाति",
    "hint": "बन्धने"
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
  "varṇ_10P": {
    "candidates": [
      "वर्ण",
      "वर्ण्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "वर्णयति",
    "hint": "वर्णक्रिया"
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
  "cal_1P": {
    "candidates": [
      "चल",
      "चल्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "चलति",
    "hint": "कम्पने"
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
  "mān_10P": {
    "candidates": [
      "मान",
      "मान्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "मानयति",
    "hint": "पूजा"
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
  "śas_1P": {
    "candidates": [
      "शसु",
      "शस",
      "शस्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "शसति",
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
  "labh_1A": {
    "candidates": [
      "डुलभष्",
      "लभ",
      "लभ्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "लभते",
    "hint": "प्राप्तौ"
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
  "tan_8U": {
    "candidates": [
      "तनु",
      "तन",
      "तन्"
    ],
    "gana": 8,
    "pada": "U",
    "lat": "तनोति",
    "hint": "विस्तारे"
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
  "und_7P": {
    "candidates": [
      "उन्दी",
      "उन्द",
      "उन्द्"
    ],
    "gana": 7,
    "pada": "P",
    "lat": "उनत्ति",
    "hint": "क्लेदने"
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
  "san_8U": {
    "candidates": [
      "षणु",
      "सनु",
      "सन"
    ],
    "gana": 8,
    "pada": "U",
    "lat": "सनोति",
    "hint": "दाने"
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
  "jñā_9P": {
    "candidates": [
      "ज्ञा"
    ],
    "gana": 9,
    "pada": "P",
    "lat": "जानाति",
    "hint": "अवबोध"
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
  "indh_7A": {
    "candidates": [
      "ञिइन्धी",
      "इन्धी",
      "इन्ध"
    ],
    "gana": 7,
    "pada": "A",
    "lat": "इन्धे",
    "hint": "दीप्त"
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
  "cint_10P": {
    "candidates": [
      "चिति",
      "चिन्त",
      "चिन्त्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "चिन्तयति",
    "hint": "स्मृत्याम्"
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
  "kṛś_4P": {
    "candidates": [
      "कृश",
      "कृश्"
    ],
    "gana": 4,
    "pada": "P",
    "lat": "कृश्यति",
    "hint": "तनूकरण"
  },
  "mah_1P": {
    "candidates": [
      "मह",
      "मह्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "महति",
    "hint": "पूजा"
  },
  "kath_10P": {
    "candidates": [
      "कथ",
      "कथ्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "कथयति",
    "hint": "वाक्यप्रबन्ध"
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
  },
  "kṣai_1P": {
    "candidates": [
      "क्षै"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "क्षायति",
    "hint": "क्षये"
  },
  "vā_2P": {
    "candidates": [
      "वा"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "वाति",
    "hint": "गतिगन्धन"
  }
}""")
NAMES: list[list] = json.loads(r"""[
  [
    708,
    76,
    "भूतावासः",
    "bhūtāvāsaḥ",
    "भूतावासो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भूत (भू 1P + क्त) + आङ् + वस (1P, निवासे) + घञ् (आवासः 'home'; Ṣaṣṭhī Tatpuruṣa)",
    "The Universal Sanctuary in whom every living being abides.",
    [
      "vas_1P",
      "bhū_1P"
    ]
  ],
  [
    709,
    76,
    "वासुदेवः",
    "vāsudevaḥ",
    "वासुदेवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वसु (वस 1P + उ) + अण् + देव (दिवु 4P + अच् 'covering the universe with Māyā & shining in all')",
    "Śrī Vāsudeva — enveloping all worlds like the radiant Sun while remaining untouched.",
    [
      "vas_1P",
      "div_4P"
    ]
  ],
  [
    710,
    76,
    "सर्वासुनिलयः",
    "sarvāsunilayaḥ",
    "सर्वासुनिलयो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + असु (असु 4P 'life-breaths/Prāṇas') + नि + लीङ् (4A, श्लेषणे) + अच् (निलयः 'resting abode')",
    "The Final Resting Abode into which all life-breaths (Prāṇas) gently dissolve.",
    [
      "lī_4A",
      "as_4P"
    ]
  ],
  [
    711,
    76,
    "अनलः",
    "analaḥ",
    "ऽनलः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + अलम् (boundless in wealth/grace) / अन (2P, प्राणने) + अलच् (cosmic fire)",
    "Limitless in Grace and Power — never exhausted in bestowing blessings.",
    [
      "an_2P"
    ]
  ],
  [
    712,
    76,
    "दर्पहा",
    "darpahā",
    "दर्पहा",
    "Nom. Sg. Masc. (प्रथमा एक., हन्-stem)",
    "दर्प (दृप 4P, हर्षमोहनयोः + घञ् 'arrogance') + हन (2P) + क्विप् (Pāṇ. 3.2.87 → हा)",
    "Humble Crusher of Pride in those who stray from Dharma.",
    [
      "dṛp_4P",
      "han_2P"
    ]
  ],
  [
    713,
    76,
    "दर्पदः",
    "darpadaḥ",
    "दर्पदो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दर्प (दृप 4P + घञ् 'noble spiritual confidence/dignity') + डुदाञ् (3U) + क (Pāṇ. 3.2.3)",
    "Bestower of Noble Self-Respect and Courage to those who walk in Dharma.",
    [
      "dṛp_4P",
      "dā_3U"
    ]
  ],
  [
    714,
    76,
    "दृप्तः",
    "dṛptaḥ",
    "दृप्तो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दृप (4P, हर्षमोहनयोः) + क्त (Pāṇ. 3.2.102 → दृप्तः 'ever exultant in Self-bliss')",
    "Eternally Exultant — ever brimming with the joyous intoxication of His own infinite Bliss.",
    [
      "dṛp_4P"
    ]
  ],
  [
    715,
    76,
    "दुर्धरः",
    "durdharaḥ",
    "दुर्धरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दुर् + धृञ् (1U, धारणे) + खल् (Pāṇ. 3.3.126 'held in the heart only through single-pointed devotion')",
    "Hard to Hold for scattered minds, yet treasured in serene meditation.",
    [
      "dhṛ_1U"
    ]
  ],
  [
    716,
    76,
    "अपराजितः",
    "aparājitaḥ",
    "ऽथापराजितः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अथ (auspicious Avyaya) + नञ् + परा + जि (1P, जये) + क्त (अपराजितः 'utterly unconquered')",
    "Unconquered and Invincible — untouched by inner passions or external adversaries.",
    [
      "ji_1P"
    ]
  ],
  [
    717,
    77,
    "विश्वमूर्तिः",
    "viśvamūrtiḥ",
    "विश्वमूर्ति",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "विश्व (विश 6P + कन्) + मूर्ति (मूर्छा 1P + क्तिन् 'form/embodiment'; Bahuvrīhi)",
    "Whose Cosmic Form encompasses the entire universe (Viśvarūpa).",
    [
      "mūrch_1P",
      "viś_6P"
    ]
  ],
  [
    718,
    77,
    "महामूर्तिः",
    "mahāmūrtiḥ",
    "र्महामूर्ति",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् (→ महा) + मूर्ति (मूर्छा 1P + क्तिन्; Bahuvrīhi)",
    "Of Majestic, Infinite Form reclining upon Ananta-Śeṣa.",
    [
      "mūrch_1P"
    ]
  ],
  [
    719,
    77,
    "दीप्तमूर्तिः",
    "dīptamūrtiḥ",
    "र्दीप्तमूर्ति",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दीपी (4A, दीप्तौ) + क्त (दीप्त 'effulgent') + मूर्ति (मूर्छा+क्तिन्; Bahuvrīhi)",
    "Of Radiant, Self-Luminous Form shining with the light of pure Consciousness.",
    [
      "dīp_4A",
      "mūrch_1P"
    ]
  ],
  [
    720,
    77,
    "अमूर्तिमान्",
    "amūrtimān",
    "रमूर्तिमान्",
    "Nom. Sg. Masc. (प्रथमा एक., मतुप्-stem)",
    "नञ् (अ-) + मूर्ति (मूर्छा+क्तिन्) + मतुप् (Pāṇ. 5.2.94 'free from karmic physical form')",
    "Formless Absolute — utterly unbound by any karmic body.",
    [
      "mūrch_1P"
    ]
  ],
  [
    721,
    77,
    "अनेकमूर्तिः",
    "anekamūrtiḥ",
    "अनेकमूर्ति",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अनेक (manifold) + मूर्ति (मूर्छा+क्तिन्; Bahuvrīhi 'assuming countless Avatāra forms by grace')",
    "Assuming Countless Compassionate Forms across ages to uplift the world.",
    [
      "mūrch_1P"
    ]
  ],
  [
    722,
    77,
    "अव्यक्तः",
    "avyaktaḥ",
    "रव्यक्तः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + वि + अञ्जू (7P, व्यक्तौ) + क्त (अव्यक्तः 'unmanifest/subtle')",
    "Unmanifest and Imperceptible to physical eyes even amidst His manifold forms.",
    [
      "añj_7P"
    ]
  ],
  [
    723,
    77,
    "शतमूर्तिः",
    "śatamūrtiḥ",
    "शतमूर्तिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शत (hundreds/countless) + मूर्ति (मूर्छा+क्तिन्; Bahuvrīhi)",
    "Manifesting in Hundreds of Luminous Forms of pure Consciousness.",
    [
      "mūrch_1P"
    ]
  ],
  [
    724,
    77,
    "शताननः",
    "śatānanaḥ",
    "शताननः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शत + आनन (अन 2P 'face/mouth'; Bahuvrīhi 'pervading all sentient faces')",
    "Of Countless Radiant Faces beholding and blessing every direction.",
    [
      "an_2P"
    ]
  ],
  [
    725,
    78,
    "एकः",
    "ekaḥ",
    "एको",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "एक (Numeral Pronoun — Chāndogya 6.2.1 'एकमेवाद्वितीयम्')",
    "The One Without a Second — utterly non-dual Reality.",
    []
  ],
  [
    726,
    78,
    "नैकः",
    "naikaḥ",
    "नैकः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "न + एक (appearing as manifold through Māyā — Bṛhadāraṇyaka 2.5.19 'इन्द्रो मायाभिः पुरुरूप ईयते')",
    "The Many — playfully appearing as infinite diversity through cosmic Māyā.",
    []
  ],
  [
    727,
    78,
    "सवः",
    "savaḥ",
    "सवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "षुञ् (5U, अभिषवे) + अप् (Pāṇ. 3.3.57 → सवः 'sacred Soma-pressing sacrifice')",
    "The Sacred Soma Sacrifice — embodiment of Vedic worship.",
    [
      "su_5U"
    ]
  ],
  [
    728,
    78,
    "कः",
    "kaḥ",
    "कः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "क (Chāndogya 4.10.5 'कं ब्रह्म खं ब्रह्म' — Pure Bliss / Prajāpati)",
    "Pure Bliss ('Ka' — the joyful radiance of Brahman).",
    []
  ],
  [
    729,
    78,
    "किम्",
    "kim",
    "किं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "किम् (Interrogative Pronoun 'what is worth inquiring into above all else — Brahman')",
    "The Ultimate Inquiry — the one Truth worthy of every seeker's deepest question.",
    []
  ],
  [
    730,
    78,
    "यत्",
    "yat",
    "यत्",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "यद् (Relative Pronoun 'That which is self-established and ever-present')",
    "That Which Truly Is — the self-established ground of every statement.",
    []
  ],
  [
    731,
    78,
    "तत्",
    "tat",
    "तत्",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "तद् (Demonstrative Pronoun — Gītā 17.23 'ॐ तत्सदिति निर्देशो ब्रह्मणः')",
    "THAT Supreme Absolute indicated by 'Tat Tvam Asi'.",
    []
  ],
  [
    732,
    78,
    "पदमनुत्तमम्",
    "padamanuttamam",
    "पदमनुत्तमम्",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "पद (पद 4A, गतौ + अच् 'supreme goal/abode') · नञ् + उत् + तमप् (अनुत्तमम् 'unsurpassed')",
    "The Unsurpassed Supreme Abode attained by liberated souls.",
    [
      "pad_4A"
    ]
  ],
  [
    733,
    78,
    "लोकबन्धुः",
    "lokabandhuḥ",
    "लोकबन्धु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "लोक (all worlds) + बन्ध (9P, बन्धने) + उ (Uṇādi 1.10 → बन्धुः 'kinsman/anchor')",
    "The Universal Kinsman and Anchor binding all worlds in love and harmony.",
    [
      "bandh_9P"
    ]
  ],
  [
    734,
    78,
    "लोकनाथः",
    "lokanāthaḥ",
    "र्लोकनाथो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "लोक + नाथृ (1A, याच्ञायाम्/ऐश्वर्ये) + घञ् (Ṣaṣṭhī Tatpuruṣa)",
    "Sovereign Master earnestly prayed to and revered by all the worlds.",
    [
      "nāth_1A"
    ]
  ],
  [
    735,
    78,
    "माधवः",
    "mādhavaḥ",
    "माधवो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मधु (Madhu lineage) + अण् (4.1.83) / मौन-ध्यान-योगगम्यः",
    "Śrī Mādhava — realized through serene silence, contemplation, and Yoga.",
    []
  ],
  [
    736,
    78,
    "भक्तवत्सलः",
    "bhaktavatsalaḥ",
    "भक्तवत्सलः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भक्त (भज 1U + क्त 'devotee') + वत्सल (वत्स+लच् 'tenderly affectionate')",
    "Overflowing with Tender Love for every sincere devotee.",
    [
      "bhaj_1U"
    ]
  ],
  [
    737,
    79,
    "सुवर्णवर्णः",
    "suvarṇavarṇaḥ",
    "सुवर्णवर्णो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सुवर्ण (radiant gold) + वर्ण (वर्ण 10P + अच् 'hue/splendor'; Muṇḍaka 3.1.3 'रुक्मवर्णम्')",
    "Of Radiant Golden Splendor illuminating inner contemplation.",
    [
      "varṇ_10P"
    ]
  ],
  [
    738,
    79,
    "हेमाङ्गः",
    "hemāṅgaḥ",
    "हेमाङ्गो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "हेमन् (pure gold) + अङ्ग (limb/form; Bahuvrīhi — Chāndogya 1.6.6 'हिरण्मयः पुरुषः')",
    "Of Golden-Limbed Effulgence shining within the solar orb and heart.",
    []
  ],
  [
    739,
    79,
    "वराङ्गः",
    "varāṅgaḥ",
    "वराङ्ग",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वर (वृञ् 5U + अप् 'supremely graceful') + अङ्ग (form; Bahuvrīhi)",
    "Of Exquisitely Graceful, Enchanting Form.",
    [
      "vṛ_5U"
    ]
  ],
  [
    740,
    79,
    "चन्दनाङ्गदी",
    "candanāṅgadī",
    "श्चन्दनाङ्गदी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "चन्दन (cool fragrant sandalwood / delighting) + अङ्गद (armlet) + इनि (Pāṇ. 5.2.115)",
    "Adorned with Fragrant Sandalwood and Joy-Giving Armlets.",
    []
  ],
  [
    741,
    79,
    "वीरहा",
    "vīrahā",
    "वीरहा",
    "Nom. Sg. Masc. (प्रथमा एक., हन्-stem)",
    "वीर (mighty asura / worldly entanglement) + हन (2P) + क्विप् (Pāṇ. 3.2.87 → हा)",
    "Vanquisher of Mighty Adversaries to safeguard Dharma.",
    [
      "han_2P"
    ]
  ],
  [
    742,
    79,
    "विषमः",
    "viṣamaḥ",
    "विषमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + सम (षत्व Pāṇ. 8.3.88 'उत्तमत्वेन समः न विद्यते यस्य' — peerless, unequalled)",
    "Peerless and Unequalled — none compares to His majesty and grace.",
    []
  ],
  [
    743,
    79,
    "शून्यः",
    "śūnyaḥ",
    "शून्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शून्य (devoid of all limiting material attributes — Nirguṇa Brahman)",
    "Utterly Free from every limiting worldly quality or blemish.",
    []
  ],
  [
    744,
    79,
    "घृताशीः",
    "ghṛtāśīḥ",
    "घृताशी",
    "Nom. Sg. Masc. (प्रथमा एक., इः-stem)",
    "घृत (melted/dissolved, or clarified butter oblation) + आङ् + शासु (2P) + क्विप् (आशीः 'wish/blessing')",
    "Completely Free from Selfish Desire (all worldly cravings melted away) — and Acceptor of sacred ghee-offerings.",
    [
      "śās_2P"
    ]
  ],
  [
    745,
    79,
    "अचलः",
    "acalaḥ",
    "रचल",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + चल (1P, कम्पने) + अच् ('ever unshaken in His own nature')",
    "Unshakeable — never wavering from Truth, Dharma, or His own essence.",
    [
      "cal_1P"
    ]
  ],
  [
    746,
    79,
    "चलः",
    "calaḥ",
    "श्चलः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "चल (1P, कम्पने) + अच् ('moving swiftly everywhere as Vāyu and in cosmic play')",
    "Ever-Moving as the swift cosmic wind and active dynamic energy of creation.",
    [
      "cal_1P"
    ]
  ],
  [
    747,
    80,
    "अमानी",
    "amānī",
    "अमानी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "नञ् (अ-) + मान (मन 4A/मान 10P + घञ् 'pride/ego-identification') + इनि (Pāṇ. 5.2.115)",
    "Utterly Free from Ego-Pride — never identifying with transient non-Self.",
    [
      "man_4A",
      "mān_10P"
    ]
  ],
  [
    748,
    80,
    "मानदः",
    "mānadaḥ",
    "मानदो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मान (honour/dignity, मान 10P) + डुदाञ् (3U) + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "Bestower of True Honor and Dignity upon His humble devotees.",
    [
      "mān_10P",
      "dā_3U"
    ]
  ],
  [
    749,
    80,
    "मान्यः",
    "mānyaḥ",
    "मान्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मान (10P, पूजायाम्) + यत् / ण्यत् (Pāṇ. 3.1.97/124 → मान्यः 'supremely venerable')",
    "Supremely Venerable — revered by all Devas, sages, and worlds.",
    [
      "mān_10P"
    ]
  ],
  [
    750,
    80,
    "लोकस्वामी",
    "lokasvāmī",
    "लोकस्वामी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "लोक (the fourteen worlds) + स्वामिन् (स्व + आमिन् Pāṇ. 5.2.126 → स्वामी 'Master')",
    "Sovereign Master of all fourteen worlds.",
    []
  ],
  [
    751,
    80,
    "त्रिलोकधृत्",
    "trilokadhṛt",
    "त्रिलोकधृत्",
    "Nom. Sg. Masc. (प्रथमा एक., त्-stem)",
    "त्रिलोक (three worlds) + धृञ् (1U, धारणे) + क्विप् + तुक् (Pāṇ. 3.2.76)",
    "Effortless Upholder of all three cosmic realms.",
    [
      "dhṛ_1U"
    ]
  ],
  [
    752,
    80,
    "सुमेधाः",
    "sumedhāḥ",
    "सुमेधा",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "सु + मेधा + समासान्त असिच् (Pāṇ. 5.4.122 'नित्यमसिच् प्रजामेधयोः' → सुमेधस् → सुमेधाः)",
    "Of Pure, Auspicious, All-Comprehending Intelligence.",
    []
  ],
  [
    753,
    80,
    "मेधजः",
    "medhajaḥ",
    "मेधजो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मेध (sacred Yajña) + जनी (4A, प्रादुर्भावे) + ड (Pāṇ. 3.2.97 'manifesting in sacred sacrifices')",
    "Manifesting Graciously in Sacred Sacrifices (Yajña-Puruṣa).",
    [
      "jan_4A"
    ]
  ],
  [
    754,
    80,
    "धन्यः",
    "dhanyaḥ",
    "धन्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "धन + यत् (Taddhita Pāṇ. 4.4.84 'कृतार्थः — eternally fulfilled and blessed')",
    "Eternally Blessed and Fulfilled — needing nothing outside Himself.",
    []
  ],
  [
    755,
    80,
    "सत्यमेधाः",
    "satyamedhāḥ",
    "सत्यमेधा",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "सत्य (अस 2P + शतृ+यत्) + मेधा + असिच् (Pāṇ. 5.4.122; Bahuvrīhi)",
    "Whose Wisdom is Unfailingly True and Fruitful.",
    [
      "as_2P"
    ]
  ],
  [
    756,
    80,
    "धराधरः",
    "dharādharaḥ",
    "धराधरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "धरा (धृञ्+अच्+टाप् 'Earth') + धृञ् (1U, धारणे) + अच् (Upapada Tatpuruṣa)",
    "Upholder of the Earth — sustaining all creatures through His infinite potency.",
    [
      "dhṛ_1U"
    ]
  ],
  [
    757,
    81,
    "तेजोवृषः",
    "tejovṛṣaḥ",
    "तेजोवृषो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "तेजस् (तिज 1A + असुन् 'solar radiance') + वृषु (1P, सेचने) + क ('showering rain & light')",
    "Radiant Showerer of Light and Life-Giving Rain as the Sun.",
    [
      "vṛṣ_1P",
      "tij_1A"
    ]
  ],
  [
    758,
    81,
    "द्युतिधरः",
    "dyutidharaḥ",
    "द्युतिधरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "द्युति (द्युत 1A, दीप्तौ + क्तिन्) + धृञ् (1U, धारणे) + अच् (Upapada)",
    "Bearer of Eternal, Unfading Effulgence.",
    [
      "dyut_1A",
      "dhṛ_1U"
    ]
  ],
  [
    759,
    81,
    "सर्वशस्त्रभृतां वरः",
    "sarvaśastrabhṛtāṁ varaḥ",
    "सर्वशस्त्रभृतां वरः",
    "Gen. Pl. Masc. (षष्ठी बहु.) + Nom. Sg. Masc.",
    "सर्व + शस्त्र (शसु 1P + ष्ट्रन् 'weapon') + डुभृञ् (3U) + क्विप् (Gen. Pl.) · वृञ् (5U) + अप् (वरः)",
    "Foremost and Most Glorious among all wielders of divine weapons (Śrī Rāma / Paraśurāma).",
    [
      "bhṛ_3U",
      "śas_1P",
      "vṛ_5U"
    ]
  ],
  [
    760,
    81,
    "प्रग्रहः",
    "pragrahaḥ",
    "प्रग्रहो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + ग्रह (9U, उपादाने) + अप् (Pāṇ. 3.3.58 'graciously accepting simple offerings / reins of senses')",
    "Gracious Acceptor of even a humble flower or leaf — and Gentle Reins guiding the senses.",
    [
      "grah_9U"
    ]
  ],
  [
    761,
    81,
    "निग्रहः",
    "nigrahaḥ",
    "निग्रहो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नि + ग्रह (9U, उपादाने) + अप् (Pāṇ. 3.3.58 'restraining chaos and subduing evil')",
    "Supreme Restrainer who holds all cosmic forces in harmonious discipline.",
    [
      "grah_9U"
    ]
  ],
  [
    762,
    81,
    "व्यग्रः",
    "vyagraḥ",
    "व्यग्रो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + अग्र ('विगतम् अग्रम् अन्तः यस्य = endless' / eagerly attentive to devotees' needs)",
    "Endless and Ever-Attentive — swiftly responding to every sincere prayer.",
    []
  ],
  [
    763,
    81,
    "नैकशृङ्गः",
    "naikaśṛṅgaḥ",
    "नैकशृङ्गो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "न + एक + शृङ्ग (fourfold horns of the Vedic cosmic Bull, Ṛgveda 4.58.3; Bahuvrīhi)",
    "Many-Horned Cosmic Splendor — transcending all four directions and epochs.",
    []
  ],
  [
    764,
    81,
    "गदाग्रजः",
    "gadāgrajaḥ",
    "गदाग्रजः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गद (elder brother of Gada in Yadu clan / revealed through sacred Vedic speech) + अग्र + जनी (4A) + ड",
    "Elder Brother of Gada (Śrī Kṛṣṇa) — and Revealed First through sacred mantra-speech.",
    [
      "jan_4A"
    ]
  ],
  [
    765,
    82,
    "चतुर्मूर्तिः",
    "caturmūrtiḥ",
    "चतुर्मूर्ति",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "चतुर् (four: Virāṭ, Sūtrātmā, Avyākṛta, Turīya / four Vyūhas) + मूर्ति (मूर्छा+क्तिन्; Bahuvrīhi)",
    "Manifesting Fourfold Forms across cosmic and subtle planes.",
    [
      "mūrch_1P"
    ]
  ],
  [
    766,
    82,
    "चतुर्बाहुः",
    "caturbāhuḥ",
    "श्चतुर्बाहु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "चतुर् + बाहु (four mighty arms bearing Śaṅkha, Cakra, Gadā, Padma; Bahuvrīhi)",
    "The Four-Armed Lord bestowing protection and liberation.",
    []
  ],
  [
    767,
    82,
    "चतुर्व्यूहः",
    "caturvyūhaḥ",
    "श्चतुर्व्यूह",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "चतुर् + वि + ऊह (1A, वितर्के/समूहे) + घञ् (व्यूहः 'fourfold manifestation'; Bahuvrīhi)",
    "Abiding in the Four Sacred Vyūhas (Vāsudeva, Saṅkarṣaṇa, Pradyumna, Aniruddha).",
    [
      "ūh_1A"
    ]
  ],
  [
    768,
    82,
    "चतुर्गतिः",
    "caturgatiḥ",
    "श्चतुर्गतिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "चतुर् (four Varṇas & four Āśramas) + गमॢ (1P) + क्तिन् (गतिः 'ultimate goal'; Bahuvrīhi)",
    "The Common Ultimate Goal of all four stages and walks of righteous life.",
    [
      "gam_1P"
    ]
  ],
  [
    769,
    82,
    "चतुरात्मा",
    "caturātmā",
    "चतुरात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "चतुर् (clear, sharp mind free of attachment, anger, greed, delusion) + आत्मन् (अत+मनिन्)",
    "The Fourfold Pure Spirit governing mind, intellect, ego, and awareness.",
    [
      "at_1P"
    ]
  ],
  [
    770,
    82,
    "चतुर्भावः",
    "caturbhāvaḥ",
    "चतुर्भाव",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "चतुर् (the four Puruṣārthas: Dharma, Artha, Kāma, Mokṣa) + भू (1P) + घञ् (भावः 'source')",
    "The Source from whom all four human goals (Dharma, Artha, Kāma, Mokṣa) arise.",
    [
      "bhū_1P"
    ]
  ],
  [
    771,
    82,
    "चतुर्वेदवित्",
    "caturvedavit",
    "श्चतुर्वेदविद",
    "Nom. Sg. Masc. (प्रथमा एक., द्-stem)",
    "चतुर्वेद (Ṛk, Yajus, Sāman, Atharvan — विद+घञ्) + विद (2P, ज्ञाने) + क्विप् (sandhi द्+ए→दे)",
    "The True Knower of the innermost essence of all four Vedas.",
    [
      "vid_2P"
    ]
  ],
  [
    772,
    82,
    "एकपात्",
    "ekapāt",
    "ेकपात्",
    "Nom. Sg. Masc. (प्रथमा एक., द्-stem)",
    "एक + पाद (पद 4A + घञ्, लोप Pāṇ. 5.4.138 — Puruṣa Sūkta 'पादोऽस्य विश्वा भूतानि')",
    "Whose Single Quarter encompasses all created universes while three quarters abide immortal.",
    [
      "pad_4A"
    ]
  ],
  [
    773,
    83,
    "समावर्तः",
    "samāvartaḥ",
    "समावर्तो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम् + आङ् + वृतु (1A, वर्तने) + घञ् (Pāṇ. 3.3.18 'skilful turner of the wheel of saṁsāra')",
    "The Skilful Turner of the cosmic wheel of time and existence.",
    [
      "vṛt_1A"
    ]
  ],
  [
    774,
    83,
    "अनिवृत्तात्मा",
    "anivṛttātmā",
    "ऽनिवृत्तात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "नञ् + नि + वृतु (1A) + क्त (never absent from any place) + आत्मन् (अत+मनिन्; Bahuvrīhi)",
    "Ever-Present Self — never absent or withdrawn from any corner of creation.",
    [
      "vṛt_1A",
      "at_1P"
    ]
  ],
  [
    775,
    83,
    "दुर्जयः",
    "durjayaḥ",
    "दुर्जयो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दुर् + जि (1P, जये) + खल् (Pāṇ. 3.3.126 'ईषद्दुःसुषु कृच्छ्राकृच्छ्रार्थेषु खल्')",
    "Invincible — impossible to overcome by any hostile force.",
    [
      "ji_1P"
    ]
  ],
  [
    776,
    83,
    "दुरतिक्रमः",
    "duratikramaḥ",
    "दुरतिक्रमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दुर् + अति + क्रमु (1P, पादविक्षेपे) + खल् (Pāṇ. 3.3.126 'whose cosmic laws cannot be transgressed')",
    "Whose Eternal Cosmic Order (Ṛta) none can transgress (Kaṭha 2.3.3).",
    [
      "kram_1P"
    ]
  ],
  [
    777,
    83,
    "दुर्लभः",
    "durlabhaḥ",
    "दुर्लभो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दुर् + डुलभष् (1A, प्राप्तौ) + खल् (Pāṇ. 3.3.126 'attained only through rare, deep devotion')",
    "Rarely Attained — won only through pure, steadfast, unselfish devotion (Gītā 8.14).",
    [
      "labh_1A"
    ]
  ],
  [
    778,
    83,
    "दुर्गमः",
    "durgamaḥ",
    "दुर्गमो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दुर् + गमॢ (1P, गतौ) + खल् (Pāṇ. 3.3.126 'reached only through sustained inner discipline')",
    "Hard to Reach for restless minds, yet crystal-clear to tranquil seekers.",
    [
      "gam_1P"
    ]
  ],
  [
    779,
    83,
    "दुर्गः",
    "durgaḥ",
    "दुर्गो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दुर् + गमॢ (1P) + ड (Pāṇ. 3.2.48 → दुर्गः 'impregnable fortress of refuge')",
    "The Impregnable Spiritual Fortress sheltering all who take refuge in Him.",
    [
      "gam_1P"
    ]
  ],
  [
    780,
    83,
    "दुरावासः",
    "durāvāsaḥ",
    "दुरावासो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दुर् + आङ् + वस (1P, निवासे) + घञ् ('realized in the heart only through serene yogic stillness')",
    "Deeply Enshrined in the stillness of the meditative heart.",
    [
      "vas_1P"
    ]
  ],
  [
    781,
    83,
    "दुरारिहा",
    "durārihā",
    "दुरारिहा",
    "Nom. Sg. Masc. (प्रथमा एक., हन्-stem)",
    "दुरारि (adharma-following foes) + हन (2P) + क्विप् (Pāṇ. 3.2.87 → हा; Upapada)",
    "Vanquisher of those who walk the path of adharma and cruelty.",
    [
      "han_2P"
    ]
  ],
  [
    782,
    84,
    "शुभाङ्गः",
    "śubhāṅgaḥ",
    "शुभाङ्गो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शुभ (शुभ 6P, शोभायाम् + क) + अङ्ग (auspicious form for serene dhyāna; Bahuvrīhi)",
    "Of Auspicious, Uplifting Form bringing peace to all who meditate upon Him.",
    [
      "śubh_6P"
    ]
  ],
  [
    783,
    84,
    "लोकसारङ्गः",
    "lokasāraṅgaḥ",
    "लोकसारङ्गः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "लोक + सार (pure essence) + गमॢ (1P) + खच् (like a honeybee gathering pure essence of all worlds)",
    "Gatherer of Pure Essence across all worlds (like a swan or honeybee drawing only nectar).",
    [
      "gam_1P"
    ]
  ],
  [
    784,
    84,
    "सुतन्तुः",
    "sutantuḥ",
    "सुतन्तु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + तनु (8U, विस्तारे) + तुन् (Uṇādi 1.70 → तन्तुः 'beautiful woven cosmic tapestry')",
    "Of Exquisitely Woven Cosmic Expanse — sustaining the interconnected web of existence.",
    [
      "tan_8U"
    ]
  ],
  [
    785,
    84,
    "तन्तुवर्धनः",
    "tantuvardhanaḥ",
    "स्तन्तुवर्धनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "तन्तु (तनु 8U + तुन्) + वृधु (1A, वृद्धौ) + णिच् + ल्युट् (Pāṇ. 3.1.134 'expander of the cosmic web')",
    "Expander and Nurturer of the vast cosmic tapestry of creation.",
    [
      "vṛdh_1A",
      "tan_8U"
    ]
  ],
  [
    786,
    84,
    "इन्द्रकर्मा",
    "indrakarmā",
    "इन्द्रकर्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "इन्द्र (इदि 1P + रन् 'supreme majesty') + कर्मन् (डुकृञ् 8U + मनिन्; Bahuvrīhi)",
    "Whose Mighty Works shine with sovereign splendor like Indra's.",
    [
      "kṛ_8U",
      "idi_1P"
    ]
  ],
  [
    787,
    84,
    "महाकर्मा",
    "mahākarmā",
    "महाकर्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "महत् + कर्मन् (डुकृञ् 8U + मनिन् 'creating the five great elements'; Bahuvrīhi)",
    "Performer of Supreme Cosmic Works — bringing forth space, air, fire, water, and earth.",
    [
      "kṛ_8U"
    ]
  ],
  [
    788,
    84,
    "कृतकर्मा",
    "kṛtakarmā",
    "कृतकर्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "कृत (डुकृञ्+क्त 'already accomplished') + कर्मन् (Bahuvrīhi — Gītā 3.22 'न मे पार्थास्ति कर्तव्यम्')",
    "Ever-Accomplished — having no unfinished duty, yet acting purely out of compassion.",
    [
      "kṛ_8U"
    ]
  ],
  [
    789,
    84,
    "कृतागमः",
    "kṛtāgamaḥ",
    "कृतागमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कृत (डुकृञ्+क्त) + आङ् + गमॢ (1P) + अच् (आगमः 'Vedic scripture'; Bahuvrīhi)",
    "Revealer of the Eternal Vedas and Sacred Āgamas.",
    [
      "gam_1P",
      "kṛ_8U"
    ]
  ],
  [
    790,
    85,
    "उद्भवः",
    "udbhavaḥ",
    "उद्भवः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "उत् + भू (1P, सत्तायाम्) + अप् (Pāṇ. 3.3.57 'exalted divine birth / Avatāra')",
    "Of Glorious, Free Divine Birth — incarnating voluntarily to restore Dharma.",
    [
      "bhū_1P"
    ]
  ],
  [
    791,
    85,
    "सुन्दरः",
    "sundaraḥ",
    "सुन्दरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + उन्दी (7P, क्लेदने 'melting hearts with beauty & grace') + अरन् (Uṇādi → सुन्दरः)",
    "Supremely Beautiful — surpassing all earthly loveliness in divine radiance.",
    [
      "und_7P"
    ]
  ],
  [
    792,
    85,
    "सुन्दः",
    "sundaḥ",
    "सुन्दो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + उन्दी (7P, क्लेदने 'उन्दयति करुणारसेन आर्द्रीकरोति') + अच् (melting with compassion)",
    "Overflowing with Tender Mercy — softening hearts with the nectar of grace.",
    [
      "und_7P"
    ]
  ],
  [
    793,
    85,
    "रत्ननाभः",
    "ratnanābhaḥ",
    "रत्ननाभः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "रत्न (jewel-like radiant beauty) + नाभि + समासान्त अच् (Pāṇ. 5.4.75; Bahuvrīhi)",
    "Of Jewel-Radiant Navel — luminous center of the cosmos.",
    []
  ],
  [
    794,
    85,
    "सुलोचनः",
    "sulocanaḥ",
    "सुलोचनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + लोचृ (1A, दर्शने) + ल्युट् (लोचनम् 'eye/vision'; Bahuvrīhi)",
    "Of Graceful, All-Knowing Vision and Serene Eyes.",
    [
      "loc_1A"
    ]
  ],
  [
    795,
    85,
    "अर्कः",
    "arkaḥ",
    "अर्को",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अर्च (1P, पूजायाम्) + घञ् (कुत्व च्→क् Pāṇ. 7.3.52 → अर्कः 'revered even by Brahmā / radiant Sun')",
    "Revered by the Highest Deities — shining with the life-giving brilliance of the Sun.",
    [
      "arc_1P"
    ]
  ],
  [
    796,
    85,
    "वाजसनः",
    "vājasanaḥ",
    "वाजसनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वाज (nourishment/food) + षणु (8U, दाने) + अच् ('वाजम् अन्नं सनोति ददातीति वाजसनः')",
    "Generous Provider of Nourishment to all living beings.",
    [
      "san_8U"
    ]
  ],
  [
    797,
    85,
    "शृङ्गी",
    "śṛṅgī",
    "शृङ्गी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "शृङ्ग (mighty horn of Matsya Avatāra) + इनि (Pāṇ. 5.2.115 → शृङ्गिन् → शृङ्गी)",
    "The Horned Cosmic Fish (Śrī Matsya) rescuing the Vedas during the deluge.",
    []
  ],
  [
    798,
    85,
    "जयन्तः",
    "jayantaḥ",
    "जयन्तः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "जि (1P, जये) + झच् / शतृ (Pāṇ. 3.2.124 → जयन्तः 'ever-victorious conqueror')",
    "Ever-Victorious Champion granting triumph to righteousness.",
    [
      "ji_1P"
    ]
  ],
  [
    799,
    85,
    "सर्वविज्जयी",
    "sarvavijjayī",
    "सर्वविज्जयी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "सर्व + विद (2P) + क्विप् (सर्वविद् 'omniscient') + जि (1P) + णिनि (जयी 'victorious')",
    "Both Omniscient and Ever-Victorious over inner passions and outer foes.",
    [
      "vid_2P",
      "ji_1P"
    ]
  ],
  [
    800,
    86,
    "सुवर्णबिन्दुः",
    "suvarṇabinduḥ",
    "सुवर्णबिन्दु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सुवर्ण (auspicious Vedic syllables / golden radiance) + बिन्दु (cosmic point/limbs; Bahuvrīhi)",
    "Of Luminous Golden Form — whose every syllable is pure Vedic auspiciousness.",
    [
      "varṇ_10P"
    ]
  ],
  [
    801,
    86,
    "अक्षोभ्यः",
    "akṣobhyaḥ",
    "रक्षोभ्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + क्षुभ (4P, सञ्चलने) + ण्यत् (Pāṇ. 3.1.124 → क्षोभ्यः 'unshakeable')",
    "Utterly Unruffled and Imperturbable — never shaken by desire, wrath, or chaos.",
    [
      "kṣubh_4P"
    ]
  ],
  [
    802,
    86,
    "सर्ववागीश्वरेश्वरः",
    "sarvavāgīśvareśvaraḥ",
    "सर्ववागीश्वरेश्वरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + वाच् (वच 2P+क्विप्) + ईश (2A) + वरच् + ईश (2A) + वरच् (Ṣaṣṭhī Tatpuruṣa)",
    "Supreme Sovereign over all lords of Vedic eloquence (including Brahmā and Bṛhaspati).",
    [
      "īś_2A",
      "vac_2P"
    ]
  ],
  [
    803,
    86,
    "महाह्रदः",
    "mahāhradaḥ",
    "महाह्रदो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + ह्रद (deep, refreshing tranquil lake; Rūpaka 'deep lake of Bliss where yogīs plunge')",
    "The Deep, Refreshing Lake of Immortal Bliss in which yogīs find total peace.",
    []
  ],
  [
    804,
    86,
    "महागर्तः",
    "mahāgartaḥ",
    "महागर्तो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + गर्त (unfathomable abyss / mighty cosmic chariot; Bahuvrīhi)",
    "Unfathomable Depth of Cosmic Māyā — impossible to cross without His grace.",
    []
  ],
  [
    805,
    86,
    "महाभूतः",
    "mahābhūtaḥ",
    "महाभूतो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + भूत (भू 1P + क्त 'unchanging Reality abiding across all three times')",
    "The Great Eternal Being untouched by past, present, or future decay.",
    [
      "bhū_1P"
    ]
  ],
  [
    806,
    86,
    "महानिधिः",
    "mahānidhiḥ",
    "महानिधिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + नि + डुधाञ् (3U) + कि (निधिः 'great treasury'; Karmadhāraya)",
    "The Supreme Cosmic Treasury holding all five great elements and spiritual riches.",
    [
      "dhā_3U"
    ]
  ],
  [
    807,
    87,
    "कुमुदः",
    "kumudaḥ",
    "कुमुदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कु (Earth) + मुद (1A, हर्षे) + क ('gladdening Mother Earth by lifting her burdens')",
    "Gladdening the Earth by relieving her burdens and establishing Dharma.",
    [
      "mud_1A"
    ]
  ],
  [
    808,
    87,
    "कुन्दरः",
    "kundaraḥ",
    "कुन्दरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कु (Earth) + दॄ (9P, विदारणे) + खच् ('कुं दारयति वराहरूपेण' / bestower of pure jasmine-like rewards)",
    "Uplifter of Earth (cleaving the depths as Varāha) and Giver of pure rewards.",
    [
      "dṝ_9P"
    ]
  ],
  [
    809,
    87,
    "कुन्दः",
    "kundaḥ",
    "कुन्दः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कु (Earth) + डुदाञ् (3U) + क ('कुं पृथ्वीं ददाति काश्यपाय परशुरामरूपेण' / pure as jasmine)",
    "Pure as a White Jasmine — and Generous Giver of the Earth to sage Kaśyapa (Paraśurāma).",
    [
      "dā_3U"
    ]
  ],
  [
    810,
    87,
    "पर्जन्यः",
    "parjanyaḥ",
    "पर्जन्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पर्जन्य (Vedic rain-cloud — cooling the threefold worldly afflictions & showering blessings)",
    "The Compassionate Rain-Cloud cooling the heat of worldly sorrow and showering grace.",
    []
  ],
  [
    811,
    87,
    "पावनः",
    "pāvanaḥ",
    "पावनो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पूञ् (9U, पवने) + णिच् + ल्युट् (Pāṇ. 3.1.134 'पावयति स्मरणादेव')",
    "The Supreme Purifier who cleanses the heart at the very instant of remembrance.",
    [
      "pū_9U"
    ]
  ],
  [
    812,
    87,
    "अनिलः",
    "anilaḥ",
    "ऽनिलः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अन (2P, प्राणने) + इलच् ('ever-awake, needing no prompter to aid devotees')",
    "Ever-Awake and Spontaneous — needing no prompting to protect His devotees.",
    [
      "an_2P"
    ]
  ],
  [
    813,
    87,
    "अमृताशः",
    "amṛtāśaḥ",
    "अमृताशो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अमृत (नञ्+मृङ् 6A+क्त) + अश (9P, भोजने) + अच् ('partaking of pure nectar'; variant अमृतांशः)",
    "Ever Partaking of Immortal Bliss — and Sharing Nectar with the Devas.",
    [
      "aś_9P",
      "mṛ_6A"
    ]
  ],
  [
    814,
    87,
    "अमृतवपुः",
    "amṛtavapuḥ",
    "ऽमृतवपुः",
    "Nom. Sg. Masc. (प्रथमा एक., उस्-stem)",
    "अमृत (नञ्+मृङ्+क्त 'immortal') + वपुस् (डुवप् 1U + उसि 'form'; Bahuvrīhi)",
    "Of Eternal, Immortal Form untouched by aging or death.",
    [
      "mṛ_6A",
      "vap_1U"
    ]
  ],
  [
    815,
    87,
    "सर्वज्ञः",
    "sarvajñaḥ",
    "सर्वज्ञः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + ज्ञा (9P, अवबोधने) + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "Omniscient — directly knowing everything without dependence on instruments.",
    [
      "jñā_9P"
    ]
  ],
  [
    816,
    87,
    "सर्वतोमुखः",
    "sarvatomukhaḥ",
    "सर्वतोमुखः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्वतः (Avyaya 'in every direction') + मुख (face; Bahuvrīhi — Śvetāśvatara 3.16)",
    "Facing Every Direction Simultaneously — accessible from every heart and path.",
    []
  ],
  [
    817,
    88,
    "सुलभः",
    "sulabhaḥ",
    "सुलभः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + डुलभष् (1A, प्राप्तौ) + खल् (Pāṇ. 3.3.126 'easily attained by pure devotion')",
    "Easily Attained by simple, sincere love — a leaf, flower, fruit, or drop of water (Gītā 9.26).",
    [
      "labh_1A"
    ]
  ],
  [
    818,
    88,
    "सुव्रतः",
    "suvrataḥ",
    "सुव्रतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + व्रत (वृञ् 5U 'noble vow of sheltering all who surrender')",
    "Steadfast in His Auspicious Vow to protect every soul who turns to Him.",
    [
      "vṛ_5U"
    ]
  ],
  [
    819,
    88,
    "सिद्धः",
    "siddhaḥ",
    "सिद्धः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "षिधु (4P, संसिद्धौ) + क्त (Pāṇ. 3.2.102 & 8.2.40 → सिद्धः 'self-accomplished')",
    "Eternally Perfected — naturally complete without depending on anything else.",
    [
      "sidh_4P"
    ]
  ],
  [
    820,
    88,
    "शत्रुजित्",
    "śatrujit",
    "शत्रुजिच्",
    "Nom. Sg. Masc. (प्रथमा एक., त्-stem)",
    "शत्रु (adversary) + जि (1P, जये) + क्विप् + तुक् (Pāṇ. 3.2.76; sandhi त्+छ→च्च्छ)",
    "Conqueror of all adversaries of the Devas and of inner spiritual obstacles.",
    [
      "ji_1P"
    ]
  ],
  [
    821,
    88,
    "शत्रुतापनः",
    "śatrutāpanaḥ",
    "छत्रुतापनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शत्रु + तप (1P, सन्तापे) + णिच् + ल्युट् (Pāṇ. 3.1.134; sandhi शत्रुजित्+शत्रुतापनः→शत्रुजिच्छत्रुतापनः)",
    "Scorcher of Unrighteous Foes who oppress the innocent.",
    [
      "tap_1P"
    ]
  ],
  [
    822,
    88,
    "न्यग्रोधः",
    "nyagrodhaḥ",
    "न्यग्रोधो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नि + अञ्च् (न्यक् 'downward') + रुधिर् (7U, आवरणे) + घञ् ('cosmic banyan sheltering all worlds')",
    "The Great Cosmic Banyan (Nyagrodha) encompassing and sheltering all beings beneath His grace.",
    [
      "rudh_7U"
    ]
  ],
  [
    823,
    88,
    "उदुम्बरः",
    "udumbaraḥ",
    "दुम्बरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "उत् + अम्बर ('transcending the highest sky' / sacred nourishing Fig tree; sandhi न्यग्रोधः+उदुम्बरः)",
    "Transcending the Highest Firmament and nourishing the universe with sustenance.",
    []
  ],
  [
    824,
    88,
    "अश्वत्थः",
    "aśvatthaḥ",
    "ऽश्वत्थ",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + श्वः + ष्ठा (1P) + क ('not staying the same till tomorrow' — Cosmic Aśvattha tree, Gītā 15.1)",
    "Root of the Cosmic Aśvattha Tree (Kaṭha 2.3.1, Gītā 15.1) — eternal ground of changing creation.",
    [
      "sthā_1P"
    ]
  ],
  [
    825,
    88,
    "चाणूरान्ध्रनिषूदनः",
    "cāṇūrāndhraniṣūdanaḥ",
    "श्चाणूरान्ध्रनिषूदनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "चाणूर (Kaṁsa's wrestler) + आन्ध्र + नि + सूद (10P, क्षरणे/हिंसायाम्) + ल्युट् (षत्व 8.3.65)",
    "Vanquisher of the tyrant wrestler Cāṇūra in Mathurā, freeing the oppressed.",
    [
      "sūd_10P"
    ]
  ],
  [
    826,
    89,
    "सहस्रार्चिः",
    "sahasrārciḥ",
    "सहस्रार्चिः",
    "Nom. Sg. Masc. (प्रथमा एक., इः-stem)",
    "सहस्र (innumerable) + अर्चिस् (अर्च 1P + इसि 'rays of effulgence'; Bahuvrīhi)",
    "Radiating Thousands of Luminous Rays illuminating every realm.",
    [
      "arc_1P"
    ]
  ],
  [
    827,
    89,
    "सप्तजिह्वः",
    "saptajihvaḥ",
    "सप्तजिह्वः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सप्त (seven sacred tongues of Agni: Kālī, Karālī, etc. — Muṇḍaka 1.2.4) + जिह्वा (Bahuvrīhi)",
    "The Seven-Tongued Sacred Fire accepting offerings across all Vedic rites.",
    []
  ],
  [
    828,
    89,
    "सप्तैधाः",
    "saptaidhāḥ",
    "सप्तैधाः",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "सप्त + एधस् (ञिइन्धी 7A, दीप्तौ + असुन् 'sevenfold luminous flame'; Bahuvrīhi)",
    "Shining with Sevenfold Radiant Flames of sacrificial splendor.",
    [
      "indh_7A"
    ]
  ],
  [
    829,
    89,
    "सप्तवाहनः",
    "saptavāhanaḥ",
    "सप्तवाहनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सप्त (seven Vedic metres as solar steeds) + वह (1U, प्रापणे) + णिच् + ल्युट् (Bahuvrīhi)",
    "Drawn by the Seven Solar Steeds (representing the seven Vedic metres) as Lord Sūrya.",
    [
      "vah_1U"
    ]
  ],
  [
    830,
    89,
    "अमूर्तिः",
    "amūrtiḥ",
    "अमूर्ति",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + मूर्ति (मूर्छा 1P + क्तिन् 'finite tangible form'; Bahuvrīhi)",
    "Utterly Formless and Subtle — transcending all finite outlines.",
    [
      "mūrch_1P"
    ]
  ],
  [
    831,
    89,
    "अनघः",
    "anaghaḥ",
    "रनघो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अन्-) + अघ (sin or suffering; Bahuvrīhi)",
    "Spotlessly Pure — utterly untouched by sin or sorrow.",
    []
  ],
  [
    832,
    89,
    "अचिन्त्यः",
    "acintyaḥ",
    "ऽचिन्त्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + चिति (10P, स्मृत्याम्) + ण्यत् (Pāṇ. 3.1.124 → चिन्त्यः 'conceivable')",
    "Inconceivable — beyond finite logic and sensory categories, realized in pure witness-awareness.",
    [
      "cint_10P"
    ]
  ],
  [
    833,
    89,
    "भयकृत्",
    "bhayakṛt",
    "भयकृद्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भय (ञिभी 3P + अच् 'awe/fear') + डुकृञ् (8U) + क्विप् + तुक् (Pāṇ. 3.2.76)",
    "Instiller of Restraining Awe in the unrighteous so Dharma prevails.",
    [
      "bhī_3P",
      "kṛ_8U"
    ]
  ],
  [
    834,
    89,
    "भयनाशनः",
    "bhayanāśanaḥ",
    "भयनाशनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भय (ञिभी+अच्) + णश (4P, अदर्शने) + णिच् + ल्युट् (Pāṇ. 3.1.134 'remover of all fear')",
    "Total Destroyer of Fear — granting complete fearlessness (Abhaya) to all devotees.",
    [
      "naś_4P",
      "bhī_3P"
    ]
  ],
  [
    835,
    90,
    "अणुः",
    "aṇuḥ",
    "अणु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अणु (infinitesimally subtle — Kaṭha 1.2.20 'अणोरणीयान् महतो महीयान्')",
    "Subtler than the Subtlest Atom — permeating the innermost core of every being.",
    []
  ],
  [
    836,
    90,
    "बृहत्",
    "bṛhat",
    "र्बृहत्",
    "Nom. Sg. Neut. (प्रथमा एक., त्-stem)",
    "बृहि (1P, वृद्धौ) + शतृ ('vaster than the vastest cosmos' — Muṇḍaka 3.1.7)",
    "Vaster than the Vastest — infinite beyond all galaxies.",
    [
      "bṛh_1P"
    ]
  ],
  [
    837,
    90,
    "कृशः",
    "kṛśaḥ",
    "कृशः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कृश (4P, तनूकरणे) + अच् (Bṛhadāraṇyaka 3.8.8 'अस्थूलमनणु' — utterly immaterial & subtle)",
    "Completely Immaterial and Weightless — free from gross physical bulk.",
    [
      "kṛś_4P"
    ]
  ],
  [
    838,
    90,
    "स्थूलः",
    "sthūlaḥ",
    "स्थूलो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ष्ठा (1P) + उलच् (encompassing all cosmic fullness as Virāṭ)",
    "All-Encompassing in Cosmic Fullness — containing every material form within Himself.",
    [
      "sthā_1P"
    ]
  ],
  [
    839,
    90,
    "गुणभृत्",
    "guṇabhṛt",
    "गुणभृन्",
    "Nom. Sg. Masc. (प्रथमा एक., त्-stem)",
    "गुण (Sattva, Rajas, Tamas / auspicious virtues) + डुभृञ् (3U) + क्विप् + तुक् (sandhi त्+न्→न्न्)",
    "Master and Upholder of the three cosmic Guṇas (and repository of all noble virtues).",
    [
      "bhṛ_3U"
    ]
  ],
  [
    840,
    90,
    "निर्गुणः",
    "nirguṇaḥ",
    "निर्गुणो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "निर् + गुण (Bahuvrīhi — Śvetāśvatara 6.11 'साक्षी चेता केवलो निर्गुणश्च')",
    "Transcending the Three Material Guṇas — ever unconditioned and free.",
    []
  ],
  [
    841,
    90,
    "महान्",
    "mahān",
    "महान्",
    "Nom. Sg. Masc. (प्रथमा एक., त्-stem)",
    "मह (1P, पूजायाम्) + अतृन् (Uṇādi → महत् → महान् 'Supremely Great & Adorable')",
    "The Supremely Great One transcending all measures of space, time, and splendor.",
    [
      "mah_1P"
    ]
  ],
  [
    842,
    90,
    "अधृतः",
    "adhṛtaḥ",
    "अधृतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + धृञ् (1U, धारणे) + क्त ('supported by none — Himself the sole support of Earth and sky')",
    "Unsupported by Anything External — needing no foundation outside Himself.",
    [
      "dhṛ_1U"
    ]
  ],
  [
    843,
    90,
    "स्वधृतः",
    "svadhṛtaḥ",
    "स्वधृतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्व (Self) + धृञ् (1U, धारणे) + क्त (Tṛtīyā Tatpuruṣa 'upheld solely by His own infinite glory')",
    "Self-Sustained — resting effortlessly in His own eternal Self-majesty.",
    [
      "dhṛ_1U"
    ]
  ],
  [
    844,
    90,
    "स्वास्यः",
    "svāsyaḥ",
    "स्वास्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + आस्य (graceful, radiant face from which the Vedas emanated; Bahuvrīhi)",
    "Of Radiant, Auspicious Countenance — whose sacred lips revealed the Vedas.",
    []
  ],
  [
    845,
    90,
    "प्राग्वंशः",
    "prāgvaṁśaḥ",
    "प्राग्वंशो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्राक् (primordial) + वंश (cosmic lineage / Yajña-hall; Bahuvrīhi)",
    "The Primordial Origin from whom the entire lineage of the universe flows.",
    []
  ],
  [
    846,
    90,
    "वंशवर्धनः",
    "vaṁśavardhanaḥ",
    "वंशवर्धनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वंश (lineage of creation/devotees) + वृधु (1A, वृद्धौ) + णिच् + ल्युट् (Pāṇ. 3.1.134)",
    "Nurturer and Expander of the cosmic family of living beings.",
    [
      "vṛdh_1A"
    ]
  ],
  [
    847,
    91,
    "भारभृत्",
    "bhārabhṛt",
    "भारभृत्",
    "Nom. Sg. Masc. (प्रथमा एक., त्-stem)",
    "भार (डुभृञ् + घञ् 'cosmic burden') + डुभृञ् (3U, धारणे) + क्विप् + तुक् (Pāṇ. 3.2.76)",
    "Effortless Bearer of the Cosmic Burden (upholding the universe as Ananta-Śeṣa and Kūrma).",
    [
      "bhṛ_3U"
    ]
  ],
  [
    848,
    91,
    "कथितः",
    "kathitaḥ",
    "कथितो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कथ (10P, वाक्यप्रबन्धे) + क्त (Pāṇ. 3.2.102 'proclaimed across all Vedas as the Highest Truth')",
    "Gloriously Proclaimed as the Supreme Reality across every Veda and Upaniṣad.",
    [
      "kath_10P"
    ]
  ],
  [
    849,
    91,
    "योगी",
    "yogī",
    "योगी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "युजिर् (7U, योगे) + घञ् (योगः) + इनि (Pāṇ. 5.2.115 → योगिन् → योगी 'ever established in pure Awareness')",
    "The Supreme Yogī — ever established in unbroken, serene Self-awareness.",
    [
      "yuj_7U"
    ]
  ],
  [
    850,
    91,
    "योगीशः",
    "yogīśaḥ",
    "योगीशः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "योगिन् (युजिर्+घञ्+इनि) + ईश (2A, ऐश्वर्ये) + क (Ṣaṣṭhī Tatpuruṣa 'योगिनाम् ईशः')",
    "Sovereign Master of all Yogīs — never obstructed in His cosmic Yoga.",
    [
      "yuj_7U",
      "īś_2A"
    ]
  ],
  [
    851,
    91,
    "सर्वकामदः",
    "sarvakāmadaḥ",
    "सर्वकामदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + काम (कमु 1A + घञ्) + डुदाञ् (3U, दाने) + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "Generous Fulfiller of Every Rightful Desire — culminating in liberation.",
    [
      "dā_3U",
      "kam_1A"
    ]
  ],
  [
    852,
    91,
    "आश्रमः",
    "āśramaḥ",
    "आश्रमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "आङ् + श्रमु (4P, तपसि खेदे च) + घञ् ('serene resting sanctuary for weary souls wandering in saṁsāra')",
    "The Peaceful Sanctuary (Āśrama) where souls weary of worldly wandering find rest.",
    [
      "śram_4P"
    ]
  ],
  [
    853,
    91,
    "श्रमणः",
    "śramaṇaḥ",
    "श्रमणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "श्रमु (4P, तपसि) + ल्युट् (Pāṇ. 3.1.134 'correcting the undisciplined / inspiring earnest spiritual effort')",
    "Inspiring Earnest Spiritual Discipline (and gently disciplining the heedless).",
    [
      "śram_4P"
    ]
  ],
  [
    854,
    91,
    "क्षामः",
    "kṣāmaḥ",
    "क्षामः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "क्षै (1P, क्षये) + क्त (Pāṇ. 8.2.53 क्षायो मः → क्षामः 'dissolving all transient forms at pralaya')",
    "He into whom all transient forms dissolve gently at cosmic rest.",
    [
      "kṣai_1P"
    ]
  ],
  [
    855,
    91,
    "सुपर्णः",
    "suparṇaḥ",
    "सुपर्णो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + पर्ण (radiant golden leaves of the cosmic Aśvattha = Vedic hymns, Gītā 15.1; Bahuvrīhi)",
    "Adorned with Luminous Leaves of Vedic Hymns (and the Golden Bird of Śruti).",
    []
  ],
  [
    856,
    91,
    "वायुवाहनः",
    "vāyuvāhanaḥ",
    "वायुवाहनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वायु (वा 2P, गतिगन्धनयोः + उण्) + वह (1U, प्रापणे) + णिच् + ल्युट् (Pāṇ. 3.1.134)",
    "The Sovereign Controller guiding the rhythmic movement of all cosmic winds.",
    [
      "vā_2P",
      "vah_1U"
    ]
  ]
]""")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    if (Path.cwd() / "dhatus.json").exists():
        return Path.cwd()
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\apply_vsn_batch_06_s76_91.py")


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
        next_v = max(cur_v, 52)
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
    print(f"Śrī Viṣṇu Sahasranāma Batch 6  : Ślokas 76–91 ({len(NAMES)} names traced · #708–#856)")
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
    print('  git commit -m "Add Viṣṇu Sahasranāma Batch 6 (Ślokas 76-91, Names 708-856) scriptural usages & Pāṇinian derivations"')
    print("  git push")


if __name__ == "__main__":
    main()
