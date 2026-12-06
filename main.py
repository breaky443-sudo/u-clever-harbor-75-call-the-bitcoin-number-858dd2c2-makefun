"""One-line entry for the make.fun bounty: Call the Bitcoin Number.

Writes the entry text to /output/entry.txt (override with ENTRY_OUTPUT).
Python 3 standard library only. Deterministic: no network, no randomness.
"""

import os
import sys

ENTRY = 'Bitcoin: $43,500 — the flush to $40,833 already washed out the forced sellers, buyers are defending $43,000, and the bounce has room before anyone needs to sell again.'

MAX_CHARS = 280


def self_check() -> None:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry length %d outside 1..%d" % (len(text), MAX_CHARS)
        )
    if text != text.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if "  " in text:
        raise SystemExit("entry contains consecutive spaces")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> int:
    self_check()
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
