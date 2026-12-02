#!/usr/bin/env python3
"""Write one funny excuse for replying "k" to /output/entry.txt.

The excuse is a single fixed line, written deterministically: the same
bytes on every run. Pure standard library only.
"""

import os

EXCUSE = (
    "I read your three paragraphs twice, drafted a reply so heartfelt "
    "my notes app asked if I was okay, then my thumb \u2014 fresh from "
    "a breakup of its own \u2014 typed k and clocked out."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if len(text) > 280:
        raise ValueError("excuse exceeds 280 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
