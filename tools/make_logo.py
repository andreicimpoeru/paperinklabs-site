"""Build the paperink labs logo SVGs from Playpen Sans outlines (no font needed to display them).

    python3 -m venv /tmp/v && /tmp/v/bin/pip install fonttools
    /tmp/v/bin/python tools/make_logo.py path/to/PlaypenSans.ttf   # variable TTF, the one in ink-sort/fonts

Writes logo.svg (light), logo-dark.svg, favicon.svg and prints the <symbol>s used inline by the pages.
Layout (font units, baseline y=0): "paper" 700 · "ink" 700 knocked out of a rounded ink block · "labs" 400 at half size.
"""
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

src = sys.argv[1]
fonts = {w: instancer.instantiateVariableFont(TTFont(src), {"wght": w}) for w in (700, 400)}

def word(text, weight, x0=0, scale=1.0):
    f = fonts[weight]; gs = f.getGlyphSet(); cmap = f.getBestCmap(); hm = f["hmtx"]
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.0f}"); x = 0
    for ch in text:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (scale, 0, 0, -scale, x0 + x * scale, 0)))
        x += hm[g][0]
    return pen.getCommands()

# "ink" ink bounds: x 56..1578, y -822..15 (flipped). Block pads it 130 sideways.
BX, BY, BW, BH, R = 3040, -960, 1782, 1220, 110
paper = word("paper", 700)
ink = word("ink", 700, x0=BX + 130 - 56)
labs = word("labs", 400, x0=BX + BW + 120 - 42, scale=0.5)
VB = "0 -1000 5920 1300"
FAV = f"{BX} {BY + BH / 2 - BW / 2:.0f} {BW} {BW}"

def full(ink_c, paper_c, gray_c):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB}" width="592" height="130">'
            f'<path fill="{ink_c}" d="{paper}"/><rect x="{BX}" y="{BY}" width="{BW}" height="{BH}" rx="{R}" fill="{ink_c}"/>'
            f'<path fill="{paper_c}" d="{ink}"/><path fill="{gray_c}" d="{labs}"/></svg>\n')

open("logo.svg", "w").write(full("#000", "#fff", "#555"))
open("logo-dark.svg", "w").write(full("#fff", "#000", "#aaa"))
open("favicon.svg", "w").write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{FAV}" width="48" height="48">'
    '<style>.b{fill:#000}.t{fill:#fff}@media (prefers-color-scheme:dark){.b{fill:#fff}.t{fill:#000}}</style>'
    f'<rect class="b" x="{BX}" y="{BY}" width="{BW}" height="{BH}" rx="{R}"/><path class="t" d="{ink}"/></svg>\n')
print(f'<symbol id="logo" viewBox="{VB}"><path fill="var(--ink)" d="{paper}"/>'
      f'<rect x="{BX}" y="{BY}" width="{BW}" height="{BH}" rx="{R}" fill="var(--ink)"/>'
      f'<path fill="var(--paper)" d="{ink}"/><path fill="var(--graphite)" d="{labs}"/></symbol>')
