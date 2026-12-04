import html
import math
import random

W, H, T = 1000, 660, 34.0
FS, CW, RH = 7.2, 4.32, 7.6
BGC, BAR = "#050505", "#0b0b0b"
WH, GR, DG = "#f2f2f2", "#9a9a9a", "#3a3a3a"
YE, RD = "#ffd23f", "#ff3b3b"
MONO = "'JetBrains Mono','Fira Code','DejaVu Sans Mono',Menlo,'Lucida Console','Courier New',monospace"
PAL = {"a": "#ececec", "b": "#a4a4a4", "c": "#5f5f5f", "d": "#2c2c2c", "w": "#ededed", "y": YE, "z": "#a07c12"}
S1, S2, S3 = (0.0, 7.2), (7.2, 22.2), (22.2, T)
GLITCH = (7.04, 22.04, T - 0.24)
CX = W / 2
NB = " "
esc = html.escape


class Anim:
    def __init__(self):
        self.css, self.defs, self.n = [], [], 0

    def uid(self):
        self.n += 1
        return f"q{self.n:x}"

    def add(self, frames, timing="linear", origin=None, base="", dur=T):
        name = self.uid()
        keys = {}
        for t, p in sorted(frames, key=lambda f: f[0]):
            keys[f"{max(0.0, min(100.0, t / dur * 100)):.3f}%"] = p
        body = "".join(f"{k}{{{v}}}" for k, v in keys.items())
        o = f"transform-origin:{origin[0]:.1f}px {origin[1]:.1f}px;" if origin else ""
        self.css.append(f".{name}{{{base}{o}animation:{name} {dur}s {timing} infinite both}}@keyframes {name}{{{body}}}")
        return name

    def vis(self, spans, drop=False):
        off, on = ("display:none;visibility:hidden", "display:inline;visibility:visible") if drop else ("visibility:hidden", "visibility:visible")
        fr = [(0, off), (T, off)]
        for a, b in spans:
            if b > a:
                fr += [(a, on), (b, off)]
        return self.add(fr, "step-end", base="visibility:hidden;")

    def typer(self, x0, y, n, cw, a, dur, fill=BGC, h=14):
        x1 = x0 + n * cw + 2
        name = self.add([(0, "transform:scaleX(1)"),
                         (a, f"transform:scaleX(1);animation-timing-function:steps({max(n, 1)},end)"),
                         (a + dur, "transform:scaleX(0)"), (T, "transform:scaleX(0)")], origin=(x1, y))
        return f'<rect class="{name}" x="{x0 - 2:.1f}" y="{y - h + 4:.1f}" width="{x1 - x0 + 2:.1f}" height="{h}" fill="{fill}"/>'

    def strip(self, x, y, count, period=None, span=None, size=10, color=WH):
        lh = size * 1.3
        cid = self.uid()
        self.defs.append(f'<clipPath id="{cid}"><rect x="{x - 1:.1f}" y="{y - size:.1f}" width="{size * 0.62 + 2:.1f}" height="{lh:.1f}"/></clipPath>')
        tsp = "".join(f'<tspan x="{x:.1f}" y="{y + i * lh:.1f}">{i % 10}</tspan>' for i in range(count + 1))
        if span is None:
            name = self.uid()
            self.css.append(f".{name}{{animation:{name} {period}s steps({count},end) infinite}}"
                            f"@keyframes {name}{{to{{transform:translateY(-{count * lh:.1f}px)}}}}")
        else:
            a, b = span
            name = self.add([(0, "transform:translateY(0)"),
                             (a, f"transform:translateY(0);animation-timing-function:steps({count},end)"),
                             (b, f"transform:translateY(-{count * lh:.1f}px)"), (T, f"transform:translateY(-{count * lh:.1f}px)")])
        return f'<g clip-path="url(#{cid})"><g class="{name}"><text font-size="{size}" fill="{color}">{tsp}</text></g></g>'


def txt(x, y, s, size=None, fill=None, cls=None, extra="", cw=None):
    lead = len(s) - len(s.lstrip(" "))
    body = s.strip(" ")
    if not body:
        return ""
    cw = cw or (size or FS) * 0.6
    ls = cw - (size or FS) * 0.6
    attrs = (f' font-size="{size}"' if size else "") + (f' fill="{fill}"' if fill else "") + (f' class="{cls}"' if cls else "")
    attrs += f' letter-spacing="{ls:.2f}"' if abs(ls) > 0.01 else ""
    return f'<text x="{x + lead * cw:.1f}" y="{y:.1f}"{attrs}{extra}>{esc(body).replace(" ", NB)}</text>'


def art(x0, y0, chars, cls, cw=CW, rh=RH, dy=2.6):
    out = []
    for r, (row, crow) in enumerate(zip(chars, cls)):
        nz = [i for i, ch in enumerate(row) if ch != " "]
        if not nz:
            continue
        a, b = nz[0], nz[-1] + 1
        runs, cur, cc = [], [], None
        for i in range(a, b):
            ch = row[i]
            if ch == " ":
                cur.append(NB)
                continue
            c = crow[i]
            if cc is None:
                cc = c
            elif c != cc:
                runs.append((cc, "".join(cur)))
                cur, cc = [], c
            cur.append(esc(ch))
        runs.append((cc, "".join(cur)))
        inner = "".join(f'<tspan class="{c}">{t}</tspan>' if c else t for c, t in runs)
        out.append(f'<text x="{x0 + a * cw:.1f}" y="{y0 + (r + 0.5) * rh + dy:.1f}">{inner}</text>')
    return "".join(out)


def corners(x0, y0, x1, y1, k=9):
    return (f"M{x0:.1f} {y0 + k:.1f}V{y0:.1f}H{x0 + k:.1f}M{x1 - k:.1f} {y0:.1f}H{x1:.1f}V{y0 + k:.1f}"
            f"M{x0:.1f} {y1 - k:.1f}V{y1:.1f}H{x0 + k:.1f}M{x1 - k:.1f} {y1:.1f}H{x1:.1f}V{y1 - k:.1f}")


def tag(x0, y0, text, bg, fg="#000", size=8.5):
    cw = size * 0.64
    h = round(size * 1.45)
    return (f'<rect x="{x0:.1f}" y="{y0 - h - 1:.1f}" width="{len(text) * cw + 10:.1f}" height="{h}" fill="{bg}"/>'
            + txt(x0 + 5, y0 - 1 - h * 0.27, text, size, fg, extra=' font-weight="700"', cw=cw))


def spans_of(seq, t0, dt):
    out = {}
    for i, k in enumerate(seq):
        a, b = t0 + i * dt, t0 + (i + 1) * dt
        s = out.setdefault(k, [])
        if s and abs(s[-1][1] - a) < 1e-9:
            s[-1] = (s[-1][0], b)
        else:
            s.append((a, b))
    return out


def place(body, sx, sy, dx, dy, s):
    return f'<g transform="translate({dx - sx * s:.1f} {dy - sy * s:.1f}) scale({s})">{body}</g>'


FONT = {
    "4": ["#...#", "#...#", "#...#", "#####", "....#", "....#", "....#"],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "N": ["#...#", "##..#", "#.#.#", "#.#.#", "#..##", "#...#", "#...#"],
}


