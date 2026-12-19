"""Generates the SVG banner and cards for the profile README."""
from pathlib import Path

OUT = Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)
BG, FG, MUTED, ACCENT = "#0d1117", "#e6edf3", "#8b949e", "#58a6ff"
FONT = "font-family='-apple-system,Segoe UI,Helvetica,Arial,sans-serif'"

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def banner():
    # Plays once on load, then holds: 1) ghost word, 2) grainy glow, 3) brush stroke under the name.
    return f"""<svg xmlns='http://www.w3.org/2000/svg' width='840' height='220' viewBox='0 0 840 220'>
<defs>
<linearGradient id='g' x1='0' x2='1'><stop offset='0' stop-color='{ACCENT}'/><stop offset='1' stop-color='#a371f7'/></linearGradient>
<radialGradient id='glow' cx='0.78' cy='0.35' r='0.7'><stop offset='0' stop-color='#a371f7' stop-opacity='.55'/><stop offset='.45' stop-color='{ACCENT}' stop-opacity='.22'/><stop offset='1' stop-color='{BG}' stop-opacity='0'/></radialGradient>
<filter id='grain'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 0'/></filter>
<filter id='rough'><feTurbulence type='fractalNoise' baseFrequency='.04 .9' numOctaves='2' seed='3'/><feDisplacementMap in='SourceGraphic' scale='9'/></filter>
<clipPath id='c'><rect width='840' height='220' rx='16'/></clipPath>
</defs>
<style>
.s1{{opacity:0;animation:f 1s cubic-bezier(.2,.7,.2,1) .8s forwards}}
.s2{{opacity:0;animation:f 1.2s ease-in-out 1.7s forwards}}
.s3{{stroke-dasharray:720;stroke-dashoffset:720;animation:d 1.1s cubic-bezier(.6,0,.2,1) 2.9s forwards}}
.gh{{transform:translateX(30px);animation:sl 1s cubic-bezier(.2,.7,.2,1) .8s forwards}}
@keyframes f{{to{{opacity:1}}}}
@keyframes d{{to{{stroke-dashoffset:0}}}}
@keyframes sl{{to{{transform:none}}}}
@media (prefers-reduced-motion:reduce){{.s1,.s2{{animation:none;opacity:1}}.s3{{animation:none;stroke-dashoffset:0}}.gh{{animation:none;transform:none}}}}
</style>
<g clip-path='url(#c)'>
<rect width='840' height='220' fill='{BG}'/>
<g class='s2'><rect width='840' height='220' fill='url(#glow)'/><rect width='840' height='220' filter='url(#grain)' opacity='.09'/></g>
<g class='s1'><text class='gh' x='840' y='200' text-anchor='end' {FONT} font-size='150' font-weight='800' fill='none' stroke='#e6edf3' stroke-opacity='.13' stroke-width='1.5' letter-spacing='-4'>build.</text></g>
<path class='s3' d='M36 112 C 180 100, 330 104, 470 98' fill='none' stroke='url(#g)' stroke-width='14' stroke-linecap='round' filter='url(#rough)' opacity='.9'/>
<text x='40' y='92' {FONT} font-size='46' font-weight='700' fill='{FG}'>Sohum Mondal</text>
<text x='40' y='148' {FONT} font-size='20' fill='{MUTED}'>I build a bunch of cool stuff.</text>
<text x='40' y='182' {FONT} font-size='16' fill='url(#g)'>apps · tools · personal finance education</text>
<rect x='0' y='216' width='840' height='4' fill='url(#g)'/>
</g>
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
