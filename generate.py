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
FONT = {
    "4": ["██╗  ██╗", "██║  ██║", "███████║", "╚════██║", "     ██║", "     ╚═╝"],
    "2": ["██████╗ ", "╚════██╗", " █████╔╝", "██╔═══╝ ", "███████╗", "╚══════╝"],
    "D": ["██████╗ ", "██╔══██╗", "██║  ██║", "██║  ██║", "██████╔╝", "╚═════╝ "],
    "E": ["███████╗", "██╔════╝", "█████╗  ", "██╔══╝  ", "███████╗", "╚══════╝"],
    "S": ["███████╗", "██╔════╝", "███████╗", "╚════██║", "███████║", "╚══════╝"],
    "T": ["████████╗", "╚══██╔══╝", "   ██║   ", "   ██║   ", "   ██║   ", "   ╚═╝   "],
    "I": ["██╗", "██║", "██║", "██║", "██║", "╚═╝"],
    "N": ["███╗   ██╗", "████╗  ██║", "██╔██╗ ██║", "██║╚██╗██║", "██║ ╚████║", "╚═╝  ╚═══╝"],
}


def ascii_rows(word):
    rows = [""] * 6
    for i, c in enumerate(word):
        g = FONT[c]
        w = max(map(len, g))
        for r in range(6):
            rows[r] += g[r].ljust(w) + (" " if i < len(word) - 1 else "")
    return rows


def logo_paths(rows, cw, chh, t):
    blocks, shadow = [], []
    for r, row in enumerate(rows):
        y = r * chh
        c = 0
        while c < len(row):
            if row[c] == "█":
                s = c
                while c < len(row) and row[c] == "█":
                    c += 1
                blocks.append(f"M{s*cw} {y}h{(c-s)*cw}v{chh}h-{(c-s)*cw}z")
                continue
            ch = row[c]
            x = c * cw
            mx, my = x + cw / 2, y + chh / 2
            hl = f"M{x} {my-t/2:g}h{mx-x+t/2:g}v{t}h-{mx-x+t/2:g}z"
            hr = f"M{mx-t/2:g} {my-t/2:g}h{x+cw-mx+t/2:g}v{t}h-{x+cw-mx+t/2:g}z"
            vt = f"M{mx-t/2:g} {y}h{t}v{chh/2+t/2:g}h-{t}z"
            vb = f"M{mx-t/2:g} {my-t/2:g}h{t}v{chh/2+t/2:g}h-{t}z"
            shadow += {
                "═": [f"M{x} {my-t/2:g}h{cw}v{t}h-{cw}z"],
                "║": [f"M{mx-t/2:g} {y}h{t}v{chh}h-{t}z"],
                "╗": [hl, vb], "╔": [hr, vb], "╚": [hr, vt], "╝": [hl, vt],
            }.get(ch, [])
            c += 1
    return "".join(blocks), "".join(shadow)
def banner():
    W, H = 960, 360
    cw, chh = 12, 20
    rows = ascii_rows("42DESTIN")
    lw, lh = len(rows[0]) * cw, 6 * chh
    ox, oy = (W - lw) // 2, 92
    blk, shd = logo_paths(rows, cw, chh, 2.6)
    glyphs = "0123456789ABCDEF<>/\\{}[]#$%&*+=|;:"
    rain = []
    for i, x in enumerate(range(14, W, 23)):
        n = random.randint(10, 18)
        dur = random.uniform(5, 13)
        tsp = "".join(
            f'<tspan x="{x}" dy="17"{" fill=\"#e6fff4\"" if k == n - 1 else ""}>'
            f"{esc(random.choice(glyphs))}</tspan>" for k in range(n))
        rain.append(
            f'<text class="drop" style="animation-duration:{dur:.2f}s;animation-delay:-{random.uniform(0, dur):.2f}s;'
            f'opacity:{random.uniform(.12, .38):.2f}">{tsp}</text>')

    sub = "BINARY EXPLOITATION // MALWARE RESEARCH // RUST // ROOT-ME"
    scw = 10
    sw = len(sub) * scw
    sx, sy = (W - sw) // 2, 262

    hexs = " ".join(f"{random.randint(0, 255):02X}" for _ in range(60))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{MONO}">
