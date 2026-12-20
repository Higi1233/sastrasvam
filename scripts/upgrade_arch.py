import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 1. Create Cloudflare Pages SPA _redirects file
(ROOT / "_redirects").write_text("/* /index.html 200\n", encoding="utf-8")
print("_redirects: created")

# 2. Patch index.html (root-relative assets, fix vocab-link class, wire top nav routes)
html_path = ROOT / "index.html"
html = html_path.read_text(encoding="utf-8-sig")

html = html.replace('href="styles.css"', 'href="/styles.css"')
html = html.replace('src="app.js"', 'src="/app.js"')
html = html.replace('class="mode-btn vocab-link"', 'class="vocab-link"')

# Wire top nav buttons with data-section if not already wired
nav_map = {
    "Dhātus": "dhatu",
    "Tiṅ": "tin",
    "Sup": "sup",
    "Kṛt": "krt",
    "Taddhita": "taddhita",
}
for label, slug in nav_map.items():
    if f'data-section="{slug}"' not in html:
        html = re.sub(
            rf'(<(?:button|span|a)[^>]*>)\s*{re.escape(label)}\s*(</(?:button|span|a)>)',
            rf'<button type="button" class="nav-tab" data-section="{slug}">{label}</button>',
            html,
            count=1,
        )

# Add placeholder panel for non-dhatu sections if missing
if 'id="section-placeholder"' not in html:
    placeholder = """
    <section id="section-placeholder" class="placeholder-panel hidden">
      <h2 id="placeholder-title"></h2>
      <p id="placeholder-desc"></p>
      <button type="button" class="reveal-btn" id="btn-back-dhatu">Return to Dhātus (/dhatu)</button>
    </section>
  </main>"""
    html = html.replace("</main>", placeholder, 1)

html_path.write_text(html, encoding="utf-8")
print("index.html: updated")

# 3. Patch styles.css (standalone vocab-link + placeholder panel)
css_path = ROOT / "styles.css"
css = css_path.read_text(encoding="utf-8-sig")

css_addon = """
/* Standalone Vocabulary Link & Section Routing */
a.vocab-link {
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  padding: 0.45rem 0.9rem;
  border-radius: 8px;
  font-size: 0.85rem;
  font-weight: 600;
  background: var(--surface-2);
  border: 1px solid rgba(224, 169, 82, 0.45);
  color: var(--accent);
}
a.vocab-link:hover { background: var(--accent-soft); }

.nav-tab {
  background: transparent;
  border: 1px solid transparent;
  color: var(--muted);
  padding: 0.35rem 0.75rem;
  border-radius: 8px;
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
}
.nav-tab:hover { color: var(--text); }
.nav-tab.active {
  background: var(--accent-soft);
  border-color: rgba(224, 169, 82, 0.4);
  color: var(--accent);
}

.placeholder-panel {
  max-width: 640px;
  margin: 3rem auto;
  padding: 2rem;
  text-align: center;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 14px;
}
.placeholder-panel h2 { color: var(--accent); margin-bottom: 0.75rem; }
.placeholder-panel p { color: var(--muted); margin-bottom: 1.5rem; line-height: 1.6; }
"""

if "/* Standalone Vocabulary Link & Section Routing */" not in css:
    css_path.write_text(css.rstrip() + "\n" + css_addon, encoding="utf-8")
    print("styles.css: appended")
else:
    print("styles.css: already patched")

# 4. Patch app.js (root-relative fetch, guard mode-btn, add /dhatu SPA router)
js_path = ROOT / "app.js"
js = js_path.read_text(encoding="utf-8-sig")

js = js.replace('fetch("data/dhatus.json"', 'fetch("/data/dhatus.json"')

if "if (!btn.dataset.mode) return;" not in js:
    js = js.replace(
        'document.querySelectorAll(".mode-btn").forEach((btn) => {\n    btn.addEventListener("click", () => {',
        'document.querySelectorAll(".mode-btn").forEach((btn) => {\n    btn.addEventListener("click", () => {\n      if (!btn.dataset.mode) return;',
        1,
    )

router_code = """
/* Clean Path Routing (/dhatu, /tin, /sup, /krt, /taddhita) */
const SECTION_INFO = {
  dhatu: { title: "Dhātus (धातवः)", desc: "" },
  tin: { title: "Tiṅ Pratyayas (तिङ्प्रत्ययाः)", desc: "Lakāra conjugation drills across Laṭ, Liṭ, Luṭ, Lṛṭ, Loṭ, Laṅ, Vidhiliṅ, Āśīrliṅ, Luṅ, and Lṛṅ — coming soon." },
  sup: { title: "Sup Pratyayas (सुप्प्रत्ययाः)", desc: "Vibhakti declension tables and nominal stem mastery — coming soon." },
  krt: { title: "Kṛt Pratyayas (कृत्प्रत्ययाः)", desc: "Primary verbal derivatives (Ktvā, Lyap, Tumun, Śatṛ, Śānac, Kta, Ktavatu, Tavyat) — coming soon." },
  taddhita: { title: "Taddhita Pratyayas (तद्धितप्रत्ययाः)", desc: "Secondary nominal derivatives (Matup, Tva, Tal, Aṇ, Ṭhak) — coming soon." }
};

function navigateSection(slug, push = true) {
  const key = SECTION_INFO[slug] ? slug : "dhatu";
  if (push && window.location.pathname !== `/${key}`) {
    window.history.pushState({}, "", `/${key}`);
  }
  document.querySelectorAll(".nav-tab").forEach((t) =>
    t.classList.toggle("active", t.dataset.section === key)
  );
  const isDhatu = key === "dhatu";
  const placeholder = el("section-placeholder");
  document.querySelectorAll("main > *:not(#section-placeholder)").forEach((node) => {
    if (isDhatu) {
      if (node.classList.contains("view")) {
        node.classList.toggle("hidden", node.id !== `view-${currentMode}`);
      } else {
        node.classList.remove("hidden");
      }
    } else {
      node.classList.add("hidden");
    }
  });
  if (placeholder) {
    placeholder.classList.toggle("hidden", isDhatu);
    if (!isDhatu) {
      el("placeholder-title").textContent = SECTION_INFO[key].title;
      el("placeholder-desc").textContent = SECTION_INFO[key].desc;
    }
  }
}

function initRouter() {
  document.querySelectorAll(".nav-tab").forEach((tab) => {
    tab.addEventListener("click", () => navigateSection(tab.dataset.section, true));
  });
  const backBtn = el("btn-back-dhatu");
  if (backBtn) backBtn.addEventListener("click", () => navigateSection("dhatu", true));
  window.addEventListener("popstate", () => {
    const slug = window.location.pathname.replace(/^\\/|\\/$/g, "") || "dhatu";
    navigateSection(slug, false);
  });
  const initialSlug = window.location.pathname.replace(/^\\/|\\/$/g, "") || "dhatu";
  navigateSection(initialSlug, window.location.pathname === "/");
}
"""

if "function initRouter()" not in js:
    js = js.replace("init();", router_code + "\ninit().then(initRouter);", 1)
    js_path.write_text(js, encoding="utf-8")
    print("app.js: updated with SPA router and vocab fix")
else:
    print("app.js: already patched")
