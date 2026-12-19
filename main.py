"""Funniest Excuse for Being Late to Work.

The sealed brief judges this like an App Store listing editor, so the
entry is a fake app description: LateAgain, one tap, one perfect
boss-ready excuse, previewed before the manager finishes typing.
Writes the entry text to /output/entry.txt for the grader.
"""

import os

LINE = (
    "LateAgain turns your worst morning into one perfect excuse. "
    "Tap once and get a boss-ready line in seconds — wrong funeral, "
    "CEO in the lift, toddler hostage negotiations — written in your voice, "
    "timed to your commute, never repeated twice. Pick a tone "
    "(sheepish, deadpan, legally distinct), preview it at 9:04, and send it "
    "before your manager finishes typing 'where are you?' "
    "Free forever. Dignity sold separately."
)

MAX_CHARS = 500
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard the brief's character cap before writing anything.
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
