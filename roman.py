#!/usr/bin/env python3
"""roman - Convert between Arabic and Roman numerals. Zero deps."""
import sys

VALS = [(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]

def to_roman(n):
    result = ""
    for val, sym in VALS:
        while n >= val:
            result += sym; n -= val
    return result

def from_roman(s):
    s = s.upper()
    lookup = {sym: val for val, sym in VALS}
    lookup.update({'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000})
    total, prev = 0, 0
    for c in reversed(s):
        v = lookup[c]
        if v < prev: total -= v
        else: total += v
        prev = v
    return total

def main():
    if len(sys.argv) < 2:
        print("Usage: roman.py <number|numeral>"); sys.exit(1)
    arg = sys.argv[1]
    try:
        n = int(arg)
        print(to_roman(n))
    except ValueError:
        print(from_roman(arg))

if __name__ == "__main__":
    main()
