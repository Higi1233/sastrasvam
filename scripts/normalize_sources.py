import json
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BATCHES_DIR = ROOT / "batches"

CAT_MAP = {
    "Śruti": "Śruti (श्रुतिः)",
    "Brahma Sūtra": "Brahma Sūtra (ब्रह्मसूत्रम्)",
    "Brahma Sūtra Bhāṣya Tradition": "Brahma Sūtra Bhāṣya (ब्रह्मसूत्रभाष्यम्)",
    "Itihāsa": "Itihāsa (इतिहासः)",
    "Sāttvika Purāṇa": "Purāṇa (पुराणम्)",
    "Purāṇa": "Purāṇa (पुराणम्)",
    "Sāttvika Tradition": "Śāstra (शास्त्रम्)",
    "Vyākaraṇa": "Vyākaraṇa (व्याकरणम्)",
}

BILINGUAL_TAGS = tuple(CAT_MAP.values())

TEXT_MAP = {
    "तैत्तिरीयनारायणोपनिषत्": "Taittirīya Nārāyaṇa Upaniṣad",
    "तैत्तिरीयब्राह्मणप्रसङ्गः": "Taittirīya Brāhmaṇa (Context)",
    "बृहदारण्यकप्रसङ्गः": "Bṛhadāraṇyaka Upaniṣad (Context)",
    "श्रीविष्णुसहस्रनामप्रसङ्गः": "Śrī Viṣṇu Sahasranāma (Context)",
    "बृहदारण्यकोपनिषत्": "Bṛhadāraṇyaka Upaniṣad",
    "श्वेताश्वतरोपनिषत्": "Śvetāśvatara Upaniṣad",
    "तैत्तिरीयोपनिषत्": "Taittirīya Upaniṣad",
    "ईशावास्योपनिषत्": "Īśāvāsya Upaniṣad",
    "मुण्डकोपनिषत्": "Muṇḍaka Upaniṣad",
    "ऐतरेयोपनिषत्": "Aitareya Upaniṣad",
    "कठोपनिषत्": "Kaṭha Upaniṣad",
    "छान्दोग्योपनिषत्": "Chāndogya Upaniṣad",
    "श्रीमद्भगवद्गीता": "Śrīmad Bhagavad Gītā",
    "श्रीविष्णुसहस्रनाम": "Śrī Viṣṇu Sahasranāma",
    "माधवीयधातुवृत्तिः": "Mādhavīya Dhātuvṛtti",
    "वाल्मीकिरामायणम्": "Vālmīki Rāmāyaṇa",
    "श्रीमद्भागवतम्": "Śrīmad Bhāgavatam",
    "पद्मपुराणम्": "Padma Purāṇa",
    "ब्रह्मसंहिता": "Brahma Saṁhitā",
    "महाभारतम्": "Mahābhārata",
    "ऋग्वेदः": "Ṛgveda",
    "(भ्वादिः परस्मैपदी)": "(Bhvādi · Parasmaipada)",
    "(भ्वादिः आत्मनेपदी)": "(Bhvādi · Ātmanepada)",
    "(चुरादिः कथादिः)": "(Curādi · Kathādi)",
    "(अरण्यकाण्डम्)": "(Araṇyakāṇḍa)",
    "(सुन्दरकाण्डम्)": "(Sundarakāṇḍa)",
    "(बालकाण्डम्)": "(Bālakāṇḍa)",
    "(शान्तिपर्व)": "(Śānti Parva)",
    "(भीष्मपर्व)": "(Bhīṣma Parva)",
    "(प्रसङ्गः)": "(Context)",
}

TEXT_KEYS_SORTED = sorted(TEXT_MAP.keys(), key=len, reverse=True)
DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")


def to_bilingual(src: str) -> str:
    src = unicodedata.normalize("NFC", src.strip())
    src = src.replace("Sāttvika Purāṇa", "Purāṇa")

    if any(src.startswith(tag) for tag in BILINGUAL_TAGS):
        return src

    parts = [p.strip() for p in src.split("·", 1)]
    cat = CAT_MAP.get(parts[0], parts[0])
    if len(parts) == 1:
        return cat

    sa_ref = parts[1]
    en_ref = sa_ref.translate(DEV_DIGITS)
    for sa in TEXT_KEYS_SORTED:
        en_ref = en_ref.replace(sa, TEXT_MAP[sa])

    return f"{cat} · {en_ref} ({sa_ref})"


total_changed = 0
for bf in sorted(BATCHES_DIR.glob("*.json")):
    data = json.loads(bf.read_text(encoding="utf-8-sig"))
    file_changed = 0
    for entry in data:
        for ex in entry.get("examples", []):
            old = ex["source"]
            new = to_bilingual(old)
            if new != old:
                ex["source"] = new
                file_changed += 1
    bf.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    total_changed += file_changed
    print(f"{bf.name}: {len(data)} dhātus ({file_changed} citations updated)")

print(f"Total citations normalized: {total_changed}")
