import re
from pathlib import Path

root = Path(".")
ticker_p = root / "sastrasvam_ticker.js"
js = ticker_p.read_text(encoding="utf-8-sig")

TICKER_CSS = r"""
body.tk-active { padding-bottom: 62px !important; }
.tk-dock {
  position: fixed !important; left: 0 !important; right: 0 !important; bottom: 0 !important;
  z-index: 900 !important; height: 48px !important;
  background: rgba(18, 20, 28, 0.95) !important; backdrop-filter: blur(10px);
  border-top: 1px solid rgba(224, 169, 82, 0.42) !important;
  display: flex !important; align-items: center !important;
  box-shadow: 0 -8px 28px rgba(0, 0, 0, 0.45);
}
html[data-theme="light"] .tk-dock {
  background: rgba(255, 252, 245, 0.96) !important;
  border-top-color: rgba(49, 59, 114, 0.3) !important;
}
.tk-dock.hidden { display: none !important; }
.tk-badge-left {
  flex-shrink: 0; display: inline-flex; align-items: center; gap: 0.35rem;
  padding: 0 0.85rem; height: 100%; background: var(--accent, #e0a952);
  color: #121316; font-size: 0.76rem; font-weight: 800; letter-spacing: 0.04em;
  text-transform: uppercase; cursor: pointer; border: none;
}
html[data-theme="light"] .tk-badge-left { color: #ffffff; }
.tk-viewport {
  flex: 1; overflow: hidden !important; height: 100%; display: flex; align-items: center; position: relative;
  mask-image: linear-gradient(to right, transparent, #000 18px, #000 calc(100% - 18px), transparent);
  -webkit-mask-image: linear-gradient(to right, transparent, #000 18px, #000 calc(100% - 18px), transparent);
}
.tk-track {
  display: flex !important; flex-wrap: nowrap !important; align-items: center; gap: 0.75rem;
  width: max-content !important; padding-left: 0.5rem;
  animation: tkMarquee var(--tk-dur, 165s) linear infinite !important;
}
.tk-viewport:hover .tk-track, .tk-dock.paused .tk-track { animation-play-state: paused !important; }
@keyframes tkMarquee { 0% { transform: translateX(0); } 100% { transform: translateX(-50%); } }
.tk-chip {
  flex-shrink: 0; display: inline-flex; align-items: center; gap: 0.45rem;
  background: var(--surface-2, #1c1f29); color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38); border-left: 3px solid var(--chip-col, #e0a952);
  border-radius: 8px; padding: 0.28rem 0.72rem; font-size: 0.81rem; cursor: pointer; white-space: nowrap;
}
.tk-chip:hover { transform: translateY(-1px); border-color: var(--chip-col, #e0a952); }
.tk-chip-cat { font-size: 0.68rem; font-weight: 800; text-transform: uppercase; color: var(--chip-col, #e0a952); }
.tk-controls {
  flex-shrink: 0; display: flex; align-items: center; gap: 0.28rem;
  padding: 0 0.55rem; border-left: 1px solid var(--border, #2c2f38); height: 100%;
}
.tk-ctrl-btn {
  background: var(--surface-2, #1c1e24); color: var(--text, #e8e6e1);
  border: 1px solid var(--border, #2c2f38); border-radius: 7px;
  padding: 0.22rem 0.48rem; font-size: 0.74rem; font-weight: 700; cursor: pointer;
}
.tk-restore-pill {
  position: fixed; left: 0.85rem; bottom: 0.85rem; z-index: 900;
  background: var(--surface, #16181d); color: var(--accent, #e0a952);
  border: 1.5px solid var(--accent, #e0a952); border-radius: 999px;
  padding: 0.36rem 0.8rem; font-size: 0.78rem; font-weight: 700; cursor: pointer;
}
.tk-restore-pill.hidden { display: none !important; }
.tk-wall-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(235px, 1fr)); gap: 0.7rem; }
.tk-sticky-card {
  background: var(--surface-2, #1c1e24); border: 1px solid var(--border, #2c2f38);
  border-top: 3px solid var(--chip-col, #e0a952); border-radius: 11px;
  padding: 0.85rem 0.95rem; cursor: pointer; display: flex; flex-direction: column; gap: 0.35rem;
}
"""

inject_fn = f"""  function ensureTickerStyles() {{
    if (document.getElementById("tk-inline-styles")) return;
    const st = document.createElement("style");
    st.id = "tk-inline-styles";
    st.textContent = `{TICKER_CSS}`;
    document.head.appendChild(st);
  }}
"""

if "function ensureTickerStyles()" not in js:
    js = js.replace("  function renderDock() {", inject_fn + "\n  function renderDock() {\n    ensureTickerStyles();", 1)
    ticker_p.write_text(js, encoding="utf-8")
    print("sastrasvam_ticker.js: self-injected ticker CSS")
else:
    print("sastrasvam_ticker.js: already self-injects CSS")

sw_p = root / "sw.js"
if sw_p.exists():
    sw = sw_p.read_text(encoding="utf-8-sig")
    sw = re.sub(r'const CACHE_NAME = "sastrasvam-v\d+";', 'const CACHE_NAME = "sastrasvam-v9";', sw)
    sw_p.write_text(sw, encoding="utf-8")
    print("sw.js: bumped cache to sastrasvam-v9")
