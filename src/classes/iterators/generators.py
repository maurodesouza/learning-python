"""Class 26: Generators.

A function with `yield` is a generator function: calling it doesn't run the
body, it returns a generator, an iterator that runs the body step by step.
"""

import inspect
import sys
from collections.abc import Generator, Iterator


def countdown(start: int) -> Iterator[int]:
    # The same Countdown class from the previous lesson, in four lines.
    while start > 0:
        yield start
        start -= 1


def tracked(log: list[str]) -> Iterator[int]:
    log.append("started")
    yield 1
    log.append("after first yield")
    yield 2
    log.append("finished")


def naturals() -> Iterator[int]:
    # An infinite generator is fine: values are produced only when asked.
    n = 0
    while True:
        yield n
        n += 1


def running_average() -> Generator[float, float, str]:
    # Generator[YieldType, SendType, ReturnType]
    total = 0.0
    count = 0
    average = 0.0

    while True:
        # `yield` is an expression: it hands out `average` and receives the
        # value passed to send().
        value = yield average

        if value is None:
            # Returning ends the generator; the value goes into StopIteration.
            return f"{count} values"

        total += value
        count += 1
        average = total / count


def run() -> None:
    # yield

    print("Executing: yield\n")

    generator = countdown(3)

    # Calling the function didn't run it: we got a generator object.
    assert inspect.isgeneratorfunction(countdown)
    assert inspect.isgenerator(generator)
    assert isinstance(generator, Iterator)

    assert next(generator) == 3
    assert list(generator) == [2, 1]  # it continues where it stopped
    assert list(generator) == []  # and it's consumed once, like any iterator

    # Laziness

    print("Executing: Laziness\n")

    log: list[str] = []
    generator = tracked(log)

    # Nothing ran yet.
    assert log == []

    # Each next() runs the body until the next yield, then pauses there.
    assert next(generator) == 1
    assert log == ["started"]

    assert next(generator) == 2
    assert log == ["started", "after first yield"]

    # The last next() runs until the end of the function: StopIteration.
    assert next(generator, None) is None
    assert log == ["started", "after first yield", "finished"]

    # Infinite generators are safe as long as we stop asking.
    first_five = []
    for n in naturals():
        if n == 5:
            break
        first_five.append(n)

    assert first_five == [0, 1, 2, 3, 4]

    # Generator expressions

    print("Executing: Generator expressions\n")

    # Like a list comprehension, but with parentheses: lazy.
    squares_list = [n * n for n in range(10_000)]
    squares_gen = (n * n for n in range(10_000))

    # The list holds every item in memory; the generator holds only its state.
    assert sys.getsizeof(squares_gen) < sys.getsizeof(squares_list)
    assert sum(squares_gen) == sum(squares_list)

    # When it's the only argument, the extra parentheses can be dropped.
    assert sum(n for n in range(5)) == 10
    assert any(n > 3 for n in range(5))

    # any() stops at the first True, so the generator isn't fully consumed.
    numbers = (n for n in range(10))
    assert any(n == 3 for n in numbers)
    assert next(numbers) == 4

    # send

    print("Executing: send\n")

    averager = running_average()

    # A fresh generator must be "primed": run it to the first yield.
    # (`next(g)` is the same as `g.send(None)`.)
    assert next(averager) == 0.0

    assert averager.send(10) == 10.0
    assert averager.send(20) == 15.0
    assert averager.send(30) == 20.0

    # Sending a value to an unstarted generator fails.
    fresh = running_average()
    try:
        fresh.send(5)
    except TypeError:
        pass
    else:
        raise AssertionError("can't send a non-None value to a just-started generator")

    # The return value travels inside StopIteration.
    try:
        averager.send(None)
    except StopIteration as stop:
        assert stop.value == "3 values"

    # close

    print("Executing: close\n")

    # close() raises GeneratorExit inside the generator, so `finally` runs.
    cleaned = []

    def with_cleanup() -> Iterator[int]:
        try:
            yield 1
            yield 2
        finally:
            cleaned.append(True)

    generator = with_cleanup()
    assert next(generator) == 1
    generator.close()
    assert cleaned == [True]
    assert list(generator) == []
