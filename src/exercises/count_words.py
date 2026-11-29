"""Count words exercise: count every word of a text file, most frequent first."""

import sys
from collections import Counter
from pathlib import Path

# Resolved from this file, so it works from any working directory.
TEXT_FILE = Path(__file__).resolve().parent.parent / "assets" / "random-text.txt"


def normalize(word: str) -> str:
    # Keep letters and digits only: string.punctuation is ASCII-only and would
    # leave symbols like the em dash "—" behind.
    return "".join(char for char in word.lower() if char.isalnum())


def count_words(lines) -> Counter[str]:
    counter: Counter[str] = Counter()

    for line in lines:
        counter.update(
            key for key in (normalize(word) for word in line.split()) if key
        )

    return counter


def run() -> None:
    try:
        # Iterating a file object reads it line by line (like BufReader::lines).
        with TEXT_FILE.open(encoding="utf-8") as file:
            counter = count_words(file)
    except OSError as error:
        print(f"An error occurred: {error}", file=sys.stderr)
        return

    # most_common() is already sorted by count, highest first.
    for word, count in counter.most_common():
        print(f"{word}: {count}")
