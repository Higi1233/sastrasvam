#!/usr/bin/env python3
r"""
Śāstrasvam — Full VakYatra Feature Parity Installer
===================================================
Brings all VakYatra platform features (excluding chatbot & account login)
to Śāstrasvam in one idempotent run:
  1. Custom Śāstrasvam Brand SVG Logo, Favicon & PWA Manifest
  2. Warm Ivory & Indigo Light Mode + Midnight Gold Dark Mode (Persistent Toggle)
  3. Editorial Devanāgarī & IAST Typography (Google Fonts)
  4. 3-Way Script Display Mode (Both / Devanāgarī / IAST) with Live Dev->IAST
  5. Context-Aware Sanskrit Audio Pronunciation (Web Speech + Speed Control)
  6. Timed 15-Question Placement Exam (Praveśa -> Śāstrī)
  7. Curated Śāstra Reading Comprehension (5 Classical Passages + Word Decoder)
  8. Gold-Border 60-Minute Grand Mastery Exam (50 Questions · 5 Domains)
  9. Mastery Inspector (10 Gaṇas + 6 Avyaya Categories + Card Status Table)
 10. Interactive Māheśvara Sūtras, Varṇamālā (Audio), 10-Gaṇa & It-Marker Guide
 11. Offline PWA Service Worker (sw.js) + Settings & Keyboard Shortcuts Drawer

Usage (inside C:\sastrasvam):
  py .\upgrade_vakyatra_parity.py
"""

from __future__ import annotations

import re
from pathlib import Path

FAVICON_SVG = r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f3c976"/>
      <stop offset="100%" stop-color="#c9892b"/>
    </linearGradient>
  </defs>
  <rect width="64" height="64" rx="14" fill="#181b26"/>
  <rect x="3" y="3" width="58" height="58" rx="11" fill="none" stroke="url(#g)" stroke-width="2.2"/>
  <path d="M32 13 C25 22, 23 30, 32 39 C41 30, 39 22, 32 13 Z" fill="url(#g)" opacity="0.95"/>
  <path d="M32 39 C22 36, 15 28, 13 21 C18 22, 26 26, 32 39 Z" fill="url(#g)" opacity="0.72"/>
  <path d="M32 39 C42 36, 49 28, 51 21 C46 22, 38 26, 32 39 Z" fill="url(#g)" opacity="0.72"/>
  <rect x="14" y="43" width="36" height="4.2" rx="2.1" fill="url(#g)"/>
  <rect x="20" y="50" width="24" height="3" rx="1.5" fill="url(#g)" opacity="0.7"/>
</svg>
"""

MANIFEST_JSON = r"""{
  "name": "Śāstrasvam — Pāṇinian Sanskrit Mastery",
  "short_name": "Śāstrasvam",
  "description": "Zero-cost Pāṇinian Sanskrit Dhātupāṭha, Avyaya, Śāstra Reading Comprehension & SM-2 Anti-Procrastination platform.",
  "start_url": "/dhatu",
  "display": "standalone",
  "background_color": "#12141a",
  "theme_color": "#e0a952",
  "icons": [
    {
      "src": "/favicon.svg",
      "sizes": "any",
      "type": "image/svg+xml",
      "purpose": "any maskable"
    }
  ]
}"""

SW_JS = r"""/* Śāstrasvam Offline Service Worker (Network-first for code, SWR for datasets) */
const CACHE_NAME = "sastrasvam-v1";
const CORE_ASSETS = [
  "/",
  "/dhatu",
  "/avyaya",
  "/index.html",
  "/styles.css",
  "/app.js",
  "/avyaya.js",
  "/anti_procrastination.js",
  "/vakyatra_suite.js",
  "/favicon.svg",
  "/manifest.json",
  "/data/dhatus.json",
  "/data/avyayas.json"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(CORE_ASSETS).catch(() => {}))
  );
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  // Stale-while-revalidate for JSON data files
  if (url.pathname.startsWith("/data/")) {
    event.respondWith(
      caches.open(CACHE_NAME).then((cache) =>
        cache.match(req).then((cached) => {
          const fetchPromise = fetch(req)
            .then((netRes) => {
              if (netRes && netRes.ok) cache.put(req, netRes.clone());
              return netRes;
            })
            .catch(() => cached);
          return cached || fetchPromise;
        })
      )
    );
    return;
  }

  // Network-first for HTML/CSS/JS so Git pushes appear immediately
  event.respondWith(
    fetch(req)
      .then((netRes) => {
        if (netRes && netRes.ok) {
          const copy = netRes.clone();
          caches.open(CACHE_NAME).then((c) => c.put(req, copy));
        }
        return netRes;
      })
      .catch(() => caches.match(req).then((r) => r || caches.match("/index.html")))
  );
});
"""

VS_CSS = r"""/* ==================== VakYatra Feature Parity Suite ==================== */

