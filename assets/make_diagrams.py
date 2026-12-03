"""Build the Excalidraw-style README diagrams: assets/flow-go.svg and assets/go-vs-godeep.svg.

Shapes are drawn twice with jittered bezier strokes and hachure fills, the way
rough.js does it. The Virgil font (SIL OFL 1.1, assets/fonts) is subset to the
glyphs used and embedded, because GitHub's <img> loads no external fonts.
Needs fonttools and brotli. Run: python3 assets/make_diagrams.py
"""
import base64
import io
import math
import pathlib
import random

from fontTools import subset
from fontTools.ttLib import TTFont

HERE = pathlib.Path(__file__).parent
INK, SKIN = "#1c1121", "#fee5cd"
COLORS = {"blue": "#5b8cff", "brown": "#e08a4a", "skin": "#fee5cd", "red": "#ff5a44", "green": "#5fd068", "yellow": "#ffd23f"}
FONT_SIZE = 21


class Pen:
    def __init__(self, seed):
        self.rnd = random.Random(seed)
        self.out = []

    def off(self, a):
        return self.rnd.uniform(-a, a)

    def line_path(self, x1, y1, x2, y2, rough=1.0):
        length = math.hypot(x2 - x1, y2 - y1)
        offset = min(2.0, length / 10) * rough
        parts = []
        for o in (offset, offset / 2):
            div = 0.2 + self.rnd.random() * 0.2
            bx, by = (y2 - y1) / 200 * 2, (x1 - x2) / 200 * 2
            mx, my = self.off(abs(bx)) if bx else 0, self.off(abs(by)) if by else 0
            parts.append(
                f"M{x1 + self.off(o):.1f} {y1 + self.off(o):.1f} "
                f"C{mx + x1 + (x2 - x1) * div + self.off(o):.1f} {my + y1 + (y2 - y1) * div + self.off(o):.1f} "
                f"{mx + x1 + 2 * (x2 - x1) * div + self.off(o):.1f} {my + y1 + 2 * (y2 - y1) * div + self.off(o):.1f} "
                f"{x2 + self.off(o):.1f} {y2 + self.off(o):.1f}"
            )
        return " ".join(parts)

    def stroke(self, d, color, width=2.0, dash=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"{extra}/>')

    def polygon(self, pts, color, clip_id):
        d = " ".join(self.line_path(*pts[i], *pts[(i + 1) % len(pts)]) for i in range(len(pts)))
        clip = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
        self.hachure(clip, pts, color, clip_id)
        self.stroke(d, color)

    def ellipse(self, cx, cy, rx, ry, color, clip_id):
        n = 14
        pts = [(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]
        clip = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
        self.hachure(clip, pts, color, clip_id)
        for o in (2.0, 1.2):
            start = self.rnd.uniform(0, 2 * math.pi)
            ring = [(cx + (rx + self.off(o)) * math.cos(start + 2 * math.pi * k / n),
                     cy + (ry + self.off(o)) * math.sin(start + 2 * math.pi * k / n)) for k in range(n + 2)]
            d = f"M{ring[0][0]:.1f} {ring[0][1]:.1f}"
            for i in range(1, len(ring) - 1):
                p1, p2 = ring[i], ring[i + 1]
                d += f" Q{p1[0]:.1f} {p1[1]:.1f} {(p1[0] + p2[0]) / 2:.1f} {(p1[1] + p2[1]) / 2:.1f}"
            self.stroke(d, color)

    def hachure(self, clip, pts, color, clip_id, gap=11):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        span = (x1 - x0) + (y1 - y0)
        lines = []
        k = 0.0
        while k < span:
            lines.append(self.line_path(x0 + k, y0 - 4, x0 + k - (y1 - y0) - 8, y1 + 4, rough=0.6))
            k += gap
        self.out.append(f'<clipPath id="{clip_id}"><path d="{clip}"/></clipPath>')
        self.out.append(f'<g clip-path="url(#{clip_id})" opacity="0.3"><path d="{" ".join(lines)}" fill="none" stroke="{color}" stroke-width="1.6" stroke-linecap="round"/></g>')

    def arrow(self, pts, color=SKIN, dash=None, label=None, label_at=None):
        for a, b in zip(pts, pts[1:]):
            self.stroke(self.line_path(*a, *b), color, dash=dash)
        (ax, ay), (bx, by) = pts[-2], pts[-1]
        ang = math.atan2(by - ay, bx - ax)
        for s in (1, -1):
            hx, hy = bx - 14 * math.cos(ang + s * 0.45), by - 14 * math.sin(ang + s * 0.45)
            self.stroke(self.line_path(hx, hy, bx, by, rough=0.5), color)
        if label:
            self.text(*label_at, label, size=18, color=COLORS["yellow"])

    def text(self, x, y, s, size=FONT_SIZE, color=SKIN, anchor="middle"):
        s = s.replace("&", "&amp;").replace("<", "&lt;")
        self.out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" dominant-baseline="central" font-family="Virgil" font-size="{size}" fill="{color}" stroke="{INK}" stroke-width="5" stroke-linejoin="round" paint-order="stroke">{s}</text>')


def font_face(chars):
    font = TTFont(HERE / "fonts" / "Virgil.woff2")
    options = subset.Options()
    options.flavor = "woff2"
    sub = subset.Subsetter(options)
    sub.populate(text="".join(sorted(set(chars))))
    sub.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    data = base64.b64encode(buf.getvalue()).decode()
    return f'<style>@font-face{{font-family:Virgil;src:url(data:font/woff2;base64,{data}) format("woff2")}}</style>'


def svg(pen, w, h, label):
    body = "\n".join(pen.out)
    chars = "".join(part.split(">", 1)[1].split("<", 1)[0] for part in body.split("<text")[1:])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
            f'<defs>{font_face(chars + "<>&")}</defs><rect width="{w}" height="{h}" rx="14" fill="{INK}"/>\n{body}\n</svg>\n')


def box(pen, cx, cy, w, h, label, color, uid, size=FONT_SIZE):
    pen.polygon([(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)], COLORS[color], uid)
    pen.text(cx, cy, label, size=size)


def flow_go():
    pen = Pen(3)
    pen.ellipse(110, 150, 75, 34, COLORS["blue"], "c1")
    pen.text(110, 150, "request")
    pen.polygon([(330, 85), (420, 150), (330, 215), (240, 150)], COLORS["blue"], "c2")
    pen.text(330, 150, "ambiguous?")
    box(pen, 600, 70, 210, 60, "up to 5 questions", "blue", "c3")
    box(pen, 600, 230, 210, 60, "Got it: <goal>", "blue", "c4")
    box(pen, 860, 150, 150, 60, "playbook", "brown", "c5")
    box(pen, 1070, 150, 190, 60, "one agent codes", "brown", "c6")
    box(pen, 1075, 340, 264, 60, "verify on the real app", "skin", "c7")
    pen.ellipse(760, 340, 125, 36, COLORS["green"], "c8")
    pen.text(760, 340, "verified working tree")
    box(pen, 330, 340, 230, 60, "commit · push · PR", "red", "c9")

    pen.arrow([(187, 150), (236, 150)])
    pen.arrow([(380, 115), (492, 74)], label="yes", label_at=(430, 78))
    pen.arrow([(380, 185), (492, 226)], label="no", label_at=(430, 224))
    pen.arrow([(707, 80), (782, 135)])
    pen.arrow([(707, 220), (782, 165)])
    pen.arrow([(937, 150), (971, 150)])
    pen.arrow([(1070, 183), (1070, 306)])
    pen.arrow([(940, 340), (890, 340)])
    pen.arrow([(632, 340), (448, 340)], dash="8 8", label="only when you ask", label_at=(540, 312))
    return svg(pen, 1230, 400, "How /jstack:go runs")


def go_vs_godeep():
    pen = Pen(11)
    cols = [140, 375, 610, 845, 1080]
    for y, title, color in ((40, "/jstack:godeep", COLORS["red"]), (210, "/jstack:go", COLORS["blue"])):
        pen.stroke(" ".join(pen.line_path(*a, *b) for a, b in (((25, y), (1205, y)), ((1205, y), (1205, y + 140)), ((1205, y + 140), (25, y + 140)), ((25, y + 140), (25, y)))), color, dash="10 8")
        pen.text(45, y + 22, title, size=22, color=color, anchor="start")
    deep = [("grill with docs", "blue"), ("ADR + CONTEXT.md", "yellow"), ("your go-ahead", "green"), ("playbook", "brown"), ("verify", "skin")]
    for i, (label, color) in enumerate(deep):
        box(pen, cols[i], 120, 200, 56, label, color, f"d{i}", size=18)
        if i:
            pen.arrow([(cols[i - 1] + 103, 120), (cols[i] - 104, 120)])
    for i, (label, color) in ((0, ("up to 5 questions", "blue")), (3, ("playbook", "brown")), (4, ("verify", "skin"))):
        box(pen, cols[i], 290, 200, 56, label, color, f"g{i}", size=18)
    pen.arrow([(cols[0] + 103, 290), (cols[3] - 104, 290)], label="straight to work", label_at=(490, 268))
    pen.arrow([(cols[3] + 103, 290), (cols[4] - 104, 290)])
    return svg(pen, 1230, 370, "/jstack:go and /jstack:godeep")


def who_does_what():
    pen = Pen(23)
    box(pen, 615, 140, 250, 96, "", "green", "w1")
    pen.text(615, 122, "this chat", size=24)
    pen.text(615, 158, "writes all the code", size=19)
    pen.text(615, 222, "never splits a change across agents", size=17, color=COLORS["yellow"])
    box(pen, 175, 140, 220, 64, "Explore agent", "blue", "w2")
    pen.text(175, 196, "reads, never edits", size=17, color=COLORS["yellow"])
    pen.arrow([(488, 140), (289, 140)], label="big search", label_at=(390, 116))
    frame = [((870, 30), (1205, 30)), ((1205, 30), (1205, 262)), ((1205, 262), (870, 262)), ((870, 262), (870, 30))]
    pen.stroke(" ".join(pen.line_path(*a, *b) for a, b in frame), COLORS["red"], dash="10 8")
    pen.text(890, 52, "review panel", size=20, color=COLORS["red"], anchor="start")
    for i, (name, color) in enumerate((("Fable", "skin"), ("Opus", "brown"), ("Codex", "blue"))):
        box(pen, 1037, 98 + i * 54, 200, 40, name, color, f"w{3 + i}", size=18)
    pen.text(1037, 247, "tries to break it", size=16, color=COLORS["yellow"])
    pen.arrow([(742, 140), (866, 140)], label="on review", label_at=(804, 116))
    return svg(pen, 1230, 290, "Who does what: this chat writes all the code, an Explore agent only reads, and a review panel of Fable, Opus and Codex tries to break it")


if __name__ == "__main__":
    for name, build in (("flow-go.svg", flow_go), ("go-vs-godeep.svg", go_vs_godeep), ("who-does-what.svg", who_does_what)):
        out = HERE / name
        out.write_text(build(), encoding="utf-8")
        print(out, round(out.stat().st_size / 1024), "KB")
