#!/usr/bin/env python3
import html
import random
from pathlib import Path

OUT = Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)
random.seed(0x42)

GREEN, CYAN, PINK, DIM, FG, BG = "#00ff9c", "#00d4ff", "#ff2a6d", "#8b949e", "#c9d1d9", "#0a0e14"
MONO = "'JetBrains Mono','Fira Code',Consolas,'DejaVu Sans Mono',Menlo,monospace"
esc = html.escape
def eye():
    import math
    W, H = 1200, 560
    T = 17.0
    BGC, BAR = "#050505", "#0b0b0b"
    WH, GR, DG = "#f2f2f2", "#9a9a9a", "#3a3a3a"
    YE, RD = "#ffd23f", "#ff3b3b"
    FS, CW, RH = 7.2, 4.32, 7.6
    cx, cy = 600, 282
    hw, ut, lb = 292.0, 120.0, 98.0
    Ri = 104.0
    rnd = random.Random(42)
    css, clips = [], []

    def P(t):
        return f"{max(0.0, min(100.0, t / T * 100)):.3f}%"

    def anim(cls, frames, timing="linear", origin=None):
        fr = "".join(f"{P(t)}{{{p}}}" for t, p in frames)
        o = f"transform-origin:{origin[0]:.1f}px {origin[1]:.1f}px;" if origin else ""
        css.append(f".{cls}{{{o}animation:{cls} {T}s {timing} infinite both}}@keyframes {cls}{{{fr}}}")

    def window(cls, a, b=None):
        frames = [(0, "opacity:0"), (a, "opacity:1")]
        if b is not None:
            frames.append((b, "opacity:0"))
        frames.append((T, f"opacity:{0 if b is not None else 1}"))
        anim(cls, frames, "step-end")

    def typer(cls, a, n, w, dur):
        anim(cls, [(0, "transform:translateX(0)"),
                   (a, f"transform:translateX(0);animation-timing-function:steps({max(n, 1)},end)"),
                   (a + dur, f"transform:translateX({w:.1f}px)"), (T, f"transform:translateX({w:.1f}px)")])

    def rowt(x, y, s, fill, size=None, cw=CW, extra=""):
        lead = len(s) - len(s.lstrip(" "))
        body = s.strip(" ")
        if not body:
            return ""
        fs = f' font-size="{size}"' if size else ""
        return (f'<text x="{x + lead * cw:.2f}" y="{y:.2f}" fill="{fill}"{fs} textLength="{len(body) * cw:.2f}" '
                f'lengthAdjust="spacing"{extra}>{esc(body).replace(" ", chr(160))}</text>')

    ramp = " .'`^,:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"

    def shade(b):
        b = 0.0 if b < 0 else 1.0 if b > 1 else b
        return ramp[int(b * (len(ramp) - 1))]

    def top(x):
        u = x / hw
        return 10 * u - ut * (1 - u * u) ** 0.85 if abs(u) < 1 else 10 * u

    def bot(x):
        u = x / hw
        return 10 * u + lb * (1 - u * u) ** 1.15 if abs(u) < 1 else 10 * u

    gx0 = cx - (hw + 44)
    gy0 = cy - ut - 100
    cols = int(2 * (hw + 44) / CW)
    rows = int((ut + 100 + lb + 62) / RH)
    skin = [[" "] * cols for _ in range(rows)]
    scl = [[" "] * cols for _ in range(rows)]
    edge = [[" "] * cols for _ in range(rows)]

    def cell(x, y):
        return int((y + cy - gy0) / RH), int((x + cx - gx0) / CW)

    def put(x, y, ch):
        r, c = cell(x, y)
        if 0 <= r < rows and 0 <= c < cols and edge[r][c] == " ":
            edge[r][c] = ch

    for c in range(cols):
        px = gx0 + (c + 0.5) * CW - cx
        u = px / hw
        if abs(u) >= 0.995:
            continue
        for fn in (top, bot):
            y0, y1 = fn(px), fn(px + CW)
            s = (y1 - y0) / CW
            ch = ("_" if fn is top else "-") if abs(s) < 0.3 else "/" if s < 0 else "\\"
            r0, r1 = sorted((cell(px, y0)[0], cell(px, y1)[0]))
            for r in range(r0, r1 + 1):
                if 0 <= r < rows and edge[r][c] == " ":
                    edge[r][c] = ch

    x = -hw * 0.9
    while x < hw * 0.94:
        u = x / hw
        length = (14 + 17 * (1 - u * u)) * rnd.uniform(0.8, 1.15)
        ang = math.radians(-90 + 62 * u + rnd.uniform(-6, 6))
        bend = math.radians(16 if u >= 0 else -16)
        lx, ly = x, top(x) - 2
        n = int(length)
        for k in range(n):
            a = ang + bend * k / n
            lx += math.cos(a)
            ly += math.sin(a)
            deg = math.degrees(a)
            put(lx, ly, "|" if -105 < deg < -75 else "/" if deg >= -75 else "\\")
        x += rnd.uniform(6.5, 9.5)
    x = -hw * 0.75
    while x < hw * 0.85:
        u = x / hw
        length = (6 + 6 * (1 - u * u)) * rnd.uniform(0.7, 1.2)
        ang = math.radians(90 - 50 * u)
        lx, ly = x, bot(x) + 3
        for k in range(int(length)):
            lx += math.cos(ang)
            ly += math.sin(ang)
            deg = math.degrees(ang)
            put(lx, ly, "|" if 75 < deg < 105 else "\\" if deg <= 75 else "/")
        x += rnd.uniform(11, 17)

    for r in range(rows):
        py = gy0 + (r + 0.5) * RH - cy
        for c in range(cols):
            if edge[r][c] != " ":
                continue
            px = gx0 + (c + 0.5) * CW - cx
            u = px / hw
            if abs(u) < 1 and top(px) < py < bot(px):
                tp, bt = top(px), bot(px)
                st = 0.42 + 0.58 * (1 - math.exp(-(py - tp) / 24))
                sb = 0.72 + 0.28 * (1 - math.exp(-(bt - py) / 9))
                corner = 1 - 0.6 * abs(u) ** 2.4
                b = 0.86 * st * sb * corner + (rnd.random() - 0.5) * 0.07
                if abs(u) > 0.42 and rnd.random() < 0.015:
                    b *= 0.55
                scl[r][c] = shade(b)
            else:
                if abs(u) < 1:
                    d = top(px) - py if py < top(px) else py - bot(px)
                else:
                    d = math.hypot(abs(px) - hw, py - (10 if u > 0 else -10))
                e = (px / (hw + 44)) ** 2 + (py / ((ut + 100) if py < 0 else (lb + 62))) ** 2
                fade = max(0.0, 1 - e ** 3)
                b = (0.32 * math.exp(-d / 60) + (rnd.random() - 0.5) * 0.08) * fade
                if abs(u) < 0.93 and abs(py - (top(px) * 1.42 - 16)) < 3.2:
                    b = max(b, 0.5 * (1 - abs(u) ** 3) * fade)
                if abs(u) < 0.8 and abs(py - (bot(px) * 1.28 + 12)) < 2.6:
                    b = max(b, 0.26 * (1 - u * u) * fade)
                skin[r][c] = shade(b) if b > 0.03 else " "

    def layer(grid, fill):
        return "".join(rowt(gx0, gy0 + (r + 0.5) * RH + 2.5, "".join(row), fill) for r, row in enumerate(grid))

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
    iris_svg = "".join(rowt(cx - (ic + 0.5) * CW, cy + (r - ir) * RH + 2.5, "".join(row), col)
                       for (_, col), grid in zip(bands, igrid) for r, row in enumerate(grid))

    pts = [(xx, top(xx)) for xx in [(-1 + 2 * k / 80) * hw for k in range(81)]]
    pts += [(xx, bot(xx)) for xx in [(1 - 2 * k / 80) * hw for k in range(81)]]
    lens = "M" + "L".join(f"{cx + px:.1f} {cy + py:.1f}" for px, py in pts) + "Z"

    skills = [
        ("BINARY EXPLOITATION", "rop · heap · fmt-string", 92),
        ("REVERSE ENGINEERING", "ghidra · ida · radare2", 88),
        ("MALWARE ANALYSIS", "yara · volatility · sandbox", 86),
        ("NETWORK FORENSICS", "pcap · wireshark · zeek", 84),
        ("SHELLCODE x86-64", "pic · syscalls · encoders", 81),
        ("PRIVILEGE ESCALATION", "suid · caps · misconfig", 83),
        ("KERNEL EXPLOITATION", "uaf · race · rop", 67),
        ("RUST TOOLING", "zero-deps · fast · safe", 78),
    ]
    LCW, DCW = 7.2, 5.7
    ys = [118, 212, 306, 400]
    t0, step = 1.2, 1.3
    tF = t0 + len(skills) * step + 0.2
    nodes_svg, conn_svg = [], []
    gaze = [(0, "transform:translate(0px,0px)"), (t0, "transform:translate(0px,0px)")]
    prev = "0px,0px"
    pupil = [(0, "transform:scale(1)")]
    glyphs = "#$%&@*+=?/\\|<>~^"

    def corners(x0, y0, x1, y1, k=9):
        return (f"M{x0:.1f} {y0 + k:.1f}V{y0:.1f}H{x0 + k:.1f}M{x1 - k:.1f} {y0:.1f}H{x1:.1f}V{y0 + k:.1f}"
                f"M{x0:.1f} {y1 - k:.1f}V{y1:.1f}H{x0 + k:.1f}M{x1 - k:.1f} {y1:.1f}H{x1:.1f}V{y1 - k:.1f}")

    def tag(x0, y0, text, bg, fg="#000"):
        w = len(text) * 5.4 + 10
        return (f'<rect x="{x0:.1f}" y="{y0 - 13:.1f}" width="{w:.1f}" height="12" fill="{bg}"/>'
                + rowt(x0 + 5, y0 - 4, text, fg, 8.5, 5.4, ' font-weight="700"'))

    for k, (name, tools, pct) in enumerate(skills):
        left = k % 2 == 0
        y = ys[k // 2]
        d1 = f"{tools}  ::  "
        d2 = f"{pct}%"
        w = max(len(name) * LCW, (len(d1) + len(d2)) * DCW)
        x = 60 if left else 1140 - w
        x0, y0, x1, y1 = x - 10, y - 17, x + w + 10, y + 22
        bxc, byc = (x0 + x1) / 2, (y0 + y1) / 2
        s = t0 + k * step
        t1 = s + 0.5

        ph = f"ph{k}"
        window(ph, 0.6, t1)
        noise = "".join(rnd.choice(glyphs) for _ in name)
        nodes_svg.append(f'<g class="{ph}">{rowt(x, y, noise, DG, 12, LCW, " font-weight=\"700\"")}'
                         f'{rowt(x, y + 16, "-" * len(d1 + d2), DG, 9.5, DCW)}</g>')
        for j in range(3):
            sc = f"sc{k}_{j}"
            window(sc, s + j * 0.17, s + (j + 1) * 0.17 if j < 2 else t1)
            scr = "".join(ch if rnd.random() < 0.25 * j else rnd.choice(glyphs) for ch in name)
            nodes_svg.append(f'<g class="{sc}">{rowt(x, y, scr, WH, 12, LCW, " font-weight=\"700\"")}</g>')
        lbl, dt, mk = f"lb{k}", f"dt{k}", f"mk{k}"
        window(lbl, t1)
        window(dt, t1)
        typer(mk, t1, len(d1 + d2), (len(d1) + len(d2)) * DCW + 4, 0.45)
        nodes_svg.append(f'<g class="{lbl}">{rowt(x, y, name, WH, 12, LCW, " font-weight=\"700\"")}</g>'
                         f'<g class="{dt}">{rowt(x, y + 16, d1, GR, 9.5, DCW)}'
                         f'{rowt(x + len(d1) * DCW, y + 16, d2, YE, 9.5, DCW, " font-weight=\"700\"")}'
                         f'<rect class="{mk}" x="{x - 1:.1f}" y="{y + 6:.1f}" width="{(len(d1) + len(d2)) * DCW + 8:.1f}" height="14" fill="{BGC}"/></g>')
        wb, sn = f"wb{k}", f"sn{k}"
        window(wb, s, t1)
        anim(sn, [(0, "transform:scale(1)"), (s, "transform:scale(1.35)"), (s + 0.16, "transform:scale(1)"),
                  (T, "transform:scale(1)")], "ease-out", (bxc, byc))
        nodes_svg.append(f'<g class="{wb}"><g class="{sn}"><path d="{corners(x0, y0, x1, y1)}" stroke="{WH}" stroke-width="1.6" fill="none"/>'
                         f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" fill="none" stroke="{WH}" stroke-opacity=".25" stroke-dasharray="2 4"/>'
                         f'{tag(x0, y0, "ANALYZING", WH)}</g></g>')
        yb, fl = f"yb{k}", f"fl{k}"
        window(yb, t1)
        anim(fl, [(0, "opacity:1"), (t1, "opacity:.15"), (t1 + 0.06, "opacity:1"), (t1 + 0.12, "opacity:.3"),
                  (t1 + 0.18, "opacity:1"), (T, "opacity:1")], "step-end")
        nodes_svg.append(f'<g class="{yb}"><g class="{fl}"><path d="{corners(x0, y0, x1, y1)}" stroke="{YE}" stroke-width="1.8" fill="none"/>'
                         f'{tag(x0, y0, f"MATCH {pct}%", YE)}</g></g>')

        ang = math.atan2((byc - cy) / 118, (bxc - cx) / hw)
        ex, ey = cx + hw * 0.98 * math.cos(ang), cy + 118 * math.sin(ang)
        nx, ny = (x1 + 5, y + 3) if left else (x0 - 5, y + 3)
        length = math.hypot(ex - nx, ey - ny)
        cn, cq = f"cn{k}", f"cq{k}"
        anim(cn, [(0, f"stroke-dashoffset:{length:.1f}"), (t1, f"stroke-dashoffset:{length:.1f}"),
                  (t1 + 0.3, "stroke-dashoffset:0"), (T, "stroke-dashoffset:0")])
        window(cq, t1 + 0.3)
        conn_svg.append(f'<line class="{cn}" x1="{nx:.1f}" y1="{ny:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{YE}" '
                        f'stroke-opacity=".55" stroke-width="1" stroke-dasharray="{length:.1f} {length:.1f}"/>'
                        f'<g class="{cq}"><rect x="{ex - 2.5:.1f}" y="{ey - 2.5:.1f}" width="5" height="5" fill="{YE}"/>'
                        f'<rect x="{nx - 2:.1f}" y="{ny - 2:.1f}" width="4" height="4" fill="{YE}"/></g>')

        gx = max(-150.0, min(150.0, (bxc - cx) * 0.33))
        gy = max(-30.0, min(30.0, (byc - cy) * 0.22))
        gaze += [(s, f"transform:translate({prev})"), (s + 0.3, f"transform:translate({gx:.0f}px,{gy:.0f}px)")]
        prev = f"{gx:.0f}px,{gy:.0f}px"
        pupil += [(t1, "transform:scale(1)"), (t1 + 0.08, "transform:scale(.8)"), (t1 + 0.55, "transform:scale(1)")]

    gaze += [(tF, f"transform:translate({prev})"), (tF + 0.45, "transform:translate(0px,0px)"), (T, "transform:translate(0px,0px)")]
    pupil += [(tF + 0.2, "transform:scale(1)"), (tF + 0.9, "transform:scale(1.45)"), (T - 0.6, "transform:scale(1.45)"), (T, "transform:scale(1)")]
    anim("gaze", gaze, "cubic-bezier(.5,0,.2,1)")
    anim("pupil", pupil, "ease-in-out", (cx, cy))
    anim("lid", [(0, "transform:scaleY(.03)"), (0.3, "transform:scaleY(.03)"), (0.8, "transform:scaleY(1)"),
                 (6.9, "transform:scaleY(1)"), (7.0, "transform:scaleY(.08)"), (7.14, "transform:scaleY(1)"),
                 (T - 0.5, "transform:scaleY(1)"), (T - 0.22, "transform:scaleY(.03)"), (T, "transform:scaleY(.03)")],
         "ease-in-out", (cx, cy))

    fx0, fy0, fx1, fy1 = cx - hw - 36, cy - ut - 70, cx + hw + 36, cy + lb + 48
    window("fb", tF)
    anim("fbs", [(0, "transform:scale(1)"), (tF, "transform:scale(1.12)"), (tF + 0.2, "transform:scale(1)"), (T, "transform:scale(1)")],
         "ease-out", ((fx0 + fx1) / 2, (fy0 + fy1) / 2))
    final_svg = [f'<g class="fb"><g class="fbs"><path d="{corners(fx0, fy0, fx1, fy1, 22)}" stroke="{YE}" stroke-width="2.4" fill="none"/>'
                 f'{tag(fx0, fy0, "PRIMARY // 42DESTIN", YE)}'
                 f'<rect x="{fx1 - 150:.1f}" y="{fy1 + 1:.1f}" width="150" height="12" fill="{RD}"/>'
                 + rowt(fx1 - 145, fy1 + 10, "CLEARANCE: ROOT", "#000", 8.5, 5.4, ' font-weight="700"') + "</g></g>"]
    summary = ["SECURITY RESEARCHER  ·  ROOT-ME  ·  CTF PLAYER",
               "SPECIALTY: BINARY EXPLOITATION / REVERSE ENGINEERING",
               "STATUS: ACTIVE  ·  8/8 SIGNATURES MATCHED"]
    for j, line in enumerate(summary):
        sw = len(line) * 6.6
        sx = cx - sw / 2
        sy = 452 + j * 17
        a = tF + 0.35 + j * 0.35
        window(f"sm{j}", a)
        typer(f"smk{j}", a, len(line), sw + 4, 0.4)
        col = YE if j == 0 else WH if j == 1 else GR
        final_svg.append(f'<g class="sm{j}">{rowt(sx, sy, line, col, 11, 6.6, " font-weight=\"700\"" if j == 0 else "")}'
                         f'<rect class="smk{j}" x="{sx - 2:.1f}" y="{sy - 11:.1f}" width="{sw + 10:.1f}" height="15" fill="{BGC}"/></g>')

    counters = []
    t1s = [t0 + k * step + 0.5 for k in range(len(skills))]
    for k in range(len(skills) + 1):
        a = 0.4 if k == 0 else t1s[k - 1]
        b = t1s[k] if k < len(skills) else tF + 1.2
        window(f"ct{k}", a, b)
        counters.append(f'<text class="ct{k}" x="{cx}" y="23" text-anchor="middle" fill="{WH}" font-size="10" letter-spacing="2">'
                        f'SUBJECTS ANALYZED {k}/{len(skills)}</text>')
    window("done", tF + 1.2)
    counters.append(f'<g class="done"><text class="blink" x="{cx}" y="23" text-anchor="middle" fill="{YE}" font-size="10" '
                    f'font-weight="700" letter-spacing="3">PROFILE COMPLETE</text></g>')

    logs = [f"> isolating signal :: {n.lower()}" for n, _, _ in skills] + ["> profile compiled :: 8/8 matches"]
    log_svg = []
    for k, line in enumerate(logs):
        a = t0 + k * step if k < len(skills) else tF
        b = a + step if k < len(skills) else None
        n = len(line)
        lw = n * 6.0
        lx = cx - lw / 2
        window(f"lg{k}", a, b)
        typer(f"lgk{k}", a, n, lw + 4, 0.5)
        log_svg.append(f'<g class="lg{k}">{rowt(lx, H - 13, line, YE if b is None else GR, 10, 6.0)}'
                       f'<rect class="lgk{k}" x="{lx - 2:.1f}" y="{H - 25:.1f}" width="{lw + 10:.1f}" height="16" fill="{BAR}"/></g>')

    def strip(x, y, count, period, name, size=10, color=WH):
        lh = size * 1.3
        clips.append(f'<clipPath id="cl_{name}"><rect x="{x - 1}" y="{y - size:.1f}" width="{size * 0.62 + 2:.1f}" height="{lh:.1f}"/></clipPath>')
        tsp = "".join(f'<tspan x="{x}" y="{y + i * lh:.1f}">{i % 10}</tspan>' for i in range(count))
        css.append(f".st_{name}{{animation:st_{name} {period}s steps({count},end) infinite}}"
                   f"@keyframes st_{name}{{to{{transform:translateY(-{count * lh:.1f}px)}}}}")
        return f'<g clip-path="url(#cl_{name})"><text class="st_{name}" font-size="{size}" fill="{color}">{tsp}</text></g>'

    cascade = []
    for i, x in enumerate([10, 22, 34, W - 40, W - 28, W - 16]):
        n = 60
        lines = [f"{rnd.randint(0, 255):02X}" for _ in range(n)]
        tsp = "".join(f'<tspan x="{x}" dy="9">{v}</tspan>' for v in lines + lines)
        dur = rnd.uniform(9, 16)
        css.append(f".cs{i}{{animation:cs {dur:.1f}s linear infinite;animation-delay:-{rnd.uniform(0, dur):.1f}s}}")
        cascade.append(f'<text class="cs{i}" y="40" font-size="7" fill="{DG}">{tsp}</text>')
    css.append("@keyframes cs{to{transform:translateY(-540px)}}")

    grain = "".join(f'<rect x="{rnd.randint(0, 119)}" y="{rnd.randint(0, 119)}" width="1" height="1" fill="#fff" '
                    f'opacity="{rnd.uniform(0.05, 0.25):.2f}"/>' for _ in range(260))

    glitch_times = [4.4, 9.6, T - 0.15]
    jit = [(0, "transform:none")]
    for g in glitch_times:
        jit += [(g, "transform:translate(-7px,1px)"), (g + 0.05, "transform:translate(6px,-1px)"), (g + 0.1, "transform:none")]
    jit.append((T, "transform:none"))
    anim("jit", jit, "step-end")
    tears = []
    for i, (ty, th) in enumerate([(150, 3), (272, 6), (390, 2), (470, 4)]):
        frames = [(0, "opacity:0")]
        for g in glitch_times:
            frames += [(g, "opacity:.55"), (g + 0.1, "opacity:0")]
        frames.append((T, "opacity:0"))
        anim(f"tr{i}", frames, "step-end")
        tears.append(f'<rect class="tr{i}" x="0" y="{ty}" width="{W}" height="{th}" fill="#fff"/>')
    anim("flash", [(0, "opacity:0"), (T - 0.12, "opacity:.35"), (T - 0.04, "opacity:0"), (T, "opacity:0")], "step-end")

    st_s10 = strip(W - 112.8, 22, 6, 60, "s10")
    st_s1 = strip(W - 106.6, 22, 10, 10, "s1")
    st_f10 = strip(W - 103.4, H - 13, 10, 4, "f10", 10, GR)
    st_f1 = strip(W - 97.2, H - 13, 10, 0.4, "f1", 10, GR)
    redact = "".join(f'<rect x="{x}" y="{H - 22}" width="{w}" height="9" fill="#d0d0d0"/>' for x, w in [(52, 40), (96, 26), (126, 54)])

    skin_svg, scl_svg, edge_svg = layer(skin, "#6b6b6b"), layer(scl, "#d4d4d4"), layer(edge, "#ededed")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{MONO}" font-size="{FS}" xml:space="preserve" style="white-space:pre">
<defs>
  <radialGradient id="aura" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".07"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/></radialGradient>
  <radialGradient id="vig" cx=".5" cy=".5" r=".72"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></radialGradient>
  <filter id="soft"><feGaussianBlur stdDeviation="2.2"/></filter>
  <pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0V48" fill="none" stroke="#fff" stroke-opacity=".035"/></pattern>
  <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".35"/></pattern>
  <pattern id="grain" width="120" height="120" patternUnits="userSpaceOnUse">{grain}</pattern>
  <clipPath id="lens"><path d="{lens}"/></clipPath>
  <clipPath id="edgel"><rect x="0" y="40" width="48" height="{H - 76}"/><rect x="{W - 48}" y="40" width="48" height="{H - 76}"/></clipPath>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  {''.join(clips)}
</defs>
<style>
  .blink{{animation:blink 1s steps(1,end) infinite}}
  @keyframes blink{{50%{{opacity:0}}}}
  .spin{{transform-origin:{cx}px {cy}px;animation:spin 14s linear infinite}}
  @keyframes spin{{to{{transform:rotate(360deg)}}}}
  .grainr{{animation:grain .45s steps(1,end) infinite}}
  @keyframes grain{{0%{{transform:translate(0,0)}}25%{{transform:translate(-37px,23px)}}50%{{transform:translate(19px,-41px)}}75%{{transform:translate(-53px,-7px)}}}}
  .sweep{{animation:sweep 5s linear infinite}}
  @keyframes sweep{{from{{transform:translateY(-60px)}}to{{transform:translateY({H}px)}}}}
  {''.join(css)}
</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="{BGC}"/>
  <g clip-path="url(#edgel)">{''.join(cascade)}</g>
  <ellipse cx="{cx}" cy="{cy}" rx="360" ry="230" fill="url(#aura)"/>
  <g class="jit">
    <g class="lid">
      {skin_svg}
      <g clip-path="url(#lens)">
        <path d="{lens}" fill="#0b0b0b"/>
        {scl_svg}
        <g class="gaze">
          <circle cx="{cx}" cy="{cy}" r="{Ri + 1}" fill="#020202"/>
          {iris_svg}
          <circle class="pupil" cx="{cx}" cy="{cy}" r="{Ri * 0.33:.1f}" fill="#000"/>
          <circle cx="{cx - Ri * 0.33:.1f}" cy="{cy - Ri * 0.36:.1f}" r="9" fill="#fff" opacity=".85" filter="url(#soft)"/>
          <circle cx="{cx - Ri * 0.33:.1f}" cy="{cy - Ri * 0.36:.1f}" r="3.5" fill="#fff"/>
          <circle cx="{cx + Ri * 0.22:.1f}" cy="{cy + Ri * 0.2:.1f}" r="2" fill="#fff" opacity=".7"/>
          <g class="spin"><circle cx="{cx}" cy="{cy}" r="{Ri + 9}" fill="none" stroke="{WH}" stroke-opacity=".45" stroke-dasharray="3 9"/></g>
          <path d="M{cx - Ri - 20} {cy}h12M{cx + Ri + 8} {cy}h12M{cx} {cy - Ri - 20}v12M{cx} {cy + Ri + 8}v12" stroke="{YE}" stroke-width="1.5"/>
        </g>
      </g>
      {edge_svg}
    </g>
    {''.join(conn_svg)}
    {''.join(nodes_svg)}
    {''.join(final_svg)}
  </g>
  <rect class="sweep" width="{W}" height="60" fill="#fff" opacity=".025"/>
  <rect width="{W}" height="{H}" fill="url(#grid)"/>

  <rect width="{W}" height="36" fill="{BAR}"/>
  <line x1="0" x2="{W}" y1="36" y2="36" stroke="#2a2a2a"/>
  <rect x="18" y="10" width="74" height="16" fill="{WH}"/>
  <text x="25" y="22" fill="#000" font-size="10" font-weight="700" letter-spacing="1">FEED 42-D</text>
  <text x="104" y="22" fill="{GR}" font-size="10" letter-spacing="2">OBSERVATION // PROFILE ANALYSIS</text>
  {''.join(counters)}
  <circle class="blink" cx="{W - 196}" cy="18" r="4" fill="{RD}"/>
  <text x="{W - 186}" y="22" fill="{WH}" font-size="10" letter-spacing="2">REC</text>
  <text x="{W - 150}" y="22" fill="{WH}" font-size="10">23:59:</text>
  {st_s10}
  {st_s1}
  <text x="{W - 90}" y="22" fill="{GR}" font-size="10" letter-spacing="2">CAM 07</text>

  <rect y="{H - 34}" width="{W}" height="34" fill="{BAR}"/>
  <line x1="0" x2="{W}" y1="{H - 34}" y2="{H - 34}" stroke="#2a2a2a"/>
  <text x="18" y="{H - 13}" fill="{GR}" font-size="10" letter-spacing="2">LOC</text>
  {redact}
  {''.join(log_svg)}
  <text x="{W - 150}" y="{H - 13}" fill="{GR}" font-size="10" letter-spacing="2">FRM 04</text>
  {st_f10}
  {st_f1}
  <text x="{W - 84}" y="{H - 13}" fill="{GR}" font-size="10" letter-spacing="2">· 25FPS</text>

  <rect class="grainr" x="-60" y="-60" width="{W + 120}" height="{H + 120}" fill="url(#grain)"/>
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
  <rect width="{W}" height="{H}" fill="url(#vig)"/>
  {''.join(tears)}
  <rect class="flash" width="{W}" height="{H}" fill="#fff"/>
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="13" fill="none" stroke="#2e2e2e" stroke-width="2"/>
</svg>
"""


def footer():
    W, H = 960, 90
    pts, x = [], 0
    while x <= W:
        mid = H / 2 - 6
        if x % 240 == 120:
            pts += [f"{x} {mid}", f"{x+8} {mid-26}", f"{x+16} {mid+22}", f"{x+24} {mid-8}", f"{x+30} {mid}"]
            x += 30
        else:
            pts.append(f"{x} {mid}")
            x += 10
    d = "M" + " L".join(pts)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{MONO}">
<defs>
  <linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset=".85" stop-color="{GREEN}"/><stop offset="1" stop-color="#fff"/></linearGradient>
  <mask id="m"><rect x="-300" width="300" height="{H}" fill="url(#fade)"><animate attributeName="x" from="-300" to="{W}" dur="3.2s" repeatCount="indefinite"/></rect></mask>
  <filter id="glow"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<path d="{d}" fill="none" stroke="{GREEN}" stroke-opacity=".12" stroke-width="1.5"/>
<path d="{d}" fill="none" stroke="{GREEN}" stroke-width="2" mask="url(#m)" filter="url(#glow)"/>
<text x="{W/2}" y="{H-8}" text-anchor="middle" font-size="12" fill="{DIM}" letter-spacing="3">[ CONNECTION CLOSED · STAY CURIOUS · HACK LEGALLY ]</text>
</svg>
"""


ARSENAL = [
    ("languages", GREEN, [
        ("Rust", ["fast, memory-safe offensive tooling", "FFI with C & raw syscalls", "CLI tools with clap / tokio"]),
        ("C", ["memory corruption & UB from the inside", "PoCs and small exploits", "ELF internals & Linux syscalls"]),
        ("Python", ["exploit scripts with pwntools", "recon & parsing automation", "quick decoders for crypto challs"]),
        ("x86-64 ASM", ["read disassembly fluently", "position-independent shellcode", "calling conventions & stack frames"]),
        ("Bash", ["one-liners & pipelines", "automated enum scripts", "Linux privesc enumeration"])]),
    ("recon", CYAN, [
        ("Nmap", ["full TCP/UDP port scans", "service & version detection", "NSE scripts for enumeration"]),
        ("Wireshark", ["follow TCP/HTTP streams", "extract files & creds from pcaps", "custom display filters"]),
        ("Burp Suite", ["intercept & tamper requests", "Repeater / Intruder fuzzing", "hunt IDOR, SQLi, XSS"]),
        ("ffuf", ["directory & vhost bruteforce", "parameter fuzzing", "filter noise by size / status"]),
        ("Scapy", ["craft custom packets", "sniff & dissect traffic", "script network challenges"])]),
    ("exploit", PINK, [
        ("Metasploit", ["search & run modules", "handle meterpreter sessions", "payloads with msfvenom"]),
        ("pwntools", ["local / remote exploit templates", "ROP chains & libc leaks", "format string exploitation"]),
        ("pwndbg", ["inspect heap & stack", "trace crashes to the root cause", "find offsets with cyclic"]),
        ("ROPgadget", ["find gadgets in any binary", "ROP chains to bypass NX", "ret2libc / ret2syscall"]),
        ("one_gadget", ["find execve gadgets in libc", "one-shot shell after a leak", "satisfy gadget constraints"])]),
    ("reverse", "#b388ff", [
        ("Ghidra", ["decompile & rename functions", "recover structs & types", "solve crackmes"]),
        ("IDA Pro", ["static analysis of PE / ELF", "xrefs & graph view", "spot crypto constants"]),
        ("Binary Ninja", ["read logic fast with HLIL", "scripting with the Python API", "patch binaries"]),
        ("radare2", ["CLI disassembly & analysis", "patch jumps in place", "debug with r2 -d"]),
        ("x64dbg", ["debug Windows binaries", "bypass anti-debug checks", "dump unpacked code"]),
        ("Frida", ["hook functions at runtime", "trace API calls", "bypass checks in apps"]),
        ("angr", ["symbolic execution", "auto-solve crackmes", "find paths to a target address"])]),
    ("malware", "#ff9e3d", [
        ("YARA", ["write detection rules", "hunt samples by strings / bytes", "triage malware families"]),
        ("Volatility", ["analyze RAM dumps", "spot injected code with malfind", "extract processes & artifacts"]),
        ("Sysinternals", ["Procmon to watch behavior", "Autoruns to find persistence", "Process Explorer triage"]),
        ("CyberChef", ["peel base64 / xor layers", "deobfuscate payloads", "build reusable recipes"]),
        ("Hashcat", ["crack hashes with wordlists & rules", "identify hash types", "mask attacks"])]),
    ("lab", "#ffe66d", [
        ("Kali Linux", ["daily driver for labs", "full offensive toolchain", "custom setup & scripts"]),
        ("Root-Me", ["app-system & cracking challs", "network & forensic challs", "climbing the ranking"]),
        ("Docker", ["isolated CTF environments", "reproduce challenge setups", "spin up vulnerable labs"]),
        ("QEMU", ["emulate ARM / MIPS binaries", "kernel debugging with gdb", "run firmware images"])]),
]


LOGOS = {
    "Rust": "rust", "C": "c", "Python": "python", "x86-64 ASM": "intel", "Bash": "gnubash",
    "Nmap": "gitbook", "Wireshark": "wireshark", "Burp Suite": "burpsuite", "ffuf": "go", "Scapy": "python",
    "Metasploit": "metasploit", "pwntools": "python", "pwndbg": "gnu", "ROPgadget": "databricks", "one_gadget": "ruby",
    "Ghidra": "ghidra", "IDA Pro": "hexo", "Binary Ninja": "ninja", "radare2": "r", "x64dbg": "windows",
    "Frida": "frida", "angr": "python",
    "YARA": "virustotal", "Volatility": "python", "Sysinternals": "windows", "CyberChef": "codechef", "Hashcat": "hackaday",
    "Kali Linux": "kalilinux", "Root-Me": "hackthebox", "Docker": "docker", "QEMU": "qemu",
}
def slug(n):
    return "".join(c if c.isalnum() else "-" for c in n.lower()).strip("-")


def category_panel(cat, col, tools):
    W = 960
    cw, ch, gx, gy, x0, y0 = 438, 118, 24, 18, 30, 30
    rows = (len(tools) + 1) // 2
    H = y0 + rows * (ch + gy) + 12
    cards = []
    for i, (n, sk) in enumerate(tools):
        x = x0 + (i % 2) * (cw + gx)
        y = y0 + (i // 2) * (ch + gy)
        lines = "".join(
            f'<text x="{x+22}" y="{y+62+j*20}" font-size="13"><tspan fill="{col}" font-weight="700">&gt; </tspan><tspan fill="{FG}">{esc(s)}</tspan></text>'
            for j, s in enumerate(sk))
        cards.append(
            f'<g class="card" style="animation-delay:{i*0.07:.2f}s">'
            f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="10" fill="#0d1117" stroke="{col}" stroke-opacity=".35"/>'
            f'<rect class="edge" style="animation-delay:{i*0.4:.1f}s" x="{x}" y="{y}" width="{cw}" height="{ch}" rx="10" fill="none" stroke="{col}" stroke-width="1.5"/>'
            f'<rect x="{x}" y="{y+14}" width="3" height="26" rx="1.5" fill="{col}"/>'
            f'<text x="{x+22}" y="{y+34}" fill="{col}" font-size="19" font-weight="800" filter="url(#glow)">{esc(n)}</text>'
            f'<text x="{x+cw-18}" y="{y+33}" text-anchor="end" fill="{DIM}" font-size="11" letter-spacing="2">{i+1:02}/{len(tools):02}</text>'
            f'{lines}</g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{MONO}" xml:space="preserve" style="white-space:pre">
<defs>
  <filter id="glow" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".25"/></pattern>
  <linearGradient id="beam" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity="0"/><stop offset="1" stop-color="{col}" stop-opacity=".18"/></linearGradient>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath>
</defs>
<style>
  .card{{animation:in .45s cubic-bezier(.2,.8,.2,1) both}}
  @keyframes in{{0%{{opacity:0;transform:translateY(10px)}}40%{{opacity:1}}55%{{opacity:.35}}70%,100%{{opacity:1;transform:none}}}}
  .edge{{opacity:0;animation:edge 3.2s ease-in-out infinite}}
  @keyframes edge{{0%,100%{{opacity:0}}50%{{opacity:.9}}}}
  .beam{{animation:beam 4s linear infinite}}
  @keyframes beam{{from{{transform:translateY(-90px)}}to{{transform:translateY({H}px)}}}}
</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  {''.join(cards)}
  <rect class="beam" width="{W}" height="90" fill="url(#beam)"/>
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{col}" stroke-opacity=".4"/>
</svg>
"""


def write_panels():
    d = OUT / "arsenal"
    d.mkdir(exist_ok=True)
    for cat, col, ts in ARSENAL:
        (d / f"{slug(cat)}.svg").write_text(category_panel(cat, col, ts), encoding="utf-8")
    print("wrote", len(ARSENAL), "panels")


def readme_arsenal():
    out = ["### `> arsenal`", "", "<sub><code>// click a category to inspect it</code></sub>", ""]
    for cat, col, ts in ARSENAL:
        badges = " ".join(
            f'<picture><img src="https://img.shields.io/badge/'
            f'{n.replace("-", "--").replace("_", "__").replace(" ", "_")}-0a0e14?style=for-the-badge&logo={LOGOS[n]}&logoColor={col.lstrip("#")}" alt="{esc(n)}"/></picture>'
            for n, _ in ts)
        out += [f'<details><summary><code>// {esc(cat)}</code>&nbsp; {badges}</summary>', "",
                f'<img src="assets/arsenal/{slug(cat)}.svg" width="100%" alt="{esc(cat)}"/>', "", "</details>", ""]
    return "\n".join(out) + "\n"


def update_readme():
    p = Path(__file__).parent / "README.md"
    s = p.read_text(encoding="utf-8")
    a, b = s.index("### `> arsenal`"), s.index('<img src="assets/footer.svg')
    p.write_text(s[:a] + readme_arsenal() + "\n" + s[b:], encoding="utf-8")


for name, fn in [("eye", eye), ("footer", footer)]:
    (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
    print("wrote", OUT / f"{name}.svg")

write_panels()
update_readme()
