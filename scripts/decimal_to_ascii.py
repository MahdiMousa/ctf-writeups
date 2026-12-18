#!/usr/bin/env python3
"""Convert space/newline-separated decimal ASCII codes to text."""
import sys

if __name__ == "__main__":
    data = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else sys.stdin.read()
    print("".join(chr(int(n)) for n in data.split() if n.isdigit()))
