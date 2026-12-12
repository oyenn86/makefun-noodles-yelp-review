#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

make.fun entry (program/v1): prints exactly one Yelp-style review line,
spoken in the first person by a single pack of instant noodles about the
person who keeps boiling it at 2 a.m. instead of going to bed.

The program writes the line to /output/entry.txt (UTF-8, one line,
no trailing newline) and echoes it to stdout with a newline. The line is
a fixed constant, so every run produces byte-identical output.
"""

import os

# One-star Yelp review from the noodles' point of view. 129 characters:
# a precise time (2:17 a.m.), the unwashed mug, the keyboard, the 3 a.m.
# regret -- and the payoff lands as a consequence of the setup:
# the noodles themselves are the regret.
REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 He boiled me at 2:17 a.m. in an unwashed mug, "
    "ate me over a keyboard, and blamed me for his 3 a.m. regret. "
    "I am the regret."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = REVIEW
    # Gate checks, enforced before writing anything: the sealed scorer
    # requires UTF-8 text of 1-199 characters, a single line, and not
    # only whitespace. A trailing newline would count against the limit,
    # so the file is written with newline="" and no "\n" appended.
    assert 1 <= len(text) <= 199, "review must be 1-199 characters"
    assert "\n" not in text and "\r" not in text, "review must be one line"
    assert text.strip(), "review must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
