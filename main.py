#!/usr/bin/env python3
"""OutOfOfficeCoin (OOO) — a one-line memecoin pitch.

The joke: a coin whose entire value proposition is its founder
being permanently unavailable. It only goes up while nobody is
home to ruin it, and its whitepaper is an auto-reply.

Running this program writes the pitch to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# The pitch, one sentence, straight-faced: a coin that treats
# annual leave as its core technology and ghosting as its roadmap.
ENTRY = (
    "OutOfOfficeCoin (OOO) moons every time its founder goes on holiday, "
    "and its whitepaper is one auto-reply that reads: back never, stop emailing."
)


def main() -> None:
    # The gate wants a single line of 1-160 UTF-8 characters, so
    # refuse to write anything that would fail it before we touch disk.
    if not (1 <= len(ENTRY) <= 160) or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError(f"entry fails the 1-160 character gate: {len(ENTRY)!r}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
