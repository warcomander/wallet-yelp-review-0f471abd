"""One-line entry: writes the line to /output/entry.txt."""

import os

ENTRY = '★☆☆☆☆ I held the rent money for exactly 6 hours. Then came $180 shoes, no concert ticket, and him shaking me over the sink like the difference was stuck in my lining.'
CAP = 199


def main() -> None:
    if not 1 <= len(ENTRY) <= CAP or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-blank line within the cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