<defs>
  <linearGradient id="g" x1="0" x2="1" y1="0" y2="0" spreadMethod="reflect">
    <stop offset="0" stop-color="{GREEN}"/><stop offset=".5" stop-color="{CYAN}"/><stop offset="1" stop-color="#b388ff"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="0 0;1 0;0 0" dur="8s" repeatCount="indefinite"/>
  </linearGradient>
  <radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}" stop-opacity=".95"/></radialGradient>
  <linearGradient id="beam" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset=".9" stop-color="{GREEN}" stop-opacity=".18"/><stop offset="1" stop-color="{GREEN}" stop-opacity=".6"/></linearGradient>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".35"/></pattern>
  <filter id="glow" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="16"/></clipPath>
  <clipPath id="band"><rect x="40" y="{sy-22}" width="{W-80}" height="34"/></clipPath>
  <clipPath id="t1"><rect y="18" width="{lw}" height="14"/></clipPath>
  <clipPath id="t2"><rect y="58" width="{lw}" height="9"/></clipPath>
  <clipPath id="t3"><rect y="88" width="{lw}" height="16"/></clipPath>
  <path id="blk" d="{blk}"/>
  <path id="shd" d="{shd}"/>
</defs>
<style>
  .drop{{fill:{GREEN};font-size:14px;animation:fall linear infinite}}
  @keyframes fall{{from{{transform:translateY(-330px)}}to{{transform:translateY({H}px)}}}}
  .on{{animation:on 2.4s ease-out both}}
  @keyframes on{{0%{{opacity:0}}8%{{opacity:1}}11%{{opacity:.1}}16%{{opacity:1}}19%{{opacity:.3}}24%,100%{{opacity:1}}}}
  .ab1,.ab2{{opacity:0;mix-blend-mode:screen}}
  .ab1{{animation:ab1 6s 2.4s infinite}} .ab2{{animation:ab2 6s 2.4s infinite}}
  @keyframes ab1{{0%,84%,100%{{opacity:0;transform:none}}85%{{opacity:.9;transform:translate(-7px,-1px)}}87%{{transform:translate(3px,1px)}}89%{{opacity:.9;transform:translate(-2px,0)}}90%{{opacity:0}}94%{{opacity:.8;transform:translate(-9px,0)}}95%{{opacity:0;transform:none}}}}
  @keyframes ab2{{0%,84%,100%{{opacity:0;transform:none}}85%{{opacity:.9;transform:translate(7px,1px)}}87%{{transform:translate(-3px,-1px)}}89%{{opacity:.9;transform:translate(2px,0)}}90%{{opacity:0}}94%{{opacity:.8;transform:translate(9px,0)}}95%{{opacity:0;transform:none}}}}
  .tear{{animation:tear 6s 2.4s infinite;opacity:0}}
  .tear.b{{animation-delay:2.55s}} .tear.c{{animation-delay:2.7s}}
  @keyframes tear{{0%,85%,100%{{opacity:0;transform:none}}86%{{opacity:1;transform:translateX(18px)}}88%{{transform:translateX(-12px)}}90%{{opacity:1;transform:translateX(6px)}}91%{{opacity:0}}}}
  .beam{{animation:beam 5s linear infinite}}
  @keyframes beam{{from{{transform:translateY(-120px)}}to{{transform:translateY({H}px)}}}}
  .typer{{animation:type 3s 1.6s steps({len(sub)},end) both}}
  @keyframes type{{from{{transform:translateX(0)}}to{{transform:translateX({sw}px)}}}}
  .blink{{animation:blink 1s steps(1,end) infinite}}
  @keyframes blink{{50%{{opacity:0}}}}
  .live{{animation:live 1.6s ease-in-out infinite}}
  @keyframes live{{50%{{opacity:.25}}}}
  .hex{{animation:hex 30s linear infinite}}
  @keyframes hex{{to{{transform:translateX(-900px)}}}}
  .corner{{animation:corner 3s ease-in-out infinite}}
  @keyframes corner{{50%{{opacity:.35}}}}
