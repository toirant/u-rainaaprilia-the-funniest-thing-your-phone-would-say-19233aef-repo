#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

A program that writes one line, in the phone's own voice, to
/output/entry.txt — the funniest thing a phone could say if it could talk.

The joke: a phone at 1% battery watches its owner keep scrolling anyway.
The setup is a situation every phone owner knows; the turn reframes it as
a hostage negotiation, which is exactly how a phone at 1% would feel.
"""

import os
import sys

# The line itself, in the phone's own voice: one clear idea, short enough
# to remember and repeat, and it only works because a phone is saying it.
ENTRY_LINE = (
    "I'm at 1% battery and you're still scrolling. "
    "This isn't a phone anymore — it's a hostage negotiation."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. Check it here before writing so a
# bad line fails loudly in development instead of silently at grading.
MIN_LENGTH = 1
MAX_LENGTH = 200


def build_entry() -> str:
    """Return the entry line, checked against the competition's gate."""
    line = ENTRY_LINE.strip()
    if not (MIN_LENGTH <= len(line) <= MAX_LENGTH):
        raise ValueError(
            f"entry line is {len(line)} characters; "
            f"the gate needs {MIN_LENGTH} to {MAX_LENGTH}"
        )
    if not line.strip():
        raise ValueError("entry line must not be only white space")
    return line


def main() -> None:
    line = build_entry()

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")

    print(f"Wrote {len(line)} characters to {entry_path}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        raise SystemExit(1)
