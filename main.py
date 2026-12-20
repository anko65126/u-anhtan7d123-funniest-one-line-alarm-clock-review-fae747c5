"""Writes the one-line alarm clock review entry."""

import os

REVIEW = (
    "Five stars for the 6:30 shriek, one star for the snooze button "
    "I have pressed 412 times; it works perfectly, which is exactly the problem."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