/* Warm Ivory & Indigo Light Theme (Persistent Toggle) */
html[data-theme="light"] {
  --bg: #f8f5ee;
  --surface: #ffffff;
  --surface-2: #f1ece0;
  --border: #dcd3c1;
  --text: #1c1f2b;
  --muted: #5a6072;
  --accent: #313b72;
  --accent-soft: rgba(49, 59, 114, 0.1);
}
html[data-theme="light"] body {
  background: var(--bg) !important;
  color: var(--text) !important;
}
html[data-theme="light"] header,
html[data-theme="light"] .topbar {
  background: rgba(255, 255, 255, 0.92) !important;
  border-color: var(--border) !important;
}
html[data-theme="light"] .ap-lock-overlay {
  background: rgba(248, 245, 238, 0.92);
}
html[data-theme="light"] .ap-lock-box,
html[data-theme="light"] .ap-modal,
html[data-theme="light"] .vs-modal {
  background: #ffffff;
  box-shadow: 0 20px 50px rgba(28, 31, 43, 0.16);
}
html[data-theme="light"] .ap-gate-banner {
  background: rgba(220, 38, 38, 0.08);
  border-color: rgba(220, 38, 38, 0.35);
}
html[data-theme="light"] .ap-gate-banner-text { color: #7f1d1d; }
html[data-theme="light"] .ap-gate-banner-text strong { color: #450a0a; }
html[data-theme="light"] .ap-grade-btn.g-again { color: #b91c1c; }
html[data-theme="light"] .ap-grade-btn.g-hard { color: #b45309; }
html[data-theme="light"] .ap-grade-btn.g-good { color: #047857; }
html[data-theme="light"] .ap-grade-btn.g-easy { color: #1d4ed8; }
html[data-theme="light"] .ap-pill.alert-danger { color: #b91c1c; background: rgba(239, 68, 68, 0.1); }
html[data-theme="light"] .ap-pill.alert-warn { color: #92400e; background: rgba(245, 158, 11, 0.12); }
html[data-theme="light"] .ap-pill.alert-ok { color: #065f46; background: rgba(16, 185, 129, 0.12); }
html[data-theme="light"] .ap-pill.alert-info { color: #1e40af; background: rgba(59, 130, 246, 0.12); }
html[data-theme="light"] .avy-mode-btn.active,
html[data-theme="light"] .mode-btn.active,
html[data-theme="light"] .ap-cta-btn {
  color: #ffffff !important;
}

/* Editorial Typography */
.sa, .devanagari {
  font-family: "Noto Serif Devanagari", "Siddhanta", "Kohinoor Devanagari", serif;
}
html[data-font-scale="sm"] main { font-size: 0.92rem; }
html[data-font-scale="lg"] main { font-size: 1.09rem; }

/* Custom Brand SVG Emblem */
.vs-brand-logo {
  width: 30px;
  height: 30px;
  vertical-align: middle;
  margin-right: 0.45rem;
  flex-shrink: 0;
  display: inline-block;
}
.vs-brand-wrap {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
}

/* VakYatra Utility Bar */
.vs-utility-bar {
  max-width: 920px;
  margin: 0.65rem auto 0.2rem;
  padding: 0.55rem 0.9rem;
  background: var(--surface, #16181d);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.vs-util-group {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.42rem;
}

.vs-btn {
  background: var(--surface-2, #1c1e24);
  color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 8px;
  padding: 0.34rem 0.7rem;
  font-size: 0.79rem;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  transition: border-color 0.15s ease, background 0.15s ease, transform 0.1s ease;
}
.vs-btn:hover { border-color: var(--accent, #e0a952); }

.vs-btn-gold {
  border: 1.5px solid #e0a952 !important;
  color: #e0a952 !important;
  background: rgba(224, 169, 82, 0.12) !important;
  box-shadow: 0 0 0 1px rgba(224, 169, 82, 0.18);
}
html[data-theme="light"] .vs-btn-gold {
  border-color: #b7791f !important;
  color: #975a16 !important;
  background: rgba(214, 158, 46, 0.12) !important;
}
.vs-btn-gold:hover {
  background: rgba(224, 169, 82, 0.24) !important;
  transform: translateY(-1px);
}

/* 3-Way Script Mode Segmented Control */
.vs-seg {
  display: inline-flex;
  background: var(--surface-2, #1c1e24);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 8px;
  padding: 2px;
}
.vs-seg-btn {
  background: transparent;
  border: none;
  color: var(--muted, #9aa0ad);
  font-size: 0.75rem;
  font-weight: 600;
  padding: 0.24rem 0.55rem;
  border-radius: 6px;
  cursor: pointer;
}
.vs-seg-btn.active {
  background: var(--accent, #e0a952);
  color: #121316;
}
html[data-theme="light"] .vs-seg-btn.active { color: #ffffff; }

/* Inline Audio Speak Button & IAST Subtitle */
.vs-speak-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.3rem;
  background: var(--accent-soft, rgba(224, 169, 82, 0.14));
  color: var(--accent, #e0a952);
  border: 1px solid rgba(224, 169, 82, 0.38);
  border-radius: 999px;
  padding: 0.25rem 0.68rem;
  font-size: 0.78rem;
  font-weight: 600;
  cursor: pointer;
  margin-top: 0.55rem;
}
.vs-speak-btn:hover { filter: brightness(1.12); }

.vs-iast-sub {
  font-size: 1.05rem;
  color: var(--muted, #9aa0ad);
  margin-top: 0.3rem;
  font-style: italic;
}

/* Script Display Mode Visibility Helpers */
html[data-script-mode="script"] .avy-front-iast,
html[data-script-mode="script"] .avy-back-iast,
html[data-script-mode="script"] .avy-core-sa-iast,
html[data-script-mode="script"] .vs-iast-sub {
  display: none !important;
}
html[data-script-mode="iast"] .vs-hide-in-iast {
  display: none !important;
}
html[data-script-mode="iast"] .vs-iast-sub,
html[data-script-mode="iast"] .avy-front-iast {
  font-size: 2.2rem !important;
  font-weight: 700 !important;
  font-style: normal !important;
  color: var(--accent, #e0a952) !important;
}

/* Suite Modal (Placement / RC / Grand Mastery / Inspector / Guide / Settings) */
.vs-backdrop {
  position: fixed;
  inset: 0;
  z-index: 1050;
  background: rgba(8, 9, 12, 0.84);
  backdrop-filter: blur(5px);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1rem;
}
.vs-backdrop.hidden { display: none !important; }

.vs-modal {
  background: var(--surface, #16181d);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 18px;
  width: 100%;
  max-width: 840px;
  max-height: 90vh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  box-shadow: 0 24px 64px rgba(0, 0, 0, 0.65);
}
.vs-modal-head {
  padding: 1rem 1.35rem;
  border-bottom: 1px solid var(--border, #2c2f38);
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.75rem;
}
.vs-modal-title { font-size: 1.08rem; font-weight: 700; color: var(--accent, #e0a952); }
.vs-modal-body {
  padding: 1.25rem 1.35rem;
  overflow-y: auto;
  flex: 1;
}

/* Reading Comprehension Interactive Word Tokens */
.vs-rc-verse {
  background: var(--surface-2, #1c1e24);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 14px;
  padding: 1.25rem;
  line-height: 2;
  margin-bottom: 0.9rem;
}
.vs-rc-words {
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
  margin-top: 0.7rem;
}
.vs-word-chip {
  background: var(--surface, #16181d);
  border: 1px solid var(--border, #2c2f38);
  color: var(--text, #e8e6e1);
  border-radius: 8px;
  padding: 0.3rem 0.65rem;
  font-size: 1rem;
  cursor: pointer;
  transition: border-color 0.15s ease, background 0.15s ease;
}
.vs-word-chip:hover,
.vs-word-chip.active {
  border-color: var(--accent, #e0a952);
  background: var(--accent-soft, rgba(224, 169, 82, 0.14));
}
.vs-decoder-card {
  background: var(--surface-2, #1c1e24);
  border-left: 3px solid var(--accent, #e0a952);
  border-radius: 10px;
  padding: 0.85rem 1rem;
  margin-bottom: 1rem;
  font-size: 0.88rem;
  line-height: 1.55;
}

/* Varṇamālā & Māheśvara Sūtra Grid */
.vs-sutra-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(175px, 1fr));
  gap: 0.55rem;
  margin-bottom: 1.15rem;
}
.vs-sutra-card {
  background: var(--surface-2, #1c1e24);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 10px;
  padding: 0.6rem 0.75rem;
  cursor: pointer;
}
.vs-sutra-card:hover { border-color: var(--accent, #e0a952); }
.vs-sutra-num { font-size: 0.72rem; color: var(--muted, #9aa0ad); }
.vs-sutra-txt { font-size: 1.15rem; font-weight: 700; color: var(--accent, #e0a952); }
.vs-sutra-iast { font-size: 0.78rem; color: var(--text, #e8e6e1); }

.vs-varna-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(72px, 1fr));
  gap: 0.45rem;
  margin-bottom: 1rem;
}
.vs-varna-cell {
  background: var(--surface-2, #1c1e24);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 9px;
  padding: 0.5rem 0.3rem;
  text-align: center;
  cursor: pointer;
}
.vs-varna-cell:hover { border-color: var(--accent, #e0a952); }
.vs-varna-dev { font-size: 1.35rem; font-weight: 700; color: var(--accent, #e0a952); }
.vs-varna-iast { font-size: 0.74rem; color: var(--muted, #9aa0ad); }

/* Mastery Inspector Grid */
.vs-mi-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(210px, 1fr));
  gap: 0.65rem;
  margin-bottom: 1rem;
}
.vs-mi-card {
  background: var(--surface-2, #1c1e24);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 11px;
  padding: 0.8rem 0.9rem;
}
.vs-mi-title { font-size: 0.88rem; font-weight: 700; color: var(--accent, #e0a952); margin-bottom: 0.25rem; }
.vs-mi-sub { font-size: 0.78rem; color: var(--muted, #9aa0ad); margin-bottom: 0.45rem; }
.vs-mi-bar { height: 7px; background: var(--surface, #16181d); border-radius: 999px; overflow: hidden; }
.vs-mi-fill { height: 100%; background: #42b983; border-radius: 999px; }

.vs-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.83rem;
}
.vs-table th, .vs-table td {
  border-bottom: 1px solid var(--border, #2c2f38);
  padding: 0.5rem 0.55rem;
  text-align: left;
}
.vs-table th { color: var(--accent, #e0a952); font-weight: 700; }

/* Settings Rows */
.vs-setting-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.6rem;
  padding: 0.75rem 0;
  border-bottom: 1px solid var(--border, #2c2f38);
}
.vs-setting-label { font-size: 0.9rem; font-weight: 600; color: var(--text, #e8e6e1); }
.vs-setting-desc { font-size: 0.78rem; color: var(--muted, #9aa0ad); }

.vs-timer-pill {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.92rem;
  font-weight: 700;
  color: #fca5a5;
  background: rgba(239, 68, 68, 0.14);
  border: 1px solid rgba(239, 68, 68, 0.4);
  border-radius: 8px;
  padding: 0.25rem 0.65rem;
}"""

VS_JS = r"""/* =========================================================================
 * Śāstrasvam — VakYatra Feature Parity Suite (v1.0)
 * =========================================================================
 * Brings VakYatra's full toolkit (excluding chatbot & login) to Śāstrasvam:
 *  - Brand SVG Emblem + Warm Ivory Light / Midnight Gold Dark Theme Toggle
 *  - 3-Way Script Display Mode (Both / Devanāgarī / IAST) + Live Dev->IAST
 *  - Context-Aware Sanskrit Audio Engine (Web Speech API + Speed Control)
 *  - Timed 15-Question Placement Exam (Praveśa -> Śāstrī)
 *  - Curated Śāstra Reading Comprehension with Interactive Word-by-Word Decoder
 *  - Gold-Border 60-Minute Grand Mastery Exam (50 Qs across all domains)
 *  - Mastery Inspector (10 Gaṇas + 6 Avyaya Categories + Card Status Table)
 *  - Interactive Māheśvara Sūtras, Varṇamālā & 10-Gaṇa Reference Guide
 *  - Offline PWA Service Worker registration + Settings & Shortcuts Drawer
 * ========================================================================= */
(function () {
  const PREFS_KEY = "sastrasvam_vs_prefs_v1";
  const EXAMS_KEY = "sastrasvam_vs_exams_v1";

  const RC_PASSAGES = [
  {
    "id": "rc_01",
    "level": "Level 1 · Praveśa",
    "title": "Karma-Yogaḥ — Duty Without Attachment",
    "source": "Itihāsa (इतिहासः) · Śrīmad Bhagavad Gītā 2.47–48 (श्रीमद्भगवद्गीता २.४७–४८)",
    "verse_dev": "कर्मण्येवाधिकारस्ते मा फलेषु कदाचन। मा कर्मफलहेतुर्भूः मा ते सङ्गोऽस्त्वकर्मणि॥ योगस्थः कुरु कर्माणि सङ्गं त्यक्त्वा धनञ्जय। सिद्ध्यसिद्ध्योः समो भूत्वा समत्वं योग उच्यते॥",
    "verse_iast": "karmaṇy evādhikāras te mā phaleṣu kadācana | mā karmaphalahetur bhūḥ mā te saṅgo 'stv akarmaṇi || yogasthaḥ kuru karmāṇi saṅgaṁ tyaktvā dhanañjaya | siddhyasiddhyoḥ samo bhūtvā samatvaṁ yoga ucyate ||",
    "translation": "Your right is to action alone, never to its fruits at any time. Never be motivated by the fruits of action, nor let your attachment be to inaction. Established in yoga, perform your duties, O Dhanañjaya, abandoning attachment and remaining balanced in success and failure—this equanimity is called yoga.",
    "words": [
      {
        "w": "कर्मणि",
        "iast": "karmaṇi",
        "root": "डुकृञ् (8U)",
        "type": "Subanta (Loc. Sg.)",
        "gloss": "in action / sacred duty"
      },
      {
        "w": "एव",
        "iast": "eva",
        "root": "एव (Avyaya)",
        "type": "Avyaya · Emphasis",
        "gloss": "alone, only (avadhāraṇa)"
      },
      {
        "w": "अधिकारः",
        "iast": "adhikāraḥ",
        "root": "अधि + डुकृञ् (8U)",
        "type": "Subanta (Nom. Sg.)",
        "gloss": "right, jurisdiction, entitlement"
      },
      {
        "w": "मा",
        "iast": "mā",
        "root": "मा (Avyaya)",
        "type": "Avyaya · Prohibition",
        "gloss": "never, do not (niṣedha)"
      },
      {
        "w": "फलेषु",
        "iast": "phaleṣu",
        "root": "फल (1P)",
        "type": "Subanta (Loc. Pl.)",
        "gloss": "in the fruits / results"
      },
      {
        "w": "कदाचन",
        "iast": "kadācana",
        "root": "कदाचन (Avyaya)",
        "type": "Avyaya · Time",
        "gloss": "at any time (with mā: never)"
      },
      {
        "w": "भूः",
        "iast": "bhūḥ",
        "root": "भू (1P)",
        "type": "Tiṅanta (Luṅ 2nd Sg.)",
        "gloss": "become! (unaugmented aorist with mā)"
      },
      {
        "w": "सङ्गः",
        "iast": "saṅgaḥ",
        "root": "षञ्ज (1P)",
        "type": "Subanta (Nom. Sg.)",
        "gloss": "attachment, clinging"
      },
      {
        "w": "अस्तु",
        "iast": "astu",
        "root": "अस (2P)",
        "type": "Tiṅanta (Loṭ 3rd Sg.)",
        "gloss": "let there be"
      },
      {
        "w": "कुरु",
        "iast": "kuru",
        "root": "डुकृञ् (8U)",
        "type": "Tiṅanta (Loṭ 2nd Sg.)",
        "gloss": "do, perform!"
      },
      {
        "w": "त्यक्त्वा",
        "iast": "tyaktvā",
        "root": "त्यज (1P)",
        "type": "Kṛdanta (Ktvā)",
        "gloss": "having abandoned / renounced"
      },
      {
        "w": "भूत्वा",
        "iast": "bhūtvā",
        "root": "भू (1P)",
        "type": "Kṛdanta (Ktvā)",
        "gloss": "having become"
      },
      {
        "w": "उच्यते",
        "iast": "ucyate",
        "root": "वच (2P)",
        "type": "Tiṅanta (Passive Laṭ)",
        "gloss": "is called / declared"
      }
    ],
    "questions": [
      {
        "q": "In «मा कर्मफलहेतुर्भूः», what grammatical role does the avyaya «मा» play with the verb «भूः»?",
        "opts": [
          "Prohibition (niṣedha) with unaugmented aorist (Luṅ) of भू",
          "Temporal marker meaning 'when'",
          "Interrogative particle meaning 'whether'",
          "Vocative particle addressing Arjuna"
        ],
        "ans": 0,
        "exp": "By Pāṇini 3.3.175 (माङि लुङ्) & 6.4.74 (न माङ्योगे), मा prohibits an action using an unaugmented Luṅ form: भूः instead of अभूः."
      },
      {
        "q": "Which Pāṇinian dhātu underlies the Ktvā gerund «त्यक्त्वा»?",
        "opts": [
          "तप (1P)",
          "त्यज (1P · हानौ)",
          "तुद (6U · व्यथने)",
          "तनु (8U · विस्तारे)"
        ],
        "ans": 1,
        "exp": "त्यज (1P, aniṭ) + क्त्वा → त्यक्त्वा ('having abandoned', with ज→क् by चोः कुः 8.2.30)."
      },
      {
        "q": "What is defined as «योगः» in the closing half-verse?",
        "opts": [
          "Complete cessation of all bodily action",
          "Equanimity (समत्वम्) in success and failure",
          "Seeking the highest karmic reward",
          "Physical posture alone"
        ],
        "ans": 1,
        "exp": "सिद्ध्यसिद्ध्योः समो भूत्वा समत्वं योग उच्यते — remaining balanced in success and failure is declared to be yoga."
      }
    ]
  },
  {
    "id": "rc_02",
    "level": "Level 2 · Madhyama",
    "title": "Śikṣāvallī — The Convocation Counsel",
    "source": "Śruti (श्रुतिः) · Taittirīya Upaniṣad 1.11.1 (तैत्तिरीयोपनिषत् १.११.१)",
    "verse_dev": "वेदमनुच्याचार्योऽन्तेवासिनमनुशास्ति। सत्यं वद। धर्मं चर। स्वाध्यायान्मा प्रमदः। सत्यान्न प्रमदितव्यम्। धर्मान्न प्रमदितव्यम्। कुशलान्न प्रमदितव्यम्। मातृदेवो भव। पितृदेवो भव। आचार्यदेवो भव।",
    "verse_iast": "vedam anūcyācāryo 'ntevāsinam anuśāsti | satyaṁ vada | dharmaṁ cara | svādhyāyān mā pramadaḥ | satyān na pramaditavyam | dharmān na pramaditavyam | kuśalān na pramaditavyam | mātṛdevo bhava | pitṛdevo bhava | ācāryadevo bhava |",
    "translation": "Having taught the Veda, the preceptor instructs the graduating disciple: Speak the truth. Practice dharma. Do not neglect daily scriptural self-study. One must never swerve from truth, never swerve from dharma, never neglect one's spiritual well-being. Revere your mother as divine, your father as divine, and your teacher as divine.",
    "words": [
      {
        "w": "वेदम्",
        "iast": "vedam",
        "root": "विद (2P · ज्ञाने)",
        "type": "Subanta (Acc. Sg.)",
        "gloss": "the Veda / sacred knowledge"
      },
      {
        "w": "अनूच्य",
        "iast": "anūcya",
        "root": "अनु + वच (2P)",
        "type": "Kṛdanta (Lyap)",
        "gloss": "having taught / recited after"
      },
      {
        "w": "आचार्यः",
        "iast": "ācāryaḥ",
        "root": "आ + चर (1P)",
        "type": "Subanta (Nom. Sg.)",
        "gloss": "preceptor (who establishes right conduct)"
      },
      {
        "w": "अनुशास्ति",
        "iast": "anuśāsti",
        "root": "अनु + शासु (2P)",
        "type": "Tiṅanta (Laṭ 3rd Sg.)",
        "gloss": "instructs, counsels"
      },
      {
        "w": "वद",
        "iast": "vada",
        "root": "वद (1P · वाचि)",
        "type": "Tiṅanta (Loṭ 2nd Sg.)",
        "gloss": "speak!"
      },
      {
        "w": "चर",
        "iast": "cara",
        "root": "चर (1P · गतौ)",
        "type": "Tiṅanta (Loṭ 2nd Sg.)",
        "gloss": "practice, walk in!"
      },
      {
        "w": "स्वाध्यायात्",
        "iast": "svādhyāyāt",
        "root": "स्व + अधि + इङ् (2A)",
        "type": "Subanta (Abl. Sg.)",
        "gloss": "from daily Vedic self-study"
      },
      {
        "w": "प्रमदः",
        "iast": "pramadaḥ",
        "root": "प्र + मदी (4P)",
        "type": "Tiṅanta (Vedic subj./aor.)",
        "gloss": "be negligent / careless (with mā)"
      },
      {
        "w": "प्रमदितव्यम्",
        "iast": "pramaditavyam",
        "root": "प्र + मदी (4P)",
        "type": "Kṛdanta (Tavyat)",
        "gloss": "ought to be neglected (with na: must never)"
      },
      {
        "w": "भव",
        "iast": "bhava",
        "root": "भू (1P · सत्तायाम्)",
        "type": "Tiṅanta (Loṭ 2nd Sg.)",
        "gloss": "be! become!"
      }
    ],
    "questions": [
      {
        "q": "Which root and gaṇa produce «अनुशास्ति» ('instructs')?",
        "opts": [
          "शंसु (1P)",
          "शासु (2P · अनुशिष्टौ)",
          "शीङ् (2A · स्वप्ने)",
          "शमु (4P · उपशमे)"
        ],
        "ans": 1,
        "exp": "शासु (Gaṇa 2 Adādi, Parasmaipada) conjugates as शास्ति (with अनु-: अनुशास्ति)."
      },
      {
        "q": "From which root is «स्वाध्यायः» ('self-study of scripture') derived?",
        "opts": [
          "ध्यै (1P)",
          "इङ् (2A · अध्ययने, with अधि-)",
          "धा (3U)",
          "यज (1U)"
        ],
        "ans": 1,
        "exp": "स्व + अधि + इङ् (2A, 'to study') + घञ् → स्वाध्यायः."
      },
      {
        "q": "Why does «सत्यात्» appear in the Ablative (Pañcamī) before «न प्रमदितव्यम्»?",
        "opts": [
          "Because प्र + मदी (negligence/swerving) takes ablative of what one swerves from",
          "Because it is a vocative address",
          "Because न always governs the ablative",
          "Because it modifies आचार्यः"
        ],
        "ans": 0,
        "exp": "Pramāda implies falling away or swerving from a duty/principle, governing Pañcamī (Ablative)."
      }
    ]
  },
  {
    "id": "rc_03",
    "level": "Level 3 · Pravīṇa",
    "title": "Īśāvāsya & Kaṭha — Renunciation & Awakening",
    "source": "Śruti (श्रुतिः) · Īśāvāsya 1 & Kaṭha 1.3.14 (ईशावास्योपनिषत् १ / कठोपनिषत् १.३.१४)",
    "verse_dev": "ईशावास्यमिदं सर्वं यत्किञ्च जगत्यां जगत्। तेन त्यक्तेन भुञ्जीथा मा गृधः कस्यस्विद्धनम्॥ उत्तिष्ठत जाग्रत प्राप्य वरान्निबोधत। क्षुरस्य धारा निशिता दुरत्यया दुर्गं पथस्तत्कवयो वदन्ति॥",
    "verse_iast": "īśāvāsyam idaṁ sarvaṁ yat kiñca jagatyāṁ jagat | tena tyaktena bhuñjīthā mā gṛdhaḥ kasya svid dhanam || uttiṣṭhata jāgrata prāpya varān nibodhata | kṣurasya dhārā niśitā duratyayā durgaṁ pathas tat kavayo vadanti ||",
    "translation": "All this—whatever moves in this moving universe—is pervaded by the Supreme Ruler. Enjoy your portion through renunciation; do not covet anyone's wealth. Arise, awake, and approaching great preceptors, realize the Truth. Sharp as a razor's edge and hard to cross is that path, so declare the wise seers.",
    "words": [
      {
        "w": "ईशा",
        "iast": "īśā",
        "root": "ईश (2A · ऐश्वर्ये)",
        "type": "Subanta (Inst. Sg.)",
        "gloss": "by the Supreme Lord / Sovereign"
      },
      {
        "w": "वास्यम्",
        "iast": "vāsyam",
        "root": "वस (1P / 2A)",
        "type": "Kṛdanta (Ṇyat)",
        "gloss": "to be indwelt / pervaded"
      },
      {
        "w": "भुञ्जीथाः",
        "iast": "bhuñjīthāḥ",
        "root": "भुज (7U)",
        "type": "Tiṅanta (Vidhiliṅ 7A)",
        "gloss": "you should enjoy / partake"
      },
      {
        "w": "गृधः",
        "iast": "gṛdhaḥ",
        "root": "गृधु (4P · अभिकाङ्क्षायाम्)",
        "type": "Tiṅanta (Aorist w/ mā)",
        "gloss": "covet! (with mā: do not covet)"
      },
      {
        "w": "स्वित्",
        "iast": "svit",
        "root": "स्वित् (Avyaya)",
        "type": "Avyaya · Inquiry/Doubt",
        "gloss": "indefinite / rhetorical particle ('whose indeed?')"
      },
      {
        "w": "उत्तिष्ठत",
        "iast": "uttiṣṭhata",
        "root": "उद् + ष्ठा (1P)",
        "type": "Tiṅanta (Loṭ 2nd Pl.)",
        "gloss": "arise! stand up!"
      },
      {
        "w": "जाग्रत",
        "iast": "jāgrata",
        "root": "जागृ (2P · निद्राक्षये)",
        "type": "Tiṅanta (Loṭ 2nd Pl.)",
        "gloss": "awake! be vigilant!"
      },
      {
        "w": "प्राप्य",
        "iast": "prāpya",
        "root": "प्र + आपॢ (5P)",
        "type": "Kṛdanta (Lyap)",
        "gloss": "having approached / attained"
      },
      {
        "w": "निबोधत",
        "iast": "nibodhata",
        "root": "नि + बुध (1P/4A)",
        "type": "Tiṅanta (Loṭ 2nd Pl.)",
        "gloss": "realize, awaken to, understand!"
      },
      {
        "w": "वदन्ति",
        "iast": "vadanti",
        "root": "वद (1P)",
        "type": "Tiṅanta (Laṭ 3rd Pl.)",
        "gloss": "they declare / speak"
      }
    ],
    "questions": [
      {
        "q": "Why does «भुञ्जीथाः» take Ātmanepada here?",
        "opts": [
          "By Pāṇini 1.3.66 (भुजोऽनवने), भुज takes Ātmanepada in all senses except 'to protect' (अवन)",
          "Because भुज is exclusively Ātmanepada in Gaṇa 1",
          "Because of the avyaya तेन",
          "It is a passive form of भू"
        ],
        "ans": 0,
        "exp": "भुज (7U) is Parasmaipada when meaning 'to protect/rule' (भुनक्ति), and Ātmanepada when meaning 'to eat/enjoy' (भुङ्क्ते / भुञ्जीथाः)."
      },
      {
        "q": "What is the Pāṇinian upadeśa root of «उत्तिष्ठत»?",
        "opts": [
          "तप (1P)",
          "ष्ठा (1P · गतिनिवृत्तौ)",
          "स्तृञ् (5U)",
          "तुष (4P)"
        ],
        "ans": 1,
        "exp": "ष्ठा (ṣopadeśa, Gaṇa 1P) substitutes तिष्ठ in śit lakāras (Pāṇini 7.3.78); with उद्-, उत्तिष्ठत ('arise!')."
      },
      {
        "q": "What function does the avyaya «स्वित्» perform in «कस्यस्विद्धनम्»?",
        "opts": [
          "Marks past tense",
          "Particle of inquiry/doubt adding rhetorical force ('whose indeed is wealth?')",
          "Means 'together with'",
          "Vocative of respect"
        ],
        "ans": 1,
        "exp": "स्वित् is a classic interrogative/conjectural avyaya (प्रश्ने, वितर्के, संशये च) turning कस्य धनम् into 'whose, after all, is wealth?'."
      }
    ]
  },
  {
    "id": "rc_04",
    "level": "Level 4 · Śāstrī",
    "title": "Bhāgavata-Tattva — Supreme Dharma & Non-Dual Reality",
    "source": "Purāṇa (पुराणम्) · Śrīmad Bhāgavatam 1.2.6 & 1.2.11 (श्रीमद्भागवतम् १.२.६ / १.२.११)",
    "verse_dev": "स वै पुंसां परो धर्मो यतो भक्तिरधोक्षजे। अहैतुक्यप्रतिहता ययात्मा सुप्रसीदति॥ वदन्ति तत्तत्त्वविदस्तत्त्वं यज्ज्ञानमद्वयम्। ब्रह्मेति परमात्मेति भगवानिति शब्द्यते॥",
    "verse_iast": "sa vai puṁsāṁ paro dharmo yato bhaktir adhokṣaje | ahaituky apratihatā yayātmā suprasīdati || vadanti tat tattvavidas tattvaṁ yaj jñānam advayam | brahmeti paramātmeti bhagavān iti śabdyate ||",
    "translation": "That indeed is the supreme dharma for all humanity from which loving devotion arises toward the Transcendental Lord Adhokṣaja—devotion unmotivated and uninterrupted, by which the soul becomes completely serene. Knowers of Reality declare that Truth to be non-dual Consciousness, which is called Brahman, Paramātmā, and Bhagavān.",
    "words": [
      {
        "w": "धर्मः",
        "iast": "dharmaḥ",
        "root": "धृञ् (1U · धारणे)",
        "type": "Subanta (Nom. Sg.)",
        "gloss": "eternal law, righteousness (that which upholds)"
      },
      {
        "w": "यतः",
        "iast": "yataḥ",
        "root": "यतः (Avyaya)",
        "type": "Avyaya · Cause/Source",
        "gloss": "from which, whence"
      },
      {
        "w": "भक्तिः",
        "iast": "bhaktiḥ",
        "root": "भज (1U · सेवायाम्)",
        "type": "Kṛdanta (Ktin)",
        "gloss": "loving devotion, dedicated service"
      },
      {
        "w": "अधोक्षजे",
        "iast": "adhokṣaje",
        "root": "अधः + अक्षू (1P)",
        "type": "Subanta (Loc. Sg.)",
        "gloss": "toward Lord Viṣṇu (beyond material sense perception)"
      },
      {
        "w": "अप्रतिहता",
        "iast": "apratihatā",
        "root": "नञ् + प्रति + हन (2P)",
        "type": "Kṛdanta (Kta, Fem.)",
        "gloss": "unobstructed, uninterrupted"
      },
      {
        "w": "सुप्रसीदति",
        "iast": "suprasīdati",
        "root": "सु + प्र + षदॢ (1P)",
        "type": "Tiṅanta (Laṭ 3rd Sg.)",
        "gloss": "becomes deeply serene and joyful"
      },
      {
        "w": "तत्त्वविदः",
        "iast": "tattvavidaḥ",
        "root": "विद (2P · ज्ञाने)",
        "type": "Subanta (Nom. Pl.)",
        "gloss": "knowers of Reality"
      },
      {
        "w": "ज्ञानम्",
        "iast": "jñānam",
        "root": "ज्ञा (9P · अवबोधने)",
        "type": "Kṛdanta (Lyuṭ)",
        "gloss": "pure Consciousness / knowledge"
      },
      {
        "w": "इति",
        "iast": "iti",
        "root": "इति (Avyaya)",
        "type": "Avyaya · Quotation",
        "gloss": "thus (designating each title)"
      },
      {
        "w": "शब्द्यते",
        "iast": "śabdyate",
        "root": "शब्द (10P · आविष्कारे)",
        "type": "Tiṅanta (Passive Laṭ)",
        "gloss": "is designated / called"
      }
    ],
    "questions": [
      {
        "q": "Which Pāṇinian root undergoes सीद-substitution (7.3.78) to form «सुप्रसीदति»?",
        "opts": [
          "षिधु (4P)",
          "षदॢ (1P · विशरणगत्यवसादनेषु)",
          "सृ (1P)",
          "शदॢ (1P)"
        ],
        "ans": 1,
        "exp": "षदॢ (ṣopadeśa 1P) substitutes सीद before śit vikaraṇas (पाघ्राध्मास्थाम्नादाण्दृश्यर्तिसर्तिशदसदां... 7.3.78); with सु + प्र → सुप्रसीदति."
      },
      {
        "q": "What grammatical voice and root give «शब्द्यते» ('is designated/called')?",
        "opts": [
          "Passive (Karmaṇi) of Curādi 10P शब्द",
          "Active 4A of शुध",
          "Future tense of शप",
          "Imperative of शासु"
        ],
        "ans": 0,
        "exp": "Śrīdhara Svāmī glosses शब्द्यते as अभिधीयते ('is called'), the Karmaṇi passive of Curādi 10P शब्द."
      },
      {
        "q": "In «अप्रतिहता», which root forms the past participle «हत»?",
        "opts": [
          "हु (3P)",
          "हृञ् (1U)",
          "हन (2P · हिंसागत्योः)",
          "हसे (1P)"
        ],
        "ans": 2,
        "exp": "हन (2P, aniṭ) + क्त → हत (drops final न् by 6.4.37 अनुदात्तोपदेश...); with अ + प्रति → अप्रतिहता ('unobstructed')."
      }
    ]
  },
  {
    "id": "rc_05",
    "level": "Level 4 · Śāstrī",
    "title": "Catuḥsūtrī — The Opening Four Brahma Sūtras",
    "source": "Brahma Sūtra (ब्रह्मसूत्रम्) · 1.1.1–4 (१.१.१–४)",
    "verse_dev": "अथातो ब्रह्मजिज्ञासा॥ जन्माद्यस्य यतः॥ शास्त्रयोनित्वात्॥ तत्तु समन्वयात्॥",
    "verse_iast": "athāto brahmajijñāsā || janmādy asya yataḥ || śāstrayonitvāt || tat tu samanvayāt ||",
    "translation": "Now, therefore, begins the inquiry into Brahman. Brahman is That from which the origin, maintenance, and dissolution of this universe proceed. Because scripture alone is the valid source of knowing Him (and He is the source of scripture). And that is established through the harmonious purport of all Vedāntic texts.",
    "words": [
      {
        "w": "अथ",
        "iast": "atha",
        "root": "अथ (Avyaya)",
        "type": "Avyaya · Auspicious/Seq.",
        "gloss": "now, after acquiring spiritual eligibility (ānantarya + maṅgala)"
      },
      {
        "w": "अतः",
        "iast": "ataḥ",
        "root": "अतः (Avyaya)",
        "type": "Avyaya · Reason",
        "gloss": "therefore, because worldly fruits are impermanent"
      },
      {
        "w": "जिज्ञासा",
        "iast": "jijñāsā",
        "root": "ज्ञा (9P) + सन्",
        "type": "Desiderative Noun",
        "gloss": "earnest desire to know / inquiry"
      },
      {
        "w": "जन्म",
        "iast": "janma",
        "root": "जनी (4A · प्रादुर्भावे)",
        "type": "Subanta (Nom. Sg.)",
        "gloss": "origin, birth, creation"
      },
      {
        "w": "यतः",
        "iast": "yataḥ",
        "root": "यतः (Avyaya)",
        "type": "Avyaya · Source",
        "gloss": "from whom"
      },
      {
        "w": "शास्त्र",
        "iast": "śāstra",
        "root": "शासु (2P · अनुशिष्टौ)",
        "type": "Subanta Stem",
        "gloss": "authoritative Vedic scripture"
      },
      {
        "w": "तु",
        "iast": "tu",
        "root": "तु (Avyaya)",
        "type": "Avyaya · Refutation",
        "gloss": "but, indeed (refutes the pūrvapakṣa objection)"
      },
      {
        "w": "समन्वयात्",
        "iast": "samanvayāt",
        "root": "सम् + अनु + इण् (2P)",
        "type": "Subanta (Abl. Sg.)",
        "gloss": "because of complete harmonious synthesis / purport"
      }
    ],
    "questions": [
      {
        "q": "How is «समन्वयः» (in «तत्तु समन्वयात्») morphologically derived?",
        "opts": [
          "सम् + अनु + इण् (2P · गतौ) + अच्",
          "सम् + नह (4U)",
          "सम + अव (1P)",
          "सम् + अञ्ज् (7P)"
        ],
        "ans": 0,
        "exp": "सम् + अनु + इण् (2P, 'to go/follow') → समन्वयः ('complete logical connection / unified purport of scripture')."
      },
      {
        "q": "What verbal formation creates «जिज्ञासा»?",
        "opts": [
          "Causative (Ṇic) of ज्ञा",
          "Desiderative (San — सन्) of ज्ञा (9P)",
          "Passive (Yak) of जनी",
          "Intensive (Yaṅ) of जि"
        ],
        "ans": 1,
        "exp": "ज्ञा + सन् (desiderative 'desire to know') + अ + टाप् → जिज्ञासा."
      }
    ]
  }
];

  const MAHESVARA_SUTRAS = [
    ["1", "अइउण्", "a i u ṇ", "Primary simple vowels (a, i, u)"],
    ["2", "ऋऌक्", "ṛ ḷ k", "Vocalic liquids (ṛ, ḷ)"],
    ["3", "एओङ्", "e o ṅ", "Guṇa diphthongs (e, o)"],
    ["4", "ऐऔच्", "ai au c", "Vṛddhi diphthongs (ai, au) — अच् = all vowels"],
    ["5", "हयवरट्", "ha ya va ra ṭ", "Aspirate h + semivowels y, v, r"],
    ["6", "लण्", "la ṇ", "Lateral semivowel l"],
    ["7", "ञमङणनम्", "ña ma ṅa ṇa na m", "All 5 nasal stops (pañcama-varṇas)"],
    ["8", "झभञ्", "jha bha ñ", "Voiced aspirates jh, bh"],
    ["9", "घढधष्", "gha ḍha dha ṣ", "Voiced aspirates gh, ḍh, dh"],
    ["10", "जबगडदश्", "ja ba ga ḍa da ś", "Voiced unaspirated stops (जश्)"],
    ["11", "खफछठथचटतव्", "kha pha cha ṭha tha ca ṭa ta v", "Voiceless aspirates & palatals/retroflexes/dentals"],
    ["12", "कपय्", "ka pa y", "Voiceless velar & labial stops (क, प)"],
    ["13", "शषसर्", "śa ṣa sa r", "All three sibilants (श, ष, स)"],
    ["14", "हल्", "ha l", "Final aspirate — हल् = all consonants"]
  ];

  const VARNAMALA_GROUPS = [
    {
      title: "Svarāḥ · Vowels (स्वराः)",
      items: [
        ["अ","a"],["आ","ā"],["इ","i"],["ई","ī"],["उ","u"],["ऊ","ū"],
        ["ऋ","ṛ"],["ॠ","ṝ"],["ऌ","ḷ"],["ए","e"],["ऐ","ai"],["ओ","o"],["औ","au"],
        ["अं","aṁ"],["अः","aḥ"]
      ]
    },
    {
      title: "Sparśāḥ · 25 Stops (स्पर्शाः · क-च-ट-त-प वर्गाः)",
      items: [
        ["क","ka"],["ख","kha"],["ग","ga"],["घ","gha"],["ङ","ṅa"],
        ["च","ca"],["छ","cha"],["ज","ja"],["झ","jha"],["ञ","ña"],
        ["ट","ṭa"],["ठ","ṭha"],["ड","ḍa"],["ढ","ḍha"],["ण","ṇa"],
        ["त","ta"],["थ","tha"],["द","da"],["ध","dha"],["न","na"],
        ["प","pa"],["फ","pha"],["ब","ba"],["भ","bha"],["म","ma"]
      ]
    },
    {
      title: "Antaḥsthāḥ & Ūṣmāṇaḥ (अन्तःस्थाः ऊष्माणश्च)",
      items: [
        ["य","ya"],["र","ra"],["ल","la"],["व","va"],
        ["श","śa"],["ष","ṣa"],["स","sa"],["ह","ha"]
      ]
    }
  ];

  const TEN_GANAS = [
    ["1", "भ्वादिः (Bhvādi)", "भू (भवति)", "शप् (अ)", "Guṇa of penultimate/final vowel; largest class (~505 roots)."],
    ["2", "अदादिः (Adādi)", "अद (अत्ति)", "लुक् (∅)", "Root class: endings attach directly to root; strong/weak stem alternation."],
    ["3", "जुहोत्यादिः (Juhotyādi)", "हु (जुहोति)", "श्लु (Redup.)", "Reduplicating class (अभ्यास); 3rd plural Parasmaipada ends in -अति."],
    ["4", "दिवादिः (Divādi)", "दिवु (दीव्यति)", "श्यन् (य)", "Adds -य; no guṇa of root vowel."],
    ["5", "स्वादिः (Svādi)", "षुञ् (सुनोति)", "श्नु (नो / नु)", "Adds -नो (strong) / -नु (weak)."],
    ["6", "तुदादिः (Tudādi)", "तुद (तुदति)", "श (अ)", "Adds accented -अ without guṇa; मुचादि inserts nasal (मुञ्चति)."],
    ["7", "रुधादिः (Rudhādi)", "रुधिर् (रुणद्धि)", "श्नम् (न / न्)", "Infixes -न- (strong) or -न्- (weak) before final consonant."],
    ["8", "तनादिः (Tanādi)", "तनु (तनोति)", "उ (ओ / उ)", "Adds -ओ / -उ; includes डुकृञ् (करोति / कुरुते)."],
    ["9", "क्र्यादिः (Kryādi)", "डुक्रीञ् (क्रीणाति)", "श्ना (ना / नी / न्)", "Adds -ना (strong), -नी (weak C), -न् (weak V)."],
    ["10", "चुरादिः (Curādi)", "चुर (चोरयति)", "णिच् + शप् (अय)", "Takes svārtha णिच्; includes आकुस्मीय (10A), कथादि (अदन्त), आधृषीय (optional)."]
  ];

  const IT_MARKERS = [
    ["ञ्", "Ubhayapada (P + A) by Pāṇini 1.3.72 (स्वरितञितः कर्त्रभिप्राये क्रियाफले)."],
    ["ङ्", "Ātmanepada by Pāṇini 1.3.12 (अनुदात्तङित आत्मनेपदम्)."],
    ["इर्", "Optional अङ् aorist in Parasmaipada (3.1.57 इरितो वा)."],
    ["ऊ", "Optional इट् (veṭ) before consonant-initial ārdhadhātuka (7.2.44 स्वरतिसूतिसूयतिधूञूदितो वा)."],
    ["ओ", "Past participle क्त/क्तवतु changes त → न (8.2.45 ओदितश्च, e.g. लूनः)."],
    ["टु", "Forms action noun with -अथु (3.3.89 ट्वितोऽथुच्, e.g. वेपथुः)."],
    ["डु", "Forms adjective with -त्रिम (3.3.88 ड्वितः क्त्रिः, e.g. कृत्रिमम्)."],
    ["ञि", "Past participle क्त expresses present tense (3.2.187 ञीतः क्तः, e.g. धृष्टः, क्ष्विण्णः)."],
    ["ष्", "Forms feminine/abstract noun with अङ् (3.3.104 षित्, e.g. जरा)."],
    ["इ (final)", "Inserts nasal नुम् (7.1.58 इदितो नुम् धातोः, e.g. वदि → वन्दते)."]
  ];

  /* -------------------- Preferences & Exam Records -------------------- */
  function loadPrefs() {
    try {
      const p = JSON.parse(localStorage.getItem(PREFS_KEY) || "null");
      if (p) return { theme: "dark", scriptMode: "both", audioRate: 0.95, autoSpeak: false, fontScale: "md", ...p };
    } catch (_) {}
    return { theme: "dark", scriptMode: "both", audioRate: 0.95, autoSpeak: false, fontScale: "md" };
  }

  function loadExamStats() {
    try {
      const e = JSON.parse(localStorage.getItem(EXAMS_KEY) || "null");
      if (e) return e;
    } catch (_) {}
    return { placementRank: null, placementScore: null, masteryBestPct: null, masteryAttempts: 0, rcCleared: [] };
  }

  let prefs = loadPrefs();
  let examStats = loadExamStats();
  let datasets = { dhatu: [], avyaya: [] };
  let activeTimer = null;

  function savePrefs() {
    localStorage.setItem(PREFS_KEY, JSON.stringify(prefs));
    applyPrefs();
  }

  function saveExamStats() {
    localStorage.setItem(EXAMS_KEY, JSON.stringify(examStats));
  }

  function applyPrefs() {
    document.documentElement.setAttribute("data-theme", prefs.theme);
    document.documentElement.setAttribute("data-script-mode", prefs.scriptMode);
    document.documentElement.setAttribute("data-font-scale", prefs.fontScale);

    const themeBtn = document.getElementById("vs-btn-theme");
    if (themeBtn) themeBtn.textContent = prefs.theme === "dark" ? "☀ Light" : "☾ Dark";

    document.querySelectorAll(".vs-seg-btn").forEach((b) =>
      b.classList.toggle("active", b.dataset.sm === prefs.scriptMode)
    );
  }

  /* -------------------- Real-time Devanāgarī -> IAST Converter -------------------- */
  const DEV_VOWELS = {
    "अ":"a","आ":"ā","इ":"i","ई":"ī","उ":"u","ऊ":"ū","ऋ":"ṛ","ॠ":"ṝ","ऌ":"ḷ","ॡ":"ḹ",
    "ए":"e","ऐ":"ai","ओ":"o","औ":"au"
  };
  const DEV_MATRAS = {
    "ा":"ā","ि":"i","ी":"ī","ु":"u","ू":"ū","ृ":"ṛ","ॄ":"ṝ","ॢ":"ḷ","ॣ":"ḹ",
    "े":"e","ै":"ai","ो":"o","ौ":"au"
  };
  const DEV_CONSONANTS = {
    "क":"k","ख":"kh","ग":"g","घ":"gh","ङ":"ṅ",
    "च":"c","छ":"ch","ज":"j","झ":"jh","ञ":"ñ",
    "ट":"ṭ","ठ":"ṭh","ड":"ḍ","ढ":"ḍh","ण":"ṇ",
    "त":"t","थ":"th","द":"d","ध":"dh","न":"n",
    "प":"p","फ":"ph","ब":"b","भ":"bh","म":"m",
    "य":"y","र":"r","ल":"l","ळ":"ḷ","व":"v",
    "श":"ś","ष":"ṣ","स":"s","ह":"h"
  };
  const DEV_DIGITS = { "०":"0","१":"1","२":"2","३":"3","४":"4","५":"5","६":"6","७":"7","८":"8","९":"9" };

  function devToIast(text) {
    if (!text) return "";
    let out = "";
    const chars = Array.from(text);
    for (let i = 0; i < chars.length; i++) {
      const ch = chars[i];
      const next = chars[i + 1] || "";
      if (DEV_CONSONANTS[ch]) {
        out += DEV_CONSONANTS[ch];
        if (next === "्") {
          i++;
        } else if (DEV_MATRAS[next]) {
          out += DEV_MATRAS[next];
          i++;
        } else {
          out += "a";
        }
      } else if (DEV_VOWELS[ch]) {
        out += DEV_VOWELS[ch];
      } else if (ch === "ं") {
        out += "ṁ";
      } else if (ch === "ः") {
        out += "ḥ";
      } else if (ch === "ँ") {
        out += "m̐";
      } else if (ch === "ऽ") {
        out += "'";
      } else if (ch === "।") {
        out += " |";
      } else if (ch === "॥") {
        out += " ||";
      } else if (DEV_DIGITS[ch]) {
        out += DEV_DIGITS[ch];
      } else {
        out += ch;
      }
    }
    return out;
  }

  /* -------------------- Context-Aware Sanskrit Audio Engine -------------------- */
  let cachedVoice = null;
  function pickSanskritVoice() {
    if (!("speechSynthesis" in window)) return null;
    const voices = window.speechSynthesis.getVoices() || [];
    if (!voices.length) return null;
    return (
      voices.find((v) => /^sa([-_]|$)/i.test(v.lang)) ||
      voices.find((v) => /^hi[-_]IN/i.test(v.lang) && /natural|google|microsoft|neural/i.test(v.name)) ||
      voices.find((v) => /^hi/i.test(v.lang)) ||
      voices.find((v) => /india/i.test(v.name)) ||
      voices[0]
    );
  }

  function speakSanskrit(text) {
    if (!text || !("speechSynthesis" in window)) return;
    const clean = text.replace(/<[^>]+>/g, "").replace(/\([^)]*\)/g, "").trim();
    if (!clean) return;
    try {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(clean);
      const v = cachedVoice || pickSanskritVoice();
      if (v) {
        cachedVoice = v;
        u.voice = v;
        u.lang = v.lang;
      } else {
        u.lang = "hi-IN";
      }
      u.rate = prefs.audioRate || 0.95;
      window.speechSynthesis.speak(u);
    } catch (_) {}
  }

  if ("speechSynthesis" in window) {
    window.speechSynthesis.onvoiceschanged = () => { cachedVoice = pickSanskritVoice(); };
  }

  function escapeHtml(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  /* -------------------- Modal Shell -------------------- */
  function stopTimer() {
    if (activeTimer) {
      clearInterval(activeTimer);
      activeTimer = null;
    }
  }

  function openVsModal(titleHtml, bodyHtml) {
    stopTimer();
    const bd = document.getElementById("vs-backdrop");
    document.getElementById("vs-modal-title").innerHTML = titleHtml;
    document.getElementById("vs-modal-body").innerHTML = bodyHtml;
    bd.classList.remove("hidden");
  }

  function closeVsModal() {
    stopTimer();
    const bd = document.getElementById("vs-backdrop");
    if (bd) bd.classList.add("hidden");
  }

  function ensureSuiteModal() {
    let root = document.getElementById("vs-modal-root");
    if (!root) {
      root = document.createElement("div");
      root.id = "vs-modal-root";
      document.body.appendChild(root);
    }
    if (!document.getElementById("vs-backdrop")) {
      root.innerHTML = `
        <div class="vs-backdrop hidden" id="vs-backdrop" role="dialog" aria-modal="true">
          <div class="vs-modal">
            <div class="vs-modal-head">
              <span class="vs-modal-title" id="vs-modal-title"></span>
              <button type="button" class="ap-modal-close" id="vs-modal-close">✕ Close</button>
            </div>
            <div class="vs-modal-body" id="vs-modal-body"></div>
          </div>
        </div>`;
      document.getElementById("vs-modal-close").onclick = closeVsModal;
    }
  }

  /* -------------------- 1. Timed 15-Question Placement Exam -------------------- */
  function buildQuickQ(kind, item, pool) {
    if (kind === "dhatu_m") {
      const dists = shuffle(pool.filter((x) => x.id !== item.id && x.artha_en !== item.artha_en)).slice(0, 3);
      return {
        prompt: `<span class="sa">${escapeHtml(item.dhatu)}</span> <span style="font-size:0.95rem;opacity:.75">(${devToIast(item.dhatu)} · ${item.gana}${item.pada})</span>`,
        sub: `Conjugation: <span class="sa">${escapeHtml(item.lat_3sg)}</span>`,
        opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(c.artha_en)}` })),
        exp: `<span class="sa">${escapeHtml(item.dhatu)}</span> (${item.gana}${item.pada}, ${item.it_status}): <span class="sa">${escapeHtml(item.artha_sa)}</span> — ${escapeHtml(item.artha_en)}`
      };
    }
    if (kind === "dhatu_lat") {
      const dists = shuffle(pool.filter((x) => x.id !== item.id && x.lat_3sg !== item.lat_3sg)).slice(0, 3);
      return {
        prompt: `<span class="sa">${escapeHtml(item.dhatu)}</span> <span style="font-size:0.95rem;opacity:.75">(${item.gana}${item.pada})</span>`,
        sub: `Select the Pāṇinian Laṭ 3rd Sg. form for "${escapeHtml(item.artha_en)}":`,
        opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, html: `<span class="sa">${escapeHtml(c.lat_3sg)}</span> (${devToIast(c.lat_3sg)})` })),
        exp: `<span class="sa">${escapeHtml(item.dhatu)}</span> → <span class="sa">${escapeHtml(item.lat_3sg)}</span>.`
      };
    }
    if (kind === "dhatu_gana") {
      const tag = (c) => `Gaṇa ${c.gana} · ${c.pada} · ${c.it_status}`;
      const used = new Set([tag(item)]);
      const dists = [];
      for (const c of shuffle(pool)) {
        const t = tag(c);
        if (!used.has(t)) { used.add(t); dists.push(c); if (dists.length === 3) break; }
      }
      return {
        prompt: `<span class="sa">${escapeHtml(item.dhatu)}</span> — <span class="sa">${escapeHtml(item.lat_3sg)}</span>`,
        sub: `Identify the Gaṇa, Pada & Iṭ status (${escapeHtml(item.artha_en)}):`,
        opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, html: escapeHtml(tag(c)) })),
        exp: `<span class="sa">${escapeHtml(item.dhatu)}</span> is ${escapeHtml(tag(item))}.`
      };
    }
    if (kind === "avy_m") {
      const dists = shuffle(pool.filter((x) => x.id !== item.id && x.artha_en !== item.artha_en)).slice(0, 3);
      return {
        prompt: `<span class="sa">${escapeHtml(item.avyaya)}</span> <span style="font-size:0.95rem;opacity:.75">(${escapeHtml(item.iast)})</span>`,
        sub: `Category: ${escapeHtml(item.category_en)}`,
        opts: shuffle([item, ...dists]).map((c) => ({ ok: c.id === item.id, html: `<span class="sa">${escapeHtml(c.artha_sa)}</span> — ${escapeHtml(c.artha_en.slice(0, 90))}` })),
        exp: `<span class="sa">${escapeHtml(item.avyaya)}</span> (${escapeHtml(item.iast)}): ${escapeHtml(item.artha_en)}`
      };
    }
    // cloze
    const ex = item.examples[0];
    const cloze = ex.quote_html.replace(/<u>.*?<\/u>/g, '<span style="color:#e0a952;font-weight:700">[ ____ ]</span>');
    const isDh = !!item.dhatu;
    const dists = shuffle(pool.filter((x) => x.id !== item.id)).slice(0, 3);
    return {
      prompt: `<span class="sa" style="font-size:1.18rem">${cloze}</span>`,
      sub: `${escapeHtml(ex.source)}<br><em>${escapeHtml(ex.translation)}</em>`,
      opts: shuffle([item, ...dists]).map((c) => ({
        ok: c.id === item.id,
        html: isDh ? `<span class="sa">${escapeHtml(c.dhatu)}</span> (${c.gana}${c.pada}) — ${escapeHtml(c.artha_en)}` : `<span class="sa">${escapeHtml(c.avyaya)}</span> (${escapeHtml(c.iast)})`
      })),
      exp: `Verse: <span class="sa">${ex.quote_html}</span>`
    };
  }

  function openPlacementExam() {
    if (!datasets.dhatu.length) return;
    const dhQuoted = datasets.dhatu.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>"));
    const avyQuoted = datasets.avyaya.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>"));
    const g1 = datasets.dhatu.filter((c) => c.gana === 1 && c.examples && c.examples.length);
    const otherG = datasets.dhatu.filter((c) => c.gana > 1 && c.examples && c.examples.length);

    const qs = [];
    // Tier 1: Praveśa (4 Qs)
    shuffle(g1).slice(0, 2).forEach((c) => qs.push({ tier: 1, tierName: "Praveśa", ...buildQuickQ("dhatu_m", c, datasets.dhatu) }));
    shuffle(avyQuoted).slice(0, 2).forEach((c) => qs.push({ tier: 1, tierName: "Praveśa", ...buildQuickQ("avy_m", c, datasets.avyaya) }));
    // Tier 2: Madhyama (4 Qs)
    shuffle(otherG).slice(0, 2).forEach((c) => qs.push({ tier: 2, tierName: "Madhyama", ...buildQuickQ("dhatu_lat", c, datasets.dhatu) }));
    shuffle(datasets.avyaya).slice(0, 2).forEach((c) => qs.push({ tier: 2, tierName: "Madhyama", ...buildQuickQ("avy_m", c, datasets.avyaya) }));
    // Tier 3: Pravīṇa (4 Qs)
    shuffle(datasets.dhatu).slice(0, 4).forEach((c) => qs.push({ tier: 3, tierName: "Pravīṇa", ...buildQuickQ("dhatu_gana", c, datasets.dhatu) }));
    // Tier 4: Śāstrī (3 Qs)
    shuffle(dhQuoted).slice(0, 2).forEach((c) => qs.push({ tier: 4, tierName: "Śāstrī", ...buildQuickQ("cloze", c, datasets.dhatu) }));
    if (avyQuoted.length) qs.push({ tier: 4, tierName: "Śāstrī", ...buildQuickQ("cloze", shuffle(avyQuoted)[0], datasets.avyaya) });

    runTimedExam({
      title: "Timed 15-Question Placement Exam",
      durationSec: 600,
      questions: qs.slice(0, 15),
      mode: "placement"
    });
  }

  /* -------------------- 2. Gold-Border 60-Minute Grand Mastery Exam -------------------- */
  function openGrandMasteryExam() {
    if (!datasets.dhatu.length) return;
    const dhQuoted = shuffle(datasets.dhatu.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>")));
    const avyQuoted = shuffle(datasets.avyaya.filter((c) => c.examples && c.examples.length && c.examples[0].quote_html.includes("<u>")));

    const qs = [];
    // 15 Dhātu Meaning + Laṭ + Gaṇa across all 10 Gaṇas
    shuffle(datasets.dhatu).slice(0, 10).forEach((c) => qs.push({ tier: 1, tierName: "Dhātupāṭha Meaning", ...buildQuickQ("dhatu_m", c, datasets.dhatu) }));
    shuffle(datasets.dhatu).slice(0, 10).forEach((c) => qs.push({ tier: 2, tierName: "Tiṅanta Laṭ Form", ...buildQuickQ("dhatu_lat", c, datasets.dhatu) }));
    shuffle(datasets.dhatu).slice(0, 10).forEach((c) => qs.push({ tier: 3, tierName: "Gaṇa / Pada / Iṭ", ...buildQuickQ("dhatu_gana", c, datasets.dhatu) }));
    // 10 Avyayas
    shuffle(datasets.avyaya).slice(0, 10).forEach((c) => qs.push({ tier: 4, tierName: "Avyaya Mastery", ...buildQuickQ("avy_m", c, datasets.avyaya) }));
    // 10 Śāstra Context Cloze
    dhQuoted.slice(0, 6).forEach((c) => qs.push({ tier: 5, tierName: "Śāstra Comprehension", ...buildQuickQ("cloze", c, datasets.dhatu) }));
    avyQuoted.slice(0, 4).forEach((c) => qs.push({ tier: 5, tierName: "Śāstra Comprehension", ...buildQuickQ("cloze", c, datasets.avyaya) }));

    openVsModal(
      "👑 60-Minute Grand Mastery Exam",
      `<div style="text-align:center;padding:1rem 0">
         <div style="font-size:2.4rem;margin-bottom:0.4rem">👑</div>
         <h3 style="color:var(--accent);margin:0 0 0.6rem">Śāstrasvam Comprehensive Mastery Certification</h3>
         <p style="color:var(--muted);font-size:0.9rem;line-height:1.6;max-width:560px;margin:0 auto 1.2rem">
           <strong>50 Questions · 60 Minutes · 5 Domains</strong><br>
           Dhātupāṭha Meaning (10) · Laṭ Conjugation (10) · Gaṇa/Pada/Iṭ (10) · Avyaya Nuances (10) · Prasthānatrayī &amp; Purāṇa Cloze (10).
           ${examStats.masteryBestPct !== null ? `<br><br><strong style="color:#6ee7b7">Personal Best: ${examStats.masteryBestPct}% (${examStats.masteryAttempts} attempt${examStats.masteryAttempts > 1 ? "s" : ""})</strong>` : ""}
         </p>
         <button type="button" class="ap-cta-btn" id="vs-start-grand">Begin 60-Minute Exam</button>
       </div>`
    );
    document.getElementById("vs-start-grand").onclick = () => {
      runTimedExam({
        title: "👑 Grand Mastery Exam (50 Questions)",
        durationSec: 3600,
        questions: shuffle(qs),
        mode: "mastery"
      });
    };
  }

  function formatClock(sec) {
    const m = Math.floor(Math.max(0, sec) / 60);
    const s = Math.max(0, sec) % 60;
    return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
  }

  function runTimedExam(cfg) {
    let idx = 0;
    let score = 0;
    let secLeft = cfg.durationSec;
    let answered = false;
    const domainScores = {};

    function finish(timedOut = false) {
      stopTimer();
      const pct = Math.round((score / cfg.questions.length) * 100);
      let rank = "Praveśa (Foundation)";
      let rec = "Start with the 300 Scriptural Core Dhātus (toggle 'Scriptural quotes only') and Time/Conjunction Avyayas.";
      if (pct >= 85) {
        rank = "Śāstrī (Mastery)";
        rec = "Strong command across Gaṇas and Śāstra usage! Focus on rare Curādi/Adādi roots and Pāṇinian clash notes.";
      } else if (pct >= 65) {
        rank = "Pravīṇa (Advanced)";
        rec = "Solid grasp of core meanings! Focus on Gaṇa/Pada/Iṭ drills and Day+1/Day+3 Error Log graduation.";
      } else if (pct >= 45) {
        rank = "Madhyama (Intermediate)";
        rec = "Good foundation in high-frequency roots! Practice non-Bhvādi Gaṇas (2, 3, 5, 7, 8, 9) and Avyayas.";
      }

      if (cfg.mode === "placement") {
        examStats.placementRank = rank;
        examStats.placementScore = pct;
      } else {
        examStats.masteryAttempts += 1;
        examStats.masteryBestPct = Math.max(examStats.masteryBestPct || 0, pct);
      }
      saveExamStats();

      const rows = Object.entries(domainScores)
        .map(([k, v]) => `<tr><td>${escapeHtml(k)}</td><td>${v.ok} / ${v.tot}</td><td>${Math.round((v.ok / v.tot) * 100)}%</td></tr>`)
        .join("");

      document.getElementById("vs-modal-title").textContent = `${cfg.title} — Results`;
      document.getElementById("vs-modal-body").innerHTML = `
        <div style="text-align:center;margin-bottom:1.1rem">
          <div style="font-size:2.2rem">${pct >= 75 ? "🏆" : "📜"}</div>
          <h3 style="color:var(--accent);margin:0.3rem 0">${timedOut ? "Time Expired · " : ""}${score} / ${cfg.questions.length} (${pct}%)</h3>
          <div style="font-size:1rem;font-weight:700;margin-bottom:0.4rem">Rank: ${escapeHtml(rank)}</div>
          <p style="color:var(--muted);font-size:0.86rem;max-width:540px;margin:0 auto">${escapeHtml(rec)}</p>
        </div>
        <table class="vs-table" style="margin-bottom:1rem">
          <thead><tr><th>Domain / Tier</th><th>Score</th><th>Accuracy</th></tr></thead>
          <tbody>${rows}</tbody>
        </table>
        <div style="text-align:center">
          <button type="button" class="ap-cta-btn" id="vs-exam-done">Close</button>
        </div>`;
      document.getElementById("vs-exam-done").onclick = closeVsModal;
    }

    function renderQ() {
      if (idx >= cfg.questions.length) { finish(false); return; }
      const q = cfg.questions[idx];
      answered = false;
      document.getElementById("vs-modal-title").innerHTML = `${cfg.title} <span class="vs-timer-pill" id="vs-clock" style="margin-left:0.6rem">⏱ ${formatClock(secLeft)}</span>`;
      const body = document.getElementById("vs-modal-body");
      body.innerHTML = `
        <div class="ap-exam-meta">
          <span>Question <strong>${idx + 1}</strong> / ${cfg.questions.length} · Score: <strong>${score}</strong></span>
          <span class="ap-q-badge" style="margin:0">${escapeHtml(q.tierName)}</span>
        </div>
        <div class="ap-q-box">
          <div class="ap-q-main">${q.prompt}</div>
          <div class="ap-q-sub">${q.sub}</div>
        </div>
        <div class="ap-opts" id="vs-ex-opts"></div>
        <div class="ap-feedback hidden" id="vs-ex-fb"></div>
        <div class="ap-modal-footer">
          <button type="button" class="ap-cta-btn hidden" id="vs-ex-next">${idx + 1 >= cfg.questions.length ? "Finish Exam →" : "Next Question →"}</button>
        </div>`;

      const optsWrap = document.getElementById("vs-ex-opts");
      const fb = document.getElementById("vs-ex-fb");
      const nextBtn = document.getElementById("vs-ex-next");

      q.opts.forEach((o) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "ap-opt-btn";
        btn.innerHTML = o.html;
        btn.onclick = () => {
          if (answered) return;
          answered = true;
          domainScores[q.tierName] = domainScores[q.tierName] || { ok: 0, tot: 0 };
          domainScores[q.tierName].tot += 1;
          optsWrap.querySelectorAll("button").forEach((b, i) => {
            b.disabled = true;
            if (q.opts[i].ok) b.classList.add("correct");
          });
          if (o.ok) {
            score += 1;
            domainScores[q.tierName].ok += 1;
            btn.classList.add("correct");
            fb.className = "ap-feedback ok";
            fb.innerHTML = `<strong>✓ Correct!</strong> ${q.exp}`;
          } else {
            btn.classList.add("wrong");
            fb.className = "ap-feedback bad";
            fb.innerHTML = `<strong>✗ Incorrect.</strong> ${q.exp}`;
          }
          fb.classList.remove("hidden");
          nextBtn.classList.remove("hidden");
        };
        optsWrap.appendChild(btn);
      });
      nextBtn.onclick = () => { idx++; renderQ(); };
    }

    openVsModal(cfg.title, "");
    renderQ();
    activeTimer = setInterval(() => {
      secLeft--;
      const cl = document.getElementById("vs-clock");
      if (cl) cl.textContent = `⏱ ${formatClock(secLeft)}`;
      if (secLeft <= 0) finish(true);
    }, 1000);
  }

  /* -------------------- 3. Śāstra Reading Comprehension & Word-by-Word Decoder -------------------- */
  function openReadingComp(selectedIdx = 0) {
    const p = RC_PASSAGES[selectedIdx] || RC_PASSAGES[0];
    let selectedWordIdx = 0;

    function renderRc() {
      const tabs = RC_PASSAGES.map((item, i) => {
        const done = examStats.rcCleared.includes(item.id);
        return `<button type="button" class="ap-tab-btn ${i === selectedIdx ? "active" : ""}" data-rc-i="${i}">${done ? "✓ " : ""}${escapeHtml(item.level.split("·")[0].trim())}: ${escapeHtml(item.title.split("—")[0].trim())}</button>`;
      }).join("");

      const cur = RC_PASSAGES[selectedIdx];
      const wChips = cur.words
        .map((w, wi) => `<button type="button" class="vs-word-chip sa ${wi === selectedWordIdx ? "active" : ""}" data-wi="${wi}">${escapeHtml(w.w)}</button>`)
        .join("");

      const wObj = cur.words[selectedWordIdx] || cur.words[0];
      const decoderHtml = `
        <div class="vs-decoder-card">
          <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.4rem">
            <div><strong class="sa" style="font-size:1.25rem;color:var(--accent)">${escapeHtml(wObj.w)}</strong> <span style="color:var(--muted)">(${escapeHtml(wObj.iast)})</span></div>
            <button type="button" class="vs-speak-btn" style="margin:0" id="vs-rc-speak-word">🔊 Pronounce Word</button>
          </div>
          <div style="margin-top:0.4rem"><strong>Root / Base:</strong> <span class="sa">${escapeHtml(wObj.root)}</span> · <strong>Form:</strong> ${escapeHtml(wObj.type)}</div>
          <div><strong>Meaning:</strong> ${escapeHtml(wObj.gloss)}</div>
        </div>`;

      const qHtml = cur.questions
        .map((q, qi) => `
          <div style="margin-bottom:0.95rem;padding:0.85rem;background:var(--surface-2);border:1px solid var(--border);border-radius:11px" data-rcq="${qi}">
            <div style="font-weight:700;margin-bottom:0.55rem;font-size:0.9rem">Q${qi + 1}. ${escapeHtml(q.q)}</div>
            <div class="ap-opts">
              ${q.opts.map((opt, oi) => `<button type="button" class="ap-opt-btn" data-rc-ans="${qi}:${oi}">${escapeHtml(opt)}</button>`).join("")}
            </div>
            <div class="ap-feedback hidden" id="vs-rc-fb-${qi}"></div>
          </div>`)
        .join("");

      openVsModal(
        `📖 Śāstra Reading Comprehension & Word-by-Word Decoder`,
        `<div class="ap-tabs">${tabs}</div>
         <div class="vs-rc-verse">
           <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem;margin-bottom:0.55rem">
             <span class="ap-q-badge" style="margin:0">${escapeHtml(cur.level)}</span>
             <button type="button" class="vs-speak-btn" style="margin:0" id="vs-rc-speak-all">🔊 Listen to Verse</button>
           </div>
           <div class="sa" style="font-size:1.22rem;font-weight:600;color:var(--text)">${escapeHtml(cur.verse_dev)}</div>
           <div style="font-size:0.86rem;color:var(--muted);margin-top:0.45rem;font-style:italic">${escapeHtml(cur.verse_iast)}</div>
           <div style="font-size:0.8rem;color:var(--accent);margin-top:0.4rem">${escapeHtml(cur.source)}</div>
           <details style="margin-top:0.65rem;font-size:0.86rem;color:var(--text)">
             <summary style="cursor:pointer;color:var(--accent);font-weight:600">Show Full English Translation</summary>
             <p style="margin:0.45rem 0 0;line-height:1.55">${escapeHtml(cur.translation)}</p>
           </details>
           <div style="font-size:0.76rem;color:var(--muted);margin-top:0.85rem;text-transform:uppercase;letter-spacing:0.04em">Click any word for Padaccheda &amp; Pāṇinian Root Decoding:</div>
           <div class="vs-rc-words">${wChips}</div>
         </div>
         ${decoderHtml}
         <div style="font-size:0.82rem;font-weight:700;color:var(--accent);margin-bottom:0.55rem;text-transform:uppercase">Comprehension Check</div>
         ${qHtml}`
      );

      document.querySelectorAll("[data-rc-i]").forEach((b) => {
        b.onclick = () => { selectedIdx = Number(b.dataset.rcI); selectedWordIdx = 0; renderRc(); };
      });
      document.querySelectorAll("[data-wi]").forEach((b) => {
        b.onclick = () => { selectedWordIdx = Number(b.dataset.wi); renderRc(); };
      });
      document.getElementById("vs-rc-speak-all").onclick = () => speakSanskrit(cur.verse_dev);
      document.getElementById("vs-rc-speak-word").onclick = () => speakSanskrit(wObj.w);

      let rightCount = 0;
      const answeredQs = new Set();
      document.querySelectorAll("[data-rc-ans]").forEach((b) => {
        b.onclick = () => {
          const [qiS, oiS] = b.dataset.rcAns.split(":");
          const qi = Number(qiS), oi = Number(oiS);
          if (answeredQs.has(qi)) return;
          answeredQs.add(qi);
          const qObj = cur.questions[qi];
          const wrap = b.closest("[data-rcq]");
          wrap.querySelectorAll("button").forEach((x, idxOpt) => {
            x.disabled = true;
            if (idxOpt === qObj.ans) x.classList.add("correct");
          });
          const fb = document.getElementById(`vs-rc-fb-${qi}`);
          if (oi === qObj.ans) {
            rightCount++;
            b.classList.add("correct");
            fb.className = "ap-feedback ok";
            fb.innerHTML = `<strong>✓ Correct!</strong> ${escapeHtml(qObj.exp)}`;
          } else {
            b.classList.add("wrong");
            fb.className = "ap-feedback bad";
            fb.innerHTML = `<strong>✗ Incorrect.</strong> ${escapeHtml(qObj.exp)}`;
          }
          fb.classList.remove("hidden");
          if (answeredQs.size === cur.questions.length && rightCount === cur.questions.length) {
            if (!examStats.rcCleared.includes(cur.id)) {
              examStats.rcCleared.push(cur.id);
              saveExamStats();
            }
          }
        };
      });
    }

    renderRc();
  }

  /* -------------------- 4. Mastery Inspector -------------------- */
  function openMasteryInspector(initialTab = "dhatu") {
    let tab = initialTab;
    let search = "";

    function render() {
      const apState = window.SastrasvamAP ? window.SastrasvamAP.getState() : null;
      const dhSrs = apState ? apState.decks.dhatu.srs : {};
      const avSrs = apState ? apState.decks.avyaya.srs : {};
      const dhErr = apState ? apState.decks.dhatu.errorLog : {};
      const avErr = apState ? apState.decks.avyaya.errorLog : {};

      const tabs = `
        <div class="ap-tabs">
          <button type="button" class="ap-tab-btn ${tab === "dhatu" ? "active" : ""}" data-mit="dhatu">10 Gaṇas Overview (${datasets.dhatu.length})</button>
          <button type="button" class="ap-tab-btn ${tab === "avyaya" ? "active" : ""}" data-mit="avyaya">6 Avyaya Categories (${datasets.avyaya.length})</button>
          <button type="button" class="ap-tab-btn ${tab === "cards" ? "active" : ""}" data-mit="cards">Card-Level Status Inspector</button>
        </div>`;

      let html = "";
      if (tab === "dhatu") {
        const cards = TEN_GANAS.map(([gNum, gName]) => {
          const g = Number(gNum);
          const items = datasets.dhatu.filter((c) => c.gana === g);
          const mastered = items.filter((c) => dhSrs[c.id] && dhSrs[c.id].reps >= 1 && dhSrs[c.id].lastGrade !== "again").length;
          const errs = items.filter((c) => dhErr[c.id] && dhErr[c.id].stage < 2).length;
          const pct = items.length ? Math.round((mastered / items.length) * 100) : 0;
          return `
            <div class="vs-mi-card">
              <div class="vs-mi-title">Gaṇa ${g} · ${escapeHtml(gName)}</div>
              <div class="vs-mi-sub">${mastered} / ${items.length} Mastered (${pct}%)${errs ? ` · <span style="color:#fca5a5">${errs} in Error Log</span>` : ""}</div>
              <div class="vs-mi-bar"><div class="vs-mi-fill" style="width:${pct}%"></div></div>
            </div>`;
        }).join("");
        html = `<div class="vs-mi-grid">${cards}</div>`;
      } else if (tab === "avyaya") {
        const catOrder = [
          ["time", "Time · कालवाचकाः"],
          ["place", "Place & Direction · स्थानदिग्वाचकाः"],
          ["manner", "Manner & Measure · रीतिपरिमाणवाचकाः"],
          ["conj", "Conjunctions & Prepositions · संयोजकोपपदाः"],
          ["neg_q", "Negation & Question · निषेधावधारणप्रश्नाः"],
          ["voc_rit", "Vocatives & Ritual · सम्बोधनविस्मयमन्त्राः"]
        ];
        const cards = catOrder.map(([k, lbl]) => {
          const items = datasets.avyaya.filter((c) => c.category === k);
          const mastered = items.filter((c) => avSrs[c.id] && avSrs[c.id].reps >= 1 && avSrs[c.id].lastGrade !== "again").length;
          const errs = items.filter((c) => avErr[c.id] && avErr[c.id].stage < 2).length;
          const pct = items.length ? Math.round((mastered / items.length) * 100) : 0;
          return `
            <div class="vs-mi-card">
              <div class="vs-mi-title">${escapeHtml(lbl)}</div>
              <div class="vs-mi-sub">${mastered} / ${items.length} Mastered (${pct}%)${errs ? ` · <span style="color:#fca5a5">${errs} in Error Log</span>` : ""}</div>
              <div class="vs-mi-bar"><div class="vs-mi-fill" style="width:${pct}%"></div></div>
            </div>`;
        }).join("");
        html = `<div class="vs-mi-grid">${cards}</div>`;
      } else {
        const allItems = [
          ...datasets.dhatu.map((c) => ({ deck: "Dhātu", id: c.id, word: c.dhatu, sub: `${c.gana}${c.pada} · ${c.lat_3sg}`, en: c.artha_en, srs: dhSrs[c.id], err: dhErr[c.id] })),
          ...datasets.avyaya.map((c) => ({ deck: "Avyaya", id: c.id, word: c.avyaya, sub: c.iast, en: c.artha_en, srs: avSrs[c.id], err: avErr[c.id] }))
        ];
        const q = search.trim().toLowerCase();
        const filtered = allItems
          .filter((x) => !q || `${x.word} ${x.sub} ${x.en} ${x.deck}`.toLowerCase().includes(q) || devToIast(x.word).includes(q))
          .slice(0, 60);
        const rows = filtered.map((x) => {
          const status = x.err && x.err.leech ? "⚠ Leech" : x.err && x.err.stage < 2 ? "🔴 Error Log" : x.srs && x.srs.reps >= 1 ? `✓ SM-2 (${x.srs.interval}d)` : "New";
          return `<tr>
            <td>${x.deck}</td>
            <td class="sa" style="font-weight:700;color:var(--accent)">${escapeHtml(x.word)}</td>
            <td>${escapeHtml(x.sub)}</td>
            <td>${escapeHtml(x.en.slice(0, 55))}</td>
            <td>${status}</td>
          </tr>`;
        }).join("");

        html = `
          <input type="search" id="vs-mi-search" class="avy-search" style="width:100%;margin-bottom:0.85rem" value="${escapeHtml(search)}" placeholder="Search any Dhātu or Avyaya (Devanāgarī, IAST, or English)..." />
          <table class="vs-table">
            <thead><tr><th>Deck</th><th>Entry</th><th>Info</th><th>Meaning</th><th>Status</th></tr></thead>
            <tbody>${rows}</tbody>
          </table>`;
      }

      openVsModal("📊 Mastery Inspector", tabs + html);
      document.querySelectorAll("[data-mit]").forEach((b) => {
        b.onclick = () => { tab = b.dataset.mit; render(); };
      });
      const inp = document.getElementById("vs-mi-search");
      if (inp) {
        inp.focus();
        inp.setSelectionRange(inp.value.length, inp.value.length);
        inp.oninput = (e) => { search = e.target.value; render(); };
      }
    }
    render();
  }

  /* -------------------- 5. Interactive Varṇamālā, Māheśvara Sūtras & 10-Gaṇa Guide -------------------- */
  function openGrammarGuide(initialTab = "sutras") {
    let tab = initialTab;

    function render() {
      const tabs = `
        <div class="ap-tabs">
          <button type="button" class="ap-tab-btn ${tab === "sutras" ? "active" : ""}" data-gt="sutras">14 Māheśvara Sūtras</button>
          <button type="button" class="ap-tab-btn ${tab === "varna" ? "active" : ""}" data-gt="varna">Varṇamālā (Audio)</button>
          <button type="button" class="ap-tab-btn ${tab === "ganas" ? "active" : ""}" data-gt="ganas">10 Gaṇas &amp; Vikaraṇas</button>
          <button type="button" class="ap-tab-btn ${tab === "it" ? "active" : ""}" data-gt="it">Pāṇinian It-Markers</button>
        </div>`;

      let html = "";
      if (tab === "sutras") {
        html = `
          <p style="font-size:0.84rem;color:var(--muted);margin-top:0">Click any Śiva Sūtra to hear its pronunciation. Pratyāhāras: <strong>अच्</strong> (vowels 1–4), <strong>हल्</strong> (consonants 5–14), <strong>इक्</strong> (i, u, ṛ, ḷ), <strong>यण्</strong> (y, v, r, l).</p>
          <div class="vs-sutra-grid">
            ${MAHESVARA_SUTRAS.map(([n, dev, iast, desc]) => `
              <div class="vs-sutra-card" data-say="${escapeHtml(dev)}">
                <div class="vs-sutra-num">Sūtra ${n}</div>
                <div class="vs-sutra-txt sa">${dev}</div>
                <div class="vs-sutra-iast">${iast}</div>
                <div style="font-size:0.73rem;color:var(--muted);margin-top:0.25rem">${escapeHtml(desc)}</div>
              </div>`).join("")}
          </div>`;
      } else if (tab === "varna") {
        html = `
          <p style="font-size:0.84rem;color:var(--muted);margin-top:0">Click any Sanskrit akṣara to hear it pronounced.</p>
          ${VARNAMALA_GROUPS.map((g) => `
            <div style="font-size:0.84rem;font-weight:700;color:var(--accent);margin:0.75rem 0 0.45rem">${escapeHtml(g.title)}</div>
            <div class="vs-varna-grid">
              ${g.items.map(([dev, iast]) => `
                <div class="vs-varna-cell" data-say="${escapeHtml(dev)}">
                  <div class="vs-varna-dev sa">${dev}</div>
                  <div class="vs-varna-iast">${iast}</div>
                </div>`).join("")}
            </div>`).join("")}`;
      } else if (tab === "ganas") {
        html = `
          <table class="vs-table">
            <thead><tr><th>#</th><th>Gaṇa</th><th>Head Dhātu</th><th>Vikaraṇa</th><th>Key Rule</th></tr></thead>
            <tbody>
              ${TEN_GANAS.map(([n, g, h, v, r]) => `<tr><td>${n}</td><td class="sa">${g}</td><td class="sa">${h}</td><td class="sa">${v}</td><td>${escapeHtml(r)}</td></tr>`).join("")}
            </tbody>
          </table>`;
      } else {
        html = `
          <table class="vs-table">
            <thead><tr><th>Anubandha (It)</th><th>Pāṇinian Grammatical Effect</th></tr></thead>
            <tbody>
              ${IT_MARKERS.map(([m, d]) => `<tr><td class="sa" style="font-size:1.1rem;font-weight:700;color:var(--accent)">${m}</td><td>${escapeHtml(d)}</td></tr>`).join("")}
            </tbody>
          </table>`;
      }

      openVsModal("🔤 Sanskrit Script, Māheśvara Sūtra & Gaṇa Guide", tabs + html);
      document.querySelectorAll("[data-gt]").forEach((b) => { b.onclick = () => { tab = b.dataset.gt; render(); }; });
      document.querySelectorAll("[data-say]").forEach((el) => { el.onclick = () => speakSanskrit(el.dataset.say); });
    }
    render();
  }

  /* -------------------- 6. Settings, Shortcuts & Offline Status Drawer -------------------- */
  function openSettingsModal() {
    const swStatus = "serviceWorker" in navigator ? "Active (Offline Ready)" : "Unavailable";
    openVsModal(
      "⚙ Settings, Audio & Shortcuts",
      `<div class="vs-setting-row">
         <div><div class="vs-setting-label">Editorial Theme</div><div class="vs-setting-desc">Switch between Midnight Gold (Dark) and Warm Ivory &amp; Indigo (Light).</div></div>
         <button type="button" class="vs-btn" id="vs-set-theme">${prefs.theme === "dark" ? "Switch to Warm Ivory Light" : "Switch to Midnight Dark"}</button>
       </div>
       <div class="vs-setting-row">
         <div><div class="vs-setting-label">3-Way Script Display Mode</div><div class="vs-setting-desc">Control Devanāgarī vs. IAST visibility across flashcards.</div></div>
         <select id="vs-set-script" class="avy-select">
           <option value="both" ${prefs.scriptMode === "both" ? "selected" : ""}>Both (Devanāgarī + IAST)</option>
           <option value="script" ${prefs.scriptMode === "script" ? "selected" : ""}>Script Only (Pure Devanāgarī)</option>
           <option value="iast" ${prefs.scriptMode === "iast" ? "selected" : ""}>Transliteration Only (IAST)</option>
         </select>
       </div>
       <div class="vs-setting-row">
         <div><div class="vs-setting-label">Audio Narration Speed</div><div class="vs-setting-desc">Web Speech pronunciation pace for Dhātus, Avyayas, and Śāstra verses.</div></div>
         <select id="vs-set-rate" class="avy-select">
           <option value="0.75" ${prefs.audioRate === 0.75 ? "selected" : ""}>0.75× (Slow / Chanting)</option>
           <option value="0.95" ${prefs.audioRate === 0.95 ? "selected" : ""}>1.0× (Natural)</option>
           <option value="1.15" ${prefs.audioRate === 1.15 ? "selected" : ""}>1.15× (Brisk)</option>
         </select>
       </div>
       <div class="vs-setting-row">
         <div><div class="vs-setting-label">Auto-Pronounce on Card Flip</div><div class="vs-setting-desc">Automatically speak the Sanskrit root or Avyaya when revealed.</div></div>
         <label class="avy-check"><input type="checkbox" id="vs-set-autospeak" ${prefs.autoSpeak ? "checked" : ""} /> Enabled</label>
       </div>
       <div class="vs-setting-row">
         <div><div class="vs-setting-label">Typography Scale</div><div class="vs-setting-desc">Adjust reading size across cards and Śāstra passages.</div></div>
         <select id="vs-set-font" class="avy-select">
           <option value="sm" ${prefs.fontScale === "sm" ? "selected" : ""}>Compact</option>
           <option value="md" ${prefs.fontScale === "md" ? "selected" : ""}>Standard</option>
           <option value="lg" ${prefs.fontScale === "lg" ? "selected" : ""}>Large Editorial</option>
         </select>
       </div>
       <div class="vs-setting-row">
         <div><div class="vs-setting-label">Offline PWA Cache</div><div class="vs-setting-desc">Datasets (1,138 Dhātus + 358 Avyayas) cached locally for offline study.</div></div>
         <span class="ap-pill alert-ok">${swStatus}</span>
       </div>
       <div style="margin-top:1rem">
         <div style="font-size:0.82rem;font-weight:700;color:var(--accent);margin-bottom:0.45rem">KEYBOARD SHORTCUTS</div>
         <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(195px,1fr));gap:0.4rem;font-size:0.8rem;color:var(--muted)">
           <div><strong>Space</strong> — Flip flashcard</div>
           <div><strong>1 / 2 / 3 / 4</strong> — Again / Hard / Good / Easy</div>
           <div><strong>← / →</strong> — Prev / Next card</div>
           <div><strong>S</strong> — Pronounce current card</div>
           <div><strong>T</strong> — Toggle Light / Dark theme</div>
           <div><strong>Esc</strong> — Close active modal</div>
         </div>
       </div>`
    );

    document.getElementById("vs-set-theme").onclick = () => {
      prefs.theme = prefs.theme === "dark" ? "light" : "dark";
      savePrefs();
      openSettingsModal();
    };
    document.getElementById("vs-set-script").onchange = (e) => { prefs.scriptMode = e.target.value; savePrefs(); syncDynamicIast(); };
    document.getElementById("vs-set-rate").onchange = (e) => { prefs.audioRate = Number(e.target.value); savePrefs(); };
    document.getElementById("vs-set-autospeak").onchange = (e) => { prefs.autoSpeak = e.target.checked; savePrefs(); };
    document.getElementById("vs-set-font").onchange = (e) => { prefs.fontScale = e.target.value; savePrefs(); };
  }

  /* -------------------- UI Injection (Logo, Utility Bar, Audio & IAST Sync) -------------------- */
  function injectBrandLogo() {
    if (document.querySelector(".vs-brand-logo")) return;
    const header = document.querySelector("header");
    if (!header) return;
    const brandEl = header.querySelector(".brand, .logo, h1, a") || header.firstElementChild;
    if (!brandEl) return;
    const img = document.createElement("img");
    img.src = "/favicon.svg";
    img.alt = "Śāstrasvam emblem";
    img.className = "vs-brand-logo";
    brandEl.classList.add("vs-brand-wrap");
    brandEl.insertBefore(img, brandEl.firstChild);
  }

  function injectUtilityBar() {
    const root = document.getElementById("vs-utility-root");
    if (!root || document.getElementById("vs-utility-bar")) return;
    root.innerHTML = `
      <div class="vs-utility-bar" id="vs-utility-bar">
        <div class="vs-util-group">
          <div class="vs-seg" title="3-Way Script Display Mode">
            <button type="button" class="vs-seg-btn" data-sm="both">Both</button>
            <button type="button" class="vs-seg-btn" data-sm="script">देवनागरी</button>
            <button type="button" class="vs-seg-btn" data-sm="iast">IAST</button>
          </div>
          <button type="button" class="vs-btn" id="vs-btn-theme">☀ Light</button>
        </div>
        <div class="vs-util-group">
          <button type="button" class="vs-btn" id="vs-btn-place">🎯 Placement</button>
          <button type="button" class="vs-btn" id="vs-btn-rc">📖 Śāstra RC</button>
          <button type="button" class="vs-btn" id="vs-btn-guide">🔤 Sūtras &amp; Gaṇas</button>
          <button type="button" class="vs-btn" id="vs-btn-mi">📊 Inspector</button>
          <button type="button" class="vs-btn vs-btn-gold" id="vs-btn-mastery" title="60-Minute Comprehensive Mastery Exam">👑 Mastery Exam</button>
          <button type="button" class="vs-btn" id="vs-btn-settings" title="Settings & Shortcuts">⚙</button>
        </div>
      </div>`;

    document.querySelectorAll(".vs-seg-btn").forEach((b) => {
      b.onclick = () => { prefs.scriptMode = b.dataset.sm; savePrefs(); syncDynamicIast(); };
    });
    document.getElementById("vs-btn-theme").onclick = () => {
      prefs.theme = prefs.theme === "dark" ? "light" : "dark";
      savePrefs();
    };
    document.getElementById("vs-btn-place").onclick = openPlacementExam;
    document.getElementById("vs-btn-rc").onclick = () => openReadingComp(0);
    document.getElementById("vs-btn-guide").onclick = () => openGrammarGuide("sutras");
    document.getElementById("vs-btn-mi").onclick = () => openMasteryInspector("dhatu");
    document.getElementById("vs-btn-mastery").onclick = openGrandMasteryExam;
    document.getElementById("vs-btn-settings").onclick = openSettingsModal;
    applyPrefs();
  }

  function syncDynamicIast() {
    // 1. Dhātu Front: add dynamic IAST subtitle + Audio button
    const dhFront = document.getElementById("card-front");
    const dhFrontWord = document.getElementById("front-dhatu") || dhFront?.querySelector(".dhatu-main, .front-word, h1, h2");
    if (dhFront && dhFrontWord) {
      dhFrontWord.classList.add("vs-hide-in-iast");
      const devTxt = (dhFrontWord.textContent || "").trim();
      let sub = document.getElementById("vs-dh-front-iast");
      if (!sub) {
        sub = document.createElement("div");
        sub.id = "vs-dh-front-iast";
        sub.className = "vs-iast-sub";
        dhFrontWord.insertAdjacentElement("afterend", sub);
      }
      sub.textContent = devToIast(devTxt);

      let spk = document.getElementById("vs-dh-front-speak");
      if (!spk) {
        spk = document.createElement("button");
        spk.type = "button";
        spk.id = "vs-dh-front-speak";
        spk.className = "vs-speak-btn";
        spk.textContent = "🔊 Listen";
        sub.insertAdjacentElement("afterend", spk);
      }
      spk.onclick = (e) => { e.stopPropagation(); speakSanskrit(dhFrontWord.textContent); };
    }

    // 2. Dhātu Back: add audio button beside back-dhatu
    const dhBackWord = document.getElementById("back-dhatu");
    if (dhBackWord) {
      let spkB = document.getElementById("vs-dh-back-speak");
      if (!spkB) {
        spkB = document.createElement("button");
        spkB.type = "button";
        spkB.id = "vs-dh-back-speak";
        spkB.className = "vs-speak-btn";
        spkB.style.margin = "0 0 0 0.5rem";
        spkB.textContent = "🔊";
        dhBackWord.insertAdjacentElement("afterend", spkB);
      }
      spkB.onclick = (e) => { e.stopPropagation(); speakSanskrit(dhBackWord.textContent); };
    }

    // 3. Avyaya Front & Back: add audio buttons + IAST mode class
    const avFrontWord = document.getElementById("avy-front-word");
    const avFrontIast = document.getElementById("avy-front-iast");
    if (avFrontWord && avFrontIast) {
      avFrontWord.classList.add("vs-hide-in-iast");
      let spkA = document.getElementById("vs-av-front-speak");
      if (!spkA) {
        spkA = document.createElement("button");
        spkA.type = "button";
        spkA.id = "vs-av-front-speak";
        spkA.className = "vs-speak-btn";
        spkA.textContent = "🔊 Listen";
        avFrontIast.insertAdjacentElement("afterend", spkA);
      }
      spkA.onclick = (e) => { e.stopPropagation(); speakSanskrit(avFrontWord.textContent); };
    }

    const avBackWord = document.getElementById("avy-back-word");
    if (avBackWord) {
      let spkAB = document.getElementById("vs-av-back-speak");
      if (!spkAB) {
        spkAB = document.createElement("button");
        spkAB.type = "button";
        spkAB.id = "vs-av-back-speak";
        spkAB.className = "vs-speak-btn";
        spkAB.style.margin = "0 0 0 0.45rem";
        spkAB.textContent = "🔊";
        avBackWord.insertAdjacentElement("afterend", spkAB);
      }
      spkAB.onclick = (e) => { e.stopPropagation(); speakSanskrit(avBackWord.textContent); };
    }
  }

  function attachWatchers() {
    ["card-front", "card-back", "avy-card-front", "avy-card-back"].forEach((id) => {
      const node = document.getElementById(id);
      if (!node) return;
      const obs = new MutationObserver(() => {
        syncDynamicIast();
        if (prefs.autoSpeak && (id === "card-back" || id === "avy-card-back") && !node.classList.contains("hidden")) {
          const w = document.getElementById(id === "card-back" ? "back-dhatu" : "avy-back-word");
          if (w) speakSanskrit(w.textContent);
        }
      });
      obs.observe(node, { attributes: true, childList: true, subtree: true, characterData: true });
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") { closeVsModal(); return; }
      if (document.activeElement && ["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName)) return;
      if (e.key.toLowerCase() === "t" && !e.ctrlKey && !e.metaKey) {
        prefs.theme = prefs.theme === "dark" ? "light" : "dark";
        savePrefs();
      } else if (e.key.toLowerCase() === "s" && !e.ctrlKey && !e.metaKey) {
        const avyOpen = !document.getElementById("section-avyaya")?.classList.contains("hidden");
        const elW = document.getElementById(avyOpen ? "avy-front-word" : "front-dhatu") || document.getElementById("back-dhatu");
        if (elW) speakSanskrit(elW.textContent);
      }
    });
  }

  function registerOfflineSw() {
    if ("serviceWorker" in navigator) {
      window.addEventListener("load", () => {
        navigator.serviceWorker.register("/sw.js").catch(() => {});
      });
    }
  }

  async function init() {
    applyPrefs();
    injectBrandLogo();
    injectUtilityBar();
    ensureSuiteModal();
    registerOfflineSw();

    try {
      const [dRes, aRes] = await Promise.all([
        fetch("/data/dhatus.json").then((r) => (r.ok ? r.json() : [])),
        fetch("/data/avyayas.json").then((r) => (r.ok ? r.json() : []))
      ]);
      datasets.dhatu = Array.isArray(dRes) ? dRes : [];
      datasets.avyaya = Array.isArray(aRes) ? aRes : [];
    } catch (_) {}

    syncDynamicIast();
    attachWatchers();
    setTimeout(syncDynamicIast, 400);
  }

  window.SastrasvamSuite = {
    openPlacementExam,
    openGrandMasteryExam,
    openReadingComp,
    openMasteryInspector,
    openGrammarGuide,
    openSettingsModal,
    speakSanskrit,
    devToIast
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();"""


def locate_repo_root() -> Path:
    candidates = [
        Path.cwd(),
        Path(__file__).resolve().parent,
        Path(r"C:\sastrasvam"),
    ]
    for c in candidates:
        if (c / "index.html").exists() and (c / "styles.css").exists() and (c / "app.js").exists():
            return c
    raise SystemExit(
        "ERROR: Could not find index.html, styles.css, and app.js.\n"
        "Place this file inside C:\\sastrasvam and run: py .\\upgrade_vakyatra_parity.py"
    )


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = p.read_text(encoding="utf-8-sig")
    changed = False

    # 1. Head links: Favicon, Manifest, Theme-Color, Editorial Fonts
    head_block = """  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="manifest" href="/manifest.json" />
  <meta name="theme-color" content="#e0a952" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Serif+Devanagari:wght@400;600;700&display=swap" rel="stylesheet" />"""

    if 'href="/favicon.svg"' not in html:
        if "</head>" not in html:
            raise SystemExit("index.html: could not locate </head>")
        html = html.replace("</head>", head_block + "\n</head>", 1)
        changed = True

    # 2. Inject #vs-utility-root at top of <main> (right before #ap-hud-root or first child)
    if 'id="vs-utility-root"' not in html:
        if '<div id="ap-hud-root"></div>' in html:
            html = html.replace(
                '<div id="ap-hud-root"></div>',
                '<div id="vs-utility-root"></div>\n    <div id="ap-hud-root"></div>',
                1,
            )
        else:
            new_html, n = re.subn(r'(<main[^>]*>)', r'\1\n    <div id="vs-utility-root"></div>', html, count=1)
            if n == 0:
                raise SystemExit("index.html: could not locate <main>")
            html = new_html
        changed = True

    # 3. Load /vakyatra_suite.js at end of body
    if "/vakyatra_suite.js" not in html:
        if '<script src="/anti_procrastination.js"></script>' in html:
            html = html.replace(
                '<script src="/anti_procrastination.js"></script>',
                '<script src="/anti_procrastination.js"></script>\n  <script src="/vakyatra_suite.js"></script>',
                1,
            )
        elif '<script src="/avyaya.js"></script>' in html:
            html = html.replace(
                '<script src="/avyaya.js"></script>',
                '<script src="/avyaya.js"></script>\n  <script src="/vakyatra_suite.js"></script>',
                1,
            )
        else:
            html = html.replace("</body>", '  <script src="/vakyatra_suite.js"></script>\n</body>', 1)
        changed = True

    if changed:
        p.write_text(html, encoding="utf-8")
        print("index.html: patched (favicon, manifest, editorial font, #vs-utility-root, /vakyatra_suite.js)")
    else:
        print("index.html: already patched")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    css = p.read_text(encoding="utf-8-sig")
    marker = "/* ==================== VakYatra Feature Parity Suite ==================== */"
    if marker in css:
        idx = css.index(marker)
        css = css[:idx].rstrip() + "\n\n" + VS_CSS.strip() + "\n"
        p.write_text(css, encoding="utf-8")
        print("styles.css: refreshed VakYatra Parity Suite styles")
    else:
        p.write_text(css.rstrip() + "\n\n" + VS_CSS.strip() + "\n", encoding="utf-8")
        print("styles.css: appended VakYatra Parity Suite styles")


def patch_app_js(root: Path) -> None:
    """Keep #vs-utility-root persistent across SPA route changes."""
    p = root / "app.js"
    js = p.read_text(encoding="utf-8-sig")
    if ":not(#vs-utility-root)" in js:
        print("app.js: already excludes #vs-utility-root in router")
        return

    patterns = [
        'main > *:not(#section-placeholder):not(#section-avyaya):not(#ap-hud-root)',
        'main > *:not(#section-placeholder):not(#section-avyaya)',
        'main > *:not(#section-placeholder)',
    ]
    for pat in patterns:
        if pat in js:
            js = js.replace(pat, pat + ':not(#vs-utility-root)', 1)
            p.write_text(js, encoding="utf-8")
            print("app.js: updated router selector to keep #vs-utility-root persistent")
            return
    print("app.js: router selector not found (utility bar will still render)")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")

    (root / "favicon.svg").write_text(FAVICON_SVG.strip() + "\n", encoding="utf-8")
    print("favicon.svg: created (custom Śāstrasvam gold-indigo emblem)")

    (root / "manifest.json").write_text(MANIFEST_JSON.strip() + "\n", encoding="utf-8")
    print("manifest.json: created (PWA metadata)")

    (root / "sw.js").write_text(SW_JS.strip() + "\n", encoding="utf-8")
    print("sw.js: created (offline caching service worker)")

    suite_js = root / "vakyatra_suite.js"
    suite_js.write_text(VS_JS.strip() + "\n", encoding="utf-8")
    print(f"vakyatra_suite.js: wrote {suite_js.stat().st_size:,} bytes")

    patch_index_html(root)
    patch_styles_css(root)
    patch_app_js(root)

    print("\n=== VakYatra Feature Parity Suite Installed ===")
    print("Included  : Logo + Favicon, Warm Ivory Light / Dark Theme, 3-Way Script Mode,")
    print("            Sanskrit Audio Engine, Timed 15-Q Placement Exam, Curated Śāstra RC")
    print("            (5 passages + Word-by-Word Decoder), Gold-Border 60-Min Mastery Exam,")
    print("            Mastery Inspector, Māheśvara Sūtra / Varṇamālā / 10-Gaṇa Guide,")
    print("            Offline PWA Caching & Settings/Shortcuts Drawer.")
    print("Excluded  : AI Chatbot & Account Login (100% static & zero-cost).")
    print("\nRun next to deploy live:")
    print("  git add .")
    print('  git commit -m "Add VakYatra feature parity suite (logo, themes, audio, placement, RC, mastery exam, guide, PWA)"')
    print("  git push")


if __name__ == "__main__":
    main()