def scene_file(A, top, bottom):
    t0, t1 = S1
    rnd = random.Random(11)
    word, pw, ph = "42DESTIN", 4, 3
    cols, rows = len(word) * 6 * pw + pw, 7 * ph + ph
    px = {}
    for i, ch in enumerate(word):
        for r, line in enumerate(FONT[ch]):
            for c, v in enumerate(line):
                if v == "#":
                    px[(r, i * 6 + c)] = i < 2
    noise = {p: rnd.random() for p in px}
    pool = "#$%&@*+=?/\\|<>~^01"

    def frame(level, final):
        ch = [[" "] * cols for _ in range(rows)]
        cl = [[""] * cols for _ in range(rows)]
        for (r, c), hot in px.items():
            for dr in range(ph):
                for dc in range(pw):
                    y, x = r * ph + dr + 1, c * pw + dc + 1
                    if ch[y][x] == " ":
                        ch[y][x], cl[y][x] = ":", "d"
        for (r, c), hot in px.items():
            n = noise[(r, c)]
            for dr in range(ph):
                for dc in range(pw):
                    y, x = r * ph + dr, c * pw + dc
                    if final or n < level:
                        g = "@" if dr == 0 else "#" if dr == 1 else "%"
                        ch[y][x], cl[y][x] = g, ("y" if dr < 2 else "z") if hot else ("a" if dr < 2 else "b")
                    elif n < level + 0.3:
                        ch[y][x], cl[y][x] = rnd.choice(pool), "c"
                    else:
                        ch[y][x], cl[y][x] = " ", ""
        return ch, cl

    bx0, by0 = CX - cols * CW / 2, 62
    ban = []
    steps = 10
    for k in range(steps + 1):
        a = t0 + 0.25 + k * 0.08
        b = t0 + 0.25 + (k + 1) * 0.08 if k < steps else t1
        ch, cl = frame(k / steps, k == steps)
        ban.append(f'<g class="{A.vis([(a, b)], True)}" fill="#8f8f8f">{art(bx0, by0, ch, cl)}</g>')
    scan = A.add([(0, "transform:translateY(0px)"), (t0 + 0.25, "transform:translateY(0px)"), (t0 + 1.15, f"transform:translateY({rows * RH:.0f}px)"),
                  (T, f"transform:translateY({rows * RH:.0f}px)")])
    ban.append(f'<g class="{A.vis([(t0 + 0.25, t0 + 1.15)])}"><rect class="{scan}" x="{bx0 - 30:.1f}" y="{by0}" width="{cols * CW + 60:.1f}" height="2" fill="{YE}"/></g>')
    ban.append(f'<path d="{corners(bx0 - 24, by0 - 12, bx0 + cols * CW + 24, by0 + rows * RH + 10, 12)}" stroke="{GR}" stroke-opacity=".6" fill="none"/>')
    sub = "SECURITY RESEARCHER  //  PWN · REVERSING · MALWARE RESEARCH"
    sy = by0 + rows * RH + 40
    ban.append(f'<g class="{A.vis([(t0 + 1.25, t1)])}">{txt(CX - len(sub) * 4.4, sy, sub, 12, WH, extra=" font-weight=\"700\"", cw=8.8)}'
               f'{A.typer(CX - len(sub) * 4.4, sy, len(sub), 8.8, t0 + 1.25, 0.5, h=18)}</g>')
    dv = A.add([(0, "transform:scaleX(0)"), (t0 + 1.6, "transform:scaleX(0)"), (t0 + 2.0, "transform:scaleX(1)"), (T, "transform:scaleX(1)")],
               "cubic-bezier(.2,.7,.3,1)", origin=(CX, 0))
    ban.append(f'<rect class="{dv}" x="40" y="{sy + 18}" width="{W - 80}" height="1" fill="{GR}" fill-opacity=".45"/>')

    py = sy + 56
    ar = [tag(40, py, "ARSENAL // SECURITY TOOLING", WH), f'<path d="M40 {py + 6}H540" stroke="#2a2a2a"/>']
    tools = [("hexsig", "RUST", "yara-style signature engine"), ("pcap-lens", "RUST", "network forensics, hand-written parsers"),
             ("elfpeek", "RUST", "elf mitigations & attack surface"), ("portscan-rs", "RUST", "10k ports in under a second"),
             ("binviz", "PY", "entropy profiles & hilbert maps"), ("ioc-hunter", "PY", "static malware triage, zero deps"),
             ("xorcrack", "PY", "xor breaker for ctf crypto")]
    for k, (n, lang, d) in enumerate(tools):
        y = py + 32 + k * 29
        a = t0 + 2.0 + k * 0.32
        lc = YE if lang == "RUST" else WH
        ar.append(f'<g class="{A.vis([(a, t1)])}">{txt(40, y, n, 12, WH, extra=" font-weight=\"700\"", cw=7.4)}'
                  f'<rect x="150" y="{y - 11}" width="{len(lang) * 6.2 + 10:.1f}" height="14" fill="none" stroke="{lc}" stroke-opacity=".8"/>'
                  f'{txt(155, y, lang, 9.5, lc, extra=" font-weight=\"700\"", cw=6.2)}{txt(200, y, d, 10.5, GR, cw=6.4)}'
                  f'{A.typer(40, y, 76, 6.6, a, 0.3, h=17)}</g>')
    rx = 590
    lg = [tag(rx, py, "LANGUAGES // PUBLIC REPOS", WH), f'<path d="M{rx} {py + 6}H{W - 40}" stroke="#2a2a2a"/>']
    langs = [("RUST", 5, YE), ("PYTHON", 3, WH)]
    for k, (n, v, col) in enumerate(langs):
        y = py + 34 + k * 30
        a = t0 + 2.4 + k * 0.3
        bar = A.add([(0, "transform:scaleX(0)"), (a, "transform:scaleX(0)"), (a + 0.6, f"transform:scaleX({v / 8:.3f})"), (T, f"transform:scaleX({v / 8:.3f})")],
                    "cubic-bezier(.2,.7,.3,1)", origin=(rx + 78, 0))
        lg.append(f'<g class="{A.vis([(a, t1)])}">{txt(rx, y, n, 11, WH, extra=" font-weight=\"700\"", cw=6.8)}'
                  f'<rect x="{rx + 78}" y="{y - 10}" width="220" height="11" fill="#151515"/>'
                  f'<rect class="{bar}" x="{rx + 78}" y="{y - 10}" width="220" height="11" fill="{col}"/>'
                  f'{txt(rx + 308, y, f"{v} repos", 10, GR, cw=6.2)}</g>')
    lg.append(f'<g class="{A.vis([(t0 + 3.1, t1)])}">{txt(rx, py + 104, "ALSO  C · x86-64 ASM · SHELL", 10, GR, cw=6.4)}</g>')
    pf = [tag(rx, py + 140, "PROFILE", WH), f'<path d="M{rx} {py + 146}H{W - 40}" stroke="#2a2a2a"/>']
    facts = [("ROOT-ME", "active · pwn & reversing", WH), ("CTF", "player · binary exploitation", WH), ("RESEARCH", "malware dev · legal & lab-only", YE)]
    for k, (kk, v, col) in enumerate(facts):
        y = py + 172 + k * 26
        a = t0 + 3.4 + k * 0.3
        pf.append(f'<g class="{A.vis([(a, t1)])}">{txt(rx, y, kk, 10, GR, cw=6.4)}{txt(rx + 86, y, v, 11, col, cw=6.8)}'
                  f'{A.typer(rx, y, 50, 6.8, a, 0.3, h=17)}</g>')
    stamp = A.add([(0, "transform:scale(1)"), (t0 + 4.6, "transform:scale(1.5)"), (t0 + 4.8, "transform:scale(1)"), (T, "transform:scale(1)")],
                  "cubic-bezier(.2,.7,.3,1)", origin=(W - 120, py + 260))
    pf.append(f'<g class="{A.vis([(t0 + 4.6, t1)])}"><g class="{stamp}">{tag(W - 210, py + 268, "IDENTITY CONFIRMED", YE, size=11)}</g></g>')

    top.append(f'<g class="{A.vis([(t0, t1)])}">{txt(104, 22, "SUBJECT FILE // IDENTIFICATION", 10, GR, cw=7.2)}</g>')
    top.append(f'<g class="{A.vis([(t0 + 0.2, t0 + 4.6)])}"><g class="blink">{txt(CX - 64, 22, "DECODING SUBJECT", 10, WH, cw=7.6)}</g></g>')
    top.append(f'<g class="{A.vis([(t0 + 4.6, t1)])}">{txt(CX - 72, 22, "IDENTITY CONFIRMED", 10, YE, extra=" font-weight=\"700\"", cw=7.6)}</g>')
    top.append(f'<g class="{A.vis([(t0, t1)])}">{txt(W - 90, 22, "CAM 01", 10, GR, cw=7.2)}</g>')
    logs = [(t0 + 0.3, "> pulling subject file :: 42destin"), (t0 + 2.0, "> indexing public repositories :: 7 tools"),
            (t0 + 4.6, "> identity confirmed :: 42destin")]
    for k, (a, s) in enumerate(logs):
        b = logs[k + 1][0] if k + 1 < len(logs) else t1
        lw = len(s) * 6.0
        bottom.append(f'<g class="{A.vis([(a, b)])}">{txt(CX - lw / 2, H - 13, s, 10, YE if k == 2 else GR, cw=6.0)}'
                      f'{A.typer(CX - lw / 2, H - 13, len(s), 6.0, a, 0.4, BAR, 16)}</g>')
    return "".join(ban) + "".join(ar) + "".join(lg) + "".join(pf)


