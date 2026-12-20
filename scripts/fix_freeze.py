from pathlib import Path

root = Path(".")
vs_path = root / "vakyatra_suite.js"
js = vs_path.read_text(encoding="utf-8-sig")

old_sync_target = 'sub.textContent = devToIast(devTxt);'
new_sync_target = 'const nextIast = devToIast(devTxt); if (sub.textContent !== nextIast) sub.textContent = nextIast;'
if old_sync_target in js:
    js = js.replace(old_sync_target, new_sync_target, 1)

old_watchers = """  function attachWatchers() {
    ["card-front", "card-back", "avy-card-front", "avy-card-back"].forEach((id) => {
      const node = document.getElementById(id);
      if (!node) return;
      const obs = new MutationObserver(() => {
        syncDynamicIast();
        if (prefs.autoSpeak && (id === "card-back" || id === "avy-card-back") && !node.classList.contains("hidden")) {
          const w = document.getElementById(id === "card-back" ? "back-dhatu" : "avy-back-word");
          if (w) speakSanskrit(w.textContent);
        }
      });
      obs.observe(node, { attributes: true, childList: true, subtree: true, characterData: true });
    });"""

new_watchers = """  let syncScheduled = false;
  function scheduleSync() {
    if (syncScheduled) return;
    syncScheduled = true;
    requestAnimationFrame(() => {
      syncScheduled = false;
      syncDynamicIast();
    });
  }

  function attachWatchers() {
    // 1. Observe class flips ONLY (no subtree/childList on card containers -> prevents infinite loop)
    ["card-front", "card-back", "avy-card-front", "avy-card-back"].forEach((id) => {
      const node = document.getElementById(id);
      if (!node) return;
      const obs = new MutationObserver(() => {
        scheduleSync();
        if (prefs.autoSpeak && (id === "card-back" || id === "avy-card-back") && !node.classList.contains("hidden")) {
          const w = document.getElementById(id === "card-back" ? "back-dhatu" : "avy-back-word");
          if (w) speakSanskrit(w.textContent);
        }
      });
      obs.observe(node, { attributes: true, attributeFilter: ["class"] });
    });

    // 2. Observe leaf word nodes ONLY so sibling IAST/audio updates never re-trigger the observer
    const dhFront = document.getElementById("card-front");
    const dhFrontWord = document.getElementById("front-dhatu") || dhFront?.querySelector(".dhatu-main, .front-word, h1, h2");
    const avFrontWord = document.getElementById("avy-front-word");
    [dhFrontWord, avFrontWord].forEach((wordEl) => {
      if (!wordEl) return;
      const wObs = new MutationObserver(() => scheduleSync());
      wObs.observe(wordEl, { childList: true, characterData: true, subtree: true });
    });"""

if old_watchers not in js:
    raise SystemExit("ERROR: Could not find old attachWatchers block in vakyatra_suite.js")

js = js.replace(old_watchers, new_watchers, 1)
vs_path.write_text(js, encoding="utf-8")
print("vakyatra_suite.js: fixed MutationObserver infinite loop")

sw_path = root / "sw.js"
if sw_path.exists():
    sw = sw_path.read_text(encoding="utf-8-sig")
    sw = sw.replace('const CACHE_NAME = "sastrasvam-v1";', 'const CACHE_NAME = "sastrasvam-v2";')
    sw_path.write_text(sw, encoding="utf-8")
    print("sw.js: bumped cache to sastrasvam-v2")
