"""Pillow Restraining Order — 5 A.M. alarm clock text for make.fun.

makefun anchor cd1a556d10ff66178bc6edb147ad2fefd5164e16 round 34832623
Territory: the bed/pillow as a legal opponent; cheerful smug appliance voice.
Gate: one line, 1-140 characters, ending with a period.
"""

import os
from pathlib import Path

# Winner of the DUEL.md table (24/25), beats stock archetypes in both orders.
ENTRY = "Good morning. Your pillow has filed a restraining order, effective immediately."


def validate(text):
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-140")
    return text


def main():
    text = validate(ENTRY)
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
