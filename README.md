<div align="center">

<img src="assets/banner.svg" width="100%" alt="42Destin — binary exploitation, malware research, rust, root-me"/>

<img src="assets/terminal-v3.svg" width="100%" alt="whoami: student, security researcher, SSBU top Terry main"/>

<br/>

### `> arsenal`

<sub><code>// languages</code></sub><br/>
<a href="https://www.rust-lang.org"><img src="https://img.shields.io/badge/Rust-0a0e14?style=for-the-badge&logo=rust&logoColor=00ff9c"/></a>
<a href="https://en.cppreference.com/w/c"><img src="https://img.shields.io/badge/C-0a0e14?style=for-the-badge&logo=c&logoColor=00ff9c"/></a>
<a href="https://www.python.org"><img src="https://img.shields.io/badge/Python-0a0e14?style=for-the-badge&logo=python&logoColor=00ff9c"/></a>
<a href="https://www.felixcloutier.com/x86/"><img src="https://img.shields.io/badge/x86--64_ASM-0a0e14?style=for-the-badge&logo=intel&logoColor=00ff9c"/></a>
<a href="https://www.gnu.org/software/bash/"><img src="https://img.shields.io/badge/Bash-0a0e14?style=for-the-badge&logo=gnubash&logoColor=00ff9c"/></a>
<details><summary><sub><code>▸ click to run</code></sub></summary>
<div align="left">

```bash
$ cat stack.txt
rust    → tooling, loaders, fast & memory-safe
c       → understanding what the CPU really does
python  → exploit scripts, automation
asm     → shellcode, reading disassembly
bash    → glue for everything
```

</div>
</details>

<sub><code>// recon & network</code></sub><br/>
<a href="https://nmap.org"><img src="https://img.shields.io/badge/Nmap-0a0e14?style=for-the-badge&logo=gitbook&logoColor=00d4ff"/></a>
<a href="https://www.wireshark.org"><img src="https://img.shields.io/badge/Wireshark-0a0e14?style=for-the-badge&logo=wireshark&logoColor=00d4ff"/></a>
<a href="https://portswigger.net/burp"><img src="https://img.shields.io/badge/Burp_Suite-0a0e14?style=for-the-badge&logo=burpsuite&logoColor=00d4ff"/></a>
<a href="https://github.com/ffuf/ffuf"><img src="https://img.shields.io/badge/ffuf-0a0e14?style=for-the-badge&logo=go&logoColor=00d4ff"/></a>
<a href="https://scapy.net"><img src="https://img.shields.io/badge/Scapy-0a0e14?style=for-the-badge&logo=python&logoColor=00d4ff"/></a>
<details><summary><sub><code>▸ click to run</code></sub></summary>
<div align="left">

```console
$ nmap -sC -sV -p- -T4 10.10.13.37
PORT     STATE SERVICE VERSION
22/tcp   open  ssh     OpenSSH 8.9p1
80/tcp   open  http    nginx 1.18.0
1337/tcp open  waste?

$ ffuf -u http://10.10.13.37/FUZZ -w raft-medium-words.txt
admin          [Status: 302]
backup         [Status: 200]
```

</div>
</details>

<sub><code>// exploitation</code></sub><br/>
<a href="https://www.metasploit.com"><img src="https://img.shields.io/badge/Metasploit-0a0e14?style=for-the-badge&logo=metasploit&logoColor=ff2a6d"/></a>
<a href="https://github.com/Gallopsled/pwntools"><img src="https://img.shields.io/badge/pwntools-0a0e14?style=for-the-badge&logo=python&logoColor=ff2a6d"/></a>
<a href="https://github.com/pwndbg/pwndbg"><img src="https://img.shields.io/badge/pwndbg-0a0e14?style=for-the-badge&logo=gnu&logoColor=ff2a6d"/></a>
<a href="https://github.com/JonathanSalwan/ROPgadget"><img src="https://img.shields.io/badge/ROPgadget-0a0e14?style=for-the-badge&logo=databricks&logoColor=ff2a6d"/></a>
<a href="https://github.com/david942j/one_gadget"><img src="https://img.shields.io/badge/one__gadget-0a0e14?style=for-the-badge&logo=ruby&logoColor=ff2a6d"/></a>
<details><summary><sub><code>▸ click to run</code></sub></summary>
<div align="left">

```python
from pwn import *

io   = remote('challenge.root-me.org', 1337)
elf  = ELF('./vuln')
rop  = ROP(elf)

rop.call(elf.plt.puts, [elf.got.puts])
rop.call(elf.sym.main)
io.sendline(b'A' * 72 + rop.chain())

leak = u64(io.recvline().strip().ljust(8, b'\0'))
log.success(f'libc leak @ {hex(leak)}')
io.interactive()  # 🐚
```

</div>
</details>

