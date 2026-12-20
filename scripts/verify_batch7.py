import json
from pathlib import Path

d = json.loads(Path("data/dhatus.json").read_text(encoding="utf-8"))
targets = {159, 245, 488, 504, 534, 537, 584, 696, 823, 862}
hits = [x for x in d if x.get("jg_num") in targets and x.get("examples")]
print(f"Batch 7 Core Merge: {len(hits)} / 10")
for x in hits:
    print(f"  #{x['jg_num']} {x['dhatu']} ({x['gana']}{x['pada']}) -> {len(x['examples'])} quotes, {len(x['derived_words'])} words")
