from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 1. Patch index.html
html_path = ROOT / "index.html"
html = html_path.read_text(encoding="utf-8-sig")

old_back = """        <div class="card-back hidden" id="card-back">
          <div class="back-header">
            <span class="back-dhatu sa" id="back-dhatu"></span>
            <span class="back-meta" id="back-meta"></span>
          </div>

          <div class="core-line" id="back-core"></div>

          <div class="section-block">
            <div class="section-label">Scriptural Usage</div>
            <div id="back-examples" class="examples-list"></div>
          </div>

          <div class="section-block">
            <div class="section-label">Famous Derived Words</div>
            <div id="back-words" class="words-grid"></div>
          </div>
        </div>"""

new_back = """        <div class="card-back hidden" id="card-back">
          <div class="back-header">
            <span class="back-dhatu sa" id="back-dhatu"></span>
            <span class="back-meta" id="back-meta"></span>
          </div>

          <div class="core-line" id="back-core"></div>

          <div class="reveal-bar">
            <button type="button" class="reveal-btn" id="btn-toggle-examples">Show Scriptural Usage</button>
            <button type="button" class="reveal-btn" id="btn-toggle-words">Show Derived Words</button>
          </div>

          <div class="section-block hidden" id="sec-examples">
            <div class="section-label">Scriptural Usage</div>
            <div id="back-examples" class="examples-list"></div>
          </div>

          <div class="section-block hidden" id="sec-words">
            <div class="section-label">Famous Derived Words</div>
            <div id="back-words" class="words-grid"></div>
          </div>
        </div>"""

if "btn-toggle-examples" in html:
    print("index.html: already patched")
elif old_back in html:
    html_path.write_text(html.replace(old_back, new_back, 1), encoding="utf-8")
    print("index.html: updated")
else:
    raise SystemExit("index.html: could not find expected card-back block")

# 2. Append styles to styles.css
css_path = ROOT / "styles.css"
css = css_path.read_text(encoding="utf-8-sig")

css_addon = """
/* Prominent Answer + Collapsible Sections */
.core-line {
  font-size: 1.5rem;
  font-weight: 600;
  text-align: center;
  padding: 1.5rem 0.5rem;
  margin-bottom: 0.75rem;
  color: var(--text);
  line-height: 1.7;
}

.reveal-bar {
  display: flex;
  justify-content: center;
  gap: 0.65rem;
  flex-wrap: wrap;
  margin-bottom: 1rem;
}

.reveal-btn {
  background: var(--surface-2);
  color: var(--accent);
  border: 1px solid rgba(224, 169, 82, 0.35);
  padding: 0.45rem 0.9rem;
  border-radius: 8px;
  font-size: 0.82rem;
  font-weight: 600;
  cursor: pointer;
}
.reveal-btn:hover { background: var(--accent-soft); }
.reveal-btn.open { background: var(--accent); color: #121316; }
"""

if "/* Prominent Answer + Collapsible Sections */" in css:
    print("styles.css: already patched")
else:
    css_path.write_text(css.rstrip() + "\n" + css_addon, encoding="utf-8")
    print("styles.css: appended")

# 3. Patch app.js
js_path = ROOT / "app.js"
js = js_path.read_text(encoding="utf-8-sig")

helper_fn = """function resetRevealSections() {
  el("sec-examples").classList.add("hidden");
  el("sec-words").classList.add("hidden");
  el("btn-toggle-examples").classList.remove("open");
  el("btn-toggle-words").classList.remove("open");
  el("btn-toggle-examples").textContent = "Show Scriptural Usage";
  el("btn-toggle-words").textContent = "Show Derived Words";
}

function renderFlashcard() {
  resetRevealSections();"""

toggle_listeners = """  el("flashcard").addEventListener("click", flipCard);
  el("btn-toggle-examples").addEventListener("click", (e) => {
    e.stopPropagation();
    const sec = el("sec-examples");
    const isOpen = !sec.classList.toggle("hidden");
    e.currentTarget.classList.toggle("open", isOpen);
    e.currentTarget.textContent = isOpen ? "Hide Scriptural Usage" : "Show Scriptural Usage";
  });
  el("btn-toggle-words").addEventListener("click", (e) => {
    e.stopPropagation();
    const sec = el("sec-words");
    const isOpen = !sec.classList.toggle("hidden");
    e.currentTarget.classList.toggle("open", isOpen);
    e.currentTarget.textContent = isOpen ? "Hide Derived Words" : "Show Derived Words";
  });"""

if "function resetRevealSections()" in js:
    print("app.js: already patched")
else:
    if "function renderFlashcard() {" not in js:
        raise SystemExit("app.js: could not find renderFlashcard()")
    if 'el("flashcard").addEventListener("click", flipCard);' not in js:
        raise SystemExit("app.js: could not find flashcard click listener")
    js = js.replace("function renderFlashcard() {", helper_fn, 1)
    js = js.replace('  el("flashcard").addEventListener("click", flipCard);', toggle_listeners, 1)
    js_path.write_text(js, encoding="utf-8")
    print("app.js: updated")
