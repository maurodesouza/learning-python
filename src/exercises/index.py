"""Exercises selector.

`src/main.py` runs this when `CURRENT_CLASS` is not a registered class (like `0`).
Pick the exercise with `CURRENT_EXERCISE`.
"""

import importlib

CURRENT_EXERCISE: str = "guess the number"

EXERCISES: dict[str, str] = {
    "factorial": "exercises.factorial",
    "prime numbers": "exercises.prime_numbers",
    "catch typed words": "exercises.catch_typed_words",
    "count words": "exercises.count_words",
    "guess the number": "exercises.guess_the_number",
}


def run() -> None:
    module_path = EXERCISES.get(CURRENT_EXERCISE)

    if module_path is None:
        print("Ahhh ,,, Hellow!??")
        return

    importlib.import_module(module_path).run()
