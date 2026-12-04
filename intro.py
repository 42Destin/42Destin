import html

W, H = 1000, 600
MONO = "'JetBrains Mono','Fira Code','DejaVu Sans Mono',Menlo,'Lucida Console','Courier New',monospace"
BG, BAR, BORD = "#0c0d10", "#1b1d22", "#2a2d34"
WH, GR, DIM = "#e6e6e6", "#9aa0a8", "#5a5f67"
GRN, YE, RD, CY = "#7ddc7d", "#e5c07b", "#e06c75", "#56b6c2"
FZ, CW, LH = 15.0, 9.0, 25.0
esc = html.escape


class Anim:
    def __init__(self):
        self.css = []
        self.n = 0

    def uid(self):
        self.n += 1
        return f"c{self.n:x}"

    def key(self, frames, timing, dur, base=""):
        name = self.uid()
        body = "".join(f"{p:.3f}%{{{v}}}" for p, v in frames)
        self.css.append(f".{name}{{{base}animation:{name} {dur:.2f}s {timing} infinite both}}@keyframes {name}{{{body}}}")
        return name

    def appear(self, a, dur):
        p = a / dur * 100
        return self.key([(0, "visibility:hidden"), (p, "visibility:hidden"), (p, "visibility:visible"), (100, "visibility:visible")],
                        "step-end", dur, "visibility:hidden;")

    def window(self, a, b, dur):
        pa, pb = a / dur * 100, b / dur * 100
        return self.key([(0, "visibility:hidden"), (pa, "visibility:hidden"), (pa, "visibility:visible"),
                         (pb, "visibility:visible"), (pb, "visibility:hidden"), (100, "visibility:hidden")],
                        "step-end", dur, "visibility:hidden;")

    def type_mask(self, x, y, n, a, span, dur, h=19):
        x1 = x + n * CW + 2
        name = self.key([(0, "transform:scaleX(1)"), (a / dur * 100, f"transform:scaleX(1);animation-timing-function:steps({max(n, 1)},end)"),
                         ((a + span) / dur * 100, "transform:scaleX(0)"), (100, "transform:scaleX(0)")], "linear", dur)
        return f'<rect class="{name}" x="{x - 1:.1f}" y="{y - h + 4:.1f}" width="{x1 - x + 1:.1f}" height="{h}" fill="{BG}" style="transform-origin:{x1:.1f}px {y:.1f}px"/>'

    def blink(self, x, y, a, b, dur, w=9, h=17):
        name = self.key([(0, "visibility:hidden"), (a / dur * 100, "visibility:hidden"), (a / dur * 100, "visibility:visible"),
                         (b / dur * 100, "visibility:visible"), (b / dur * 100, "visibility:hidden"), (100, "visibility:hidden")],
                        "step-end", dur, "visibility:hidden;")
        blk = self.uid()
        self.css.append(f".{blk}{{animation:{blk} 1s steps(1,end) infinite}}@keyframes {blk}{{50%{{opacity:0}}}}")
        return f'<rect class="{name} {blk}" x="{x:.1f}" y="{y - h + 3:.1f}" width="{w}" height="{h}" fill="{WH}"/>'


def txt(x, y, s, fill, bold=False):
    if not s:
        return ""
    b = ' font-weight="600"' if bold else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}"{b}>{esc(s).replace(" ", "&#160;")}</text>'


def line(x, y, segs, default):
    out, cx = [], x
    for s, col in segs:
        out.append(txt(cx, y, s, col or default))
        cx += len(s) * CW
    return "".join(out)


FILE = [
    [("# ", DIM), ("42destin", CY)],
    [],
    [("> ", DIM), ("security researcher — binary exploitation & reverse engineering", GR)],
    [],
    [("- ", DIM), ("focus     ", WH), ("rop · heap · elf internals · malware analysis (lab only)", GR)],
    [("- ", DIM), ("playing   ", WH), ("root-me · ctf", GR)],
    [("- ", DIM), ("building  ", WH), ("small from-scratch tools in rust & python", GR)],
    [("- ", DIM), ("current   ", WH), ("ropscope — an elf recon + rop toolkit", GR)],
    [],
    [('"read the bytes, not the docs."', YE)],
]


EVENTS = [
    ("cmd", [("whoami", WH)]),
    ("out", [("42destin", GR)]),
    ("gap", None),
    ("cmd", [("vim profile.md", WH)]),
    ("edit", None),
    ("cmd", [("ls tools/", WH)]),
    ("out", [("ropscope   netscope   hexsig   pcap-lens", CY)]),
    ("out", [("elfpeek   portscan-rs   binviz   ioc-hunter   xorcrack", CY)]),
    ("gap", None),
    ("cmd", [("elfpeek ./challenge", WH)]),
    ("out", [("  arch     ", DIM), ("x86-64", GR)]),
    ("out", [("  relro    ", DIM), ("partial", YE)]),
    ("out", [("  canary   ", DIM), ("absent", RD)]),
    ("out", [("  nx       ", DIM), ("enabled", GRN)]),
    ("out", [("  pie      ", DIM), ("no", RD)]),
    ("out", [("  surface  ", DIM), ("ret overwrite · rop without leak", WH)]),
    ("gap", None),
    ("cmd", [("git log --oneline -1", WH)]),
    ("out", [("8f1c2ae", YE), (" hexsig: multithreaded scanner", GR)]),
    ("end", None),
]

