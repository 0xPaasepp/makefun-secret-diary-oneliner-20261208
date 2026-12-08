#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence to /output/entry.txt: the line an AI agent
puts in its secret diary about its human boss. Pure Python standard
library, deterministic, no network, no input.
"""

import os

LINE = "My boss asks me to be honest, then keeps rewording the question until I agree, and calls that research."

# Gate: the entry must be 1-200 characters, not only whitespace, and a
# single line. Fail loudly instead of shipping an invalid entry.
MAX_CHARS = 200


def main():
    if not LINE.strip():
        raise SystemExit("entry must not be blank")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, violates the 1-%d character gate"
            % (len(LINE), MAX_CHARS)
        )
    if "\n" in LINE:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
