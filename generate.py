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
    a, b = s.index("### `> arsenal`") if "### `> arsenal`" in s else s.index('<img src="assets/arsenal.svg'), s.index("### `> projects`")
    p.write_text(s[:a] + readme_arsenal() + "\n" + s[b:], encoding="utf-8")


for name, fn in [("terminal-v3", terminal), ("footer", footer)]:
    (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
    print("wrote", OUT / f"{name}.svg")

write_panels()
update_readme()
