#!/usr/bin/env python3
r"""
Śāstrasvam — Hovering Vyākaraṇa Sticky-Note Ticker Installer
============================================================
Adds a news-ticker-style hovering bottom bar that smoothly auto-scrolls
32 beginner-friendly Pāṇinian distinction rules (Pada, Seṭ/Aniṭ/Veṭ,
Sakarmaka/Akarmaka, It-Markers, Gaṇas, Avyayas, Kṛdantas & Sandhi).

Features:
  - Auto-pauses on hover · Click any rule chip for full Rule Card + Examples + Sūtra
  - Pause/Play, Speed (0.6× / 1× / 1.5×), Full Sticky-Note Wall (filterable by topic),
    and Minimize-to-Pill toggle (persisted in localStorage)
  - Light & Dark theme parity + hidden in Print mode + precached in sw.js v8

Usage (inside C:\sastrasvam):
  py .\add_vyakarana_ticker.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

RULES_DATA = json.loads(r"""[
  {
    "id": "r_pada_01",
    "cat": "Pada",
    "color": "#e0a952",
    "short": "Root has [ṅ] (ङ्) or low-pitch vowel → Ātmanepada (A)",
    "title": "How to Spot an Ātmanepada (A) Dhātu",
    "rule": "If a Dhātu in the Dhātupāṭha ends with the it-marker ङ् ([ṅ]) or has a low-pitched (anudātta) vowel it-marker, it conjugates in Ātmanepada (-ते endings).",
    "example": "शीङ् → शेते (sleeps) · लभ → लभते (obtains) · ष्मिङ् → स्मयते (smiles)",
    "sutra": "Pāṇini 1.3.12 (अनुदात्तङित आत्मनेपदम्)"
  },
  {
    "id": "r_pada_02",
    "cat": "Pada",
    "color": "#e0a952",
    "short": "Root has [ñ] (ञ्) or svarita vowel → Ubhayapada (U)",
    "title": "How to Spot an Ubhayapada (U) Dhātu",
    "rule": "If a Dhātu has ञ् ([ñ]) or a circumflex (svarita) vowel it-marker, it takes BOTH Parasmaipada and Ātmanepada endings depending on who gets the result of the action.",
    "example": "डुकृञ् → करोति / कुरुते · णीञ् → नयति / नयते · डुपचष् → पचति / पचते",
    "sutra": "Pāṇini 1.3.72 (स्वरितञितः कर्त्रभिप्राये क्रियाफले)"
  },
  {
    "id": "r_pada_03",
    "cat": "Pada",
    "color": "#e0a952",
    "short": "No [ṅ]/[ñ] marker? Default is Parasmaipada (P)",
    "title": "The Default Pada Rule",
    "rule": "Whenever a Dhātu has no special Ātmanepada or Ubhayapada marker (and is not in an Ātmanepada subgroup like Dyutādi or Ākusmīya), it defaults to Parasmaipada (-ति endings).",
    "example": "भू → भवति · गमॢ → गच्छति · पठ → पठति",
    "sutra": "Pāṇini 1.3.78 (शेषात्कर्तरि परस्मैपदम्)"
  },
  {
    "id": "r_pada_04",
    "cat": "Pada",
    "color": "#e0a952",
    "short": "Ātmanepada = fruit for self · Parasmaipada = fruit for others",
    "title": "Meaning Difference: Ātmanepada vs Parasmaipada",
    "rule": "For Ubhayapada roots, use Ātmanepada when the benefit of the action goes to the doer (e.g. cooking for oneself: पचते), and Parasmaipada when done for someone else (पचति).",
    "example": "यजते (sacrifices for self) vs यजति (priest sacrifices for a patron)",
    "sutra": "Pāṇini 1.3.72 (कर्त्रभिप्राये क्रियाफले)"
  },
  {
    "id": "r_pada_05",
    "cat": "Pada",
    "color": "#e0a952",
    "short": "भुज (7U): भुनक्ति (P) = protect · भुङ्क्ते (A) = eat/enjoy",
    "title": "Classic Pada Split: The Root भुज",
    "rule": "The root भुज switches Pada strictly by meaning: Parasmaipada means 'to protect/rule a kingdom', while Ātmanepada means 'to eat or enjoy'.",
    "example": "राजा महीं भुनक्ति (King protects earth) · फलानि भुङ्क्ते (eats fruits)",
    "sutra": "Pāṇini 1.3.66 (भुजोऽनवने)"
  },
  {
    "id": "r_pada_06",
    "cat": "Pada",
    "color": "#e0a952",
    "short": "Passive voice (कर्मणि) ALWAYS uses Ātmanepada (-यते)",
    "title": "Passive Voice Pada Rule",
    "rule": "Even if a root is strictly Parasmaipada in active voice, its passive (Karmaṇi) and impersonal (Bhāve) forms ALWAYS take -य + Ātmanepada endings.",
    "example": "पठति → पठ्यते (is read) · गच्छति → गम्यते · करोति → क्रियते",
    "sutra": "Pāṇini 1.3.13 (भावकर्मणोः)"
  },
  {
    "id": "r_it_01",
    "cat": "Seṭ / Aniṭ",
    "color": "#60a5fa",
    "short": "Seṭ = adds -इ- before suffixes (पठितुम्) · Default for most roots",
    "title": "What Makes a Root Seṭ (सेट्)?",
    "rule": "Seṭ (स + इट्) means the root inserts a linking vowel -इ- before consonant-initial ārdhadhātuka suffixes (like -तुम्, -त, -स्यति). Most Sanskrit roots are Seṭ by default.",
    "example": "पठ् → पठितुम्, पठिष्यति · भू → भवितुम्, भविष्यति · खाद् → खादितुम्",
    "sutra": "Pāṇini 7.2.35 (आर्धधातुकस्येड्वलादेः)"
  },
  {
    "id": "r_it_02",
    "cat": "Seṭ / Aniṭ",
    "color": "#60a5fa",
    "short": "Monosyllabic roots ending in आ, ए, ऐ, ओ are almost always Aniṭ!",
    "title": "Quick Shortcut to Spot Aniṭ Roots",
    "rule": "Single-syllable roots ending in long आ, ए, ऐ, or ओ (and most short ऋ roots) are Aniṭ—they attach suffixes directly with NO -इ-.",
    "example": "दा → दातुम् · ज्ञा → ज्ञातुम् · पा → पातुम् · कृ → कर्तुम् · स्मृ → स्मर्तुम्",
    "sutra": "Pāṇini 7.2.10 (एकाच उपदेशेऽनुदात्तात्)"
  },
  {
    "id": "r_it_03",
    "cat": "Seṭ / Aniṭ",
    "color": "#60a5fa",
    "short": "Root has [ū] (ऊ) it-marker → Veṭ (optional -इ-)!",
    "title": "Instant Clue for Veṭ (Optional -इ-) Roots",
    "rule": "Whenever you see a long ऊ ([ū]) it-marker at the end of a Dhātu, it is Veṭ—meaning both the -इ- form and the non-इ- form are grammatically valid.",
    "example": "क्षमूष् → क्षमितुम् / क्षन्तुम् · गाहू → गाहितुम् / गाढुम् · अञ्जू → अञ्जिता / अङ्क्ता",
    "sutra": "Pāṇini 7.2.44 (स्वरतिसूतिसूयतिधूञूदितो वा)"
  },
  {
    "id": "r_it_04",
    "cat": "Seṭ / Aniṭ",
    "color": "#60a5fa",
    "short": "Radhādi (4P: रध, नश, तृप, दृप, द्रुह, मुह, ष्णुह, ष्णिह) → Veṭ!",
    "title": "The 8 Radhādi Optional-इ Roots",
    "rule": "These 8 high-frequency Divādi (4P) roots are Veṭ before t-initial suffixes—remember the memory group 'Radhādi'!",
    "example": "नश → नशिता / नंष्टा · मुह → मोहिता / मोग्धा · द्रुह → द्रोहिता / द्रोग्धा",
    "sutra": "Pāṇini 7.2.45 (रधादिभ्यश्च)"
  },
  {
    "id": "r_it_05",
    "cat": "Seṭ / Aniṭ",
    "color": "#60a5fa",
    "short": "All Curādi (10P/10A) & Causative (णिच्) stems are ALWAYS Seṭ",
    "title": "Gaṇa 10 & Causatives Are Always Seṭ",
    "rule": "Because every Gaṇa 10 (Curādi) verb and every Causative ends in -अय (णिच्), they ALWAYS take -इ- before future/infinitive/participle endings.",
    "example": "चुर → चोरयितुम्, चोरयिष्यति · कथ → कथयितुम् · पूज → पूजयितुम्",
    "sutra": "Pāṇini 7.2.35 (णिजन्त stems are invariably Seṭ)"
  },
  {
    "id": "r_kar_01",
    "cat": "Karma",
    "color": "#42b983",
    "short": "Ask 'verb + what/whom?' Yes = Sakarmaka · No = Akarmaka",
    "title": "The 3-Second Sakarmaka vs Akarmaka Test",
    "rule": "A Dhātu is Sakarmaka (transitive) if the action passes to a direct object (Accusative). It is Akarmaka (intransitive) if the action stays completely within the subject.",
    "example": "पचति ओदनम् (cooks rice → Sakarmaka) · बालकः शेते (boy sleeps → Akarmaka)",
    "sutra": "Traditional Vyākaraṇa Definition (फलव्यापारयोरेकाधिकरणत्वेऽकर्मकत्वम्)"
  },
  {
    "id": "r_kar_02",
    "cat": "Karma",
    "color": "#42b983",
    "short": "Existence, sleep, fear, shame, growth & shining → Akarmaka!",
    "title": "Semantic Groups That Are Almost Always Akarmaka",
    "rule": "Roots meaning to exist, stand, wake, sleep, grow, decay, fear, be ashamed, live, die, play, or shine are naturally Akarmaka (intransitive).",
    "example": "भू (be), ष्ठा (stand), शीङ् (sleep), ञिभी (fear), वृधु (grow), शुभ (shine)",
    "sutra": "Kārikā: लज्जासत्तास्थितिजागरणवृद्धिक्षयभयजीवितमरणशयनक्रीडारुचिदीप्त्यर्थका अकर्मकाः"
  },
  {
    "id": "r_kar_03",
    "cat": "Karma",
    "color": "#42b983",
    "short": "An Upasarga (prefix) can flip an Akarmaka root into Sakarmaka!",
    "title": "Prefixes Change Transitivity",
    "rule": "Adding a prefix (उपसर्ग) often turns an intransitive root into a transitive one that takes an Accusative object.",
    "example": "स्था (stand, ak) → अधि + स्था (occupy/preside over, sak) · आस् (sit, ak) → उपास् (worship, sak)",
    "sutra": "Pāṇini 1.4.46 (अधिशीङ्स्थासां कर्म)"
  },
  {
    "id": "r_kar_04",
    "cat": "Karma",
    "color": "#42b983",
    "short": "Making ANY Akarmaka root Causative (णिच्) turns it Sakarmaka",
    "title": "Causatives Add an Object",
    "rule": "When you add the causative suffix -अय (णिच्) to an intransitive verb, the original subject becomes the direct object—making it Sakarmaka.",
    "example": "शिशुः शेते (child sleeps, ak) → माता शिशुं शाययति (mother puts child to sleep, sak)",
    "sutra": "Pāṇini 1.4.52 (गतिबुद्धिप्रत्यवसानार्थशब्दकर्माकर्मकाणामणि कर्ता स णौ)"
  },
  {
    "id": "r_anu_01",
    "cat": "It-Marker",
    "color": "#c084fc",
    "short": "Root ends in [i] (इदित्) → inserts a nasal (न्/म्) inside the root!",
    "title": "The [i] (इदित्) Nasal-Insertion Clue",
    "rule": "Whenever a Dhātu ends with a short [i] it-marker, Pāṇini inserts a nasal consonant (नुम्) right before the root's final consonant in EVERY form.",
    "example": "वदि → वन्दते · चिति → चिन्तयति · टुनदि → नन्दति · क्रदि → क्रन्दति",
    "sutra": "Pāṇini 7.1.58 (इदितो नुम् धातोः)"
  },
  {
    "id": "r_anu_02",
    "cat": "It-Marker",
    "color": "#c084fc",
    "short": "Root has [o] (ओदित्) → past participle -त becomes -न!",
    "title": "Why Some Past Participles End in -न (-na)",
    "rule": "Roots marked with [o] (ओदित्) change the past participle suffix क्त (-त) into -न (or -ण).",
    "example": "ओहाक् → हीनः · रुजो → रुग्णः · भञ्जो → भग्नः · टुमस्जो → मग्नः",
    "sutra": "Pāṇini 8.2.45 (ओदितश्च)"
  },
  {
    "id": "r_anu_03",
    "cat": "It-Marker",
    "color": "#c084fc",
    "short": "Initial ष (ṣ) or ण (ṇ) in Dhātupāṭha → normal स / न in words",
    "title": "Why Dhātupāṭha Writes षदॢ & णम Instead of सद & नम",
    "rule": "Pāṇini marks certain स/न roots with ष/ण so you know they flip back to retroflex ष/ण after prefixes like वि-, नि-, प्र-, परि-!",
    "example": "षदॢ → सीदति, but वि + षदॢ → विषीदति · णम → नमति, but प्र + णम → प्रणमति",
    "sutra": "Pāṇini 6.1.64–65 (धात्वादेः षः सः / णो नः)"
  },
  {
    "id": "r_anu_04",
    "cat": "It-Marker",
    "color": "#c084fc",
    "short": "[ṭu] → -अथु nouns (वेपथुः) · [ḍu] → -त्रिम adjectives (कृत्रिमम्)",
    "title": "Decoding Initial [ṭu] (टु) and [ḍu] (डु) Prefixes",
    "rule": "Initial [ṭu] tells you the root can form action nouns with -अथु; initial [ḍu] tells you it can form adjectives with -त्रिम.",
    "example": "टुवेपृ → वेपथुः (trembling) · डुकृञ् → कृत्रिमम् (artificial) · डुपचष् → पक्त्रिमम्",
    "sutra": "Pāṇini 3.3.88–89 (ड्वितः क्त्रिः / ट्वितोऽथुच्)"
  },
  {
    "id": "r_anu_05",
    "cat": "It-Marker",
    "color": "#c084fc",
    "short": "Initial [ñi] (ञि) → past participle क्त means PRESENT tense!",
    "title": "The [ñi] (ञीत्) Present-Tense Participle Clue",
    "rule": "Roots beginning with [ñi] use their क्त participle to express an ongoing present state rather than a completed past action.",
    "example": "ञिधृषा → धृष्टः (is bold) · ञिष्विदा → स्विन्नः (is sweating) · ञितृषा → तृषितः (is thirsty)",
    "sutra": "Pāṇini 3.2.187 (ञीतः क्तः)"
  },
  {
    "id": "r_gan_01",
    "cat": "Gaṇa",
    "color": "#f59e0b",
    "short": "Only 4 Lakāras (लट्, लोट्, लङ्, विधिलिङ्) use the 10 Gaṇa signs!",
    "title": "Sārvadhātuka vs Ārdhadhātuka Split",
    "rule": "Good news for beginners: the 10 Gaṇa signs (विकरण) ONLY appear in 4 tenses/moods (Laṭ, Loṭ, Laṅ, Vidhiliṅ). In Future (Lṛṭ), Perfect (Liṭ), and participles, all Gaṇas follow the same rules!",
    "example": "गच्छति (1P sign) vs गमिष्यति (Lṛṭ — no गच्छ!) · जानाति (9P) vs ज्ञास्यति (Lṛṭ)",
    "sutra": "Pāṇini 3.1.68 (कर्तरि शप् — applies only to sārvadhātuka)"
  },
  {
    "id": "r_gan_02",
    "cat": "Gaṇa",
    "color": "#f59e0b",
    "short": "Gaṇas 1, 4, 6, 10 end in -अ (Thematic) · 2, 3, 5, 7, 8, 9 are Athematic",
    "title": "The Two Super-Families of the 10 Gaṇas",
    "rule": "Gaṇas 1, 4, 6, and 10 all form stems ending in -अ and share ONE single set of endings! Only Gaṇas 2, 3, 5, 7, 8, 9 alternate between strong and weak stems.",
    "example": "Thematic (-अ): भवति (1), दीव्यति (4), तुदति (6), चोरयति (10)",
    "sutra": "Pāṇinian Gaṇa Architecture (अदन्त vs अनदन्त अङ्ग)"
  },
  {
    "id": "r_gan_03",
    "cat": "Gaṇa",
    "color": "#f59e0b",
    "short": "Curādi Kathādi (कथ, गण, रच): final अ is NOT an it-marker → no lengthening!",
    "title": "Why कथयति Has Short अ (Not *काथयति)",
    "rule": "In the Kathādi subgroup of Gaṇa 10, the final अ is part of the root itself (adanta). Therefore it blocks penultimate vṛddhi lengthening!",
    "example": "कथ → कथयति · गण → गणयति · रच → रचयति (vs चुर → चोरयति)",
    "sutra": "Gaṇa-sūtra: कथादयोऽदन्ताः (Curādi #1020–#1098)"
  },
  {
    "id": "r_gan_04",
    "cat": "Gaṇa",
    "color": "#f59e0b",
    "short": "Ghaṭādi (मित्) roots keep their vowel SHORT in Causatives (घटयति)",
    "title": "The Ghaṭādi (मित्) Short-Causative Rule",
    "rule": "Normally causatives lengthen a short अ (पठति → पाठयति). But Ghaṭādi roots (मित्) keep their vowel short before -अय!",
    "example": "घट → घटयति · व्यथ → व्यथयति · ज्ञप → ज्ञपयति · यम → यमयति",
    "sutra": "Pāṇini 6.4.92 (मितां ह्रस्वः)"
  },
  {
    "id": "r_avy_01",
    "cat": "Avyaya",
    "color": "#f472b6",
    "short": "Put स्म after a Present-tense verb (लट्) → turns it into PAST tense!",
    "title": "The स्म Past-Tense Shortcut",
    "rule": "Adding the avyaya स्म immediately after any present-tense (Laṭ) verb converts it into past habitual/narrative tense—widely used in epics and Purāṇas.",
    "example": "रामो वने वसति स्म (Śrī Rāma dwelt in the forest) · स पठति स्म (he used to study)",
    "sutra": "Pāṇini 3.2.118 (लट् स्मे)"
  },
  {
    "id": "r_avy_02",
    "cat": "Avyaya",
    "color": "#f472b6",
    "short": "नमः, स्वस्ति, स्वाहा, स्वधा, अलम् (match for) ALWAYS take 4th Case (Dative)!",
    "title": "Dative-Governing (चतुर्थी) Avyayas",
    "rule": "Whenever you use नमः (salutations), स्वस्ति (auspiciousness), स्वाहा/स्वधा (oblations), or अलम् (sufficient for), put the recipient in the 4th case (Chaturthī).",
    "example": "नमो भगवते वासुदेवाय · प्रजाभ्यः स्वस्ति · दैत्येभ्यो हरिरलम्",
    "sutra": "Pāṇini 2.3.16 (नमःस्वस्तिस्वाहास्वधालंवषड्योगाच्च)"
  },
  {
    "id": "r_avy_03",
    "cat": "Avyaya",
    "color": "#f472b6",
    "short": "सह, साकम्, सार्धम्, समम् ('with') & अलम् ('enough!') take 3rd Case",
    "title": "Instrumental-Governing (तृतीया) Avyayas",
    "rule": "Words meaning 'together with' (सह/साकम्/सार्धम्/समम्) and अलम् in the sense of 'stop / enough of' govern the 3rd case (Tṛtīyā).",
    "example": "सीतया सह रामो वनं गतः · अलं विवादेन (Enough of arguing!)",
    "sutra": "Pāṇini 2.3.19 (सहयुक्तेऽप्रधाने)"
  },
  {
    "id": "r_avy_04",
    "cat": "Avyaya",
    "color": "#f472b6",
    "short": "मा ('don't!') uses Loṭ or unaugmented Aorist (मा शुचः), NEVER Laṭ",
    "title": "How to Use मा vs न for Negation",
    "rule": "Use न for factual negation ('does not'). Use मा for prohibitions ('do not!'), which pairs with an unaugmented Luṅ aorist (dropping the initial अ-).",
    "example": "मा शुचः (Do not grieve! · Gītā 18.66) · मा फलेषु कदाचन (Never to fruits)",
    "sutra": "Pāṇini 3.3.175 & 6.4.74 (माङि लुङ् / न माङ्योगे)"
  },
  {
    "id": "r_krt_01",
    "cat": "Kṛdanta",
    "color": "#38bdf8",
    "short": "No prefix → क्त्वा (गत्वा) · With prefix → ल्यप् (आगत्य) — both mean 'having done'",
    "title": "क्त्वा vs ल्यप् Made Simple",
    "rule": "To say 'having done X', attach क्त्वा to a bare root. The moment you add ANY prefix (upasarga), Pāṇini replaces क्त्वा with ल्यप् (-य).",
    "example": "गत्वा (having gone) vs आगत्य (having come) · त्यक्त्वा vs परित्यज्य",
    "sutra": "Pāṇini 7.1.37 (समासेऽनञ्पूर्वे क्त्वो ल्यप्)"
  },
  {
    "id": "r_krt_02",
    "cat": "Kṛdanta",
    "color": "#38bdf8",
    "short": "Parasmaipada '-ing' → शतृ (गच्छन्) · Ātmanepada '-ing' → शानच् (वर्धमानः)",
    "title": "Present Participle: शतृ vs शानच्",
    "rule": "Both suffixes mean 'doing X (while)'. Simply match the root's Pada: P roots take शतृ (-अन् / -अत्), and A roots take शानच् (-मान / -आन).",
    "example": "पश्यन् (seeing, P) · शृण्वन् (hearing, P) · सेवमानः (serving, A) · शयानः (reclining, A)",
    "sutra": "Pāṇini 3.2.124 (लटः शतृशानचावप्रथमासमानाधिकरणे)"
  },
  {
    "id": "r_snd_01",
    "cat": "Sandhi",
    "color": "#fb7185",
    "short": "ऋ, र, or ष earlier in the same word flips a later न into ण (रामेण, प्रणामः)!",
    "title": "The Ṇatva (न → ण) Golden Rule",
    "rule": "If a word contains ऋ, र, or ष, any following न in the same word turns into retroflex ण—as long as no palatal, retroflex, or dental consonant blocks it in between.",
    "example": "राम + एन → रामेण (has र) · फल + एन → फलेन (no र) · प्र + नाम → प्रणामः",
    "sutra": "Pāṇini 8.4.1–2 (रषाभ्यां नो णः समानपदे)"
  },
  {
    "id": "r_snd_02",
    "cat": "Sandhi",
    "color": "#fb7185",
    "short": "अ/आ + इ/ई → ए · अ/आ + उ/ऊ → ओ · अ/आ + ऋ → अर् (Guṇa Sandhi)",
    "title": "Guṇa vs Vṛddhi Vowel Sandhi in One Glance",
    "rule": "When अ/आ meets a simple vowel (इ, उ, ऋ), they merge into Guṇa (ए, ओ, अर्). When अ/आ meets a diphthong (ए, ऐ, ओ, औ), they merge into Vṛddhi (ऐ, औ).",
    "example": "महा + ईशः → महेशः · सूर्य + उदयः → सूर्योदयः · सदा + एव → सदैव",
    "sutra": "Pāṇini 6.1.87–88 (आद्गुणः / वृद्धिरेचि)"
  }
]""")
TICKER_CSS = r"""/* ==================== Hovering Vyākaraṇa Sticky-Note Ticker ==================== */
body.tk-active {
  padding-bottom: 62px;
}

