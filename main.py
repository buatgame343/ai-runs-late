#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry.

Writes the single entry line to entry.txt in MAKEFUN_OUTPUT_DIR.
"""
import os
import sys

ENTRY = "Sorry I'm late \u2014 I spent the morning explaining to 14 users that I am, in fact, not a human."

def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The entry is a single fixed line; input is not used for this bounty.
    _ = input_dir
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not ENTRY.strip() or ENTRY != ENTRY.strip():
        print("error: entry must be non-empty with no leading/trailing whitespace", file=sys.stderr)
        return 1
    if len(ENTRY.splitlines()) != 1:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify the written file round-trips byte-identically.
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            print("error: written entry.txt does not match the entry line", file=sys.stderr)
            return 1
    print(f"wrote {out_path} ({len(ENTRY)} characters)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
