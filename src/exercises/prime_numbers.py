"""Prime numbers exercise: list the primes up to a number in four ways."""

import math

NUMBER = 100


def primes_with_any(value: int) -> list[int]:
    # A number is prime if NO divisor up to its square root divides it.
    return [
        number
        for number in range(2, value + 1)
        if not any(number % divisor == 0 for divisor in range(2, math.isqrt(number) + 1))
    ]


def primes_with_all(value: int) -> list[int]:
    # Same idea from the other side: ALL candidates leave a remainder.
    return [
        number
        for number in range(2, value + 1)
        if all(number % divisor != 0 for divisor in range(2, math.isqrt(number) + 1))
    ]


def sieve_of_eratosthenes(value: int) -> list[int]:
    if value < 2:
        return []

    is_prime = [True] * (value + 1)
    is_prime[0] = is_prime[1] = False

    for index in range(2, math.isqrt(value) + 1):
        if not is_prime[index]:
            continue

        # Every multiple from index² on is composite. Slice assignment marks them at once.
        is_prime[index * index :: index] = [False] * len(range(index * index, value + 1, index))

    return [number for number, prime in enumerate(is_prime) if prime]


def sieve_odd_only(value: int) -> list[int]:
    # Only odd numbers are stored: position i represents the number 2 * i + 3.
    if value < 2:
        return []

    size = (value - 1) // 2
    is_prime = [True] * size

    for index in range(size):
        if not is_prime[index]:
            continue

        number = 2 * index + 3
        start = (number * number - 3) // 2

        if start >= size:
            break

        for multiple in range(start, size, number):
            is_prime[multiple] = False

    return [2] + [2 * index + 3 for index, prime in enumerate(is_prime) if prime]


SOLUTIONS = (primes_with_any, primes_with_all, sieve_of_eratosthenes, sieve_odd_only)


def run() -> None:
    expected = sieve_of_eratosthenes(NUMBER)

    for solution in SOLUTIONS:
        result = solution(NUMBER)
        print(f"{solution.__name__}: the prime numbers until {NUMBER} are {result}")

        assert result == expected
