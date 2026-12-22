#!/usr/bin/env python3
r"""
Śāstrasvam — Enlightening Homepage & Branding Installer (/)
===========================================================
Adds a luminous, VakYatra-style learning hub & editorial product homepage at `/`
while keeping all 6 study modules (`/dhatu`, `/tin`, `/sup`, `/krt`, `/taddhita`,
`/avyaya`) instant and distraction-free:

  • Luminous Editorial Hero with `सा विद्या या विमुक्तये` epigraph, smart CTA
    ("Continue Study Sanctuary" or "Enter the Study Sanctuary"), Placement &
    Śāstra Reading Lab launchers, Midnight Gold / Warm Ivory theme toggle, and
    an interactive "Tap to Illuminate" Live Sanskrit Flashcard preview (4 sample
    cards with flip + 🔊 audio + underlined Śāstra verses).
  • 4-Metric Proof Strip (1,800 SM-2 Cards · 1,142 Dhātus · 10 Lakāras & 20 Sup
    Paradigms · Live Overall Mastery %).
  • VakYatra-Style 6-Module Sanctuary Hub with live mastery bars for Dhātus, Tiṅ,
    Sup, Kṛt, Taddhita & Avyayas + quick-launch pills for Ctrl+K Search, Sūtras &
    Gaṇas Guide, 60-Min Grand Mastery Exam, Mastery Inspector & VakYatra ↗.
  • 6-Card Feature Bento Grid, 3-Step Daily Rhythm, purely uplifting 4-Card
    Transformation Elevation Grid (zero negative/fear marketing), 4 Seeker
    Personas, Interactive FAQ Accordion, and Radiant Closing CTA (`तमसो मा
    ज्योतिर्गमय`) + Footer.
  • Clean SPA Routing: `/` opens the Homepage; clicking `.brand` or `Home` tab
    returns to `/`; top-right Mastery pill displays combined mastery across all
    1,800 cards on `/` and per-deck mastery inside every study module.

Safe, backward-compatible, and 100% idempotent.

Usage (inside C:\sastrasvam):
  py .\add_sastrasvam_homepage.py
"""

from __future__ import annotations

import re
from pathlib import Path

