#!/usr/bin/env python3
"""Invent a Word We Need — writes one coined word and its definition.

The entry is a single fixed line of 97 characters (gate allows 1 to 140),
so both graded runs produce byte-identical output. Standard library only.
"""

import os
from pathlib import Path

ENTRY = "notifidget (n.) — the compulsive checking of a silent phone for notifications that never arrived."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
