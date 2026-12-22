/* =========================================================================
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
})();
