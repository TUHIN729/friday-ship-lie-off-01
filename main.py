#!/usr/bin/env python3
"""Friday Ship Lie-Off entry.

Writes one line -- the most convincing lie a developer tells themselves
right before shipping on a Friday -- to /output/entry.txt.
"""

import os

LINE = "It's Friday 4:58, the pipeline's green, the one red test is flaky, and the rollback plan is just me, awake, all weekend."

# The sealed gate requires 1-140 characters of UTF-8 text, not only
# whitespace. Fail loudly here rather than ship an invalid entry.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
assert LINE.strip() == LINE and LINE.strip(), "line must not be blank or padded"

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of /output, never the directory itself:
    # the grader mounts it root-owned.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
