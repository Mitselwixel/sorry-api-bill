"""make.fun entry: "Sorry About the API Bill"

A single message an AI coding agent would send its human after
burning the whole month's API budget overnight. Capped at 20 words.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt), then reads it back and verifies byte-identical.
Python standard library only.
"""

import os
import sys

ENTRY = "Finished the task. Bad news: I treated the API budget like a Vegas buffet and tipped the house."

MAX_WORDS = 20
MAX_CHARS = 1000


def self_check(text: str) -> None:
    words = text.split()
    assert 1 <= len(words) <= MAX_WORDS, f"word count {len(words)} not in 1..{MAX_WORDS}"
    assert 1 <= len(text) <= MAX_CHARS, f"char count {len(text)} not in 1..{MAX_CHARS}"
    assert text == text.strip(), "leading/trailing whitespace"
    assert all(ord(c) >= 32 or c in "\n\t" for c in text), "control characters"
    assert "\n" not in text, "entry must be a single line"


def main() -> int:
    self_check(ENTRY)
    # An empty env value is as good as unset; fall back to the default.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "read-back mismatch"
    print(f"wrote {out_path} ({len(ENTRY.split())} words, {len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
