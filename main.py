#!/usr/bin/env python3
"""Entrypoint for "The One-Liner Room: Funniest Programmer Joke".

Writes a single hand-picked programmer one-liner to /output/entry.txt.

The joke was chosen from three hand-written candidates for the judge's
brief: a one-line programmer joke a programmer recognises from their own
week, whose punchline lands on the last few words, which is clear on a
first read, sounds like something a person would actually say, and keeps
every word working. The winner:

    My pull request was approved in thirty seconds, which is exactly
    how I know nobody read it.

The setup sounds like praise (a fast approval) and only the last words
reveal it as an accusation: the review was so fast nobody could have
read the code. No clichés, no explanation, no footnote needed.

The program is deterministic: it always writes the same single line,
validates it against the gate (1-140 characters, one line, UTF-8), and
writes the file with mode 0644.
"""

import os
import sys

# The chosen one-liner. Exactly one line, no trailing newline in the text
# itself; the file is written without a trailing newline so the gate counts
# exactly these characters.
ENTRY_TEXT = (
    "My pull request was approved in thirty seconds, "
    "which is exactly how I know nobody read it."
)

# Gate limits from the competition rules: /output/entry.txt must be UTF-8
# text of 1 to 140 characters, not only white space.
MIN_LENGTH = 1
MAX_LENGTH = 140

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the entry against the gate before anything is written."""
    if not isinstance(text, str):
        raise TypeError("entry must be a str, got %r" % type(text).__name__)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no line breaks allowed")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    length = len(text)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, outside the allowed %d-%d range"
            % (length, MIN_LENGTH, MAX_LENGTH)
        )
    # Must be encodable as UTF-8, as the gate requires.
    text.encode("utf-8")
    return length


def write_entry(path, text):
    """Write the single line to path, creating the directory if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # Write as UTF-8 with no trailing newline: the file content is exactly
    # the entry text, so its character count is the entry's character count.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # The gate reads the file; make it world-readable as specified.
    os.chmod(path, 0o644)
    # Round-trip check: what landed on disk must be byte-for-byte the text
    # we validated, otherwise fail loudly instead of shipping a surprise.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        on_disk = handle.read()
    if on_disk != text:
        raise ValueError(
            "round-trip mismatch: file holds %r, expected %r" % (on_disk, text)
        )
    return path


def main(argv=None):
    length = validate(ENTRY_TEXT)
    path = write_entry(OUTPUT_PATH, ENTRY_TEXT)
    print("wrote %d characters to %s" % (length, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
