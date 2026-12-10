#!/usr/bin/env python3
"""Your Session Has Expired: the one-line version that hurts.

Writes one line to /output/entry.txt: the familiar 'your session has
expired, please log in again' notice, rewritten to be as funny and as
painful as possible. Deterministic: the same line, the same bytes,
every run.

The output is pinned: the program checks the exact byte count and the
sha256 of what it is about to write, and refuses to write anything
else. The gate allows 1 to 199 characters; this line is 145, plus its
newline it is 148 bytes.
"""

import hashlib
import os
import sys

LINE = "Your session has expired. Please log in again: the site saved your password, your preferences, your soul \u2014 everything except the thing you typed."
EXPECTED_SHA256 = "9cf6c6064ed4000a92b8aba954c9809354c945423549b978061d4946497440ed"
EXPECTED_BYTES = 148


def verify(data: bytes) -> bool:
    """Check the pinned byte count and sha256 before anything is written."""
    if len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: {len(data)} != {EXPECTED_BYTES}",
              file=sys.stderr)
        return False
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("sha256 mismatch", file=sys.stderr)
        return False
    return True


def main() -> int:
    data = (LINE + "\n").encode("utf-8")
    if not 1 <= len(LINE) <= 199:
        print("line length out of gate range", file=sys.stderr)
        return 1
    if not verify(data):
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
