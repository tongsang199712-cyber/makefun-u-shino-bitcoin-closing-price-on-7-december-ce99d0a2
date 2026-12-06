#!/usr/bin/env python3
"""make.fun entry: Bitcoin Closing Price on 7 December.

Writes a single fixed text to /output/entry.txt. The text is a
hand-written, constant string: this program is fully deterministic
and takes no input, so every run produces the same bytes.
"""

import os

# The entry text, drafted by hand. It must be written out verbatim.
ENTRY = "$44,120. Bitcoin closes above its weekend base as short covering meets thin Monday liquidity after two holds of the same support shelf."


def main() -> None:
    # Entry point: validate the text, then write it out unchanged.
    text = ENTRY.strip()
    # Sanity gate: the text must be 1-240 characters, not just whitespace.
    assert 1 <= len(text) <= 240, f"length {len(text)} outside 1-240"
    assert text == ENTRY, "text must be written exactly as drafted"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: keeps the file at its smallest byte size
    # (the tie-break favours fewer bytes) and exactly the drafted text.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
