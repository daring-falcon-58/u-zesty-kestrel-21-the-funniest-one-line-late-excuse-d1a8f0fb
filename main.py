"""The Funniest One-Line Late Excuse — entry program.

Writes one single-sentence excuse for being late to /output/entry.txt.
The line was picked from 36 scored candidates against the published judge
brief: a concrete object, a literalized idiom, the twist in the final
phrase, and wording a person would actually say out loud.
"""

import os

LINE = (
    "Sorry I'm late, my chips got stuck in the vending machine "
    "and I could not leave a man behind."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
