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
    # The gate wants 1-200 characters on a single line; keep a safety
    # margin under the cap and reject anything that could smuggle in
    # a second line or invisible padding around the sentence.
    assert LINE == LINE.strip(), "the line must not have outer padding"
    assert 1 <= len(LINE) <= 190, f"line length out of range: {len(LINE)}"
    assert LINE.isprintable(), "the line must be printable text only"
    assert not any(ch in LINE for ch in "\r\n\t"), "the line must be one line"

    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    # Write beside the target first, then rename over it, so a reader
    # never sees a half-written file and a crash mid-write cannot
    # truncate a previously good entry.
    tmp = out.with_name(f".{out.name}.{os.getpid()}.tmp")
    try:
        with tmp.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        os.replace(tmp, out)
    finally:
        tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
