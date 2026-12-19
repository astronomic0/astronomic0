"""Generates the SVG banner and cards for the profile README."""
from pathlib import Path

OUT = Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)
BG, FG, MUTED, ACCENT = "#0d1117", "#e6edf3", "#8b949e", "#58a6ff"
FONT = "font-family='-apple-system,Segoe UI,Helvetica,Arial,sans-serif'"

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def banner():
    return f"""<svg xmlns='http://www.w3.org/2000/svg' width='840' height='200' viewBox='0 0 840 200'>
<defs><linearGradient id='g' x1='0' x2='1'><stop offset='0' stop-color='{ACCENT}'/><stop offset='1' stop-color='#a371f7'/></linearGradient></defs>
<rect width='840' height='200' rx='16' fill='{BG}'/>
<rect x='0' y='196' width='840' height='4' fill='url(#g)'/>
<text x='40' y='90' {FONT} font-size='44' font-weight='700' fill='{FG}'>Sohum Mondal</text>
<text x='40' y='128' {FONT} font-size='20' fill='{MUTED}'>I build a bunch of cool stuff.</text>
<text x='40' y='162' {FONT} font-size='16' fill='url(#g)'>apps · tools · personal finance education</text>
</svg>"""

def card(name, tag, desc, color):
    return f"""<svg xmlns='http://www.w3.org/2000/svg' width='410' height='150' viewBox='0 0 410 150'>
<rect width='410' height='150' rx='12' fill='{BG}' stroke='#30363d'/>
<rect x='0' y='0' width='6' height='150' rx='3' fill='{color}'/>
<text x='28' y='48' {FONT} font-size='24' font-weight='700' fill='{FG}'>{esc(name)}</text>
<text x='28' y='76' {FONT} font-size='14' fill='{color}'>{esc(tag)}</text>
<text x='28' y='112' {FONT} font-size='14' fill='{MUTED}'>{esc(desc)}</text>
</svg>"""

CARDS = {
    "sotd": ("Sense on the Dollar", "founder", "Personal finance education for students", "#3fb950"),
    "right-on-time": ("Right on Time", "app", "Timers, stopwatches, and the time", ACCENT),
    "weather-or-not": ("Weather or Not", "app", "Clean, simple weather", "#d29922"),
    "noteorious": ("Noteorious", "app", "Notes and to-do lists", "#a371f7"),
}

(OUT / "banner.svg").write_text(banner())
for slug, args in CARDS.items():
    (OUT / f"{slug}.svg").write_text(card(*args))
print("generated", len(CARDS) + 1, "SVGs")
