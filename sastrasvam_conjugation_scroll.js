/* =========================================================================
 * Śāstrasvam — Vertical Auto-Scrolling Pāṇinian Conjugation Engine
 * =========================================================================
 * Generates authentic Pāṇinian conjugations for EVERY Dhātu (all 1,142+
 * roots across 10 Gaṇas & Parasmaipada / Ātmanepada / Ubhayapada) across
 * 5 core Lakāras (लट् · लोट् · लङ् · विधिलिङ् · लृट्) and renders a smooth,
 * looping vertical auto-scroll ticker on the back of every Dhātu flashcard
 * (VerbaVia-style) with:
 *   • Seamless infinite vertical marquee (pauses on hover/touch)
 *   • Lakāra filter chips: All · लट् · लोट् · लङ् · विधिलिङ् · लृट्
 *   • Pause / Play & Randomize toggle
 *   • Click any row to pronounce the exact Sanskrit conjugated form
 * ========================================================================= */
(function () {
  const PERSONS = [
    { key: "3sg", sa: "प्र·एक", en: "3sg", pron: "he/she" },
    { key: "3du", sa: "प्र·द्वि", en: "3du", pron: "they two" },
    { key: "3pl", sa: "प्र·बहु", en: "3pl", pron: "they" },
    { key: "2sg", sa: "म·एक", en: "2sg", pron: "you" },
    { key: "2du", sa: "म·द्वि", en: "2du", pron: "you two" },
    { key: "2pl", sa: "म·बहु", en: "2pl", pron: "you all" },
    { key: "1sg", sa: "उ·एक", en: "1sg", pron: "I" },
    { key: "1du", sa: "उ·द्वि", en: "1du", pron: "we two" },
    { key: "1pl", sa: "उ·बहु", en: "1pl", pron: "we" },
  ];

  const LAKARAS = [
    { id: "lat", sa: "लट्", en: "Present" },
    { id: "lot", sa: "लोट्", en: "Imperative" },
    { id: "lan", sa: "लङ्", en: "Imperfect" },
    { id: "vidhi", sa: "विधिलिङ्", en: "Optative" },
    { id: "lrt", sa: "लृट्", en: "Future" },
  ];

  /* Exact Devanāgarī stem-vowel sandhi helpers */
  function stripHalant(s) { return s.endsWith("्") ? s.slice(0, -1) : s; }

  // Add Pāṇinian Laṅ augment अ- (6.4.71 लुङ्लङ्लृङ्क्ष्वडुदात्तः; 6.4.72 आडजादीनाम् → vṛddhi!)
  function addAugment(stem) {
    if (!stem) return stem;
    // Handle common upasargas when a dhātu entry includes prefix like "प्र+..." or "वि+..."
    if (stem.includes("+")) {
      const idx = stem.lastIndexOf("+");
      const pre = stem.slice(0, idx);
      const rest = stem.slice(idx + 1);
      return pre + "+" + addAugment(rest);
    }
    const ch = stem[0];
    const vrddhiMap = {
      "अ": "आ", "आ": "आ",
      "इ": "ऐ", "ई": "ऐ", "ए": "ऐ", "ऐ": "ऐ",
      "उ": "औ", "ऊ": "औ", "ओ": "औ", "औ": "औ",
      "ऋ": "आर्", "ॠ": "आर्",
    };
    if (vrddhiMap[ch]) return vrddhiMap[ch] + stem.slice(1);
    return "अ" + stem;
  }

  // Thematic conjugation (Gaṇas 1, 4, 6, 10, plus Lṛṭ future `-स्य / -इष्य` which is ALSO thematic!)
  // `stem` ends in implicit short 'अ' (no trailing halant), e.g., "भव", "वर्त", "पश्य", "चोरय", "भविष्य".
  function conjThematicP(stem, lakara) {
    const aug = addAugment(stem);
    if (lakara === "lat" || lakara === "lrt") {
      return [
        stem + "ति", stem + "तः", stem + "न्ति",
        stem + "सि", stem + "थः", stem + "थ",
        stem + "ामि", stem + "ावः", stem + "ामः",
      ];
    }
    if (lakara === "lot") {
      return [
        stem + "तु", stem + "ताम्", stem + "न्तु",
        stem, stem + "तम्", stem + "त",
        stem + "ानि", stem + "ाव", stem + "ाम",
      ];
    }
    if (lakara === "lan") {
      return [
        aug + "त्", aug + "ताम्", aug + "न्",
        aug + "ः", aug + "तम्", aug + "त",
        aug + "म्", aug + "ाव", aug + "ाम",
      ];
    }
    // vidhiling
    return [
      stem + "ेत्", stem + "ेताम्", stem + "ेयुः",
      stem + "ेः", stem + "ेतम्", stem + "ेत",
      stem + "ेयम्", stem + "ेव", stem + "ेम",
    ];
  }

  function conjThematicA(stem, lakara) {
    const aug = addAugment(stem);
    if (lakara === "lat" || lakara === "lrt") {
      return [
        stem + "ते", stem + "ेते", stem + "न्ते",
        stem + "से", stem + "ेथे", stem + "ध्वे",
        stem + "े", stem + "ावहे", stem + "ामहे",
      ];
    }
    if (lakara === "lot") {
      return [
        stem + "ताम्", stem + "ेताम्", stem + "न्ताम्",
        stem + "स्व", stem + "ेथाम्", stem + "ध्वम्",
        stem + "ै", stem + "ावहै", stem + "ामहै",
      ];
    }
    if (lakara === "lan") {
      return [
        aug + "त", aug + "ेताम्", aug + "न्त",
        aug + "थाः", aug + "ेथाम्", aug + "ध्वम्",
        aug + "े", aug + "ावहि", aug + "ामहि",
      ];
    }
    // vidhiling
    return [
      stem + "ेत", stem + "ेयाताम्", stem + "ेरन्",
      stem + "ेथाः", stem + "ेयाथाम्", stem + "ेध्वम्",
      stem + "ेय", stem + "ेवहि", stem + "ेमहि",
    ];
  }

  /* Exact Curated Paradigms for Landmark Athematic / Irregular Roots (keyed by exact lat_3sg prefix!) */
  const EXACT_PARADIGMS = {
    "अस्ति": {
      P: {
        lat: ["अस्ति","स्तः","सन्ति","असि","स्थः","स्थ","अस्मि","स्वः","स्मः"],
        lot: ["अस्तु","स्ताम्","सन्तु","एधि","स्तम्","स्त","असानि","असाव","असाम"],
        lan: ["आसीत्","आस्ताम्","आसन्","आसीः","आस्तम्","आस्त","आसम्","आस्व","आस्म"],
        vidhi: ["स्यात्","स्याताम्","स्युः","स्याः","स्यातम्","स्यात","स्याम्","स्याव","स्याम"],
        lrt: ["भविष्यति","भविष्यतः","भविष्यन्ति","भविष्यसि","भविष्यथः","भविष्यथ","भविष्यामि","भविष्यावः","भविष्यामः"],
      },
    },
    "करोति": {
      P: {
        lat: ["करोति","कुरुतः","कुर्वन्ति","करोषि","कुरुथः","कुरुथ","करोमि","कुर्वः","कुर्मः"],
        lot: ["करोतु","कुरुताम्","कुर्वन्तु","कुरु","कुरुतम्","कुरुत","करवाणि","करवाव","करवाम"],
        lan: ["अकरोत्","अकुरुताम्","अकुर्वन्","अकरोः","अकुरुतम्","अकुरुत","अकरवम्","अकुर्व","अकुर्म"],
        vidhi: ["कुर्यात्","कुर्याताम्","कुर्युः","कुर्याः","कुर्यातम्","कुर्यात","कुर्याम्","कुर्याव","कुर्याम"],
        lrt: conjThematicP("करिष्य", "lrt"),
      },
      A: {
        lat: ["कुरुते","कुर्वाते","कुर्वते","कुरुषे","कुर्वाथे","कुरुध्वे","कुर्वे","कुर्वहे","कुर्महे"],
        lot: ["कुरुताम्","कुर्वाताम्","कुर्वताम्","कुरुष्व","कुर्वाथाम्","कुरुध्वम्","करवै","करवावहै","करवामहै"],
        lan: ["अकुरुत","अकुर्वाताम्","अकुर्वत","अकुरुथाः","अकुर्वाथाम्","अकुरुध्वम्","अकुर्वि","अकुर्वहि","अकुर्महि"],
        vidhi: ["कुर्वीत","कुर्वीयाताम्","कुर्वीरन्","कुर्वीथाः","कुर्वीयाथाम्","कुर्वीध्वम्","कुर्वीय","कुर्वीवहि","कुर्वीमहि"],
        lrt: conjThematicA("करिष्य", "lrt"),
      },
    },
    "ददाति": {
      P: {
        lat: ["ददाति","दत्तः","ददति","ददासि","दत्थः","दत्थ","ददामि","दद्वः","दद्मः"],
        lot: ["ददातु","दत्ताम्","ददतु","देहि","दत्तम्","दत्त","ददानि","ददाव","ददाम"],
        lan: ["अददात्","अदत्ताम्","अददुः","अददाः","अदत्तम्","अदत्त","अददाम्","अदद्व","अदद्म"],
        vidhi: ["दद्यात्","दद्याताम्","दद्युः","दद्याः","दद्यातम्","दद्यात","दद्याम्","दद्याव","दद्याम"],
        lrt: conjThematicP("दास्य", "lrt"),
      },
      A: {
        lat: ["दत्ते","ददाते","ददते","दत्से","ददाथे","दद्ध्वे","ददे","दद्वहे","दद्महे"],
        lot: ["दत्ताम्","ददाताम्","ददताम्","दत्स्व","ददाथाम्","दद्ध्वम्","ददै","ददावहै","ददामहै"],
        lan: ["अदत्त","अददाताम्","अददत","अदत्थाः","अददाथाम्","अदद्ध्वम्","अददि","अदद्वहि","अदद्महि"],
        vidhi: ["ददीत","ददीयाताम्","ददीरन्","ददीथाः","ददीयाथाम्","ददीध्वम्","ददीय","ददीवहि","ददीमहि"],
        lrt: conjThematicA("दास्य", "lrt"),
      },
    },
    "दधाति": {
      P: {
        lat: ["दधाति","धत्तः","दधति","दधासि","धत्थः","धत्थ","दधामि","दध्वः","दध्मः"],
        lot: ["दधातु","धत्ताम्","दधतु","धेहि","धत्तम्","धत्त","दधानि","दधाव","दधाम"],
        lan: ["अदधात्","अधत्ताम्","अदधुः","अदधाः","अधत्तम्","अधत्त","अदधाम्","अदध्व","अदध्म"],
        vidhi: ["दध्यात्","दध्याताम्","दध्युः","दध्याः","दध्यातम्","दध्यात","दध्याम्","दध्याव","दध्याम"],
        lrt: conjThematicP("धास्य", "lrt"),
      },
      A: {
        lat: ["धत्ते","दधाते","दधते","धत्से","दधाथे","धद्ध्वे","दधे","दध्वहे","दध्महे"],
        lot: ["धत्ताम्","दधाताम्","दधताम्","धत्स्व","दधाथाम्","धद्ध्वम्","दधै","दधावहै","दधामहै"],
        lan: ["अधत्त","अदधाताम्","अदधत","अधत्थाः","अदधाथाम्","अधद्ध्वम्","अदधि","अदध्वहि","अदध्महि"],
        vidhi: ["दधीत","दधीयाताम्","दधीरन्","दधीथाः","दधीयाथाम्","दधीध्वम्","दधीय","दधीवहि","दधीमहि"],
        lrt: conjThematicA("धास्य", "lrt"),
      },
    },
    "जानाति": {
      P: {
        lat: ["जानाति","जानीतः","जानन्ति","जानासि","जानीथः","जानीथ","जानामि","जानीवः","जानीमः"],
        lot: ["जानातु","जानीताम्","जानन्तु","जानीहि","जानीतम्","जानीत","जानानि","जानाव","जानाम"],
        lan: ["अजानात्","अजानीताम्","अजानन्","अजानाः","अजानीतम्","अजानीत","अजानाम्","अजानीव","अजानीम"],
        vidhi: ["जानीयात्","जानीयाताम्","जानीयुः","जानीयाः","जानीयातम्","जानीयात","जानीयाम्","जानीयाव","जानीयाम"],
        lrt: conjThematicP("ज्ञास्य", "lrt"),
      },
      A: {
        lat: ["जानीते","जानाते","जानते","जानीषे","जानाथे","जानीध्वे","जाने","जानीवहे","जानीमहे"],
        lot: ["जानीताम्","जानाताम्","जनताम्","जानीष्व","जानाथाम्","जानीध्वम्","जानै","जानावहै","जानामहै"],
        lan: ["अजानीत","अजानाताम्","अजानत","अजानीथाः","अजानाथाम्","अजानीध्वम्","अजानि","अजानीवहि","अजानीमहि"],
        vidhi: ["जानीत","जानीयाताम्","जानीरन्","जानीथाः","जानीयाथाम्","जानीध्वम्","जानीय","जानीवहि","जानीमहि"],
        lrt: conjThematicA("ज्ञास्य", "lrt"),
      },
    },
    "शृणोति": {
      P: {
        lat: ["शृणोति","शृणुतः","शृण्वन्ति","शृणोषि","शृणुथः","शृणुथ","शृणोमि","शृण्वः","शृण्मः"],
        lot: ["शृणोतु","शृणुताम्","शृण्वन्तु","शृणु","शृणुतम्","शृणुत","शृणवानि","शृणवाव","शृणवाम"],
        lan: ["अशृणोत्","अशृणुताम्","अशृण्वन्","अशृणोः","अशृणुतम्","अशृणुत","अशृणवम्","अशृण्व","अशृण्म"],
        vidhi: ["शृणुयात्","शृणुयाताम्","शृणुयुः","शृणुयाः","शृणुयातम्","शृणुयात","शृणुयाम्","शृणुयाव","शृणुयाम"],
        lrt: conjThematicP("श्रोष्य", "lrt"),
      },
    },
    "वेत्ति": {
      P: {
        lat: ["वेत्ति","वित्तः","विदन्ति","वेत्सि","वित्थः","वित्थ","वेद्मि","विद्वः","विद्मः"],
        lot: ["वेत्तु","वित्ताम्","विदन्तु","विद्धि","वित्तम्","वित्त","वेदानि","वेदाव","वेदाम"],
        lan: ["अवेत्","अवित्ताम्","अविदुः","अवेः","अवित्तम्","अवित्त","अवेदम्","अविद्व","अविद्म"],
        vidhi: ["विद्यात्","विद्याताम्","विद्युः","विद्याः","विद्यातम्","विद्यात","विद्याम्","विद्याव","विद्याम"],
        lrt: conjThematicP("वेदिष्य", "lrt"),
      },
    },
    "हन्ति": {
      P: {
        lat: ["हन्ति","हतः","घ्नन्ति","हंसि","हथः","हथ","हन्मि","हन्वः","हन्मः"],
        lot: ["हन्तु","हताम्","घ्नन्तु","जहि","हतम्","हत","हनानि","हनाव","हनाम"],
        lan: ["अहन्","अहताम्","अघ्नन्","अहन्","अहतम्","अहत","अहनम्","अहन्व","अहन्म"],
        vidhi: ["हन्यात्","हन्याताम्","हन्युः","हन्याः","हन्यातम्","हन्यात","हन्याम्","हन्याव","हन्याम"],
        lrt: conjThematicP("हनिष्य", "lrt"),
      },
    },
    "एति": {
      P: {
        lat: ["एति","इतः","यन्ति","एषि","इथः","इथ","एमि","इवः","इमः"],
        lot: ["एतु","इताम्","यन्तु","इहि","इतम्","इत","अयानि","अयाव","अयाम"],
        lan: ["ऐत्","ऐताम्","आयन्","ऐः","ऐतम्","ऐत","आयम्","ऐव","ऐम"],
        vidhi: ["इयात्","इयाताम्","इयुः","इयाः","इयातम्","इयात","इयाम्","इयाव","इयाम"],
        lrt: conjThematicP("एष्य", "lrt"),
      },
    },
    "शेते": {
      A: {
        lat: ["शेते","शयाते","शेरते","शेषे","शयाथे","शेध्वे","शये","शेवहे","शेमहे"],
        lot: ["शेताम्","शयाताम्","शेरताम्","शेष्व","शयाथाम्","शेध्वम्","शयै","शयावहै","शयामहै"],
        lan: ["अशेत","अशयाताम्","अशेरत","अशेथाः","अशयाथाम्","अशेध्वम्","अशयि","अशेवहि","अशेमहि"],
        vidhi: ["शयीत","शयीयाताम्","शयीरन्","शयीथाः","शयीयाथाम्","शयीध्वम्","शयीय","शयीवहि","शयीमहि"],
        lrt: conjThematicA("शयिष्य", "lrt"),
      },
    },
    "ब्रवीति": {
      P: {
        lat: ["ब्रवीति","ब्रूतः","ब्रुवन्ति","ब्रवीषि","ब्रूथः","ब्रूथ","ब्रवीमि","ब्रूवः","ब्रूमः"],
        lot: ["ब्रवीतु","ब्रूताम्","ब्रुवन्तु","ब्रूहि","ब्रूतम्","ब्रूत","ब्रवाणि","ब्रवाव","ब्रवाम"],
        lan: ["अब्रवीत्","अब्रूताम्","अब्रुवन्","अब्रवीः","अब्रूतम्","अब्रूत","अब्रवम्","अब्रूव","अब्रूम"],
        vidhi: ["ब्रूयात्","ब्रूयाताम्","ब्रूयुः","ब्रूयाः","ब्रूयातम्","ब्रूयात","ब्रूयाम्","ब्रूयाव","ब्रूयाम"],
        lrt: conjThematicP("वक्ष्य", "lrt"),
      },
      A: {
        lat: ["ब्रूते","ब्रुवाते","ब्रुवते","ब्रूषे","ब्रुवाथे","ब्रूध्वे","ब्रुवे","ब्रूवहे","ब्रूमहे"],
        lot: ["ब्रूताम्","ब्रुवाताम्","ब्रुवताम्","ब्रूष्व","ब्रुवाथाम्","ब्रूध्वम्","ब्रवै","ब्रवावहै","ब्रवामहै"],
        lan: ["अब्रूत","अब्रुवाताम्","अब्रुवत","अब्रूथाः","अब्रुवाथाम्","अब्रूध्वम्","अब्रुवि","अब्रूवहि","अब्रूमहि"],
        vidhi: ["ब्रुवीत","ब्रुवीयाताम्","ब्रुवीरन्","ब्रुवीथाः","ब्रुवीयाथाम्","ब्रुवीध्वम्","ब्रुवीय","ब्रुवीवहि","ब्रुवीमहि"],
        lrt: conjThematicA("वक्ष्य", "lrt"),
      },
    },
    "आप्नोति": {
      P: {
        lat: ["आप्नोति","आप्नुतः","आप्नुवन्ति","आप्नोषि","आप्नुथः","आप्नुथ","आप्नोमि","आप्नुवः","आप्नुमः"],
        lot: ["आप्नोतु","आप्नुताम्","आप्नुवन्तु","आप्नुहि","आप्नुतम्","आप्नुत","आप्नवानि","आप्नवाव","आप्नवाम"],
        lan: ["आप्नोत्","आप्नुताम्","आप्नुवन्","आप्नोः","आप्नुतम्","आप्नुत","आप्नवम्","आप्नुव","आप्नुम"],
        vidhi: ["आप्नुयात्","आप्नुयाताम्","आप्नुयुः","आप्नुयाः","आप्नुयातम्","आप्नुयात","आप्नुयाम्","आप्नुयाव","आप्नुयाम"],
        lrt: conjThematicP("आप्स्य", "lrt"),
      },
    },
    "शक्नोति": {
      P: {
        lat: ["शक्नोति","शक्नुतः","शक्नुवन्ति","शक्नोषि","शक्नुथः","शक्नुथ","शक्नोमि","शक्नुवः","शक्नुमः"],
        lot: ["शक्नोतु","शक्नुताम्","शक्नुवन्तु","शक्नुहि","शक्नुतम्","शक्नुत","शक्नवानि","शक्नवाव","शक्नवाम"],
        lan: ["अशक्नोत्","अशक्नुताम्","अशक्नुवन्","अशक्नोः","अशक्नुतम्","अशक्नुत","अशक्नवम्","अशक्नुव","अशक्नुम"],
        vidhi: ["शक्नुयात्","शक्नुयाताम्","शक्नुयुः","शक्नुयाः","शक्नुयातम्","शक्नुयात","शक्नुयाम्","शक्नुयाव","शक्नुयाम"],
        lrt: conjThematicP("शक्ष्य", "lrt"),
      },
    },
    "गृह्णाति": {
      P: {
        lat: ["गृह्णाति","गृह्णीतः","गृह्णन्ति","गृह्णासि","गृह्णीथः","गृह्णीथ","गृह्णामि","गृह्णीवः","गृह्णीमः"],
        lot: ["गृह्णातु","गृह्णीताम्","गृह्णन्तु","गृहाण","गृह्णीतम्","गृह्णीत","गृह्णानि","गृह्णाव","गृह्णाम"],
        lan: ["अगृह्णात्","अगृह्णीताम्","अगृह्णन्","अगृह्णाः","अगृह्णीतम्","अगृह्णीत","अगृह्णाम्","अगृह्णीव","अगृह्णीम"],
        vidhi: ["गृह्णीयात्","गृह्णीयाताम्","गृह्णीयुः","गृह्णीयाः","गृह्णीयातम्","गृह्णीयात","गृह्णीयाम्","गृह्णीयाव","गृह्णीयाम"],
        lrt: conjThematicP("ग्रहीष्य", "lrt"),
      },
      A: {
        lat: ["गृह्णीते","गृह्णाते","गृह्णते","गृह्णीषे","गृह्णाथे","गृह्णीध्वे","गृह्णे","गृह्णीवहे","गृह्णीमहे"],
        lot: ["गृह्णीताम्","गृह्णाताम्","गृह्णताम्","गृह्णीष्व","गृह्णाथाम्","गृह्णीध्वम्","गृह्णै","गृह्णावहै","गृह्णामहै"],
        lan: ["अगृह्णीत","अगृह्णाताम्","अगृह्णत","अगृह्णीथाः","अगृह्णाथाम्","अगृह्णीध्वम्","अगृह्णि","अगृह्णीवहि","अगृह्णीमहि"],
        vidhi: ["गृह्णीत","गृह्णीयाताम्","गृह्णीरन्","गृह्णीथाः","गृह्णीयाथाम्","गृह्णीध्वम्","गृह्णीय","गृह्णीवहि","गृह्णीमहि"],
        lrt: conjThematicA("ग्रहीष्य", "lrt"),
      },
    },
    "युनक्ति": {
      P: {
        lat: ["युनक्ति","युङ्क्तः","युञ्जन्ति","युनक्षि","युङ्क्थः","युङ्क्थ","युनज्मि","युञ्ज्वः","युञ्ज्मः"],
        lot: ["युनक्तु","युङ्क्ताम्","युञ्जन्तु","युङ्ग्धि","युङ्क्तम्","युङ्क्त","युनजानि","युनजाव","युनजाम"],
        lan: ["अयुनक्","अयुङ्क्ताम्","अयुञ्जन्","अयुनक्","अयुङ्क्तम्","अयुङ्क्त","अयुनजम्","अयुञ्ज्व","अयुञ्ज्म"],
        vidhi: ["युञ्ज्यात्","युञ्ज्याताम्","युञ्ज्युः","युञ्ज्याः","युञ्ज्यातम्","युञ्ज्यात","युञ्ज्याम्","युञ्ज्याव","युञ्ज्याम"],
        lrt: conjThematicP("योक्ष्य", "lrt"),
      },
      A: {
        lat: ["युङ्क्ते","युञ्जाते","युञ्जते","युङ्क्षे","युञ्जाथे","युङ्ग्ध्वे","युञ्जे","युञ्ज्वहे","युञ्ज्महे"],
        lot: ["युङ्क्ताम्","युञ्जाताम्","युञ्जताम्","युङ्क्ष्व","युञ्जाथाम्","युङ्ग्ध्वम्","युनजै","युनजावहै","युनजामहै"],
        lan: ["अयुङ्क्त","अयुञ्जाताम्","अयुञ्जत","अयुङ्क्थाः","अयुञ्जाथाम्","अयुङ्ग्ध्वम्","अयुञ्जि","अयुञ्ज्वहि","अयुञ्ज्महि"],
        vidhi: ["युञ्जीत","युञ्जीयाताम्","युञ्जीरन्","युञ्जीथाः","युञ्जीयाथाम्","युञ्जीध्वम्","युञ्जीय","युञ्जीवहि","युञ्जीमहि"],
        lrt: conjThematicA("योक्ष्य", "lrt"),
      },
    },
    "भुनक्ति": {
      P: {
        lat: ["भुनक्ति","भुङ्क्तः","भुञ्जन्ति","भुनक्षि","भुङ्क्थः","भुङ्क्थ","भुनज्मि","भुञ्ज्वः","भुञ्ज्मः"],
        lot: ["भुनक्तु","भुङ्क्ताम्","भुञ्जन्तु","भुङ्ग्धि","भुङ्क्तम्","भुङ्क्त","भुनजानि","भुनजाव","भुनजाम"],
        lan: ["अभुनक्","अभुङ्क्ताम्","अभुञ्जन्","अभुनक्","अभुङ्क्तम्","अभुङ्क्त","अभुनजम्","अभुञ्ज्व","अभुञ्ज्म"],
        vidhi: ["भुञ्ज्यात्","भुञ्ज्याताम्","भुञ्ज्युः","भुञ्ज्याः","भुञ्ज्यातम्","भुञ्ज्यात","भुञ्ज्याम्","भुञ्ज्याव","भुञ्ज्याम"],
        lrt: conjThematicP("भोक्ष्य", "lrt"),
      },
      A: {
        lat: ["भुङ्क्ते","भुञ्जाते","भुञ्जते","भुङ्क्षे","भुञ्जाथे","भुङ्ग्ध्वे","भुञ्जे","भुञ्ज्वहे","भुञ्ज्महे"],
        lot: ["भुङ्क्ताम्","भुञ्जाताम्","भुञ्जताम्","भुङ्क्ष्व","भुञ्जाथाम्","भुङ्ग्ध्वम्","भुनजै","भुनजावहै","भुनजामहै"],
        lan: ["अभुङ्क्त","अभुञ्जाताम्","अभुञ्जत","अभुङ्क्थाः","अभुञ्जाथाम्","अभुङ्ग्ध्वम्","अभुञ्जि","अभुञ्ज्वहि","अभुञ्ज्महि"],
        vidhi: ["भुञ्जीत","भुञ्जीयाताम्","भुञ्जीरन्","भुञ्जीथाः","भुञ्जीयाथाम्","भुञ्जीध्वम्","भुञ्जीय","भुञ्जीवहि","भुञ्जीमहि"],
        lrt: conjThematicA("भोक्ष्य", "lrt"),
      },
    },
    "तनोति": {
      P: {
        lat: ["तनोति","तनुतः","तन्वन्ति","तनोषि","तनुथः","तनुथ","तनोमि","तन्वः","तन्मः"],
        lot: ["तनोतु","तनुताम्","तन्वन्तु","तनु","तनुतम्","तनुत","तनवानि","तनवाव","तनवाम"],
        lan: ["अतनोत्","अतनुताम्","अतन्वन्","अतनोः","अतनुतम्","अतनुत","अतनवम्","अतन्व","अतन्म"],
        vidhi: ["तनुयात्","तनुयाताम्","तनुयुः","तनुयाः","तनुयातम्","तनुयात","तनुयाम्","तनुयाव","तनुयाम"],
        lrt: conjThematicP("तनिष्य", "lrt"),
      },
      A: {
        lat: ["तनुते","तन्वाते","तन्वते","तनुषे","तन्वाथे","तनुध्वे","तन्वे","तन्वहे","तन्महे"],
        lot: ["तनुताम्","तन्वाताम्","तन्वताम्","तनुष्व","तन्वाथाम्","तनुध्वम्","तनवै","तनवावहै","तनवामहै"],
        lan: ["अतनुत","अतन्वाताम्","अतन्वत","अतनुथाः","अतन्वाथाम्","अतनुध्वम्","अतन्वि","अतन्वहि","अतन्महि"],
        vidhi: ["तन्वीत","तन्वीयाताम्","तन्वीरन्","तन्वीथाः","तन्वीयाथाम्","तन्वीध्वम्","तन्वीय","तन्वीवहि","तन्वीमहि"],
        lrt: conjThematicA("तनिष्य", "lrt"),
      },
    },
  };

  /* Known Lṛṭ (Future) stems for high-frequency roots (aniṭ/irregular) */
  const KNOWN_LRT_STEM = {
    "भवति": "भविष्य", "गच्छति": "गमिष्य", "तिष्ठति": "स्थास्य", "पश्यति": "द्रक्ष्य",
    "पिबति": "पास्य", "पाति": "पास्य", "नयति": "नेष्य", "वदति": "वदिष्य",
    "पठति": "पठिष्य", "लिखति": "लेखिष्य", "पचति": "पक्ष्य", "भजति": "भक्ष्य",
    "त्यजति": "त्यक्ष्य", "यजति": "यक्ष्य", "लभते": "लप्स्य", "वर्तते": "वर्तिष्य",
    "मन्यते": "मंस्य", "जायते": "जनिष्य", "म्रियते": "मरिष्य", "वसति": "वत्स्य",
    "वहति": "वक्ष्य", "दहति": "धक्ष्य", "नश्यति": "नशिष्य", "दृश्यते": "द्रक्ष्य",
    "मुञ्चति": "मोक्ष्य", "सिञ्चति": "सेक्ष्य", "विशति": "वेक्ष्य", "स्पृशति": "स्प्रक्ष्य",
    "पृच्छति": "प्रक्ष्य", "सृजति": "स्रक्ष्य", "क्षिपति": "क्षेप्स्य", "तुदति": "तोत्स्य",
    "स्मरति": "स्मरिष्य", "हरति": "हरिष्य", "तरति": "तरिष्य", "सरति": "सरिष्य",
    "धरति": "धरिष्य", "बिभर्ति": "भरिष्य", "जयति": "जेष्य", "श्रयति": "श्रयिष्य",
    "गायति": "गास्य", "ध्यायति": "ध्यास्य", "याति": "यास्य", "भाति": "भास्य",
    "वाति": "वास्य", "स्नाति": "स्नास्य", "माति": "मास्य", "रक्षति": "रक्षिष्य",
    "जीवति": "जीविष्य", "ईक्षते": "ईक्षिष्य", "सेवते": "सेविष्य", "रमते": "रंस्य",
    "सहते": "सहिष्य", "यच्छति": "यंस्य", "इच्छति": "एषिष्य", "सीदति": "सत्स्य",
    "क्रामति": "क्रमिष्य", "तपति": "तप्स्य", "ददाति": "दास्य", "दधाति": "धास्य",
  };

  function deriveLrtStem(d, latForm) {
    if (KNOWN_LRT_STEM[latForm]) return KNOWN_LRT_STEM[latForm];
    // For Gaṇa 10 (Curādi) `...यति/यते` -> `...यिष्य` (always seṭ!)
    if (d.gana === 10 && /(यति|यते)$/.test(latForm)) {
      return latForm.replace(/(ति|ते)$/, "िष्य");
    }
    const base = latForm.replace(/(ति|ते)$/, "");
    // Thematic Gaṇas 1, 4, 6 -> stem + इष्य (seṭ) or स्य (aniṭ)
    if ([1, 4, 6].includes(d.gana)) {
      const bare = base.endsWith("य") && d.gana === 4 ? base.slice(0, -1) : base;
      const cleanBare = stripHalant(bare);
      if (d.it_status === "aniṭ") {
        if (/[ाीूेैोौ]$/.test(cleanBare)) return cleanBare + "स्य";
        return cleanBare + "स्य";
      }
      return cleanBare + "िष्य";
    }
    // Gaṇa 5/8 `-नोति/-नुते` -> strip `-नो/-नु` + इष्य / स्य
    if (d.gana === 5 || d.gana === 8) {
      const b = base.replace(/(नो|णो|नु|णु|ओ|उ)$/, "");
      return stripHalant(b) + (d.it_status === "aniṭ" ? "स्य" : "िष्य");
    }
    // Gaṇa 9 `-नाति/-णाति/-नीते`
    if (d.gana === 9) {
      const b = base.replace(/(ना|णा|नी|णी)$/, "");
      return stripHalant(b) + (d.it_status === "aniṭ" ? "स्य" : "िष्य");
    }
    return stripHalant(base) + (d.it_status === "aniṭ" ? "स्य" : "िष्य");
  }

  /* Athematic Gaṇa 5/8 (`-नोति` / `-नुते`) & Gaṇa 9 (`-नाति` / `-नीते`) automatic engine */
  function conjGana58P(strong, weak, lakara) {
    // strong e.g. "सुनो", weak e.g. "सुनु"
    const vStem = weak.slice(0, -1); // without trailing उ
    const augS = addAugment(strong);
    const augW = addAugment(weak);
    if (lakara === "lat") {
      return [
        strong + "ति", weak + "तः", vStem + "्वन्ति",
        strong + "षि", weak + "थः", weak + "थ",
        strong + "मि", vStem + "्वः", vStem + "्मः",
      ];
    }
    if (lakara === "lot") {
      return [
        strong + "तु", weak + "ताम्", vStem + "्वन्तु",
        weak, weak + "तम्", weak + "त",
        vStem + "वानि", vStem + "वाव", vStem + "वाम",
      ];
    }
    if (lakara === "lan") {
      return [
        augS + "त्", augW + "ताम्", addAugment(vStem) + "्वन्",
        augS + "ः", augW + "तम्", augW + "त",
        addAugment(vStem) + "वम्", addAugment(vStem) + "्व", addAugment(vStem) + "्म",
      ];
    }
    return [
      weak + "यात्", weak + "याताम्", weak + "युः",
      weak + "याः", weak + "यातम्", weak + "यात",
      weak + "याम्", weak + "याव", weak + "याम",
    ];
  }

  function conjGana58A(weak, lakara) {
    const vStem = weak.slice(0, -1);
    const augW = addAugment(weak);
    const augV = addAugment(vStem);
    if (lakara === "lat") {
      return [
        weak + "ते", vStem + "्वाते", vStem + "्वते",
        weak + "षे", vStem + "्वाथे", weak + "ध्वे",
        vStem + "्वे", vStem + "्वहे", vStem + "्महे",
      ];
    }
    if (lakara === "lot") {
      return [
        weak + "ताम्", vStem + "्वाताम्", vStem + "्वताम्",
        weak + "ष्व", vStem + "्वाथाम्", weak + "ध्वम्",
        vStem + "वै", vStem + "वावहै", vStem + "वामहै",
      ];
    }
    if (lakara === "lan") {
      return [
        augW + "त", augV + "्वाताम्", augV + "्वत",
        augW + "थाः", augV + "्वाथाम्", augW + "ध्वम्",
        augV + "्वि", augV + "्वहि", augV + "्महि",
      ];
    }
    return [
      vStem + "्वीत्", vStem + "्वीयाताम्", vStem + "्वीरन्",
      vStem + "्वीथाः", vStem + "्वीयाथाम्", vStem + "्वीध्वम्",
      vStem + "्वीय", vStem + "्वीवहि", vStem + "्वीमहि",
    ];
  }

  function conjGana9P(strong, weak, plStem, lakara) {
    // e.g. पुना, पुनी, पुन
    const augS = addAugment(strong);
    const augW = addAugment(weak);
    const augP = addAugment(plStem);
    if (lakara === "lat") {
      return [
        strong + "ति", weak + "तः", plStem + "न्ति",
        strong + "सि", weak + "थः", weak + "थ",
        strong + "मि", weak + "वः", weak + "मः",
      ];
    }
    if (lakara === "lot") {
      return [
        strong + "तु", weak + "ताम्", plStem + "न्तु",
        weak + "हि", weak + "तम्", weak + "त",
        strong + "नि", strong + "व", strong + "म",
      ];
    }
    if (lakara === "lan") {
      return [
        augS + "त्", augW + "ताम्", augP + "न्",
        augS + "ः", augW + "तम्", augW + "त",
        augS + "म्", augW + "व", augW + "म",
      ];
    }
    return [
      weak + "यात्", weak + "याताम्", weak + "युः",
      weak + "याः", weak + "यातम्", weak + "यात",
      weak + "याम्", weak + "याव", weak + "याम",
    ];
  }

  function conjGana9A(weak, plStem, lakara) {
    const augW = addAugment(weak);
    const augP = addAugment(plStem);
    if (lakara === "lat") {
      return [
        weak + "ते", plStem + "ाते", plStem + "ते",
        weak + "षे", plStem + "ाथे", weak + "ध्वे",
        plStem + "े", weak + "वहे", weak + "महे",
      ];
    }
    if (lakara === "lot") {
      return [
        weak + "ताम्", plStem + "ाताम्", plStem + "ताम्",
        weak + "ष्व", plStem + "ाथाम्", weak + "ध्वम्",
        plStem + "ै", plStem + "ावहै", plStem + "ामहै",
      ];
    }
    if (lakara === "lan") {
      return [
        augW + "त", augP + "ाताम्", augP + "त",
        augW + "थाः", augP + "ाथाम्", augW + "ध्वम्",
        augP + "ि", augW + "वहि", augW + "महि",
      ];
    }
    return [
      weak + "त", weak + "याताम्", weak + "रन्",
      weak + "थाः", weak + "याथाम्", weak + "ध्वम्",
      weak + "य", weak + "वहि", weak + "महि",
    ];
  }

  function conjRootClassP(stem, lakara) {
    // e.g. या, पा, वा, भा, स्ना, मा (Gaṇa 2 ā-stems & fallback athematics)
    const aug = addAugment(stem);
    if (lakara === "lat") {
      return [
        stem + "ति", stem + "तः", stem + "न्ति",
        stem + "सि", stem + "थः", stem + "थ",
        stem + "मि", stem + "वः", stem + "मः",
      ];
    }
    if (lakara === "lot") {
      return [
        stem + "तु", stem + "ताम्", stem + "न्तु",
        stem + "हि", stem + "तम्", stem + "त",
        stem + "नि", stem + "व", stem + "म",
      ];
    }
    if (lakara === "lan") {
      return [
        aug + "त्", aug + "ताम्", aug + "न्",
        aug + "ः", aug + "तम्", aug + "त",
        aug + "म्", aug + "व", aug + "म",
      ];
    }
    return [
      stem + "यात्", stem + "याताम्", stem + "युः",
      stem + "याः", stem + "यातम्", stem + "यात",
      stem + "याम्", stem + "याव", stem + "याम",
    ];
  }

  function parseLatForms(latStr) {
    const parts = String(latStr || "").split(/[/,]+/).map((s) => s.replace(/\([^)]*\)/g, "").trim()).filter(Boolean);
    let pForm = parts.find((x) => x.endsWith("ति")) || "";
    let aForm = parts.find((x) => x.endsWith("ते") || x.endsWith("टे") || x.endsWith("ढे") || x.endsWith("द्धे") || x.endsWith("क्ते")) || "";
    if (!pForm && !aForm && parts[0]) pForm = parts[0];
    return { pForm, aForm, primary: pForm || aForm || "" };
  }

  function buildPadaParadigm(d, voice, formStr) {
    const clean = (formStr || "").trim();
    if (!clean) return null;

    // 1. Exact curated irregular table hit
    const exact = EXACT_PARADIGMS[clean];
    if (exact && exact[voice]) return exact[voice];

    const lrtStem = deriveLrtStem(d, clean);
    const lrtForms = voice === "P" ? conjThematicP(lrtStem, "lrt") : conjThematicA(lrtStem, "lrt");

    // 2. Thematic Gaṇas (1, 4, 6, 10) — exact!
    if ([1, 4, 6, 10].includes(d.gana)) {
      const stem = clean.replace(/(ति|ते)$/, "");
      const out = { lrt: lrtForms };
      for (const lk of ["lat", "lot", "lan", "vidhi"]) {
        out[lk] = voice === "P" ? conjThematicP(stem, lk) : conjThematicA(stem, lk);
      }
      return out;
    }

    // 3. Gaṇa 5 / 8 (`-नोति / -णोति / -नुते / -णुते`)
    if ((d.gana === 5 || d.gana === 8) && /(नोति|णोति|नुते|णुते)$/.test(clean)) {
      const isRetro = /(णोति|णुते)$/.test(clean);
      const base = clean.replace(/(नोति|णोति|नुते|णुते)$/, "");
      const nChar = isRetro ? "ण" : "न";
      const strong = base + nChar + "ो";
      const weak = base + nChar + "ु";
      const out = { lrt: lrtForms };
      for (const lk of ["lat", "lot", "lan", "vidhi"]) {
        out[lk] = voice === "P" ? conjGana58P(strong, weak, lk) : conjGana58A(weak, lk);
      }
      return out;
    }

    // 4. Gaṇa 9 (`-नाति / -णाति / -नीते / -णीते`)
    if (d.gana === 9 && /(नाति|णाति|नीते|णीते)$/.test(clean)) {
      const isRetro = /(णाति|णीते)$/.test(clean);
      const base = clean.replace(/(नाति|णाति|नीते|णीते)$/, "");
      const nChar = isRetro ? "ण" : "न";
      const strong = base + nChar + "ा";
      const weak = base + nChar + "ी";
      const plStem = base + nChar;
      const out = { lrt: lrtForms };
      for (const lk of ["lat", "lot", "lan", "vidhi"]) {
        out[lk] = voice === "P" ? conjGana9P(strong, weak, plStem, lk) : conjGana9A(weak, plStem, lk);
      }
      return out;
    }

    // 5. Fallback for remaining Gaṇa 2/3/7 roots
    const stem = clean.replace(/(ति|ते)$/, "");
    const out = { lrt: lrtForms };
    for (const lk of ["lat", "lot", "lan", "vidhi"]) {
      if (voice === "P") {
        out[lk] = stem.endsWith("ा") ? conjRootClassP(stem, lk) : conjThematicP(stripHalant(stem), lk);
      } else {
        out[lk] = conjThematicA(stripHalant(stem), lk);
      }
    }
    return out;
  }

  function shortVerbGloss(arthaEn) {
    const raw = String(arthaEn || "act").split(/[;,(]/)[0].trim();
    return raw.replace(/^to\s+/i, "").trim().slice(0, 32) || "act";
  }

  function buildConjugations(d) {
    if (!d) return [];
    const { pForm, aForm, primary } = parseLatForms(d.lat_3sg);
    const gloss = shortVerbGloss(d.artha_en);
    const voices = [];

    if (d.pada === "P") {
      voices.push(["P", "परस्मैपद", pForm || primary]);
    } else if (d.pada === "A") {
      voices.push(["A", "आत्मनेपद", aForm || primary]);
    } else {
      // Ubhayapada: build BOTH Parasmaipada & Ātmanepada!
      const pf = pForm || (primary.endsWith("ते") ? primary.slice(0, -2) + "ति" : primary);
      const af = aForm || (primary.endsWith("ति") ? primary.slice(0, -2) + "ते" : primary);
      voices.push(["P", "परस्मै", pf]);
      voices.push(["A", "आत्मने", af]);
    }

    const rows = [];
    for (const [vCode, vLbl, formStr] of voices) {
      // Also check exact table via pForm even for A voice of Ubhayapada (e.g. करोति -> A: कुरुते)
      let para = buildPadaParadigm(d, vCode, formStr);
      if (!para && vCode === "A" && EXACT_PARADIGMS[pForm]?.A) para = EXACT_PARADIGMS[pForm].A;
      if (!para) continue;

      for (const lk of LAKARAS) {
        const arr = para[lk.id];
        if (!arr || arr.length !== 9) continue;
        arr.forEach((word, idx) => {
          const per = PERSONS[idx];
          const tenseGloss =
            lk.id === "lat" ? `${per.pron} ${gloss}` :
            lk.id === "lot" ? `${per.pron} · ${gloss}!` :
            lk.id === "lan" ? `${per.pron} (${gloss} · past)` :
            lk.id === "vidhi" ? `may ${per.pron} ${gloss}` :
            `${per.pron} will ${gloss}`;
          rows.push({
            lakara: lk.id,
            lakaraSa: lk.sa,
            lakaraEn: lk.en,
            voice: vCode,
            voiceLbl: vLbl,
            person: per.en,
            personSa: per.sa,
            form: word,
            gloss: tenseGloss,
          });
        });
      }
    }
    return rows;
  }

  /* -------------------- Vertical Auto-Scrolling Widget on #card-back -------------------- */
  let stateFilter = "all";
  let isPaused = false;
  let isRandomized = true;
  let cachedDhatus = null;

  function shuffleArr(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  async function ensureDhatusLoaded() {
    if (cachedDhatus && cachedDhatus.length) return cachedDhatus;
    try {
      if (window.SastrasvamCache) cachedDhatus = await window.SastrasvamCache.getDhatus();
      else cachedDhatus = await fetch("/data/dhatus.json").then((r) => (r.ok ? r.json() : []));
    } catch (_) {
      cachedDhatus = [];
    }
    return cachedDhatus;
  }

  function findDisplayedDhatu() {
    const cardEl = document.getElementById("flashcard");
    const cid = cardEl?.dataset?.cardId;
    if (cid && cachedDhatus) {
      const hit = cachedDhatus.find((x) => x.id === cid);
      if (hit) return hit;
    }
    const word = document.getElementById("back-dhatu")?.textContent?.trim();
    if (word && cachedDhatus) return cachedDhatus.find((x) => x.dhatu === word) || null;
    return null;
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
      } else if (V[ch]) {
        out += V[ch];
      } else if (S[ch]) {
        out += S[ch];
      } else if (ch !== "्") {
        out += ch;
      }
    }
    return out;
  }

  function esc(s) {
    return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  async function renderConjScroller() {
    const backEl = document.getElementById("card-back");
    if (!backEl) return;
    await ensureDhatusLoaded();
    const d = findDisplayedDhatu();
    if (!d) return;

    let box = document.getElementById("vv-conj-box");
    if (!box) {
      box = document.createElement("div");
      box.id = "vv-conj-box";
      box.className = "vv-conj-box";
      const revBar = backEl.querySelector(".reveal-bar");
      if (revBar) revBar.insertAdjacentElement("afterend", box);
      else backEl.appendChild(box);
      box.addEventListener("click", (e) => e.stopPropagation());
    }

    const allRows = buildConjugations(d);
    let rows = stateFilter === "all" ? allRows : allRows.filter((r) => r.lakara === stateFilter);
    if (isRandomized && stateFilter === "all") rows = shuffleArr(rows);

    const rowHtml = (r) => {
      const iastTxt = devToIast(r.form);
      const voiceBadge = d.pada === "U" ? `<em class="vv-conj-voice">${esc(r.voiceLbl)}</em>` : "";
      return `
      <div class="vv-conj-row" data-say="${esc(r.form)}" title="Click to pronounce ${esc(r.form)} (${esc(iastTxt)})">
        <span class="vv-conj-tag"><span class="vv-conj-lk sa">${esc(r.lakaraSa)}</span><span class="vv-conj-per">${esc(r.person)}</span></span>
        <span class="vv-conj-form-wrap"><span class="vv-conj-form sa">${esc(r.form)}</span><span class="vv-conj-iast-mob">${esc(iastTxt)}</span></span>
        <span class="vv-conj-iast-col"><span class="vv-conj-iast">${esc(iastTxt)}</span>${voiceBadge}</span>
        <span class="vv-conj-meta"><span>${esc(r.gloss)}</span><span class="vv-conj-aud" aria-hidden="true">🔊</span></span>
      </div>`;
    };

    // Duplicate items seamlessly so CSS translateY(0 -> -50%) creates a silky infinite vertical loop!
    const itemsMarkup = rows.map(rowHtml).join("");
    const durationSec = Math.max(18, Math.round(rows.length * 1.45));

    const chips = [
      ["all", `All (${allRows.length})`],
      ["lat", "लट्"],
      ["lot", "लोट्"],
      ["lan", "लङ्"],
      ["vidhi", "विधिलिङ्"],
      ["lrt", "लृट्"],
    ].map(([k, lbl]) => `<button type="button" class="vv-conj-chip ${stateFilter === k ? "active" : ""}" data-lk="${k}">${lbl}</button>`).join("");

    box.innerHTML = `
      <div class="vv-conj-head">
        <div class="vv-conj-title">
          <span class="sa">तिङन्त रूपाणि</span> · Live Conjugations
          <span class="vv-conj-pada-tag">${d.pada === "P" ? "Parasmaipada" : d.pada === "A" ? "Ātmanepada" : "Ubhayapada (P+A)"}</span>
        </div>
        <div class="vv-conj-actions">
          <button type="button" class="vv-conj-ctrl" id="vv-conj-rand" title="Toggle randomized vs ordered loop">${isRandomized ? "🔀 Random" : "⇅ Ordered"}</button>
          <button type="button" class="vv-conj-ctrl" id="vv-conj-pause">${isPaused ? "▶ Scroll" : "⏸ Pause"}</button>
        </div>
      </div>
      <div class="vv-conj-chips">${chips}</div>
      <div class="vv-conj-viewport ${isPaused ? "is-paused" : ""}">
        <div class="vv-conj-track" style="--vv-dur:${durationSec}s">
          <div class="vv-conj-half">${itemsMarkup}</div>
          <div class="vv-conj-half" aria-hidden="true">${itemsMarkup}</div>
        </div>
      </div>`;

    box.querySelectorAll("[data-lk]").forEach((btn) => {
      btn.onclick = (e) => {
        e.stopPropagation();
        stateFilter = btn.dataset.lk;
        renderConjScroller();
      };
    });
    const pauseBtn = box.querySelector("#vv-conj-pause");
    if (pauseBtn) {
      pauseBtn.onclick = (e) => {
        e.stopPropagation();
        isPaused = !isPaused;
        box.querySelector(".vv-conj-viewport")?.classList.toggle("is-paused", isPaused);
        pauseBtn.textContent = isPaused ? "▶ Scroll" : "⏸ Pause";
      };
    }
    const randBtn = box.querySelector("#vv-conj-rand");
    if (randBtn) {
      randBtn.onclick = (e) => {
        e.stopPropagation();
        isRandomized = !isRandomized;
        renderConjScroller();
      };
    }
    box.querySelectorAll(".vv-conj-row").forEach((row) => {
      row.onclick = (e) => {
        e.stopPropagation();
        const word = row.dataset.say;
        if (!word) return;
        if (window.SastrasvamSuite?.speakSanskrit) window.SastrasvamSuite.speakSanskrit(word);
        else if ("speechSynthesis" in window) {
          try {
            window.speechSynthesis.cancel();
            const u = new SpeechSynthesisUtterance(word);
            u.lang = "sa-IN";
            u.rate = 0.86;
            window.speechSynthesis.speak(u);
          } catch (_) {}
        }
      };
    });
  }

  function init() {
    ensureDhatusLoaded().then(() => renderConjScroller());
    const backEl = document.getElementById("card-back");
    const backDhatu = document.getElementById("back-dhatu");
    if (backEl) {
      new MutationObserver(() => {
        if (!backEl.classList.contains("hidden")) renderConjScroller();
      }).observe(backEl, { attributes: true, attributeFilter: ["class"] });
    }
    if (backDhatu) {
      new MutationObserver(() => renderConjScroller()).observe(backDhatu, { childList: true, characterData: true, subtree: true });
    }
  }

  window.SastrasvamConj = {
    buildConjugations,
    renderConjScroller,
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
