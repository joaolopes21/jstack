"""Build assets/banner.svg from assets/joao.png.

GitHub shows README images through <img>, which loads no external fonts or
images. So the portrait is embedded as a data URI and the big title is drawn
as pixel rects. Run: python3 assets/make_banner.py
"""
import base64
import random
import io
import pathlib

from PIL import Image

HERE = pathlib.Path(__file__).parent
W, H = 1280, 360

BLUE, BROWN, SKIN, INK, RED, WHITE = "#0135b1", "#622106", "#fee5cd", "#1c1121", "#e0301e", "#ffffff"
BEIGE, NAVY, GREEN, YELLOW = "#ece9d8", "#003c74", "#3c9a3c", "#ffd23f"
UI = "Tahoma, Verdana, 'DejaVu Sans', sans-serif"
MONO = "ui-monospace, Menlo, Consolas, monospace"

GLYPH = {
    "J": ["#####", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
}
CURSOR = [
    "#..........", "##.........", "#o#........", "#oo#.......", "#ooo#......",
    "#oooo#.....", "#ooooo#....", "#oooooo#...", "#ooooooo#..", "#oooooooo#.",
    "#ooooo#####", "#oo#oo#....", "#o#.#oo#...", "##..#oo#...", "#....#oo#..",
    ".....#oo#..", "......##...",
]


def portrait(height):
    im = Image.open(HERE / "joao.png").convert("RGB")
    width = round(im.width * height / im.height)
    small = im.resize((width, height), Image.LANCZOS).quantize(16, method=Image.FASTOCTREE)
    buf = io.BytesIO()
    small.save(buf, "PNG", optimize=True)
    return width, "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def pixels(rows, x0, y0, s, colors):
    return "".join(
        f'<rect x="{x0 + c * s}" y="{y0 + r * s}" width="{s}" height="{s}" fill="{colors[v]}"/>'
        for r, row in enumerate(rows) for c, v in enumerate(row) if v in colors
    )


def pixel_word(word, x0, y0, s, fill, shadow, off):
    out = []
    for color, d in ((shadow, off), (fill, 0)):
        for i, ch in enumerate(word):
            out.append(pixels(GLYPH[ch], x0 + i * 6 * s + d, y0 + d, s, {"#": color}))
    return f'<g shape-rendering="crispEdges">{"".join(out)}</g>'


def word_width(word, s):
    return len(word) * 6 * s - s


def title_button(x, y, kind):
    fill = "url(#close)" if kind == "x" else "url(#btn)"
    glyph = {
        "_": f'<rect x="{x + 5}" y="{y + 13}" width="8" height="3" fill="{WHITE}"/>',
        "o": f'<rect x="{x + 5}" y="{y + 5}" width="11" height="11" fill="none" stroke="{WHITE}" stroke-width="2"/><rect x="{x + 5}" y="{y + 5}" width="11" height="3" fill="{WHITE}"/>',
        "x": f'<path d="M{x + 6} {y + 6} l9 9 M{x + 15} {y + 6} l-9 9" stroke="{WHITE}" stroke-width="2.5" stroke-linecap="round"/>',
    }[kind]
    return f'<rect x="{x}" y="{y}" width="21" height="21" rx="3" fill="{fill}" stroke="{WHITE}" stroke-width="1"/>{glyph}'


def window(x, y, w, h, title, body, buttons="_ox"):
    bx = x + w - 6 - 23 * len(buttons)
    btns = "".join(title_button(bx + 23 * i, y + 4, k) for i, k in enumerate(buttons))
    return f'''
<g>
  <rect x="{x + 6}" y="{y + 8}" width="{w}" height="{h}" rx="8" fill="#000" opacity="0.45"/>
  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#0831d9"/>
  <rect x="{x}" y="{y}" width="{w}" height="30" rx="8" fill="url(#title)"/>
  <rect x="{x}" y="{y + 22}" width="{w}" height="8" fill="url(#title)"/>
  <rect x="{x + 4}" y="{y + 30}" width="{w - 8}" height="{h - 34}" fill="{body}"/>
  <text x="{x + 11}" y="{y + 21}" font-family="{UI}" font-size="14" font-weight="700" fill="#0a1a5c">{title}</text>
  <text x="{x + 10}" y="{y + 20}" font-family="{UI}" font-size="14" font-weight="700" fill="{WHITE}">{title}</text>
  {btns}
</g>'''


def build():
    pw, pimg = portrait(236)

    joao = window(30, 22, 240, 290, "joao.bmp", WHITE) + (
        f'<image href="{pimg}" x="{34 + (232 - pw) // 2}" y="62" width="{pw}" height="236"/>'
    )

    bubble = f'''
<g filter="url(#wob)">
  <path d="M318 34 h214 a14 14 0 0 1 14 14 v30 a14 14 0 0 1 -14 14 h-170 l-58 36 l26 -36 h-12 a14 14 0 0 1 -14 -14 v-30 a14 14 0 0 1 14 -14z" fill="{WHITE}"/>
</g>
<text x="418" y="70" text-anchor="middle" font-family="{MONO}" font-size="21" font-weight="700" fill="{INK}">just ship it!</text>'''

    s = 13
    jx = 560 - word_width("JSTACK", s) // 2
    jy = 118
    title = f'''
{pixel_word("JSTACK", jx, jy, s, SKIN, BLUE, 6)}
<path d="M{jx} {jy + 122} q38 -13 76 0 t76 0 t76 0 t76 0 t76 0 t76 0" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round" filter="url(#wob)"/>
<text x="{jx + 2}" y="{jy + 174}" font-family="{UI}" font-size="25" font-weight="700" fill="{INK}">pstack's rigor, João's workflow</text>
<text x="{jx}" y="{jy + 172}" font-family="{UI}" font-size="25" font-weight="700" fill="{SKIN}">pstack's rigor, João's workflow</text>'''

    dx, dy, dw, dh = 858, 62, 392, 184
    triangle = f'''
<path d="M{dx + 42} {dy + 50} l22 40 h-44z" fill="{YELLOW}" stroke="#8a6d00" stroke-width="2" stroke-linejoin="round"/>
<rect x="{dx + 40}" y="{dy + 62}" width="4" height="15" rx="1" fill="{INK}"/>
<rect x="{dx + 40}" y="{dy + 80}" width="4" height="4" rx="1" fill="{INK}"/>'''
    ok_x, ok_y = dx + dw // 2 - 92, dy + dh - 50
    dialog = window(dx, dy, dw, dh, "jstack.exe", BEIGE, buttons="x") + triangle + f'''
<text font-family="{UI}" font-size="16" fill="{INK}">
  <tspan x="{dx + 84}" y="{dy + 66}">It compiles.</tspan>
  <tspan x="{dx + 84}" y="{dy + 90}">But did you watch it work?</tspan>
</text>
<rect x="{ok_x}" y="{ok_y}" width="80" height="28" rx="3" fill="url(#okbtn)" stroke="{NAVY}" stroke-width="1"/>
<rect x="{ok_x + 2}" y="{ok_y + 2}" width="76" height="24" rx="2" fill="none" stroke="#f8b636" stroke-width="2"/>
<text x="{ok_x + 40}" y="{ok_y + 19}" text-anchor="middle" font-family="{UI}" font-size="14" fill="{INK}">Prove it</text>
<rect x="{ok_x + 104}" y="{ok_y}" width="80" height="28" rx="3" fill="url(#okbtn)" stroke="#a8a294" stroke-width="1"/>
<text x="{ok_x + 144}" y="{ok_y + 19}" text-anchor="middle" font-family="{UI}" font-size="14" fill="#a8a294">Skip</text>
<g shape-rendering="crispEdges">{pixels(CURSOR, ok_x + 66, ok_y + 20, 2, {"#": "#000", "o": WHITE})}</g>'''

    balloon = f'''
<path d="M1016 266 h244 a8 8 0 0 1 8 8 v28 a8 8 0 0 1 -8 8 h-42 l-10 14 l-4 -14 h-180 a8 8 0 0 1 -8 -8 v-28 a8 8 0 0 1 8 -8z" fill="#ffffe1" stroke="#000" stroke-width="1"/>
<circle cx="1034" cy="288" r="9" fill="#2b6fd6"/>
<text x="1034" y="293" text-anchor="middle" font-family="Georgia, serif" font-size="14" font-weight="700" font-style="italic" fill="{WHITE}">i</text>
<text x="1052" y="293" font-family="{UI}" font-size="13" fill="{INK}">52 skills, 24 playbooks loaded</text>'''


    rnd = random.Random(4)
    stars = "".join(
        f'<rect x="{rnd.randrange(0, W)}" y="{rnd.randrange(0, 240)}" width="{z}" height="{z}" fill="{c}"/>'
        for z, c in [(rnd.choice((2, 2, 3)), rnd.choice((WHITE, WHITE, YELLOW, "#9fc3ff"))) for _ in range(70)]
    )
    twinkle = "".join(
        f'<g transform="translate({x} {y})"><rect x="-1" y="-5" width="2" height="10" fill="{WHITE}"/><rect x="-5" y="-1" width="10" height="2" fill="{WHITE}"/>'
        f'<animate attributeName="opacity" values="1;0.15;1" dur="{d}s" repeatCount="indefinite"/></g>'
        for x, y, d in ((560, 30, 2.2), (760, 100, 3.1), (1100, 30, 2.7), (300, 230, 3.6), (1220, 255, 2.4))
    )
    sky = f'''
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<g shape-rendering="crispEdges" opacity="0.85">{stars}</g>
{twinkle}
<mask id="moon"><circle cx="800" cy="46" r="20" fill="#fff"/><circle cx="810" cy="40" r="17" fill="#000"/></mask>
<circle cx="800" cy="46" r="20" fill="#fff3c4" mask="url(#moon)"/>
<path d="M0 262 Q 320 196 660 246 T 1280 236 V{H} H0Z" fill="#2f8b3a"/>
<path d="M0 262 Q 320 196 660 246 T 1280 236" fill="none" stroke="#5fbd5f" stroke-width="3"/>
<path d="M0 304 Q 420 250 840 298 T 1280 288 V{H} H0Z" fill="#1f6b2a"/>'''

    ty = H - 34

    def task(x, label, pressed):
        fill = "#1e52b7" if pressed else "#3c81f3"
        return (f'<rect x="{x}" y="{ty + 4}" width="150" height="26" rx="3" fill="{fill}" stroke="#1941a5"/>'
                f'<text x="{x + 12}" y="{ty + 22}" font-family="{UI}" font-size="13" fill="{WHITE}">{label}</text>')

    taskbar = f'''
<rect x="0" y="{ty}" width="{W}" height="34" fill="url(#bar)"/>
<rect x="0" y="{ty}" width="{W}" height="2" fill="#3c81f3"/>
<path d="M0 {ty} h96 a14 17 0 0 1 0 34 h-96z" fill="url(#start)"/>
<g shape-rendering="crispEdges">{pixels(GLYPH["J"], 12, ty + 10, 2, {"#": SKIN})}</g>
<text x="27" y="{ty + 24}" font-family="{UI}" font-size="19" font-weight="700" font-style="italic" fill="#1d5a1d">start</text>
<text x="26" y="{ty + 23}" font-family="{UI}" font-size="19" font-weight="700" font-style="italic" fill="{WHITE}">start</text>
{task(124, "joao.bmp", False)}
{task(280, "/jstack:go", True)}
<rect x="1150" y="{ty}" width="130" height="34" fill="url(#tray)"/>
<rect x="1150" y="{ty}" width="1" height="34" fill="#0b4cb0"/>
<text x="1215" y="{ty + 22}" text-anchor="middle" font-family="{UI}" font-size="13" fill="{WHITE}">v1.0.0</text>'''

    defs = f'''
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1448"/><stop offset="0.55" stop-color="#13267a"/><stop offset="0.8" stop-color="#2a4fb8"/><stop offset="1" stop-color="#4a7fe0"/></linearGradient>
<linearGradient id="title" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d8bff"/><stop offset="0.15" stop-color="#0a5ae8"/><stop offset="0.8" stop-color="{BLUE}"/><stop offset="1" stop-color="#0a3fc4"/></linearGradient>
<linearGradient id="btn" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5c9cff"/><stop offset="1" stop-color="#1f56d8"/></linearGradient>
<linearGradient id="close" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f28a6c"/><stop offset="1" stop-color="{RED}"/></linearGradient>
<linearGradient id="okbtn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WHITE}"/><stop offset="1" stop-color="#d6d0c4"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d69e0"/><stop offset="0.5" stop-color="#245edb"/><stop offset="1" stop-color="#1941a5"/></linearGradient>
<linearGradient id="start" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fbd5f"/><stop offset="0.5" stop-color="{GREEN}"/><stop offset="1" stop-color="#2a7a2a"/></linearGradient>
<linearGradient id="tray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c9cf0"/><stop offset="1" stop-color="#0d6fd0"/></linearGradient>
<filter id="wob"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7"/></filter>'''

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="jstack: pstack's rigor, João's workflow">
<defs>{defs}</defs>
{sky}
{joao}
{bubble}
{title}
{dialog}
{balloon}
{taskbar}
</svg>
'''


if __name__ == "__main__":
    out = HERE / "banner.svg"
    out.write_text(build(), encoding="utf-8")
    print(out, round(out.stat().st_size / 1024), "KB")
