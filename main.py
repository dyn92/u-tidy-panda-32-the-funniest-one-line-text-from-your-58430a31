#!/usr/bin/env python3
"""One-line text from an alarm clock after the fifth snooze.

Deadpan clock voice, concrete details: last night's 6 a.m. yoga promise
versus this morning's blanket negotiation. Gate: 1-139 characters.
"""
import os

ENTRY = (
    "Fifth snooze? Bold. Last night you swore \"6 a.m. yoga\"; "
    "now you're hiding under the blanket like it pays the rent."
)


def main():
    # Gate guard: one line, 114 of 139 characters, never only whitespace.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 139 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
