import json
from pathlib import Path

d = json.loads(Path("data/dhatus.json").read_text(encoding="utf-8"))

targets = {1, 226, 231, 235, 239, 247, 492, 583, 844, 878}
hits = [x for x in d if x.get("jg_num") in targets and x.get("examples")]
print(f"Batch 6 Core Merge: {len(hits)} / 10")
for x in hits:
    print(f"  #{x['jg_num']} {x['dhatu']} ({x['gana']}{x['pada']}) -> {len(x['examples'])} quotes, {len(x['derived_words'])} words")

standalone = [x for x in d if x.get("jg_num", 0) >= 9000]
print(f"\nStandalone batch entries ({len(standalone)}):")
for x in standalone:
    print(f"  {x['id']} | {x['dhatu']} ({x['gana']}{x['pada']}) | {x['artha_en']}")
