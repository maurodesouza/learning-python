"""Guess the number exercise: find a random number between 1 and 100."""

import os
import random

LOWEST = 1
HIGHEST = 100


def check_guess(guess: int, secret: int) -> str:
    if guess == secret:
        return "correct"

    return "lower" if guess > secret else "higher"


def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def run() -> None:
    print(f"Guess the number\nIt is between {LOWEST} and {HIGHEST}!")

    tries = 0
    secret = random.randint(LOWEST, HIGHEST)  # both ends included

    while True:
        try:
            typed = input().strip()
        except EOFError:
            print(f"Bye! The number was {secret}.")
            break

        clear_screen()

        try:
            number = int(typed)
        except ValueError as error:
            print(f"It wasn't possible to parse '{typed}' to a number.\nErr: {error}\nPlease, type a valid number.")
            continue

        tries += 1

        match check_guess(number, secret):
            case "correct":
                print(f"🎉🎉🎉 You found it! Total tries: {tries}")
                break
            case "lower":
                print(f"Your last try was {number}. Total tries: {tries}")
                print(f"The correct number is less than {number}")
            case "higher":
                print(f"Your last try was {number}. Total tries: {tries}")
                print(f"The correct number is more than {number}")
