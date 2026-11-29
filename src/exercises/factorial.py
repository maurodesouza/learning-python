"""Factorial exercise: the same result computed six different ways."""

import math
from functools import reduce
from operator import mul

FACTORIAL = 5


def factorial_while(n: int) -> int:
    amount = 1

    while n > 1:
        amount *= n
        n -= 1

    return amount


def factorial_for(n: int) -> int:
    amount = 1

    for number in range(1, n + 1):
        amount *= number

    return amount


def factorial_prod(n: int) -> int:
    # math.prod of an empty range is 1, so 0! works too.
    return math.prod(range(1, n + 1))


def factorial_reduce(n: int) -> int:
    # The initial value 1 handles n == 0 (reduce of an empty sequence needs it).
    return reduce(mul, range(1, n + 1), 1)


def factorial_recursive(n: int) -> int:
    return 1 if n == 0 else n * factorial_recursive(n - 1)


def factorial_with_match(n: int) -> int:
    match n:
        case 0:
            return 1
        case _:
            return n * factorial_with_match(n - 1)


SOLUTIONS = (
    factorial_while,
    factorial_for,
    factorial_prod,
    factorial_reduce,
    factorial_recursive,
    factorial_with_match,
)


def run() -> None:
    for solution in SOLUTIONS:
        result = solution(FACTORIAL)
        print(f"{solution.__name__}: result is {result}")

        assert result == math.factorial(FACTORIAL)