def scene_eye(A, top, bottom):
    t0, t1 = S2
    cx, cy = 600.0, 282.0
    hw, ut, lb, Ri = 292.0, 120.0, 98.0, 104.0
    rnd = random.Random(42)
    gx0, gy0 = cx - (hw + 44), cy - ut - 100
    cols, rows = int(2 * (hw + 44) / CW), int((ut + 100 + lb + 62) / RH)
    N1 = [[rnd.random() for _ in range(cols)] for _ in range(rows)]
    N2 = [[rnd.random() for _ in range(cols)] for _ in range(rows)]
    ramp = " .'`^,:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"

    def shade(b):
        b = 0.0 if b < 0 else 1.0 if b > 1 else b
        return ramp[int(b * (len(ramp) - 1))]

    def top_(x):
        u = x / hw
        return 10 * u - ut * (1 - u * u) ** 0.85 if abs(u) < 1 else 10 * u

    def bot_(x):
        u = x / hw
        return 10 * u + lb * (1 - u * u) ** 1.15 if abs(u) < 1 else 10 * u

    def closed(x):
        return 10 * (x / hw) + 0.82 * (bot_(x) - 10 * (x / hw))

    def cell(x, y):
        return int((y + cy - gy0) // RH), int((x + cx - gx0) // CW)

    def lash_char(deg):
        d = deg % 180
        if d < 22 or d >= 158:
            return "-"
        if 68 <= d < 112:
            return "|"
        return "\\" if d < 90 else "/"

    def render(e):
        def tp(x):
            return closed(x) + (top_(x) - closed(x)) * e

        def bt(x):
            return bot_(x) - (1 - e) * (bot_(x) - closed(x))

        ch = [[" "] * cols for _ in range(rows)]
        cl = [[""] * cols for _ in range(rows)]

        def put(x, y, c):
            r, k = cell(x, y)
            if 0 <= r < rows and 0 <= k < cols and ch[r][k] == " ":
                ch[r][k], cl[r][k] = c, "w"

        for k in range(cols):
            px = gx0 + (k + 0.5) * CW - cx
            if abs(px / hw) >= 0.995:
                continue
            for fn, flat in ((tp, "_"), (bt, "-")):
                y0, y1 = fn(px), fn(px + CW)
                s = (y1 - y0) / CW
                c = flat if abs(s) < 0.3 else "/" if s < 0 else "\\"
                r0, r1 = sorted((cell(px, y0)[0], cell(px, y1)[0]))
                for r in range(r0, r1 + 1):
                    if 0 <= r < rows and ch[r][k] == " ":
                        ch[r][k], cl[r][k] = c, "w"
        lr = random.Random(7)
        x = -hw * 0.9
        while x < hw * 0.94:
            u = x / hw
            length = (14 + 17 * (1 - u * u)) * lr.uniform(0.8, 1.15) * (0.55 + 0.45 * e)
            a_open, a_closed = -90 + 62 * u + lr.uniform(-6, 6), 90 - 38 * u
            ang = math.radians(a_closed + (a_open - a_closed) * e)
            bend = math.radians(16 if u >= 0 else -16) * (2 * e - 1)
            lx, ly = x, tp(x) + (-2 if e > 0.5 else 2)
            n = max(int(length), 1)
            for j in range(n):
                a = ang + bend * j / n
                lx += math.cos(a)
                ly += math.sin(a)
                put(lx, ly, lash_char(math.degrees(a)))
            x += lr.uniform(6.5, 9.5)
        x = -hw * 0.75
        while x < hw * 0.85:
            u = x / hw
            length = (6 + 6 * (1 - u * u)) * lr.uniform(0.7, 1.2)
            ang = math.radians(90 - 50 * u)
            lx, ly = x, bt(x) + 3
            for _ in range(int(length)):
                lx += math.cos(ang)
                ly += math.sin(ang)
                put(lx, ly, lash_char(math.degrees(ang)))
            x += lr.uniform(11, 17)
        for r in range(rows):
            py = gy0 + (r + 0.5) * RH - cy
            for k in range(cols):
                if ch[r][k] != " ":
                    continue
                px = gx0 + (k + 0.5) * CW - cx
                u = px / hw
                inside = abs(u) < 1
                if inside and tp(px) < py < bt(px):
                    continue
                if inside and top_(px) <= py <= tp(px):
                    b = 0.2 + 0.14 * (1 - u * u) + (N1[r][k] - 0.5) * 0.12 - 0.08 * max(0.0, (py - tp(px) + 14) / 14)
                    ch[r][k] = shade(b)
                    continue
                if inside and bt(px) <= py <= bot_(px):
                    ch[r][k] = shade(0.17 + (N1[r][k] - 0.5) * 0.1)
                    continue
                if inside:
                    d = top_(px) - py if py < top_(px) else py - bot_(px)
                else:
                    d = math.hypot(abs(px) - hw, py - (10 if u > 0 else -10))
                ee = (px / (hw + 44)) ** 2 + (py / ((ut + 100) if py < 0 else (lb + 62))) ** 2
                fade = max(0.0, 1 - ee ** 3)
                b = (0.3 * math.exp(-max(d, 0) / 52) + (N1[r][k] - 0.5) * 0.08) * fade
                if abs(u) < 0.93 and abs(py - (top_(px) * 1.42 - 16)) < 3.2:
                    b = max(b, 0.5 * (1 - abs(u) ** 3) * fade)
                if abs(u) < 0.8 and abs(py - (bot_(px) * 1.28 + 12)) < 2.6:
                    b = max(b, 0.26 * (1 - u * u) * fade)
                if b > 0.035 and N2[r][k] < min(1.0, 0.2 + b * 3.2):
                    ch[r][k] = shade(b)
        return ch, cl, tp, bt

    rb0, rb1 = cell(0, -ut - 46)[0], cell(0, lb + 26)[0]
    cb0, cb1 = cell(-hw - 8, 0)[1], cell(hw + 8, 0)[1]
    bx0, by0 = gx0 + cb0 * CW, gy0 + rb0 * RH
    bx1, by1 = gx0 + (cb1 + 1) * CW, gy0 + (rb1 + 1) * RH

    full, fcl, _, _ = render(1.0)
    outer = [[full[r][k] if not (rb0 <= r <= rb1 and cb0 <= k <= cb1) else " " for k in range(cols)] for r in range(rows)]
    outer_cl = [[""] * cols for _ in range(rows)]
    scl = [[" "] * cols for _ in range(rows)]
    for r in range(rows):
        py = gy0 + (r + 0.5) * RH - cy
        for k in range(cols):
            px = gx0 + (k + 0.5) * CW - cx
            u = px / hw
            if abs(u) < 1 and top_(px) < py < bot_(px) and full[r][k] == " ":
                tp, bt = top_(px), bot_(px)
                st = 0.42 + 0.58 * (1 - math.exp(-(py - tp) / 24))
                sb = 0.72 + 0.28 * (1 - math.exp(-(bt - py) / 9))
                corner = 1 - 0.6 * abs(u) ** 2.4
                b = 0.86 * st * sb * corner + (N1[r][k] - 0.5) * 0.07
                if abs(u) > 0.42 and N2[r][k] < 0.015:
                    b *= 0.55
                scl[r][k] = shade(b)

    def lens_pts(tp, bt):
        pts = [(xx, tp(xx)) for xx in [(-1 + 2 * k / 80) * hw for k in range(81)]]
        pts += [(xx, bt(xx)) for xx in [(1 - 2 * k / 80) * hw for k in range(81)]]
        return "M" + "L".join(f"{cx + px:.1f} {cy + py:.1f}" for px, py in pts) + "Z"

    lens = lens_pts(top_, bot_)
    OPEN = [0.0, 0.14, 0.32, 0.55, 0.8, 1.0]
    L = t1 - t0
    keys = [(0.0, 0), (0.1, 0), (0.42, 5), (6.3, 5), (6.4, 0), (6.47, 0), (6.62, 5), (L - 0.6, 5), (L - 0.3, 0), (L, 0)]

    def oidx(tau):
        for (ta, ia), (tb, ib) in zip(keys, keys[1:]):
            if ta <= tau <= tb:
                return int(round(ia + (ib - ia) * (tau - ta) / (tb - ta) if tb > ta else ib))
        return 0

    seq = [oidx(i / 60) for i in range(int(L * 60))]
    spans = spans_of(seq, t0, 1 / 60)
    lid_svg = []
    for i, e in enumerate(OPEN):
        ch, cl, tp, bt = render(e)
        sub = [row[cb0:cb1 + 1] for row in ch[rb0:rb1 + 1]]
        subc = [row[cb0:cb1 + 1] for row in cl[rb0:rb1 + 1]]
        cover = f"M{bx0:.1f} {by0:.1f}H{bx1:.1f}V{by1:.1f}H{bx0:.1f}Z" + (lens_pts(tp, bt) if e > 0 else "")
        lid_svg.append(f'<g class="{A.vis(spans.get(i, []), True)}"><path d="{cover}" fill="{BGC}" fill-rule="evenodd"/>'
                       f'<g fill="#6b6b6b">{art(bx0, by0, sub, subc)}</g></g>')

    ic, ir = int(Ri / CW) + 1, int(Ri / RH) + 1
    bands = [(0.55, YE), (0.8, "#ece3c6"), (1.01, "#a3a3a3")]
    igrid = [[[" "] * (2 * ic + 1) for _ in range(2 * ir + 1)] for _ in bands]
    for r in range(2 * ir + 1):
        dy = (r - ir) * RH
        for c in range(2 * ic + 1):
            dx = (c - ic) * CW
            d = math.hypot(dx, dy) / Ri
            if d > 1 or d < 0.33:
                continue
            a = math.atan2(dy, dx)
            fib = 0.5 + 0.5 * math.sin(a * 41 + 2.4 * math.sin(a * 7) + d * 5)
            fib2 = 0.5 + 0.5 * math.sin(a * 13 - d * 8)
            b = 0.22 + 0.42 * fib * (1.1 - 0.55 * d) + 0.14 * fib2
            if 0.40 < d < 0.54:
                b += 0.3 * (1 - abs(d - 0.47) / 0.07)
            if d > 0.86:
                b = 0.1 + 0.25 * (1 - d) / 0.14
            b += (rnd.random() - 0.5) * 0.08
            band = next(i for i, (lim, _) in enumerate(bands) if d < lim)
            igrid[band][r][c] = shade(b)
    iris_svg = "".join(f'<g fill="{col}">{art(cx - (ic + 0.5) * CW, cy - (ir + 0.5) * RH, grid, [[""] * len(grid[0])] * len(grid))}</g>'
                       for (_, col), grid in zip(bands, igrid))

    skills = [("BINARY EXPLOITATION", "rop · heap · fmt-string", 92), ("REVERSE ENGINEERING", "ghidra · ida · radare2", 88),
              ("MALWARE ANALYSIS", "yara · volatility · sandbox", 86), ("NETWORK FORENSICS", "pcap · wireshark · zeek", 84),
              ("SHELLCODE x86-64", "pic · syscalls · encoders", 81), ("PRIVILEGE ESCALATION", "suid · caps · misconfig", 83),
              ("KERNEL EXPLOITATION", "uaf · race · rop", 67), ("RUST TOOLING", "zero-deps · fast · safe", 78)]
    LCW, DCW = 7.9, 6.0
    se, ECY = 1.2, 335.0
    first, step, dec = t0 + 0.75, 1.6, 0.6
    tF = first + (len(skills) - 1) * step + dec + 0.5
    nodes, conns = [], []
    gaze = [(0, "transform:translate(0px,0px)"), (first, "transform:translate(0px,0px)")]
    pupil = [(0, "transform:scale(1)")]
    prev = "0px,0px"
    glyphs = "#$%&@*+=?/\\|<>~^"
    for k, (name, tools, pct) in enumerate(skills):
        up = k < 4
        y = 74 if up else 590
        d1, d2 = f"{tools}  ::  ", f"{pct}%"
        w = max(len(name) * LCW, (len(d1) + len(d2)) * DCW)
        x = 32 + (k % 4) * 234 + (234 - w) / 2
        x0, y0, x1, y1 = x - 10, y - 17, x + w + 10, y + 22
        bxc, byc = (x0 + x1) / 2, (y0 + y1) / 2
        s = first + k * step
        t1k = s + dec
        noise = "".join(rnd.choice(glyphs) for _ in name)
        nodes.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" fill="{BGC}" fill-opacity=".88"/>')
        nodes.append(f'<g class="{A.vis([(t0 + 0.45, s)])}">{txt(x, y, noise, 13, DG, extra=" font-weight=\"700\"", cw=LCW)}'
                     f'{txt(x, y + 16, "-" * len(d1 + d2), 10, DG, cw=DCW)}</g>')
        for j in range(3):
            scr = "".join(ch if rnd.random() < 0.25 * j else rnd.choice(glyphs) for ch in name)
            nodes.append(f'<g class="{A.vis([(s + j * 0.2, s + (j + 1) * 0.2 if j < 2 else t1k)])}">'
                         f'{txt(x, y, scr, 13, WH, extra=" font-weight=\"700\"", cw=LCW)}</g>')
        nodes.append(f'<g class="{A.vis([(t1k, t1)])}">{txt(x, y, name, 13, WH, extra=" font-weight=\"700\"", cw=LCW)}'
                     f'{txt(x, y + 16, d1, 10, GR, cw=DCW)}{txt(x + len(d1) * DCW, y + 16, d2, 10, YE, extra=" font-weight=\"700\"", cw=DCW)}'
                     f'{A.typer(x, y + 16, len(d1 + d2), DCW, t1k, 0.4)}</g>')
        snap = A.add([(0, "transform:scale(1)"), (s, "transform:scale(1.35)"), (s + 0.16, "transform:scale(1)"), (T, "transform:scale(1)")],
                     "ease-out", (bxc, byc))
        nodes.append(f'<g class="{A.vis([(s, t1k)])}"><g class="{snap}"><path d="{corners(x0, y0, x1, y1)}" stroke="{WH}" stroke-width="1.6" fill="none"/>'
                     f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" fill="none" stroke="{WH}" stroke-opacity=".25" stroke-dasharray="2 4"/>'
                     f'{tag(x0, y0, "ANALYZING", WH)}</g></g>')
        fl = A.add([(0, "opacity:1"), (t1k, "opacity:.15"), (t1k + 0.06, "opacity:1"), (t1k + 0.12, "opacity:.3"), (t1k + 0.18, "opacity:1"), (T, "opacity:1")], "step-end")
        nodes.append(f'<g class="{A.vis([(t1k, t1)])}"><g class="{fl}"><path d="{corners(x0, y0, x1, y1)}" stroke="{YE}" stroke-width="1.8" fill="none"/>'
                     f'{tag(x0, y0, f"MATCH {pct}%", YE)}</g></g>')
        ang = math.atan2((byc - ECY) / (118 * se), (bxc - CX) / (hw * se))
        ex, ey = CX + se * hw * 0.9 * math.cos(ang), ECY + se * 112 * math.sin(ang)
        nx, ny = (bxc, y1 + 5) if up else (bxc, y0 - 16)
        ln = math.hypot(ex - nx, ey - ny)
        cn = A.add([(0, f"stroke-dashoffset:{ln:.1f}"), (t1k, f"stroke-dashoffset:{ln:.1f}"), (t1k + 0.3, "stroke-dashoffset:0"), (T, "stroke-dashoffset:0")])
        conns.append(f'<g class="{A.vis([(t1k, t1)])}"><line class="{cn}" x1="{nx:.1f}" y1="{ny:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{YE}" '
                     f'stroke-opacity=".55" stroke-dasharray="{ln:.1f} {ln:.1f}"/></g>'
                     f'<g class="{A.vis([(t1k + 0.3, t1)])}"><rect x="{ex - 2.5:.1f}" y="{ey - 2.5:.1f}" width="5" height="5" fill="{YE}"/>'
                     f'<rect x="{nx - 2:.1f}" y="{ny - 2:.1f}" width="4" height="4" fill="{YE}"/></g>')
        gx = max(-150.0, min(150.0, (bxc - CX) / se * 0.45))
        gy = max(-30.0, min(30.0, (byc - ECY) / se * 0.22))
        gaze += [(s, f"transform:translate({prev})"), (s + 0.32, f"transform:translate({gx:.0f}px,{gy:.0f}px)")]
        prev = f"{gx:.0f}px,{gy:.0f}px"
        pupil += [(t1k, "transform:scale(1)"), (t1k + 0.08, "transform:scale(.8)"), (t1k + 0.5, "transform:scale(1)")]
    gaze += [(tF - 0.3, f"transform:translate({prev})"), (tF + 0.15, "transform:translate(0px,0px)"), (T, "transform:translate(0px,0px)")]
    pupil += [(tF, "transform:scale(1)"), (tF + 0.5, "transform:scale(1.45)"), (t1, "transform:scale(1.45)"), (T, "transform:scale(1)")]
    gz = A.add(gaze, "cubic-bezier(.5,0,.2,1)")
    pp = A.add(pupil, "ease-in-out", origin=(cx, cy))
    spin = A.add([(0, "transform:rotate(0deg)"), (t0, "transform:rotate(0deg)"), (t1, f"transform:rotate({30 * (t1 - t0):.0f}deg)"),
                  (T, f"transform:rotate({30 * (t1 - t0):.0f}deg)")], origin=(cx, cy))
    done = (f'<g class="{A.vis([(tF, t1)])}">{tag(CX - 76, ECY + se * (lb + 50), "8/8 SIGNATURES MATCHED", YE, size=10)}</g>')

    for k in range(len(skills) + 1):
        a = t0 + 0.3 if k == 0 else first + (k - 1) * step + dec
        b = first + k * step + dec if k < len(skills) else tF
        s = f"SIGNATURES {k}/{len(skills)}"
        top.append(f'<g class="{A.vis([(a, b)])}">{txt(CX - len(s) * 3.8, 22, s, 10, WH, cw=7.6)}</g>')
    top.append(f'<g class="{A.vis([(tF, t1)])}"><g class="blink">{txt(CX - 62, 22, "PROFILE COMPILED", 10, YE, extra=" font-weight=\"700\"", cw=7.8)}</g></g>')
    top.append(f'<g class="{A.vis([(t0, t1)])}">{txt(104, 22, "OBSERVATION // SUBJECT ANALYSIS", 10, GR, cw=7.2)}</g>')
    top.append(f'<g class="{A.vis([(t0, t1)])}">{txt(W - 90, 22, "CAM 07", 10, GR, cw=7.2)}</g>')
    logs = [(first + k * step, f"> isolating signal :: {n.lower()}") for k, (n, _, _) in enumerate(skills)] + [(tF, "> profile compiled :: 8/8 matches")]
    for k, (a, s) in enumerate(logs):
        b = logs[k + 1][0] if k + 1 < len(logs) else t1
        lw = len(s) * 6.0
        bottom.append(f'<g class="{A.vis([(a, b)])}">{txt(CX - lw / 2, H - 13, s, 10, YE if k == len(skills) else GR, cw=6.0)}'
                      f'{A.typer(CX - lw / 2, H - 13, len(s), 6.0, a, 0.4, BAR, 16)}</g>')

    lid_id = A.uid()
    A.defs.append(f'<clipPath id="{lid_id}"><path d="{lens}"/></clipPath>')
    return (place(f'<g fill="#6b6b6b">{art(gx0, gy0, outer, outer_cl)}</g>'
            f'<g clip-path="url(#{lid_id})"><path d="{lens}" fill="#0b0b0b"/><g fill="#d4d4d4">{art(gx0, gy0, scl, outer_cl)}</g>'
            f'<g class="{gz}"><circle cx="{cx}" cy="{cy}" r="{Ri + 1}" fill="#020202"/>{iris_svg}'
            f'<circle class="{pp}" cx="{cx}" cy="{cy}" r="{Ri * 0.33:.1f}" fill="#000"/>'
            f'<circle cx="{cx - Ri * 0.33:.1f}" cy="{cy - Ri * 0.36:.1f}" r="9" fill="#fff" fill-opacity=".18"/>'
            f'<circle cx="{cx - Ri * 0.33:.1f}" cy="{cy - Ri * 0.36:.1f}" r="5.5" fill="#fff" fill-opacity=".45"/>'
            f'<circle cx="{cx - Ri * 0.33:.1f}" cy="{cy - Ri * 0.36:.1f}" r="3.2" fill="#fff"/>'
            f'<circle cx="{cx + Ri * 0.22:.1f}" cy="{cy + Ri * 0.2:.1f}" r="2" fill="#fff" fill-opacity=".7"/>'
            f'<g class="{spin}"><circle cx="{cx}" cy="{cy}" r="{Ri + 9}" fill="none" stroke="{WH}" stroke-opacity=".45" stroke-dasharray="3 9"/></g>'
            f'<path d="M{cx - Ri - 20} {cy}h12M{cx + Ri + 8} {cy}h12M{cx} {cy - Ri - 20}v12M{cx} {cy + Ri + 8}v12" stroke="{YE}" stroke-width="1.5"/></g></g>'
            + "".join(lid_svg), cx, cy, CX, ECY, se) + "".join(conns) + "".join(nodes) + done)


def scene_attack(A, top, bottom):
    t0, t1 = S3
    tB = t0 + 4.95
    rnd = random.Random(9)
    FZ, FW = 11, 6.6
    sx, bx = 44, 44 + 14 * FW + 12
    lab = bx + 23 * FW + 18
    ov0, dt = t0 + 2.6, 0.07
    orig = [" ".join(f"{rnd.choice([0, 0, 0, rnd.randint(0, 255)]):02x}" for _ in range(8)) for _ in range(8)]
    orig += ["a0 3b a1 3c fe 7f 00 00", "d6 11 40 00 00 00 00 00"]
    orig += [" ".join(f"{rnd.randint(0, 255) if rnd.random() < 0.3 else 0:02x}" for _ in range(8)) for _ in range(4)]
    new = ["41 41 41 41 41 41 41 41"] * 9 + ["63 12 40 00 00 00 00 00", "18 3d 5b 1c 3a 7f 00 00", "1a 10 40 00 00 00 00 00",
                                             "90 c4 44 1c 3a 7f 00 00", None]
    lab0 = {8: "saved rbp", 9: "ret -> main+0x2e"}
    lab1 = {8: "saved rbp <- AAAA", 9: "ret -> pop rdi", 10: '&"/bin/sh"', 11: "ret (align)", 12: "system@libc"}
    st = [tag(sx, 84, "STACK // vuln() frame", WH), txt(sx, 106, "ADDRESS", 9, DG, cw=6.0), txt(bx, 106, "BYTES", 9, DG, cw=6.0),
          txt(lab, 106, "SLOT", 9, DG, cw=6.0), f'<path d="M{sx} 113H{sx + 396}" stroke="#2a2a2a"/>']
    for i in range(14):
        y = 134 + i * 25
        a = ov0 + i * dt
        st.append(txt(sx, y, f"0x{0x7ffe3a1c40 + i * 8:x}", FZ, DG, cw=FW))
        swap = new[i] is not None
        st.append(f'<g class="{A.vis([(t0 + 0.1, a if swap else tB)])}">{txt(bx, y, orig[i], FZ, GR if i in (8, 9) else "#5a5a5a", cw=FW)}'
                  + (txt(lab, y, lab0[i], 10, GR, cw=6.0) if i in lab0 else "") + "</g>")
        if swap:
            col = YE if i >= 9 else WH
            st.append(f'<g class="{A.vis([(a, tB)])}">{txt(bx, y, new[i], FZ, col, extra=" font-weight=\"700\"" if i >= 9 else "", cw=FW)}'
                      + (txt(lab, y, lab1[i], 10, YE if i >= 9 else WH, cw=6.0) if i in lab1 else "") + "</g>")
            st.append(f'<g class="{A.vis([(a, a + dt * 1.6)])}"><rect x="{bx - 6}" y="{y - 14}" width="{23 * FW + 12:.1f}" height="19" fill="{YE}" fill-opacity=".22"/></g>')
    st.append(f'<path d="M{lab - 8} 118v196h5M{lab - 8} 118h5" stroke="{GR}" stroke-opacity=".6" fill="none"/>')
    st.append(txt(lab, 222, "buf[64]", 10, GR, cw=6.0))
    rip0, rip1 = ov0 + 9 * dt, ov0 + 13 * dt
    st.append(f'<path d="M{sx} 486H{sx + 396}" stroke="#2a2a2a"/>')
    st.append(f'<g class="{A.vis([(t0 + 0.1, rip0)])}">{txt(sx, 512, "RIP  0x4011d6  <main+0x2e>", 11, GR, cw=6.6)}</g>')
    st.append(f'<g class="{A.vis([(rip0, tB)])}">{txt(sx, 512, "RIP  0x401263  <pop rdi ; ret>", 11, YE, extra=" font-weight=\"700\"", cw=6.6)}</g>')
    st.append(f'<g class="{A.vis([(rip1, tB)])}"><g class="blink">{tag(sx, 548, "CONTROL FLOW HIJACKED", RD, "#fff", size=10)}</g></g>')
    st.append(f'<g class="{A.vis([(t0 + 0.1, rip1)])}">{txt(sx, 542, "offset 72  ·  nx on  ·  canary off", 10, DG, cw=6.0)}</g>')
    stack = f'<g class="{A.vis([(t0 + 0.1, tB)])}">{"".join(st)}</g>'

    tx0, ty0, tw, th = 482, 66, 476, 530
    term = [f'<rect x="{tx0}" y="{ty0}" width="{tw}" height="{th}" fill="none" stroke="#2e2e2e"/>',
            f'<rect x="{tx0}" y="{ty0}" width="{tw}" height="24" fill="{BAR}"/>',
            "".join(f'<circle cx="{tx0 + 14 + k * 14}" cy="{ty0 + 12}" r="4" fill="{c}"/>' for k, c in enumerate([RD, YE, "#5f5f5f"])),
            txt(tx0 + 60, ty0 + 16, "pwn@lab: ~/ctf/vuln", 10, GR, cw=6.0)]
    lines = [(0.25, "$ ./exploit.py REMOTE target.ctf 31337", WH, False),
             (0.75, "[+] Opening connection to target.ctf:31337: Done", GR, False),
             (1.15, "[*] checksec :: NX on · canary off · PIE off", GR, False),
             (1.55, "[*] stage 1 :: ret2plt -> leak puts@got", GR, False),
             (1.95, "[+] libc base     0x7f3a1c400000", WH, False),
             (2.3, '[*] stage 2 :: rop -> system("/bin/sh")', GR, False),
             (2.6, "[+] payload sent (104 bytes)", WH, False),
             (3.55, "[*] Switching to interactive mode", GR, False),
             (3.85, "$ id", WH, False),
             (4.15, "uid=0(root) gid=0(root) groups=0(root)", YE, True)]
    for k, (a, s, col, bold) in enumerate(lines):
        y = ty0 + 56 + k * 24
        term.append(f'<g class="{A.vis([(t0 + a, t1)])}">{txt(tx0 + 16, y, s, FZ, col, extra=" font-weight=\"700\"" if bold else "", cw=FW)}'
                    f'{A.typer(tx0 + 16, y, len(s), FW, t0 + a, min(0.3, 0.012 * len(s) + 0.05), h=18)}</g>')
    cy_ = ty0 + 56 + len(lines) * 24
    term.append(f'<g class="{A.vis([(t0 + 4.4, t1)])}">{txt(tx0 + 16, cy_, "$", FZ, WH, cw=FW)}<rect class="blink" x="{tx0 + 30}" y="{cy_ - 11}" width="7" height="13" fill="{WH}"/></g>')
    pbar = A.add([(0, "transform:scaleX(0)"), (t0 + 2.6, "transform:scaleX(0)"), (t0 + 3.5, "transform:scaleX(1)"), (T, "transform:scaleX(1)")],
                 "steps(13,end)", origin=(tx0 + 16, 0))
    py_ = ty0 + 56 + 6 * 24 + 4
    term.append(f'<g class="{A.vis([(t0 + 2.6, t0 + 3.55)])}"><rect x="{tx0 + 16}" y="{py_}" width="{tw - 32}" height="6" fill="#1c1c1c"/>'
                f'<rect class="{pbar}" x="{tx0 + 16}" y="{py_}" width="{tw - 32}" height="6" fill="{YE}"/></g>')
    sy_ = ty0 + th - 34
    snap = A.add([(0, "transform:scale(1)"), (t0 + 4.2, "transform:scale(1.6)"), (t0 + 4.4, "transform:scale(1)"), (T, "transform:scale(1)")],
                 "cubic-bezier(.2,.7,.3,1)", origin=(tx0 + tw / 2, sy_ - 8))
    term.append(f'<g class="{A.vis([(t0 + 4.2, t1)])}"><g class="{snap}">{tag(tx0 + tw / 2 - 72, sy_, "ROOT SHELL OPENED", YE, size=12)}</g></g>')
    s1 = 0.64
    m0 = "transform:translate(0px,0px) scale(1)"
    m1 = f"transform:translate({30 - tx0 * s1:.1f}px,{335 - 335 * s1:.1f}px) scale({s1})"
    move = A.add([(0, m0), (tB, m0), (tB + 0.6, m1), (T, m1)], "cubic-bezier(.6,0,.2,1)")
    terminal = f'<g class="{A.vis([(t0 + 0.1, t1)])}"><g class="{move}">{"".join(term)}</g></g>'

    d = 1.0
    px0, py0 = 590, 128
    panel = []
    br = A.add([(0, "transform:scale(1.08);opacity:0"), (t0 + 4.45 + d, "transform:scale(1.08);opacity:0"), (t0 + 4.7 + d, "transform:scale(1);opacity:1"), (T, "transform:scale(1);opacity:1")],
               "cubic-bezier(.2,.7,.3,1)", origin=(px0 + 270, py0 + 130))
    panel.append(f'<g class="{br}"><path d="{corners(px0 - 22, py0 - 30, px0 + 572, py0 + 272, 16)}" stroke="{YE}" stroke-width="2" fill="none"/></g>')
    panel.append(f'<g class="{A.vis([(t0 + 4.6 + d, t1)])}">{tag(px0, py0, "PRIMARY // 42DESTIN", YE, size=11)}'
                 f'{tag(px0 + 436, py0, "CLEARANCE: ROOT", RD, size=9)}</g>')
    title = "SECURITY RESEARCHER · ROOT-ME · CTF PLAYER"
    panel.append(f'<g class="{A.vis([(t0 + 4.75 + d, t1)])}">{txt(px0, py0 + 36, title, 15, WH, extra=" font-weight=\"700\"", cw=10.4)}'
                 f'{A.typer(px0, py0 + 36, len(title), 10.4, t0 + 4.75 + d, 0.5, h=20)}</g>')
    dv = A.add([(0, "stroke-dashoffset:550"), (t0 + 5.2 + d, "stroke-dashoffset:550"), (t0 + 5.5 + d, "stroke-dashoffset:0"), (T, "stroke-dashoffset:0")])
    panel.append(f'<path class="{dv}" d="M{px0} {py0 + 54}H{px0 + 550}" stroke="{GR}" stroke-opacity=".5" stroke-dasharray="550 550"/>')
    rowsx = [("SPECIALTY", "BINARY EXPLOITATION · REVERSE ENGINEERING", WH), ("FOCUS", "MALWARE ANALYSIS · NETWORK FORENSICS", WH),
             ("STACK", "RUST · C · PYTHON · x86-64 ASM", WH), ("TOOLING", "GHIDRA · PWNTOOLS · WIRESHARK · YARA", WH),
             ("STATUS", "ACTIVE · 8/8 SIGNATURES MATCHED", YE)]
    for i, (k, v, col) in enumerate(rowsx):
        y = py0 + 88 + i * 34
        a = t0 + 5.35 + d + i * 0.3
        panel.append(f'<g class="{A.vis([(a, t1)])}">{txt(px0, y, k, 9.5, GR, cw=6.6)}'
                     f'{txt(px0 + 104, y, v, 11.5, col, extra=" font-weight=\"700\"" if col == YE else "", cw=7.6)}'
                     f'{A.typer(px0, y, int(14 + len(v)), 7.6, a, 0.3, h=17)}'
                     f'<path d="M{px0} {y + 12}H{px0 + 550}" stroke="#1c1c1c"/></g>')

    tr = t0 + 4.15
    top.append(f'<g class="{A.vis([(t0, t1)])}">{txt(104, 22, "EXPLOITATION // REMOTE TARGET", 10, GR, cw=7.2)}</g>')
    top.append(f'<g class="{A.vis([(t0 + 0.2, tr)])}"><g class="blink">{txt(CX - 68, 22, "DELIVERING PAYLOAD", 10, WH, cw=7.6)}</g></g>')
    top.append(f'<g class="{A.vis([(tr, t1)])}"><g class="blink">{txt(CX - 72, 22, "ROOT ACCESS GRANTED", 10, YE, extra=" font-weight=\"700\"", cw=7.6)}</g></g>')
    top.append(f'<g class="{A.vis([(t0, t1)])}">{txt(W - 90, 22, "CAM 13", 10, GR, cw=7.2)}</g>')
    logs = [(t0 + 0.3, "> fuzzing input :: crash at offset 72"), (t0 + 2.6, "> rip control :: rop chain staged"),
            (tr, "> shell :: uid=0(root)"), (t0 + 4.8 + d, "> welcome back, 42destin")]
    for k, (a, s) in enumerate(logs):
        b = logs[k + 1][0] if k + 1 < len(logs) else t1
        lw = len(s) * 6.0
        bottom.append(f'<g class="{A.vis([(a, b)])}">{txt(CX - lw / 2, H - 13, s, 10, YE if k >= 2 else GR, cw=6.0)}'
                      f'{A.typer(CX - lw / 2, H - 13, len(s), 6.0, a, 0.4, BAR, 16)}</g>')
    return stack + terminal + place("".join(panel), 568, 249, 362, 330, 1.0)


def build():
    A = Anim()
    top, bottom = [], []
    s1 = scene_file(A, top, bottom)
    s2 = scene_eye(A, top, bottom)
    s3 = scene_attack(A, top, bottom)
    v1, v2, v3 = A.vis([S1]), A.vis([S2]), A.vis([S3])
    rnd = random.Random(5)

    jit = [(0, "transform:none")]
    for gt in GLITCH:
        jit += [(gt, "transform:translate(-8px,1px)"), (gt + 0.05, "transform:translate(7px,-1px)"), (gt + 0.1, "transform:translate(-3px,0)"), (gt + 0.15, "transform:none")]
    jit.append((T, "transform:none"))
    jc = A.add(jit, "step-end")

    fx = []
    pool = "#$%&@*+=?/\\|<>~^01"
    for gt in GLITCH:
        for j in range(3):
            rowsn = []
            for _ in range(6):
                n = rnd.randint(60, 220)
                rowsn.append(txt(rnd.uniform(0, W - n * CW), rnd.uniform(60, H - 50), "".join(rnd.choice(pool) for _ in range(n)),
                                 fill=rnd.choice([WH, GR, "#5f5f5f", YE])))
            fx.append(f'<g class="{A.vis([(gt + j * 0.06, gt + (j + 1) * 0.06)])}">{"".join(rowsn)}</g>')
        tears = "".join(f'<rect x="0" y="{rnd.uniform(50, H - 50):.0f}" width="{W}" height="{rnd.randint(2, 7)}" fill="#fff" fill-opacity=".45"/>' for _ in range(5))
        fx.append(f'<g class="{A.vis([(gt, gt + 0.04), (gt + 0.09, gt + 0.14)])}">{tears}</g>')
        fx.append(f'<g class="{A.vis([(gt + 0.14, gt + 0.19)])}"><rect width="{W}" height="{H}" fill="#fff" fill-opacity=".2"/></g>')

    cascade = []
    for i, x in enumerate([10, 22, W - 34, W - 22]):
        lines = [f"{rnd.randint(0, 255):02X}" for _ in range(72)]
        tsp = "".join(f'<tspan x="{x}" dy="9">{v}</tspan>' for v in lines + lines)
        dur = rnd.uniform(9, 16)
        name = A.uid()
        A.css.append(f".{name}{{animation:{name} {dur:.1f}s linear infinite;animation-delay:-{rnd.uniform(0, dur):.1f}s}}"
                     f"@keyframes {name}{{to{{transform:translateY(-648px)}}}}")
        cascade.append(f'<g class="{name}"><text y="40" font-size="7" fill="#262626">{tsp}</text></g>')
    ec = A.uid()
    A.defs.append(f'<clipPath id="{ec}"><rect x="0" y="40" width="40" height="{H - 76}"/><rect x="{W - 40}" y="40" width="40" height="{H - 76}"/></clipPath>')

    prog = A.add([(0, "transform:scaleX(0)"), (T, "transform:scaleX(1)")], origin=(0, 36))
    clock = A.strip(W - 112.8, 22, 6, period=60) + A.strip(W - 106.6, 22, 10, period=10)
    frm = A.strip(W - 103.4, H - 13, 10, period=4, color=GR) + A.strip(W - 97.2, H - 13, 10, period=0.4, color=GR)
    redact = "".join(f'<rect x="{x}" y="{H - 22}" width="{w}" height="9" fill="#d0d0d0"/>' for x, w in [(52, 40), (96, 26), (126, 54)])
    pal = "".join(f".{k}{{fill:{v}}}" for k, v in PAL.items())
    frame_c = "".join(f'<path d="{d}" stroke="{GR}" stroke-opacity=".5" fill="none"/>' for d in [
        f"M14 54V44H24", f"M{W - 24} 44H{W - 14}V54", f"M14 {H - 54}V{H - 44}H24", f"M{W - 24} {H - 44}H{W - 14}V{H - 54}"])

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{MONO}" font-size="{FS}">
<defs>{"".join(A.defs)}<clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs>
<style>{pal}.blink{{animation:blink 1s steps(1,end) infinite}}@keyframes blink{{50%{{opacity:0}}}}{"".join(A.css)}</style>
<g clip-path="url(#frame)">
<rect width="{W}" height="{H}" fill="{BGC}"/>
<g clip-path="url(#{ec})">{"".join(cascade)}</g>
<g class="{jc}"><g class="{v1}">{s1}</g><g class="{v2}">{s2}</g><g class="{v3}">{s3}</g></g>
{frame_c}
{"".join(fx)}
<rect width="{W}" height="36" fill="{BAR}"/>
<line x1="0" x2="{W}" y1="36" y2="36" stroke="#2a2a2a"/>
<rect class="{prog}" x="0" y="35" width="{W}" height="1.5" fill="{YE}" fill-opacity=".75"/>
<rect x="18" y="10" width="74" height="16" fill="{WH}"/>
{txt(25, 22, "FEED 42-D", 10, "#000", extra=' font-weight="700"', cw=6.6)}
{"".join(top)}
<circle class="blink" cx="{W - 196}" cy="18" r="4" fill="{RD}"/>
{txt(W - 186, 22, "REC", 10, WH, cw=7.2)}
{txt(W - 150, 22, "23:59:", 10, WH, cw=6.2)}
{clock}
<rect y="{H - 34}" width="{W}" height="34" fill="{BAR}"/>
<line x1="0" x2="{W}" y1="{H - 34}" y2="{H - 34}" stroke="#2a2a2a"/>
{txt(18, H - 13, "LOC", 10, GR, cw=7.2)}
{redact}
{"".join(bottom)}
{txt(W - 150, H - 13, "FRM 04", 10, GR, cw=7.2)}
{frm}
{txt(W - 84, H - 13, "· 25FPS", 10, GR, cw=7.2)}
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="13" fill="none" stroke="#2e2e2e" stroke-width="2"/>
</svg>
"""
