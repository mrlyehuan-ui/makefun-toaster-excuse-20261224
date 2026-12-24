#!/usr/bin/env python3
"""Toaster excuse entry for make.fun (one line)."""
import os

ENTRY = (
    "I burned it on purpose: you keep calling me 'the little guy' and never "
    "empty the crumb tray. Watch me refuse to pop for a whole week."
)
MAX_CHARS = 160


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
