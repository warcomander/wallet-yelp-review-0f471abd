"""One-line Yelp review, spoken by the wallet itself."""

import os

ENTRY = (
    "★★☆☆☆ I've kept every receipt: $47 gas-station sushi at 2:13 a.m., "
    "a meditation app renewing since March he never opens — I'm not his "
    "wallet, I'm the only witness who still shows up."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
