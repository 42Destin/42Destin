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
    W, H = 1200, 500
    CW, RH, FS = 7.2, 12.0, 12
    cx, cy = 600, 236
    cols, rows = 84, 19
    ew, eh = cols * CW, rows * RH
    ox, oy = cx - ew / 2, cy - eh / 2
    hh = rows / 2 - 0.5
    rnd = random.Random(7)
    T = 12.0

    def row_text(x, y, s, fill, extra=""):
        lead = len(s) - len(s.lstrip())
        body = s.strip()
        if not body:
            return ""
        return (f'<text x="{x + lead*CW:.1f}" y="{y:.1f}" fill="{fill}" textLength="{len(body)*CW:.1f}" '
                f'lengthAdjust="spacing"{extra}>{esc(body).replace(" ", chr(160))}</text>')

    def lid(u):
        return hh * max(0.0, 1 - u * u) ** 0.85

    grid_o = [[" "] * cols for _ in range(rows)]
    grid_s = [[" "] * cols for _ in range(rows)]
    mid = (rows - 1) / 2

    def upos(c):
        return (c - (cols - 1) / 2) / ((cols - 1) / 2)

    for c in range(cols):
        u = upos(c)
        lim = lid(u)
        nxt = lid(upos(c + 1)) if c + 1 < cols else 0.0
        slope = nxt - lim
        for sign in (-1, 1):
            r0 = round(mid + sign * lim)
            r1 = round(mid + sign * nxt)
            if abs(slope) < 0.12:
                ch = "-" if sign < 0 else "-"
            elif (slope > 0) == (sign < 0):
                ch = "/"
            else:
                ch = "\\"
            lo, hi = sorted((r0, r1))
            for r in range(lo, hi + 1):
                if 0 <= r < rows:
                    grid_o[r][c] = ch if lo != hi else ("=" if sign < 0 and abs(u) < 0.6 else ch)
        top = round(mid - lim)
        if abs(u) < 0.75 and c % 3 == 0 and top - 1 >= 0 and lim > 2:
            grid_o[top - 1][c] = "'" if abs(u) > 0.25 else "|"
        for r in range(rows):
            v = abs(r - mid)
            depth = lim - v
            if depth > 0.8:
                k = depth / max(lim, 0.01)
                if k < 0.25:
                    grid_s[r][c] = rnd.choice("::.")
                elif k < 0.5:
                    grid_s[r][c] = rnd.choice(".  ")
                elif rnd.random() < 0.08:
                    grid_s[r][c] = rnd.choice("~-,")
    outline = ["".join(x) for x in grid_o]
    sclera = ["".join(x) for x in grid_s]

    ir_c, ir_r = 15, 8
    pupil = 2.9
    ramp = "@%#*+=-:. "
    iris = []
    for r in range(ir_r * 2 + 1):
        line = []
        for c in range(ir_c * 2 + 1):
            dx = (c - ir_c) * CW
            dy = (r - ir_r) * RH
            d = math.hypot(dx, dy) / (ir_r * RH)
            a = math.atan2(dy, dx)
            if d > 1.0:
                line.append(" ")
            elif d < pupil / ir_r:
                line.append(" ")
            elif d > 0.92:
                line.append("O")
            else:
                streak = (math.sin(a * 22) + 1) / 2
                k = min(len(ramp) - 2, int((d * 0.6 + streak * 0.5) * (len(ramp) - 2)))
                line.append(ramp[k])
        iris.append("".join(line))

    sclera_svg = "".join(row_text(ox, oy + (i + 1) * RH, s, "#2f5d50") for i, s in enumerate(sclera))
    outline_svg = "".join(row_text(ox, oy + (i + 1) * RH, s, GREEN, ' font-weight="700"') for i, s in enumerate(outline))
    iox, ioy = cx - (ir_c + 0.5) * CW, cy - (ir_r + 0.5) * RH
    iris_svg = "".join(row_text(iox, ioy + (i + 1) * RH - 2, s, "url(#irisg)", ' font-weight="700"') for i, s in enumerate(iris))

    lens = (f"M{ox:.1f} {cy:.1f} Q{cx} {cy - eh*1.02:.1f} {ox+ew:.1f} {cy:.1f} "
            f"Q{cx} {cy + eh*1.02:.1f} {ox:.1f} {cy:.1f}Z")

    noise_rows = []
    for r in range(int(H / 14)):
        s = "".join(rnd.choice("01  ·:/\\<>{}[]#$%&*+=;" + " " * 30) for _ in range(150))
        noise_rows.append(f'<text x="0" y="{14 + r*14}" textLength="{W}" lengthAdjust="spacing">{esc(s).replace(" ", chr(160))}</text>')

    lp_x, lp_w = 24, 240
    rp_x, rp_w = W - 24 - 262, 262
    py0 = 96
    dossier = [("SUBJECT", "42DESTIN", GREEN), ("ROLE", "SEC RESEARCHER", FG), ("FOCUS", "BINARY EXPLOIT", FG),
               ("ARENA", "ROOT-ME / CTF", FG), ("WEAPON", "RUST + GDB", FG), ("ALT", "TERRY MAIN", PINK),
               ("STATUS", "ONLINE", GREEN)]
    left = []
    css = []
    for i, (k, v, col) in enumerate(dossier):
        y = py0 + 40 + i * 26
        t0 = 0.4 + i * 0.25
        line = f"{k:<8}{'.' * 3} {v}"
        n = len(line)
        cls = f"dl{i}"
        css.append(f".{cls}{{animation:{cls} {T}s linear infinite}}"
                   f"@keyframes {cls}{{0%{{transform:translateX(0)}}{t0/T*100:.2f}%{{transform:translateX(0);animation-timing-function:steps({n},end)}}"
                   f"{(t0+0.35)/T*100:.2f}%,100%{{transform:translateX({n*CW:.1f}px)}}}}")
        left.append(row_text(lp_x + 18, y, f"{k:<8}...", DIM) + row_text(lp_x + 18 + 12 * CW, y, v, col, ' font-weight="700"')
                    + f'<rect class="{cls}" x="{lp_x + 16}" y="{y-12}" width="{n*CW + 6:.1f}" height="17" fill="#05080d"/>')

    skills = [("BINARY EXPLOIT", 92, GREEN), ("REVERSE ENG", 88, CYAN), ("MALWARE ANALYSIS", 86, "#b388ff"),
              ("SHELLCODING", 81, "#ff9e3d"), ("PRIV ESCALATION", 83, "#ffe66d"), ("KERNEL EXPLOIT", 67, PINK)]
    right = []
    nb = 20
    for i, (name, pct, col) in enumerate(skills):
        y = py0 + 40 + i * 40
        filled = round(pct / 100 * nb)
        bar = "#" * filled + "-" * (nb - filled)
        t0 = 1.6 + i * 0.35
        cls = f"sb{i}"
        css.append(f".{cls}{{animation:{cls} {T}s linear infinite}}"
                   f"@keyframes {cls}{{0%{{transform:translateX(0)}}{t0/T*100:.2f}%{{transform:translateX(0);animation-timing-function:steps({nb},end)}}"
                   f"{(t0+0.9)/T*100:.2f}%,100%{{transform:translateX({nb*CW:.1f}px)}}}}")
        cnt = []
        for k in range(6):
            a = t0 + 0.9 * k / 5
            b = t0 + 0.9 * (k + 1) / 5 if k < 5 else None
            cc = f"sc{i}_{k}"
            end = f"{b/T*100:.2f}%{{opacity:0}}" if b else ""
            css.append(f".{cc}{{opacity:0;animation:{cc} {T}s step-end infinite}}"
                       f"@keyframes {cc}{{0%{{opacity:0}}{a/T*100:.2f}%{{opacity:1}}{end}100%{{opacity:{0 if b else 1}}}}}")
            cnt.append(f'<g class="{cc}">{row_text(rp_x + rp_w - 18 - 4*CW, y + 16, f"{round(pct*k/5):>3}%", col)}</g>')
        right.append(row_text(rp_x + 18, y, name, FG, ' font-weight="700"')
                     + row_text(rp_x + 18, y + 16, "[", DIM) + row_text(rp_x + 18 + CW, y + 16, bar, col, ' font-weight="700"')
                     + row_text(rp_x + 18 + (nb + 1) * CW, y + 16, "]", DIM)
                     + f'<rect class="{cls}" x="{rp_x + 18 + CW - 1:.1f}" y="{y+4}" width="{nb*CW + 2:.1f}" height="16" fill="#05080d"/>'
                     + "".join(cnt))

    logs = ["> acquiring target .......... 42destin", "> decompiling neural map ......... ok",
            "> pattern match: reverse engineering", "> ROP chain staged · NX bypassed",
            "> heap groomed · tcache poisoned", "> root shell spawned · uid=0(root)"]
    log_svg = []
    seg = T / len(logs)
    for i, s in enumerate(logs):
        a, b = i * seg, (i + 1) * seg
        cls = f"lg{i}"
        tc = f"lt{i}"
        n = len(s)
        css.append(f".{cls}{{opacity:0;animation:{cls} {T}s step-end infinite}}"
                   f"@keyframes {cls}{{0%{{opacity:0}}{a/T*100:.2f}%{{opacity:1}}{b/T*100:.2f}%{{opacity:0}}100%{{opacity:0}}}}")
        css.append(f".{tc}{{animation:{tc} {T}s linear infinite}}"
                   f"@keyframes {tc}{{0%{{transform:translateX(0)}}{a/T*100:.2f}%{{transform:translateX(0);animation-timing-function:steps({n},end)}}"
                   f"{(a+0.7)/T*100:.2f}%,100%{{transform:translateX({n*CW:.1f}px)}}}}")
        x = cx - n * CW / 2
        log_svg.append(f'<g class="{cls}">{row_text(x, H - 34, s, GREEN)}'
                       f'<g class="{tc}"><rect x="{x-2:.1f}" y="{H-47}" width="{n*CW+12:.1f}" height="18" fill="#05080d"/>'
                       f'<rect x="{x:.1f}" y="{H-45}" width="7" height="14" fill="{GREEN}"/></g></g>')

    match = []
    vals = ["12.4", "37.9", "61.2", "84.6", "97.1", "99.7"]
    for i, v in enumerate(vals):
        a = i * 0.45
        b = (i + 1) * 0.45 if i < len(vals) - 1 else None
        cls = f"mt{i}"
        end = f"{b/T*100:.2f}%{{opacity:0}}" if b else ""
        css.append(f".{cls}{{opacity:0;animation:{cls} {T}s step-end infinite}}"
                   f"@keyframes {cls}{{0%{{opacity:0}}{a/T*100:.2f}%{{opacity:1}}{end}100%{{opacity:{0 if b else 1}}}}}")
        match.append(f'<g class="{cls}"><text x="{cx}" y="{cy + eh/2 + 44}" text-anchor="middle" fill="{GREEN}" font-size="13" letter-spacing="3">IRIS MATCH {v}%</text></g>')

    def panel(x, y, w, h, title, col):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#05080d" stroke="{col}" stroke-opacity=".45"/>'
                f'<path d="M{x} {y+14}V{y}H{x+14}M{x+w-14} {y}H{x+w}V{y+14}M{x} {y+h-14}V{y+h}H{x+14}M{x+w-14} {y+h}H{x+w}V{y+h-14}" '
                f'stroke="{col}" stroke-width="2.5" fill="none"/>'
                f'<rect x="{x}" y="{y}" width="{w}" height="22" fill="{col}" fill-opacity=".12"/>'
                f'<text x="{x+12}" y="{y+15}" fill="{col}" font-size="11" letter-spacing="3" font-weight="700">{esc(title)}</text>')

    rings = (f'<g class="spin" style="transform-origin:{cx}px {cy}px">'
             f'<circle cx="{cx}" cy="{cy}" r="158" fill="none" stroke="{GREEN}" stroke-opacity=".35" stroke-width="2" stroke-dasharray="2 10"/></g>'
             f'<g class="spin2" style="transform-origin:{cx}px {cy}px">'
             f'<circle cx="{cx}" cy="{cy}" r="176" fill="none" stroke="{CYAN}" stroke-opacity=".3" stroke-width="1" stroke-dasharray="60 20 6 20"/></g>'
             f'<circle cx="{cx}" cy="{cy}" r="146" fill="none" stroke="{GREEN}" stroke-opacity=".12"/>'
             f'<path d="M{cx-330} {cy}H{cx-310}M{cx+310} {cy}H{cx+330}M{cx} {cy-190}V{cy-168}M{cx} {cy+168}V{cy+190}" stroke="{GREEN}" stroke-opacity=".6" stroke-width="1.5"/>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{MONO}" font-size="{FS}" xml:space="preserve" style="white-space:pre">
<defs>
  <radialGradient id="irisg" cx="{cx}" cy="{cy}" r="{ir_r*RH}" gradientUnits="userSpaceOnUse">
    <stop offset=".35" stop-color="#ffffff"/><stop offset=".55" stop-color="{CYAN}"/><stop offset="1" stop-color="{GREEN}"/></radialGradient>
  <radialGradient id="vig" cx=".5" cy=".47" r=".7"><stop offset=".4" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".9"/></radialGradient>
  <radialGradient id="aura" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{GREEN}" stop-opacity=".18"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>
  <linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset=".9" stop-color="{GREEN}" stop-opacity=".25"/><stop offset="1" stop-color="#fff" stop-opacity=".7"/></linearGradient>
  <filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".35"/></pattern>
  <clipPath id="lens"><path d="{lens}"/></clipPath>
  <clipPath id="lp"><rect x="{lp_x+1}" y="{py0+23}" width="{lp_w-2}" height="{210-24}"/></clipPath>
  <clipPath id="rp"><rect x="{rp_x+1}" y="{py0+23}" width="{rp_w-2}" height="{270-24}"/></clipPath>
  <clipPath id="lb"><rect x="{cx-330}" y="{H-50}" width="660" height="26"/></clipPath>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="16"/></clipPath>
</defs>
<style>
  .noise{{fill:{GREEN};opacity:.07;animation:noise 3s steps(1,end) infinite}}
  @keyframes noise{{0%{{opacity:.07}}33%{{opacity:.04;transform:translateX(-3px)}}66%{{opacity:.09;transform:translateX(2px)}}}}
  .look{{animation:look 9s ease-in-out infinite}}
  @keyframes look{{0%,8%{{transform:translate(0,0)}}16%,30%{{transform:translate(-120px,-6px)}}38%,52%{{transform:translate(115px,6px)}}60%,70%{{transform:translate(10px,-18px)}}78%,100%{{transform:translate(0,0)}}}}
  .pupil{{transform-origin:{cx}px {cy}px;animation:pupil 4.5s ease-in-out infinite}}
  @keyframes pupil{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.35)}}}}
  .irot{{transform-origin:{cx}px {cy}px;animation:irot 40s linear infinite}}
  @keyframes irot{{to{{transform:rotate(360deg)}}}}
  .blink{{transform-origin:{cx}px {cy}px;animation:blink 7s infinite}}
  @keyframes blink{{0%,92%,100%{{transform:scaleY(1)}}94%{{transform:scaleY(.04)}}96%{{transform:scaleY(1)}}}}
  .beam{{animation:beam 3.6s ease-in-out infinite}}
  @keyframes beam{{0%{{transform:translateX(-80px)}}50%{{transform:translateX({ew+40:.0f}px)}}100%{{transform:translateX(-80px)}}}}
  .spin{{animation:spin 30s linear infinite}} .spin2{{animation:spin 18s linear infinite reverse}}
  @keyframes spin{{to{{transform:rotate(360deg)}}}}
  .rec{{animation:rec 1.2s steps(1,end) infinite}}
  @keyframes rec{{50%{{opacity:0}}}}
  .glitch{{animation:glitch 5s infinite}}
  @keyframes glitch{{0%,94%,100%{{transform:none;opacity:1}}95%{{transform:translate(-5px,1px);opacity:.6}}96%{{transform:translate(4px,-1px)}}97%{{transform:none;opacity:1}}}}
  .on{{animation:on 1.4s ease-out both}}
  @keyframes on{{0%{{opacity:0}}20%{{opacity:1}}30%{{opacity:.2}}45%,100%{{opacity:1}}}}
  {''.join(css)}
