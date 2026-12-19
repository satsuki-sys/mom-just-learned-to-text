#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner.

Writes a single text message (1-120 characters, UTF-8) to
/output/entry.txt: the funniest text a mom sends right after
learning to text.

The gag: she treats the family group chat like a private whisper,
blurts out a favoritism secret in all caps, asks how to delete it
in the very chat she just incriminated herself in, and signs off
like a letter.
"""

import os

LINE = (
    "DON'T TELL YOUR SISTER, YOUR POT ROAST IS BETTER THAN HERS. "
    "HOW DO I DELETE THIS FROM THE FAMILY GROUP CHAT? LOVE MOM"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
