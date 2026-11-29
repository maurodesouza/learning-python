"""Catch typed words exercise: read lines until an empty one, collect the words."""

import os


def split_words(line: str) -> list[str]:
    # split() without arguments splits on any whitespace and drops empty strings.
    return line.split()


def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def run() -> None:
    words: list[str] = []

    while True:
        print("\nType words or press enter to finish")

        try:
            line = input().strip()
        except EOFError:  # Ctrl+D or a closed stdin also finishes
            break

        clear_screen()

        if not line:
            break

        new_words = split_words(line)
        words.extend(new_words)

        print(f"\nAdded {len(new_words)} words. Total words: {len(words)}")

    print(f"\nYou typed {len(words)} words:\n")

    for word in words:
        print(word)