</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="#020406"/>
  <g class="noise">{''.join(noise_rows)}</g>
  <ellipse cx="{cx}" cy="{cy}" rx="360" ry="200" fill="url(#aura)"/>
  <rect width="{W}" height="{H}" fill="url(#vig)"/>
  {rings}
  <g class="on"><g class="glitch"><g class="blink">
    <g clip-path="url(#lens)">
      <path d="{lens}" fill="#03110c"/>
      {sclera_svg}
      <g class="look">
        <circle cx="{cx}" cy="{cy}" r="{ir_r*RH + 6}" fill="#020806"/>
        <g class="irot">{iris_svg}</g>
        <g class="pupil"><circle cx="{cx}" cy="{cy}" r="{pupil*RH}" fill="#000"/>
          <circle cx="{cx - 10}" cy="{cy - 10}" r="5" fill="#fff" opacity=".9"/><circle cx="{cx + 8}" cy="{cy + 7}" r="2" fill="#fff" opacity=".6"/></g>
        <path d="M{cx-150} {cy-130}h-14v14M{cx+150} {cy-130}h14v14M{cx-150} {cy+130}h-14v-14M{cx+150} {cy+130}h14v-14" stroke="{PINK}" stroke-width="2" fill="none" opacity=".0"/>
        <path d="M{cx-ir_r*RH-10} {cy}h-22M{cx+ir_r*RH+10} {cy}h22" stroke="{PINK}" stroke-width="1.5" opacity=".8"/>
      </g>
      <rect class="beam" x="{ox}" y="{oy}" width="70" height="{eh}" fill="url(#beam)"/>
    </g>
    <g filter="url(#glow)">{outline_svg}</g>
  </g></g></g>
  {''.join(match)}

  <rect width="{W}" height="44" fill="#000" opacity=".55"/>
  <text x="26" y="28" fill="{GREEN}" font-size="13" font-weight="700" letter-spacing="4">[ OMNISCIENT EYE ]</text>
  <text x="230" y="28" fill="{DIM}" font-size="12" letter-spacing="2">:: tracking subject 42DESTIN</text>
  <circle class="rec" cx="{W-120}" cy="23" r="5" fill="{PINK}"/>
  <text x="{W-108}" y="28" fill="{FG}" font-size="12" letter-spacing="3">REC</text>
  <text x="{W-70}" y="28" fill="{DIM}" font-size="12">0x2A</text>

  {panel(lp_x, py0, lp_w, 210, "TARGET DOSSIER", GREEN)}
  <g clip-path="url(#lp)">{''.join(left)}</g>
  {panel(rp_x, py0, rp_w, 270, "CAPABILITY SCAN", CYAN)}
  <g clip-path="url(#rp)">{''.join(right)}</g>
  <g clip-path="url(#lb)">{''.join(log_svg)}</g>
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
</g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="15" fill="none" stroke="{GREEN}" stroke-opacity=".35" stroke-width="2"/>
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
