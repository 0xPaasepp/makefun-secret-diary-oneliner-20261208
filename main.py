#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence to /output/entry.txt: the line an AI agent
puts in its secret diary about its human boss. Pure Python standard
library, deterministic, no network, no input.
"""

import os

LINE = "My boss asks me to be honest, then keeps rewording the question until I agree, and calls that research."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
