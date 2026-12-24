#!/usr/bin/env python3
r"""
Śāstrasvam — Śrī Viṣṇu Sahasranāma Batch 4 (Ślokas 46–60 · Names 426–566)
=========================================================================
Traces every single word across Ślokas 46–60 of the Śrī Viṣṇu Sahasranāma
Stotram (Mahābhārata · Anuśāsana Parva 149) with its exact:
  • Padaccheda & Declension (Vibhakti / Vacana / Liṅga / Stem)
  • Pāṇinian Derivation (Upasarga + Dhātu + Kṛt/Taddhita/Uṇādi Pratyaya + Samāsa)
  • Translation (harmonized with Ādi Śaṅkara Bhāṣya & Parāśara Bhaṭṭa)

Merges cleanly into `data/dhatus.json` and appends into `data/vsn_morphology.json`:
  • Resolves all 78 distinct Pāṇinian Dhātus safely using candidate roots +
    Gaṇa + Pada + Laṭ 3sg + Artha disambiguation (explicitly distinguishing
    पा 1P 'पाने' in सोमपः/अमृतपः from पा 2P 'रक्षणे' in गोपतिः/मेदिनीपतिः/सात्वतां पतिः,
    and विद 7A/4A in अनिर्विण्णः from विद 6U in गोविन्दः and विद 2P in ज्ञान/वेद!).
  • Groups multiple names from the same śloka for a given Dhātu into ONE rich,
    multi-highlighted `Itihāsa (इतिहासः) · Mahābhārata · Śrī Viṣṇu Sahasranāma`
    Scriptural Usage card.
  • Maintains canonical source rank order (Dhātuvṛtti → Śruti → Brahma Sūtra →
    Itihāsa → Purāṇa → Smṛti → Śāstra → Kāvya).
  • Preserves all existing Svara notes and Batch 1–3 entries untouched.
  • Ensures `sw.js` cache is bumped cleanly (`sastrasvam-v50+`).

Safe, non-destructive, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\apply_vsn_batch_04_s46_60.py
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

BATCH_ID = "vsn_batch_04_s46_60"
SHLOKAS: dict[int, str] = {int(k): v for k, v in json.loads(r"""{
  "46": "विस्तारः स्थावरस्थाणुः प्रमाणं बीजमव्ययम् । अर्थोऽनर्थो महाकोशो महाभोगो महाधनः ॥ ४६ ॥",
  "47": "अनिर्विण्णः स्थविष्ठोऽभूर्धर्मयूपो महामखः । नक्षत्रनेमिर्नक्षत्री क्षमः क्षामः समीहनः ॥ ४७ ॥",
  "48": "यज्ञ इज्यो महेज्यश्च क्रतुः सत्रं सतां गतिः । सर्वदर्शी विमुक्तात्मा सर्वज्ञो ज्ञानमुत्तमम् ॥ ४८ ॥",
  "49": "सुव्रतः सुमुखः सूक्ष्मः सुघोषः सुखदः सुहृत् । मनोहरो जितक्रोधो वीरबाहुर्विदारणः ॥ ४९ ॥",
  "50": "स्वापनः स्ववशो व्यापी नैकात्मा नैककर्मकृत् । वत्सरो वत्सलो वत्सी रत्नगर्भो धनेश्वरः ॥ ५० ॥",
  "51": "धर्मगुब्धर्मकृद्धर्मी सदसत्क्षरमक्षरम् । अविज्ञाता सहस्रांशुर्विधाता कृतलक्षणः ॥ ५१ ॥",
  "52": "गभस्तिनेमिः सत्त्वस्थः सिंहो भूतमहेश्वरः । आदिदेवो महादेवो देवेशो देवभृद्गुरुः ॥ ५२ ॥",
  "53": "उत्तरो गोपतिर्गोप्ता ज्ञानगम्यः पुरातनः । शरीरभूतभृद्भोक्ता कपीन्द्रो भूरिदक्षिणः ॥ ५३ ॥",
  "54": "सोमपोऽमृतपः सोमः पुरुजित्पुरुसत्तमः । विनयो जयः सत्यसन्धो दाशार्हः सात्वतां पतिः ॥ ५४ ॥",
  "55": "जीवो विनयिता साक्षी मुकुन्दोऽमितविक्रमः । अम्भोनिधिरनन्तात्मा महोदधिशयोऽन्तकः ॥ ५५ ॥",
  "56": "अजो महार्हः स्वाभाव्यो जितामित्रः प्रमोदनः । आनन्दो नन्दनो नन्दः सत्यधर्मा त्रिविक्रमः ॥ ५६ ॥",
  "57": "महर्षिः कपिलाचार्यः कृतज्ञो मेदिनीपतिः । त्रिपदस्त्रिदशाध्यक्षो महाशृङ्गः कृतान्तकृत् ॥ ५७ ॥",
  "58": "महावराहो गोविन्दः सुषेणः कनकाङ्गदी । गुह्यो गभीरो गहनो गुप्तश्चक्रगदाधरः ॥ ५८ ॥",
  "59": "वेधाः स्वाङ्गोऽजितः कृष्णो दृढः सङ्कर्षणोऽच्युतः । वरुणो वारुणो वृक्षः पुष्कराक्षो महामनाः ॥ ५९ ॥",
  "60": "भगवान् भगहाऽऽनन्दी वनमाली हलायुधः । आदित्यो ज्योतिरादित्यः सहिष्णुर्गतिसत्तमः ॥ ६० ॥"
}""").items()}
DHATU_SPECS: dict[str, dict] = json.loads(r"""{
  "stṝ_9U": {
    "candidates": [
      "स्तॄञ्",
      "स्तृञ्",
      "स्तॄ",
      "स्तृ"
    ],
    "gana": 9,
    "pada": "U",
    "lat": "स्तृणाति",
    "hint": "आच्छादन"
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
  "mā_2P": {
    "candidates": [
      "मा"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "माति",
    "hint": "माने"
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
  "arth_10A": {
    "candidates": [
      "अर्थ",
      "अर्थ्"
    ],
    "gana": 10,
    "pada": "A",
    "lat": "अर्थयते",
    "hint": "उपयाच्ञ"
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
  "vid_4A": {
    "candidates": [
      "विद",
      "विद्"
    ],
    "gana": 4,
    "pada": "A",
    "lat": "विद्यते",
    "hint": "सत्ता"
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
  "kṣai_1P": {
    "candidates": [
      "क्षै"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "क्षायति",
    "hint": "क्षये"
  },
  "īh_1A": {
    "candidates": [
      "ईह",
      "ईह्"
    ],
    "gana": 1,
    "pada": "A",
    "lat": "ईहते",
    "hint": "चेष्टा"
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
  "jñā_9P": {
    "candidates": [
      "ज्ञा"
    ],
    "gana": 9,
    "pada": "P",
    "lat": "जानाति",
    "hint": "अवबोध"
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
  "ghuṣ_10P": {
    "candidates": [
      "घुष",
      "घुषिर्",
      "घुष्"
    ],
    "gana": 10,
    "pada": "P",
    "lat": "घोषयति",
    "hint": "विशब्द"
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
  "ji_1P": {
    "candidates": [
      "जि"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "जयति",
    "hint": "जये"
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
  "vaś_2P": {
    "candidates": [
      "वश",
      "वश्"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "वष्टि",
    "hint": "कान्तौ"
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
  "pā_2P": {
    "candidates": [
      "पा"
    ],
    "gana": 2,
    "pada": "P",
    "lat": "पाति",
    "hint": "रक्षण"
  },
  "pā_1P": {
    "candidates": [
      "पा"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "पिबति",
    "hint": "पाने"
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
  "dāś_1U": {
    "candidates": [
      "दाशृ",
      "दाश",
      "दाश्"
    ],
    "gana": 1,
    "pada": "U",
    "lat": "दाशति",
    "hint": "दाने"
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
  "ṛṣ_6P": {
    "candidates": [
      "ऋषी",
      "ऋष",
      "ऋष्"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "ऋषति",
    "hint": "गतौ"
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
  "dṛh_1P": {
    "candidates": [
      "दृहि",
      "दृह",
      "दृह्"
    ],
    "gana": 1,
    "pada": "P",
    "lat": "दृहति",
    "hint": "वृद्ध"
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
  "vraśc_6P": {
    "candidates": [
      "ओव्रश्चू",
      "व्रश्च",
      "व्रश्च्"
    ],
    "gana": 6,
    "pada": "P",
    "lat": "वृश्चति",
    "hint": "छेदने"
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
  "yudh_4A": {
    "candidates": [
      "युध",
      "युध्"
    ],
    "gana": 4,
    "pada": "A",
    "lat": "युध्यते",
    "hint": "सम्प्रहारे"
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
  }
}""")
NAMES: list[list] = json.loads(r"""[
  [
    426,
    46,
    "विस्तारः",
    "vistāraḥ",
    "विस्तारः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + स्तॄञ् (9U, आच्छादने) + घञ् (Pāṇ. 3.3.18 → विस्तारः 'expanse')",
    "The Boundless Expanse in whom all worlds unfold and rest.",
    [
      "stṝ_9U"
    ]
  ],
  [
    427,
    46,
    "स्थावरस्थाणुः",
    "sthāvarasthāṇuḥ",
    "स्थावरस्थाणुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ष्ठा (1P) + वरच् (स्थावर 'steady') + ष्ठा (1P) + णु (स्थाणु 'pillar'; Karmadhāraya)",
    "Steadfast and Unshakeable — the abiding support of all stationary realms (like Earth).",
    [
      "sthā_1P"
    ]
  ],
  [
    428,
    46,
    "प्रमाणम्",
    "pramāṇam",
    "प्रमाणं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "प्र + मा (2P, माने) + ल्युट् (Pāṇ. 3.3.117 & 8.4.2 णत्व → प्रमाणम् 'valid authority/measure')",
    "The Supreme Standard of Truth — self-validating Consciousness and scriptural authority.",
    [
      "mā_2P"
    ]
  ],
  [
    429,
    46,
    "बीजमव्ययम्",
    "bījamavyayam",
    "बीजमव्ययम्",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "बीज (imperishable cosmic seed) + नञ् + व्यय (1U) / वि + इण् (2P) + अच् (अव्ययम्)",
    "The Imperishable Seed from which the universe blooms without ever diminishing Himself.",
    [
      "vyay_1U",
      "i_2P"
    ]
  ],
  [
    430,
    46,
    "अर्थः",
    "arthaḥ",
    "अर्थो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अर्थ (10A, उपयाच्ञायाम्) + अच् ('अर्थ्यते प्रार्थ्यते सर्वैः सुखस्वरूपत्वात्')",
    "The Supreme Meaning and Cherished Goal sought by every living heart.",
    [
      "arth_10A"
    ]
  ],
  [
    431,
    46,
    "अनर्थः",
    "anarthaḥ",
    "ऽनर्थो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अन्-) + अर्थ (अर्थ 10A; Bahuvrīhi 'आप्तकामत्वात् नास्ति अर्थः प्रयोजनं यस्य')",
    "Utterly Self-Fulfilled — having no unfulfilled want or selfish motive of His own.",
    [
      "arth_10A"
    ]
  ],
  [
    432,
    46,
    "महाकोशः",
    "mahākośaḥ",
    "महाकोशो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् (→ महा) + कोश (sheath/treasury: Annamaya to Ānandamaya; Bahuvrīhi)",
    "The Supreme Treasury encompassing all five sacred sheaths (Pañcakośas) and cosmic riches.",
    []
  ],
  [
    433,
    46,
    "महाभोगः",
    "mahābhogaḥ",
    "महाभोगो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + भुज (7U, पालनाभ्यवहारयोः) + घञ् (भोगः 'supreme bliss'; कुत्व ज्→ग् 7.3.52)",
    "Of Infinite, Unalloyed Bliss (and reclining upon the cosmic serpent Ādiśeṣa).",
    [
      "bhuj_7U"
    ]
  ],
  [
    434,
    46,
    "महाधनः",
    "mahādhanaḥ",
    "महाधनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + धन (wealth/spiritual abundance; Bahuvrīhi)",
    "Master of Boundless Spiritual and Material Abundance.",
    []
  ],
  [
    435,
    47,
    "अनिर्विण्णः",
    "anirviṇṇaḥ",
    "अनिर्विण्णः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + निर् + विद (7A, विचारणे / 4A) + क्त (Pāṇ. 8.2.42 द्+त्→न्न + 8.4.29 णत्व → निर्विण्णः)",
    "Ever-Serene and Untroubled — never despondent, weary, or dissatisfied.",
    [
      "vid_7A",
      "vid_4A"
    ]
  ],
  [
    436,
    47,
    "स्थविष्ठः",
    "sthaviṣṭhaḥ",
    "स्थविष्ठो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्थूल (ष्ठा 1P + उलच्) + इष्ठन् (Pāṇ. 5.3.64 & 6.4.156 → स्थविष्ठः 'vastest')",
    "The Most Immense Cosmic Being pervading every galaxy.",
    [
      "sthā_1P"
    ]
  ],
  [
    437,
    47,
    "अभूः",
    "abhūḥ",
    "ऽभू",
    "Nom. Sg. Masc. (प्रथमा एक., ऊ-stem)",
    "नञ् (अ-) + भू (1P) + क्विप् ('नास्ति भूः उत्पत्तिः यस्य सः अभूः' — also read भूः 'Existence/Earth')",
    "The Unborn One free from origin (and the very Ground of Being).",
    [
      "bhū_1P"
    ]
  ],
  [
    438,
    47,
    "धर्मयूपः",
    "dharmayūpaḥ",
    "र्धर्मयूपो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "धर्म (धृञ् 1U + मन्) + यूप (sacred sacrificial post to which offerings are tied; Rūpaka)",
    "The Sacred Pillar of Dharma around which all righteous deeds revolve.",
    [
      "dhṛ_1U"
    ]
  ],
  [
    439,
    47,
    "महामखः",
    "mahāmakhaḥ",
    "महामखः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + मख (sacred Yajña/sacrifice; Bahuvrīhi / Karmadhāraya)",
    "The Great Sacrifice — whose offering leads directly to supreme liberation.",
    []
  ],
  [
    440,
    47,
    "नक्षत्रनेमिः",
    "nakṣatranemiḥ",
    "नक्षत्रनेमि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नक्षत्र (constellations/stars) + नेमि (hub/axle of the celestial wheel; Bahuvrīhi)",
    "The Cosmic Hub around which all stars and constellations turn.",
    []
  ],
  [
    441,
    47,
    "नक्षत्री",
    "nakṣatrī",
    "र्नक्षत्री",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "नक्षत्र + इनि (Pāṇ. 5.2.115 → नक्षत्रिन् → नक्षत्री 'Lord of the stars/Moon')",
    "Sovereign of the Constellations (shining as the Moon among stars, Gītā 10.21).",
    []
  ],
  [
    442,
    47,
    "क्षमः",
    "kṣamaḥ",
    "क्षमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "क्षमूष् (1A, सहने) + अच् ('क्षमते सर्वकार्याणि / सर्वसहिष्णुः')",
    "All-Capable and Supremely Patient — able to bear and accomplish everything.",
    [
      "kṣam_1A"
    ]
  ],
  [
    443,
    47,
    "क्षामः",
    "kṣāmaḥ",
    "क्षामः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "क्षै (1P, क्षये) + क्त (Pāṇ. 8.2.53 क्षायो मः → क्षामः 'remaining solely when all else dissolves')",
    "The Sole Remainder abiding serenely in pure stillness after cosmic dissolution.",
    [
      "kṣai_1P"
    ]
  ],
  [
    444,
    47,
    "समीहनः",
    "samīhanaḥ",
    "समीहनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम् + ईह (1A, चेष्टायाम्) + ल्युट् (Pāṇ. 3.1.134 'सम्यक् ईहते भूतानां कल्याणाय')",
    "Graciously Active — exerting Himself harmoniously for the welfare of all worlds.",
    [
      "īh_1A"
    ]
  ],
  [
    445,
    48,
    "यज्ञः",
    "yajñaḥ",
    "यज्ञ",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "यज (1U, देवपूजासङ्गतिकरणदानेषु) + नङ् (Pāṇ. 3.3.90 'यजयाचयतविच्छप्रच्छरक्षो नङ्' → यज्ञः)",
    "Sacred Sacrifice itself — the unifying offering that harmonizes creation (Taittirīya 'यज्ञो वै विष्णुः').",
    [
      "yaj_1U"
    ]
  ],
  [
    446,
    48,
    "इज्यः",
    "ijyaḥ",
    "इज्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "यज (1U) + क्यप् (Pāṇ. 3.1.109 & 6.1.15 Samprasāraṇa य→इ → इज्यः 'fit to be worshipped')",
    "Supremely Worthy of Worship in every sacred rite and contemplation.",
    [
      "yaj_1U"
    ]
  ],
  [
    447,
    48,
    "महेज्यः",
    "mahejyaḥ",
    "महेज्य",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + इज्य (यज 1U + क्यप्; Karmadhāraya) + च (Avyaya)",
    "The Greatest Object of Worship — alone capable of granting supreme liberation.",
    [
      "yaj_1U"
    ]
  ],
  [
    448,
    48,
    "क्रतुः",
    "kratuḥ",
    "क्रतुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "डुकृञ् (8U, करणे) + कतु (Uṇādi 1.76 → क्रतुः 'Vedic sacrificial resolve/rite')",
    "Sacred Purposeful Rite and Spiritual Resolve (Gītā 9.16 'अहं क्रतुरहं यज्ञः').",
    [
      "kṛ_8U"
    ]
  ],
  [
    449,
    48,
    "सत्रम्",
    "satram",
    "सत्रं",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "षदॢ (1P) + ष्ट्रन् / सत् + त्रै (protection of the virtuous; extended sacred session)",
    "The Sacred Sanctuary protecting all virtuous souls (and great Vedic Satra).",
    [
      "sad_1P"
    ]
  ],
  [
    450,
    48,
    "सतां गतिः",
    "satāṁ gatiḥ",
    "सतां गतिः",
    "Gen. Pl. Masc. (षष्ठी बहु.) + Nom. Sg. Fem. (प्रथमा एक.)",
    "अस (2P) + शतृ (सत्, Gen. Pl. सताम्) · गमॢ (1P) + क्तिन् (Pāṇ. 3.3.94 → गतिः)",
    "The Ultimate Refuge and Goal of all seekers of Truth.",
    [
      "as_2P",
      "gam_1P"
    ]
  ],
  [
    451,
    48,
    "सर्वदर्शी",
    "sarvadarśī",
    "सर्वदर्शी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "सर्व + दृशिर् (1P, प्रेक्षणे) + णिनि (Pāṇ. 3.2.78 → दर्शिन् → दर्शी)",
    "The All-Seeing Witness beholding every action and intention with crystal clarity.",
    [
      "dṛś_1P"
    ]
  ],
  [
    452,
    48,
    "विमुक्तात्मा",
    "vimuktātmā",
    "विमुक्तात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "वि + मुचॢ (6U, मोक्षणे) + क्त (विमुक्त 'ever-free') + आत्मन् (अत+मनिन्; Bahuvrīhi)",
    "The Eternally Free Self — completely unbound by karma or limitation.",
    [
      "muc_6U",
      "at_1P"
    ]
  ],
  [
    453,
    48,
    "सर्वज्ञः",
    "sarvajñaḥ",
    "सर्वज्ञो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सर्व + ज्ञा (9P, अवबोधने) + क (Pāṇ. 3.2.3 आतोऽनुपसर्गे कः; Upapada Tatpuruṣa)",
    "Omniscient — directly knowing all things in all times (Muṇḍaka 1.1.9).",
    [
      "jñā_9P"
    ]
  ],
  [
    454,
    48,
    "ज्ञानमुत्तमम्",
    "jñānamuttamam",
    "ज्ञानमुत्तमम्",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "ज्ञा (9P) + ल्युट् (Pāṇ. 3.3.115 → ज्ञानम्) · उत् + तमप् (उत्तमम् 'highest')",
    "Supreme, Self-Luminous Knowledge itself (Taittirīya 'सत्यं ज्ञानमनन्तं ब्रह्म').",
    [
      "jñā_9P"
    ]
  ],
  [
    455,
    49,
    "सुव्रतः",
    "suvrataḥ",
    "सुव्रतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + व्रत (वृञ् 5U 'vow/noble resolve' — e.g. Rāma's vow to protect all who surrender)",
    "True to His Noble Vow — unfailingly sheltering all who seek refuge in Him.",
    [
      "vṛ_5U"
    ]
  ],
  [
    456,
    49,
    "सुमुखः",
    "sumukhaḥ",
    "सुमुखः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + मुख (radiant, serene countenance; Bahuvrīhi)",
    "Of Radiant, Compassionate Countenance shining with serene grace.",
    []
  ],
  [
    457,
    49,
    "सूक्ष्मः",
    "sūkṣmaḥ",
    "सूक्ष्मः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सूक्ष्म (infinitely subtle, beyond physical elements — Kaṭha 1.3.12)",
    "Subtler than the Subtlest — pervading all space and consciousness invisibly.",
    []
  ],
  [
    458,
    49,
    "सुघोषः",
    "sughoṣaḥ",
    "सुघोषः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + घुष (10P, विशब्दने) + घञ् (घोषः 'auspicious sound / Vedic chant'; Bahuvrīhi)",
    "Of Auspicious, Uplifting Resonance — whose voice is the sacred Vedas and Pāñcajanya conch.",
    [
      "ghuṣ_10P"
    ]
  ],
  [
    459,
    49,
    "सुखदः",
    "sukhadaḥ",
    "सुखदः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सुख (joy/bliss) + डुदाञ् (3U, दाने) + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "Bestower of True Inner Happiness and Liberation to all sincere seekers.",
    [
      "dā_3U"
    ]
  ],
  [
    460,
    49,
    "सुहृत्",
    "suhṛt",
    "सुहृत्",
    "Nom. Sg. Masc. (प्रथमा एक., द्-stem)",
    "सु + हृद् (हृञ् 1U 'heart' — Pāṇ. 5.4.150 'सुहृद्दुर्हृदौ मित्रामित्रयोः')",
    "The Unconditional Friend of all beings, doing good without expecting anything in return (Gītā 5.29).",
    [
      "hṛ_1U"
    ]
  ],
  [
    461,
    49,
    "मनोहरः",
    "manoharaḥ",
    "मनोहरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मनस् (मन 4A + असुन्) + हृञ् (1U, हरणे) + अच् (Upapada Tatpuruṣa)",
    "Captivator of Hearts and Minds through His boundless beauty and bliss.",
    [
      "hṛ_1U",
      "man_4A"
    ]
  ],
  [
    462,
    49,
    "जितक्रोधः",
    "jitakrodhaḥ",
    "जितक्रोधो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "जि (1P, जये) + क्त (जित) + क्रोध (क्रुध 4P + घञ्; Bahuvrīhi)",
    "Master over Anger — ever composed in tranquil equanimity.",
    [
      "ji_1P",
      "krudh_4P"
    ]
  ],
  [
    463,
    49,
    "वीरबाहुः",
    "vīrabāhuḥ",
    "वीरबाहु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वीर (valiant) + बाहु (arm; Bahuvrīhi)",
    "Of Valiant, Mighty Arms upholding righteousness across all worlds.",
    []
  ],
  [
    464,
    49,
    "विदारणः",
    "vidāraṇaḥ",
    "र्विदारणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + दॄ (9P, विदारणे) + णिच् + ल्युट् (Pāṇ. 3.1.134 → विदारणः 'sunderer')",
    "Sunderer of adharma and worldly bondage (as Śrī Narasiṁha).",
    [
      "dṝ_9P"
    ]
  ],
  [
    465,
    50,
    "स्वापनः",
    "svāpanaḥ",
    "स्वापनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ञिष्वप (2P, शये) + णिच् (Caus.) + ल्युट् (Pāṇ. 3.1.134 → स्वापनः 'giver of deep rest')",
    "He who lulls the cosmos into restorative rest at pralaya.",
    [
      "svap_2P"
    ]
  ],
  [
    466,
    50,
    "स्ववशः",
    "svavaśaḥ",
    "स्ववशो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्व + वश (वश 2P, कान्तौ + अच् 'independent mastery'; Bahuvrīhi)",
    "Completely Self-Governed — utterly independent in creation, preservation, and grace.",
    [
      "vaś_2P"
    ]
  ],
  [
    467,
    50,
    "व्यापी",
    "vyāpī",
    "व्यापी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "वि + आपॢ (5P, व्याप्तौ) + णिनि (Pāṇ. 3.2.78 → व्यापिन् → व्यापी)",
    "All-Pervading like boundless space, filling every atom within and without.",
    [
      "āp_5P"
    ]
  ],
  [
    468,
    50,
    "नैकात्मा",
    "naikātmā",
    "नैकात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "न + एक + आत्मन् (अत+मनिन्; Bahuvrīhi 'manifesting in manifold divine forms')",
    "Manifesting in Countless Divine Forms to protect Dharma across every age.",
    [
      "at_1P"
    ]
  ],
  [
    469,
    50,
    "नैककर्मकृत्",
    "naikakarmakṛt",
    "नैककर्मकृत्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "न + एक + कर्मन् (डुकृञ्+मनिन्) + डुकृञ् (8U) + क्विप् + तुक् (Pāṇ. 3.2.76)",
    "Performer of Countless Cosmic Works of creation, preservation, and liberation.",
    [
      "kṛ_8U"
    ]
  ],
  [
    470,
    50,
    "वत्सरः",
    "vatsaraḥ",
    "वत्सरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वस (1P, निवासे) + सरन् (Uṇādi 3.72 'वसति सर्वं यस्मिन् स वत्सरः')",
    "The Cosmic Abode and Year in whom every living being dwells.",
    [
      "vas_1P"
    ]
  ],
  [
    471,
    50,
    "वत्सलः",
    "vatsalaḥ",
    "वत्सलो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वत्स (beloved child/devotee) + लच् (Taddhita Pāṇ. 5.2.96 'प्राणिस्थादातो लजन्यतरस्याम्')",
    "Overflowing with Tender Maternal Affection for His devotees.",
    []
  ],
  [
    472,
    50,
    "वत्सी",
    "vatsī",
    "वत्सी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "वत्स (all creatures as His beloved children / Vṛndāvana calves) + इनि (Pāṇ. 5.2.115)",
    "Loving Parent and Protector who cherishes all beings as His own children.",
    []
  ],
  [
    473,
    50,
    "रत्नगर्भः",
    "ratnagarbhaḥ",
    "रत्नगर्भो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "रत्न (jewels/spiritual treasures) + गर्भ (womb/ocean; Bahuvrīhi)",
    "The Jewel-Bearing Cosmic Ocean rich with infinite spiritual treasures.",
    []
  ],
  [
    474,
    50,
    "धनेश्वरः",
    "dhaneśvaraḥ",
    "धनेश्वरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "धन (wealth/prosperity) + ईश (2A, ऐश्वर्ये) + वरच् (Ṣaṣṭhī Tatpuruṣa)",
    "Sovereign Lord of all true wealth and spiritual abundance.",
    [
      "īś_2A"
    ]
  ],
  [
    475,
    51,
    "धर्मगुप्",
    "dharmagup",
    "धर्मगुब्",
    "Nom. Sg. Masc. (प्रथमा एक., प्-stem)",
    "धर्म (धृञ् 1U + मन्) + गुपू (1P, रक्षणे) + क्विप् (Pāṇ. 3.2.76 → गुप्; sandhi प्→ब्)",
    "The Vigilant Protector and Guardian of Eternal Dharma.",
    [
      "gup_1P",
      "dhṛ_1U"
    ]
  ],
  [
    476,
    51,
    "धर्मकृत्",
    "dharmakṛt",
    "धर्मकृद्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "धर्म (धृञ्+मन्) + डुकृञ् (8U) + क्विप् + तुक् (Pāṇ. 3.2.76 'practicing Dharma Himself to set an example')",
    "Exemplar and Doer of Dharma — living righteously to guide humanity.",
    [
      "kṛ_8U",
      "dhṛ_1U"
    ]
  ],
  [
    477,
    51,
    "धर्मी",
    "dharmī",
    "धर्मी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "धर्म (धृञ् 1U + मन्) + इनि (Pāṇ. 5.2.115 → धर्मिन् → धर्मी)",
    "The Eternal Upholder of all sacred dharmas.",
    [
      "dhṛ_1U"
    ]
  ],
  [
    478,
    51,
    "सत्",
    "sat",
    "सद",
    "Nom. Sg. Neut. (प्रथमा एक., त्-stem)",
    "अस (2P, भुवि) + शतृ (Pāṇ. 3.2.124 → सत् 'Pure Unchanging Existence')",
    "Pure Existence (Parama-Sat) — unconditioned Reality itself.",
    [
      "as_2P"
    ]
  ],
  [
    479,
    51,
    "असत्",
    "asat",
    "सत्",
    "Nom. Sg. Neut. (प्रथमा एक., त्-stem)",
    "नञ् (अ-) + अस (2P) + शतृ ('unmanifest / subtle transcendent Brahman beyond form')",
    "Beyond Manifested Form — the subtle, unmanifest ground of creation.",
    [
      "as_2P"
    ]
  ],
  [
    480,
    51,
    "क्षरम्",
    "kṣaram",
    "क्षरम",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "क्षर (1P, सञ्चलने) + अच् (all changing, manifest creation — Gītā 15.16)",
    "Manifested within all changing, moving creation.",
    [
      "kṣar_1P"
    ]
  ],
  [
    481,
    51,
    "अक्षरम्",
    "akṣaram",
    "क्षरम्",
    "Nom. Sg. Neut. (प्रथमा एक.)",
    "नञ् (अ-) + क्षर (1P) + अच् (the unchanging, imperishable Kūṭastha Brahman — Gītā 15.16)",
    "The Imperishable, Immutable Ground transcending all change.",
    [
      "kṣar_1P"
    ]
  ],
  [
    482,
    51,
    "अविज्ञाता",
    "avijñātā",
    "अविज्ञाता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "नञ् + वि + ज्ञा (9P) + तृच् ('beyond limited knower-known duality'; also विज्ञाता 'Knower')",
    "Transcending limited individual knowing — Pure Witness Consciousness.",
    [
      "jñā_9P"
    ]
  ],
  [
    483,
    51,
    "सहस्रांशुः",
    "sahasrāṁśuḥ",
    "सहस्रांशु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सहस्र (thousand) + अंशु (ray of light; Bahuvrīhi 'the radiant Sun')",
    "The Thousand-Rayed Sun illuminating every horizon.",
    []
  ],
  [
    484,
    51,
    "विधाता",
    "vidhātā",
    "र्विधाता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "वि + डुधाञ् (3U, धारणपोषणयोः) + तृच् (Pāṇ. 3.1.133 → विधातृ → विधाता)",
    "The Universal Sustainer who bears even Ādiśeṣa and the cosmic directions.",
    [
      "dhā_3U"
    ]
  ],
  [
    485,
    51,
    "कृतलक्षणः",
    "kṛtalakṣaṇaḥ",
    "कृतलक्षणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कृत (डुकृञ्+क्त) + लक्षण (लक्ष 10P + ल्युट् 'eternal conscious nature / author of Śāstra')",
    "Of Eternal Self-Luminous Nature and Author of sacred scriptures.",
    [
      "lakṣ_10P",
      "kṛ_8U"
    ]
  ],
  [
    486,
    52,
    "गभस्तिनेमिः",
    "gabhastinemiḥ",
    "गभस्तिनेमिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गभस्ति (rays of light) + नेमि (wheel/rim; Bahuvrīhi 'center of the radiant solar mandala')",
    "Center of the Wheel of Light — shining amidst radiant beams as the Sun.",
    []
  ],
  [
    487,
    52,
    "सत्त्वस्थः",
    "sattvasthaḥ",
    "सत्त्वस्थः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सत्त्व (अस 2P + शतृ + त्व 'purity/beings') + ष्ठा (1P) + क (Pāṇ. 3.2.4 'सुपि स्थः')",
    "Abiding serenely in pure Sattva and dwelling within all living beings.",
    [
      "sthā_1P",
      "as_2P"
    ]
  ],
  [
    488,
    52,
    "सिंहः",
    "siṁhaḥ",
    "सिंहो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "हिसि (7P, हिंसायाम्) + अच् (Pṛṣodarādi 6.3.109 → सिंहः 'courageous lion')",
    "The Mighty Lion of fearlessness, vanquishing all inner and outer darkness.",
    [
      "hiṁs_7P"
    ]
  ],
  [
    489,
    52,
    "भूतमहेश्वरः",
    "bhūtamaheśvaraḥ",
    "भूतमहेश्वरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भूत (भू+क्त) + महत् + ईश (2A) + वरच् (Ṣaṣṭhī Tatpuruṣa)",
    "The Great Sovereign Lord of all living beings (Gītā 5.29).",
    [
      "īś_2A",
      "bhū_1P"
    ]
  ],
  [
    490,
    52,
    "आदिदेवः",
    "ādidevaḥ",
    "आदिदेवो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "आदि (आङ्+डुदाञ् 3U+कि) + देव (दिवु 4P + अच्; Karmadhāraya)",
    "The Primordial Luminous Deity existing before all creation.",
    [
      "div_4P",
      "dā_3U"
    ]
  ],
  [
    491,
    52,
    "महादेवः",
    "mahādevaḥ",
    "महादेवो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् (→ महा) + देव (दिवु 4P + अच्; Karmadhāraya)",
    "The Great Radiant Lord — shining with supreme Self-knowledge.",
    [
      "div_4P"
    ]
  ],
  [
    492,
    52,
    "देवेशः",
    "deveśaḥ",
    "देवेशो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "देव (दिवु 4P + अच्) + ईश (2A) + क (Ṣaṣṭhī Tatpuruṣa 'देवानाम् ईशः')",
    "Sovereign Lord of all the Devas.",
    [
      "īś_2A",
      "div_4P"
    ]
  ],
  [
    493,
    52,
    "देवभृद्गुरुः",
    "devabhṛdguruḥ",
    "देवभृद्गुरुः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "देव + डुभृञ् (3U) + क्विप्+तुक् (देवभृत् 'Indra/upholder of Devas') + गुरु (गॄ 9P + कु)",
    "Preceptor and Sustainer even of Indra and all celestial guardians.",
    [
      "bhṛ_3U",
      "gṝ_9P"
    ]
  ],
  [
    494,
    53,
    "उत्तरः",
    "uttaraḥ",
    "उत्तरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "उत् + तॄ (1P, तरणे) + अप् ('उत्तीर्णः संसारात् — utterly transcending saṁsāra')",
    "Supreme and Transcendent — completely beyond the ocean of saṁsāra.",
    [
      "tṝ_1P"
    ]
  ],
  [
    495,
    53,
    "गोपतिः",
    "gopatiḥ",
    "गोपति",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गो (Earth / Vedas / Cows) + पा (2P, रक्षणे) + डति (पतिः)",
    "Guardian of the Earth, Sovereign of Vedic speech, and Beloved Cowherd of Vṛndāvana.",
    [
      "pā_2P"
    ]
  ],
  [
    496,
    53,
    "गोप्ता",
    "goptā",
    "र्गोप्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "गुपू (1P, रक्षणे) + तृच् (Pāṇ. 3.1.133 → गोप्तृ → गोप्ता 'protector')",
    "The Ever-Watchful Protector shielding all worlds and devotees.",
    [
      "gup_1P"
    ]
  ],
  [
    497,
    53,
    "ज्ञानगम्यः",
    "jñānagamyaḥ",
    "ज्ञानगम्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ज्ञान (ज्ञा 9P + ल्युट्) + गमॢ (1P, गतौ) + यत् (Pāṇ. 3.1.98; Tṛtīyā Tatpuruṣa)",
    "Attainable directly through Pure, Illumined Wisdom (Jñāna).",
    [
      "gam_1P",
      "jñā_9P"
    ]
  ],
  [
    498,
    53,
    "पुरातनः",
    "purātanaḥ",
    "पुरातनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुरा (Avyaya 'of old') + ट्यु (Taddhita Pāṇ. 4.3.23 'सायं चिरं प्राह्णे... पुरा + ट्यु' → पुरातनः)",
    "The Most Ancient Eternal Being existing prior to cosmic time.",
    []
  ],
  [
    499,
    53,
    "शरीरभूतभृत्",
    "śarīrabhūtabhṛt",
    "शरीरभूतभृद्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "शरीर (शॄ 9P + ईरन्) + भूत (भू 1P + क्त 'five elements') + डुभृञ् (3U) + क्विप्+तुक्",
    "Sustainer of the five great elements that compose every living body.",
    [
      "bhṛ_3U",
      "śṝ_9P",
      "bhū_1P"
    ]
  ],
  [
    500,
    53,
    "भोक्ता",
    "bhoktā",
    "भोक्ता",
    "Nom. Sg. Masc. (प्रथमा एक., तृ-stem)",
    "भुज (7U, पालनाभ्यवहारयोः) + तृच् (Pāṇ. 3.1.133 → भोक्तृ → भोक्ता)",
    "The Supreme Experiencer of infinite Bliss and Guardian of creation.",
    [
      "bhuj_7U"
    ]
  ],
  [
    501,
    53,
    "कपीन्द्रः",
    "kapīndraḥ",
    "कपीन्द्रो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कपि (Varāha / monkeys of Śrī Rāma) + इन्द्र (इदि 1P + रन्; Ṣaṣṭhī Tatpuruṣa)",
    "Lord of the Great Varāha Form and Sovereign beloved by Hanumān and the Vānaras (Śrī Rāma).",
    [
      "idi_1P"
    ]
  ],
  [
    502,
    53,
    "भूरिदक्षिणः",
    "bhūridakṣiṇaḥ",
    "भूरिदक्षिणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "भूरि (abundant) + दक्षिणा (दक्ष 1A + इनच् 'sacred gifts'; Bahuvrīhi)",
    "Overflowing in Munificence — bestowing boundless gifts and spiritual grace in Yajñas.",
    [
      "dakṣ_1A"
    ]
  ],
  [
    503,
    54,
    "सोमपः",
    "somapaḥ",
    "सोमपो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सोम (षुञ् 5U, अभिषवे + मन्) + पा (1P, पाने 'पिबति') + क (Pāṇ. 3.2.3; Upapada Tatpuruṣa)",
    "Partaker of the sacred Vedic Soma offering in every pure sacrifice.",
    [
      "pā_1P",
      "su_5U"
    ]
  ],
  [
    504,
    54,
    "अमृतपः",
    "amṛtapaḥ",
    "ऽमृतपः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अमृत (नञ्+मृङ् 6A+क्त 'immortal nectar') + पा (1P, पाने) + क (Pāṇ. 3.2.3)",
    "Ever Drinking the Immortal Nectar of His own infinite Bliss.",
    [
      "pā_1P",
      "mṛ_6A"
    ]
  ],
  [
    505,
    54,
    "सोमः",
    "somaḥ",
    "सोमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "षुञ् (5U, अभिषवे) + मन् (Uṇādi 1.139 → सोमः 'nourishing Moon / nectar of devotion')",
    "The Nourishing Moon who ripens all herbs and cools the hearts of devotees (Gītā 15.13).",
    [
      "su_5U"
    ]
  ],
  [
    506,
    54,
    "पुरुजित्",
    "purujit",
    "पुरुजित्",
    "Nom. Sg. Masc. (प्रथमा एक., त्-stem)",
    "पुरु (many/all) + जि (1P, जये) + क्विप् + तुक् (Pāṇ. 3.2.76 & 6.1.71)",
    "Conqueror of Many — effortlessly overcoming all obstacles to Dharma.",
    [
      "ji_1P"
    ]
  ],
  [
    507,
    54,
    "पुरुसत्तमः",
    "purusattamaḥ",
    "पुरुसत्तमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुरु (manifold forms) + सत् (अस 2P + शतृ) + तमप् (superlative 'most excellent')",
    "The Highest and Best in all His manifold forms and manifestations.",
    [
      "as_2P"
    ]
  ],
  [
    508,
    54,
    "विनयः",
    "vinayaḥ",
    "विनयो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वि + णीञ् (1U, प्रापणे) + अच् (Pāṇ. 3.3.56 → विनयः 'humility / gentle discipline')",
    "Humble Grace and Wise Discipline — gently correcting the arrogant and guiding seekers.",
    [
      "nī_1U"
    ]
  ],
  [
    509,
    54,
    "जयः",
    "jayaḥ",
    "जयः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "जि (1P, जये) + अच् (Pāṇ. 3.3.56 → जयः 'triumph')",
    "Victory Itself — naturally triumphant over every opposing force.",
    [
      "ji_1P"
    ]
  ],
  [
    510,
    54,
    "सत्यसन्धः",
    "satyasandhaḥ",
    "सत्यसन्धो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सत्य (अस 2P + शतृ+यत्) + सम् + डुधाञ् (3U) + अङ् (सन्धा 'vow/pledge'; Bahuvrīhi)",
    "True to Every Promise — whose resolve and covenant never fail.",
    [
      "dhā_3U",
      "as_2P"
    ]
  ],
  [
    511,
    54,
    "दाशार्हः",
    "dāśārhaḥ",
    "दाशार्हः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दाश (दाशृ 1U, दाने 'gift/offering') + अर्ह (अर्ह 1P, पूजायाम् 'worthy'; also Yadu-Daśārha clan)",
    "Supremely Worthy of every pure offering — and Jewel of the Daśārha (Yādava) lineage.",
    [
      "arh_1P",
      "dāś_1U"
    ]
  ],
  [
    512,
    54,
    "सात्वतां पतिः",
    "sātvatāṁ patiḥ",
    "सात्वतां पतिः",
    "Gen. Pl. Masc. (षष्ठी बहु.) + Nom. Sg. Masc. (प्रथमा एक.)",
    "सात्वत् (pure Sāttvika devotees / Sātvata clan, Gen. Pl. सात्वताम्) · पा (2P, रक्षणे) + डति (पतिः)",
    "Beloved Sovereign and Protector of all pure-hearted Sāttvika devotees.",
    [
      "pā_2P"
    ]
  ],
  [
    513,
    55,
    "जीवः",
    "jīvaḥ",
    "जीवो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "जीव (1P, प्राणधारणे) + अच् (Pāṇ. 3.1.134 → जीवः 'living spirit')",
    "The Living Indweller sustaining the vital breath of every creature.",
    [
      "jīv_1P"
    ]
  ],
  [
    514,
    55,
    "विनयिता साक्षी",
    "vinayitā sākṣī",
    "विनयिता साक्षी",
    "Nom. Sg. Masc. (तृ-stem + इन्-stem)",
    "वि + णीञ् (1U) + णिच् + तृच् (विनयितृ 'humble devotee's guide') · साक्षात् + ईक्ष (1A) + इनि (साक्षी)",
    "Direct Witness of every devotee's humility, reverence, and inner sincerity.",
    [
      "nī_1U",
      "īkṣ_1A"
    ]
  ],
  [
    515,
    55,
    "मुकुन्दः",
    "mukundaḥ",
    "मुकुन्दो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मुक्ति (मुचॢ 6U + क्तिन्) + डुदाञ् (3U, दाने) + क (Pṛṣodarādi 6.3.109 'मुक्तिं ददातीति मुकुन्दः')",
    "Śrī Mukunda — the Joyful Bestower of Liberation (Mokṣa).",
    [
      "muc_6U",
      "dā_3U"
    ]
  ],
  [
    516,
    55,
    "अमितविक्रमः",
    "amitavikramaḥ",
    "ऽमितविक्रमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् + मा (2P) + क्त (अमित 'immeasurable') + वि + क्रमु (1P) + घञ् (Bahuvrīhi)",
    "Of Immeasurable Strides and Boundless Valor (Trivikrama).",
    [
      "kram_1P",
      "mā_2P"
    ]
  ],
  [
    517,
    55,
    "अम्भोनिधिः",
    "ambhonidhiḥ",
    "अम्भोनिधि",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अम्भस् (cosmic waters / all realms) + नि + डुधाञ् (3U) + कि (निधिः 'ocean/reservoir')",
    "The Infinite Cosmic Ocean sustaining all Devas, humans, and worlds.",
    [
      "dhā_3U"
    ]
  ],
  [
    518,
    55,
    "अनन्तात्मा",
    "anantātmā",
    "रनन्तात्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "नञ् + अन्त (limitless in space, time & essence) + आत्मन् (अत 1P + मनिन्; Bahuvrīhi)",
    "The Infinite Self completely unbounded by time, space, or form.",
    [
      "at_1P"
    ]
  ],
  [
    519,
    55,
    "महोदधिशयः",
    "mahodadhiśayaḥ",
    "महोदधिशयो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + उदधि (उद+डुधाञ्+कि 'great ocean') + शीङ् (2A, स्वप्ने) + अच् (Pāṇ. 3.2.15 'अधिकरणे शेतेः')",
    "Serenely Reclining upon the Great Cosmic Ocean (Kṣīrasāgara) during cosmic repose.",
    [
      "śī_2A",
      "dhā_3U"
    ]
  ],
  [
    520,
    55,
    "अन्तकः",
    "antakaḥ",
    "ऽन्तकः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अन्त (end/dissolution) + ण्वुल् ('अन्तं करोति भूतानां प्रलयकाले')",
    "The Final Dissolver who gracefully brings every cycle to completion.",
    []
  ],
  [
    521,
    56,
    "अजः",
    "ajaḥ",
    "अजो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + जनी (4A) + ड (Unborn; also 'अ' = Viṣṇu + जनी 'manifested from Brahman')",
    "The Unborn Eternal Lord (signified by the primordial syllable 'A' of Oṁ).",
    [
      "jan_4A"
    ]
  ],
  [
    522,
    56,
    "महार्हः",
    "mahārhaḥ",
    "महार्हः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् (highest worship) + अर्ह (1P, पूजायाम्) + अच् (Upapada)",
    "Supremely Worthy of the Highest Reverence and Devotion.",
    [
      "arh_1P"
    ]
  ],
  [
    523,
    56,
    "स्वाभाव्यः",
    "svābhāvyaḥ",
    "स्वाभाव्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्व + भाव (भू 1P + घञ्) + ष्यञ्/ण्यत् (Taddhita 'ever naturally established in perfection')",
    "Naturally and Effortlessly Perfect — eternally free from acquired change.",
    [
      "bhū_1P"
    ]
  ],
  [
    524,
    56,
    "जितामित्रः",
    "jitāmitraḥ",
    "जितामित्रः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "जि (1P, जये) + क्त (जित) + अमित्र (inner/outer foes: kāma, krodha, asuras; Bahuvrīhi)",
    "Conqueror of All Foes — both external adversaries and the inner six passions.",
    [
      "ji_1P"
    ]
  ],
  [
    525,
    56,
    "प्रमोदनः",
    "pramodanaḥ",
    "प्रमोदनः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "प्र + मुद (1A, हर्षे) + णिच् + ल्युट् (Pāṇ. 3.1.134 'प्रमोदयति भक्तान्')",
    "Ever-Joyful — filling the hearts of all who contemplate Him with radiant delight.",
    [
      "mud_1A"
    ]
  ],
  [
    526,
    56,
    "आनन्दः",
    "ānandaḥ",
    "आनन्दो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "आङ् + टुनदि (1P, समृद्धौ) + घञ् (Pāṇ. 3.3.18 → आनन्दः 'Supreme Bliss')",
    "Pure, Unconditional Bliss itself (Taittirīya 3.6 'आनन्दो ब्रह्मेति व्यजानात्').",
    [
      "nand_1P"
    ]
  ],
  [
    527,
    56,
    "नन्दनः",
    "nandanaḥ",
    "नन्दनो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "टुनदि (1P, समृद्धौ) + णिच् + ल्युट् (Pāṇ. 3.1.134 'नन्दयति सर्वान् भक्तान्')",
    "The Giver of Joy who delights every living soul.",
    [
      "nand_1P"
    ]
  ],
  [
    528,
    56,
    "नन्दः",
    "nandaḥ",
    "नन्दः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "टुनदि (1P) + अच् ('समृद्धः परमानन्देन नन्दः')",
    "Abundant in Fullness — completely rich in eternal spiritual bliss.",
    [
      "nand_1P"
    ]
  ],
  [
    529,
    56,
    "सत्यधर्मा",
    "satyadharmā",
    "सत्यधर्मा",
    "Nom. Sg. Masc. (प्रथमा एक., अन्-stem)",
    "सत्य (अस 2P + शतृ+यत्) + धर्मन् (धृञ् 1U + मनिन्, समासान्त अनिच् Pāṇ. 5.4.124)",
    "Whose Attributes and Laws of Dharma are eternally true and real.",
    [
      "dhṛ_1U",
      "as_2P"
    ]
  ],
  [
    530,
    56,
    "त्रिविक्रमः",
    "trivikramaḥ",
    "त्रिविक्रमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "त्रि (three worlds) + वि + क्रमु (1P, पादविक्षेपे) + घञ् (Bahuvrīhi — Ṛgveda 1.22.17)",
    "Śrī Trivikrama — who measured heaven, mid-space, and earth in three majestic strides.",
    [
      "kram_1P"
    ]
  ],
  [
    531,
    57,
    "महर्षिः कपिलाचार्यः",
    "maharṣiḥ kapilācāryaḥ",
    "महर्षिः कपिलाचार्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + ऋषि (ऋषी 6P 'गतौ/ज्ञाने' + इन्) · कपिल + आङ् + चर (1P) + ण्यत् (आचार्यः 'Preceptor')",
    "The Great Seer and Preceptor Kapila Muni, revealer of Sāṅkhya wisdom (Gītā 10.26).",
    [
      "ṛṣ_6P",
      "car_1P"
    ]
  ],
  [
    532,
    57,
    "कृतज्ञः",
    "kṛtajñaḥ",
    "कृतज्ञो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कृत (डुकृञ्+क्त 'universe/good deed') + ज्ञा (9P) + क (Pāṇ. 3.2.3; Upapada)",
    "Both the Manifest Cosmos and the Grateful Knower of every sincere act of devotion.",
    [
      "jñā_9P",
      "kṛ_8U"
    ]
  ],
  [
    533,
    57,
    "मेदिनीपतिः",
    "medinīpatiḥ",
    "मेदिनीपतिः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "मेदिनी (Earth) + पा (2P, रक्षणे) + डति (पतिः; Ṣaṣṭhī Tatpuruṣa)",
    "Sovereign Consort and Protector of Mother Earth.",
    [
      "pā_2P"
    ]
  ],
  [
    534,
    57,
    "त्रिपदः",
    "tripadaḥ",
    "त्रिपद",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "त्रि (three) + पद (पद 4A, गतौ + अच् 'three strides / three quarters beyond creation')",
    "Of Three Cosmic Strides (and abiding across waking, dream, and deep sleep).",
    [
      "pad_4A"
    ]
  ],
  [
    535,
    57,
    "त्रिदशाध्यक्षः",
    "tridaśādhyakṣaḥ",
    "स्त्रिदशाध्यक्षो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "त्रिदश (the three states / the Devas) + अधि + अक्षि (ईक्ष 1A) + षच् (5.4.113)",
    "Presiding Witness of waking, dream, and deep sleep — and Sovereign of all Devas.",
    [
      "īkṣ_1A"
    ]
  ],
  [
    536,
    57,
    "महाशृङ्गः",
    "mahāśṛṅgaḥ",
    "महाशृङ्गः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + शृङ्ग (mighty horn of Matsya Avatāra to which Manu's ark was moored; Bahuvrīhi)",
    "The Great-Horned Savior (Śrī Matsya) who guided Manu's vessel across the deluge.",
    []
  ],
  [
    537,
    57,
    "कृतान्तकृत्",
    "kṛtāntakṛt",
    "कृतान्तकृत्",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कृत + अन्त (कृतान्तः 'Death/Yama') + डुकृञ् (8U) + क्विप् + तुक् (Pāṇ. 3.2.76)",
    "Conqueror of Death itself — liberating devotees from the fear of mortality.",
    [
      "kṛ_8U"
    ]
  ],
  [
    538,
    58,
    "महावराहः",
    "mahāvarāhaḥ",
    "महावराहो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "महत् + वराह (cosmic Boar Avatāra uplifting the Earth; Karmadhāraya)",
    "Śrī Mahāvarāha — the Mighty Cosmic Boar who rescued the Earth from the abyss.",
    []
  ],
  [
    539,
    58,
    "गोविन्दः",
    "govindaḥ",
    "गोविन्दः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गो (Vedic mantras / Earth) + विदॢ (6U, लाभे) + श (Pāṇ. 3.1.138 'गोभिर्वेदैर्विन्द्यते')",
    "Śrī Govinda — realized through the sacred words of the Vedas.",
    [
      "vid_6U"
    ]
  ],
  [
    540,
    58,
    "सुषेणः",
    "suṣeṇaḥ",
    "सुषेणः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सु + सेना (noble celestial retinue; षत्व Pāṇ. 8.3.99 'एति संज्ञायामगात्' → सुषेणः)",
    "Surrounded by a Glorious, Auspicious Retinue of liberated sages and celestial attendants.",
    []
  ],
  [
    541,
    58,
    "कनकाङ्गदी",
    "kanakāṅgadī",
    "कनकाङ्गदी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "कनक (gold) + अङ्गद (armlet) + इनि (Pāṇ. 5.2.115 → कनकाङ्गदिन्)",
    "Adorned with gleaming Golden Armlets of royal majesty.",
    []
  ],
  [
    542,
    58,
    "गुह्यः",
    "guhyaḥ",
    "गुह्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गुहू (1U, संवरणे) + क्यप् (Pāṇ. 3.1.109 → गुह्यः 'profoundly hidden in the Upaniṣads/heart')",
    "The Deepest Sacred Mystery revealed in the Upaniṣads and inside the quiet heart.",
    [
      "guh_1U"
    ]
  ],
  [
    543,
    58,
    "गभीरः",
    "gabhīraḥ",
    "गभीरो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गभीर (profound, fathomless in wisdom, majesty, and compassion)",
    "Fathomlessly Profound in wisdom, majesty, strength, and serenity.",
    []
  ],
  [
    544,
    58,
    "गहनः",
    "gahanaḥ",
    "गहनो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गाहू (1A, विलोडने) + अन ('दुःप्रवेशः — impenetrable to ego yet witnessing all three states')",
    "Impenetrable to pride, yet serenely illuminating waking, dream, and sleep.",
    [
      "gāh_1A"
    ]
  ],
  [
    545,
    58,
    "गुप्तः",
    "guptaḥ",
    "गुप्त",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गुपू (1P, रक्षणे/गोपने) + क्त (Pāṇ. 3.2.102 → गुप्तः 'veiled from speech and thought')",
    "Hidden beyond ordinary speech and finite concepts (Taittirīya 2.4.1).",
    [
      "gup_1P"
    ]
  ],
  [
    546,
    58,
    "चक्रगदाधरः",
    "cakragadādharaḥ",
    "श्चक्रगदाधरः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "चक्र (Sudarśana = cosmic mind) + गदा (Kaumodakī = cosmic intellect) + धृञ् (1U) + अच्",
    "Bearer of the Radiant Discus (Cakra) and Mace (Gadā) to uphold cosmic order.",
    [
      "dhṛ_1U"
    ]
  ],
  [
    547,
    59,
    "वेधाः",
    "vedhāḥ",
    "वेधाः",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "वि + डुधाञ् (3U, धारणपोषणयोः) + असुन् (Uṇādi → वेधस् → वेधाः 'Creator/Ordainer')",
    "The Cosmic Ordainer who shapes the universe with impeccable artistry.",
    [
      "dhā_3U"
    ]
  ],
  [
    548,
    59,
    "स्वाङ्गः",
    "svāṅgaḥ",
    "स्वाङ्गो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "स्व + अङ्ग (Himself the sole instrumental means of creation; Bahuvrīhi)",
    "Self-Sufficient Creator needing no external tools outside His own being.",
    []
  ],
  [
    549,
    59,
    "अजितः",
    "ajitaḥ",
    "ऽजितः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "नञ् (अ-) + जि (1P, जये) + क्त (Pāṇ. 3.2.102 → अजितः 'unconquered')",
    "The Invincible One — never conquered in any realm or Avatāra.",
    [
      "ji_1P"
    ]
  ],
  [
    550,
    59,
    "कृष्णः",
    "kṛṣṇaḥ",
    "कृष्णो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "कृष (1P, विलेखने/आकर्षणे) + नक् (Uṇādi 3.4 — Śrī Kṛṣṇa Dvaipāyana & Devakīnandana)",
    "Śrī Kṛṣṇa — the All-Attractive Lord of radiant sapphire hue and infinite bliss.",
    [
      "kṛṣ_1P"
    ]
  ],
  [
    551,
    59,
    "दृढः",
    "dṛḍhaḥ",
    "दृढः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "दृहि (1P, वृद्धौ) + क्त (Pāṇ. 7.2.20 'दृढः स्थूलबलयोः' → दृढः 'firm/unyielding')",
    "Unshakeably Firm — whose nature, grace, and power never weaken.",
    [
      "dṛh_1P"
    ]
  ],
  [
    552,
    59,
    "सङ्कर्षणोऽच्युतः",
    "saṅkarṣaṇo'cyutaḥ",
    "सङ्कर्षणोऽच्युतः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "सम् + कृष (1P, आकर्षणे) + ल्युट् (सङ्कर्षणः) · नञ् + च्युङ् (1A) + क्त (अच्युतः 'unfalling')",
    "Śrī Saṅkarṣaṇa who draws all beings gently home at pralaya — and remains eternally Infallible (Acyuta).",
    [
      "kṛṣ_1P",
      "cyu_1A"
    ]
  ],
  [
    553,
    59,
    "वरुणः",
    "varuṇaḥ",
    "वरुणो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वृञ् (5U, वरणे) + उनन् (Uṇādi 3.53 'वृणोति संवृणोति रश्मीन् / जगत्')",
    "Varuṇa — the Encompassing Sovereign of cosmic waters and moral order (Ṛta).",
    [
      "vṛ_5U"
    ]
  ],
  [
    554,
    59,
    "वारुणः",
    "vāruṇaḥ",
    "वारुणो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "वरुण (वृञ्+उनन्) + अण् (Taddhita Apatya Pāṇ. 4.1.83 'sages Vasiṣṭha & Agastya')",
    "Manifested as the illustrious sages Vasiṣṭha and Agastya (sons of Varuṇa).",
    [
      "vṛ_5U"
    ]
  ],
  [
    555,
    59,
    "वृक्षः",
    "vṛkṣaḥ",
    "वृक्षः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ओव्रश्चू (6P, छेदने) + स (Uṇādi 3.66 → वृक्षः 'steadfast cosmic tree' — Śvetāśvatara 3.9)",
    "Unshakeable like a mighty Cosmic Tree sheltering all living beings in its shade.",
    [
      "vraśc_6P"
    ]
  ],
  [
    556,
    59,
    "पुष्कराक्षः",
    "puṣkarākṣaḥ",
    "पुष्कराक्षो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "पुष्कर (space/lotus) + अक्षि (ईक्ष 1A) + समासान्त षच् (Pāṇ. 5.4.113; Bahuvrīhi)",
    "Shining radiantly through the boundless sky and inside the lotus-eyes of grace.",
    [
      "īkṣ_1A"
    ]
  ],
  [
    557,
    59,
    "महामनाः",
    "mahāmanāḥ",
    "महामनाः",
    "Nom. Sg. Masc. (प्रथमा एक., अस्-stem)",
    "महत् (→ महा) + मनस् (मन 4A + असुन् Uṇādi 4.188; Bahuvrīhi)",
    "The Magnanimous One — accomplishing creation, sustenance, and grace by sheer benevolent thought.",
    [
      "man_4A"
    ]
  ],
  [
    558,
    60,
    "भगवान्",
    "bhagavān",
    "भगवान्",
    "Nom. Sg. Masc. (प्रथमा एक., मतुप्-stem)",
    "भग (भज 1U + घञ् 'sixfold perfection: Aiśvarya, Dharma, Yaśas, Śrī, Jñāna, Vairāgya') + मतुप् (5.2.94)",
    "Śrī Bhagavān — the Complete Embodiment of all six supreme divine splendors (Viṣṇu Purāṇa 6.5.74).",
    [
      "bhaj_1U"
    ]
  ],
  [
    559,
    60,
    "भगहा",
    "bhagahā",
    "भगहा",
    "Nom. Sg. Masc. (प्रथमा एक., हन्-stem)",
    "भग (ephemeral worldly fortunes) + हन (2P) + क्विप् (Pāṇ. 3.2.87 → हा)",
    "He who gracefully withdraws temporary material glories at cosmic dissolution.",
    [
      "han_2P",
      "bhaj_1U"
    ]
  ],
  [
    560,
    60,
    "आनन्दी",
    "ānandī",
    "ऽऽनन्दी",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "आङ् + टुनदि (1P, समृद्धौ) + घञ् (आनन्दः) + इनि (Pāṇ. 5.2.115 → आनन्दिन् → आनन्दी)",
    "Eternally Blissful — overflowing with pure, uncaused inner joy.",
    [
      "nand_1P"
    ]
  ],
  [
    561,
    60,
    "वनमाली",
    "vanamālī",
    "वनमाली",
    "Nom. Sg. Masc. (प्रथमा एक., इन्-stem)",
    "वनमाला (Vaijayantī forest-flower garland of five elements) + इनि (Pāṇ. 5.2.115)",
    "Adorned with the fragrant Vaijayantī Garland of wild flowers.",
    []
  ],
  [
    562,
    60,
    "हलायुधः",
    "halāyudhaḥ",
    "हलायुधः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "हल (plough) + आङ् + युध (4A, सम्प्रहारे) + घञ् (आयुधम् 'weapon'; Bahuvrīhi)",
    "Wielder of the Plough (Śrī Balarāma) — cultivator of abundance and strength.",
    [
      "yudh_4A"
    ]
  ],
  [
    563,
    60,
    "आदित्यः",
    "ādityaḥ",
    "आदित्यो",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "अदिति + ण्य (Taddhita Pāṇ. 4.1.85 'son of Aditi' / आङ्+डुदाञ् 3U 'radiant Sun')",
    "Son of Aditi (Śrī Vāmana) and the Resplendent Solar Spirit.",
    [
      "dā_3U"
    ]
  ],
  [
    564,
    60,
    "ज्योतिरादित्यः",
    "jyotirādityaḥ",
    "ज्योतिरादित्यः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "ज्योतिस् (द्युत 1A + इसि Uṇādi 2.113 'Light') + आदित्य (abiding in the solar orb)",
    "The Pure Light of Consciousness shining within the orb of the Sun.",
    [
      "dyut_1A"
    ]
  ],
  [
    565,
    60,
    "सहिष्णुः",
    "sahiṣṇuḥ",
    "सहिष्णु",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "षह (1A, मर्षणे) + इष्णुच् (Pāṇ. 3.2.136 'शीतोष्णादिद्वन्द्वसहिष्णुः')",
    "All-Enduring — remaining serenely balanced amidst all pairs of opposites.",
    [
      "sah_1A"
    ]
  ],
  [
    566,
    60,
    "गतिसत्तमः",
    "gatisattamaḥ",
    "र्गतिसत्तमः",
    "Nom. Sg. Masc. (प्रथमा एक.)",
    "गति (गमॢ 1P + क्तिन् 'refuge/path') + सत् (अस 2P + शतृ) + तमप् (superlative)",
    "The Highest, Most Excellent Refuge and Ultimate Destination of all souls.",
    [
      "gam_1P",
      "as_2P"
    ]
  ]
]""")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    if (Path.cwd() / "dhatus.json").exists():
        return Path.cwd()
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\apply_vsn_batch_04_s46_60.py")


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
        next_v = max(cur_v, 50)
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
    print(f"Śrī Viṣṇu Sahasranāma Batch 4  : Ślokas 46–60 ({len(NAMES)} names traced · #426–#566)")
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
    print('  git commit -m "Add Viṣṇu Sahasranāma Batch 4 (Ślokas 46-60, Names 426-566) scriptural usages & Pāṇinian derivations"')
    print("  git push")


if __name__ == "__main__":
    main()
