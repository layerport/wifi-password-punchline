#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint -- make.fun entry.

Writes exactly one single-line joke about Wi-Fi passwords to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).

The joke is a fixed, hand-written line. The program is fully
deterministic: no network, no randomness, no clock, stdlib only.
"""

from __future__ import annotations

import os
import stat
from pathlib import Path

# The entry: one line about Wi-Fi passwords. The punchline turns on the
# router itself -- the password is taped under it, in handwriting so bad
# even its author cannot read it. Security through illegibility.
JOKE = (
    "The Wi-Fi password is taped under the router in my handwriting, "
    "which even I can't read. The network has never been safer."
)


def entry_path() -> Path:
    """Return the path of entry.txt inside the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    # Gate check, mirroring the competition's own gate: 1 to 140
    # characters, not only whitespace. Fail loudly rather than
    # shipping an entry the sealed scorer would refuse.
    if not 1 <= len(JOKE) <= 140 or not JOKE.strip():
        raise SystemExit("entry joke fails the 1-140 character gate")
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write the joke exactly as-is: no trailing newline, UTF-8.
    path.write_bytes(JOKE.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