HOMEPAGE_JS = r"""/* =========================================================================
 * Śāstrasvam (शास्त्रस्वम्) — Luminous Homepage & Sanctuary Hub (/)
 * ========================================================================= */
(function () {
  const SAMPLE_CARDS = [
    {
      badge: "Gaṇa 1 · Bhvādi · P · Seṭ · Udātta",
      dev: "भू",
      iast: "bhū",
      lat: "भवति (bhavati)",
      arthaSa: "सत्तायाम्",
      arthaEn: "to be, become, exist, arise",
      quoteHtml: "यदा यदा हि धर्मस्य ग्लानि<u>र्भवति</u> भारत।",
      source: "Itihāsa · Śrīmad Bhagavad Gītā 4.7",
      trans: "Whenever a decline of Dharma arises (bhavati), O Bhārata...",
      target: "dhatu",
    },
    {
      badge: "Gaṇa 8 · Tanādi · U · Aniṭ · Svarita",
      dev: "डुकृञ्",
      iast: "[ḍu]kṛ[ñ]",
      lat: "करोति / कुरुते",
      arthaSa: "करणे",
      arthaEn: "to do, make, perform, offer",
      quoteHtml: "योगस्थः <u>कुरु</u> कर्माणि सङ्गं त्यक्त्वा धनञ्जय।",
      source: "Itihāsa · Śrīmad Bhagavad Gītā 2.48",
      trans: "Steadfast in Yoga, perform (kuru — Loṭ 2sg) your actions, O Dhanañjaya.",
      target: "tin",
    },
    {
      badge: "Avyaya · Auspicious Beginning · Pāṇini 1.1.37",
      dev: "अथ",
      iast: "atha",
      lat: "अव्ययम् (Indeclinable)",
      arthaSa: "मङ्गलानन्तरारम्भप्रश्नकार्त्स्न्येष्वथो अथ",
      arthaEn: "now, auspiciously thereupon, next in inquiry",
      quoteHtml: "<u>अथातो</u> ब्रह्मजिज्ञासा।",
      source: "Darśana · Brahma Sūtra 1.1.1",
      trans: "Now, therefore (atha + ataḥ), begins the contemplative inquiry into Brahman.",
      target: "avyaya",
    },
    {
      badge: "Taddhita · Bhāva Pratyaya · Pāṇini 5.1.119",
      dev: "समत्वम्",
      iast: "samatvam (sama + tva)",
      lat: "नपुंसकलिङ्गम् (Abstract Noun)",
      arthaSa: "तस्य भावस्त्वतलौ",
      arthaEn: "equanimity, serene evenness of mind",
      quoteHtml: "सिद्ध्यसिद्ध्योः समो भूत्वा <u>समत्वं</u> योग उच्यते।",
      source: "Itihāsa · Śrīmad Bhagavad Gītā 2.48",
      trans: "Balanced in success and failure — equanimity (samatvam) is called Yoga.",
      target: "taddhita",
    },
  ];

  const MODULES = [
    {
      slug: "dhatu",
      sa: "धातवः",
      title: "Dhātupāṭha Roots",
      count: 1142,
      tag: "10 Gaṇas · Svara · Iṭ",
      desc: "All 1,142 Pāṇinian verbal roots with bracketed it-markers, Laṭ forms, Karma/Iṭ/Svara metadata, and scriptural citations.",
      icon: "🌱",
    },
    {
      slug: "tin",
      sa: "तिङ्प्रत्ययाः",
      title: "Tiṅ Conjugation",
      count: 65,
      tag: "All 10 Lakāras · 18 Verbs",
      desc: "Interactive 10-Lakāra conjugation tables across all 10 Gaṇas, 18 Tiṅ endings, secondary stems (Ṇic/San/Yaṅ) & slot drills.",
      icon: "🔥",
    },
    {
      slug: "sup",
      sa: "सुप्प्रत्ययाः",
      title: "Sup Declension",
      count: 65,
      tag: "20 Stems · 7 Vibhaktis",
      desc: "Complete Ajanta, Halanta & Sarvanāma declension tables, 21 Sup endings, Kāraka sūtras & Upapada Vibhakti mastery.",
      icon: "🏛️",
    },
    {
      slug: "krt",
      sa: "कृदन्ताः",
      title: "Kṛt & 22 Upasargas",
      count: 85,
      tag: "4 Tenses · 20×8 Matrix",
      desc: "Present, Past, Future & General Kṛdantas, all 4 Siddhānta Kaumudī Prakaraṇas (Kṛtya, Pūrva, Uṇādi, Uttara) & 22 Upasargas.",
      icon: "🌿",
    },
    {
      slug: "taddhita",
      sa: "तद्धिताः",
      title: "Taddhita Derivatives",
      count: 85,
      tag: "12 SK Prakaraṇas · 40 Drills",
      desc: "All 12 Siddhānta Kaumudī divisions — Apatya, Gotra, Samūha, Cāturarthika, Bhāva, Matvarthīya, Svārthika & Samāsānta.",
      icon: "✨",
    },
    {
      slug: "avyaya",
      sa: "अव्ययानि",
      title: "Avyaya Indeclinables",
      count: 358,
      tag: "6 Semantic Realms",
      desc: "358 invariant Sanskrit particles, conjunctions, adverbs & sacred interjections anchored in Upaniṣadic and Epic verses.",
      icon: "🕊️",
    },
  ];

  const FAQS = [
    {
      q: "Is Śāstrasvam completely free and private?",
      a: "Yes. Every single module — all 1,800 flashcards, all 10 Lakāra tables, 20 declension paradigms, Śāstra Reading Comprehension, and all timed exams — is 100% free with zero ads, zero paywalls, and zero tracking. Your progress lives locally in your browser and works offline as a PWA.",
    },
    {
      q: "How does the 1× Easy / 2× Good mastery system work?",
      a: "To keep mastery genuine and effortless, a card becomes Mastered when you rate it Easy once (1×) or Good twice (2×). Rating a card Again or Hard resets its streak to 0/2 and guides it through a gentle 2× Recovery and Day+1 / Day+3 review cycle so it settles firmly into long-term memory.",
    },
    {
      q: "Do already-mastered cards count toward the 15-question Checkpoint Exam?",
      a: "No — only new or unmastered cards count toward your 10-card checkpoint cycle. Reviewing already-mastered cards updates their SM-2 schedule quietly without triggering extra checkpoints.",
    },
    {
      q: "What happens if I close a test or refresh the page halfway through?",
      a: "Every exam and review session — Checkpoint, Milestone, Recovery, Error Log, Placement, Grand Mastery, and Reading Comprehension — saves automatically after every single answer. Reopening or refreshing resumes right on the exact question with your score, hearts, and timer preserved.",
    },
    {
      q: "Do I need to read Devanāgarī fluently before starting?",
      a: "Not at all. Every flashcard, table, and verse supports 3-way script display (Devanāgarī + IAST, pure Devanāgarī, or IAST) alongside one-tap Sanskrit pronunciation audio so you can transition into Devanāgarī naturally at your own pace.",
    },
    {
      q: "How does Śāstrasvam complement VakYatra?",
      a: "VakYatra builds broad vocabulary and reading fluency across Indian languages, while Śāstrasvam is your dedicated Pāṇinian Vyākaraṇa sanctuary — illuminating the verbal roots (Dhātus), conjugations (Tiṅ), declensions (Sup), derivations (Kṛt & Taddhita), and indeclinables (Avyayas) that power classical Sanskrit literature.",
    },
  ];

  let demoIdx = 0;
  let demoFlipped = false;

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function goTo(slug) {
    if (typeof window.navigateSection === "function") {
      window.navigateSection(slug, true);
      window.scrollTo({ top: 0, behavior: "smooth" });
    } else {
      const btn = document.querySelector(`.nav-tab[data-section="${slug}"]`);
      if (btn) btn.click();
    }
  }

  function getDeckMastered(slug) {
    try {
      const ap = window.SastrasvamAP;
      if (ap && typeof ap.getMasteredCount === "function") {
        return ap.getMasteredCount(slug);
      }
      const st = ap && ap.getState ? ap.getState() : null;
      const srs = st?.decks?.[slug]?.srs || {};
      return Object.values(srs).filter((r) => (ap?.isCardMastered ? ap.isCardMastered(r) : !!r?.mastered)).length;
    } catch (_) {
      return 0;
    }
  }

  function getTotalProgress() {
    let mastered = 0;
    let total = 0;
    let bestResumeSlug = "dhatu";
    let maxStarted = 0;
    for (const m of MODULES) {
      const c = getDeckMastered(m.slug);
      mastered += c;
      total += m.count;
      if (c > maxStarted) {
        maxStarted = c;
        bestResumeSlug = m.slug;
      }
    }
    const streak = window.SastrasvamAP?.getState?.()?.discipline?.streak || 0;
    return { mastered, total, bestResumeSlug, streak };
  }

  function speakSample(txt) {
    if (window.SastrasvamSuite && typeof window.SastrasvamSuite.speakSanskrit === "function") {
      window.SastrasvamSuite.speakSanskrit(txt);
    }
  }

  function renderDemoCard() {
    const mount = document.getElementById("hm-demo-mount");
    if (!mount) return;
    const item = SAMPLE_CARDS[demoIdx % SAMPLE_CARDS.length];
    mount.innerHTML = `
      <div class="hm-demo-shell">
        <div class="hm-demo-topbar">
          <span class="hm-demo-pill">✦ Live Preview · ${demoIdx + 1} / ${SAMPLE_CARDS.length}</span>
          <div class="hm-demo-dots">
            ${SAMPLE_CARDS.map((_, i) => `<button type="button" class="hm-dot ${i === demoIdx ? "active" : ""}" data-demo-i="${i}" aria-label="Sample ${i + 1}"></button>`).join("")}
          </div>
        </div>
        <div class="hm-demo-card ${demoFlipped ? "is-flipped" : ""}" id="hm-demo-card" role="button" tabindex="0" aria-label="Flip sample Sanskrit card">
          ${!demoFlipped ? `
            <div class="hm-demo-front">
              <div class="hm-demo-meta">${esc(item.badge)}</div>
              <div class="hm-demo-dev sa">${esc(item.dev)}</div>
              <div class="hm-demo-iast">${esc(item.iast)}</div>
              <div class="hm-demo-lat sa">${esc(item.lat)}</div>
              <div class="hm-demo-actions-inline">
                <button type="button" class="hm-mini-btn" id="hm-demo-say">🔊 Listen</button>
                <span class="hm-demo-hint">Tap card to illuminate →</span>
              </div>
            </div>
          ` : `
            <div class="hm-demo-back">
              <div class="hm-demo-back-head">
                <div>
                  <span class="sa hm-demo-back-word">${esc(item.dev)}</span>
                  <span class="hm-demo-back-iast">${esc(item.iast)}</span>
                </div>
                <button type="button" class="hm-mini-btn" id="hm-demo-say">🔊</button>
              </div>
              <div class="hm-demo-meaning"><span class="sa">${esc(item.arthaSa)}</span> — ${esc(item.arthaEn)}</div>
              <div class="hm-demo-verse">
                <div class="hm-demo-quote sa">${item.quoteHtml}</div>
                <div class="hm-demo-src">${esc(item.source)}</div>
                <div class="hm-demo-trans">${esc(item.trans)}</div>
              </div>
              <div class="hm-demo-back-foot">
                <button type="button" class="hm-link-btn" id="hm-demo-open">Study in ${esc(item.target.toUpperCase())} →</button>
                <span class="hm-demo-hint">Tap to turn back</span>
              </div>
            </div>
          `}
        </div>
        <div class="hm-demo-nav">
          <button type="button" class="hm-mini-btn" id="hm-demo-prev">← Prev Root</button>
          <button type="button" class="hm-mini-btn" id="hm-demo-flip">${demoFlipped ? "Show Front" : "Illuminate Verse"}</button>
          <button type="button" class="hm-mini-btn" id="hm-demo-next">Next Root →</button>
        </div>
      </div>`;

    const card = mount.querySelector("#hm-demo-card");
    if (card) {
      card.onclick = () => { demoFlipped = !demoFlipped; renderDemoCard(); };
      card.onkeydown = (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); demoFlipped = !demoFlipped; renderDemoCard(); } };
    }
    const say = mount.querySelector("#hm-demo-say");
    if (say) say.onclick = (e) => { e.stopPropagation(); speakSample(item.dev); };
    const openBtn = mount.querySelector("#hm-demo-open");
    if (openBtn) openBtn.onclick = (e) => { e.stopPropagation(); goTo(item.target); };
    mount.querySelector("#hm-demo-prev").onclick = () => { demoIdx = (demoIdx - 1 + SAMPLE_CARDS.length) % SAMPLE_CARDS.length; demoFlipped = false; renderDemoCard(); };
    mount.querySelector("#hm-demo-next").onclick = () => { demoIdx = (demoIdx + 1) % SAMPLE_CARDS.length; demoFlipped = false; renderDemoCard(); };
    mount.querySelector("#hm-demo-flip").onclick = () => { demoFlipped = !demoFlipped; renderDemoCard(); };
    mount.querySelectorAll("[data-demo-i]").forEach((d) => {
      d.onclick = () => { demoIdx = Number(d.dataset.demoI); demoFlipped = false; renderDemoCard(); };
    });
  }

  function renderHome() {
    const host = document.getElementById("section-home");
    if (!host) return;
    const prog = getTotalProgress();
    const overallPct = prog.total ? Math.round((prog.mastered / prog.total) * 100) : 0;
    const isLight = document.documentElement.getAttribute("data-theme") === "light";

    const primaryCtaLabel = prog.mastered > 0
      ? `Continue Study Sanctuary (${prog.mastered} Mastered) →`
      : "Enter the Study Sanctuary →";

    const moduleCardsHtml = MODULES.map((m) => {
      const done = getDeckMastered(m.slug);
      const pct = Math.min(100, Math.round((done / m.count) * 100));
      return `
        <article class="hm-mod-card" data-hm-go="${m.slug}" tabindex="0" role="button" aria-label="Open ${esc(m.title)}">
          <div class="hm-mod-top">
            <span class="hm-mod-icon">${m.icon}</span>
            <span class="hm-mod-tag">${esc(m.tag)}</span>
          </div>
          <div class="hm-mod-sa sa">${esc(m.sa)}</div>
          <h3 class="hm-mod-title">${esc(m.title)}</h3>
          <p class="hm-mod-desc">${esc(m.desc)}</p>
          <div class="hm-mod-foot">
            <div class="hm-mod-prog-row">
              <span><strong>${done}</strong> / ${m.count.toLocaleString()} mastered</span>
              <span>${pct}%</span>
            </div>
            <div class="hm-bar"><div class="hm-bar-fill" style="width:${pct}%"></div></div>
          </div>
        </article>`;
    }).join("");

    host.innerHTML = `
      <div class="hm-wrap">
        <!-- 1. LUMINOUS HERO -->
        <section class="hm-hero">
          <div class="hm-hero-glow" aria-hidden="true"></div>
          <div class="hm-hero-grid">
            <div class="hm-hero-copy">
              <div class="hm-eyebrow-row">
                <span class="hm-badge">✦ PĀṆINIAN SANSKRIT SANCTUARY · 100% FREE &amp; OFFLINE</span>
                <button type="button" class="hm-theme-chip" id="hm-theme-toggle" title="Toggle Midnight Gold / Warm Ivory theme">${isLight ? "☾ Midnight Gold" : "☀ Warm Ivory"}</button>
              </div>
              <div class="hm-epigraph sa">सा विद्या या विमुक्तये</div>
              <h1 class="hm-h1">Illuminate the Living <span class="hm-gold">Roots of Sanskrit</span></h1>
              <p class="hm-lead">
                Step into a calm, luminous workbench uniting Pāṇini's <em>Aṣṭādhyāyī</em>, all 1,142 <em>Dhātus</em>,
                complete <em>Tiṅ · Sup · Kṛt · Taddhita · Avyaya</em> mastery, authentic <em>Śāstra</em> verses,
                and mindful spaced repetition — crafted to help you read sacred wisdom directly at the source.
              </p>
              <div class="hm-cta-row">
                <button type="button" class="hm-btn-primary" id="hm-cta-start">${primaryCtaLabel}</button>
                <button type="button" class="hm-btn-secondary" id="hm-cta-place">🎯 15-Q Placement</button>
                <button type="button" class="hm-btn-ghost" id="hm-cta-rc">📖 Śāstra Reading Lab</button>
              </div>
              <div class="hm-trust-row">
                <span>✓ Zero Ads &amp; Zero Paywalls</span>
                <span>✓ Offline-First PWA</span>
                <span>✓ Instant <code>Ctrl+K</code> Search</span>
                <span>✓ Auto-Saved Progress${prog.streak > 0 ? ` · 🔥 ${prog.streak}d Streak` : ""}</span>
              </div>
            </div>
            <div class="hm-hero-visual" id="hm-demo-mount"></div>
          </div>
        </section>

        <!-- 2. LUMINOUS PROOF STRIP -->
        <section class="hm-stats-strip" aria-label="Platform scope">
          <div class="hm-stat">
            <div class="hm-stat-val">1,800</div>
            <div class="hm-stat-lbl">Curated SM-2 Flashcards</div>
          </div>
          <div class="hm-stat">
            <div class="hm-stat-val">1,142</div>
            <div class="hm-stat-lbl">Pāṇinian Dhātus (10 Gaṇas)</div>
          </div>
          <div class="hm-stat">
            <div class="hm-stat-val">10 Lakāras</div>
            <div class="hm-stat-lbl">&amp; 20 Nominal Paradigms</div>
          </div>
          <div class="hm-stat">
            <div class="hm-stat-val">${prog.mastered > 0 ? `${overallPct}%` : "100%"}</div>
            <div class="hm-stat-lbl">${prog.mastered > 0 ? `Your Sanctuary Mastery (${prog.mastered}/1,800)` : "Free · Private · Offline"}</div>
          </div>
        </section>

        <!-- 3. VAKYATRA-STYLE 6-MODULE SANCTUARY HUB -->
        <section class="hm-sec" id="hm-modules">
          <div class="hm-sec-head">
            <span class="hm-kicker">SIX LIMBS OF VYĀKARAṆA</span>
            <h2 class="hm-h2">Choose Your Path of Illumination</h2>
            <p class="hm-sec-sub">Every pillar of Pāṇinian Sanskrit — unified under one serene interface with live audio, sūtra citations, interactive tables, and unified SM-2 mastery.</p>
          </div>
          <div class="hm-mod-grid">${moduleCardsHtml}</div>
          <div class="hm-quick-tools">
            <button type="button" class="hm-tool-pill" id="hm-tool-cmd">🔎 Global Search (Ctrl+K)</button>
            <button type="button" class="hm-tool-pill" id="hm-tool-guide">🔤 Sūtras &amp; 10 Gaṇas Guide</button>
            <button type="button" class="hm-tool-pill" id="hm-tool-mastery">👑 60-Min Grand Mastery Exam</button>
            <button type="button" class="hm-tool-pill" id="hm-tool-inspector">📊 Mastery Inspector</button>
            <a class="hm-tool-pill hm-tool-link" href="https://vakyatra.pages.dev/" target="_blank" rel="noopener noreferrer">🌏 VakYatra Vocabulary ↗</a>
          </div>
        </section>

        <!-- 4. ARCHITECTURE OF ENLIGHTENED RETENTION (6-CARD FEATURE GRID) -->
        <section class="hm-sec">
          <div class="hm-sec-head">
            <span class="hm-kicker">DESIGNED FOR DEEP CLARITY</span>
            <h2 class="hm-h2">Ancient Precision Meets Calm Modern Craft</h2>
            <p class="hm-sec-sub">Every detail is thoughtfully tuned to turn daily Sanskrit contemplation into lasting, joyful understanding.</p>
          </div>
          <div class="hm-feat-grid">
            <div class="hm-feat-card">
              <div class="hm-feat-icon">📜</div>
              <h3>Scriptural Context First</h3>
              <p>Meet each root, prefix, and suffix inside real verses from the Upaniṣads, Bhagavad Gītā, Rāmāyaṇa, Mahābhārata, and Bhāgavatam — with the exact living form highlighted.</p>
            </div>
            <div class="hm-feat-card">
              <div class="hm-feat-icon">🪷</div>
              <h3>Gentle SM-2 Mastery (1× Easy · 2× Good)</h3>
              <p>A clear, transparent memory rhythm resurfaces cards right before they fade, while keeping already-mastered cards serene and review-only.</p>
            </div>
            <div class="hm-feat-card">
              <div class="hm-feat-icon">🛡️</div>
              <h3>Auto-Saved Synthesis Checkpoints</h3>
              <p>Every 10 new cards invite a 15-question multi-format synthesis check (meaning, reverse recall, conjugation &amp; verse cloze) that auto-saves on every tap and resumes seamlessly.</p>
            </div>
            <div class="hm-feat-card">
              <div class="hm-feat-icon">🔊</div>
              <h3>Native Audio &amp; 3-Way Script</h3>
              <p>Hear clean Sanskrit pronunciation across flashcards, 10-Lakāra verb tables, and declension grids, with one-click switching between Devanāgarī + IAST, Devanāgarī, or IAST.</p>
            </div>
            <div class="hm-feat-card">
              <div class="hm-feat-icon">🔎</div>
              <h3>Padaccheda &amp; Root Decoding</h3>
              <p>Open the Śāstra Reading Lab to tap individual words inside classical verses and reveal their exact root, grammatical form, and contemplative nuance.</p>
            </div>
            <div class="hm-feat-card">
              <div class="hm-feat-icon">⚡</div>
              <h3>Instant Command Palette &amp; Offline PWA</h3>
              <p>Press <code>Ctrl+K</code> anywhere to search all 1,800+ entries in Devanāgarī, IAST, or English — fast, private, and ready for quiet 4 AM study sessions even offline.</p>
            </div>
          </div>
        </section>

        <!-- 5. THREE-STEP ENLIGHTENING JOURNEY -->
        <section class="hm-sec">
          <div class="hm-sec-head">
            <span class="hm-kicker">THE DAILY RHYTHM</span>
            <h2 class="hm-h2">How Ten Quiet Minutes Unfold Into Fluency</h2>
          </div>
          <div class="hm-steps-grid">
            <div class="hm-step-card">
              <div class="hm-step-num">01</div>
              <h3>Contemplate 10 Living Roots</h3>
              <p>Explore a focused batch of Dhātus, Pratyayas, or Avyayas with Pāṇinian Svara notes, pronunciation audio, and authentic Śāstra quotations.</p>
            </div>
            <div class="hm-step-card">
              <div class="hm-step-num">02</div>
              <h3>Synthesize Through Active Recall</h3>
              <p>Cement your understanding through multi-format checkpoints, interactive conjugation &amp; declension drills, and gentle Day+1 / Day+3 reinforcement.</p>
            </div>
            <div class="hm-step-card">
              <div class="hm-step-num">03</div>
              <h3>Read Sacred Literature Directly</h3>
              <p>Experience the joy of opening the Gītā, Upaniṣads, or classical Kāvya and watching roots, prefixes, and suffixes illuminate the verse effortlessly.</p>
            </div>
          </div>
        </section>

        <!-- 6. ENLIGHTENING TRANSFORMATION (PURELY POSITIVE ELEVATION TABLE) -->
        <section class="hm-sec">
          <div class="hm-sec-head">
            <span class="hm-kicker">THE ELEVATED EXPERIENCE</span>
            <h2 class="hm-h2">From Scattered Reference Books to Unified Understanding</h2>
          </div>
          <div class="hm-elev-grid">
            <div class="hm-elev-card">
              <div class="hm-elev-from">Memorizing isolated word lists</div>
              <div class="hm-elev-arrow">↓</div>
              <div class="hm-elev-to"><strong>Recognizing entire families of words</strong> springing from one living Dhātu + Upasarga + Pratyaya</div>
            </div>
            <div class="hm-elev-card">
              <div class="hm-elev-from">Flipping across five separate volumes</div>
              <div class="hm-elev-arrow">↓</div>
              <div class="hm-elev-to"><strong>One harmonious sanctuary</strong> uniting Dhātupāṭha, 10 Lakāras, 20 Sup paradigms, Kṛt, Taddhita &amp; Avyayas</div>
            </div>
            <div class="hm-elev-card">
              <div class="hm-elev-from">Passive reading that gently fades</div>
              <div class="hm-elev-arrow">↓</div>
              <div class="hm-elev-to"><strong>Mindful active recall</strong> with SM-2 intervals, 2× Recovery, and calm mastery tracking</div>
            </div>
            <div class="hm-elev-card">
              <div class="hm-elev-from">Relying solely on translations</div>
              <div class="hm-elev-arrow">↓</div>
              <div class="hm-elev-to"><strong>Direct communion with the original Sanskrit</strong> — tasting every nuance of tense, case, and prefix</div>
            </div>
          </div>
        </section>

        <!-- 7. CRAFTED FOR EVERY SEEKER -->
        <section class="hm-sec">
          <div class="hm-sec-head">
            <span class="hm-kicker">WHO IT SERVES</span>
            <h2 class="hm-h2">A Sanctuary for Every Seeker of Wisdom</h2>
          </div>
          <div class="hm-persona-grid">
            <div class="hm-persona-card">
              <span class="hm-persona-icon">🪔</span>
              <h3>Vedānta &amp; Upaniṣad Readers</h3>
              <p>Uncover the exact verbal roots and nuances embedded in the Bhagavad Gītā, Principal Upaniṣads, and Brahma Sūtra commentaries.</p>
            </div>
            <div class="hm-persona-card">
              <span class="hm-persona-icon">📐</span>
              <h3>Pāṇinian Vyākaraṇa Students</h3>
              <p>Practice all 10 Gaṇas, Svara &amp; Iṭ rules, Kṛdanta temporal classes, and all 12 Siddhānta Kaumudī Taddhita Prakaraṇas in one place.</p>
            </div>
            <div class="hm-persona-card">
              <span class="hm-persona-icon">🎶</span>
              <h3>Stotra &amp; Kāvya Admirers</h3>
              <p>Hear authentic pronunciation and decode the elegant compounds and derivatives that give classical poetry its luminous depth.</p>
            </div>
            <div class="hm-persona-card">
              <span class="hm-persona-icon">🌅</span>
              <h3>Daily Contemplative Learners</h3>
              <p>Enjoy a peaceful, ad-free morning practice that honors your attention and builds durable fluency one root at a time.</p>
            </div>
          </div>
        </section>

        <!-- 8. FAQ ACCORDION -->
        <section class="hm-sec">
          <div class="hm-sec-head">
            <span class="hm-kicker">QUESTIONS &amp; CLARITY</span>
            <h2 class="hm-h2">Frequently Asked Questions</h2>
          </div>
          <div class="hm-faq-list">
            ${FAQS.map((f, i) => `
              <details class="hm-faq-item" ${i === 0 ? "open" : ""}>
                <summary class="hm-faq-q">${esc(f.q)}</summary>
                <p class="hm-faq-a">${esc(f.a)}</p>
              </details>`).join("")}
          </div>
        </section>

        <!-- 9. RADIANT CLOSING CTA & FOOTER -->
        <section class="hm-final-cta">
          <div class="hm-final-glow" aria-hidden="true"></div>
          <div class="hm-epigraph sa">तमसो मा ज्योतिर्गमय</div>
          <h2 class="hm-final-h2">Begin Your Quiet Journey Into the Heart of Sanskrit</h2>
          <p class="hm-final-sub">Open your first flashcard, hear the root come alive, and let Pāṇini's timeless clarity guide every verse you read.</p>
          <div class="hm-cta-row" style="justify-content:center">
            <button type="button" class="hm-btn-primary" id="hm-final-start">Enter the Study Sanctuary →</button>
            <button type="button" class="hm-btn-secondary" id="hm-final-place">🎯 Take 15-Q Placement</button>
          </div>
        </section>

        <footer class="hm-footer">
          <div class="hm-footer-brand">
            <span class="sa" style="font-size:1.15rem;font-weight:700;color:var(--accent)">शास्त्रस्वम्</span>
            <span style="font-weight:700">Śāstrasvam</span>
            <span class="hm-footer-sep">·</span>
            <span style="color:var(--muted);font-size:0.82rem">Pāṇinian Vyākaraṇa Sanctuary</span>
          </div>
          <div class="hm-footer-links">
            <button type="button" class="hm-foot-link" data-hm-go="dhatu">Dhātus</button>
            <button type="button" class="hm-foot-link" data-hm-go="tin">Tiṅ</button>
            <button type="button" class="hm-foot-link" data-hm-go="sup">Sup</button>
            <button type="button" class="hm-foot-link" data-hm-go="krt">Kṛt</button>
            <button type="button" class="hm-foot-link" data-hm-go="taddhita">Taddhita</button>
            <button type="button" class="hm-foot-link" data-hm-go="avyaya">Avyayas</button>
            <a class="hm-foot-link" href="https://vakyatra.pages.dev/" target="_blank" rel="noopener noreferrer">VakYatra ↗</a>
          </div>
        </footer>
      </div>`;

    // Wire interactive events
    renderDemoCard();
    const startBtn = host.querySelector("#hm-cta-start");
    if (startBtn) startBtn.onclick = () => goTo(prog.bestResumeSlug || "dhatu");
    const finalStart = host.querySelector("#hm-final-start");
    if (finalStart) finalStart.onclick = () => goTo(prog.bestResumeSlug || "dhatu");
    const placeBtn = host.querySelector("#hm-cta-place");
    if (placeBtn) placeBtn.onclick = () => window.SastrasvamSuite?.openPlacementExam?.(false);
    const finalPlace = host.querySelector("#hm-final-place");
    if (finalPlace) finalPlace.onclick = () => window.SastrasvamSuite?.openPlacementExam?.(false);
    const rcBtn = host.querySelector("#hm-cta-rc");
    if (rcBtn) rcBtn.onclick = () => window.SastrasvamSuite?.openReadingComp?.(null);

    const themeBtn = host.querySelector("#hm-theme-toggle");
    if (themeBtn) {
      themeBtn.onclick = () => {
        const vsThemeBtn = document.getElementById("vs-btn-theme");
        if (vsThemeBtn) vsThemeBtn.click();
        else {
          const cur = document.documentElement.getAttribute("data-theme") === "light" ? "dark" : "light";
          document.documentElement.setAttribute("data-theme", cur);
        }
        setTimeout(renderHome, 30);
      };
    }

    const toolCmd = host.querySelector("#hm-tool-cmd");
    if (toolCmd) toolCmd.onclick = () => window.SastrasvamPeak?.openCmdPalette?.();
    const toolGuide = host.querySelector("#hm-tool-guide");
    if (toolGuide) toolGuide.onclick = () => window.SastrasvamSuite?.openGrammarGuide?.("sutras");
    const toolMastery = host.querySelector("#hm-tool-mastery");
    if (toolMastery) toolMastery.onclick = () => window.SastrasvamSuite?.openGrandMasteryExam?.(false);
    const toolInsp = host.querySelector("#hm-tool-inspector");
    if (toolInsp) toolInsp.onclick = () => window.SastrasvamSuite?.openMasteryInspector?.("dhatu");

    host.querySelectorAll("[data-hm-go]").forEach((el) => {
      el.onclick = () => goTo(el.dataset.hmGo);
      el.onkeydown = (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); goTo(el.dataset.hmGo); } };
    });
  }

  function isHomeActive() {
    const slug = window.location.pathname.replace(/^\/|\/$/g, "");
    return slug === "" || slug === "home";
  }

  function syncHomeIfVisible() {
    if (isHomeActive()) {
      document.body.classList.add("is-home");
      renderHome();
    } else {
      document.body.classList.remove("is-home");
    }
  }

  window.SastrasvamHome = {
    renderHome,
    syncHomeIfVisible,
  };

  function init() {
    syncHomeIfVisible();
    setTimeout(syncHomeIfVisible, 300);
    // Make top-left brand return smoothly to Home (/)
    const brand = document.querySelector(".topbar .brand");
    if (brand && !brand.dataset.hmBound) {
      brand.dataset.hmBound = "1";
      brand.style.cursor = "pointer";
      brand.title = "Return to Śāstrasvam Home";
      brand.addEventListener("click", () => goTo("home"));
    }
    document.querySelectorAll(".nav-tab").forEach((t) => {
      t.addEventListener("click", () => setTimeout(syncHomeIfVisible, 40));
    });
    window.addEventListener("popstate", () => setTimeout(syncHomeIfVisible, 40));
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();"""
HOMEPAGE_CSS = r"""/* ==================== Śāstrasvam Luminous Homepage (/) ==================== */
body.is-home #vs-utility-root,
body.is-home #ap-hud-root {
  display: none !important;
}
body.is-home main.container {
  max-width: 1120px;
}

.home-view {
  width: 100%;
  padding-bottom: 3rem;
}
.hm-wrap {
  display: flex;
  flex-direction: column;
  gap: 3.4rem;
}

/* Hero */
.hm-hero {
  position: relative;
  padding: 2.4rem 2.2rem;
  border-radius: 22px;
  background: radial-gradient(circle at 18% 12%, rgba(224, 169, 82, 0.16), transparent 52%),
              radial-gradient(circle at 86% 80%, rgba(16, 185, 129, 0.08), transparent 48%),
              var(--surface, #15171c);
  border: 1px solid rgba(224, 169, 82, 0.28);
  overflow: hidden;
  box-shadow: 0 20px 54px rgba(0, 0, 0, 0.28);
}
.hm-hero-glow {
  position: absolute;
  inset: -40% auto auto 35%;
  width: 520px;
  height: 360px;
  background: radial-gradient(circle, rgba(224, 169, 82, 0.18), transparent 70%);
  pointer-events: none;
  filter: blur(26px);
}
.hm-hero-grid {
  position: relative;
  z-index: 1;
  display: grid;
  grid-template-columns: minmax(0, 1.25fr) minmax(0, 0.95fr);
  gap: 2.2rem;
  align-items: center;
}
.hm-eyebrow-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.6rem;
  flex-wrap: wrap;
  margin-bottom: 0.9rem;
}
.hm-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--accent, #e0a952);
  background: rgba(224, 169, 82, 0.12);
  border: 1px solid rgba(224, 169, 82, 0.34);
  padding: 0.32rem 0.72rem;
  border-radius: 999px;
}
.hm-theme-chip {
  font-size: 0.76rem;
  font-weight: 600;
  color: var(--muted, #9aa0ad);
  background: var(--surface-2, #1c1f26);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 999px;
  padding: 0.3rem 0.72rem;
  cursor: pointer;
  transition: border-color 0.2s, color 0.2s;
}
.hm-theme-chip:hover {
  border-color: var(--accent, #e0a952);
  color: var(--accent, #e0a952);
}
.hm-epigraph {
  font-size: 1.05rem;
  color: var(--accent, #e0a952);
  letter-spacing: 0.03em;
  opacity: 0.92;
  margin-bottom: 0.45rem;
}
.hm-h1 {
  font-family: "Noto Serif Devanagari", Georgia, serif;
  font-size: clamp(2rem, 3.6vw, 2.95rem);
  line-height: 1.15;
  font-weight: 700;
  margin: 0 0 1rem;
  color: var(--text, #f2efe9);
  letter-spacing: -0.01em;
}
.hm-gold {
  background: linear-gradient(120deg, #f6d38b 0%, #e0a952 55%, #f5c36c 100%);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}
.hm-lead {
  font-size: 1rem;
  line-height: 1.68;
  color: var(--muted, #a7adb8);
  margin: 0 0 1.45rem;
  max-width: 58ch;
}
.hm-cta-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.7rem;
  align-items: center;
  margin-bottom: 1.25rem;
}
.hm-btn-primary {
  background: linear-gradient(135deg, #e5b25d, #c88d32);
  color: #14120e;
  border: none;
  border-radius: 12px;
  padding: 0.78rem 1.35rem;
  font-size: 0.94rem;
  font-weight: 700;
  cursor: pointer;
  box-shadow: 0 8px 24px rgba(224, 169, 82, 0.28);
  transition: transform 0.16s, box-shadow 0.16s;
}
.hm-btn-primary:hover {
  transform: translateY(-1px);
  box-shadow: 0 12px 28px rgba(224, 169, 82, 0.38);
}
.hm-btn-secondary {
  background: var(--surface-2, #1e2129);
  color: var(--text, #f2efe9);
  border: 1px solid rgba(224, 169, 82, 0.42);
  border-radius: 12px;
  padding: 0.76rem 1.15rem;
  font-size: 0.9rem;
  font-weight: 600;
  cursor: pointer;
  transition: border-color 0.16s, background 0.16s;
}
.hm-btn-secondary:hover {
  border-color: var(--accent, #e0a952);
  background: rgba(224, 169, 82, 0.1);
}
.hm-btn-ghost {
  background: transparent;
  color: var(--muted, #a7adb8);
  border: 1px solid var(--border, #2d313c);
  border-radius: 12px;
  padding: 0.76rem 1.05rem;
  font-size: 0.88rem;
  font-weight: 600;
  cursor: pointer;
  transition: color 0.16s, border-color 0.16s;
}
.hm-btn-ghost:hover {
  color: var(--text, #f2efe9);
  border-color: var(--accent, #e0a952);
}
.hm-trust-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.55rem 1.1rem;
  font-size: 0.8rem;
  color: var(--muted, #9aa0ad);
}
.hm-trust-row code {
  background: var(--surface-2, #1e2129);
  border: 1px solid var(--border, #2d313c);
  border-radius: 5px;
  padding: 0.08rem 0.35rem;
  font-size: 0.75rem;
  color: var(--accent, #e0a952);
}

/* Interactive Demo Card */
.hm-demo-shell {
  background: var(--surface-2, #1b1e25);
  border: 1px solid rgba(224, 169, 82, 0.3);
  border-radius: 18px;
  padding: 1rem;
  box-shadow: 0 14px 36px rgba(0, 0, 0, 0.25);
}
.hm-demo-topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.75rem;
}
.hm-demo-pill {
  font-size: 0.73rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
.hm-demo-dots {
  display: flex;
  gap: 0.35rem;
}
.hm-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  border: none;
  background: var(--border, #353945);
  padding: 0;
  cursor: pointer;
  transition: transform 0.15s, background 0.15s;
}
.hm-dot.active {
  background: var(--accent, #e0a952);
  transform: scale(1.25);
}
.hm-demo-card {
  min-height: 230px;
  border-radius: 14px;
  background: var(--surface, #13151a);
  border: 1px solid var(--border, #2c2f38);
  padding: 1.3rem 1.15rem;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  justify-content: center;
  transition: border-color 0.2s, transform 0.16s;
}
.hm-demo-card:hover {
  border-color: rgba(224, 169, 82, 0.55);
}
.hm-demo-front {
  text-align: center;
}
.hm-demo-meta {
  font-size: 0.74rem;
  font-weight: 600;
  color: var(--accent, #e0a952);
  margin-bottom: 0.55rem;
}
.hm-demo-dev {
  font-size: 2.55rem;
  font-weight: 700;
  line-height: 1.25;
  color: var(--text, #f2efe9);
}
.hm-demo-iast {
  font-size: 1rem;
  color: var(--muted, #9aa0ad);
  margin-top: 0.2rem;
}
.hm-demo-lat {
  font-size: 0.96rem;
  color: var(--accent, #e0a952);
  margin-top: 0.45rem;
  font-weight: 600;
}
.hm-demo-actions-inline {
  margin-top: 0.9rem;
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 0.75rem;
  flex-wrap: wrap;
}
.hm-demo-hint {
  font-size: 0.75rem;
  color: var(--muted, #9aa0ad);
}
.hm-demo-back-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.5rem;
  padding-bottom: 0.5rem;
  margin-bottom: 0.55rem;
  border-bottom: 1px solid var(--border, #2c2f38);
}
.hm-demo-back-word {
  font-size: 1.4rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
}
.hm-demo-back-iast {
  font-size: 0.85rem;
  color: var(--muted, #9aa0ad);
  margin-left: 0.4rem;
}
.hm-demo-meaning {
  font-size: 0.92rem;
  color: var(--text, #f2efe9);
  margin-bottom: 0.65rem;
  line-height: 1.45;
}
.hm-demo-verse {
  background: var(--surface-2, #1b1e25);
  border-left: 3px solid var(--accent, #e0a952);
  border-radius: 8px;
  padding: 0.65rem 0.8rem;
}
.hm-demo-quote {
  font-size: 0.98rem;
  color: var(--text, #f2efe9);
  line-height: 1.5;
}
.hm-demo-quote u {
  text-decoration-color: var(--accent, #e0a952);
  text-underline-offset: 3px;
  font-weight: 700;
  color: var(--accent, #e0a952);
}
.hm-demo-src {
  font-size: 0.72rem;
  color: var(--accent, #e0a952);
  margin-top: 0.3rem;
  font-weight: 600;
}
.hm-demo-trans {
  font-size: 0.8rem;
  color: var(--muted, #a7adb8);
  margin-top: 0.2rem;
  line-height: 1.45;
}
.hm-demo-back-foot {
  margin-top: 0.65rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.5rem;
}
.hm-link-btn {
  background: none;
  border: none;
  padding: 0;
  color: var(--accent, #e0a952);
  font-size: 0.8rem;
  font-weight: 700;
  cursor: pointer;
}
.hm-link-btn:hover { text-decoration: underline; }
.hm-demo-nav {
  margin-top: 0.7rem;
  display: flex;
  justify-content: space-between;
  gap: 0.45rem;
}
.hm-mini-btn {
  background: var(--surface, #13151a);
  color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 8px;
  padding: 0.38rem 0.68rem;
  font-size: 0.76rem;
  font-weight: 600;
  cursor: pointer;
  transition: border-color 0.15s, color 0.15s;
}
.hm-mini-btn:hover {
  border-color: var(--accent, #e0a952);
  color: var(--accent, #e0a952);
}

/* Proof Strip */
.hm-stats-strip {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 1rem;
}
.hm-stat {
  background: var(--surface, #15171c);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 14px;
  padding: 1.1rem 1rem;
  text-align: center;
}
.hm-stat-val {
  font-size: 1.55rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
  line-height: 1.2;
}
.hm-stat-lbl {
  font-size: 0.8rem;
  color: var(--muted, #9aa0ad);
  margin-top: 0.3rem;
}

/* Section Headers */
.hm-sec-head {
  text-align: center;
  max-width: 680px;
  margin: 0 auto 1.65rem;
}
.hm-kicker {
  display: inline-block;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--accent, #e0a952);
  margin-bottom: 0.45rem;
}
.hm-h2 {
  font-family: "Noto Serif Devanagari", Georgia, serif;
  font-size: clamp(1.45rem, 2.5vw, 2.05rem);
  font-weight: 700;
  color: var(--text, #f2efe9);
  margin: 0 0 0.55rem;
  line-height: 1.25;
}
.hm-sec-sub {
  font-size: 0.94rem;
  color: var(--muted, #a7adb8);
  line-height: 1.6;
  margin: 0;
}

/* 6-Module Cards (VakYatra-inspired Hub) */
.hm-mod-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1.1rem;
}
.hm-mod-card {
  background: var(--surface, #15171c);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 16px;
  padding: 1.25rem;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  transition: transform 0.18s, border-color 0.18s, box-shadow 0.18s;
}
.hm-mod-card:hover {
  transform: translateY(-3px);
  border-color: rgba(224, 169, 82, 0.6);
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.24);
}
.hm-mod-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.65rem;
}
.hm-mod-icon { font-size: 1.45rem; }
.hm-mod-tag {
  font-size: 0.7rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
  background: rgba(224, 169, 82, 0.11);
  border: 1px solid rgba(224, 169, 82, 0.28);
  border-radius: 999px;
  padding: 0.2rem 0.55rem;
}
.hm-mod-sa {
  font-size: 1.35rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
  line-height: 1.3;
}
.hm-mod-title {
  font-size: 1.02rem;
  font-weight: 700;
  color: var(--text, #f2efe9);
  margin: 0.15rem 0 0.5rem;
}
.hm-mod-desc {
  font-size: 0.84rem;
  line-height: 1.55;
  color: var(--muted, #a7adb8);
  margin: 0 0 1rem;
  flex: 1;
}
.hm-mod-prog-row {
  display: flex;
  justify-content: space-between;
  font-size: 0.77rem;
  color: var(--muted, #9aa0ad);
  margin-bottom: 0.35rem;
}
.hm-mod-prog-row strong { color: var(--text, #f2efe9); }
.hm-bar {
  height: 6px;
  border-radius: 999px;
  background: var(--surface-2, #222630);
  overflow: hidden;
}
.hm-bar-fill {
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, #d79c3f, #f4cf82);
  transition: width 0.3s ease;
}
.hm-quick-tools {
  margin-top: 1.25rem;
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 0.6rem;
}
.hm-tool-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.3rem;
  background: var(--surface, #15171c);
  color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 999px;
  padding: 0.48rem 0.92rem;
  font-size: 0.82rem;
  font-weight: 600;
  cursor: pointer;
  text-decoration: none;
  transition: border-color 0.16s, color 0.16s;
}
.hm-tool-pill:hover {
  border-color: var(--accent, #e0a952);
  color: var(--accent, #e0a952);
}

/* Feature Bento Grid */
.hm-feat-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1.05rem;
}
.hm-feat-card {
  background: var(--surface, #15171c);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 15px;
  padding: 1.25rem;
}
.hm-feat-icon {
  font-size: 1.5rem;
  margin-bottom: 0.55rem;
}
.hm-feat-card h3 {
  font-size: 0.98rem;
  font-weight: 700;
  color: var(--text, #f2efe9);
  margin: 0 0 0.45rem;
}
.hm-feat-card p {
  font-size: 0.85rem;
  line-height: 1.6;
  color: var(--muted, #a7adb8);
  margin: 0;
}

/* 3-Step Journey */
.hm-steps-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1.1rem;
}
.hm-step-card {
  background: linear-gradient(180deg, rgba(224, 169, 82, 0.08), transparent 55%), var(--surface, #15171c);
  border: 1px solid rgba(224, 169, 82, 0.25);
  border-radius: 16px;
  padding: 1.35rem;
}
.hm-step-num {
  font-size: 1.6rem;
  font-weight: 700;
  color: var(--accent, #e0a952);
  margin-bottom: 0.45rem;
  opacity: 0.9;
}
.hm-step-card h3 {
  font-size: 1rem;
  font-weight: 700;
  margin: 0 0 0.45rem;
  color: var(--text, #f2efe9);
}
.hm-step-card p {
  font-size: 0.86rem;
  line-height: 1.6;
  color: var(--muted, #a7adb8);
  margin: 0;
}

/* Elevation Grid */
.hm-elev-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 1rem;
}
.hm-elev-card {
  background: var(--surface, #15171c);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 15px;
  padding: 1.2rem 1.3rem;
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
}
.hm-elev-from {
  font-size: 0.84rem;
  color: var(--muted, #9aa0ad);
}
.hm-elev-arrow {
  color: var(--accent, #e0a952);
  font-weight: 700;
  font-size: 0.95rem;
}
.hm-elev-to {
  font-size: 0.92rem;
  color: var(--text, #f2efe9);
  line-height: 1.55;
}

/* Personas */
.hm-persona-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 1rem;
}
.hm-persona-card {
  background: var(--surface, #15171c);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 15px;
  padding: 1.2rem;
}
.hm-persona-icon {
  font-size: 1.55rem;
  display: block;
  margin-bottom: 0.5rem;
}
.hm-persona-card h3 {
  font-size: 0.95rem;
  font-weight: 700;
  color: var(--text, #f2efe9);
  margin: 0 0 0.4rem;
}
.hm-persona-card p {
  font-size: 0.83rem;
  line-height: 1.55;
  color: var(--muted, #a7adb8);
  margin: 0;
}

/* FAQ */
.hm-faq-list {
  max-width: 780px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 0.65rem;
}
.hm-faq-item {
  background: var(--surface, #15171c);
  border: 1px solid var(--border, #2c2f38);
  border-radius: 13px;
  padding: 0.95rem 1.15rem;
}
.hm-faq-item[open] {
  border-color: rgba(224, 169, 82, 0.45);
}
.hm-faq-q {
  cursor: pointer;
  font-weight: 700;
  font-size: 0.94rem;
  color: var(--text, #f2efe9);
  list-style: none;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.75rem;
}
.hm-faq-q::after {
  content: "+";
  color: var(--accent, #e0a952);
  font-size: 1.15rem;
  font-weight: 700;
}
.hm-faq-item[open] .hm-faq-q::after {
  content: "−";
}
.hm-faq-a {
  margin: 0.65rem 0 0;
  font-size: 0.88rem;
  line-height: 1.65;
  color: var(--muted, #a7adb8);
}

/* Final CTA & Footer */
.hm-final-cta {
  position: relative;
  text-align: center;
  padding: 2.6rem 1.8rem;
  border-radius: 22px;
  background: radial-gradient(circle at 50% 0%, rgba(224, 169, 82, 0.2), transparent 62%), var(--surface, #15171c);
  border: 1px solid rgba(224, 169, 82, 0.36);
  overflow: hidden;
}
.hm-final-h2 {
  font-family: "Noto Serif Devanagari", Georgia, serif;
  font-size: clamp(1.5rem, 2.7vw, 2.15rem);
  margin: 0.35rem 0 0.65rem;
  color: var(--text, #f2efe9);
}
.hm-final-sub {
  max-width: 560px;
  margin: 0 auto 1.35rem;
  font-size: 0.94rem;
  line-height: 1.6;
  color: var(--muted, #a7adb8);
}
.hm-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 1rem;
  padding-top: 1.25rem;
  border-top: 1px solid var(--border, #2c2f38);
}
.hm-footer-brand {
  display: flex;
  align-items: center;
  gap: 0.45rem;
  flex-wrap: wrap;
}
.hm-footer-sep { color: var(--border, #3a3f4d); }
.hm-footer-links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.85rem;
  align-items: center;
}
.hm-foot-link {
  background: none;
  border: none;
  padding: 0;
  color: var(--muted, #9aa0ad);
  font-size: 0.83rem;
  font-weight: 600;
  text-decoration: none;
  cursor: pointer;
}
.hm-foot-link:hover { color: var(--accent, #e0a952); }

/* Warm Ivory Light Mode Refinement */
[data-theme="light"] .hm-hero {
  background: radial-gradient(circle at 18% 12%, rgba(217, 146, 43, 0.18), transparent 55%),
              radial-gradient(circle at 86% 80%, rgba(16, 185, 129, 0.08), transparent 50%),
              #fffaf0;
  box-shadow: 0 18px 46px rgba(130, 88, 22, 0.09);
}
[data-theme="light"] .hm-gold {
  background: linear-gradient(120deg, #b86f13 0%, #9b5608 55%, #c77b16 100%);
  -webkit-background-clip: text;
  background-clip: text;
}
[data-theme="light"] .hm-demo-shell {
  background: #fdf4e3;
  box-shadow: 0 12px 28px rgba(130, 88, 22, 0.08);
}
[data-theme="light"] .hm-demo-card {
  background: #ffffff;
}
[data-theme="light"] .hm-final-cta {
  background: radial-gradient(circle at 50% 0%, rgba(217, 146, 43, 0.18), transparent 62%), #fffaf0;
}

/* Responsive */
@media (max-width: 960px) {
  .hm-hero-grid { grid-template-columns: 1fr; }
  .hm-mod-grid, .hm-feat-grid, .hm-steps-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .hm-persona-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 640px) {
  .hm-hero { padding: 1.5rem 1.15rem; }
  .hm-stats-strip, .hm-mod-grid, .hm-feat-grid, .hm-steps-grid, .hm-elev-grid, .hm-persona-grid {
    grid-template-columns: 1fr;
  }
}"""


