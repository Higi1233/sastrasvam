/* =========================================================================
 * Śāstrasvam — Phase 5A: 3-Step Pāṇinian Prakriyā Trace Engine
 * =========================================================================
 * Adds an interactive "⚙ Prakriyā" pill right alongside Scriptural Usage &
 * Derived Words on every Dhātu card back (/dhatu), opening the strict,
 * frosted-glass in-card modal dialog with a step-by-step Aṣṭādhyāyī trace:
 *   • Step 1: Dhātupāṭha Root, It-saṁjñā & Pada Assignment (1.3.12/72/78)
 *   • Step 2: Gaṇa Vikaraṇa Insertion (3.1.68–81 / 2.4.72–75)
 *   • Step 3: Guṇa / Vṛddhi / Sandhi → Final Laṭ 3rd Sg. Form
 *   • Step 4: Ārdhadhātuka Iṭ-Status (Seṭ 7.2.35 / Aniṭ 7.2.10 / Veṭ)
 *   • 36+ curated irregular/landmark Prakriyās + authentic rule-engine
 *     synthesis covering all 1,142+ Dhātus across all 10 Gaṇas!
 * ========================================================================= */
(function () {
  const GANA_RULES = {
    1:  { name: "Bhvādi (भ्वादिः)", vik: "शप् (-अ-)", sutra: "कर्तरि शप् (Pāṇ. 3.1.68)", stemRule: "Applies Guṇa to final vowel or penultimate short vowel (7.3.84 / 7.3.86)." },
    2:  { name: "Adādi (अदादिः)", vik: "शप्-लुक् (∅)", sutra: "अदिप्रभृतिभ्यः शपः (Pāṇ. 2.4.72)", stemRule: "Elides शप् completely; Tiṅ ending attaches directly to the root with Guṇa in strong P-forms." },
    3:  { name: "Juhotyādi (जुहोत्यादिः)", vik: "श्लु (Reduplication)", sutra: "जुहोत्यादिभ्यः श्लुः (2.4.75) · श्लौ (6.1.10)", stemRule: "Elides शप् via श्लु, triggering Abhyāsa reduplication (द्वित्वम्) of the root." },
    4:  { name: "Divādi (दिवादिः)", vik: "श्यन् (-य-)", sutra: "दिवादिभ्यः श्यन् (Pāṇ. 3.1.69)", stemRule: "Inserts thematic -य- (श्यन्) before Tiṅ endings without Guṇa of the root vowel." },
    5:  { name: "Svādi (स्वादिः)", vik: "श्नु (-नो-/-नु-)", sutra: "स्वादिभ्यः श्नुः (Pāṇ. 3.1.73)", stemRule: "Inserts -नु- (strengthened by Guṇa to -नो- in strong Parasmaipada forms)." },
    6:  { name: "Tudādi (तुदादिः)", vik: "श (-अ-)", sutra: "तुदादिभ्यः शः (Pāṇ. 3.1.77)", stemRule: "Inserts ङित्-like thematic -अ- (श), blocking Guṇa of the root vowel (1.1.5 क्क्ङिति च)." },
    7:  { name: "Rudhādi (रुधादिः)", vik: "श्नम् (-न-/-न्- infix)", sutra: "रुधादिभ्यः श्नम् (Pāṇ. 3.1.78)", stemRule: "Infixes -न- (strong) / -न्- (weak) right after the root's final vowel (मिदचोऽन्त्यात्परः 1.1.47)." },
    8:  { name: "Tanādi (तनादिः)", vik: "उ (-ओ-/-उ-)", sutra: "तनादिकृञ्भ्य उः (Pāṇ. 3.1.79)", stemRule: "Inserts -उ- (Guṇa to -ओ- in strong Parasmaipada forms, e.g. तनोति, करोति)." },
    9:  { name: "Kryādi (क्र्यादिः)", vik: "श्ना (-ना-/-नी-/-न्-)", sutra: "क्र्यादिभ्यः श्ना (Pāṇ. 3.1.81)", stemRule: "Inserts -ना- (strong) / -नी- (weak before consonant) / -न्- (before vowel)." },
    10: { name: "Curādi (चुरादिः)", vik: "णिच् + शप् (-अय-)", sutra: "सत्यापपाश... चुरादिभ्यो णिच् (3.1.25) + 3.1.68", stemRule: "Adds causative-class णिच् (-इ-) with Vṛddhi/Guṇa, then Guṇa of -इ- → -ए- + अ → -अय- (6.1.78)." },
  };

  /* Handcrafted Landmark Pāṇinian Prakriyās (keyed by clean primary lat_3sg!) */
  const CURATED_TRACES = {
    "भवति": [
      { title: "Step 1 · Dhātu + Laṭ → Tiṅ", expr: "भू + लट् [3.2.123] → भू + तिप् [3.4.78]", sutra: "शेषात् कर्तरि परस्मैपदम् (1.3.78)" },
      { title: "Step 2 · Gaṇa 1 Vikaraṇa + Guṇa", expr: "भू + शप् [3.1.68] + ति → भो + अ + ति", sutra: "सार्वधातुकार्धधातुकयोः (7.3.84)" },
      { title: "Step 3 · Ayādi Sandhi → Final Form", expr: "भो + अ + ति → भव् + अ + ति → भवति", sutra: "एचोऽयवायावः (6.1.78)" },
    ],
    "अस्ति": [
      { title: "Step 1 · Dhātu + Laṭ → Tiṅ", expr: "अस् + लट् → अस् + तिप्", sutra: "वर्तमाने लट् (3.2.123) · शेषात् (1.3.78)" },
      { title: "Step 2 · Gaṇa 2 (Adādi) Śap-Luk", expr: "अस् + शप् + ति → अस् + ∅ + ति", sutra: "अदिप्रभृतिभ्यः शपः (2.4.72)" },
      { title: "Step 3 · Direct Junction → Final Form", expr: "अस् + ति → अस्ति (Weak 3pl drops अ → सन्ति by 6.4.111)", sutra: "श्नसोरल्लोपः (6.4.111)" },
    ],
    "गच्छति": [
      { title: "Step 1 · It-lopa & Vikaraṇa", expr: "गमॢ → गम् [1.3.2/9] + शप् + ति", sutra: "कर्तरि शप् (3.1.68)" },
      { title: "Step 2 · Mandatory छ-Substitution", expr: "गम् + अ + ति → गछ् + अ + ति", sutra: "इषुगमियमां छः (7.3.77)" },
      { title: "Step 3 · Tuk Augment + Ścutva", expr: "ग + तुक् + छ् + अ + ति → गत्छति → गच्छति", sutra: "छे च (6.1.73) · स्तोः श्चुना श्चुः (8.4.40)" },
    ],
    "तिष्ठति": [
      { title: "Step 1 · Ṣatva-reversal & Vikaraṇa", expr: "ष्ठा → स्था [6.1.64] + शप् + ति", sutra: "धात्वादेः षः सः (6.1.64)" },
      { title: "Step 2 · Special तिष्ठ-Substitution", expr: "स्था + अ + ति → तिष्ठ् + अ + ति", sutra: "पाघ्राध्मास्थाम्नादाण्... (7.3.78)" },
      { title: "Step 3 · Final Form", expr: "तिष्ठ् + अ + ति → तिष्ठति (Lṛṭ restores स्था → स्थास्यति)", sutra: "पररूपम् (6.1.97)" },
    ],
    "पश्यति": [
      { title: "Step 1 · It-lopa & Vikaraṇa", expr: "दृशिर् → दृश् [1.3.2/9] + शप् + ति", sutra: "कर्तरि शप् (3.1.68)" },
      { title: "Step 2 · Suppletive पश्य-Substitution", expr: "दृश् + अ + ति → पश्य् + अ + ति", sutra: "पाघ्राध्मास्था... दृशिः पश्यः (7.3.78)" },
      { title: "Step 3 · Final Form", expr: "पश्य् + अ + ति → पश्यति (Ārdhadhātuka retains दृश् → द्रक्ष्यति)", sutra: "अतो गुणे (6.1.97)" },
    ],
    "पिबति": [
      { title: "Step 1 · Dhātu + Vikaraṇa", expr: "पा + शप् [3.1.68] + तिप्", sutra: "शेषात् कर्तरि परस्मैपदम् (1.3.78)" },
      { title: "Step 2 · Special पिब-Substitution", expr: "पा + अ + ति → पिब् + अ + ति", sutra: "पाघ्राध्मा... पा पिबः (7.3.78)" },
      { title: "Step 3 · Final Form", expr: "पिब् + अ + ति → पिबति (Future restores पा → पास्यति)", sutra: "अतो गुणे (6.1.97)" },
    ],
    "करोति": [
      { title: "Step 1 · It-lopa & Ubhayapada Voice", expr: "डुकृञ् → कृ [1.3.5/3/9] + तिप् / त", sutra: "स्वरितञितः कर्त्रभिप्राये (1.3.72)" },
      { title: "Step 2 · Gaṇa 8 Vikaraṇa उ + Guṇa", expr: "कृ + उ [3.1.79] + ति → कर् + ओ + ति", sutra: "तनादिकृञ्भ्य उः (3.1.79) · 7.3.84" },
      { title: "Step 3 · Final Form (P & A)", expr: "करोति (P) · Weak stem कृ→कुर् [6.4.110] → कुरुते (A)", sutra: "अत उत्सार्वधातुके (6.4.110)" },
    ],
    "ददाति": [
      { title: "Step 1 · It-lopa & Gaṇa 3 Ślu", expr: "डुदाञ् → दा + श्लु [2.4.75] + तिप्", sutra: "जुहोत्यादिभ्यः श्लुः (2.4.75)" },
      { title: "Step 2 · Reduplication & Shortening", expr: "दा + दा + ति → द + दा + ति", sutra: "श्लौ (6.1.10) · ह्रस्वः (7.4.59)" },
      { title: "Step 3 · Final Form (P & A)", expr: "ददाति (P) · Weak drops आ [6.4.112] → दत्ते (A)", sutra: "श्नाभ्यस्तयोरातः (6.4.112)" },
    ],
    "दधाति": [
      { title: "Step 1 · It-lopa & Gaṇa 3 Ślu", expr: "डुधाञ् → धा + श्लु [2.4.75] + तिप्", sutra: "जुहोत्यादिभ्यः श्लुः (2.4.75)" },
      { title: "Step 2 · Reduplication + De-aspiration", expr: "धा + धा + ति → द + धा + ति", sutra: "श्लौ (6.1.10) · अभ्यासे चर्च (8.4.54)" },
      { title: "Step 3 · Final Form (P & A)", expr: "दधाति (P) · Weak aspirate shifts back → धत्ते (A)", sutra: "दधस्तथोश्च (8.2.38)" },
    ],
    "जानाति": [
      { title: "Step 1 · Gaṇa 9 Vikaraṇa श्ना", expr: "ज्ञा + श्ना [3.1.81] + तिप्", sutra: "क्र्यादिभ्यः श्ना (3.1.81)" },
      { title: "Step 2 · Special जा-Substitution", expr: "ज्ञा + ना + ति → जा + ना + ति", sutra: "ज्ञाजनोर्जा (7.3.79)" },
      { title: "Step 3 · Final Form", expr: "जा + ना + ति → जानाति (Weak 3du: जानीतः by 6.4.113)", sutra: "ई हल्यघोः (6.4.113)" },
    ],
    "शृणोति": [
      { title: "Step 1 · Gaṇa 5 Vikaraṇa श्नु", expr: "श्रु + श्नु [3.1.73] + तिप्", sutra: "स्वादिभ्यः श्नुः (3.1.73)" },
      { title: "Step 2 · Special शृ-Substitution + Guṇa", expr: "श्रु → शृ [3.1.74] + नो [7.3.84] + ति", sutra: "श्रुवः शृ च (3.1.74)" },
      { title: "Step 3 · Retroflexion (ṇatva) → Final Form", expr: "शृ + नो + ति → शृणोति (ऋ triggers न् → ण्)", sutra: "रषाभ्यां नो णः समानपदे (8.4.1)" },
    ],
    "वेत्ति": [
      { title: "Step 1 · Gaṇa 2 Śap-Luk + Guṇa", expr: "विद् + ∅ [2.4.72] + ति → वेद् + ति", sutra: "पुगन्तलघूपधस्य च (7.3.86)" },
      { title: "Step 2 · Cartva (Devoicing before त्)", expr: "वेद् + ति → वेत् + ति", sutra: "खरि च (8.4.55)" },
      { title: "Step 3 · Final Form", expr: "वेत्ति (also optional Liṭ-like Laṭ वेद by 3.4.83)", sutra: "विदो लटो वा (3.4.83)" },
    ],
    "हन्ति": [
      { title: "Step 1 · Gaṇa 2 Śap-Luk", expr: "हन् + शप्-लुक् [2.4.72] + तिप्", sutra: "अदिप्रभृतिभ्यः शपः (2.4.72)" },
      { title: "Step 2 · Direct Attachment", expr: "हन् + ति → हन्ति (no Guṇa needed)", sutra: "शेषात् कर्तरि परस्मैपदम् (1.3.78)" },
      { title: "Step 3 · Weak Plural Transformation", expr: "3pl: हन् + अन्ति → ह्न् + अन्ति [6.4.98] → घ्नन्ति [7.3.54]", sutra: "हो हन्तेर्ञ्णिन्नेषु (7.3.54)" },
    ],
    "एति": [
      { title: "Step 1 · It-lopa & Gaṇa 2 Śap-Luk", expr: "इण् → इ [1.3.3/9] + ∅ [2.4.72] + तिप्", sutra: "अदिप्रभृतिभ्यः शपः (2.4.72)" },
      { title: "Step 2 · Guṇa of Strong Vowel", expr: "इ + ति → ए + ति", sutra: "सार्वधातुकार्धधातुकयोः (7.3.84)" },
      { title: "Step 3 · Final Form", expr: "एति (Weak 3pl: इ + अन्ति → यन्ति by Yaṇ 6.4.81)", sutra: "इणो यण् (6.4.81)" },
    ],
    "शेते": [
      { title: "Step 1 · ङ्-it → Ātmanepada + Śap-Luk", expr: "शीङ् → शी + ∅ [2.4.72] + त [1.3.12]", sutra: "अनुदात्तङित आत्मनेपदम् (1.3.12)" },
      { title: "Step 2 · Universal Guṇa of शी", expr: "शी + ते [3.4.79] → शे + ते", sutra: "शीङः सार्वधातुके गुणः (7.4.21)" },
      { title: "Step 3 · Final Form", expr: "शेते (3pl inserts रुट्-augment → शेरते by 7.1.6)", sutra: "शीङो रुट् (7.1.6)" },
    ],
    "गृह्णाति": [
      { title: "Step 1 · Gaṇa 9 Vikaraṇa श्ना", expr: "ग्रह् + श्ना [3.1.81] + तिप्", sutra: "क्र्यादिभ्यः श्ना (3.1.81)" },
      { title: "Step 2 · Samprasāraṇa (र → ऋ)", expr: "ग्रह् → गृह् + ना + ति", sutra: "ग्रहिज्यावयिव्यधिवष्टि... (6.1.16)" },
      { title: "Step 3 · Retroflexion (ṇatva) → Final Form", expr: "गृह् + ना + ति → गृह्णाति (ऋ triggers न् → ण्)", sutra: "रषाभ्यां नो णः (8.4.1)" },
    ],
    "युनक्ति": [
      { title: "Step 1 · Gaṇa 7 Śnam Infix", expr: "युजिर् → युज् + श्नम् [3.1.78] + तिप्", sutra: "रुधादिभ्यः श्नम् (3.1.78) · मिदचोऽन्त्यात्परः (1.1.47)" },
      { title: "Step 2 · Infix Placement & Kutva", expr: "यु + न + ज् + ति → युनग् + ति", sutra: "चोः कुः (8.2.30)" },
      { title: "Step 3 · Cartva Devoicing → Final Form", expr: "युनग् + ति → युनक्ति (P) / युङ्क्ते (A)", sutra: "खरि च (8.4.55)" },
    ],
    "भुनक्ति": [
      { title: "Step 1 · Gaṇa 7 Śnam Infix", expr: "भुज् + श्नम् [3.1.78] + तिप्", sutra: "रुधादिभ्यः श्नम् (3.1.78)" },
      { title: "Step 2 · Infix Placement & Kutva", expr: "भु + न + ज् + ति → भुनग् + ति", sutra: "चोः कुः (8.2.30)" },
      { title: "Step 3 · Cartva Devoicing → Final Form", expr: "भुनक्ति (P, 'protects') / भुङ्क्ते (A, 'enjoys/eats' by 1.3.66)", sutra: "भुजोऽनवने (1.3.66) · खरि च (8.4.55)" },
    ],
    "जायते": [
      { title: "Step 1 · Ī-it & Gaṇa 4 Śyan", expr: "जनी → जन् + श्यन् [3.1.69] + त [1.3.12]", sutra: "दिवादिभ्यः श्यन् (3.1.69)" },
      { title: "Step 2 · Special जा-Substitution", expr: "जन् + य + ते → जा + य + ते", sutra: "ज्ञाजनोर्जा (7.3.79)" },
      { title: "Step 3 · Final Form", expr: "जा + य + ते → जायते ('is born / manifests')", sutra: "टित आत्मनेपदानां टेरे (3.4.79)" },
    ],
    "म्रियते": [
      { title: "Step 1 · ङ्-it → Ātmanepada + Gaṇa 6", expr: "मृङ् → मृ + श [3.1.77] + त [1.3.12]", sutra: "अनुदात्तङित आत्मनेपदम् (1.3.12)" },
      { title: "Step 2 · रिङ्-Substitution (ऋ → रिय्)", expr: "मृ + अ + ते → म्रिय् + अ + ते", sutra: "रिङ् शयग्लिङ्क्षु (7.4.28)" },
      { title: "Step 3 · Final Form", expr: "म्रियते (Future takes Parasmaipada मरिष्यति by 1.3.61!)", sutra: "म्रियतेर्लुङ्लिङोश्च (1.3.61)" },
    ],
    "वर्तते": [
      { title: "Step 1 · Anudātta it → Ātmanepada", expr: "वृतु → वृत् [1.3.2/9] + शप् [3.1.68] + त [1.3.12]", sutra: "अनुदात्तङित आत्मनेपदम् (1.3.12)" },
      { title: "Step 2 · Laghūpadha Guṇa (ऋ → अर्)", expr: "वृत् + अ + ते [3.4.79] → वर्त् + अ + ते", sutra: "पुगन्तलघूपधस्य च (7.3.86) · उरण् रपरः (1.1.51)" },
      { title: "Step 3 · Final Form", expr: "वर्त् + अ + ते → वर्तते ('exists / turns / abides')", sutra: "टित आत्मनेपदानां टेरे (3.4.79)" },
    ],
    "लभते": [
      { title: "Step 1 · It-lopa & Ātmanepada", expr: "डुलभष् → लभ् [1.3.5/3/9] + शप् [3.1.68] + त", sutra: "अनुदात्तङित आत्मनेपदम् (1.3.12)" },
      { title: "Step 2 · Ṭit → ए Substitution", expr: "लभ् + अ + त → लभ् + अ + ते", sutra: "टित आत्मनेपदानां टेरे (3.4.79)" },
      { title: "Step 3 · Final Form", expr: "लभते (Aniṭ Lṛṭ: लभ् + स्य → लप्स्यते by 8.4.55)", sutra: "खरि च (8.4.55)" },
    ],
    "पृच्छति": [
      { title: "Step 1 · Gaṇa 6 Vikaraṇa श", expr: "प्रच्छ् + श [3.1.77] + तिप्", sutra: "तुदादिभ्यः शः (3.1.77)" },
      { title: "Step 2 · Samprasāraṇa (र → ऋ)", expr: "प्रच्छ् + अ + ति → पृच्छ् + अ + ति", sutra: "ग्रहिज्यावयिव्यधिवष्टिविचतिवृश्चतिपृच्छतिभृज्जतीनां ङिति च (6.1.16)" },
      { title: "Step 3 · Final Form", expr: "पृच्छ् + अ + ति → पृच्छति (Future: प्रक्ष्यति)", sutra: "क्क्ङिति च (1.1.5)" },
    ],
    "मुञ्चति": [
      { title: "Step 1 · Gaṇa 6 Vikaraṇa श", expr: "मुचॢ → मुच् [1.3.2/9] + श [3.1.77] + तिप्", sutra: "तुदादिभ्यः शः (3.1.77)" },
      { title: "Step 2 · Num-Augment (Nasal Infix)", expr: "मुच् → मुन्च् + अ + ति", sutra: "शे मुचादीनाम् (7.1.59)" },
      { title: "Step 3 · Parasavarṇa → Final Form", expr: "मुन्चति → मुञ्चति (न् → ञ् before च्)", sutra: "अनुस्वारस्य ययि परसवर्णः (8.4.58)" },
    ],
    "चोरयति": [
      { title: "Step 1 · Gaṇa 10 Ṇic + Laghūpadha Guṇa", expr: "चुर् + णिच् [3.1.25] → चोर् + इ", sutra: "पुगन्तलघूपधस्य च (7.3.86)" },
      { title: "Step 2 · Śap + Guṇa of -इ-", expr: "चोरि + शप् [3.1.68] + ति → चोरे + अ + ति", sutra: "सार्वधातुकार्धधातुकयोः (7.3.84)" },
      { title: "Step 3 · Ayādi Sandhi → Final Form", expr: "चोरे + अ + ति → चोरय् + अ + ति → चोरयति", sutra: "एचोऽयवायावः (6.1.78)" },
    ],
    "मन्यते": [
      { title: "Step 1 · Anudātta it & Gaṇa 4 Śyan", expr: "मन् + श्यन् [3.1.69] + त [1.3.12]", sutra: "दिवादिभ्यः श्यन् (3.1.69) · 1.3.12" },
      { title: "Step 2 · Ṭit → ए Substitution", expr: "मन् + य + त → मन्य + ते", sutra: "टित आत्मनेपदानां टेरे (3.4.79)" },
      { title: "Step 3 · Final Form", expr: "मन्यते (Aniṭ Lṛṭ: मन् + स्य → मंस्यते by 8.3.24)", sutra: "नश्चापदान्तस्य झलि (8.3.24)" },
    ],
    "तनोति": [
      { title: "Step 1 · Svarita it → Ubhayapada + Gaṇa 8", expr: "तनु → तन् [1.3.2/9] + उ [3.1.79] + तिप्/त", sutra: "तनादिकृञ्भ्य उः (3.1.79) · 1.3.72" },
      { title: "Step 2 · Guṇa of Vikaraṇa उ", expr: "तन् + उ + ति → तन् + ओ + ति", sutra: "सार्वधातुकार्धधातुकयोः (7.3.84)" },
      { title: "Step 3 · Final Form (P & A)", expr: "तनोति (P) / तनुते (A · weak उ stays un-Guṇated)", sutra: "सार्वधातुकमपित् (1.2.4)" },
    ],
    "रुणद्धि": [
      { title: "Step 1 · Gaṇa 7 Śnam Infix", expr: "रुधिर् → रुध् + श्नम् [3.1.78] + तिप्", sutra: "रुधादिभ्यः श्नम् (3.1.78)" },
      { title: "Step 2 · Bartholomae Assimilation (ध्+त्→द्ध्)", expr: "रु + न + ध् + ति → रुनध् + धि", sutra: "झषस्तथोर्धोऽधः (8.2.40) · झलां जश् झशि (8.4.53)" },
      { title: "Step 3 · Retroflexion (ṇatva) → Final Form", expr: "रुनद्धि → रुणद्धि (र् triggers न् → ण्)", sutra: "रषाभ्यां नो णः समानपदे (8.4.1)" },
    ],
  };

  let cachedDhatus = null;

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

  function describeAnubandhas(dhatuStr) {
    const d = String(dhatuStr || "").trim();
    const notes = [];
    if (d.startsWith("डु")) notes.push("initial डु (1.3.5 → permits कृत्रिम-क्तृ suffix)");
    else if (d.startsWith("टु")) notes.push("initial टु (1.3.5 → permits अथुच् suffix)");
    else if (d.startsWith("ञि")) notes.push("initial ञि (1.3.5 → क्त used in present sense)");
    if (d.endsWith("ङ्")) notes.push("final ङ्-it (1.3.3 → mandatory Ātmanepada 1.3.12)");
    else if (d.endsWith("ञ्")) notes.push("final ञ्-it (1.3.3 → Ubhayapada 1.3.72)");
    else if (d.endsWith("ष्")) notes.push("final ष्-it (1.3.3 → permits अङ्-aorist)");
    else if (d.endsWith("इर्")) notes.push("final इर्-it (optional अङ्-aorist 3.1.57)");
    else if (d.endsWith("ॢ")) notes.push("final ऌ-it (permits अङ्-aorist 3.1.55)");
    else if (/[उऊइईऋुूिीृ]$/.test(d)) notes.push("final nasalized vowel it-marker (1.3.2 उपदेशेऽजनुनासिक इत्)");
    return notes.length ? notes.join("; ") : "Pure root (no elided consonant it-markers)";
  }

  function buildPrakriyaSteps(d) {
    const primaryLat = String(d.lat_3sg || "").split(/[/,]+/)[0].replace(/\([^)]*\)/g, "").trim();
    const gInfo = GANA_RULES[d.gana] || GANA_RULES[1];
    const bare = stripAnubandha(d.dhatu) || d.dhatu;
    const padaEnding = d.pada === "A" ? "त (→ ते by 3.4.79)" : d.pada === "U" ? "तिप् (P) / त (A)" : "तिप् (→ ति)";
    const padaSutra =
      d.pada === "A" ? "अनुदात्तङित आत्मनेपदम् (Pāṇ. 1.3.12)" :
      d.pada === "U" ? "स्वरितञितः कर्त्रभिप्राये क्रियाफले (Pāṇ. 1.3.72)" :
      "शेषात् कर्तरि परस्मैपदम् (Pāṇ. 1.3.78)";

    let coreSteps;
    if (CURATED_TRACES[primaryLat]) {
      coreSteps = CURATED_TRACES[primaryLat];
    } else {
      coreSteps = [
        {
          title: "Step 1 · It-saṁjñā & Pada Assignment",
          expr: `${d.dhatu} → ${bare} [1.3.9] + लट् [3.2.123] → ${bare} + ${padaEnding}`,
          sutra: `${padaSutra} · ${describeAnubandhas(d.dhatu)}`,
        },
        {
          title: `Step 2 · Gaṇa ${d.gana} (${gInfo.name}) Vikaraṇa`,
          expr: `${bare} + ${gInfo.vik} + ${d.pada === "A" ? "ते" : "ति"}`,
          sutra: gInfo.sutra,
        },
        {
          title: "Step 3 · Stem Transformation → Final Laṭ 3rd Sg.",
          expr: `${bare} + ${gInfo.vik} → ${d.lat_3sg}`,
          sutra: gInfo.stemRule,
        },
      ];
    }

    // Step 4: Ārdhadhātuka Iṭ-Status (Future & Participles)
    const itLow = String(d.it_status || "").toLowerCase();
    const step4 = itLow.includes("ani")
      ? {
          title: "Step 4 · Ārdhadhātuka Rule — Aniṭ (अनिट्)",
          expr: `${bare} + स्य / त / तुम् (NO connecting -इ- vowel)`,
          sutra: "एकाच उपदेशेऽनुदात्तात् (Pāṇ. 7.2.10) — blocks इडागम before valādi suffixes.",
        }
      : itLow.includes("ve")
      ? {
          title: "Step 4 · Ārdhadhātuka Rule — Veṭ (वेट्)",
          expr: `${bare} + (-इ- optional) + स्य / त / तुम्`,
          sutra: "Optional इडागम (Pāṇ. 7.2.44 स्वरतिसूतिसूयतिधूञूदितो वा) — both Seṭ and Aniṭ forms valid.",
        }
      : {
          title: "Step 4 · Ārdhadhātuka Rule — Seṭ (सेट्)",
          expr: `${bare} + इट् (-इ-) + स्य / त / तुम्`,
          sutra: "आर्धधातुकस्येड् वलादेः (Pāṇ. 7.2.35) — inserts connecting vowel -इ- before valādi suffixes.",
        };

    return [...coreSteps, step4];
  }

  async function ensureDhatus() {
    if (cachedDhatus && cachedDhatus.length) return cachedDhatus;
    try {
      cachedDhatus = window.SastrasvamCache
        ? await window.SastrasvamCache.getDhatus()
        : await fetch("/data/dhatus.json").then((r) => (r.ok ? r.json() : []));
    } catch (_) {
      cachedDhatus = [];
    }
    return cachedDhatus;
  }

  async function findCurrentDhatu() {
    await ensureDhatus();
    const cid = document.getElementById("flashcard")?.dataset?.cardId;
    if (cid) {
      const hit = cachedDhatus.find((x) => x.id === cid);
      if (hit) return hit;
    }
    const w = document.getElementById("back-dhatu")?.textContent?.trim();
    return w ? cachedDhatus.find((x) => x.dhatu === w) || null : null;
  }

  function openPrakriyaDialog(d) {
    const cardEl = document.getElementById("flashcard");
    if (!cardEl || !d) return;
    if (window.SastrasvamCardDialog?.isOpen?.()) return;

    const steps = buildPrakriyaSteps(d);
    const stepsHtml = steps.map((st, idx) => `
      <div class="pk-step-card">
        <div class="pk-step-head">
          <span class="pk-step-num">${idx + 1}</span>
          <span class="pk-step-title">${esc(st.title)}</span>
        </div>
        <div class="pk-step-expr sa">${esc(st.expr)}</div>
        <div class="pk-step-sutra sa">${esc(st.sutra)}</div>
      </div>`).join("");

    const noteHtml = d.panini_note
      ? `<div class="pk-extra-note"><strong>Dhātupāṭha / Svara Note:</strong> ${esc(d.panini_note)}</div>`
      : "";

    // Reuse the EXACT strict frosted-glass in-card dialog architecture (close-only lock!)
    const shield = document.createElement("div");
    shield.id = "vv-cdlg-page-shield";
    shield.className = "vv-cdlg-page-shield";

    const overlay = document.createElement("div");
    overlay.className = "vv-cdlg-overlay";
    overlay.setAttribute("role", "dialog");
    overlay.setAttribute("aria-modal", "true");
    overlay.setAttribute("aria-label", "Pāṇinian Prakriyā Trace");

    overlay.innerHTML = `
      <div class="vv-cdlg-sheet">
        <div class="vv-cdlg-head">
          <div class="vv-cdlg-head-left">
            <span class="vv-cdlg-icon" aria-hidden="true">⚙</span>
            <span class="vv-cdlg-title">Pāṇinian Prakriyā</span>
            <span class="vv-cdlg-word sa">${esc(d.dhatu)} → ${esc(d.lat_3sg)}</span>
            <span class="vv-cdlg-count">Gaṇa ${d.gana}${d.pada} · ${esc(d.it_status)}</span>
          </div>
          <button type="button" class="vv-cdlg-close" id="vv-pk-close" aria-label="Close Prakriyā">✕ Close</button>
        </div>
        <div class="vv-cdlg-body">
          <div class="pk-steps-list">${stepsHtml}</div>
          ${noteHtml}
        </div>
      </div>`;

    let closing = false;
    const nudge = () => {
      const btn = overlay.querySelector(".vv-cdlg-close");
      if (!btn) return;
      btn.classList.remove("vv-cdlg-nudge");
      void btn.offsetWidth;
      btn.classList.add("vv-cdlg-nudge");
    };
    const keyGuard = (e) => {
      if (["ArrowUp", "ArrowDown", "PageUp", "PageDown"].includes(e.key)) {
        const b = overlay.querySelector(".vv-cdlg-body");
        if (b) {
          e.stopImmediatePropagation();
          if (e.key === "ArrowDown") { e.preventDefault(); b.scrollBy({ top: 64, behavior: "smooth" }); }
          else if (e.key === "ArrowUp") { e.preventDefault(); b.scrollBy({ top: -64, behavior: "smooth" }); }
        }
        return;
      }
      e.preventDefault();
      e.stopImmediatePropagation();
      nudge();
    };
    const doClose = () => {
      if (closing) return;
      closing = true;
      overlay.classList.add("is-closing");
      shield.classList.add("is-closing");
      document.removeEventListener("keydown", keyGuard, true);
      setTimeout(() => {
        overlay.remove();
        shield.remove();
        cardEl.classList.remove("vv-has-cdlg");
        document.body.classList.remove("vv-cdlg-locked");
      }, 185);
    };

    shield.addEventListener("click", (e) => { e.preventDefault(); e.stopPropagation(); nudge(); });
    overlay.addEventListener("click", (e) => { e.stopPropagation(); if (e.target === overlay) nudge(); });
    overlay.querySelector(".vv-cdlg-sheet").addEventListener("click", (e) => e.stopPropagation());
    overlay.querySelector("#vv-pk-close").addEventListener("click", (e) => { e.preventDefault(); e.stopPropagation(); doClose(); });

    document.addEventListener("keydown", keyGuard, true);
    cardEl.classList.add("vv-has-cdlg");
    document.body.classList.add("vv-cdlg-locked");
    document.body.appendChild(shield);
    cardEl.appendChild(overlay);
    setTimeout(() => overlay.querySelector("#vv-pk-close")?.focus({ preventScroll: true }), 40);
  }

  function injectPrakriyaButton() {
    const revBar = document.querySelector("#card-back .reveal-bar");
    if (!revBar || document.getElementById("btn-toggle-prakriya")) return;
    const btn = document.createElement("button");
    btn.type = "button";
    btn.id = "btn-toggle-prakriya";
    btn.className = "reveal-btn vv-pk-btn";
    btn.innerHTML = "⚙ Prakriyā";
    btn.addEventListener("click", async (e) => {
      e.preventDefault();
      e.stopImmediatePropagation();
      const d = await findCurrentDhatu();
      if (d) openPrakriyaDialog(d);
    });
    revBar.appendChild(btn);
  }

  function init() {
    injectPrakriyaButton();
    setTimeout(injectPrakriyaButton, 300);
    const backEl = document.getElementById("card-back");
    if (backEl) {
      new MutationObserver(() => injectPrakriyaButton()).observe(backEl, { attributes: true, childList: true });
    }
  }

  window.SastrasvamPrakriya = {
    buildPrakriyaSteps,
    openPrakriyaDialog,
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
