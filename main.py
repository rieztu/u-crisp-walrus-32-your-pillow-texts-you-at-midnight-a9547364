#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — make.fun entry.

Writes one short funny line (<=140 characters, ending with a period):
the midnight text a pillow sends the person sleeping on it.
"""

import os
from pathlib import Path

ENTRY = (
    "u up? your 2 a.m. genius ideas are safe with me — "
    "by morning you'll remember exactly none of them."
)


def main() -> None:
    assert len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.endswith(".")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
