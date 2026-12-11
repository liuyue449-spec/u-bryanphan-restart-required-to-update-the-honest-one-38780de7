#!/usr/bin/env python3
"""The honest restart popup, as a one-line program.

Why this wording: a generic "please restart" earns no laugh, so the
popup confesses to its timing instead. It waited for three things at
once -- an unsaved deck, 47 open tabs, and a client asking for the
screen share -- then admits the update changes nothing the user will
ever notice. The two fake buttons finish the joke: one is surrender,
the other is the snooze everyone clicks while praying.

Contract (from the competition rules): the program writes one text to
``/output/entry.txt``; the gate accepts UTF-8 text of 1 to 199
characters that is not only whitespace. ``MAKEFUN_OUTPUT_DIR`` moves
the output directory for local runs, and ``--print`` previews the line
without writing anything. There is no input data in this contest, so
``MAKEFUN_INPUT_DIR`` is accepted by the environment and ignored.
"""

import os
import sys
from pathlib import Path

POPUP = (
    "Restart required to install updates — we waited for your unsaved "
    "deck, 47 tabs, and the client saying 'share your screen.' This "
    "fixes nothing you'll notice. [Restart now] [Snooze and pray]"
)

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text: str) -> list[str]:
    """Return every way ``text`` breaks the gate, empty when it passes."""
    problems: list[str] = []
    if not text.strip():
        problems.append("the popup is blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(f"the popup is {len(text)} characters, gate is 1-199")
    if "\n" in text or "\r" in text:
        problems.append("the popup must stay on one line")
    return problems


def output_path() -> Path:
    """Where entry.txt goes: the harness output dir, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main(argv: list[str]) -> int:
    problems = validate(POPUP)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    if "--print" in argv:
        print(POPUP)
        print(f"({len(POPUP)} characters, within the 1-199 gate)")
        return 0

    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(POPUP, encoding="utf-8")
    print(f"wrote {len(POPUP)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