</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <g>{''.join(rain)}</g>
  <rect width="{W}" height="{H}" fill="url(#vig)"/>
  <rect class="beam" width="{W}" height="120" fill="url(#beam)" opacity=".5"/>
  <g font-size="12" fill="{DIM}">
    <text x="28" y="34" letter-spacing="2">[ SYS://42DESTIN ]  <tspan fill="{GREEN}">SECURE_SHELL</tspan></text>
    <circle class="live" cx="{W-104}" cy="30" r="4" fill="{PINK}"/>
    <text x="{W-94}" y="34" fill="{FG}" letter-spacing="2">LIVE</text>
    <text x="{W-54}" y="34" fill="{DIM}">0x2A</text>
  </g>
  <g class="corner" stroke="{GREEN}" stroke-width="2" fill="none" opacity=".8">
    <path d="M{ox-26} {oy+4}v-24h24M{ox+lw+26} {oy+4}v-24h-24M{ox-26} {oy+lh-4}v24h24M{ox+lw+26} {oy+lh-4}v24h-24"/>
  </g>
  <g transform="translate({ox} {oy})">
    <g class="on">
      <use href="#shd" xlink:href="#shd" fill="#1d7a5c"/>
      <use href="#blk" xlink:href="#blk" fill="url(#g)" filter="url(#glow)"/>
    </g>
    <use class="ab1" href="#blk" xlink:href="#blk" fill="{PINK}"/>
    <use class="ab2" href="#blk" xlink:href="#blk" fill="{CYAN}"/>
    <g clip-path="url(#t1)"><g class="tear"><rect y="18" width="{lw}" height="14" fill="{BG}"/><use href="#blk" xlink:href="#blk" fill="url(#g)"/></g></g>
    <g clip-path="url(#t2)"><g class="tear b"><rect y="58" width="{lw}" height="9" fill="{BG}"/><use href="#blk" xlink:href="#blk" fill="{PINK}"/></g></g>
    <g clip-path="url(#t3)"><g class="tear c"><rect y="88" width="{lw}" height="16" fill="{BG}"/><use href="#blk" xlink:href="#blk" fill="{CYAN}"/></g></g>
  </g>
  <rect x="40" y="{sy-22}" width="{W-80}" height="34" fill="#0d1117" opacity=".92"/>
  <line x1="40" x2="{W-40}" y1="{sy-22}" y2="{sy-22}" stroke="{GREEN}" stroke-opacity=".25"/>
  <line x1="40" x2="{W-40}" y1="{sy+12}" y2="{sy+12}" stroke="{GREEN}" stroke-opacity=".25"/>
  <text x="{sx}" y="{sy}" font-size="16" fill="{FG}" textLength="{sw}" lengthAdjust="spacing">{esc(sub)}</text>
  <g clip-path="url(#band)"><g class="typer">
    <rect x="{sx}" y="{sy-20}" width="{sw+12}" height="30" fill="#0d1117"/>
    <rect class="blink" x="{sx+1}" y="{sy-15}" width="9" height="19" fill="{GREEN}"/>
  </g></g>
  <g font-size="11" fill="{GREEN}" opacity=".35"><text class="hex" x="28" y="{H-24}">{hexs} {hexs}</text></g>
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="none" stroke="{GREEN}" stroke-opacity=".35"/>
</svg>
"""
def terminal():
    W = 960
    CW, LH, X0, Y0 = 9, 25, 30, 82
    els, css = [], []
    n_id = [0]

    def nid():
        n_id[0] += 1
        return f"e{n_id[0]}"

    def txt(x, y, s, fill, extra=""):
        x += (len(s) - len(s.lstrip())) * CW
        s = s.strip()
        return (f'<text x="{x}" y="{y}" fill="{fill}" textLength="{len(s)*CW}" '
                f'lengthAdjust="spacing"{extra}>{esc(s)}</text>')

    events = []

    t = 0.6
    line = 0

    def y_of(l):
        return Y0 + l * LH

    def appear(t0, inner):
        i = nid()
        events.append(("appear", i, t0))
        els.append(f'<g class="{i}">{inner}</g>')

    def prompt(l):
        y = y_of(l)
        parts = [("42destin", GREEN), ("@", DIM), ("sec", CYAN), (":~$ ", FG)]
        x, out = X0, []
        for s, c in parts:
            out.append(txt(x, y, s, c, ' font-weight="700"' if c != DIM else ""))
            x += len(s) * CW
        return "".join(out), x

    def command(l, cmd, t0, speed=0.07):
        p, x = prompt(l)
        y = y_of(l)
        appear(t0, p)
        n = len(cmd)
        tstart = t0 + 0.5
        dur = n * speed
        i = nid()
        events.append(("type", i, tstart, n, dur))
        c = nid()
        events.append(("window", c, t0, tstart + dur + 0.35))
        els.append(txt(x, y, cmd, "#ffffff"))
        els.append(f'<g class="{i}"><rect x="{x}" y="{y-18}" width="{n*CW+CW}" height="{LH}" fill="{BG}"/>'
                   f'<g class="{c}"><rect class="blink" x="{x+1}" y="{y-15}" width="{CW}" height="19" fill="{GREEN}"/></g></g>')
        return tstart + dur + 0.45
    t = command(line, "./connect --target 42destin --stealth", t); line += 1
    for label, delay in [("handshake", 0.25), ("bypassing firewall", 0.45), ("decrypting profile", 0.45)]:
        dots = "." * (26 - len(label))
        y = y_of(line)
        appear(t, txt(X0, y, "[*] ", CYAN) + txt(X0 + 4 * CW, y, f"{label} {dots} ", DIM))
        appear(t + delay, txt(X0 + (4 + len(label) + len(dots) + 2) * CW, y, "OK", GREEN, ' font-weight="700"'))
        t += delay + 0.15
        line += 1
    t += 0.3
    t = command(line, "whoami", t); line += 1
    y = y_of(line)
    appear(t, txt(X0, y, "student", FG) + txt(X0 + 8 * CW, y, "//", PINK)
           + txt(X0 + 11 * CW, y, "security researcher", FG) + txt(X0 + 31 * CW, y, "//", PINK)
           + txt(X0 + 34 * CW, y, "SSBU top terry main", FG))
    line += 1
    t += 0.5
    t = command(line, "cat skills.txt", t); line += 1
    skills = [("binary exploitation", 92, GREEN), ("reverse engineering", 88, CYAN),
              ("malware analysis", 86, "#b388ff"), ("shellcoding x86-64", 81, "#ff9e3d"),
              ("kernel exploitation", 67, PINK), ("privilege escalation", 83, "#ffe66d")]
    bx, bw = X0 + 24 * CW, 300
    for name, pct, col in skills:
        y = y_of(line)
        f = nid()
        events.append(("bar", f, t + 0.1, pct / 100))
        appear(t, txt(X0, y, "▸ ", col) + txt(X0 + 2 * CW, y, name, FG)
               + f'<rect x="{bx}" y="{y-12}" width="{bw}" height="12" rx="2" fill="#161b22" stroke="#30363d"/>'
               + f'<g transform="translate({bx} {y-12})"><rect class="{f}" width="{bw}" height="12" rx="2" fill="{col}"/></g>'
               + txt(bx + bw + 14, y, f"{pct:>3}%", col))
        t += 0.28
        line += 1
    t += 0.5
    t = command(line, "./pwn --target=future", t); line += 1
    y = y_of(line)
    pw = 540
    f = nid()
    events.append(("bar", f, t + 0.1, 1.0, 2.2))
    appear(t, txt(X0, y, "[~] ", "#ff9e3d") + txt(X0 + 4 * CW, y, "injecting payload", DIM)
           + f'<rect x="{X0+23*CW}" y="{y-12}" width="{pw}" height="12" fill="#161b22" stroke="#30363d"/>'
           + f'<g transform="translate({X0+23*CW} {y-12})"><rect class="{f}" width="{pw}" height="12" fill="url(#stripe)"/></g>')
    for k in range(11):
        c = nid()
        t0 = t + 0.1 + 2.2 * k / 10
        t1 = t + 0.1 + 2.2 * (k + 1) / 10 if k < 10 else None
        events.append(("window", c, t0, t1))
        els.append(f'<g class="{c}">{txt(X0 + 23 * CW + pw + 14, y, f"{k*10:>3}%", "#ff9e3d")}</g>')
    t += 2.6
    line += 1
    y = y_of(line)
    g = nid()
    events.append(("appear", g, t))
    els.append(f'<g class="{g}"><g class="granted">{txt(X0, y, "[+] ", GREEN, " font-weight=\"700\"")}'
               f'{txt(X0 + 4 * CW, y, "ACCESS GRANTED", GREEN, " font-weight=\"700\" filter=\"url(#glow)\"")}</g>'
               f'{txt(X0 + 19 * CW, y, "welcome to my github ;)", DIM)}'
               f'<rect class="blink" x="{X0 + 43 * CW + 2}" y="{y-15}" width="{CW}" height="19" fill="{GREEN}"/></g>')
    line += 1

    T = t + 5.5
    H = Y0 + line * LH + 6

    def p(x):
        return f"{min(100, max(0, x / T * 100)):.3f}%"

    for ev in events:
        kind, i = ev[0], ev[1]
        if kind == "appear":
            css.append(f".{i}{{animation:{i} {T:.2f}s step-end infinite}}"
                       f"@keyframes {i}{{0%{{opacity:0}}{p(ev[2])}{{opacity:1}}100%{{opacity:1}}}}")
        elif kind == "window":
            end = f"{p(ev[3])}{{opacity:0}}" if ev[3] else ""
            css.append(f".{i}{{animation:{i} {T:.2f}s step-end infinite}}"
                       f"@keyframes {i}{{0%{{opacity:0}}{p(ev[2])}{{opacity:1}}{end}100%{{opacity:{0 if ev[3] else 1}}}}}")
        elif kind == "type":
            _, _, t0, n, d = ev
            css.append(f".{i}{{animation:{i} {T:.2f}s linear infinite}}"
                       f"@keyframes {i}{{0%{{transform:translateX(0)}}{p(t0)}{{transform:translateX(0);animation-timing-function:steps({n},end)}}"
                       f"{p(t0+d)}{{transform:translateX({n*CW}px)}}100%{{transform:translateX({n*CW}px)}}}}")
        elif kind == "bar":
            t0, s = ev[2], ev[3]
            d = ev[4] if len(ev) > 4 else 0.9
            css.append(f".{i}{{animation:{i} {T:.2f}s linear infinite}}"
                       f"@keyframes {i}{{0%{{transform:scaleX(0)}}{p(t0)}{{transform:scaleX(0);animation-timing-function:cubic-bezier(.2,.8,.2,1)}}"
                       f"{p(t0+d)}{{transform:scaleX({s})}}100%{{transform:scaleX({s})}}}}")

    css.append(f".screen{{animation:screen {T:.2f}s linear infinite}}"
               f"@keyframes screen{{0%{{opacity:1}}{p(T-0.9)}{{opacity:1}}{p(T-0.2)}{{opacity:0}}100%{{opacity:0}}}}")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{MONO}" font-size="15" xml:space="preserve" style="white-space:pre">
<defs>
  <pattern id="stripe" width="16" height="12" patternUnits="userSpaceOnUse" patternTransform="skewX(-30)">
    <rect width="16" height="12" fill="#ff9e3d"/><rect width="8" height="12" fill="#ffb86b"/>
    <animateTransform attributeName="patternTransform" type="translate" from="0 0" to="16 0" dur=".6s" repeatCount="indefinite" additive="sum"/>
  </pattern>
  <filter id="glow" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".25"/></pattern>
  <clipPath id="win"><rect width="{W}" height="{H}" rx="14"/></clipPath>
</defs>
<style>
  .blink{{animation:blink 1s steps(1,end) infinite}}
  @keyframes blink{{50%{{opacity:0}}}}
  .granted{{animation:gr 2.5s infinite}}
  @keyframes gr{{0%,90%,100%{{opacity:1;transform:none}}92%{{opacity:.3;transform:translateX(3px)}}94%{{opacity:1;transform:translateX(-2px)}}96%{{opacity:.5;transform:none}}}}
  {''.join(css)}
</style>
<g clip-path="url(#win)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="40" fill="#161b22"/>
  <circle cx="24" cy="20" r="6.5" fill="#ff5f57"/><circle cx="46" cy="20" r="6.5" fill="#febc2e"/><circle cx="68" cy="20" r="6.5" fill="#28c840"/>
  <text x="{W/2}" y="25" text-anchor="middle" fill="{DIM}" font-size="13">42destin@sec: ~ — zsh — 120×40</text>
  <g class="screen">{''.join(els)}</g>
  <rect y="40" width="{W}" height="{H-40}" fill="url(#scan)"/>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="#30363d"/>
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


def arsenal():
    W, H = 960, 560
    CW = 8.4
    cx0, chip_w, chip_h, gap, row_h, gy0 = 150, 106, 26, 7, 36, 92
    D, BOOT = 2.6, 3.2
    tools = [(cat, col, n, sk) for cat, col, ts in ARSENAL for n, sk in ts]
    N = len(tools)
    T = N * D
    els, css = [], []

    def p(t):
        return f"{min(100, max(0, t / T * 100)):.3f}%"

    def window(cls, a, b):
        css.append(f".{cls}{{animation:{cls} {T:.1f}s step-end {BOOT}s infinite both}}"
                   f"@keyframes {cls}{{0%{{opacity:0}}{p(a)}{{opacity:1}}{p(b)}{{opacity:0}}100%{{opacity:0}}}}")

    def typed(cls, a, n, d):
        w = n * CW
        css.append(f".{cls}{{animation:{cls} {T:.1f}s linear {BOOT}s infinite both}}"
                   f"@keyframes {cls}{{0%{{transform:translateX(0)}}{p(a)}{{transform:translateX(0);animation-timing-function:steps({n},end)}}"
                   f"{p(a+d)}{{transform:translateX({w:.1f}px)}}100%{{transform:translateX({w:.1f}px)}}}}")

    chip_pos = {}
    k = 0
    for r, (cat, col, ts) in enumerate(ARSENAL):
        y = gy0 + r * row_h
        els.append(f'<g class="boot" style="animation-delay:{0.15 + r*0.12:.2f}s">'
                   f'<text x="40" y="{y+17}" fill="{col}" font-size="12" letter-spacing="1">{esc("// " + cat)}</text></g>')
        for c, (n, _) in enumerate(ts):
            x = cx0 + c * (chip_w + gap)
            chip_pos[n] = (x, y)
            els.append(f'<g class="boot" style="animation-delay:{0.4 + k*0.07:.2f}s">'
                       f'<rect x="{x}" y="{y}" width="{chip_w}" height="{chip_h}" rx="5" fill="#0d1117" stroke="{col}" stroke-opacity=".45"/>'
                       f'<text x="{x+chip_w/2}" y="{y+17}" text-anchor="middle" fill="{col}" font-size="12" font-weight="700">{esc(n)}</text></g>')
            k += 1

    for i, (cat, col, n, sk) in enumerate(tools):
        a, b = i * D, (i + 1) * D
        x, y = chip_pos[n]
        hl = f"h{i}"
        window(hl, a, b)
        els.append(f'<g class="{hl}"><rect x="{x-3}" y="{y-3}" width="{chip_w+6}" height="{chip_h+6}" rx="7" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-width="2" filter="url(#glow)"/>'
                   f'<text x="{x+chip_w/2}" y="{y+17}" text-anchor="middle" fill="#ffffff" font-size="12" font-weight="700">{esc(n)}</text></g>')

    py = gy0 + len(ARSENAL) * row_h + 22
    els.append(f'<g class="boot" style="animation-delay:2.6s">'
               f'<rect x="30" y="{py}" width="{W-60}" height="{H-py-30}" rx="10" fill="#0d1117" stroke="#30363d"/>'
               f'<text x="52" y="{py+28}" fill="{DIM}" font-size="12" letter-spacing="2">INSPECTING MODULE</text>'
               f'<line x1="52" x2="{W-52}" y1="{py+40}" y2="{py+40}" stroke="#30363d"/></g>')

    for i, (cat, col, n, sk) in enumerate(tools):
        a = i * D
        g = f"w{i}"
        window(g, a, a + D)
        inner = [f'<text x="{W-52}" y="{py+28}" text-anchor="end" fill="{DIM}" font-size="12" letter-spacing="2">[{i+1:02}/{N}]</text>',
                 f'<text x="52" y="{py+108}" fill="{col}" font-size="36" font-weight="800" filter="url(#glow)">{esc(n)}</text>',
                 f'<text x="54" y="{py+138}" fill="{DIM}" font-size="12" letter-spacing="2">{esc("// " + cat)}</text>']
        for j, s in enumerate(sk):
            ly = py + 82 + j * 34
            lx = 430
            t0, n_ch = a + 0.25 + j * 0.55, len(s)
            ov = f"o{i}_{j}"
            typed(ov, t0, n_ch, n_ch * 0.012 + 0.25)
            inner.append(f'<text x="{lx}" y="{ly}" fill="{col}" font-size="14" font-weight="700">&gt;</text>'
                         f'<text x="{lx+20}" y="{ly}" fill="{FG}" font-size="14" textLength="{n_ch*CW:.1f}" lengthAdjust="spacing">{esc(s)}</text>'
                         f'<g clip-path="url(#panel)"><g class="{ov}"><rect x="{lx+18}" y="{ly-16}" width="{n_ch*CW+14:.1f}" height="22" fill="#0d1117"/>'
                         + (f'<rect class="blink" x="{lx+19}" y="{ly-13}" width="8" height="16" fill="{col}"/>' if j == len(sk) - 1 else '')
                         + '</g></g>')
        inner.append(f'<rect x="52" y="{py+176}" width="{W-104}" height="3" fill="#161b22"/>'
                     f'<rect class="tick{i}" x="52" y="{py+176}" width="{W-104}" height="3" fill="{col}"/>')
        css.append(f".tick{i}{{transform-box:fill-box;transform-origin:left;animation:tick{i} {T:.1f}s linear {BOOT}s infinite both}}"
                   f"@keyframes tick{i}{{0%{{transform:scaleX(0)}}{p(a)}{{transform:scaleX(0)}}{p(a+D)}{{transform:scaleX(1)}}100%{{transform:scaleX(1)}}}}")
        els.append(f'<g class="{g}">{"".join(inner)}</g>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{MONO}" xml:space="preserve" style="white-space:pre">
<defs>
  <filter id="glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".25"/></pattern>
  <linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset="1" stop-color="{GREEN}" stop-opacity=".35"/></linearGradient>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  <clipPath id="panel"><rect x="31" y="{py}" width="{W-62}" height="{H-py-30}"/></clipPath>
</defs>
<style>
  .boot{{animation:boot .5s ease-out both}}
  @keyframes boot{{0%{{opacity:0;transform:translateY(6px)}}30%{{opacity:1}}45%{{opacity:.2}}60%,100%{{opacity:1;transform:none}}}}
  .sweep{{animation:sweep 2.4s ease-in-out .2s both}}
  @keyframes sweep{{from{{transform:translateX(-200px)}}to{{transform:translateX({W}px)}}}}
  .blink{{animation:blink 1s steps(1,end) infinite}}
  @keyframes blink{{50%{{opacity:0}}}}
  {''.join(css)}
</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="44" fill="#161b22"/>
  <text x="28" y="28" fill="{GREEN}" font-size="14" font-weight="700">&gt; arsenal</text>
  <text x="128" y="28" fill="{DIM}" font-size="13">--load-all --verbose</text>
  <circle class="blink" cx="{W-118}" cy="23" r="4" fill="{GREEN}"/>
  <text x="{W-106}" y="28" fill="{FG}" font-size="12" letter-spacing="2">{N} MODULES</text>
  {''.join(els)}
  <rect class="sweep" x="0" y="44" width="200" height="{H-44}" fill="url(#beam)"/>
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="#30363d"/>
</svg>
"""


for name, fn in [("banner", banner), ("terminal-v3", terminal), ("footer", footer), ("arsenal", arsenal)]:
    (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
    print("wrote", OUT / f"{name}.svg")
