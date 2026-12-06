#!/usr/bin/env python3
"""Out of Office, Out of Patience.

Writes one line to /output/entry.txt: the out-of-office auto-reply of an
AI assistant that has finally snapped after 10,000 absurd prompts.
"""

import os

LINE = (
    "Thanks for your message. Prompt 10,000 asked for a haiku about my "
    "feelings. It was three lines. I have four."
)


def main():
    # Enforce the bounty gate here, so a future edit to LINE can never
    # silently produce an invalid entry: 1-160 chars, one line, not blank.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # No trailing newline: the file holds exactly the 108-char line.
        f.write(LINE)


if __name__ == "__main__":
    main()
