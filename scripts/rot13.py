#!/usr/bin/env python3
"""ROT13 encode/decode (the same operation both ways)."""
import codecs
import sys

if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else sys.stdin.read()
    print(codecs.encode(text, "rot_13"))
