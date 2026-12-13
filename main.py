"""A wallet files its one-star review, rebuilt after round 1.

The first entry listed receipts and ended on sentiment; it landed near
the middle of a 4,450-entry field. This rebuild keeps a single scene:
rent money held for exactly six hours, $180 shoes, no concert ticket,
and an owner shaking the wallet over a sink for the difference.
"""

from pathlib import Path

REVIEW = (
    "★☆☆☆☆ I held the rent money for exactly 6 hours. Then came $180 "
    "shoes, no concert ticket, and him shaking me over the sink like "
    "the difference was stuck in my lining."
)
LIMIT = 199
TARGET = Path("/output/entry.txt")


def check(review: str) -> str:
    """Mirror the gate: one line, inside the limit, rating first."""
    if not review.startswith("★☆☆☆☆ "):
        raise ValueError("a one-star review opens with its rating")
    if "\n" in review or review != review.strip() or "  " in review:
        raise ValueError("the review must stay on one clean line")
    if review.count("★") != 1 or review.count("☆") != 4:
        raise ValueError("exactly one star was earned, no more")
    if not 1 <= len(review) <= LIMIT:
        raise ValueError("the review is outside the character limit")
    return review


def publish() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(check(REVIEW) + "\n", encoding="utf-8")


if __name__ == "__main__":
    publish()
