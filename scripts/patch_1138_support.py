from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 1. Patch index.html: add panini_note box & Quotes-only filter
html_path = ROOT / "index.html"
html = html_path.read_text(encoding="utf-8-sig")

if 'id="back-panini-note"' not in html:
    html = html.replace(
        '<div class="core-line" id="back-core"></div>',
        '<div class="core-line" id="back-core"></div>\n          <div class="panini-note hidden" id="back-panini-note"></div>',
        1,
    )

if 'id="toggle-quoted"' not in html:
    html = html.replace(
        'Show tags on front</label>',
        'Show tags on front</label>\n        <label class="toggle-wrap"><input type="checkbox" id="toggle-quoted" /> Scriptural quotes only</label>',
        1,
    )

html_path.write_text(html, encoding="utf-8")
print("index.html: patched")

# 2. Patch styles.css: style panini-note pill
css_path = ROOT / "styles.css"
css = css_path.read_text(encoding="utf-8-sig")
if ".panini-note" not in css:
    css += """
/* Pāṇinian Reconciliation Note */
.panini-note {
  text-align: center;
  font-size: 0.8rem;
  color: var(--accent);
  background: var(--accent-soft);
  border: 1px solid rgba(224, 169, 82, 0.35);
  border-radius: 8px;
  padding: 0.35rem 0.75rem;
  margin: -0.25rem auto 1rem;
  max-width: 560px;
}
"""
    css_path.write_text(css, encoding="utf-8")
    print("styles.css: patched")

# 3. Patch app.js: hide empty toggle buttons, show panini_note, support toggle-quoted + s/ṣ n/ṇ search
js_path = ROOT / "app.js"
js = js_path.read_text(encoding="utf-8-sig")

if "toggle-quoted" not in js:
    js = js.replace(
        'if (pada !== "all" && d.pada !== pada) return false;',
        'if (pada !== "all" && d.pada !== pada) return false;\n    const qOnly = el("toggle-quoted");\n    if (qOnly && qOnly.checked && !(d.examples && d.examples.length)) return false;',
        1,
    )
    js = js.replace(
        'el("toggle-meta").addEventListener("change", renderFlashcard);',
        'el("toggle-meta").addEventListener("change", renderFlashcard);\n  if (el("toggle-quoted")) el("toggle-quoted").addEventListener("change", applyFilters);',
        1,
    )

if "back-panini-note" not in js:
    js = js.replace(
        'el("back-core").innerHTML = `<span class="sa">${d.artha_sa}</span> — ${d.artha_en} — <span class="sa">${d.lat_3sg}</span>`;',
        'el("back-core").innerHTML = `<span class="sa">${d.artha_sa}</span> — ${d.artha_en} — <span class="sa">${d.lat_3sg}</span>`;\n  const pNote = el("back-panini-note");\n  if (pNote) {\n    pNote.textContent = d.panini_note || "";\n    pNote.classList.toggle("hidden", !d.panini_note);\n  }\n  el("btn-toggle-examples").classList.toggle("hidden", !(d.examples && d.examples.length));\n  el("btn-toggle-words").classList.toggle("hidden", !(d.derived_words && d.derived_words.length));',
        1,
    )

if "normalizeSaSearch" not in js:
    js = js.replace(
        'function renderBrowse() {',
        'function normalizeSaSearch(str) {\n  return str.toLowerCase().replace(/ष/g, "स").replace(/ण/g, "न").replace(/ष्ठ/g, "स्थ");\n}\n\nfunction renderBrowse() {',
        1,
    )
    js = js.replace(
        'const q = el("browse-search").value.trim().toLowerCase();',
        'const q = normalizeSaSearch(el("browse-search").value.trim());',
        1,
    )
    js = js.replace(
        'return blob.includes(q);',
        'return normalizeSaSearch(blob).includes(q);',
        1,
    )

js_path.write_text(js, encoding="utf-8")
print("app.js: patched")