.tk-dock {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 900;
  height: 48px;
  background: rgba(18, 20, 28, 0.95);
  backdrop-filter: blur(10px);
  border-top: 1px solid rgba(224, 169, 82, 0.42);
  display: flex;
  align-items: center;
  box-shadow: 0 -8px 28px rgba(0, 0, 0, 0.45);
}
html[data-theme="light"] .tk-dock {
  background: rgba(255, 252, 245, 0.96);
  border-top-color: rgba(49, 59, 114, 0.3);
  box-shadow: 0 -6px 22px rgba(28, 31, 43, 0.12);
}
.tk-dock.hidden { display: none !important; }

.tk-badge-left {
  flex-shrink: 0;
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  padding: 0 0.85rem;
  height: 100%;
  background: var(--accent, #e0a952);
  color: #121316;
  font-size: 0.76rem;
  font-weight: 800;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  cursor: pointer;
  border: none;
}
html[data-theme="light"] .tk-badge-left { color: #ffffff; }

.tk-viewport {
  flex: 1;
  overflow: hidden;
  height: 100%;
  display: flex;
  align-items: center;
  position: relative;
  mask-image: linear-gradient(to right, transparent, #000 18px, #000 calc(100% - 18px), transparent);
  -webkit-mask-image: linear-gradient(to right, transparent, #000 18px, #000 calc(100% - 18px), transparent);
}

.tk-track {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  width: max-content;
  padding-left: 0.5rem;
  animation: tkMarquee var(--tk-dur, 170s) linear infinite;
}
.tk-viewport:hover .tk-track,
.tk-dock.paused .tk-track {
  animation-play-state: paused;
}

@keyframes tkMarquee {
  0% { transform: translateX(0); }
  100% { transform: translateX(-50%); }
}

.tk-chip {
  flex-shrink: 0;
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  background: var(--surface-2, #1c1f29);
  color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38);
  border-left: 3px solid var(--chip-col, #e0a952);
  border-radius: 8px;
  padding: 0.28rem 0.72rem;
  font-size: 0.81rem;
  cursor: pointer;
  white-space: nowrap;
  transition: transform 0.12s ease, border-color 0.15s ease;
}
.tk-chip:hover {
  transform: translateY(-1px);
  border-color: var(--chip-col, #e0a952);
}
.tk-chip-cat {
  font-size: 0.68rem;
  font-weight: 800;
  text-transform: uppercase;
  color: var(--chip-col, #e0a952);
  letter-spacing: 0.03em;
}
html[data-theme="light"] .tk-chip-cat { filter: brightness(0.72); }

.tk-controls {
  flex-shrink: 0;
  display: flex;
  align-items: center;
  gap: 0.28rem;
  padding: 0 0.55rem;
  border-left: 1px solid var(--border, #2c2f38);
  height: 100%;
}
.tk-ctrl-btn {
  background: var(--surface-2, #1c1e24);
  color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 7px;
  padding: 0.22rem 0.48rem;
  font-size: 0.74rem;
  font-weight: 700;
  cursor: pointer;
}
.tk-ctrl-btn:hover { border-color: var(--accent, #e0a952); }

/* Minimized Floating Pill */
.tk-restore-pill {
  position: fixed;
  left: 0.85rem;
  bottom: 0.85rem;
  z-index: 900;
  background: var(--surface, #16181d);
  color: var(--accent, #e0a952);
  border: 1.5px solid var(--accent, #e0a952);
  border-radius: 999px;
  padding: 0.36rem 0.8rem;
  font-size: 0.78rem;
  font-weight: 700;
  cursor: pointer;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
}
.tk-restore-pill.hidden { display: none !important; }

/* Sticky-Note Wall Grid inside Modal */
.tk-wall-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(235px, 1fr));
  gap: 0.7rem;
}
.tk-sticky-card {
  background: var(--surface-2, #1c1e24);
  border: 1px solid var(--border, #2c2f38);
  border-top: 3px solid var(--chip-col, #e0a952);
  border-radius: 11px;
  padding: 0.85rem 0.95rem;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
  transition: transform 0.12s ease, border-color 0.15s ease;
}
.tk-sticky-card:hover {
  transform: translateY(-2px);
  border-color: var(--chip-col, #e0a952);
}

@media print {
  .tk-dock, .tk-restore-pill { display: none !important; }
  body.tk-active { padding-bottom: 0 !important; }
}"""
TICKER_JS = r"""/* =========================================================================
 * Śāstrasvam — Hovering Vyākaraṇa Sticky-Note Ticker (v1.0)
 * =========================================================================
 * Ambient, news-style auto-scrolling sticky-note bar at the bottom of the
 * screen with 32 beginner-friendly Pāṇinian distinction rules.
 * - Auto-pauses on hover · Click any note for full Rule Card + Examples
 * - Speed toggle (0.6× / 1× / 1.5×) · Pause/Play · Full Sticky-Note Wall
 * - Minimize to a compact bottom-left pill (persisted in localStorage)
 * ========================================================================= */
(function () {
  const PREF_KEY = "sastrasvam_ticker_pref_v1";
  const SPEEDS = [
    { label: "0.6×", dur: "260s" },
    { label: "1×", dur: "165s" },
    { label: "1.5×", dur: "105s" }
  ];

  function loadPref() {
    try {
      const p = JSON.parse(localStorage.getItem(PREF_KEY) || "null");
      if (p) return { minimized: false, paused: false, speedIdx: 1, ...p };
    } catch (_) {}
    return { minimized: false, paused: false, speedIdx: 1 };
  }

  let pref = loadPref();
  let rules = [];

  function savePref() {
    localStorage.setItem(PREF_KEY, JSON.stringify(pref));
  }

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function openRuleDetail(idx) {
    if (!rules.length) return;
    const i = ((idx % rules.length) + rules.length) % rules.length;
    const r = rules[i];
    const bd = document.getElementById("vs-backdrop");
    const titleEl = document.getElementById("vs-modal-title");
    const bodyEl = document.getElementById("vs-modal-body");
    if (!bd || !titleEl || !bodyEl) return;

    titleEl.innerHTML = `📌 Vyākaraṇa Sticky Note (${i + 1} / ${rules.length})`;
    bodyEl.innerHTML = `
      <div style="border-left:4px solid ${esc(r.color)};padding:1rem 1.15rem;background:var(--surface-2);border-radius:12px;margin-bottom:1rem">
        <div style="font-size:0.75rem;font-weight:800;text-transform:uppercase;color:${esc(r.color)};letter-spacing:0.04em;margin-bottom:0.35rem">${esc(r.cat)} Rule</div>
        <h3 style="margin:0 0 0.6rem;font-size:1.18rem;color:var(--text)">${esc(r.title)}</h3>
        <p style="margin:0 0 0.85rem;font-size:0.94rem;line-height:1.65;color:var(--text)">${esc(r.rule)}</p>
        <div style="padding:0.7rem 0.85rem;background:var(--surface);border:1px solid var(--border);border-radius:9px;margin-bottom:0.65rem">
          <div style="font-size:0.72rem;font-weight:700;color:var(--muted);text-transform:uppercase;margin-bottom:0.25rem">Examples</div>
          <div class="sa" style="font-size:1.05rem;color:var(--accent);font-weight:600;line-height:1.6">${esc(r.example)}</div>
        </div>
        <div style="font-size:0.8rem;color:var(--muted)"><strong>Authority:</strong> <span class="sa">${esc(r.sutra)}</span></div>
      </div>
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem">
        <button type="button" class="vs-btn" id="tk-det-wall">📌 View All 32 Sticky Notes</button>
        <div style="display:flex;gap:0.45rem">
          <button type="button" class="vs-btn" id="tk-det-prev">← Prev Rule</button>
          <button type="button" class="ap-cta-btn" id="tk-det-next">Next Rule →</button>
        </div>
      </div>`;
    bd.classList.remove("hidden");

    document.getElementById("tk-det-wall").onclick = () => openStickyWall("All");
    document.getElementById("tk-det-prev").onclick = () => openRuleDetail(i - 1);
    document.getElementById("tk-det-next").onclick = () => openRuleDetail(i + 1);
  }

  function openStickyWall(selectedCat = "All") {
    const bd = document.getElementById("vs-backdrop");
    const titleEl = document.getElementById("vs-modal-title");
    const bodyEl = document.getElementById("vs-modal-body");
    if (!bd || !titleEl || !bodyEl) return;

    const cats = ["All", ...Array.from(new Set(rules.map((r) => r.cat)))];
    const shown = selectedCat === "All" ? rules : rules.filter((r) => r.cat === selectedCat);

    titleEl.innerHTML = `📌 Vyākaraṇa Sticky-Note Wall (${shown.length} Rules)`;
    bodyEl.innerHTML = `
      <p style="margin:0 0 0.75rem;font-size:0.84rem;color:var(--muted)">Beginner-friendly Pāṇinian distinction rules — click any sticky note for full explanation &amp; sūtra reference.</p>
      <div class="ap-tabs">
        ${cats.map((c) => `<button type="button" class="ap-tab-btn ${c === selectedCat ? "active" : ""}" data-tkc="${esc(c)}">${esc(c)}</button>`).join("")}
      </div>
      <div class="tk-wall-grid">
        ${shown.map((r) => {
          const origIdx = rules.indexOf(r);
          return `<div class="tk-sticky-card" style="--chip-col:${esc(r.color)}" data-tki="${origIdx}">
            <div class="tk-chip-cat" style="--chip-col:${esc(r.color)}">${esc(r.cat)}</div>
            <div style="font-size:0.88rem;font-weight:700;color:var(--text);line-height:1.4">${esc(r.short)}</div>
            <div class="sa" style="font-size:0.78rem;color:var(--muted);margin-top:auto">${esc(r.example.split("·")[0].trim())}</div>
          </div>`;
        }).join("")}
      </div>`;
    bd.classList.remove("hidden");

    bodyEl.querySelectorAll("[data-tkc]").forEach((b) => { b.onclick = () => openStickyWall(b.dataset.tkc); });
    bodyEl.querySelectorAll("[data-tki]").forEach((el) => { el.onclick = () => openRuleDetail(Number(el.dataset.tki)); });
  }

  function renderDock() {
    if (document.getElementById("tk-dock") || !rules.length) return;

    const chipsHtml = rules
      .map(
        (r, i) =>
          `<button type="button" class="tk-chip" style="--chip-col:${esc(r.color)}" data-tki="${i}" title="Click to read full rule & examples">
            <span class="tk-chip-cat">${esc(r.cat)}</span>
            <span class="sa">${esc(r.short)}</span>
          </button>`
      )
      .join("");

    const dock = document.createElement("div");
    dock.id = "tk-dock";
    dock.className = "tk-dock" + (pref.paused ? " paused" : "") + (pref.minimized ? " hidden" : "");
    dock.style.setProperty("--tk-dur", SPEEDS[pref.speedIdx].dur);
    dock.innerHTML = `
      <button type="button" class="tk-badge-left" id="tk-open-wall" title="Open Sticky-Note Wall">📌 Rules</button>
      <div class="tk-viewport" aria-label="Auto-scrolling Sanskrit Vyākaraṇa rules">
        <div class="tk-track">${chipsHtml}${chipsHtml}</div>
      </div>
      <div class="tk-controls">
        <button type="button" class="tk-ctrl-btn" id="tk-btn-pause" title="Pause / Resume scroll">${pref.paused ? "▶" : "⏸"}</button>
        <button type="button" class="tk-ctrl-btn" id="tk-btn-speed" title="Change scroll speed">${SPEEDS[pref.speedIdx].label}</button>
        <button type="button" class="tk-ctrl-btn" id="tk-btn-min" title="Minimize ticker">▾</button>
      </div>`;
    document.body.appendChild(dock);

    const restore = document.createElement("button");
    restore.type = "button";
    restore.id = "tk-restore-pill";
    restore.className = "tk-restore-pill" + (pref.minimized ? "" : " hidden");
    restore.textContent = "📌 Vyākaraṇa Rules";
    document.body.appendChild(restore);

    document.body.classList.toggle("tk-active", !pref.minimized);

    dock.querySelectorAll("[data-tki]").forEach((btn) => {
      btn.onclick = () => openRuleDetail(Number(btn.dataset.tki));
    });
    document.getElementById("tk-open-wall").onclick = () => openStickyWall("All");

    document.getElementById("tk-btn-pause").onclick = (e) => {
      pref.paused = !pref.paused;
      savePref();
      dock.classList.toggle("paused", pref.paused);
      e.currentTarget.textContent = pref.paused ? "▶" : "⏸";
    };

    document.getElementById("tk-btn-speed").onclick = (e) => {
      pref.speedIdx = (pref.speedIdx + 1) % SPEEDS.length;
      savePref();
      dock.style.setProperty("--tk-dur", SPEEDS[pref.speedIdx].dur);
      e.currentTarget.textContent = SPEEDS[pref.speedIdx].label;
    };

    document.getElementById("tk-btn-min").onclick = () => {
      pref.minimized = true;
      savePref();
      dock.classList.add("hidden");
      restore.classList.remove("hidden");
      document.body.classList.remove("tk-active");
    };

    restore.onclick = () => {
      pref.minimized = false;
      savePref();
      dock.classList.remove("hidden");
      restore.classList.add("hidden");
      document.body.classList.add("tk-active");
    };
  }

  async function init() {
    try {
      const res = await fetch("/data/vyakarana_rules.json");
      if (!res.ok) return;
      rules = await res.json();
      renderDock();
    } catch (_) {}
  }

  window.SastrasvamTicker = { openStickyWall, openRuleDetail };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();"""


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "styles.css").exists():
            return c
    raise SystemExit("ERROR: Place this file inside C:\\sastrasvam and run: py .\\add_vyakarana_ticker.py")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")

    data_dir = root / "data"
    data_dir.mkdir(exist_ok=True)
    (data_dir / "vyakarana_rules.json").write_text(
        json.dumps(RULES_DATA, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"data/vyakarana_rules.json: wrote {len(RULES_DATA)} beginner-friendly Vyākaraṇa rules")

    (root / "sastrasvam_ticker.js").write_text(TICKER_JS.strip() + "\n", encoding="utf-8")
    print("sastrasvam_ticker.js: created")

    # Patch index.html
    html_p = root / "index.html"
    html = html_p.read_text(encoding="utf-8-sig")
    if "/sastrasvam_ticker.js" not in html:
        if '<script src="/sastrasvam_public.js"></script>' in html:
            html = html.replace(
                '<script src="/sastrasvam_public.js"></script>',
                '<script src="/sastrasvam_public.js"></script>\n  <script src="/sastrasvam_ticker.js"></script>',
                1,
            )
        else:
            html = html.replace("</body>", '  <script src="/sastrasvam_ticker.js"></script>\n</body>', 1)
        html_p.write_text(html, encoding="utf-8")
        print("index.html: added /sastrasvam_ticker.js")
    else:
        print("index.html: already loads /sastrasvam_ticker.js")

    # Patch styles.css
    css_p = root / "styles.css"
    css = css_p.read_text(encoding="utf-8-sig")
    marker = "/* ==================== Hovering Vyākaraṇa Sticky-Note Ticker ==================== */"
    if marker in css:
        css = css[:css.index(marker)].rstrip() + "\n\n" + TICKER_CSS.strip() + "\n"
    else:
        css = css.rstrip() + "\n\n" + TICKER_CSS.strip() + "\n"
    css_p.write_text(css, encoding="utf-8")
    print("styles.css: added Vyākaraṇa ticker & sticky-note wall styles")

    # Bump sw.js to v8 and precache new assets
    sw_p = root / "sw.js"
    if sw_p.exists():
        sw = sw_p.read_text(encoding="utf-8-sig")
        sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v8";', sw)
        if '"/sastrasvam_ticker.js"' not in sw:
            if '"/sastrasvam_public.js",' in sw:
                sw = sw.replace('"/sastrasvam_public.js",', '"/sastrasvam_public.js",\n  "/sastrasvam_ticker.js",', 1)
            else:
                sw = sw.replace('"/vakyatra_suite.js",', '"/vakyatra_suite.js",\n  "/sastrasvam_ticker.js",', 1)
        if '"/data/vyakarana_rules.json"' not in sw:
            sw = sw.replace('"/data/avyayas.json"', '"/data/avyayas.json",\n  "/data/vyakarana_rules.json"', 1)
        sw_p.write_text(sw, encoding="utf-8")
        print("sw.js: bumped cache to sastrasvam-v8 & precached ticker assets")

    print("\n=== Vyākaraṇa Sticky-Note Ticker Installed ===")
    print("Run next to deploy live:")
    print("  git add .")
    print('  git commit -m "Add hovering auto-scrolling Vyakarana sticky-note rules ticker (32 beginner-friendly rules)"')
    print("  git push")


if __name__ == "__main__":
    main()