def read_norm(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def locate_repo_root() -> Path:
    for c in [Path.cwd(), Path(__file__).resolve().parent, Path(r"C:\sastrasvam")]:
        if (c / "index.html").exists() and (c / "app.js").exists():
            return c
    raise SystemExit("ERROR: Place this script inside C:\\sastrasvam and run: py .\\add_sastrasvam_homepage.py")


def patch_index_html(root: Path) -> None:
    p = root / "index.html"
    html = read_norm(p)

    # 1. Add Home tab at the start of .module-nav
    if 'data-section="home"' not in html:
        html = html.replace(
            '<button type="button" class="nav-tab" data-section="dhatu">Dhātus</button>',
            '<button type="button" class="nav-tab" data-section="home">Home</button>\n      <button type="button" class="nav-tab" data-section="dhatu">Dhātus</button>',
            1,
        )

    # 2. Add <section id="section-home" class="home-view hidden"></section> inside <main>
    if 'id="section-home"' not in html:
        html = html.replace(
            '    <!-- Controls & Filters -->',
            '    <section id="section-home" class="home-view hidden" aria-label="Śāstrasvam Home"></section>\n    <!-- Controls & Filters -->',
            1,
        )

    # 3. Wire /homepage.js cleanly
    if "/homepage.js" not in html:
        if '<script src="/grammar_decks.js"></script>' in html:
            html = html.replace(
                '<script src="/grammar_decks.js"></script>',
                '<script src="/grammar_decks.js"></script>\n  <script src="/homepage.js"></script>',
                1,
            )
        elif '<script src="/sastrasvam_peak.js"></script>' in html:
            html = html.replace(
                '<script src="/sastrasvam_peak.js"></script>',
                '<script src="/sastrasvam_peak.js"></script>\n  <script src="/homepage.js"></script>',
                1,
            )
        else:
            html = html.replace("</body>", '  <script src="/homepage.js"></script>\n</body>', 1)

    # 4. Refresh meta counts cleanly (1,138 -> 1,142)
    html = html.replace("1,138 Dhātus", "1,142 Dhātus").replace("1,138 Pāṇinian Dhātus", "1,142 Pāṇinian Dhātus")

    p.write_text(html, encoding="utf-8")
    print("index.html: added Home nav tab, #section-home container & /homepage.js")


def patch_app_js(root: Path) -> None:
    p = root / "app.js"
    js = read_norm(p)

    # 1. Add `home` entry to SECTION_INFO
    if "  home: {" not in js:
        js = js.replace(
            'const SECTION_INFO = {\n  dhatu:',
            'const SECTION_INFO = {\n  home: { title: "Śāstrasvam — शास्त्रस्वम्", desc: "" },\n  dhatu:',
            1,
        )

    # 2. Replace navigateSection + initRouter cleanly to support `/` -> Home
    old_router_re = re.compile(
        r"function navigateSection\(slug, push = true\) \{.*?function initRouter\(\) \{.*?\n\}",
        re.S,
    )
    new_router = r"""function navigateSection(slug, push = true) {
  const cleanSlug = (slug || "").replace(/^\/|\/$/g, "");
  const key = SECTION_INFO[cleanSlug] ? cleanSlug : "home";
  const targetPath = key === "home" ? "/" : `/${key}`;
  if (push && window.location.pathname !== targetPath) {
    window.history.pushState({}, "", targetPath);
  }
  document.querySelectorAll(".nav-tab").forEach((t) =>
    t.classList.toggle("active", t.dataset.section === key)
  );
  const isHome = key === "home";
  const isDhatu = key === "dhatu";
  const isAvyaya = key === "avyaya";
  document.body.classList.toggle("is-home", isHome);

  const homeSec = el("section-home");
  const placeholder = el("section-placeholder");
  const avyayaSec = el("section-avyaya");
  document.querySelectorAll("main > *:not(#section-home):not(#section-placeholder):not(#section-avyaya):not(#ap-hud-root):not(#vs-utility-root)").forEach((node) => {
    if (isDhatu) {
      if (node.classList.contains("view")) {
        node.classList.toggle("hidden", node.id !== `view-${currentMode}`);
      } else {
        node.classList.remove("hidden");
      }
    } else {
      node.classList.add("hidden");
    }
  });
  if (homeSec) {
    homeSec.classList.toggle("hidden", !isHome);
    if (isHome && window.SastrasvamHome && typeof window.SastrasvamHome.renderHome === "function") {
      window.SastrasvamHome.renderHome();
    }
  }
  if (avyayaSec) {
    avyayaSec.classList.toggle("hidden", !isAvyaya);
    if (isAvyaya && typeof window.initAvyayaView === "function") {
      window.initAvyayaView();
    }
  }
  if (placeholder) {
    placeholder.classList.toggle("hidden", isHome || isDhatu || isAvyaya);
    if (!isHome && !isDhatu && !isAvyaya) {
      el("placeholder-title").textContent = SECTION_INFO[key].title;
      el("placeholder-desc").textContent = SECTION_INFO[key].desc;
    }
  }
  if (window.SastrasvamAP) {
    window.SastrasvamAP.renderHud?.();
    window.SastrasvamAP.syncMasteryDisplays?.();
    window.SastrasvamAP.renderLockOverlays?.();
  }
  if (window.SastrasvamGrammarDecks && !isHome && !isDhatu && !isAvyaya) {
    window.SastrasvamGrammarDecks.renderActiveModule?.();
  }
}
window.navigateSection = navigateSection;

function initRouter() {
  document.querySelectorAll(".nav-tab").forEach((tab) => {
    tab.addEventListener("click", () => navigateSection(tab.dataset.section, true));
  });
  const backBtn = el("btn-back-dhatu");
  if (backBtn) backBtn.addEventListener("click", () => navigateSection("dhatu", true));
  window.addEventListener("popstate", () => {
    const slug = window.location.pathname.replace(/^\/|\/$/g, "") || "home";
    navigateSection(slug, false);
  });
  const initialSlug = window.location.pathname.replace(/^\/|\/$/g, "") || "home";
  navigateSection(initialSlug, false);
}"""

    if "window.navigateSection = navigateSection;" not in js:
        m = old_router_re.search(js)
        assert m, "Could not locate navigateSection / initRouter in app.js"
        js = js[: m.start()] + new_router + js[m.end() :]
        p.write_text(js, encoding="utf-8")
        print("app.js: routed / to Śāstrasvam Homepage & exposed window.navigateSection")
    else:
        print("app.js: homepage routing already installed")


def patch_anti_procrastination(root: Path) -> None:
    p = root / "anti_procrastination.js"
    if not p.exists():
        return
    js = read_norm(p)

    # 1. Return null from detectCurrentRouteDeck() on `/` or `/home` so HUD stays hidden on homepage
    old_detect = """  function detectCurrentRouteDeck() {
    const slug = window.location.pathname.replace(/^\\/|\\/$/g, "") || "dhatu";
    if (ALL_DECKS.includes(slug)) return slug;
    const avySec = document.getElementById("section-avyaya");
    if (avySec && !avySec.classList.contains("hidden")) return "avyaya";
    return "dhatu";
  }"""
    new_detect = """  function detectCurrentRouteDeck() {
    const slug = window.location.pathname.replace(/^\\/|\\/$/g, "");
    if (!slug || slug === "home") return null;
    if (ALL_DECKS.includes(slug)) return slug;
    const homeSec = document.getElementById("section-home");
    if (homeSec && !homeSec.classList.contains("hidden")) return null;
    const avySec = document.getElementById("section-avyaya");
    if (avySec && !avySec.classList.contains("hidden")) return "avyaya";
    return "dhatu";
  }"""
    if old_detect in js:
        js = js.replace(old_detect, new_detect, 1)

    # 2. Show combined mastery across all 6 decks in top-right pill when on `/` (Home)
    old_sync_home = """  function syncMasteryDisplays() {
    const slug = window.location.pathname.replace(/^\\/|\\/$/g, "") || "dhatu";
    const deck = ALL_DECKS.includes(slug) ? slug : "dhatu";
    const dhMastered = getMasteredCount("dhatu");
    const dhTotal = datasets.dhatu.length || 1142;
    const avMastered = getMasteredCount("avyaya");
    const avTotal = datasets.avyaya.length || 358;

    const topPill = document.getElementById("mastery-summary");
    if (topPill) {
      const defaults = { dhatu: 1142, avyaya: 358, tin: 65, sup: 65, krt: 85, taddhita: 85 };
      const m = getMasteredCount(deck);
      const tot = datasets[deck]?.length || defaults[deck] || 65;
      topPill.classList.add("ap-mastery-pill");
      topPill.innerHTML = `<span class="ap-mastery-count">${m} / ${tot} Mastered</span><span class="ap-mastery-rule">1× Easy · 2× Good</span>`;"""

    new_sync_home = """  function syncMasteryDisplays() {
    const rawSlug = window.location.pathname.replace(/^\\/|\\/$/g, "");
    const isHomeRoute = !rawSlug || rawSlug === "home";
    const deck = ALL_DECKS.includes(rawSlug) ? rawSlug : "dhatu";
    const dhMastered = getMasteredCount("dhatu");
    const dhTotal = datasets.dhatu.length || 1142;
    const avMastered = getMasteredCount("avyaya");
    const avTotal = datasets.avyaya.length || 358;

    const topPill = document.getElementById("mastery-summary");
    if (topPill) {
      const defaults = { dhatu: 1142, avyaya: 358, tin: 65, sup: 65, krt: 85, taddhita: 85 };
      topPill.classList.add("ap-mastery-pill");
      if (isHomeRoute) {
        const totalM = ALL_DECKS.reduce((acc, dk) => acc + getMasteredCount(dk), 0);
        const totalCards = ALL_DECKS.reduce((acc, dk) => acc + (datasets[dk]?.length || defaults[dk] || 0), 0);
        topPill.innerHTML = `<span class="ap-mastery-count">${totalM} / ${totalCards.toLocaleString()} Mastered</span><span class="ap-mastery-rule">All 6 Modules</span>`;
      } else {
        const m = getMasteredCount(deck);
        const tot = datasets[deck]?.length || defaults[deck] || 65;
        topPill.innerHTML = `<span class="ap-mastery-count">${m} / ${tot} Mastered</span><span class="ap-mastery-rule">1× Easy · 2× Good</span>`;
      }"""

    if old_sync_home in js:
        js = js.replace(old_sync_home, new_sync_home, 1)

    # 3. Also guard keyboard 1-4 grading when on home (detectCurrentRouteDeck() returns null -> already guarded!)
    # Refresh homepage progress cards once datasets finish loading!
    if "window.SastrasvamHome?.syncHomeIfVisible?.();" not in js:
        js = js.replace(
            "    tryAutoRestoreOpenSession();",
            "    window.SastrasvamHome?.syncHomeIfVisible?.();\n    tryAutoRestoreOpenSession();",
            1,
        )

    p.write_text(js, encoding="utf-8")
    print("anti_procrastination.js: made Home route clean (hides HUD on /, shows total mastery across all 6 decks in top-right pill)")


def patch_styles_css(root: Path) -> None:
    p = root / "styles.css"
    if not p.exists():
        return
    css = read_norm(p)
    marker = "/* ==================== Śāstrasvam Luminous Homepage (/) ==================== */"
    if marker in css:
        css = css[: css.index(marker)].rstrip() + "\n\n" + HOMEPAGE_CSS.strip() + "\n"
    else:
        css = css.rstrip() + "\n\n" + HOMEPAGE_CSS.strip() + "\n"
    p.write_text(css, encoding="utf-8")
    print("styles.css: added Luminous Homepage styling (Midnight Gold + Warm Ivory Light mode)")


def patch_sw_js(root: Path) -> None:
    p = root / "sw.js"
    if not p.exists():
        return
    sw = read_norm(p)
    if '"/homepage.js"' not in sw:
        if '"/grammar_decks.js"' in sw:
            sw = sw.replace('"/grammar_decks.js"', '"/grammar_decks.js",\n  "/homepage.js"', 1)
        elif '"/sastrasvam_peak.js"' in sw:
            sw = sw.replace('"/sastrasvam_peak.js"', '"/sastrasvam_peak.js",\n  "/homepage.js"', 1)
    m = re.search(r'const CACHE_NAME = "sastrasvam-v(\d+)";', sw)
    if m:
        cur_v = int(m.group(1))
        next_v = max(cur_v, 44)
        if next_v != cur_v:
            sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', f'const CACHE_NAME = "sastrasvam-v{next_v}";', sw)
        print(f"sw.js: precached /homepage.js & ensured cache sastrasvam-v{next_v}")
    p.write_text(sw, encoding="utf-8")


def main() -> None:
    root = locate_repo_root()
    print(f"Repository root: {root}")

    hp_js = root / "homepage.js"
    hp_js.write_text(HOMEPAGE_JS.strip() + "\n", encoding="utf-8")
    print(f"homepage.js: wrote {hp_js.stat().st_size:,} bytes")

    patch_index_html(root)
    patch_app_js(root)
    patch_anti_procrastination(root)
    patch_styles_css(root)
    patch_sw_js(root)

    print("\nDONE! Śāstrasvam now opens to an enlightening, VakYatra-inspired Homepage at /.")
    print("Deploy live with:")
    print("  git add .")
    print('  git commit -m "Add enlightening VakYatra-style Homepage & brand showcase at /"')
    print("  git push")


if __name__ == "__main__":
    main()
