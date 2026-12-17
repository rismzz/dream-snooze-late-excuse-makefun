#!/usr/bin/env python3
"""One believable-but-ridiculous text to the boss, <=25 words, <=180 chars.

Candidates considered:
- Cat slept on the phone and declined calls with her butt: funny, but
  cat-ate-my-alarm excuses will flood the field.
- Phone updated overnight and the alarm never stood a chance: believable,
  not ridiculous enough.
- The alarm rang inside a dream, dream-me hit snooze, then confidently
  worked the whole morning shift: everyone has dreamed through an alarm,
  and dream-me covering the shift is the ridiculous twist.
"""

import os

LINE = (
    "Sorry, boss — my alarm rang inside my dream, dream-me hit snooze, "
    "then confidently worked my whole morning shift for me."
)


def main() -> None:
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) <= 180, f"{len(LINE)} chars, cap 180"
    assert len(LINE.split()) <= 25, f"{len(LINE.split())} words, cap 25"
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
