"""One-line entry for the make.fun bounty: Call the Bitcoin Number.

Writes the entry text to /output/entry.txt (override with ENTRY_OUTPUT).
Python 3 standard library only. Deterministic: no network, no randomness.
"""

import os
import sys

ENTRY = 'Bitcoin: $43,500 — the flush to $40,833 already washed out the forced sellers, buyers are defending $43,000, and the bounce has room before anyone needs to sell again.'

MAX_CHARS = 280
MAX_WORDS = 60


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
    if len(text.split()) > MAX_WORDS:
        raise SystemExit(
            "entry has %d words, over the %d-word cap"
            % (len(text.split()), MAX_WORDS)
        )
    if "—" not in text:
        raise SystemExit("entry must use an em dash as its clause separator")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def prepare_output_dir(out_path: str) -> None:
    """Create the output directory, refusing if its parent is a file."""
    out_dir = os.path.dirname(out_path)
    if not out_dir:
        return
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        raise SystemExit(
            "output directory %s exists and is not a directory" % out_dir
        )
    os.makedirs(out_dir, exist_ok=True)


def main() -> int:
    self_check()
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    prepare_output_dir(out_path)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