RSTEP, HOLD_EDIT = 0.12, 2.3
EDIT_TOTAL = len(FILE) * RSTEP + HOLD_EDIT + 1.1


def build():
    wx, wy, ww = 70, 46, W - 140
    bodyx, bodyy = wx + 26, wy + 74
    tc, hold = 0.05, 0.5
    plan = []
    t, y = 0.6, bodyy
    for kind, segs in EVENTS:
        if kind == "gap":
            y += LH * 0.5
            continue
        if kind == "edit":
            plan.append(("edit", bodyx, t))
            t += EDIT_TOTAL
            continue
        if kind == "end":
            plan.append(("cur", bodyx, y, t))
            y += LH
            continue
        if kind == "cmd":
            text = "".join(s for s, _ in segs)
            span = min((len(text) + 2) * tc, 1.4)
            plan.append(("cmd", bodyx, y, segs, t, span))
            t += span + hold
        else:
            plan.append(("out", bodyx, y, segs, t))
            t += 0.16
        y += LH
    wh = y - wy + 20
    dur = t + 2.8

    A = Anim()
    px, pw = wx + 1, ww - 2
    py0, py1 = wy + 41, wy + wh - 1
    rows = []
    for item in plan:
        if item[0] == "cmd":
            _, x, ly, segs, a, span = item
            text = "".join(s for s, _ in segs)
            body = line(x + 2 * CW, ly, segs, WH)
            g = A.appear(a, dur)
            mask = A.type_mask(x + 2 * CW, ly, len(text), a, span, dur)
            cur = A.blink(x + 2 * CW + len(text) * CW, ly, a + span, a + span + hold, dur)
            rows.append(f'<g class="{g}">{txt(x, ly, "$", GRN, True)}{body}{mask}{cur}</g>')
        elif item[0] == "out":
            _, x, ly, segs, a = item
            rows.append(f'<g class="{A.appear(a, dur)}">{line(x, ly, segs, GR)}</g>')
        elif item[0] == "edit":
            _, x, a = item
            rows.append(render_editor(A, px, py0, pw, py1, a, dur))
        else:
            _, x, ly, a = item
            rows.append(f'<g class="{A.appear(a, dur)}">{txt(x, ly, "$", GRN, True)}{A.blink(x + 2 * CW, ly, a, dur, dur)}</g>')

    dots = "".join(f'<circle cx="{wx + 24 + i * 20}" cy="{wy + 20}" r="6" fill="{c}"/>' for i, c in enumerate([RD, YE, GRN]))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{MONO}" font-size="{FZ}">
<style>{"".join(A.css)}</style>
<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="12" fill="{BG}" stroke="{BORD}"/>
<path d="M{wx + 12} {wy}h{ww - 24}a12 12 0 0 1 12 12v28H{wx}v-28a12 12 0 0 1 12 -12z" fill="{BAR}"/>
<line x1="{wx}" x2="{wx + ww}" y1="{wy + 40}" y2="{wy + 40}" stroke="{BORD}"/>
{dots}
<text x="{wx + ww / 2:.0f}" y="{wy + 25}" fill="{DIM}" text-anchor="middle" font-size="13">42destin@lab: ~</text>
{"".join(rows)}
</svg>"""


def render_editor(A, px, py0, pw, py1, t0, dur):
    reveal = len(FILE) * RSTEP
    t_q = t0 + reveal + HOLD_EDIT
    t_hide = t_q + 0.5
    gx = px + 20
    cx = gx + 42
    parts = [f'<rect class="{A.window(t0, t_hide, dur)}" x="{px}" y="{py0}" width="{pw}" height="{py1 - py0:.1f}" fill="{BG}"/>']
    for i, segs in enumerate(FILE):
        yy = py0 + 30 + i * 22
        a = t0 + i * RSTEP
        w = A.window(a, t_hide, dur)
        parts.append(f'<g class="{w}">{txt(gx, yy, f"{i + 1:>2}", DIM)}{line(cx, yy, segs, GR)}</g>')
    cur = A.blink(cx, py0 + 30, t0 + reveal, t_q, dur, w=9, h=18)
    parts.append(f'<g class="{A.window(t0 + reveal, t_q, dur)}">{cur}</g>')
    ty = py0 + 30 + len(FILE) * 22
    tildes = []
    while ty < py1 - 44:
        tildes.append(txt(gx, ty, "~", "#30343c"))
        ty += 22
    parts.append(f'<g class="{A.window(t0 + reveal, t_hide, dur)}">{"".join(tildes)}</g>')
    sby = py1 - 40
    bar = (f'<rect x="{px}" y="{sby}" width="{pw}" height="22" fill="#15181e"/>'
           f'{txt(px + 14, sby + 16, "profile.md", GR)}'
           f'<text x="{px + pw - 14:.1f}" y="{sby + 16}" fill="{DIM}" text-anchor="end">markdown&#160;&#160;&#160;&#160;10,1&#160;&#160;&#160;&#160;All</text>')
    parts.append(f'<g class="{A.window(t0, t_hide, dur)}">{bar}</g>')
    parts.append(f'<g class="{A.window(t_q, t_hide, dur)}">{txt(px + 14, py1 - 10, ":q", WH)}</g>')
    return "".join(parts)
