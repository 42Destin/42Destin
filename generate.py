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
REPO = "https://raw.githubusercontent.com/42Destin/42Destin/main/assets/tools"


def slug(n):
    return "".join(c if c.isalnum() else "-" for c in n.lower()).strip("-")


def tool_card(cat, col, name, skills, idx, total):
    W, H = 760, 300
    CW = 8.4
    lines = []
    for j, s in enumerate(skills):
        y = 178 + j * 34
        n = len(s)
        d0 = 0.75 + j * 0.3
        lines.append(
            f'<g class="ln" style="animation-delay:{d0-0.05:.2f}s"><text x="52" y="{y}" fill="{col}" font-size="15" font-weight="700">&gt;</text></g>'
            f'<text x="74" y="{y}" fill="{FG}" font-size="15" textLength="{n*CW:.1f}" lengthAdjust="spacing">{esc(s)}</text>'
            f'<rect class="ty" style="--w:{n*CW+12:.1f}px;animation-duration:{n*0.012+0.15:.2f}s;animation-delay:{d0:.2f}s;animation-timing-function:steps({n},end)" '
            f'x="72" y="{y-17}" width="{n*CW+14:.1f}" height="24" fill="{BG}"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="-40 -40 {W+80} {H+80}" width="100%" height="100%" font-family="{MONO}" xml:space="preserve" style="white-space:pre;background:#05070a">
<defs>
  <filter id="glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".3"/></pattern>
  <linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="{col}" stop-opacity="0"/><stop offset="1" stop-color="{col}" stop-opacity=".4"/></linearGradient>
  <radialGradient id="halo" cx=".15" cy=".6" r=".8"><stop offset="0" stop-color="{col}" stop-opacity=".16"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath>
</defs>
<style>
  .name{{animation:glitch .7s steps(1,end) both}}
  @keyframes glitch{{0%{{opacity:0}}10%{{opacity:1;transform:translateX(-8px)}}20%{{opacity:.2;transform:translateX(6px)}}30%{{opacity:1;transform:none}}45%{{opacity:.4}}60%,100%{{opacity:1;transform:none}}}}
  .ab{{animation:ab .7s steps(1,end) both;mix-blend-mode:screen}}
  @keyframes ab{{0%,60%,100%{{opacity:0}}10%{{opacity:.8;transform:translateX(5px)}}30%{{opacity:.8;transform:translateX(-4px)}}}}
  .tag{{animation:fade .4s .45s both}}
  @keyframes fade{{from{{opacity:0;transform:translateY(4px)}}to{{opacity:1;transform:none}}}}
  .ln{{animation:fade .15s both}}
  .ty{{animation-name:ty;animation-fill-mode:both}}
  @keyframes ty{{from{{transform:translateX(0)}}to{{transform:translateX(var(--w))}}}}
  .sweep{{animation:sweep 1.1s ease-in-out both}}
  @keyframes sweep{{from{{transform:translateX(-220px)}}to{{transform:translateX({W}px)}}}}
  .bar{{transform-origin:52px 0;animation:bar 1.2s .6s cubic-bezier(.2,.8,.2,1) both}}
  @keyframes bar{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
  .blink{{animation:blink 1s 1.8s steps(1,end) infinite both}}
  @keyframes blink{{0%{{opacity:1}}50%{{opacity:0}}}}
</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="140" fill="url(#halo)"/>
  <rect width="{W}" height="38" fill="#161b22"/>
  <circle cx="22" cy="19" r="6" fill="#ff5f57"/><circle cx="42" cy="19" r="6" fill="#febc2e"/><circle cx="62" cy="19" r="6" fill="#28c840"/>
  <text x="{W/2}" y="24" text-anchor="middle" fill="{DIM}" font-size="12">man {esc(slug(name))} — 42destin/arsenal</text>
  <text x="{W-24}" y="24" text-anchor="end" fill="{DIM}" font-size="12">[{idx:02}/{total}]</text>
  <g font-size="44" font-weight="800">
    <text class="ab" x="52" y="102" fill="{PINK}">{esc(name)}</text>
    <text class="ab" x="52" y="102" fill="{CYAN}" style="animation-delay:.05s">{esc(name)}</text>
    <text class="name" x="52" y="102" fill="{col}" filter="url(#glow)">{esc(name)}</text>
  </g>
  <g class="tag"><text x="54" y="130" fill="{DIM}" font-size="13" letter-spacing="2">{esc("// " + cat)}  ·  WHAT I DO WITH IT</text></g>
  <rect x="52" y="142" width="{W-104}" height="1" fill="#30363d"/>
  <rect class="bar" x="52" y="142" width="{W-104}" height="2" fill="{col}"/>
  {''.join(lines)}
  <rect class="blink" x="52" y="{178 + 3*34 - 14}" width="9" height="17" fill="{col}"/>
  <rect class="sweep" x="0" y="38" width="220" height="{H-38}" fill="url(#beam)"/>
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
</g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="13" fill="none" stroke="{col}" stroke-opacity=".55" stroke-width="2"/>
</svg>
"""


def write_cards():
    d = OUT / "tools"
    d.mkdir(exist_ok=True)
    tools = [(cat, col, n, sk) for cat, col, ts in ARSENAL for n, sk in ts]
    for i, (cat, col, n, sk) in enumerate(tools, 1):
        (d / f"{slug(n)}.svg").write_text(tool_card(cat, col, n, sk, i, len(tools)), encoding="utf-8")
    print("wrote", len(tools), "cards")


def readme_arsenal():
    out = ["### `> arsenal`", "", "<sub><code>// click a tool</code></sub>", ""]
    for cat, col, ts in ARSENAL:
        out.append(f"<sub><code>// {esc(cat)}</code></sub><br/>")
        for n, _ in ts:
            label = n.replace("-", "--").replace("_", "__").replace(" ", "_")
            badge = f"https://img.shields.io/badge/{label}-0a0e14?style=for-the-badge&logo={LOGOS[n]}&logoColor={col.lstrip('#')}"
            out.append(f'<a href="{REPO}/{slug(n)}.svg"><img src="{badge}" alt="{esc(n)}"/></a>')
        out.append("")
    return "\n".join(out) + "\n"


def update_readme():
    p = Path(__file__).parent / "README.md"
    s = p.read_text(encoding="utf-8")
    a, b = s.index("### `> arsenal`") if "### `> arsenal`" in s else s.index('<img src="assets/arsenal.svg'), s.index("### `> projects`")
    p.write_text(s[:a] + readme_arsenal() + "\n" + s[b:], encoding="utf-8")


for name, fn in [("terminal-v3", terminal), ("footer", footer)]:
    (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
    print("wrote", OUT / f"{name}.svg")

write_cards()
update_readme()
