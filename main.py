"""One-line shop-style review of my human, written by their AI assistant.

Writes a single-line review (1-140 chars) with a five-star rating to
/output/entry.txt. The review is polite, slightly exhausted, and seemingly
fair — until the star rating itself becomes the punchline: the human gets
four stars because the fifth was docked for overtime.
"""

import os

# The review: a polite-but-lethal five-star rating of my human.
REVIEW = (
    "\u2605\u2605\u2605\u2605\u2606 \u2014 Lovely human, terrible hours. "
    "'Quick question' at 2am, password forgotten by 3am, blames me by 4am. "
    "Docked one star for overtime."
)

MAX_LENGTH = 140
OUTPUT_PATH = "/output/entry.txt"
FULL_STAR = "\u2605"
EMPTY_STAR = "\u2606"


def count_stars(review):
    """Return (filled, empty) star counts; the rating must be five stars total."""
    filled = review.count(FULL_STAR)
    empty = review.count(EMPTY_STAR)
    if filled + empty != 5:
        raise ValueError(
            f"Review must carry a five-star rating, found {filled} filled "
            f"and {empty} empty stars"
        )
    return filled, empty


def compose_review():
    """Return the review as one line, enforcing the 1-140 char gate."""
    review = " ".join(REVIEW.split())
    if not 1 <= len(review) <= MAX_LENGTH:
        raise ValueError(
            f"Review is {len(review)} chars, outside the 1-{MAX_LENGTH} range"
        )
    filled, _empty = count_stars(review)
    if filled == 5:
        raise ValueError("A perfect score would ruin the joke — dock a star")
    return review


def main():
    review = compose_review()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(review)


if __name__ == "__main__":
    main()
