#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single release-note line for an everyday habit (47 open browser
tabs) to /output/entry.txt. Python standard library only: no file reads,
no network access, no randomness. Output is fully deterministic.
"""

import os

VERSION = "v1.2.7"
BUG = "Fixed 47 open browser tabs."
BEAT_ONE = "Tab 47 was the recipe."
BEAT_TWO = "The other 46 were also the recipe."

EXPECTED_LENGTH = 94


def assemble_parts():
    """Return the release-note fragments in display order."""
    return [VERSION, "—", BUG, BEAT_ONE, BEAT_TWO]


def build_line():
    parts = assemble_parts()
    return " ".join(parts)


def validate_line(line):
    """Enforce the competition's output contract before writing."""
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert len(line) == EXPECTED_LENGTH, "entry length drifted"
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"


def main():
    line = build_line()
    validate_line(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
