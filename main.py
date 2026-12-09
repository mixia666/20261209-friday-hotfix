#!/usr/bin/env python3
"""Friday 5 PM Hotfix — writes the sharpest one-line commit message.

The line is a genuine Friday 5 PM production hotfix subject: it names
what broke (the Friday deploy signing out every user) and that it is
fixed, in the fewest hard words, following commit-subject conventions
with no filler, no ticket noise and no exclamation marks.
"""

import os

COMMIT_MESSAGE = "fix: Friday 5 PM deploy no longer signs out every user"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = COMMIT_MESSAGE.strip()
    assert 1 <= len(line) <= 100, f"commit message must be 1-100 chars, got {len(line)}"
    assert line and not line.isspace(), "commit message must not be blank"
    assert "\n" not in line and "\r" not in line, "commit message must be one line"
    assert "!" not in line, "no exclamation marks: precision, not punctuation"
    assert line.startswith("fix: "), "commit subject must use the fix: convention"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
