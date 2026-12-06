#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review entry.

Writes one sentence (max 240 characters), a restaurant review of the Moon
as if just eaten there — verdict, complaint, recommendation, atmosphere
and the bill, all in one breath — to /output/entry.txt.
"""

import os

REVIEW = (
    "Lunar dust in every course, a wine list of one recycled-water bottle, "
    "and a bill that sent my wallet into escape velocity \u2014 yet I'd book "
    "the window seat again, because no restaurant on Earth serves dinner "
    "with Earth hanging in the window."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 240, f"review must be 1-240 chars, got {len(text)}"
    assert "\n" not in text, "review must be a single line"
    assert text.count(".") == 1 and text.endswith("."), (
        "review must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
