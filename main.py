#!/usr/bin/env python3
"""The Office One-Liner Open — the entry program.

One short joke about office life, at most 280 characters: a boss
"unblocks" a blocked engineer by scheduling a meeting about being
blocked - forty-five minutes, eight people, zero unblocking. Picked
from 10 drafted candidates against the judge brief (squarely about
working life first, then an earned twist, fresh voice with no stock
lines, tight, sounding like a real coworker) and revised once.

Deterministic: the same joke on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "I told my boss I was blocked, so he unblocked me with a meeting "
    "about being blocked - forty-five minutes, eight people, zero "
    "unblocking."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-280 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    print(write_entry())
