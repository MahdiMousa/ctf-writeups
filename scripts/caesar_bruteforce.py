#!/usr/bin/env python3
"""Print every Caesar shift (1-25) of the given text."""
import sys


def shift_text(text: str, n: int) -> str:
    out = []
    for ch in text:
        if ch.isupper():
            out.append(chr((ord(ch) - 65 + n) % 26 + 65))
        elif ch.islower():
            out.append(chr((ord(ch) - 97 + n) % 26 + 97))
        else:
            out.append(ch)
    return "".join(out)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: caesar_bruteforce.py <ciphertext>")
    text = " ".join(sys.argv[1:])
    for n in range(1, 26):
        print(f"{n:2}: {shift_text(text, n)}")
