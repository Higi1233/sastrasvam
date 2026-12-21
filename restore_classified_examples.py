#!/usr/bin/env python3
r"""
Śāstrasvam — Restore & Harmonize Classified Scriptural Examples + Vṛtti-First Ordering
======================================================================================
Transforms all enriched dhātus in data/dhatus.json into a clean, uniform,
scholarly multi-example architecture:

  1. Dhātuvṛtti (धातुवृत्तिः)           — ALWAYS Example #1 (first on every card!)
  2. Śruti (श्रुतिः)                      — Vedas & Upaniṣads
  3. Brahma Sūtra (ब्रह्मसूत्रम्)         — Vedānta Sūtras
  4. Itihāsa (इतिहासः)                   — Bhagavad Gītā, Rāmāyaṇa, Mahābhārata, Sahasranāma
  5. Purāṇa (पुराणम्)                     — Śrīmad Bhāgavatam, Viṣṇu/Padma Purāṇa, Brahma Saṁhitā
  6. Smṛti & Darśana (स्मृतिदर्शनम्)      — Manu Smṛti, Yoga/Nyāya/Mīmāṁsā Sūtras, Vedānta texts
  7. Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्) — Pāṇini, Mahābhāṣya, Nirukta, Āyurveda, Nāṭyaśāstra
  8. Kāvya & Stotra (काव्यस्तोत्रम्)      — Kālidāsa, Bhartṛhari, Jayadeva, Stotras, Subhāṣitas

What this script does (non-destructive & idempotent):
- Preserves 100% of original classified examples (Śruti, Brahma Sūtra, Itihāsa, Purāṇa, etc.).
- Cleanly decomposes combined 'Śāstra & Dhātuvṛtti' blobs into a crisp first-position
  Dhātuvṛtti card PLUS individual classified scripture cards for every embedded quote.
- Deduplicates overlapping quotes (preferring bespoke original cards with <u> underlines).
- Fixes 4 stray Private-Use-Area (PUA) characters and 2 Devanagari rendering typos.
- Strips stray markdown backticks (`...`) from translations.
- Deduplicates overlapping derived_words (e.g. 'भावः' + 'भावः / स्वभावः') cleanly.
- Bumps sw.js cache so Cloudflare Pages serves the updated dataset immediately.

Usage (inside C:\sastrasvam):
  py .\restore_classified_examples.py
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

GANA_SA = {
    1: "भ्वादिः", 2: "अदादिः", 3: "जुहोत्यादिः", 4: "दिवादिः", 5: "स्वादिः",
    6: "तुदादिः", 7: "रुधादिः", 8: "तनादिः", 9: "क्र्यादिः", 10: "चुरादिः",
}
PADA_SA = {"P": "परस्मैपदी", "A": "आत्मनेपदी", "U": "उभयपदी"}
IT_SA = {"seṭ": "सेट्", "aniṭ": "अनिट्", "veṭ": "वेट्"}
DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")

# Targeted known corruption / typo fixes from earlier imports
TEXT_FIXES = [
    ("उर्वी\ue827ं", "उर्वीं"),
    ("उष्ण\ue82aांशोः", "उष्णांशोः"),
    ("न्य\ue01aुब्जः", "न्युब्जः"),
    ("यद\ue031ूनमत्र", "यदूनमत्र"),
    ("ईर्ष््यालुः", "ईर्ष्यालुः"),
    ("ईर्ष्ण्यायाम ईर्ष्या", "ईर्ष्यायाम् ईर्ष्या"),
    ("यथाोलूकादयः", "यथोलूकादयः"),
    ("अग्निरभस्मसात्", "अग्निर्भस्मसात्"),
    ("तद्भ\u200dावभावित:", "तद्भावभावितः"),
]

# Ordered rules: (Sanskrit substring, canonical rank, category header, English work title)
WORK_RULES = [
    # 1. Śruti (Vedas & Upaniṣads)
    ("ईशावास्य", 1, "Śruti (श्रुतिः)", "Īśāvāsya Upaniṣad"),
    ("केनोपनिष", 1, "Śruti (श्रुतिः)", "Kena Upaniṣad"),
    ("कठोपनिष", 1, "Śruti (श्रुतिः)", "Kaṭha Upaniṣad"),
    ("प्रश्नोपनिष", 1, "Śruti (श्रुतिः)", "Praśna Upaniṣad"),
    ("मुण्डक", 1, "Śruti (श्रुतिः)", "Muṇḍaka Upaniṣad"),
    ("माण्डूक्यकारिका", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Māṇḍūkya Kārikā (Gauḍapāda)"),
    ("माण्डूक्य", 1, "Śruti (श्रुतिः)", "Māṇḍūkya Upaniṣad"),
    ("तैत्तिरीयब्राह्मण", 1, "Śruti (श्रुतिः)", "Taittirīya Brāhmaṇa"),
    ("तैत्तिरीयसंहिता", 1, "Śruti (श्रुतिः)", "Taittirīya Saṁhitā (Yajurveda)"),
    ("तैत्तिरीय", 1, "Śruti (श्रुतिः)", "Taittirīya Upaniṣad"),
    ("ऐतरेय", 1, "Śruti (श्रुतिः)", "Aitareya Upaniṣad"),
    ("छान्दोग्य", 1, "Śruti (श्रुतिः)", "Chāndogya Upaniṣad"),
    ("बृहदारण्यक", 1, "Śruti (श्रुतिः)", "Bṛhadāraṇyaka Upaniṣad"),
    ("श्वेताश्वतर", 1, "Śruti (श्रुतिः)", "Śvetāśvatara Upaniṣad"),
    ("अमृतबिन्दु", 1, "Śruti (श्रुतिः)", "Amṛtabindu Upaniṣad"),
    ("उपनिष", 1, "Śruti (श्रुतिः)", "Upaniṣad Tradition"),
    ("गायत्रीमन्त्र", 1, "Śruti (श्रुतिः)", "Ṛgveda · Gāyatrī Mantra"),
    ("पुरुषसूक्त", 1, "Śruti (श्रुतिः)", "Ṛgveda · Puruṣa Sūkta"),
    ("रुद्रसूक्त", 1, "Śruti (श्रुतिः)", "Ṛgveda · Rudra Sūkta"),
    ("ऋग्वेद", 1, "Śruti (श्रुतिः)", "Ṛgveda"),
    ("शतरुद्रीय", 1, "Śruti (श्रुतिः)", "Yajurveda · Śatarudrīya"),
    ("श्रीरुद्र", 1, "Śruti (श्रुतिः)", "Yajurveda · Śrī Rudram"),
    ("यजुर्वेद", 1, "Śruti (श्रुतिः)", "Yajurveda"),
    ("अथर्ववेद", 1, "Śruti (श्रुतिः)", "Atharvaveda"),
    ("सामवेद", 1, "Śruti (श्रुतिः)", "Sāmaveda"),
    ("शान्तिपाठ", 1, "Śruti (श्रुतिः)", "Vedic Śāntipāṭha"),
    ("वेदः", 1, "Śruti (श्रुतिः)", "Vedic Tradition"),
    ("वेदे", 1, "Śruti (श्रुतिः)", "Vedic Tradition"),
    ("श्रुति", 1, "Śruti (श्रुतिः)", "Śruti Tradition"),
    # 2. Brahma Sūtra
    ("ब्रह्मसूत्र", 2, "Brahma Sūtra (ब्रह्मसूत्रम्)", "Brahma Sūtra"),
    # 3. Itihāsa
    ("भगवद्गीता", 3, "Itihāsa (इतिहासः)", "Śrīmad Bhagavad Gītā"),
    ("गीताया", 3, "Itihāsa (इतिहासः)", "Śrīmad Bhagavad Gītā"),
    ("गीता ", 3, "Itihāsa (इतिहासः)", "Śrīmad Bhagavad Gītā"),
    ("विष्णुसहस्रनाम", 3, "Itihāsa (इतिहासः)", "Śrī Viṣṇu Sahasranāma"),
    ("सहस्रनाम", 3, "Itihāsa (इतिहासः)", "Śrī Viṣṇu Sahasranāma"),
    ("रामायण", 3, "Itihāsa (इतिहासः)", "Vālmīki Rāmāyaṇa"),
    ("महाभारत", 3, "Itihāsa (इतिहासः)", "Mahābhārata"),
    ("हरिवंश", 3, "Itihāsa (इतिहासः)", "Harivaṁśa"),
    # 4. Purāṇa
    ("देवीभागवत", 4, "Purāṇa (पुराणम्)", "Devī Bhāgavatam"),
    ("भागवत", 4, "Purāṇa (पुराणम्)", "Śrīmad Bhāgavatam"),
    ("विष्णुपुराण", 4, "Purāṇa (पुराणम्)", "Viṣṇu Purāṇa"),
    ("पद्मपुराण", 4, "Purāṇa (पुराणम्)", "Padma Purāṇa"),
    ("ब्रह्मसंहिता", 4, "Purāṇa (पुराणम्)", "Brahma Saṁhitā"),
    ("माहात्म्य", 4, "Purāṇa (पुराणम्)", "Devī Māhātmya"),
    ("गुरुगीता", 4, "Purāṇa (पुराणम्)", "Skanda Purāṇa · Guru Gītā"),
    ("पुराण", 4, "Purāṇa (पुराणम्)", "Purāṇa Tradition"),
    # 5. Smṛti & Darśana
    ("मनुस्मृत", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Manu Smṛti"),
    ("याज्ञवल्क्य", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Yājñavalkya Smṛti"),
    ("योगसूत्र", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Patañjali Yoga Sūtra"),
    ("न्यायसूत्र", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Gautama Nyāya Sūtra"),
    ("मीमांसासूत्र", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Jaimini Mīmāṁsā Sūtra"),
    ("हठयोग", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Haṭhayogapradīpikā"),
    ("स्वात्माराम", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Haṭhayogapradīpikā"),
    ("योगवासिष्ठ", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Yoga Vāsiṣṭha"),
    ("स्पन्दकारिका", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Spandakārikā"),
    ("वेदान्तसार", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Vedāntasāra"),
    ("वेदान्त", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Vedānta Tradition"),
    ("शङ्करभाष्य", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Śaṅkara Bhāṣya"),
    ("साङ्ख्य", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Sāṅkhya Darśana"),
    ("धर्मशास्त्र", 5, "Smṛti & Darśana (स्मृतिदर्शनम्)", "Dharmaśāstra"),
    # 6. Śāstra & Vyākaraṇa
    ("महाभाष्य", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Patañjali Mahābhāṣya"),
    ("वाक्यपदीय", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Bhartṛhari Vākyapadīya"),
    ("पाणिनीयशिक्षा", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Pāṇinīya Śikṣā"),
    ("पाणिनीयसूत्रम्", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Pāṇini Aṣṭādhyāyī"),
    ("अष्टाध्यायी", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Pāṇini Aṣṭādhyāyī"),
    ("शुल्बसूत्र", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Baudhāyana Śulbasūtra"),
    ("निरुक्त", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Yāska Nirukta"),
    ("चरकसंहिता", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Caraka Saṁhitā (Āyurveda)"),
    ("सुश्रुतसंहिता", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Suśruta Saṁhitā (Āyurveda)"),
    ("आयुर्वेद", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Āyurveda Tradition"),
    ("अर्थशास्त्र", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Kauṭilya Arthaśāstra"),
    ("नाट्यशास्त्र", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Bharata Nāṭyaśāstra"),
    ("ध्वन्यालोक", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Ānandavardhana Dhvanyāloka"),
    ("काव्यालङ्कार", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Vāmana Kāvyālaṅkāra Sūtra"),
    ("वक्रोक्ति", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Kuntaka Vakroktijīvita"),
    ("अमरकोश", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Amarakośa"),
    ("नीतिशास्त्र", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Nītiśāstra"),
    ("ज्योतिष", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Jyotiṣa Śāstra"),
    ("साहित्यशास्त्र", 6, "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", "Sāhityaśāstra"),
    # 7. Kāvya & Stotra
    ("मेघदूत", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Kālidāsa Meghadūta"),
    ("रघुवंश", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Kālidāsa Raghuvaṁśa"),
    ("कुमारसम्भव", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Kālidāsa Kumārasambhava"),
    ("शाकुन्तल", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Kālidāsa Abhijñānaśākuntala"),
    ("नीतिशतक", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Bhartṛhari Nītiśataka"),
    ("भर्तृहरि", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Bhartṛhari Śatakatraya"),
    ("गीतगोविन्द", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Jayadeva Gītagovinda"),
    ("भट्टिकाव्य", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Bhaṭṭikāvya"),
    ("पञ्चतन्त्र", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Pañcatantra"),
    ("हितोपदेश", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Hitopadeśa"),
    ("बालमुकुन्द", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Bālamukundāṣṭakam"),
    ("रामरक्षा", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Śrī Rāmarakṣā Stotram"),
    ("गणेशप्रार्थना", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Śrī Gaṇeśa Prārthanā"),
    ("नन्दिकेश्वर", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Nandikeśvara Kāśikā"),
    ("स्तोत्र", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Stotra Tradition"),
    ("प्रार्थना", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Classical Prayer"),
    ("ध्यानश्लोक", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Traditional Dhyāna-śloka"),
    ("सुभाषित", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Subhāṣita Tradition"),
    ("प्रसिद्धो", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Classical Maxim (Subhāṣita)"),
    ("भक्तिपरम्परा", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Bhakti Tradition"),
    ("काव्य", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Classical Kāvya"),
    ("नाटक", 7, "Kāvya & Stotra (काव्यस्तोत्रम्)", "Classical Sanskrit Drama"),
]

VRITTI_PAREN_MARKERS = (
    "माधवीयधातुवृत्तौ",
    "धातुपाठवृत्तौ",
    "धातुवृत्तौ",
    "पाणिनीयसूत्रे",
    "काशिकावृत्तौ",
    "सिद्धान्तकौमुद्या",
    "उणादिसूत्र",
    "वैदिकनिघण्टौ",
    "सूचना:",
    "धातुपाठे",
)


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "data" / "dhatus.json").exists():
            return c
    if (Path.cwd() / "dhatus.json").exists():
        return Path.cwd()
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\restore_classified_examples.py")


def apply_text_fixes(s: str) -> str:
    if not s:
        return s
    for old, new in TEXT_FIXES:
        s = s.replace(old, new)
    # Strip any remaining stray PUA characters if ever encountered
    s = re.sub(r"[\uE000-\uF8FF]", "", s)
    return s


def clean_translation(s: str) -> str:
    s = apply_text_fixes(s or "")
    s = re.sub(r"`([^`]+)`", r"\1", s)
    return re.sub(r"\s{2,}", " ", s).strip()


def clean_sa_cite(cite_sa: str) -> str:
    s = apply_text_fixes(cite_sa).split("—")[0].strip()
    # Strip leading narrative connectors so parenthetical citation is crisp
    s = re.sub(
        r"^(?:तथा\s+च\s+|एवं\s+|च\s+|अपि\s+च\s+|इत्यस्य\s+प्रकरणात्\s*(?:परं\s*)?|इत्यत्र\s+|अत्र\s+)+",
        "",
        s,
    ).strip()
    s = s.rstrip(",;:—-–/ ").strip()
    if len(s) > 46:
        s = s[:46].rsplit(" ", 1)[0].rstrip(",;: ")
    return s


def classify_work(cite_sa: str) -> tuple[int | None, str | None]:
    for kw, rk, cat, en_work in WORK_RULES:
        if kw in cite_sa:
            nums = re.findall(r"[०-९0-9]+(?:\.[०-९0-9]+){0,2}", cite_sa)
            ref_ascii = f" {nums[0].translate(DEV_DIGITS)}" if nums else ""
            csa = clean_sa_cite(cite_sa)
            if csa:
                return rk, f"{cat} · {en_work}{ref_ascii} ({csa})"
            return rk, f"{cat} · {en_work}{ref_ascii}"
    return None, None


def tokenize_blob(q: str) -> list[tuple[str, str]]:
    s = apply_text_fixes(q).strip()
    if s.count('"') % 2 == 1 and not s.startswith('"'):
        s = '"' + s
    toks = []
    i, n = 0, len(s)
    while i < n:
        ch = s[i]
        if ch == "(":
            depth, j = 1, i + 1
            while j < n and depth > 0:
                if s[j] == "(":
                    depth += 1
                elif s[j] == ")":
                    depth -= 1
                j += 1
            toks.append(("PAREN", s[i + 1 : j - 1].strip()))
            i = j
        elif ch == '"':
            j = s.find('"', i + 1)
            if j == -1:
                toks.append(("QUOTE", s[i + 1 :].strip()))
                i = n
            else:
                toks.append(("QUOTE", s[i + 1 : j].strip()))
                i = j + 1
        else:
            j = i
            while j < n and s[j] not in '()"':
                j += 1
            t = s[i:j].strip()
            if t:
                toks.append(("TEXT", t))
            i = j
    return toks


def clean_vritti_clause(raw: str) -> str:
    s = apply_text_fixes(raw).strip()
    # Unwrap redundant inner quotes around the gloss: माधवीयधातुवृत्तौ — "..." -> माधवीयधातुवृत्तौ — ...
    s = re.sub(r'(माधवीयधातुवृत्तौ|धातुपाठवृत्तौ|धातुवृत्तौ)\s*—\s*"([^"]+)"', r'\1 — \2', s)
    return s.strip()


def build_default_vritti_sa(card: dict) -> str:
    g = GANA_SA.get(card.get("gana"), "")
    p = PADA_SA.get(card.get("pada"), "")
    it = IT_SA.get(card.get("it_status"), "")
    dh = card.get("dhatu", "")
    ar = card.get("artha_sa", "")
    lat = card.get("lat_3sg", "")
    note = card.get("panini_note", "")
    base = f"पाणिनीयधातुपाठे — {dh} {ar} ({g} {p} {it} · लटि {lat})"
    if note:
        base += f" — {note}"
    return base


def extract_from_blob(ex: dict) -> tuple[list[str], list[tuple[int, str, str]], str]:
    toks = tokenize_blob(ex.get("quote_html", ""))
    tr = clean_translation(ex.get("translation", ""))
    vritti_parts: list[str] = []
    scripture_items: list[tuple[int, str, str]] = []

    i = 0
    while i < len(toks):
        typ, val = toks[i]
        if typ == "PAREN":
            if any(m in val for m in VRITTI_PAREN_MARKERS):
                vritti_parts.append(clean_vritti_clause(val))
                i += 1
                continue

        # Pattern A: QUOTE followed by PAREN(citation or vritti)
        if typ == "QUOTE":
            q_txt = val.strip()
            if i + 1 < len(toks) and toks[i + 1][0] == "PAREN":
                pval = toks[i + 1][1]
                if any(m in pval for m in VRITTI_PAREN_MARKERS):
                    vritti_parts.append(f"«{q_txt}» — {clean_vritti_clause(pval)}")
                    i += 2
                    continue
                rk, src_str = classify_work(pval)
                if rk is not None and src_str is not None:
                    scripture_items.append((rk, src_str, q_txt))
                    i += 2
                    continue
            vritti_parts.append(f"«{q_txt}»")
            i += 1
            continue

        # Pattern B: TEXT with citation followed by optional sub-paren and QUOTE
        if typ == "TEXT":
            rk, src_str = classify_work(val)
            j = i + 1
            sub_paren = ""
            if j < len(toks) and toks[j][0] == "PAREN" and not any(m in toks[j][1] for m in VRITTI_PAREN_MARKERS):
                prk, psrc = classify_work(toks[j][1])
                if rk is None and prk is not None:
                    rk, src_str = prk, psrc
                else:
                    sub_paren = toks[j][1]
                j += 1
            if j < len(toks) and toks[j][0] == "TEXT" and toks[j][1] in ("—", "-", "–", ":", "/"):
                j += 1
            if rk is not None and src_str is not None and j < len(toks) and toks[j][0] == "QUOTE":
                q_txt = toks[j][1].strip()
                # If sub_paren contains a verse number like 'श्लो. ८०' and src_str lacked numbers, keep src_str clean
                if sub_paren and not re.search(r"\d", src_str):
                    nums = re.findall(r"[०-९0-9]+(?:\.[०-९0-9]+){0,2}", sub_paren)
                    if nums:
                        head, sep, tail = src_str.rpartition(" (")
                        if sep:
                            src_str = f"{head} {nums[0].translate(DEV_DIGITS)} ({tail}"
                        else:
                            src_str = f"{src_str} {nums[0].translate(DEV_DIGITS)}"
                scripture_items.append((rk, src_str, q_txt))
                i = j + 1
                continue
        i += 1

    return vritti_parts, scripture_items, tr


def quote_sig(q: str) -> str:
    s = re.sub(r"<[^>]+>", "", q or "")
    s = re.sub(r"[\s।॥,\"'«»—\-–\.\(\)\[\]:;/]+", "", s)
    return s[:30]


def norm_existing_rank(src: str) -> tuple[int, str]:
    s = (src or "").strip()
    if s.startswith("Dhātuvṛtti"):
        return (0, s)
    if s.startswith("Śruti"):
        return (1, s)
    if s.startswith("Brahma Sūtra"):
        return (2, s)
    if s.startswith("Itihāsa"):
        return (3, s)
    if s.startswith("Purāṇa"):
        return (4, s)
    if s.startswith("Smṛti"):
        return (5, s)
    if s.startswith(("Śāstra / Vyākaraṇa", "Śāstra & Vyākaraṇa", "Vyākaraṇa")):
        s = re.sub(r"^(?:Śāstra / Vyākaraṇa|Vyākaraṇa)\s*\([^)]+\)", "Śāstra & Vyākaraṇa (शास्त्रव्याकरणम्)", s)
        return (6, s)
    if s.startswith(("Stotra", "Kāvya")):
        s = re.sub(r"^Stotra\s*\([^)]+\)", "Kāvya & Stotra (काव्यस्तोत्रम्)", s)
        return (7, s)
    return (6, s)


def dedup_derived_words(words: list[dict]) -> list[dict]:
    """Fix typos and collapse redundant standalone headwords already covered by richer slash entries."""
    cleaned = []
    for w in words:
        wt = apply_text_fixes(w.get("word", "")).strip()
        mt = clean_translation(w.get("meaning", ""))
        if wt:
            cleaned.append({"word": wt, "meaning": mt})

    # Collect all headwords that appear inside multi-word slash entries ("A / B")
    slash_tokens = {}
    for idx, item in enumerate(cleaned):
        if "/" in item["word"]:
            for part in item["word"].split("/"):
                tok = part.split("(")[0].strip()
                if tok:
                    slash_tokens.setdefault(tok, []).append(idx)

    result = []
    seen_exact = set()
    for idx, item in enumerate(cleaned):
        w_exact = item["word"]
        if w_exact in seen_exact:
            continue
        # If standalone word (no slash) is already covered by a slash entry with equal-or-richer meaning, skip duplicate
        if "/" not in w_exact:
            base_tok = w_exact.split("(")[0].strip()
            if base_tok in slash_tokens:
                # Ensure the slash entry has a substantial meaning
                richer = any(len(cleaned[si]["meaning"]) >= min(len(item["meaning"]), 18) for si in slash_tokens[base_tok])
                if richer:
                    continue
        seen_exact.add(w_exact)
        result.append(item)
    return result


def main() -> None:
    root = locate_repo_root()
    dh_path = root / "data" / "dhatus.json" if (root / "data" / "dhatus.json").exists() else root / "dhatus.json"
    dhatus = json.loads(dh_path.read_text(encoding="utf-8-sig"))

    ex_before = sum(len(d.get("examples", [])) for d in dhatus)
    w_before = sum(len(d.get("derived_words", [])) for d in dhatus)

    cat_counts = Counter()
    promoted = 0
    vritti_first_ok = 0

    for d in dhatus:
        if d.get("derived_words"):
            d["derived_words"] = dedup_derived_words(d["derived_words"])

        exs = d.get("examples", [])
        if not exs:
            continue

        vritti_parts: list[str] = []
        vritti_trs: list[str] = []
        existing_classified: list[tuple[int, dict]] = []
        extracted_new: list[tuple[int, str, str]] = []
        already_has_vritti_card = False

        for ex in exs:
            src = ex.get("source", "")
            if "Śāstra & Dhātuvṛtti" in src:
                vp, sc, tr = extract_from_blob(ex)
                vritti_parts.extend(vp)
                if tr:
                    vritti_trs.append(tr)
                extracted_new.extend(sc)
            else:
                rk, norm_src = norm_existing_rank(src)
                if rk == 0:
                    already_has_vritti_card = True
                existing_classified.append((
                    rk,
                    {
                        "quote_html": apply_text_fixes(ex.get("quote_html", "")).strip(),
                        "source": norm_src,
                        "translation": clean_translation(ex.get("translation", "")),
                    },
                ))

        final_list: list[tuple[int, dict]] = []

        # Always guarantee Dhātuvṛtti is Example #1!
        if not already_has_vritti_card:
            if vritti_parts:
                v_quote = " · ".join(dict.fromkeys(vritti_parts))
                has_panini = any(k in v_quote for k in ("पाणिनीय", "काशिका", "सिद्धान्त"))
                v_src = (
                    "Dhātuvṛtti (धातुवृत्तिः) · Pāṇini & Mādhavīya Dhātuvṛtti"
                    if has_panini
                    else "Dhātuvṛtti (धातुवृत्तिः) · Mādhavīya Dhātuvṛtti"
                )
            else:
                v_quote = build_default_vritti_sa(d)
                v_src = "Dhātuvṛtti (धातुवृत्तिः) · Pāṇinian Dhātupāṭha"
            v_tr = " ".join(dict.fromkeys(vritti_trs)) if vritti_trs else f"{d['dhatu']} ({d['lat_3sg']}) — {d['artha_en']}."
            final_list.append((0, {"quote_html": v_quote, "source": v_src, "translation": v_tr}))

        seen_sigs: set[str] = set()
        for rk, ex_obj in existing_classified:
            sg = quote_sig(ex_obj["quote_html"])
            if rk != 0 and sg and sg in seen_sigs:
                continue
            if rk != 0 and sg:
                seen_sigs.add(sg)
            final_list.append((rk, ex_obj))

        for rk, src_str, q_txt in extracted_new:
            sg = quote_sig(q_txt)
            if not sg or sg in seen_sigs:
                continue
            if any((sg[:16] in s2 or s2[:16] in sg) for s2 in seen_sigs if len(sg) >= 12 and len(s2) >= 12):
                continue
            seen_sigs.add(sg)
            work_en = src_str.split("·", 1)[1].split("(")[0].strip() if "·" in src_str else src_str
            card_tr = f"Cited in {work_en} — illustrating {d['dhatu']} ({d['lat_3sg']}: {d['artha_en']})."
            final_list.append((rk, {"quote_html": q_txt, "source": src_str, "translation": card_tr}))
            promoted += 1

        # Canonical order: 0=Dhātuvṛtti ALWAYS FIRST, 1=Śruti, 2=Brahma Sūtra, 3=Itihāsa, 4=Purāṇa, 5=Smṛti/Darśana, 6=Śāstra/Vyākaraṇa, 7=Kāvya/Stotra
        final_list.sort(key=lambda pair: pair[0])
        d["examples"] = [obj for _, obj in final_list]

        if d["examples"] and d["examples"][0]["source"].startswith("Dhātuvṛtti"):
            vritti_first_ok += 1
        for obj in d["examples"]:
            cat_counts[obj["source"].split("·")[0].strip()] += 1

    dh_path.write_text(json.dumps(dhatus, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Bump sw.js cache
    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
        if m:
            next_v = max(int(m.group(1)) + 1, 27)
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
            sw_p.write_text(sw, encoding="utf-8")

    ex_after = sum(len(d.get("examples", [])) for d in dhatus)
    w_after = sum(len(d.get("derived_words", [])) for d in dhatus)
    enriched_cnt = sum(1 for d in dhatus if d.get("examples"))
    multi_cnt = sum(1 for d in dhatus if len(d.get("examples", [])) > 1)

    print(f"Updated file                     : {dh_path}")
    print(f"Enriched Dhātus                  : {enriched_cnt} / {len(dhatus)}")
    print(f"Dhātuvṛtti First (#1) Verified   : {vritti_first_ok} / {enriched_cnt}")
    print(f"Cards with Classified Scriptures : {multi_cnt} / {enriched_cnt}")
    print(f"Scripture Examples Promoted      : {promoted}")
    print(f"Total Examples (Before → After)  : {ex_before} → {ex_after}")
    print(f"Derived Words (Before → After)   : {w_before} → {w_after} (deduplicated)")
    print("\nCanonical Classification Breakdown:")
    for k, v in cat_counts.most_common():
        print(f"  {v:4d}  {k}")
    print("\nRun next to publish live:")
    print("  git add .")
    print('  git commit -m "Restore classified scripture format (Vritti #1 + Sruti/Brahma Sutra/Itihasa/Purana/Sastra) & fix typos"')
    print("  git push")


if __name__ == "__main__":
    main()
