#!/usr/bin/env python3
import hashlib
import html
import re
from pathlib import Path

import intro

OUT = Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)

GREEN, CYAN, PINK, DIM, FG, BG = "#00ff9c", "#00d4ff", "#ff2a6d", "#8b949e", "#c9d1d9", "#0a0e14"
MONO = "'JetBrains Mono','Fira Code',Consolas,'DejaVu Sans Mono',Menlo,monospace"
esc = html.escape
def footer():
    W, H = 960, 90
    pts, x = [], 0
    while x <= W:
        mid = H / 2 - 6
        if x % 240 == 120:
            pts += [(x, mid), (x + 8, mid - 26), (x + 16, mid + 22), (x + 24, mid - 8), (x + 30, mid)]
            x += 30
        else:
            pts.append((x, mid))
            x += 10
    d = "M" + " L".join(f"{px} {py}" for px, py in pts)
    L = sum(((pts[i + 1][0] - pts[i][0]) ** 2 + (pts[i + 1][1] - pts[i][1]) ** 2) ** 0.5 for i in range(len(pts) - 1))
    seg, head = 150, 10
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{MONO}">
<style>
  .p{{animation:p 3.2s linear infinite}}
  @keyframes p{{from{{stroke-dashoffset:{seg}}}to{{stroke-dashoffset:-{L:.0f}}}}}
  .h{{animation:h 3.2s linear infinite}}
  @keyframes h{{from{{stroke-dashoffset:{head}}}to{{stroke-dashoffset:-{L + seg - head:.0f}}}}}
</style>
<path d="{d}" fill="none" stroke="{GREEN}" stroke-opacity=".12" stroke-width="1.5"/>
<path class="p" d="{d}" fill="none" stroke="{GREEN}" stroke-opacity=".18" stroke-width="7" stroke-linejoin="round" stroke-dasharray="{seg} {L + seg:.0f}"/>
<path class="p" d="{d}" fill="none" stroke="{GREEN}" stroke-width="2" stroke-linejoin="round" stroke-dasharray="{seg} {L + seg:.0f}"/>
<path class="h" d="{d}" fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round" stroke-dasharray="{head} {L + seg:.0f}"/>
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
            f'<text x="{x+22}" y="{y+34}" fill="{col}" stroke="{col}" stroke-opacity=".22" stroke-width="5" font-size="19" font-weight="800">{esc(n)}</text>'
            f'<text x="{x+22}" y="{y+34}" fill="{col}" font-size="19" font-weight="800">{esc(n)}</text>'
            f'<text x="{x+cw-18}" y="{y+33}" text-anchor="end" fill="{DIM}" font-size="11" letter-spacing="2">{i+1:02}/{len(tools):02}</text>'
            f'{lines}</g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{MONO}" xml:space="preserve" style="white-space:pre">
<defs>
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
    a, b = s.index("### `> arsenal`"), s.index('<img src="assets/pulse.svg')
    p.write_text(s[:a] + readme_arsenal() + "\n" + s[b:], encoding="utf-8")


(OUT / "pulse.svg").write_text(footer(), encoding="utf-8")
feed = intro.build()
fname = f"feed-{hashlib.sha1(feed.encode()).hexdigest()[:8]}.svg"
for old in OUT.glob("feed*.svg"):
    old.unlink()
(OUT / fname).write_text(feed, encoding="utf-8")
rp = Path(__file__).parent / "README.md"
rp.write_text(re.sub(r"assets/feed[-0-9a-f]*\.svg", f"assets/{fname}", rp.read_text(encoding="utf-8")), encoding="utf-8")
print("wrote", fname)

write_panels()
update_readme()
