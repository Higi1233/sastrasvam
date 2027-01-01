/* =========================================================================
 * Śāstrasvam — Phase 3: 22 Upasarga Combinator & Semantic Shift Lab (/upasarga)
 * =========================================================================
 * Multiplies vocabulary leverage 5× from roots you already know:
 *   • Tab 1: Combinator Matrix — Browse by Dhātu (see 1 root shift across
 *     up to 8 upasargas!) OR by Upasarga (all 22 Prādayaḥ), with fused Laṭ,
 *     IAST, shifted meaning, Kṛdanta derivatives, Pāṇini voice/sandhi sūtra,
 *     Sanskrit audio, and 1-tap "Open Root Card →".
 *   • Tab 2: Semantic Shift Drill — MCQ + ⌨ Typed Recall (IAST→Devanāgarī)
 *     with contrastive diagnostics explaining what your chosen upasarga
 *     actually produces vs the target upasarga!
 *   • Tab 3: Complete 22-Upasarga (प्रादयः) Pāṇinian Reference Grid.
 * ========================================================================= */
(function () {
  const UPASARGAS = [
  {
    "id": "pra",
    "dev": "प्र",
    "iast": "pra",
    "force": "Forth, forward, excess, excellence, beginning",
    "sa": "प्रकर्षे / आधिक्ये / आरम्भे",
    "sandhi": "प्र + ए/ओ-verb → Pararūpa (प्रेजते, 6.1.94); causes णत्व on न् (प्रणमति, 8.4.14)",
    "ex": "प्रहरति (strikes), प्राप्नोति (attains)"
  },
  {
    "id": "para",
    "dev": "परा",
    "iast": "parā",
    "force": "Away, back, reversal, defeat, supremacy",
    "sa": "प्रातिलोम्ये / तिरस्कारे",
    "sandhi": "Causes णत्व on न् (परायणम्); reverses root sense",
    "ex": "पराजयते (defeats), पराभवति (overcomes)"
  },
  {
    "id": "apa",
    "dev": "अप",
    "iast": "apa",
    "force": "Away, off, down, negation, harm/impropriety",
    "sa": "वियोगे / अपकारे / निषेधे",
    "sandhi": "Often contrasts directly with उप (अपकरोति vs उपकरोति)",
    "ex": "अपहरति (steals/removes), अपवदति (censures)"
  },
  {
    "id": "sam",
    "dev": "सम्",
    "iast": "sam",
    "force": "Together, completely, well, perfection",
    "sa": "सङ्गतौ / सम्यगर्थे",
    "sandhi": "म् → ं before consonants (8.3.23), or homorganic nasal (सङ्गच्छते); सुट् before कृ (संस्करोति, 6.1.137)",
    "ex": "संहरति (withdraws), सङ्गच्छते (unites)"
  },
  {
    "id": "anu",
    "dev": "अनु",
    "iast": "anu",
    "force": "After, along, following, imitation, experience",
    "sa": "पश्चादर्थे / सादृश्ये",
    "sandhi": "उ → व् before dissimilar vowel (अन्वेति, अन्वयः, 6.1.77)",
    "ex": "अनुभवति (experiences), अनुगच्छति (follows)"
  },
  {
    "id": "ava",
    "dev": "अव",
    "iast": "ava",
    "force": "Down, off, away, disregard, clear comprehension",
    "sa": "अधोगतौ / अवज्ञायां / ज्ञाने",
    "sandhi": "अव + गम् = deeply understand; अव + ज्ञा = disrespect",
    "ex": "अवगच्छति (understands), अवतरति (descends)"
  },
  {
    "id": "nis",
    "dev": "निस्",
    "iast": "nis",
    "force": "Out, forth, completely devoid of, certainty",
    "sa": "बहिर्भावे / निश्चये / अभावे",
    "sandhi": "स् → श् before च्/छ् (निश्चयः), ष् before क्/प्/ट् (निष्क्रामति), र् before voiced sounds",
    "ex": "निष्क्रामति (exits), निश्चिनोति (resolves)"
  },
  {
    "id": "nir",
    "dev": "निर्",
    "iast": "nir",
    "force": "Out of, away from, free from, total negation",
    "sa": "निर्गमने / अभावे",
    "sandhi": "र् drops + vowel lengthens before र् (नीरोगः, 8.3.14 + 6.3.111); causes णत्व (निर्णयः)",
    "ex": "निर्गच्छति (departs), निरीक्षते (inspects)"
  },
  {
    "id": "dus",
    "dev": "दुस्",
    "iast": "dus",
    "force": "Bad, hard, difficult, painful",
    "sa": "कृच्छ्रे / निन्दायाम्",
    "sandhi": "स् → श् before च्/छ् (दुश्चरः), ष् before क्/प्/ट् (दुष्करः)",
    "ex": "दुष्करः (hard to do), दुश्चरति (acts wrongly)"
  },
  {
    "id": "dur",
    "dev": "दुर्",
    "iast": "dur",
    "force": "Difficult, evil, wicked, rare",
    "sa": "दौर्लभ्ये / दुष्टार्थे",
    "sandhi": "र् stays before voiced sounds (दुर्लभः, दुर्गमः); drops before र् with lengthening (दूरोहः)",
    "ex": "दुर्लभः (rare), दुर्गच्छति (falls into distress)"
  },
  {
    "id": "vi",
    "dev": "वि",
    "iast": "vi",
    "force": "Apart, distinctly, specially, intensely, opposite",
    "sa": "विशेषे / वियोगे / वैपरीत्ये",
    "sandhi": "इ → य् before dissimilar vowel (व्येति, व्याप्नोति); often shifts voice (विजयते, 1.3.19)",
    "ex": "विहरति (roams), विजानाति (discerns)"
  },
  {
    "id": "ang",
    "dev": "आङ् (आ)",
    "iast": "ā",
    "force": "Toward, hither, completely, up to, reversal",
    "sa": "अभिमुख्ये / मर्यादायां / ईषदर्थे",
    "sandhi": "आ + इ/उ → Guṇa (एति/आगच्छति); often reverses motion (गम् go → आगम् come; दा give → आदा take)",
    "ex": "आगच्छति (comes), आहरति (fetches/eats)"
  },
  {
    "id": "ni",
    "dev": "नि",
    "iast": "ni",
    "force": "Down, into, within, restraint, certainty",
    "sa": "नितरां / अधः / नियमे",
    "sandhi": "इ → य् before dissimilar vowel (न्यस्यति); triggers षत्व on स् (निषीदति, 8.3.65)",
    "ex": "निपतति (falls down), निवर्तते (turns back)"
  },
  {
    "id": "adhi",
    "dev": "अधि",
    "iast": "adhi",
    "force": "Over, upon, above, mastery, authority",
    "sa": "आधिपत्ये / उपरिभावे",
    "sandhi": "इ → य् before vowel (अध्ययनम्, अध्यात्मम्); turns स्था/आस्/शी transitive (1.4.46)",
    "ex": "अधिगच्छति (masters), अधितिष्ठति (presides over)"
  },
  {
    "id": "api",
    "dev": "अपि",
    "iast": "api",
    "force": "Upon, over, covering, closeness",
    "sa": "आच्छादने / सामीप्ये",
    "sandhi": "Initial अ often elides before धा/नह् (पिदधाति, पिनह्यति — भागुरिमते)",
    "ex": "अपिदधाति / पिदधाति (covers/veils)"
  },
  {
    "id": "ati",
    "dev": "अति",
    "iast": "ati",
    "force": "Beyond, across, surpassing, excess",
    "sa": "अतिक्रमे / आधिक्ये",
    "sandhi": "इ → य् before vowel (अत्येति, अत्यन्तः, 6.1.77)",
    "ex": "अतिक्रामति (transcends), अत्येति (outruns)"
  },
  {
    "id": "su",
    "dev": "सु",
    "iast": "su",
    "force": "Well, good, easily, beautifully, thoroughly",
    "sa": "सौष्ठवे / सुकरत्वे / पूजायाम्",
    "sandhi": "उ → व् before dissimilar vowel (स्वागतम्); triggers षत्व on स् (सुषुप्तिः)",
    "ex": "सुलभः (easily attained), सुचरति (acts nobly)"
  },
  {
    "id": "ut",
    "dev": "उत्",
    "iast": "ut",
    "force": "Up, upward, rising, out, prominence",
    "sa": "ऊर्ध्वगतौ / प्राबल्ये",
    "sandhi": "त् → द् before voiced (उद्भवति); द्+ह्→द्ध (उद्धरति, 8.4.62); drops स् of स्था (उत्तिष्ठति, 8.4.61)",
    "ex": "उत्तिष्ठति (rises), उद्धरति (uplifts)"
  },
  {
    "id": "abhi",
    "dev": "अभि",
    "iast": "abhi",
    "force": "Toward, facing, fully, intensely, around",
    "sa": "आभिमुख्ये / आधिक्ये",
    "sandhi": "इ + इ/ई → ई (अभीक्षते); इ → य् before other vowels (अभ्यस्यति); षत्व on स् (अभिषिञ्चति)",
    "ex": "अभिजानाति (recognizes), अभिभवति (overwhelms)"
  },
  {
    "id": "prati",
    "dev": "प्रति",
    "iast": "prati",
    "force": "Back, toward, against, in return, every",
    "sa": "प्रत्यावृत्तौ / प्रतिनिधाने / वीप्सायाम्",
    "sandhi": "इ → य् before dissimilar vowel (प्रत्येति); इ + ई → ई (प्रतीक्षते)",
    "ex": "प्रतीक्षते (awaits), प्रतिजानाति (vows)"
  },
  {
    "id": "pari",
    "dev": "परि",
    "iast": "pari",
    "force": "Around, completely, all-round, avoiding",
    "sa": "सर्वतोभावे / वर्जने",
    "sandhi": "इ → य् before vowel (पर्याप्नोति, पर्यवस्थितः); triggers णत्व (परिणयति) & षत्व (परिषद्)",
    "ex": "परिहरति (avoids), परीक्षते (examines)"
  },
  {
    "id": "upa",
    "dev": "उप",
    "iast": "upa",
    "force": "Near, toward, under, assisting, approaching",
    "sa": "सामीप्ये / उपकारे / आरम्भे",
    "sandhi": "अ + इ → ए (उपैति/उपेक्षते); अ + ओ-verb → Pararūpa (उपोषति, 6.1.94)",
    "ex": "उपकरोति (helps), उपविशति (sits near)"
  }
];
  const COMBOS = [
  {
    "root": "हृञ्",
    "root_base": "हृ",
    "root_mean": "to carry / take",
    "up": "pra",
    "form": "प्रहरति",
    "meaning": "strikes, attacks, deals a blow",
    "krt": "प्रहारः (blow) · प्रहृत्य",
    "note": "Classic kārikā: प्रहाराहारसंहारविहारपरिहारवत् — प्र shifts 'take' → 'strike'."
  },
  {
    "root": "हृञ्",
    "root_base": "हृ",
    "root_mean": "to carry / take",
    "up": "ang",
    "form": "आहरति",
    "meaning": "fetches, brings near, eats (nourishment)",
    "krt": "आहारः (food) · आहृत्य",
    "note": "आङ् ('toward oneself') turns 'carry' into 'bring hither / partake of food'."
  },
  {
    "root": "हृञ्",
    "root_base": "हृ",
    "root_mean": "to carry / take",
    "up": "sam",
    "form": "संहरति",
    "meaning": "withdraws, contracts, dissolves (pralaya)",
    "krt": "संहारः (dissolution) · संहृत्य",
    "note": "सम् ('together') turns 'take' into 'gather back / dissolve into unity'."
  },
  {
    "root": "हृञ्",
    "root_base": "हृ",
    "root_mean": "to carry / take",
    "up": "vi",
    "form": "विहरति",
    "meaning": "roams joyfully, sports, strolls",
    "krt": "विहारः (stroll/monastery) · विहृत्य",
    "note": "वि ('widely/freely') transforms 'carry' into 'roam at leisure'."
  },
  {
    "root": "हृञ्",
    "root_base": "हृ",
    "root_mean": "to carry / take",
    "up": "pari",
    "form": "परिहरति",
    "meaning": "avoids, shuns, remedies, refutes",
    "krt": "परिहारः (remedy/avoidance) · परिहृत्य",
    "note": "परि ('all around/bypassing') turns 'carry' into 'steer around / resolve'."
  },
  {
    "root": "हृञ्",
    "root_base": "हृ",
    "root_mean": "to carry / take",
    "up": "ut",
    "form": "उद्धरति",
    "meaning": "lifts up, rescues, delivers, quotes",
    "krt": "उद्धारः (deliverance) · उद्धृत्य",
    "note": "उत् + हृ → उद् + ध् (Pūrvasavarṇa Pāṇ. 8.4.62) → उद्धरति (Gītā 6.5)."
  },
  {
    "root": "हृञ्",
    "root_base": "हृ",
    "root_mean": "to carry / take",
    "up": "apa",
    "form": "अपहरति",
    "meaning": "carries off, steals, takes away",
    "krt": "अपहारः (theft) · अपहृत्य",
    "note": "अप ('away/improperly') shifts 'take' → 'steal / remove'."
  },
  {
    "root": "हृञ्",
    "root_base": "हृ",
    "root_mean": "to carry / take",
    "up": "upa",
    "form": "उपहरति",
    "meaning": "offers respectfully, presents a gift",
    "krt": "उपहारः (gift/offering) · उपहृत्य",
    "note": "उप ('near/humbly') turns 'bring' into 'offer as a gift'."
  },
  {
    "root": "गमॢ",
    "root_base": "गम्",
    "root_mean": "to go",
    "up": "ang",
    "form": "आगच्छति",
    "meaning": "comes, arrives, returns hither",
    "krt": "आगमः (arrival/scripture) · आगत्य",
    "note": "आङ् reverses directional motion: 'go' → 'come'."
  },
  {
    "root": "गमॢ",
    "root_base": "गम्",
    "root_mean": "to go",
    "up": "nir",
    "form": "निर्गच्छति",
    "meaning": "goes out, departs, emerges",
    "krt": "निर्गमः (exit) · निर्गत्य",
    "note": "निर् ('out of') marks outward departure."
  },
  {
    "root": "गमॢ",
    "root_base": "गम्",
    "root_mean": "to go",
    "up": "anu",
    "form": "अनुगच्छति",
    "meaning": "follows behind, conforms to",
    "krt": "अनुगमः (following) · अनुगत्य",
    "note": "अनु ('after') shifts 'go' → 'follow'."
  },
  {
    "root": "गमॢ",
    "root_base": "गम्",
    "root_mean": "to go",
    "up": "ava",
    "form": "अवगच्छति",
    "meaning": "understands, comprehends clearly",
    "krt": "अवगमः (comprehension) · अवगत्य",
    "note": "Motion roots with अव/अधि denote intellectual grasp ('to go into' = understand)."
  },
  {
    "root": "गमॢ",
    "root_base": "गम्",
    "root_mean": "to go",
    "up": "adhi",
    "form": "अधिगच्छति",
    "meaning": "attains, masters, studies thoroughly",
    "krt": "अधिगमः (mastery) · अधिगत्य",
    "note": "अधि ('over/mastery') turns 'go' → 'master / attain' (Gītā 2.71)."
  },
  {
    "root": "गमॢ",
    "root_base": "गम्",
    "root_mean": "to go",
    "up": "sam",
    "form": "सङ्गच्छते",
    "meaning": "meets, unites, harmonizes with",
    "krt": "सङ्गमः (confluence) · सङ्गत्य",
    "note": "Takes Ātmanepada after सम् when intransitive (Pāṇ. 1.3.29 समो गम्यृच्छिप्रच्छि...)."
  },
  {
    "root": "गमॢ",
    "root_base": "गम्",
    "root_mean": "to go",
    "up": "upa",
    "form": "उपगच्छति",
    "meaning": "approaches (a teacher), undergoes",
    "krt": "उपगमः (approach) · उपगत्य",
    "note": "उप ('near') denotes approaching respectfully for refuge or instruction."
  },
  {
    "root": "ष्ठा",
    "root_base": "स्था",
    "root_mean": "to stand",
    "up": "ut",
    "form": "उत्तिष्ठति",
    "meaning": "rises up, awakens, strives heroically",
    "krt": "उत्थानम् (arising) · उत्थाय",
    "note": "उत् + स्था drops स् by Pāṇ. 8.4.61 (उदः स्थास्तम्भोः पूर्वस्य) → उत्तिष्ठति (Kaṭha 1.3.14)!"
  },
  {
    "root": "ष्ठा",
    "root_base": "स्था",
    "root_mean": "to stand",
    "up": "prati",
    "form": "प्रतितिष्ठति",
    "meaning": "becomes firmly established / grounded",
    "krt": "प्रतिष्ठा (firm foundation) · प्रतिष्ठाप्य",
    "note": "प्रति ('firmly in place') yields spiritual steadfastness (Gītā 2.57)."
  },
  {
    "root": "ष्ठा",
    "root_base": "स्था",
    "root_mean": "to stand",
    "up": "anu",
    "form": "अनुतिष्ठति",
    "meaning": "performs, practices, executes a duty",
    "krt": "अनुष्ठानम् (practice) · अनुष्ठाय",
    "note": "अनु ('along with') turns 'stand' → 'carry out a vow/discipline'."
  },
  {
    "root": "ष्ठा",
    "root_base": "स्था",
    "root_mean": "to stand",
    "up": "upa",
    "form": "उपतिष्ठते",
    "meaning": "worships, attends upon, approaches",
    "krt": "उपस्थानम् (reverent attendance) · उपस्थाय",
    "note": "Takes Ātmanepada by Pāṇ. 1.3.25 (उपान्मन्त्रकरणे) when meaning 'worship/attend'."
  },
  {
    "root": "ष्ठा",
    "root_base": "स्था",
    "root_mean": "to stand",
    "up": "ava",
    "form": "अवतिष्ठते",
    "meaning": "abides steadily, remains poised",
    "krt": "अवस्था (state/condition) · अवस्थाय",
    "note": "Takes Ātmanepada after अव by Pāṇ. 1.3.22 (समवप्रविभ्यः स्थः)."
  },
  {
    "root": "ष्ठा",
    "root_base": "स्था",
    "root_mean": "to stand",
    "up": "adhi",
    "form": "अधितिष्ठति",
    "meaning": "presides over, governs, dwells upon",
    "krt": "अधिष्ठानम् (substratum) · अधिष्ठाय",
    "note": "अधि + स्था takes Accusative of location by Pāṇ. 1.4.46 (अधिशीङ्स्थासां कर्म)."
  },
  {
    "root": "डुकृञ्",
    "root_base": "कृ",
    "root_mean": "to do / make",
    "up": "upa",
    "form": "उपकरोति",
    "meaning": "helps, benefits, renders service",
    "krt": "उपकारः (kindness) · उपकृत्य",
    "note": "उप ('favorably toward') turns 'do' → 'do good / assist'."
  },
  {
    "root": "डुकृञ्",
    "root_base": "कृ",
    "root_mean": "to do / make",
    "up": "apa",
    "form": "अपकरोति",
    "meaning": "harms, wrongs, injures",
    "krt": "अपकारः (harm) · अपकृत्य",
    "note": "Direct opposite of उपकरोति (अप = 'off / against')."
  },
  {
    "root": "डुकृञ्",
    "root_base": "कृ",
    "root_mean": "to do / make",
    "up": "sam",
    "form": "संस्करोति",
    "meaning": "refines, purifies, consecrates",
    "krt": "संस्कारः (refinement/impression) · संस्कृत्य",
    "note": "Inserts सुट् (स्) by Pāṇ. 6.1.137 (सम्पर्युपेभ्यः करोतौ भूषणे) → संस्कृतम्!"
  },
  {
    "root": "डुकृञ्",
    "root_base": "कृ",
    "root_mean": "to do / make",
    "up": "anu",
    "form": "अनुकरोति",
    "meaning": "imitates, emulates, follows example",
    "krt": "अनुकरणम् (imitation) · अनुकृत्य",
    "note": "अनु ('after/like') turns 'do' → 'imitate'."
  },
  {
    "root": "डुकृञ्",
    "root_base": "कृ",
    "root_mean": "to do / make",
    "up": "prati",
    "form": "प्रतिकरोति",
    "meaning": "counteracts, remedies, retaliates",
    "krt": "प्रतिकारः (remedy) · प्रतिकृत्य",
    "note": "प्रति ('against/in return') shifts 'do' → 'counter / remedy'."
  },
  {
    "root": "डुकृञ्",
    "root_base": "कृ",
    "root_mean": "to do / make",
    "up": "vi",
    "form": "विकरोति",
    "meaning": "modifies, transforms, agitates",
    "krt": "विकारः (modification) · विकृत्य",
    "note": "वि ('apart/change') produces Sāṅkhya term विकार (transformation)."
  },
  {
    "root": "डुकृञ्",
    "root_base": "कृ",
    "root_mean": "to do / make",
    "up": "adhi",
    "form": "अधिकरोति",
    "meaning": "authorizes, governs, introduces a topic",
    "krt": "अधिकारः (authority/heading) · अधिकृत्य",
    "note": "Key Pāṇinian technical term: अधिकार-सूत्र (governing heading rule)."
  },
  {
    "root": "डुदाञ्",
    "root_base": "दा",
    "root_mean": "to give",
    "up": "ang",
    "form": "आदत्ते",
    "meaning": "takes, receives, accepts",
    "krt": "आदानम् (receiving) · आदाय",
    "note": "आङ् reverses 'give' → 'take', obligatorily taking Ātmanepada (Pāṇ. 1.3.20 आङो दोऽनास्यविहरणे)!"
  },
  {
    "root": "डुदाञ्",
    "root_base": "दा",
    "root_mean": "to give",
    "up": "pra",
    "form": "प्रददाति",
    "meaning": "bestows generously, grants",
    "krt": "प्रदानम् (gift) · प्रदाय",
    "note": "प्र intensifies generosity of giving."
  },
  {
    "root": "डुदाञ्",
    "root_base": "दा",
    "root_mean": "to give",
    "up": "sam",
    "form": "सम्प्रददाति",
    "meaning": "hands down (tradition), bequeaths",
    "krt": "सम्प्रदायः (living lineage) · सम्प्रदाय",
    "note": "सम् + प्र + दा gives the classical term सम्प्रदाय (authentic lineage)."
  },
  {
    "root": "डुधाञ्",
    "root_base": "धा",
    "root_mean": "to place / hold",
    "up": "vi",
    "form": "विधत्ते",
    "meaning": "ordains, prescribes, performs",
    "krt": "विधिः (injunction) · विधाय",
    "note": "वि + धा yields Vedic/Pāṇinian विधि (positive prescription)."
  },
  {
    "root": "डुधाञ्",
    "root_base": "धा",
    "root_mean": "to place / hold",
    "up": "sam",
    "form": "सन्धत्ते",
    "meaning": "joins, unites, reconciles, aims",
    "krt": "सन्धिः (junction/euphony) · सन्धाय",
    "note": "सम् + धा is the exact etymology of सन्धि (euphonic combination)!"
  },
  {
    "root": "डुधाञ्",
    "root_base": "धा",
    "root_mean": "to place / hold",
    "up": "abhi",
    "form": "अभिधत्ते",
    "meaning": "names, denotes, expresses directly",
    "krt": "अभिधा / अभिधानम् (name) · अभिधाय",
    "note": "अभि ('toward/expressly') shifts 'place' → 'name/designate'."
  },
  {
    "root": "डुधाञ्",
    "root_base": "धा",
    "root_mean": "to place / hold",
    "up": "ava",
    "form": "अवधत्ते",
    "meaning": "pays close attention, concentrates",
    "krt": "अवधानम् (attentiveness) · अवधाय",
    "note": "अव ('firmly down') yields focused attention (अवधान)."
  },
  {
    "root": "डुधाञ्",
    "root_base": "धा",
    "root_mean": "to place / hold",
    "up": "api",
    "form": "अपिदधाति",
    "meaning": "covers over, conceals, veils",
    "krt": "अपिहितम् (veiled, Īśā 15) · अपिधाय",
    "note": "अपि often drops initial अ (पिदधाति); past participle becomes अपिहितम् (7.4.42)."
  },
  {
    "root": "डुधाञ्",
    "root_base": "धा",
    "root_mean": "to place / hold",
    "up": "ni",
    "form": "निदधाति",
    "meaning": "deposits, treasures, lays down",
    "krt": "निधिः (treasury, VSN #806) · निधाय",
    "note": "नि ('down inside') gives निधि (stored treasure)."
  },
  {
    "root": "णीञ्",
    "root_base": "नी",
    "root_mean": "to lead",
    "up": "ang",
    "form": "आनयति",
    "meaning": "brings hither, fetches",
    "krt": "आनयनम् (bringing) · आनीय",
    "note": "आङ् reverses 'lead away' → 'bring here'."
  },
  {
    "root": "णीञ्",
    "root_base": "नी",
    "root_mean": "to lead",
    "up": "pra",
    "form": "प्रणयति",
    "meaning": "composes (a treatise), establishes, loves",
    "krt": "प्रणयः (affection) · प्रणीय",
    "note": "प्र triggers retroflexion न् → ण् (Pāṇ. 8.4.14 उपसर्गादसमासेऽपि णोपदेशस्य)."
  },
  {
    "root": "णीञ्",
    "root_base": "नी",
    "root_mean": "to lead",
    "up": "vi",
    "form": "विनयति",
    "meaning": "trains, disciplines, removes pride",
    "krt": "विनयः (humility/discipline) · विनीय",
    "note": "वि + नी yields विनय (cultured humility)."
  },
  {
    "root": "णीञ्",
    "root_base": "नी",
    "root_mean": "to lead",
    "up": "upa",
    "form": "उपनयते",
    "meaning": "initiates a student (Upanayana)",
    "krt": "उपनयनम् (initiation) · उपनीय",
    "note": "Takes Ātmanepada by Pāṇ. 1.3.36 (सम्माननोत्सञ्जनाचार्यकरण...) for sacred initiation!"
  },
  {
    "root": "णीञ्",
    "root_base": "नी",
    "root_mean": "to lead",
    "up": "pari",
    "form": "परिणयति",
    "meaning": "marries (leads around the sacred fire)",
    "krt": "परिणयः (wedding) · परिणीय",
    "note": "परि triggers णत्व (न् → ण्, 8.4.14) → परिणयति."
  },
  {
    "root": "णीञ्",
    "root_base": "नी",
    "root_mean": "to lead",
    "up": "nir",
    "form": "निर्णयति",
    "meaning": "decides, settles conclusively",
    "krt": "निर्णयः (verdict/conclusion) · निर्णीय",
    "note": "निर् triggers णत्व → निर्णयति (to settle a debate)."
  },
  {
    "root": "भू",
    "root_base": "भू",
    "root_mean": "to be / become",
    "up": "anu",
    "form": "अनुभवति",
    "meaning": "experiences directly, realizes",
    "krt": "अनुभवः (direct experience) · अनुभूय",
    "note": "अनु ('along with') turns 'be' into 'experience firsthand'."
  },
  {
    "root": "भू",
    "root_base": "भू",
    "root_mean": "to be / become",
    "up": "pra",
    "form": "प्रभवति",
    "meaning": "originates, prevails, is capable of",
    "krt": "प्रभवः (origin, VSN #34) · प्रभूय",
    "note": "प्र + भू governs Ablative of source (Pāṇ. 1.4.31 भुवः प्रभवः)."
  },
  {
    "root": "भू",
    "root_base": "भू",
    "root_mean": "to be / become",
    "up": "ut",
    "form": "उद्भवति",
    "meaning": "arises, manifests, incarnates",
    "krt": "उद्भवः (glorious birth, VSN #790) · उद्भूय",
    "note": "उत् → उद् before voiced भ् (Jaśtva 8.2.39)."
  },
  {
    "root": "भू",
    "root_base": "भू",
    "root_mean": "to be / become",
    "up": "abhi",
    "form": "अभिभवति",
    "meaning": "overpowers, transcends, eclipses",
    "krt": "अभिभवः (overpowering) · अभिभूय",
    "note": "अभि ('over/against') shifts 'be' → 'subdue / overpower' (Gītā 14.10)."
  },
  {
    "root": "भू",
    "root_base": "भू",
    "root_mean": "to be / become",
    "up": "para",
    "form": "पराभवति",
    "meaning": "defeats, humbles, overcomes",
    "krt": "पराभवः (defeat) · पराभूय",
    "note": "परा ('back/down') turns 'be' → 'bring down / defeat'."
  },
  {
    "root": "भू",
    "root_base": "भू",
    "root_mean": "to be / become",
    "up": "sam",
    "form": "सम्भवति",
    "meaning": "is born, arises, is possible",
    "krt": "सम्भवः (origin/possibility) · सम्भूय",
    "note": "Gītā 4.8: 'सम्भवामि युगे युगे' (I manifest age after age)."
  },
  {
    "root": "ज्ञा",
    "root_base": "ज्ञा",
    "root_mean": "to know",
    "up": "vi",
    "form": "विजानाति",
    "meaning": "discerns deeply, realizes experimentally",
    "krt": "विज्ञानम् (realized wisdom) · विज्ञाय",
    "note": "वि elevates theoretical ज्ञान into realized विज्ञान (Gītā 7.2)."
  },
  {
    "root": "ज्ञा",
    "root_base": "ज्ञा",
    "root_mean": "to know",
    "up": "anu",
    "form": "अनुजानाति",
    "meaning": "permits, consents, grants leave",
    "krt": "अनुज्ञा (permission) · अनुज्ञाय",
    "note": "अनु ('along with') turns 'know' → 'approve / authorize'."
  },
  {
    "root": "ज्ञा",
    "root_base": "ज्ञा",
    "root_mean": "to know",
    "up": "abhi",
    "form": "अभिजानाति",
    "meaning": "recognizes (something known before)",
    "krt": "अभिज्ञानम् (recognition) · अभिज्ञाय",
    "note": "Source of Kālidāsa's अभिज्ञानशाकुन्तलम् (Recognition of Śakuntalā)."
  },
  {
    "root": "ज्ञा",
    "root_base": "ज्ञा",
    "root_mean": "to know",
    "up": "ava",
    "form": "अवजानाति",
    "meaning": "disregards, looks down upon",
    "krt": "अवज्ञा (disrespect) · अवज्ञाय",
    "note": "Gītā 9.11: 'अवजानन्ति मां मूढाः' (the deluded disregard Me)."
  },
  {
    "root": "ज्ञा",
    "root_base": "ज्ञा",
    "root_mean": "to know",
    "up": "prati",
    "form": "प्रतिजानाति",
    "meaning": "solemnly vows, pledges, affirms",
    "krt": "प्रतिज्ञा (solemn vow) · प्रतिज्ञाय",
    "note": "Gītā 9.31: 'कौन्तेय प्रतिजानीहि न मे भक्तः प्रणश्यति'."
  },
  {
    "root": "विश",
    "root_base": "विश्",
    "root_mean": "to enter",
    "up": "pra",
    "form": "प्रविशति",
    "meaning": "enters inside, penetrates",
    "krt": "प्रवेशः (entrance) · प्रविश्य",
    "note": "Īśā 9: 'अन्धं तमः प्रविशन्ति'."
  },
  {
    "root": "विश",
    "root_base": "विश्",
    "root_mean": "to enter",
    "up": "upa",
    "form": "उपविशति",
    "meaning": "sits down calmly",
    "krt": "उपवेशनम् (sitting) · उपविश्य",
    "note": "उप ('down near') shifts 'enter' → 'take a seat'."
  },
  {
    "root": "विश",
    "root_base": "विश्",
    "root_mean": "to enter",
    "up": "ni",
    "form": "निविशते",
    "meaning": "settles in, rests steadily, camps",
    "krt": "निवेशः (settling/investment) · निविश्य",
    "note": "Obligatory Ātmanepada after नि by Pāṇ. 1.3.17 (नेर्विशः)!"
  },
  {
    "root": "विश",
    "root_base": "विश्",
    "root_mean": "to enter",
    "up": "ang",
    "form": "आविशति",
    "meaning": "pervades, inspires, enters deeply",
    "krt": "आवेशः (absorption/fervor) · आविश्य",
    "note": "Gītā 15.13: 'गामाविश्य च भूतानि धारयाम्यहमोजसा'."
  },
  {
    "root": "वृतु",
    "root_base": "वृत्",
    "root_mean": "to turn / exist",
    "up": "pra",
    "form": "प्रवर्तते",
    "meaning": "engages in action, commences, flows forth",
    "krt": "प्रवृत्तिः (active engagement) · प्रवृत्य",
    "note": "Forms the classic Vedāntic pair प्रवृत्ति (engagement) vs निवृत्ति (withdrawal)."
  },
  {
    "root": "वृतु",
    "root_base": "वृत्",
    "root_mean": "to turn / exist",
    "up": "ni",
    "form": "निवर्तते",
    "meaning": "turns back, abstains, ceases",
    "krt": "निवृत्तिः (renunciation/cessation) · निवृत्य",
    "note": "Taittirīya 2.4: 'यतो वाचो निवर्तन्ते' (whence words turn back)."
  },
  {
    "root": "वृतु",
    "root_base": "वृत्",
    "root_mean": "to turn / exist",
    "up": "anu",
    "form": "अनुवर्तते",
    "meaning": "follows, carries forward, persists",
    "krt": "अनुवृत्तिः (continuation in Pāṇini!) · अनुवृत्य",
    "note": "Key Aṣṭādhyāyī mechanism: अनुवृत्ति (carrying a word from an earlier sūtra)."
  },
  {
    "root": "वृतु",
    "root_base": "वृत्",
    "root_mean": "to turn / exist",
    "up": "pari",
    "form": "परिवर्तते",
    "meaning": "revolves, transforms, cycles",
    "krt": "परिवर्तनम् (transformation) · परिवृत्य",
    "note": "परि ('around') turns 'turn' → 'revolve / transform'."
  },
  {
    "root": "क्रमु",
    "root_base": "क्रम्",
    "root_mean": "to step / stride",
    "up": "ati",
    "form": "अतिक्रामति",
    "meaning": "transgresses, crosses beyond, surpasses",
    "krt": "अतिक्रमः (transgression) · अतिक्रम्य",
    "note": "Source of VSN #776 दुरतिक्रमः (whose cosmic law none can transgress)."
  },
  {
    "root": "क्रमु",
    "root_base": "क्रम्",
    "root_mean": "to step / stride",
    "up": "para",
    "form": "पराक्रामति",
    "meaning": "displays heroic valor, marches boldly",
    "krt": "पराक्रमः (valor, VSN #949) · पराक्रम्य",
    "note": "परा ('supremely') gives पराक्रम (irresistible prowess)."
  },
  {
    "root": "क्रमु",
    "root_base": "क्रम्",
    "root_mean": "to step / stride",
    "up": "upa",
    "form": "उपक्रमते",
    "meaning": "begins, initiates, sets out upon",
    "krt": "उपक्रमः (commencement) · उपक्रम्य",
    "note": "Takes Ātmanepada by Pāṇ. 1.3.42 (प्रोपाभ्यां समर्थाभ्याम्) in the sense of 'commence'!"
  },
  {
    "root": "क्रमु",
    "root_base": "क्रम्",
    "root_mean": "to step / stride",
    "up": "nis",
    "form": "निष्क्रामति",
    "meaning": "steps out, exits, departs",
    "krt": "निष्क्रमः (exit) · निष्क्रम्य",
    "note": "निस् + क् → निष् (Pāṇ. 8.3.41 इदुदुपधस्य चाप्रत्ययस्य)."
  },
  {
    "root": "ईक्ष",
    "root_base": "ईक्ष्",
    "root_mean": "to see / look",
    "up": "apa",
    "form": "अपेक्षते",
    "meaning": "expects, requires, depends on",
    "krt": "अपेक्षा (expectation/need) · अपेक्ष्य",
    "note": "अप + ईक्ष् → Guṇa (अ+ई = ए, 6.1.87) → अपेक्षते."
  },
  {
    "root": "ईक्ष",
    "root_base": "ईक्ष्",
    "root_mean": "to see / look",
    "up": "upa",
    "form": "उपेक्षते",
    "meaning": "overlooks, remains equanimous / ignores",
    "krt": "उपेक्षा (equanimity/neglect) · उपेक्ष्य",
    "note": "उप + ईक्ष् → Guṇa → उपेक्षते (Yoga Sūtra 1.33 'मैत्रीकरुणामुदितोपेक्षाणाम्')."
  },
  {
    "root": "ईक्ष",
    "root_base": "ईक्ष्",
    "root_mean": "to see / look",
    "up": "pari",
    "form": "परीक्षते",
    "meaning": "examines thoroughly, tests",
    "krt": "परीक्षा (examination) · परीक्ष्य",
    "note": "परि + ईक्ष् → Savarṇa-Dīrgha (इ+ई = ई, 6.1.101) → परीक्षते."
  },
  {
    "root": "ईक्ष",
    "root_base": "ईक्ष्",
    "root_mean": "to see / look",
    "up": "prati",
    "form": "प्रतीक्षते",
    "meaning": "waits for, anticipates eagerly",
    "krt": "प्रतीक्षा (awaiting) · प्रतीक्ष्य",
    "note": "प्रति + ईक्ष् → Savarṇa-Dīrgha (6.1.101) → प्रतीक्षते."
  },
  {
    "root": "ईक्ष",
    "root_base": "ईक्ष्",
    "root_mean": "to see / look",
    "up": "sam",
    "form": "समीक्षते",
    "meaning": "reviews carefully, investigates",
    "krt": "समीक्षा (critical review) · समीक्ष्य",
    "note": "सम् ('thoroughly') + ईक्ष् = careful critical review."
  },
  {
    "root": "ईक्ष",
    "root_base": "ईक्ष्",
    "root_mean": "to see / look",
    "up": "nir",
    "form": "निरीक्षते",
    "meaning": "observes closely, inspects",
    "krt": "निरीक्षणम् (inspection) · निरीक्ष्य",
    "note": "Gītā 1.22: 'यावदेतान्निरीक्षेऽहम्' (while I observe them)."
  },
  {
    "root": "इण्",
    "root_base": "इ",
    "root_mean": "to go",
    "up": "upa",
    "form": "उपैति",
    "meaning": "attains, approaches, reaches",
    "krt": "उपायः (means/method) · उपेत्य",
    "note": "उप + एति → Vṛddhi (अ+ए = ऐ, 6.1.88; Pararūpa blocked by 6.1.89 एत्येधत्यूठ्सु!) → उपैति."
  },
  {
    "root": "इण्",
    "root_base": "इ",
    "root_mean": "to go",
    "up": "pra",
    "form": "प्रैति",
    "meaning": "goes forth, departs from this world",
    "krt": "प्रेत्य (after death, Īśā 3)",
    "note": "प्र + एति → Vṛddhi by Pāṇ. 6.1.89 (एत्येधत्यूठ्सु) → प्रैति!"
  },
  {
    "root": "इण्",
    "root_base": "इ",
    "root_mean": "to go",
    "up": "ati",
    "form": "अत्येति",
    "meaning": "surpasses, outruns, transcends",
    "krt": "अत्ययः (passing away) · अतीत्य",
    "note": "अति + एति → Yaṇ (6.1.77) → अत्येति (Īśā 4 'तद्धावतोऽन्यानत्येति')."
  },
  {
    "root": "इण्",
    "root_base": "इ",
    "root_mean": "to go",
    "up": "anu",
    "form": "अन्वेति",
    "meaning": "follows logically, connects syntactically",
    "krt": "अन्वयः (prose syntax) · अन्वेत्य",
    "note": "अनु + एति → Yaṇ (6.1.77) → अन्वेति."
  },
  {
    "root": "आपॢ",
    "root_base": "आप्",
    "root_mean": "to obtain / pervade",
    "up": "pra",
    "form": "प्राप्नोति",
    "meaning": "attains, reaches, achieves",
    "krt": "प्राप्तिः (attainment) · प्राप्य",
    "note": "प्र + आप् → Savarṇa-Dīrgha (6.1.101) → प्राप्नोति."
  },
  {
    "root": "आपॢ",
    "root_base": "आप्",
    "root_mean": "to obtain / pervade",
    "up": "vi",
    "form": "व्याप्नोति",
    "meaning": "pervades completely, fills",
    "krt": "व्याप्तिः (invariable concomitance) · व्याप्य",
    "note": "वि + आप् → Yaṇ (6.1.77) → व्याप्नोति (foundation of Nyāya logic व्याप्ति)."
  },
  {
    "root": "आपॢ",
    "root_base": "आप्",
    "root_mean": "to obtain / pervade",
    "up": "sam",
    "form": "समाप्नोति",
    "meaning": "completes, concludes thoroughly",
    "krt": "समाप्तिः (completion) · समाप्य",
    "note": "सम् ('completely') + आप् = bring to full completion."
  },
  {
    "root": "आपॢ",
    "root_base": "आप्",
    "root_mean": "to obtain / pervade",
    "up": "pari",
    "form": "पर्याप्नोति",
    "meaning": "suffices, encompasses fully",
    "krt": "पर्याप्तम् (sufficient) · पर्याप्य",
    "note": "परि + आप् → Yaṇ (6.1.77) → पर्याप्तम् (Gītā 1.10)."
  },
  {
    "root": "युजिर्",
    "root_base": "युज्",
    "root_mean": "to join / yoke",
    "up": "pra",
    "form": "प्रयुङ्क्ते",
    "meaning": "employs, applies, utters a word",
    "krt": "प्रयोगः (usage/experiment) · प्रयुज्य",
    "note": "प्र + युज् yields प्रयोग (practical application / grammatical usage)."
  },
  {
    "root": "युजिर्",
    "root_base": "युज्",
    "root_mean": "to join / yoke",
    "up": "ni",
    "form": "नियुनक्ति",
    "meaning": "appoints, enjoins, assigns a duty",
    "krt": "नियोगः (appointment) · नियुज्य",
    "note": "Gītā 3.1: 'तत्किं कर्मणि घोरे मां नियोजयसि केशव'."
  },
  {
    "root": "युजिर्",
    "root_base": "युज्",
    "root_mean": "to join / yoke",
    "up": "vi",
    "form": "वियुनक्ति",
    "meaning": "separates, disconnects",
    "krt": "वियोगः (separation) · वियुज्य",
    "note": "वि reverses 'join' → 'separate' (Gītā 6.23 'दुःखसंयोगवियोगम्')."
  },
  {
    "root": "युजिर्",
    "root_base": "युज्",
    "root_mean": "to join / yoke",
    "up": "upa",
    "form": "उपयुङ्क्ते",
    "meaning": "utilizes, serves a useful purpose",
    "krt": "उपयोगः (utility) · उपयुज्य",
    "note": "उप ('toward service') yields उपयोग (usefulness)."
  },
  {
    "root": "क्षिप",
    "root_base": "क्षिप्",
    "root_mean": "to throw / cast",
    "up": "sam",
    "form": "संक्षिपति",
    "meaning": "summarizes, abridges, condenses",
    "krt": "संक्षेपः (summary) · संक्षिप्य",
    "note": "सम् ('together') turns 'throw' → 'compress into a summary'."
  },
  {
    "root": "क्षिप",
    "root_base": "क्षिप्",
    "root_mean": "to throw / cast",
    "up": "vi",
    "form": "विक्षिपति",
    "meaning": "scatters, distracts the mind",
    "krt": "विक्षेपः (mental distraction) · विक्षिप्य",
    "note": "Key Vedānta/Yoga term: विक्षेप (projection/distraction of mind)."
  },
  {
    "root": "क्षिप",
    "root_base": "क्षिप्",
    "root_mean": "to throw / cast",
    "up": "ang",
    "form": "आक्षिपति",
    "meaning": "objects, raises a counter-argument",
    "krt": "आक्षेपः (objection) · आक्षिप्य",
    "note": "Core Śāstra debate term: आक्षेप (objection) vs समाधान (resolution)."
  },
  {
    "root": "क्षिप",
    "root_base": "क्षिप्",
    "root_mean": "to throw / cast",
    "up": "ni",
    "form": "निक्षिपति",
    "meaning": "deposits safely, entrusts",
    "krt": "निक्षेपः (deposit/trust) · निक्षिप्य",
    "note": "नि ('down securely') turns 'cast' → 'deposit in trust'."
  },
  {
    "root": "वद",
    "root_base": "वद्",
    "root_mean": "to speak",
    "up": "anu",
    "form": "अनुवदति",
    "meaning": "translates, restates, echoes",
    "krt": "अनुवादः (translation/restatement) · अनूद्य",
    "note": "अनु ('following after') turns 'speak' → 'translate / restate'."
  },
  {
    "root": "वद",
    "root_base": "वद्",
    "root_mean": "to speak",
    "up": "vi",
    "form": "विवदते",
    "meaning": "debates, disputes, argues",
    "krt": "विवादः (debate/dispute) · विवद्य",
    "note": "Takes Ātmanepada in mutual disputation (Pāṇ. 1.3.47 भासनोपसम्भाषाज्ञानयत्नविमत्युपमन्त्रणेषु वदः)."
  },
  {
    "root": "वद",
    "root_base": "वद्",
    "root_mean": "to speak",
    "up": "sam",
    "form": "संवदति",
    "meaning": "converses, agrees harmoniously",
    "krt": "संवादः (dialogue) · संवद्य",
    "note": "Gītā 18.70: 'धर्म्यं संवादमावयोः' (our sacred dialogue)."
  },
  {
    "root": "वद",
    "root_base": "वद्",
    "root_mean": "to speak",
    "up": "apa",
    "form": "अपवदते",
    "meaning": "makes an exception, censures",
    "krt": "अपवादः (exception in Pāṇini!) · अपवद्य",
    "note": "Core Pāṇinian principle: उत्सर्ग (general rule) vs अपवाद (specific exception)."
  },
  {
    "root": "पतॢ",
    "root_base": "पत्",
    "root_mean": "to fall / fly",
    "up": "ut",
    "form": "उत्पतति",
    "meaning": "leaps up, flies skyward",
    "krt": "उत्पतनम् (soaring) · उत्पत्य",
    "note": "उत् ('upward') reverses 'fall' → 'fly/leap upward'."
  },
  {
    "root": "पतॢ",
    "root_base": "पत्",
    "root_mean": "to fall / fly",
    "up": "ang",
    "form": "आपतति",
    "meaning": "befalls suddenly, rushes toward",
    "krt": "आपत् / आपत्तिः (calamity) · आपत्य",
    "note": "आङ् ('toward') yields आपत्ति (sudden crisis / logical consequence)."
  },
  {
    "root": "पतॢ",
    "root_base": "पत्",
    "root_mean": "to fall / fly",
    "up": "ni",
    "form": "निपतति",
    "meaning": "falls prostrate, descends upon",
    "krt": "निपातः (indeclinable/irregular form!) · निपत्य",
    "note": "नि + पत् gives Pāṇini's technical term निपात (particle) & निपातन (ready-made form)."
  },
  {
    "root": "डुलभष्",
    "root_base": "लभ्",
    "root_mean": "to obtain",
    "up": "upa",
    "form": "उपलभते",
    "meaning": "perceives, finds, becomes available",
    "krt": "उपलब्धिः (perception/availability) · उपलभ्य",
    "note": "Core Nyāya/Vedānta verb for direct epistemic perception (उपलब्धि)."
  },
  {
    "root": "डुलभष्",
    "root_base": "लभ्",
    "root_mean": "to obtain",
    "up": "pra",
    "form": "प्रलभते",
    "meaning": "deceives, deludes",
    "krt": "प्रलम्भः (deception) · प्रलभ्य",
    "note": "A famous radical semantic shift: प्र + लभ् ('obtain') → 'deceive'."
  },
  {
    "root": "डुलभष्",
    "root_base": "लभ्",
    "root_mean": "to obtain",
    "up": "ang",
    "form": "आलभते",
    "meaning": "touches, begins, consecrates",
    "krt": "आलम्भः (touching/consecration) · आलभ्य",
    "note": "आङ् ('close contact') shifts 'obtain' → 'touch / grasp'."
  },
  {
    "root": "दृशिर्",
    "root_base": "दृश्",
    "root_mean": "to see",
    "up": "anu",
    "form": "अनुपश्यति",
    "meaning": "beholds continuously with insight",
    "krt": "अनुपश्यत् (Īśā 6–7)",
    "note": "Īśā 6: 'सर्वाणि भूतान्यात्मन्येवानुपश्यति'."
  },
  {
    "root": "दृशिर्",
    "root_base": "दृश्",
    "root_mean": "to see",
    "up": "pra",
    "form": "प्रपश्यति",
    "meaning": "sees vividly, foresees clearly",
    "krt": "प्रदर्शनम् (demonstration) · प्रदृश्य",
    "note": "Gītā 11.15: 'पश्यामि देवांस्तव देव देहे' / प्र + दृश् = vivid vision."
  },
  {
    "root": "दृशिर्",
    "root_base": "दृश्",
    "root_mean": "to see",
    "up": "vi",
    "form": "विपश्यति",
    "meaning": "observes with clear analytical insight",
    "krt": "विपश्यना (clear insight)",
    "note": "वि ('distinctly') yields Vipassanā / clear discriminative seeing."
  },
  {
    "root": "श्रु",
    "root_base": "श्रु",
    "root_mean": "to hear",
    "up": "prati",
    "form": "प्रतिशृणोति",
    "meaning": "promises, gives one's word",
    "krt": "प्रतिश्रुतिः (promise) · प्रतिश्रुत्य",
    "note": "प्रति ('in response') shifts 'hear' → 'promise' (Pāṇ. 1.4.40 प्रत्याङ्भ्यां श्रुवः पूर्वस्य कर्ता)!"
  },
  {
    "root": "श्रु",
    "root_base": "श्रु",
    "root_mean": "to hear",
    "up": "vi",
    "form": "विशृणोति",
    "meaning": "becomes renowned / famous",
    "krt": "विश्रुतः (celebrated, VSN #52)",
    "note": "वि ('far and wide') gives विश्रुत ('heard of far and wide' = famous)."
  },
  {
    "root": "श्रु",
    "root_base": "श्रु",
    "root_mean": "to hear",
    "up": "ang",
    "form": "आशृणोति",
    "meaning": "heeds, promises, listens attentively",
    "krt": "आश्रवणम् (heeding) · आश्रुत्य",
    "note": "Paired with प्रति in Pāṇ. 1.4.40 (प्रत्याङ्भ्यां श्रुवः) governing Dative of the promisee."
  }
];

  const upMap = new Map(UPASARGAS.map((u) => [u.id, u]));
  const rootGroups = [...new Set(COMBOS.map((c) => c.root_base))];

  let dhatuByBare = new Map();
  let dhatusLoaded = false;

  const ui = {
    tab: "matrix",          // "matrix" | "drill" | "ref"
    viewBy: "root",         // "root" | "upasarga"
    selectedRoot: "हृ",
    selectedUp: "pra",
    search: "",
    // Drill state
    drillKind: "mixed",     // "mixed" | "meaning" | "prefix"
    inputMode: "mcq",       // "mcq" | "type"
    q: null,
    answered: false,
    chosen: "",
    isCorrect: false,
    score: 0,
    total: 0,
    streak: 0,
    typedVal: "",
  };

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function stripAnubandha(s) {
    return String(s || "")
      .trim()
      .replace(/^(डु|टु|ञि|ओ)/, "")
      .replace(/(ञ्|ङ्|ण्|क्|प्|त्|च्|ष्|इर्|ॢ|ृ|ू|ी|ु|ि|ओ|ए|आ|्)$/, "");
  }

  function devToIast(str) {
    if (!str) return "";
    const V = { "अ":"a","आ":"ā","इ":"i","ई":"ī","उ":"u","ऊ":"ū","ऋ":"ṛ","ॠ":"ṝ","ऌ":"ḷ","ए":"e","ऐ":"ai","ओ":"o","औ":"au" };
    const M = { "ा":"ā","ि":"i","ी":"ī","ु":"u","ू":"ū","ृ":"ṛ","ॄ":"ṝ","ॢ":"ḷ","े":"e","ै":"ai","ो":"o","ौ":"au" };
    const C = {
      "क":"k","ख":"kh","ग":"g","घ":"gh","ङ":"ṅ",
      "च":"c","छ":"ch","ज":"j","झ":"jh","ञ":"ñ",
      "ट":"ṭ","ठ":"ṭh","ड":"ḍ","ढ":"ḍh","ण":"ṇ",
      "त":"t","थ":"th","द":"d","ध":"dh","न":"n",
      "प":"p","फ":"ph","ब":"b","भ":"bh","म":"m",
      "य":"y","र":"r","ल":"l","व":"v",
      "श":"ś","ष":"ṣ","स":"s","ह":"h",
    };
    const S = { "ं":"ṁ","ः":"ḥ","ँ":"m̐","ऽ":"'" };
    let out = "";
    for (let i = 0; i < str.length; i++) {
      const ch = str[i];
      if (C[ch]) {
        const nxt = str[i + 1];
        if (nxt === "्") { out += C[ch]; i++; }
        else if (M[nxt]) { out += C[ch] + M[nxt]; i++; }
        else { out += C[ch] + "a"; }
      } else if (V[ch]) out += V[ch];
      else if (S[ch]) out += S[ch];
      else if (ch !== "्") out += ch;
    }
    return out;
  }

  function speakSa(txt) {
    const clean = String(txt || "").replace(/<[^>]+>/g, "").replace(/[+→·()]/g, " ").trim();
    if (!clean) return;
    if (window.SastrasvamSuite?.speakSanskrit) window.SastrasvamSuite.speakSanskrit(clean);
    else if ("speechSynthesis" in window) {
      try {
        window.speechSynthesis.cancel();
        const u = new SpeechSynthesisUtterance(clean);
        u.lang = "sa-IN";
        u.rate = 0.85;
        window.speechSynthesis.speak(u);
      } catch (_) {}
    }
  }

  async function ensureDhatus() {
    if (dhatusLoaded) return;
    dhatusLoaded = true;
    try {
      const arr = window.SastrasvamCache
        ? await window.SastrasvamCache.getDhatus()
        : await fetch("/data/dhatus.json").then((r) => (r.ok ? r.json() : []));
      if (Array.isArray(arr)) {
        for (const d of arr) {
          if (!dhatuByBare.has(d.dhatu)) dhatuByBare.set(d.dhatu, d);
          const b = stripAnubandha(d.dhatu);
          if (b && !dhatuByBare.has(b)) dhatuByBare.set(b, d);
        }
      }
    } catch (_) {}
  }

  function findDhatuId(combo) {
    const d = dhatuByBare.get(combo.root) || dhatuByBare.get(stripAnubandha(combo.root)) || dhatuByBare.get(stripAnubandha(combo.root_base));
    return d ? d.id : null;
  }

  /* -------------------- Tab 1: Interactive Combinator Matrix -------------------- */
  function buildMatrixTab() {
    const q = ui.search.trim().toLowerCase();
    let list;
    if (q) {
      list = COMBOS.filter((c) => {
        const u = upMap.get(c.up);
        const blob = `${c.root} ${c.root_base} ${c.root_mean} ${c.form} ${devToIast(c.form)} ${c.meaning} ${c.krt} ${c.note} ${u?.dev || ""} ${u?.iast || ""}`.toLowerCase();
        return blob.includes(q);
      });
    } else if (ui.viewBy === "root") {
      list = COMBOS.filter((c) => c.root_base === ui.selectedRoot);
    } else {
      list = COMBOS.filter((c) => c.up === ui.selectedUp);
    }

    const activeUp = upMap.get(ui.selectedUp);
    const activeRootSample = COMBOS.find((c) => c.root_base === ui.selectedRoot);

    const selectorHtml = ui.viewBy === "root"
      ? `<div class="up-chip-strip">
          ${rootGroups.map((rb) => {
            const cnt = COMBOS.filter((c) => c.root_base === rb).length;
            return `<button type="button" class="rd-pill-btn ${!q && ui.selectedRoot === rb ? "active" : ""}" data-up-root="${esc(rb)}">
              <span class="sa">${esc(rb)}</span> <span style="opacity:.7">(${cnt})</span>
            </button>`;
          }).join("")}
        </div>`
      : `<div class="up-chip-strip">
          ${UPASARGAS.map((u) => {
            const cnt = COMBOS.filter((c) => c.up === u.id).length;
            return `<button type="button" class="rd-pill-btn ${!q && ui.selectedUp === u.id ? "active" : ""}" data-up-sel="${esc(u.id)}">
              <span class="sa">${esc(u.dev)}</span> <span style="opacity:.7">(${cnt})</span>
            </button>`;
          }).join("")}
        </div>`;

    const bannerHtml = q
      ? `<div class="sn-matrix-intro">Showing <strong>${list.length}</strong> combination(s) matching <strong>"${esc(ui.search)}"</strong>.</div>`
      : ui.viewBy === "root" && activeRootSample
      ? `<div class="sn-matrix-intro">
          Base Dhātu: <strong class="sa" style="font-size:1.15rem;color:var(--accent,#f6d38b)">${esc(activeRootSample.root)}</strong>
          (<em>${esc(activeRootSample.root_mean)}</em>) — see how <strong>${list.length}</strong> Upasargas reshape its meaning, voice, and Kṛdanta derivatives:
        </div>`
      : activeUp
      ? `<div class="sn-matrix-intro">
          Upasarga <strong class="sa" style="font-size:1.15rem;color:var(--accent,#f6d38b)">${esc(activeUp.dev)}</strong> (<code>${esc(activeUp.iast)}</code>) —
          <strong>${esc(activeUp.force)}</strong> (<span class="sa">${esc(activeUp.sa)}</span>).<br>
          <span style="font-size:0.78rem;opacity:.88">Sandhi / Voice note: ${esc(activeUp.sandhi)}</span>
        </div>`
      : "";

    const cardsHtml = list.length
      ? `<div class="up-combo-grid">
          ${list.map((c) => {
            const u = upMap.get(c.up);
            const did = findDhatuId(c);
            return `
              <div class="up-combo-card">
                <div class="up-cc-top">
                  <div class="up-cc-eq">
                    <span class="vv-pill vv-pill-mod sa">${esc(u.dev)}</span>
                    <span class="sn-plus">+</span>
                    <span class="sa" style="font-weight:700">${esc(c.root_base)}</span>
                    <span class="sn-plus">→</span>
                    <span class="up-cc-form sa">${esc(c.form)}</span>
                  </div>
                  <button type="button" class="rd-sm-btn" data-up-say="${esc(c.form)}" title="Pronounce ${esc(c.form)}">🔊</button>
                </div>
                <div class="up-cc-iast">${esc(devToIast(c.form))} <span style="opacity:.65">· base: "${esc(c.root_mean)}"</span></div>
                <div class="up-cc-mean">${esc(c.meaning)}</div>
                <div class="up-cc-krt"><span class="up-cc-lbl">Kṛdantas:</span> <span class="sa">${esc(c.krt)}</span></div>
                <div class="up-cc-note">${esc(c.note)}</div>
                ${did ? `<div class="up-cc-foot"><button type="button" class="rd-act-btn" data-up-jump="${esc(did)}">Open <span class="sa">${esc(c.root)}</span> Card →</button></div>` : ""}
              </div>`;
          }).join("")}
        </div>`
      : `<div class="rd-empty">No curated combinations for this Upasarga yet — check the <strong>22-Upasarga Reference</strong> tab for its sūtra &amp; examples, or search another prefix.</div>`;

    return `
      <div class="up-karika-bar">
        <span class="sa">उपसर्गेण धात्वर्थो बलादन्यत्र नीयते । प्रहाराहारसंहारविहारपरिहारवत् ॥</span>
      </div>
      <div class="sn-filter-row">
        <div class="sn-mode-toggle">
          <button type="button" class="rd-sm-btn ${ui.viewBy === "root" ? "sn-act" : ""}" data-up-view="root">By Dhātu (${rootGroups.length} Roots)</button>
          <button type="button" class="rd-sm-btn ${ui.viewBy === "upasarga" ? "sn-act" : ""}" data-up-view="upasarga">By Upasarga (22 Prādayaḥ)</button>
        </div>
        <input type="search" id="up-search-inp" class="avy-search" style="flex:1 1 220px;max-width:340px" value="${esc(ui.search)}" placeholder="Search prefix, root, form, or meaning..." />
      </div>
      ${selectorHtml}
      ${bannerHtml}
      ${cardsHtml}`;
  }

  /* -------------------- Tab 2: Semantic Shift Drill -------------------- */
  function nextDrillQ() {
    const prevForm = ui.q?.combo?.form;
    const pool = COMBOS.filter((c) => c.form !== prevForm);
    const combo = pool[Math.floor(Math.random() * pool.length)];
    const up = upMap.get(combo.up);

    // Decide format: "meaning" (Up+Root -> shifted meaning) or "prefix" (Root + shifted meaning -> choose exact Upasarga!)
    const fmt = ui.drillKind === "mixed" ? (Math.random() < 0.5 ? "prefix" : "meaning") : ui.drillKind;

    let opts = [];
    if (fmt === "prefix") {
      // Prioritize OTHER upasargas that ALSO combine with the same root for ultra-sharp contrastive distractors!
      const sameRootOthers = COMBOS.filter((c) => c.root_base === combo.root_base && c.up !== combo.up);
      const otherUps = COMBOS.filter((c) => c.up !== combo.up && !sameRootOthers.some((s) => s.up === c.up));
      const distCombos = [...sameRootOthers.sort(() => Math.random() - 0.5), ...otherUps.sort(() => Math.random() - 0.5)];
      const pickedUps = [combo.up];
      for (const dc of distCombos) {
        if (!pickedUps.includes(dc.up)) pickedUps.push(dc.up);
        if (pickedUps.length === 5) break;
      }
      opts = pickedUps.sort(() => Math.random() - 0.5).map((uid) => {
        const u = upMap.get(uid);
        const matchSame = COMBOS.find((c) => c.root_base === combo.root_base && c.up === uid);
        return {
          val: uid,
          ok: uid === combo.up,
          html: `<strong class="sa" style="font-size:1.15rem">${esc(u.dev)}</strong> <span style="opacity:.75">(${esc(u.iast)})</span>`
            + `<span style="display:block;font-size:0.74rem;opacity:.72;margin-top:0.1rem">${esc(u.force.split(",")[0])}</span>`,
          altCombo: matchSame || null,
          upObj: u,
        };
      });
    } else {
      const sameRootOthers = COMBOS.filter((c) => c.root_base === combo.root_base && c.form !== combo.form);
      const otherC = COMBOS.filter((c) => c.form !== combo.form && c.meaning !== combo.meaning && !sameRootOthers.includes(c));
      const candAll = [...sameRootOthers.sort(() => Math.random() - 0.5), ...otherC.sort(() => Math.random() - 0.5)];
      const dists = [];
      const usedForms = new Set([combo.form]);
      const usedMeans = new Set([combo.meaning.toLowerCase()]);
      for (const c of candAll) {
        if (dists.length >= 4) break;
        if (usedForms.has(c.form) || usedMeans.has(c.meaning.toLowerCase())) continue;
        usedForms.add(c.form);
        usedMeans.add(c.meaning.toLowerCase());
        dists.push(c);
      }
      opts = [combo, ...dists].sort(() => Math.random() - 0.5).map((c) => ({
        val: c.form,
        ok: c.form === combo.form,
        html: `<span>${esc(c.meaning)}</span>`,
        altCombo: c,
        upObj: upMap.get(c.up),
      }));
    }

    ui.q = { combo, up, fmt, opts };
    ui.answered = false;
    ui.chosen = "";
    ui.isCorrect = false;
    ui.typedVal = "";
  }

  function buildDrillTab() {
    if (!ui.q) nextDrillQ();
    const q = ui.q;
    const { combo, up, fmt } = q;

    const topControls = `
      <div class="sn-filter-row">
        <div class="sn-branch-pills">
          ${[["mixed", "Mixed Shifts"], ["prefix", "Root + Meaning → Prefix"], ["meaning", "Prefix + Root → Meaning"]].map(([k, lbl]) => `
            <button type="button" class="rd-pill-btn ${ui.drillKind === k ? "active" : ""}" data-up-dkind="${k}">${lbl}</button>`).join("")}
        </div>
        <div class="ap-exam-meta" style="margin:0;padding:0.35rem 0.7rem">
          <span>Score: <strong>${ui.score} / ${ui.total}</strong> · Streak: <strong>${ui.streak}</strong></span>
        </div>
      </div>`;

    const promptMain = fmt === "prefix"
      ? `<span class="sn-plus">[ ___ ] +</span> <span class="sa">${esc(combo.root_base)}</span>`
      : `<span class="sa">${esc(up.dev)}</span> <span class="sn-plus">+</span> <span class="sa">${esc(combo.root_base)}</span> <span class="sn-plus">→</span> <span class="sa">${esc(combo.form)}</span>`;

    const promptSub = fmt === "prefix"
      ? `Base root <strong class="sa">${esc(combo.root)}</strong> means <em>"${esc(combo.root_mean)}"</em>.<br>Which Upasarga shifts it to mean: <strong style="color:var(--text)">"${esc(combo.meaning)}"</strong>?`
      : `<span style="font-family:monospace;color:#93b4f5">${esc(devToIast(combo.form))}</span> · Base root <span class="sa">${esc(combo.root)}</span> ("${esc(combo.root_mean)}").<br>Select the exact shifted meaning:`;

    let fbHtml = "";
    if (ui.answered) {
      const rightSummary = `<strong class="sa">${esc(up.dev)} + ${esc(combo.root_base)} → ${esc(combo.form)}</strong> (${esc(devToIast(combo.form))}) = <strong>${esc(combo.meaning)}</strong>.<br>`
        + `<strong>Upasarga force:</strong> ${esc(up.force)} (<span class="sa">${esc(up.sa)}</span>)<br>`
        + `<strong>Kṛdantas:</strong> <span class="sa">${esc(combo.krt)}</span> · <em>${esc(combo.note)}</em>`;
      if (ui.isCorrect) {
        fbHtml = `<div class="ap-feedback ok"><strong>✓ Exact Semantic Shift!</strong><br>${rightSummary}</div>`;
      } else {
        const chosenOpt = q.opts.find((o) => o.val === ui.chosen);
        let whyWrong = "That option does not produce the requested semantic shift.";
        if (fmt === "prefix" && chosenOpt) {
          whyWrong = chosenOpt.altCombo
            ? `You chose <strong class="sa">${esc(chosenOpt.upObj.dev)}</strong> (${esc(chosenOpt.upObj.iast)}), which combines with <span class="sa">${esc(combo.root_base)}</span> to form <strong class="sa">${esc(chosenOpt.altCombo.form)}</strong> — meaning <em>"${esc(chosenOpt.altCombo.meaning)}"</em>, not <em>"${esc(combo.meaning)}"</em>.`
            : `You chose <strong class="sa">${esc(chosenOpt.upObj.dev)}</strong> (${esc(chosenOpt.upObj.iast)}), whose directional force is <em>"${esc(chosenOpt.upObj.force)}"</em> — not the shift needed here.`;
        } else if (chosenOpt?.altCombo) {
          whyWrong = `<em>"${esc(chosenOpt.altCombo.meaning)}"</em> is actually the meaning of <strong class="sa">${esc(chosenOpt.upObj.dev)} + ${esc(chosenOpt.altCombo.root_base)} → ${esc(chosenOpt.altCombo.form)}</strong>, not <span class="sa">${esc(combo.form)}</span>.`;
        }
        const diag = window.SastrasvamExplain?.renderDiagnosticBox
          ? window.SastrasvamExplain.renderDiagnosticBox(whyWrong, rightSummary)
          : `<div>${whyWrong}<br>${rightSummary}</div>`;
        fbHtml = `<div class="ap-feedback bad">${diag}</div>`;
      }
    }

    return `
      ${topControls}
      <div class="ap-q-box">
        <div class="ap-q-badge">Upasarga Semantic Shift · ${fmt === "prefix" ? "Select Exact Prefix" : "Identify Shifted Meaning"}</div>
        <div class="ap-q-main" style="font-size:1.95rem;display:flex;align-items:center;justify-content:center;gap:0.5rem;flex-wrap:wrap">
          ${promptMain}
          ${fmt === "meaning" ? `<button type="button" class="rd-sm-btn" id="up-say-q">🔊</button>` : ""}
        </div>
        <div class="ap-q-sub">${promptSub}</div>
      </div>
      <div class="ap-opts" id="up-drill-opts">
        ${q.opts.map((o) => {
          let cls = "ap-opt-btn";
          if (ui.answered) {
            if (o.ok) cls += " correct";
            else if (o.val === ui.chosen) cls += " wrong";
          }
          return `<button type="button" class="${cls}" data-up-ans="${esc(o.val)}" ${ui.answered ? "disabled" : ""}>${o.html}</button>`;
        }).join("")}
      </div>
      ${fbHtml}
      <div class="ap-modal-footer" style="margin-top:0.75rem">
        ${ui.answered ? `<button type="button" class="ap-cta-btn" id="up-drill-next">Next Shift →</button>` : ""}
      </div>`;
  }

  /* -------------------- Tab 3: All 22 Prādayaḥ Reference Grid -------------------- */
  function buildRefTab() {
    return `
      <div class="sn-matrix-intro">
        <strong>प्रादयः (Pāṇ. 1.4.58) &amp; उपसर्गाः क्रियायोगे (Pāṇ. 1.4.59):</strong> All 22 classical Sanskrit preverbs. Tap <strong>Explore →</strong> to see every curated root shift for that prefix.
      </div>
      <div class="sn-rule-grid">
        ${UPASARGAS.map((u, idx) => {
          const cnt = COMBOS.filter((c) => c.up === u.id).length;
          return `
            <div class="sn-rule-card">
              <div class="sn-rc-top">
                <div>
                  <div class="sn-rc-name"><span style="opacity:.6;font-family:monospace;font-size:0.78rem">#${idx + 1}</span> <span class="sa" style="font-size:1.25rem;color:var(--accent,#f6d38b)">${esc(u.dev)}</span> <span style="font-family:monospace;color:#93b4f5">(${esc(u.iast)})</span></div>
                  <div class="sn-rc-sutra sa">${esc(u.sa)}</div>
                </div>
                ${cnt ? `<button type="button" class="rd-act-btn" data-up-explore="${esc(u.id)}">Explore (${cnt}) →</button>` : `<span class="vv-pill vv-pill-new">Prādi</span>`}
              </div>
              <div class="sn-rc-desc" style="color:var(--text,#f1f5f9)"><strong>Core Force:</strong> ${esc(u.force)}</div>
              <div class="sn-rc-formula" style="font-size:0.76rem">${esc(u.sandhi)}</div>
              <div class="sn-rc-desc"><strong style="color:var(--accent,#e0a952)">Examples:</strong> <span class="sa">${esc(u.ex)}</span></div>
            </div>`;
        }).join("")}
      </div>`;
  }

  function isUpasargaRoute() {
    const p = (window.location.pathname || "/").replace(/\/+$/, "") || "/";
    return p === "/upasarga";
  }

  async function renderUpasargaIfActive() {
    if (!isUpasargaRoute()) return false;
    const ph = document.getElementById("section-placeholder");
    if (!ph) return false;
    ph.classList.remove("hidden");

    await ensureDhatus();

    const bodyHtml =
      ui.tab === "matrix" ? buildMatrixTab() :
      ui.tab === "drill" ? buildDrillTab() :
      buildRefTab();

    ph.innerHTML = `
      <div class="rd-shell">
        <div class="rd-header">
          <div>
            <h2 class="rd-title">22 Upasarga Combinator <span class="sa">(उपसर्ग-धातुयोगः)</span></h2>
            <p class="rd-sub">See how Pāṇini's 22 Prādayaḥ transform core Dhātus in meaning, voice (Ātmanepada/Parasmaipada), and Kṛdanta derivatives.</p>
          </div>
          <div class="ap-tabs" style="margin:0">
            <button type="button" class="ap-tab-btn ${ui.tab === "matrix" ? "active" : ""}" data-up-tab="matrix">⚡ Combinator (${COMBOS.length})</button>
            <button type="button" class="ap-tab-btn ${ui.tab === "drill" ? "active" : ""}" data-up-tab="drill">🎯 Shift Drill</button>
            <button type="button" class="ap-tab-btn ${ui.tab === "ref" ? "active" : ""}" data-up-tab="ref">📜 22 Prādayaḥ</button>
          </div>
        </div>
        <div class="rd-body">${bodyHtml}</div>
      </div>`;

    wireEvents(ph);
    return true;
  }

  function wireEvents(ph) {
    ph.querySelectorAll("[data-up-tab]").forEach((b) => {
      b.onclick = () => { ui.tab = b.dataset.upTab; renderUpasargaIfActive(); };
    });
    ph.querySelectorAll("[data-up-view]").forEach((b) => {
      b.onclick = () => { ui.viewBy = b.dataset.upView; ui.search = ""; renderUpasargaIfActive(); };
    });
    ph.querySelectorAll("[data-up-root]").forEach((b) => {
      b.onclick = () => { ui.selectedRoot = b.dataset.upRoot; ui.search = ""; renderUpasargaIfActive(); };
    });
    ph.querySelectorAll("[data-up-sel]").forEach((b) => {
      b.onclick = () => { ui.selectedUp = b.dataset.upSel; ui.search = ""; renderUpasargaIfActive(); };
    });
    const sInp = ph.querySelector("#up-search-inp");
    if (sInp) {
      sInp.oninput = () => {
        const pos = sInp.selectionStart;
        ui.search = sInp.value;
        renderUpasargaIfActive().then(() => {
          const ni = document.getElementById("up-search-inp");
          if (ni) { ni.focus(); try { ni.setSelectionRange(pos, pos); } catch (_) {} }
        });
      };
    }
    ph.querySelectorAll("[data-up-say]").forEach((b) => {
      b.onclick = () => speakSa(b.dataset.upSay);
    });
    ph.querySelectorAll("[data-up-jump]").forEach((b) => {
      b.onclick = () => {
        if (typeof window.SastrasvamJumpToDhatu === "function") window.SastrasvamJumpToDhatu(b.dataset.upJump);
        else document.querySelector('.nav-tab[data-section="dhatu"]')?.click();
      };
    });
    ph.querySelectorAll("[data-up-dkind]").forEach((b) => {
      b.onclick = () => { ui.drillKind = b.dataset.upDkind; nextDrillQ(); renderUpasargaIfActive(); };
    });
    const sayQ = ph.querySelector("#up-say-q");
    if (sayQ && ui.q) sayQ.onclick = () => speakSa(ui.q.combo.form);
    ph.querySelectorAll("[data-up-ans]").forEach((b) => {
      b.onclick = () => {
        if (ui.answered || !ui.q) return;
        ui.answered = true;
        ui.chosen = b.dataset.upAns;
        ui.total += 1;
        const opt = ui.q.opts.find((o) => o.val === ui.chosen);
        ui.isCorrect = !!(opt && opt.ok);
        if (ui.isCorrect) { ui.score += 1; ui.streak += 1; speakSa(ui.q.combo.form); }
        else { ui.streak = 0; }
        renderUpasargaIfActive();
      };
    });
    const nxt = ph.querySelector("#up-drill-next");
    if (nxt) nxt.onclick = () => { nextDrillQ(); renderUpasargaIfActive(); };

    ph.querySelectorAll("[data-up-explore]").forEach((b) => {
      b.onclick = () => {
        ui.viewBy = "upasarga";
        ui.selectedUp = b.dataset.upExplore;
        ui.search = "";
        ui.tab = "matrix";
        renderUpasargaIfActive();
      };
    });
  }

  function bindNavHooks() {
    document.querySelectorAll(".nav-tab").forEach((tab) => {
      tab.addEventListener("click", () => setTimeout(renderUpasargaIfActive, 55));
    });
    window.addEventListener("popstate", () => setTimeout(renderUpasargaIfActive, 55));
    document.addEventListener("keydown", (e) => {
      if (!isUpasargaRoute() || ui.tab !== "drill") return;
      if (e.key === "Enter" && ui.answered) {
        const nb = document.getElementById("up-drill-next");
        if (nb) { e.preventDefault(); nb.click(); }
      }
    });
  }

  function init() {
    bindNavHooks();
    renderUpasargaIfActive();
    setTimeout(renderUpasargaIfActive, 220);
  }

  window.SastrasvamUpasarga = {
    renderUpasargaIfActive,
    UPASARGAS,
    COMBOS,
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
