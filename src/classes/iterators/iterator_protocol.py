"""Class 25: The Iterator Protocol.

`for` works with any *iterable*: an object whose `__iter__` returns an
*iterator*, which hands out items with `__next__` until it raises StopIteration.
"""

from collections.abc import Iterable, Iterator


class Countdown:
    """An iterator: it keeps the position and is consumed once."""

    def __init__(self, start: int) -> None:
        self.current = start

    def __iter__(self) -> "Countdown":
        # An iterator is also iterable: it returns itself.
        return self

    def __next__(self) -> int:
        if self.current <= 0:
            # Signals the end. `for` catches it and stops the loop.
            raise StopIteration

        value = self.current
        self.current -= 1
        return value


class Range:
    """An iterable (not an iterator): each `iter()` creates a fresh iterator."""

    def __init__(self, stop: int) -> None:
        self.stop = stop

    def __iter__(self) -> Iterator[int]:
        return RangeIterator(self.stop)


class RangeIterator:
    def __init__(self, stop: int) -> None:
        self.stop = stop
        self.index = 0

    def __iter__(self) -> "RangeIterator":
        return self

    def __next__(self) -> int:
        if self.index >= self.stop:
            raise StopIteration

        self.index += 1
        return self.index - 1


class Squares:
    """The old protocol: __getitem__ with 0, 1, 2... until IndexError."""

    def __getitem__(self, index: int) -> int:
        if index >= 4:
            raise IndexError
        return index * index


def run() -> None:
    # iter() and next()

    print("Executing: iter() and next()\n")

    numbers = [10, 20, 30]

    # A list is iterable, but it's not an iterator: it has no __next__.
    assert hasattr(numbers, "__iter__")
    assert not hasattr(numbers, "__next__")

    # iter() asks the iterable for an iterator.
    iterator = iter(numbers)
    # Keep side effects out of `assert`: `python3 -O` removes asserts entirely.
    first, second, third = next(iterator), next(iterator), next(iterator)
    assert (first, second, third) == (10, 20, 30)

    # When it's exhausted, next() raises StopIteration...
    try:
        next(iterator)
    except StopIteration:
        pass
    else:
        raise AssertionError("the iterator should be exhausted")

    # ...unless a default is given.
    assert next(iterator, "done") == "done"

    # What `for` does

    print("Executing: What `for` does\n")

    # `for item in numbers: ...` is roughly:
    collected = []
    iterator = iter(numbers)

    while True:
        try:
            item = next(iterator)
        except StopIteration:
            break
        collected.append(item)

    assert collected == numbers

    # A custom iterator

    print("Executing: A custom iterator\n")

    countdown = Countdown(3)
    assert list(countdown) == [3, 2, 1]

    # An iterator is consumed once: the second pass gets nothing.
    assert list(countdown) == []

    # iter() on an iterator returns the very same object.
    countdown = Countdown(2)
    assert iter(countdown) is countdown

    # Iterable vs iterator

    print("Executing: Iterable vs iterator\n")

    numbers_range = Range(3)

    # Every for loop calls iter() and gets a new, independent iterator.
    assert list(numbers_range) == [0, 1, 2]
    assert list(numbers_range) == [0, 1, 2]

    first, second = iter(numbers_range), iter(numbers_range)
    assert first is not second
    assert next(first) == 0
    assert next(first) == 1
    assert next(second) == 0  # second has its own position

    # collections.abc checks the protocol.
    assert isinstance(numbers_range, Iterable)
    assert not isinstance(numbers_range, Iterator)
    assert isinstance(Countdown(1), Iterator)
    assert isinstance(Countdown(1), Iterable)

    # Builtins that consume iterables

    print("Executing: Builtins that consume iterables\n")

    # Anything that accepts an iterable works with our classes.
    assert sum(Range(5)) == 10
    assert max(Countdown(4)) == 4
    assert sorted(Countdown(3)) == [1, 2, 3]
    assert 2 in Range(5)
    assert dict(zip("abc", Range(3))) == {"a": 0, "b": 1, "c": 2}

    a, b, c = Countdown(3)  # unpacking uses the protocol too
    assert (a, b, c) == (3, 2, 1)

    # Partially consuming an iterator: `in` stops at the first match and
    # the rest is still there.
    countdown = Countdown(5)
    assert 4 in countdown
    assert list(countdown) == [3, 2, 1]

    # The legacy sequence protocol

    print("Executing: The legacy sequence protocol\n")

    # Without __iter__, iter() falls back to __getitem__(0), (1)... until
    # IndexError.
    assert list(Squares()) == [0, 1, 4, 9]

    # Objects with neither can't be iterated.
    try:
        iter(42)
    except TypeError:
        pass
    else:
        raise AssertionError("int is not iterable")

    # iter(callable, sentinel) calls the function until it returns the sentinel.
    values = iter([1, 2, 0, 3])
    assert list(iter(lambda: next(values), 0)) == [1, 2]
