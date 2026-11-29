"""Class 6: Tuples.

A `tuple` is an immutable, ordered sequence. Use it for a fixed group of
values (a record), and a list for a variable number of similar items.
"""

from collections import namedtuple
from typing import NamedTuple


class Point(NamedTuple):
    # The typed way to declare a named tuple.
    x: int
    y: int = 0


def min_max(values: list[int]) -> tuple[int, int]:
    # "Returning many values" is really returning one tuple.
    return min(values), max(values)


def run() -> None:
    print("Executing: Creating tuples\n")

    point = (1, 2)
    assert point[0] == 1 and point[1] == 2

    # The comma makes the tuple, not the parentheses.
    no_parens = 1, 2
    assert no_parens == (1, 2)

    single = (1,)  # a one-item tuple needs a trailing comma
    not_a_tuple = (1)
    assert isinstance(single, tuple)
    assert isinstance(not_a_tuple, int)

    empty = ()
    assert len(empty) == 0
    assert tuple([1, 2, 3]) == (1, 2, 3)

    print("Executing: Immutability\n")

    try:
        point[0] = 10  # type: ignore[index]
    except TypeError:
        immutable = True
    else:
        immutable = False

    assert immutable

    # The tuple is immutable, but a mutable object INSIDE it can still change.
    holder = ([1, 2], "fixed")
    holder[0].append(3)
    assert holder == ([1, 2, 3], "fixed")

    # Immutable (and containing only hashable items) -> hashable -> usable as dict key.
    distances = {(0, 0): "origin", (1, 2): "somewhere"}
    assert distances[(1, 2)] == "somewhere"

    print("Executing: Packing and unpacking\n")

    packed = 1, "two", 3.0  # packing
    a, b, c = packed  # unpacking: the number of names must match
    assert (a, b, c) == (1, "two", 3.0)

    try:
        x, y = packed  # type: ignore[misc]
    except ValueError as error:
        print(f"ValueError: {error}")
        wrong_size = True
    else:
        wrong_size = False

    assert wrong_size

    low, high = min_max([5, 3, 9])
    assert (low, high) == (3, 9)

    # Nested unpacking.
    (first, second), third = (1, 2), 3
    assert (first, second, third) == (1, 2, 3)

    # `_` is the convention for "I don't care about this value".
    _, important = ("ignored", "kept")
    assert important == "kept"

    print("Executing: Star unpacking\n")

    head, *tail = [1, 2, 3, 4]
    assert head == 1 and tail == [2, 3, 4]  # the starred name is always a list

    *start, end = (1, 2, 3)
    assert start == [1, 2] and end == 3

    first, *middle, last = "abcde"
    assert middle == ["b", "c", "d"]

    # `*` also unpacks into calls and literals.
    assert max(*[3, 7, 5]) == 7
    assert (*[1, 2], *(3, 4)) == (1, 2, 3, 4)

    print("Executing: Tuple methods\n")

    repeated = (1, 2, 2, 3)
    assert repeated.count(2) == 2
    assert repeated.index(3) == 3
    assert (1, 2) < (1, 3)  # compared item by item (lexicographic)

    print("Executing: Named tuples\n")

    # Classic factory from collections.
    Color = namedtuple("Color", ["red", "green", "blue"])
    white = Color(255, 255, 255)
    assert white.red == 255
    assert white[0] == 255  # still a tuple
    assert white == (255, 255, 255)

    # typing.NamedTuple: same thing, with types and defaults.
    p = Point(3)
    assert p == Point(x=3, y=0)
    assert p._asdict() == {"x": 3, "y": 0}

    moved = p._replace(y=5)  # immutable: returns a new tuple
    assert moved == Point(3, 5)
    assert p.y == 0
