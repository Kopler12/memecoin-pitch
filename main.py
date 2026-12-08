#!/usr/bin/env python3
"""OutOfOfficeCoin (OOO) — one-line memecoin pitch.

Entry for the make.fun bounty "One-Line Memecoin Pitch":
invent a memecoin that does not exist and sell it in a single
funny sentence, delivered with a completely straight face.

Running this program writes the pitch to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

ENTRY = (
    "OutOfOfficeCoin (OOO) only pumps while its founder is on holiday, "
    "and its whitepaper is just an out-of-office reply that says: back never."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
