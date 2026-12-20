import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOCAB_URL = "https://vakyatra.pages.dev/"

# 1. Patch index.html
html_path = ROOT / "index.html"
html = html_path.read_text(encoding="utf-8-sig")

vocab_tag = f'\n        <a class="mode-btn vocab-link" href="{VOCAB_URL}" target="_blank" rel="noopener noreferrer">Vocabulary ↗</a>'

if "vocab-link" in html:
    print("index.html: Vocabulary link already present")
else:
    pattern = r'(<button[^>]*data-mode="browse"[^>]*>.*?</button>)'
    new_html, count = re.subn(pattern, r"\1" + vocab_tag, html, count=1)
    if count == 0:
        raise SystemExit("index.html: could not find Browse mode button")
    html_path.write_text(new_html, encoding="utf-8")
    print("index.html: added Vocabulary link")

# 2. Append styling to styles.css
css_path = ROOT / "styles.css"
css = css_path.read_text(encoding="utf-8-sig")

css_addon = """
/* External Vocabulary Link (VakYatra) */
a.vocab-link {
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  border: 1px solid rgba(224, 169, 82, 0.4);
  color: var(--accent);
}
a.vocab-link:hover {
  background: var(--accent-soft);
}
"""

if "/* External Vocabulary Link (VakYatra) */" in css:
    print("styles.css: Vocabulary link styles already present")
else:
    css_path.write_text(css.rstrip() + "\n" + css_addon, encoding="utf-8")
    print("styles.css: appended Vocabulary link styles")
