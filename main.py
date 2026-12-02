#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to /output/entry.txt.

Stdlib only. Deterministic: writes the same line every run.
"""
import os

ENTRY = "Seven days, no water. You charged your phone every night. Noted."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
