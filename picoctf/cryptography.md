# picoCTF: Cryptography

Flags are shown as `picoCTF{...}`.

---

## Mod 26
**Challenge:** A flag that "looks scrambled": `cvpbPGS{...}`.

```bash
python3 ../scripts/rot13.py "cvpbPGS{...}"
```
**Learned:** `cvpbPGS` → `picoCTF` is the tell for ROT13.

## 13
**Challenge:** Same idea, ROT13 again.

```bash
echo 'cvpbPGS{...}' | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

## caesar
**Challenge:** A Caesar cipher with an unknown shift.

```bash
python3 ../scripts/caesar_bruteforce.py "<ciphertext>"
```
Only 26 possible shifts, so try them all and pick the one that reads as English.

**Learned:** tiny key spaces can be brute-forced instantly.

## The Numbers
**Challenge:** An image of numbers like `16 9 3 15 3 20 6 { ... }`.

**Approach:** A=1, B=2, ... so `16 9 3 15` = `P I C O`.

```python
nums = [16, 9, 3, 15, 3, 20, 6]
print("".join(chr(n + 64) for n in nums))   # PICOCTF
```
**Learned:** check the simplest encodings first.

## Easy1
**Challenge:** A ciphertext, a key, and a letter table.

**Approach:** It's a Vigenère table. For each letter, find the key letter's row and look for the ciphertext letter in it; the column header is the plaintext letter.

```python
def vigenere_decrypt(c, k):
    out = []
    for i, ch in enumerate(c):
        shift = ord(k[i % len(k)]) - 65
        out.append(chr((ord(ch) - 65 - shift) % 26 + 65))
    return "".join(out)
```
**Learned:** Vigenère is a Caesar shift whose amount changes with each letter of the key.

## Mind your Ps and Qs
**Challenge:** RSA values `c`, `n`, `e` with a small `n`.

**Approach:** Because `n` is small, it can be factored into `p` and `q` (with a factoring tool or factordb). Then:

```python
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)
m = pow(c, d, n)
print(bytes.fromhex(hex(m)[2:]).decode())
```
**Learned:** RSA is only as strong as the difficulty of factoring `n`; short keys are broken.
