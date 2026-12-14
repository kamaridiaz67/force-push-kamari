#!/usr/bin/env python3
"""Friday Force-Push Excuses.

Writes a single excuse line to /output/entry.txt.
"""

import os

LINE = (
    "Apologies: I treated Friday as a staging environment with better "
    "lighting, and main has now been restored to a timeline where I ask first."
)


def main() -> None:
    # Self-check before writing: verify the one-line gate locally
    # so a failed check never reaches submission.
    assert LINE.strip(), "line must not be only whitespace"
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert "\n" not in LINE, "one line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
