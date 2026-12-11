#!/usr/bin/env python3
"""Write the one-line honest restart popup to the output directory.

The competition gate accepts UTF-8 text of 1 to 199 characters that is
not only whitespace. This first version keeps the whole job in one
small function: check the line, then write it.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Restart required to install updates. We waited until you had "
    "unsaved work and dozens of tabs open. [Restart now] [Remind me later]"
)
MAX_CHARS = 199


def main() -> int:
    if not LINE.strip():
        print("entry line is empty", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(f"entry line is {len(LINE)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry line must be a single line", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
