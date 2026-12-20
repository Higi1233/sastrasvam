import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORE_DIR = ROOT / "core_panini"
BATCHES_DIR = ROOT / "batches"
OUTPUT_FILE = ROOT / "data" / "dhatus.json"

VALID_PADAS = {"P", "A", "U"}
VALID_IT = {"seṭ", "aniṭ", "veṭ"}
VALID_KARMA = {"sak", "ak"}


def norm_key(dhatu: str) -> str:
    s = dhatu.strip()
    s = re.sub(r"^(टुओ|टु|डु|ञि|ओ)", "", s)
    if s.startswith("ष"):
        s = "स" + s[1:]
    elif s.startswith("ण"):
        s = "न" + s[1:]
    elif s.startswith("ष्ठ"):
        s = "स्थ" + s[2:]
    elif s.startswith("ष्ण"):
        s = "स्न" + s[2:]
    elif s.startswith("ष्म"):
        s = "स्म" + s[2:]
    elif s.startswith("ष्व"):
        s = "स्व" + s[2:]
    s = re.sub(r"(िर्|उष्|इर्|ञ्|ङ्|क्|प्|ट्|ल्|ॢ|्)$", "", s)
    s = re.sub(r"[िीुूेो]$", "", s)
    s = re.sub(r"[अ-ह]्$", lambda m: m.group(0)[0], s)
    s = re.sub(r"[ंङञणनम]्", "", s)
    return s


def load_core_tsvs() -> list[dict]:
    entries = []
    seen_nums = set()
    for tf in sorted(CORE_DIR.glob("*.tsv")):
        lines = tf.read_text(encoding="utf-8-sig").splitlines()
        for idx, line in enumerate(lines, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("|")
            if len(parts) != 11:
                raise SystemExit(f"[{tf.name}:{idx}] Expected 11 pipe fields, got {len(parts)}: {line}")
            num_s, dhatu, gana_s, pada, it_s, karma, subgroup, artha_sa, artha_en, lat_3sg, p_note = [p.strip() for p in parts]
            num = int(num_s)
            gana = int(gana_s)
            if gana not in range(1, 11) or pada not in VALID_PADAS or it_s not in VALID_IT or karma not in VALID_KARMA:
                raise SystemExit(f"[{tf.name}:{idx}] Invalid metadata: {line}")
            if num in seen_nums:
                continue
            seen_nums.add(num)
            entries.append({
                "id": f"jg_{num:04d}",
                "jg_num": num,
                "batch": math.ceil(num / 10),
                "dhatu": dhatu,
                "gana": gana,
                "pada": pada,
                "it_status": it_s,
                "karma": karma,
                "subgroup": subgroup,
                "artha_sa": artha_sa,
                "artha_en": artha_en,
                "lat_3sg": lat_3sg,
                "panini_note": p_note,
                "examples": [],
                "derived_words": [],
            })
    return sorted(entries, key=lambda x: x["jg_num"])


def load_rich_batches() -> list[dict]:
    rich = []
    for bf in sorted(BATCHES_DIR.glob("*.json")):
        data = json.loads(bf.read_text(encoding="utf-8-sig"))
        if isinstance(data, list):
            rich.extend(data)
    return rich


def main() -> None:
    CORE_DIR.mkdir(exist_ok=True)
    BATCHES_DIR.mkdir(exist_ok=True)
    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    core = load_core_tsvs()
    rich = load_rich_batches()

    core_index: dict[tuple[str, int, str], dict] = {}
    core_loose: dict[tuple[str, int], dict] = {}
    for c in core:
        k = (norm_key(c["dhatu"]), c["gana"], c["pada"])
        core_index.setdefault(k, c)
        core_loose.setdefault((norm_key(c["dhatu"]), c["gana"]), c)

    unmatched_rich = []
    matched_count = 0
    core_by_num = {c['jg_num']: c for c in core}
    for r in rich:
        k = (norm_key(r["dhatu"]), r["gana"], r["pada"])
        target = (
            (core_by_num.get(r["jg_num"]) if r.get("jg_num") and r["jg_num"] <= 1138 else None)
            or core_index.get(k)
            or core_loose.get((norm_key(r["dhatu"]), r["gana"]))
        )
        if target:
            target["examples"] = r.get("examples", [])
            target["derived_words"] = r.get("derived_words", [])
            matched_count += 1
        else:
            r.setdefault("panini_note", "")
            r.setdefault("jg_num", 9000 + len(unmatched_rich))
            unmatched_rich.append(r)

    final_list = core + unmatched_rich

    try:
        import sys as _sys
        _sys.path.insert(0, str(ROOT))
        from polish_cards_and_iast import format_dhatu_iast as _fmt_iast
        for _item in final_list:
            _item["iast"] = _fmt_iast(_item.get("dhatu", ""), _item.get("subgroup", ""))
    except Exception:
        pass

    OUTPUT_FILE.write_text(
        json.dumps(final_list, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )
    with_quotes = sum(1 for d in final_list if d.get("examples"))
    print(f"Built {OUTPUT_FILE.name}: {len(final_list)} total dhātus ({len(core)} Pāṇinian core + {len(unmatched_rich)} standalone batch entries; {with_quotes} with scriptural quotes, {matched_count} merged).")


if __name__ == "__main__":
    main()
