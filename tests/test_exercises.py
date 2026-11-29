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


if __name__ == "__main__":
    unittest.main()
