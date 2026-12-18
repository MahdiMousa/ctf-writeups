# OverTheWire: Bandit (Levels 0 → 21)

Bandit is a wargame that teaches Linux command-line basics. Each level's password unlocks the next user over SSH.

```bash
ssh banditX@bandit.labs.overthewire.org -p 2220
```

> Passwords are not published here, as OverTheWire asks players not to spoil the game. They appear as `<redacted>`.

---

## Level 0 → 1
**Goal:** The password is in a file called `readme` in the home directory.

```bash
ssh bandit0@bandit.labs.overthewire.org -p 2220   # password: bandit0
cat readme
```
**Learned:** connecting over SSH on a non-default port with `-p`.

## Level 1 → 2
**Goal:** The password is in a file named `-`.

```bash
cat ./-
```
**Learned:** `-` alone means stdin to many programs, so give a path (`./-`) to make it a file name.

## Level 2 → 3
**Goal:** The file name contains spaces (and, in the current version, leading dashes).

```bash
cat -- "--spaces in this filename--"
```
**Learned:** quote names with spaces; `--` ends option parsing so names starting with `-` aren't read as flags.

## Level 3 → 4
**Goal:** A hidden file inside `inhere/`.

```bash
ls -la inhere/
cat inhere/<hidden-file-name>
```
**Learned:** files starting with `.` are hidden; `ls -a` shows them.

## Level 4 → 5
**Goal:** The only human-readable file in `inhere/`.

```bash
file ./inhere/*
cat ./inhere/-file07     # the one reported as "ASCII text"
```
**Learned:** `file` identifies content type regardless of the name.

## Level 5 → 6
**Goal:** A file in `inhere/` that is human-readable, 1033 bytes, and not executable.

```bash
find inhere -type f -size 1033c ! -executable
```
**Learned:** `find` filters: `-size Nc` (bytes), `! -executable`.

## Level 6 → 7
**Goal:** A file somewhere on the server, owned by user `bandit7`, group `bandit6`, 33 bytes.

```bash
find / -type f -user bandit7 -group bandit6 -size 33c 2>/dev/null
```
**Learned:** `2>/dev/null` hides "Permission denied" noise.

## Level 7 → 8
**Goal:** The password is next to the word `millionth` in `data.txt`.

```bash
grep millionth data.txt
```

## Level 8 → 9
**Goal:** The only line in `data.txt` that occurs once.

```bash
sort data.txt | uniq -u
```
**Learned:** `uniq` only compares adjacent lines, so sort first.

## Level 9 → 10
**Goal:** One of the few human-readable strings in `data.txt`, preceded by several `=`.

```bash
strings data.txt | grep '==='
```

## Level 10 → 11
**Goal:** `data.txt` is base64 encoded.

```bash
base64 -d data.txt
```

## Level 11 → 12
**Goal:** Letters in `data.txt` are rotated by 13 (ROT13).

```bash
cat data.txt | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```
**Learned:** `tr` maps character ranges; ROT13 is its own inverse.

## Level 12 → 13
**Goal:** `data.txt` is a hexdump of a file that was compressed many times.

```bash
mkdir /tmp/mywork && cp data.txt /tmp/mywork && cd /tmp/mywork
xxd -r data.txt > data
file data            # gzip / bzip2 / tar ...
# repeat: rename to the right extension, decompress, run `file` again
mv data data.gz && gunzip data.gz
bzip2 -d data
tar -xf data
```
**Learned:** reverse a hexdump with `xxd -r`; let `file` tell you each layer's format.

## Level 13 → 14
**Goal:** No password, only a private SSH key for `bandit14`.

```bash
# copy the key to your own machine, then:
chmod 600 sshkey.private
ssh -i sshkey.private bandit14@bandit.labs.overthewire.org -p 2220
cat /etc/bandit_pass/bandit14
```
**Learned:** key-based SSH auth; SSH refuses keys with loose permissions.

## Level 14 → 15
**Goal:** Submit the current password to port 30000 on localhost.

```bash
cat /etc/bandit_pass/bandit14 | nc localhost 30000
```

## Level 15 → 16
**Goal:** Same, but port 30001 uses SSL/TLS.

```bash
openssl s_client -connect localhost:30001 -quiet
# paste the current password
```
**Learned:** `openssl s_client` is "netcat for TLS".

## Level 16 → 17
**Goal:** One port between 31000 and 32000 speaks SSL and returns credentials.

```bash
nmap -sV -p 31000-32000 localhost
openssl s_client -connect localhost:<port> -quiet   # send the password
```
The server returns an RSA private key: save it, `chmod 600`, and log in as `bandit17` with `-i`.
**Learned:** port scanning and service detection with `nmap -sV`.

## Level 17 → 18
**Goal:** The password is the only line changed between `passwords.old` and `passwords.new`.

```bash
diff passwords.old passwords.new
```

## Level 18 → 19
**Goal:** `.bashrc` was modified to log you out on login.

```bash
ssh bandit18@bandit.labs.overthewire.org -p 2220 cat readme
```
**Learned:** SSH can run one command without starting an interactive shell.

## Level 19 → 20
**Goal:** Use the setuid binary `bandit20-do`.

```bash
./bandit20-do                      # shows usage: runs a command as bandit20
./bandit20-do cat /etc/bandit_pass/bandit20
```
**Learned:** setuid binaries run with their owner's privileges, which is why they're a classic privilege-escalation target.

## Level 20 → 21
**Goal:** `suconnect` connects to a port you choose, reads a line, and if it matches the bandit20 password sends back the next one.

```bash
# terminal 1: listen and serve the current password
cat /etc/bandit_pass/bandit20 | nc -l -p 4444 &
# terminal 2 (or same shell):
./suconnect 4444
```
**Learned:** running a listener with `nc -l` and juggling background jobs.

---

## Key takeaways
- File and text tools: `find`, `grep`, `sort | uniq`, `strings`, `tr`, `diff`
- Encodings vs. compression: base64, ROT13, hexdump, gzip/bzip2/tar
- Networking: `nc`, `openssl s_client`, `nmap`
- Auth and privileges: SSH keys, setuid binaries
