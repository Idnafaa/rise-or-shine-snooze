#!/usr/bin/env python3
"""
Snooze excuse, argued like a contract dispute.

The alarm issued two instructions joined by "and"; the sleeper accepts
the first, then bills the second at nine minutes. That gap between
rising and shining is the whole joke, so the line ends on it.
"""

import os

ALARM_ORDER = 'The alarm said "rise and shine,"'
LOOPHOLE = "but legally I'm only obligated to do one,"
PRICE = "and shining takes nine more minutes."


def excuse() -> str:
    """The full defence, in the order a half-asleep lawyer would plead it."""
    return f"{ALARM_ORDER} {LOOPHOLE} {PRICE}"


def run() -> None:
    text = excuse()
    # Gate: exactly one line, 120 characters at most.
    assert 1 <= len(text) <= 120, len(text)
    assert "\n" not in text and text.strip() == text
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    run()
