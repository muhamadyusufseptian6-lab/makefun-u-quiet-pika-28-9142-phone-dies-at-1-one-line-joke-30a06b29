#!/usr/bin/env python3
"""Write one single-line joke about a phone dying at 1% battery."""
import os
import sys

ENTRY = "My phone hit 1% mid-text, so I typed 'sorry' \u2014 it died after 'so', and now she thinks that's my whole apology."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    text = ENTRY
    if not (1 <= len(text) <= 140) or "\n" in text or not text.strip():
        print(
            f"entry fails the 1-140 char one-line gate "
            f"(got {len(text)} chars, newline={chr(10) in text}, "
            f"blank={not text.strip()})",
            file=sys.stderr,
        )
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
