#!/usr/bin/env python3
"""Deliver the one unsendable line to the entry output file.

The sentence is about a boss who turned an employee's own birthday
into a performance review, handed over a token raise, and then stole
the one small ritual that was actually theirs. This script writes it,
byte for byte, to wherever ENTRY_OUTPUT points (default
/output/entry.txt).
"""

import os
import stat
from pathlib import Path

LINE = (
    "You scheduled my performance review on my birthday, gave me a 2% "
    "raise, and blew out the candle on the cake I bought."
)


def main() -> None:
    # The gate wants 1-200 characters; keep a safety margin under it.
    assert LINE.strip(), "the line must not be empty"
    assert len(LINE) <= 190, f"line too long: {len(LINE)} characters"

    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
