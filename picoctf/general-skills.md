# picoCTF: General Skills

Flags are shown as `picoCTF{...}`.

---

## Obedient Cat
**Challenge:** Download a file and read the flag.

```bash
wget <flag-url>
cat flag
```
**Learned:** the basics: download and read a file.

## Python Wrangling
**Challenge:** A Python script `ende.py`, an encrypted `flag.txt.en`, and a password file.

```bash
cat pw.txt
python3 ende.py -d flag.txt.en     # paste the password when prompted
```
**Learned:** read a script's usage (`-h`) before trying to reverse it.

## Wave a flag
**Challenge:** A binary that "can show you a flag".

```bash
chmod +x warm
./warm -h
```
**Learned:** many programs hide information in their help output.

## strings it
**Challenge:** Find the flag inside a binary without running it.

```bash
strings strings | grep picoCTF
```
**Learned:** `strings` pulls printable text out of any binary.

## Nice netcat...
**Challenge:** A netcat service returns a column of numbers.

```bash
nc <host> <port> > nums.txt
python3 ../scripts/decimal_to_ascii.py "$(cat nums.txt | tr '\n' ' ')"
```
**Learned:** the numbers are ASCII codes; `chr()` turns them back into characters.

## Static ain't always noise
**Challenge:** A binary and a helper script `ltdis.sh`.

```bash
strings static | grep picoCTF
```
**Learned:** the provided disassembly script works too, but `strings` gets there faster.

## Tab, Tab, Attack
**Challenge:** A zip with a very deep, long-named directory tree.

```bash
unzip Addadshashanammu.zip
cd Addadshashanammu/<Tab><Tab>...    # tab-complete down to the executable
./fang-of-haynekhtnamet
```
**Learned:** tab completion saves a lot of typing; `find . -type f` works too.

## Magikarp Ground Mission
**Challenge:** SSH in and collect three flag pieces across directories.

```bash
ssh ctf-player@<host> -p <port>
ls; cat 1of3.flag.txt; cat instructions-to-2of3.txt
cd /; cat 2of3.flag.txt
cd ~; cat 3of3.flag.txt
```
**Learned:** moving around the filesystem with `cd /` and `cd ~`.
