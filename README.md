# CTF Writeups

My notes and writeups from wargames, CTF practice platforms and web security labs, written as I work through them.

Each writeup covers **the goal**, **how I approached it**, **the commands or payloads used**, and **what I learned**. Passwords and flags are not published: they are shown as `<redacted>` or `picoCTF{...}`, so the writeups teach the method without spoiling the answer.

## Contents

| Platform | Topic | Writeup |
|---|---|---|
| OverTheWire | Bandit, levels 0 → 21 (Linux basics) | [overthewire-bandit](overthewire-bandit/README.md) |
| picoCTF | General Skills | [general-skills.md](picoctf/general-skills.md) |
| picoCTF | Web Exploitation | [web-exploitation.md](picoctf/web-exploitation.md) |
| picoCTF | Cryptography | [cryptography.md](picoctf/cryptography.md) |
| picoCTF | Forensics | [forensics.md](picoctf/forensics.md) |
| TryHackMe | OWASP Top 10 notes | [owasp-top-10.md](tryhackme/owasp-top-10.md) |
| PortSwigger Web Security Academy | SQL injection labs | [sql-injection.md](portswigger/sql-injection.md) |
| PortSwigger Web Security Academy | Cross-site scripting labs | [xss.md](portswigger/xss.md) |

## Helper scripts

Small Python tools I wrote while solving challenges, in [`scripts/`](scripts/):

- `caesar_bruteforce.py`: prints all 26 Caesar shifts of a string
- `decimal_to_ascii.py`: turns space-separated decimal codes into text
- `rot13.py`: ROT13 encode/decode

All scripts use only the Python standard library.

## Tools used

`ssh`, `nc`, `openssl`, `nmap`, `find`, `grep`, `strings`, `file`, `xxd`, `base64`, `binwalk`, `exiftool`, `Wireshark`, `Burp Suite Community`, browser DevTools.

## Disclaimer

Everything here was done on platforms built for legal practice. These techniques are for learning and authorized testing only.
