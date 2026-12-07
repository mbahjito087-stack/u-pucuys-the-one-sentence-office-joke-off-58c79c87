#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off: an original office-life one-liner.

Writes one original joke about office life, in exactly one sentence,
to /output/entry.txt (1-199 characters, one line).

The output directory follows $MAKEFUN_OUTPUT_DIR when the harness sets
it, and falls back to /output.

Run: python3 main.py
"""

import os

LINE = (
    "Our open-plan office was built to spark collaboration, and it worked: "
    "I now know Dave's entire divorce timeline, just not his last name."
)

DEFAULT_OUTPUT_DIR = "/output"
DEST_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 199


def main() -> None:
    text = LINE
    assert "\n" not in text, "entry must be a single line"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert "  " not in text, "entry must not contain a double space"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, DEST_NAME)
    with open(dest, "w", encoding="utf-8") as handle:
        handle.write(text)

    with open(dest, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == text, "entry.txt differs from the line after writing"
    print(f"wrote {dest} ({len(text)} chars, one line)")


if __name__ == "__main__":
    main()
