"""One-line Yelp review, spoken by the wallet itself."""

import os

ENTRY = (
    "★★☆☆☆ I've kept every receipt: $47 gas-station sushi at 2:13 a.m., "
    "a meditation app renewing since March he never opens — I'm not his "
    "wallet, I'm the only witness who still shows up."
)


def validate(entry: str) -> str:
    """Gate mirror: one UTF-8 line of 1-199 characters, not only space."""
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry is {len(entry)} characters, cap is 199")
    if "\n" in entry or not entry.strip():
        raise ValueError("entry must be a single non-blank line")
    return entry


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(validate(ENTRY) + "\n")


if __name__ == "__main__":
    main()
