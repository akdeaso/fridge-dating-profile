#!/usr/bin/env python3
"""Write the fridge's dating profile to entry.txt (1 line, 1-200 chars)."""
import os, sys
from pathlib import Path
LINE = ("34, green flag: cooks for two; red flag: 2:17 AM, shredded cheese "
        "by the handful in my light—swipe right, this raccoon needs a "
        "co-signer and I need a witness.")
def validate(line: str) -> bool:
    """One non-blank printable line, no edge whitespace, at most 200 chars."""
    return (bool(line.strip()) and line == line.strip() and len(line) <= 200
            and "\n" not in line and "\r" not in line and line.isprintable())
def main() -> int:
    if not validate(LINE):
        print("entry line breaks the rules", file=sys.stderr); return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