<sub><code>// reverse engineering</code></sub><br/>
<a href="https://ghidra-sre.org"><img src="https://img.shields.io/badge/Ghidra-0a0e14?style=for-the-badge&logo=ghidra&logoColor=b388ff"/></a>
<a href="https://hex-rays.com/ida-pro"><img src="https://img.shields.io/badge/IDA_Pro-0a0e14?style=for-the-badge&logo=hexo&logoColor=b388ff"/></a>
<a href="https://binary.ninja"><img src="https://img.shields.io/badge/Binary_Ninja-0a0e14?style=for-the-badge&logo=ninja&logoColor=b388ff"/></a>
<a href="https://rada.re"><img src="https://img.shields.io/badge/radare2-0a0e14?style=for-the-badge&logo=r&logoColor=b388ff"/></a>
<a href="https://x64dbg.com"><img src="https://img.shields.io/badge/x64dbg-0a0e14?style=for-the-badge&logo=windows&logoColor=b388ff"/></a>
<a href="https://frida.re"><img src="https://img.shields.io/badge/Frida-0a0e14?style=for-the-badge&logo=frida&logoColor=b388ff"/></a>
<a href="https://angr.io"><img src="https://img.shields.io/badge/angr-0a0e14?style=for-the-badge&logo=python&logoColor=b388ff"/></a>
<details><summary><sub><code>▸ click to run</code></sub></summary>
<div align="left">

```console
$ r2 -A ./crackme
[0x00401050]> afl~main
0x00401136    1 142  main
[0x00401050]> pdf @ main~cmp
│  0x0040117a  cmp eax, 0x1337
│  0x0040117f  jne 0x401195

// patch jne → nop nop  =>  flag{...}
```

</div>
</details>

<sub><code>// malware & forensics</code></sub><br/>
<a href="https://virustotal.github.io/yara/"><img src="https://img.shields.io/badge/YARA-0a0e14?style=for-the-badge&logo=virustotal&logoColor=ff9e3d"/></a>
<a href="https://volatilityfoundation.org"><img src="https://img.shields.io/badge/Volatility-0a0e14?style=for-the-badge&logo=python&logoColor=ff9e3d"/></a>
<a href="https://learn.microsoft.com/sysinternals/"><img src="https://img.shields.io/badge/Sysinternals-0a0e14?style=for-the-badge&logo=windows&logoColor=ff9e3d"/></a>
<a href="https://gchq.github.io/CyberChef/"><img src="https://img.shields.io/badge/CyberChef-0a0e14?style=for-the-badge&logo=codechef&logoColor=ff9e3d"/></a>
<a href="https://hashcat.net/hashcat/"><img src="https://img.shields.io/badge/Hashcat-0a0e14?style=for-the-badge&logo=hackaday&logoColor=ff9e3d"/></a>
<details><summary><sub><code>▸ click to run</code></sub></summary>
<div align="left">

```yara
rule Suspicious_Loader {
    strings:
        $api1 = "VirtualAlloc"
        $api2 = "CreateRemoteThread"
        $xor  = { 80 34 ?? ?? 4? 3B }
    condition:
        uint16(0) == 0x5A4D and all of them
}

$ vol -f memdump.raw windows.malfind
```

</div>
</details>

<sub><code>// playground</code></sub><br/>
<a href="https://www.kali.org"><img src="https://img.shields.io/badge/Kali_Linux-0a0e14?style=for-the-badge&logo=kalilinux&logoColor=00ff9c"/></a>
<a href="https://www.root-me.org"><img src="https://img.shields.io/badge/Root--Me-0a0e14?style=for-the-badge&logo=hackthebox&logoColor=00ff9c"/></a>
<a href="https://www.docker.com"><img src="https://img.shields.io/badge/Docker-0a0e14?style=for-the-badge&logo=docker&logoColor=00ff9c"/></a>
<a href="https://www.qemu.org"><img src="https://img.shields.io/badge/QEMU-0a0e14?style=for-the-badge&logo=qemu&logoColor=00ff9c"/></a>
<details><summary><sub><code>▸ click to run</code></sub></summary>
<div align="left">

```console
$ docker run --rm -it --cap-add=SYS_PTRACE ctf-box
$ qemu-system-x86_64 -kernel bzImage -initrd rootfs.cpio -s -S
$ gdb vmlinux -ex 'target remote :1234'

[root-me] challenges solved ++
```

</div>
</details>

### `> projects`

<a href="https://github.com/42Destin/kazuyabot"><img src="https://img.shields.io/badge/kazuyabot-written_in_Rust-0a0e14?style=for-the-badge&logo=rust&logoColor=ff9e3d&labelColor=161b22"/></a>

<br/><br/>

<img src="assets/footer.svg" width="100%" alt="connection closed"/>

</div>
