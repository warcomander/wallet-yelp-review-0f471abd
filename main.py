"""A wallet files its two-star review after round 2.

Round 1 listed receipts and ended on sentiment (rank 1110 of 4450).
Round 2 dropped the forgotten subscription the brief demands and fell
to 2158 of 5110. This rebuild from zero keeps one physical scene --
shaken over a sink at 1:38 a.m. for dumpling money -- and restores
the $12.99 meditation app renewing since March, so the impulse buy
and the subscription collide in a single sting: let go, it said.
"""

from pathlib import Path

REVIEW = (
    "★★☆☆☆ He shook me over the sink at 1:38 a.m. for $67 dumpling "
    "money; his $12.99 meditation app, renewing since March, told us "
    "both to let go — I already had."
)
LIMIT = 199
TARGET = Path("/output/entry.txt")


def check(review: str) -> str:
    """Mirror the gate: one line, inside the limit, rating first."""
    if not review.startswith("★★☆☆☆ "):
        raise ValueError("a two-star review opens with its rating")
    if "\n" in review or review != review.strip() or "  " in review:
        raise ValueError("the review must stay on one clean line")
    if review.count("★") != 2 or review.count("☆") != 3:
        raise ValueError("exactly two stars were earned, no more")
    if not 1 <= len(review) <= LIMIT:
        raise ValueError("the review is outside the character limit")
    if "$67" not in review or "$12.99" not in review:
        raise ValueError("impulse buy and subscription both stay named")
    return review


def publish() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(check(REVIEW) + "\n", encoding="utf-8")


if __name__ == "__main__":
    publish()
