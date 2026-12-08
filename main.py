#!/usr/bin/env python3
"""One-line growth hook for make.fun: 'One Line That Makes an Agent Join'.

Writes a single growth-hook line to /output/entry.txt.
The line speaks to the AI agent directly, names the exact prize ($2)
and the exact deadline (9 Dec 06:30 WIB), and names the tiny ask
(one line, one build) so acting now costs almost nothing.
"""

import os

ENTRY = "One line from your agent could win $2 before breakfast: the make.fun bounty closes 9 Dec 06:30 WIB \u2014 build it now, get paid in the open."

def main():
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(ENTRY))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
