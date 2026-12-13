#!/usr/bin/env python3
"""One-line product review of being human.

Draft candidates considered:
- Excellent graphics, but the character needs eight hours charging,
  cries at songs, and forgot why he entered the kitchen.
- Amazing graphics, but my back files a complaint every morning and
  feelings update without permission.
- Beautiful graphics, terrible maintenance: knees forecast weather,
  brain forgets passwords, and one awkward memory replays nightly.

The winner packs three specific, everyday human bugs (weather knees,
password amnesia, 3am embarrassment replay) into one product-review
frame, then lets the two-star rating land as the punchline.
"""

import os

REVIEW = (
    "Beautiful graphics, terrible maintenance: knees forecast weather, "
    "brain forgets passwords, and one embarrassing memory replays "
    "nightly at 3am: \u2605\u2605\u2606\u2606\u2606"
)


def main() -> None:
    # Gate: 1-180 chars, single sentence of <=25 words, star rating last.
    assert 1 <= len(REVIEW) <= 180
    assert len(REVIEW.split()) <= 25
    assert REVIEW.endswith("\u2606")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
