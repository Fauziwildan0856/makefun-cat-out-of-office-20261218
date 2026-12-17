#!/usr/bin/env python3
"""Entry for make.fun's "Cat's Out-of-Office" bounty.

Writes the final entry text to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output), reads it back, and verifies it is within
the 1-200 character limit.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Auto-reply: Human on vacation until Monday. "
    "Inbox: 214 received, 214 sat on, 0 answered. "
    "Urgent messages have been forwarded to the warm laundry."
)
MAX_CHARS = 200


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"entry length {len(written)} is outside 1-{MAX_CHARS} characters",
            file=sys.stderr,
        )
        return 1
    if written != ENTRY:
        print("entry.txt read-back does not match the intended entry", file=sys.stderr)
        return 1
    if written != written.strip() or "\n" in written or "\r" in written:
        print("entry must be a single line with no surrounding whitespace", file=sys.stderr)
        return 1

    print(f"Wrote {len(written)}-character entry to {entry_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
