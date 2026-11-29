"""Tests for the pure logic of the exercises (the interactive ones read stdin)."""

import math
import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "src"

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


from exercises import factorial  # noqa: E402


class TestFactorial(unittest.TestCase):
    def test_every_solution_matches_math_factorial(self) -> None:
        for solution in factorial.SOLUTIONS:
            for n in range(0, 12):
                with self.subTest(solution=solution.__name__, n=n):
                    self.assertEqual(solution(n), math.factorial(n))

from exercises import prime_numbers  # noqa: E402


class TestPrimeNumbers(unittest.TestCase):
    def test_primes_until_30(self) -> None:
        expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

        for solution in prime_numbers.SOLUTIONS:
            with self.subTest(solution=solution.__name__):
                self.assertEqual(solution(30), expected)

    def test_small_limits(self) -> None:
        for solution in prime_numbers.SOLUTIONS:
            with self.subTest(solution=solution.__name__):
                self.assertEqual(solution(1), [])
                self.assertEqual(solution(2), [2])
                self.assertEqual(solution(3), [2, 3])

    def test_solutions_agree_up_to_1000(self) -> None:
        expected = prime_numbers.sieve_of_eratosthenes(1000)
        self.assertEqual(len(expected), 168)

        for solution in prime_numbers.SOLUTIONS:
            with self.subTest(solution=solution.__name__):
                self.assertEqual(solution(1000), expected)

from exercises import catch_typed_words  # noqa: E402


class TestCatchTypedWords(unittest.TestCase):
    def test_split_words(self) -> None:
        self.assertEqual(catch_typed_words.split_words("  one two\tthree  "), ["one", "two", "three"])
        self.assertEqual(catch_typed_words.split_words(""), [])

from exercises import count_words  # noqa: E402


class TestCountWords(unittest.TestCase):
    def test_counts_ignore_case_and_punctuation(self) -> None:
        counter = count_words.count_words(["Hello, world!", "hello WORLD again -"])
        self.assertEqual(counter, {"hello": 2, "world": 2, "again": 1})

    def test_asset_file_is_readable(self) -> None:
        with count_words.TEXT_FILE.open(encoding="utf-8") as file:
            counter = count_words.count_words(file)

        self.assertGreater(counter.total(), 0)

from exercises import guess_the_number  # noqa: E402


class TestGuessTheNumber(unittest.TestCase):
    def test_check_guess(self) -> None:
        self.assertEqual(guess_the_number.check_guess(50, 50), "correct")
        self.assertEqual(guess_the_number.check_guess(70, 50), "lower")
        self.assertEqual(guess_the_number.check_guess(10, 50), "higher")


if __name__ == "__main__":
    unittest.main()
