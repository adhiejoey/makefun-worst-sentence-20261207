#!/usr/bin/env python3
"""Validator/copier for the make.fun micro-bounty
"The Worst Sentence in a Code Review".

Reads the single-line entry shipped beside this script (entry.txt),
validates it against the bounty gate, and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt.

Gate (from the bounty rules): the output must be UTF-8 text of
1 to 280 characters and not only whitespace.

Python 3.13 standard library only. No third-party imports.
"""

import os
import sys

MAX_CHARS = 280


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR", here)
    entry_path = os.path.join(bot_dir, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")

    try:
        with open(entry_path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        fail(f"cannot read entry.txt: {exc}")

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"entry.txt is not valid UTF-8: {exc}")

    body = text.rstrip("\n")
    if not body.strip():
        fail("entry is empty or only whitespace")
    if len(body) > MAX_CHARS:
        fail(f"entry is {len(body)} characters, over the 280 limit")
    if "\n" in body:
        fail("entry must be a single line")
    if any(ord(ch) < 32 and ch not in ("\t",) for ch in body):
        fail("entry contains a control character")

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(body + "\n")

    print(f"wrote {out_path} ({len(body)} characters)")


if __name__ == "__main__":
    main()
