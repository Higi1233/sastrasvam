import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BATCHES_DIR = ROOT / "batches"
OUTPUT_FILE = ROOT / "data" / "dhatus.json"

REQUIRED_KEYS = {
    "id", "batch", "dhatu", "gana", "pada",
    "it_status", "karma", "artha_sa", "artha_en",
    "lat_3sg", "examples", "derived_words"
}
VALID_PADAS = {"P", "A", "U"}
VALID_IT = {"seṭ", "aniṭ", "veṭ"}
VALID_KARMA = {"sak", "ak"}


def validate_entry(entry: dict, source_name: str) -> list[str]:
    errors = []
    missing = REQUIRED_KEYS - entry.keys()
    if missing:
        errors.append(f"[{source_name}] {entry.get('id', '?')}: missing keys {sorted(missing)}")
    if entry.get("gana") not in range(1, 11):
        errors.append(f"[{source_name}] {entry.get('id', '?')}: invalid gana '{entry.get('gana')}'")
    if entry.get("pada") not in VALID_PADAS:
        errors.append(f"[{source_name}] {entry.get('id', '?')}: invalid pada '{entry.get('pada')}'")
    if entry.get("it_status") not in VALID_IT:
        errors.append(f"[{source_name}] {entry.get('id', '?')}: invalid it_status '{entry.get('it_status')}'")
    if entry.get("karma") not in VALID_KARMA:
        errors.append(f"[{source_name}] {entry.get('id', '?')}: invalid karma '{entry.get('karma')}'")
    if not isinstance(entry.get("examples"), list) or not entry["examples"]:
        errors.append(f"[{source_name}] {entry.get('id', '?')}: 'examples' must be a non-empty list")
    if not isinstance(entry.get("derived_words"), list):
        errors.append(f"[{source_name}] {entry.get('id', '?')}: 'derived_words' must be a list")
    return errors


def main() -> None:
    BATCHES_DIR.mkdir(exist_ok=True)
    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    batch_files = sorted(BATCHES_DIR.glob("*.json"))
    if not batch_files:
        print(f"No batch JSON files found in {BATCHES_DIR}")
        sys.exit(1)

    merged: dict[str, dict] = {}
    all_errors: list[str] = []

    for bf in batch_files:
        try:
            # utf-8-sig safely strips Windows UTF-8 BOM if present
            data = json.loads(bf.read_text(encoding="utf-8-sig"))
        except json.JSONDecodeError as e:
            print(f"JSON syntax error in {bf.name}: {e}")
            sys.exit(1)

        if not isinstance(data, list):
            print(f"Error: {bf.name} must contain a JSON array [...]")
            sys.exit(1)

        for entry in data:
            errs = validate_entry(entry, bf.name)
            all_errors.extend(errs)
            if "id" in entry:
                merged[entry["id"]] = entry

    if all_errors:
        print("Validation failed:")
        for err in all_errors:
            print("  -", err)
        sys.exit(1)

    ordered = sorted(merged.values(), key=lambda x: (x["batch"], x["id"]))
    OUTPUT_FILE.write_text(
        json.dumps(ordered, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )

    batches_count = len({d["batch"] for d in ordered})
    print(f"Built {OUTPUT_FILE.name}: {len(ordered)} dhātus across {batches_count} batch(es) from {len(batch_files)} file(s).")


if __name__ == "__main__":
    main()