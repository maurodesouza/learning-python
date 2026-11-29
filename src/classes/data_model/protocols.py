"""Class 31: Protocols.

Python cares about what an object can DO, not what it IS ("duck typing").
`typing.Protocol` writes that idea down for type checkers, and
`collections.abc` describes the built-in protocols (Iterable, Sized...).
"""

from collections.abc import Container, Iterable, Iterator, Mapping, Sequence, Sized
from typing import Protocol, runtime_checkable


# Duck typing: no shared base class, just the same method.
class Duck:
    def speak(self) -> str:
        return "Quack"


class Robot:
    def speak(self) -> str:
        return "Beep"


def make_it_speak(thing) -> str:  # works with anything that has .speak()
    return thing.speak()


# A Protocol describes the shape. Classes do NOT inherit from it:
# a class matches it just by having the methods ("structural typing"),
# similar to Go interfaces, unlike Rust traits which need an explicit `impl`.
class Speaker(Protocol):
    def speak(self) -> str: ...


def greet(speaker: Speaker) -> str:  # a type checker accepts Duck and Robot here
    return f"It says {speaker.speak()}"


# By default a Protocol is only for type checkers. @runtime_checkable
# allows isinstance() checks (they only check that the methods EXIST).
@runtime_checkable
class Closable(Protocol):
    def close(self) -> None: ...


class Connection:
    def __init__(self) -> None:
        self.closed = False

    def close(self) -> None:
        self.closed = True


class Countdown:
    """Implements the iterator protocol by hand: __iter__ + __next__."""

    def __init__(self, start: int) -> None:
        self.current = start

    def __iter__(self) -> "Countdown":
        return self

    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


class Shelf(Sequence):
    """Inherit from an ABC to get mixin methods for free.

    Sequence asks for __getitem__ and __len__, and gives you
    __contains__, __iter__, __reversed__, index() and count().
    """

    def __init__(self, *books: str) -> None:
        self._books = books

    def __getitem__(self, index):
        return self._books[index]

    def __len__(self) -> int:
        return len(self._books)


def close_all(things: Iterable[object]) -> int:
    closed = 0
    for thing in things:
        if isinstance(thing, Closable):
            thing.close()
            closed += 1
    return closed


def run() -> None:
    print("Executing: Duck typing\n")

    assert make_it_speak(Duck()) == "Quack"
    assert make_it_speak(Robot()) == "Beep"
    # make_it_speak(42)  # AttributeError: 'int' object has no attribute 'speak'
    try:
        make_it_speak(42)
        raise AssertionError("unreachable")
    except AttributeError:
        pass

    print("Executing: typing.Protocol\n")

    assert greet(Duck()) == "It says Quack"
    assert greet(Robot()) == "It says Beep"
    assert Speaker not in Duck.__mro__  # no inheritance involved
    # isinstance(Duck(), Speaker)  # TypeError: not @runtime_checkable

    print("Executing: runtime_checkable\n")

    connection = Connection()
    file_like = open(__file__)  # real files have .close() too
    assert isinstance(connection, Closable)
    assert isinstance(file_like, Closable)
    assert not isinstance("text", Closable)

    assert close_all([connection, file_like, "text", 3]) == 2
    assert connection.closed and file_like.closed

    print("Executing: collections.abc\n")

    # Built-in types are registered with the ABCs that describe them.
    assert isinstance([1, 2], Sequence) and isinstance((1, 2), Sequence)
    assert isinstance({"a": 1}, Mapping)
    assert not isinstance({1, 2}, Sequence)  # sets have no order / indexes
    assert isinstance({1, 2}, Sized) and isinstance({1, 2}, Container)

    # Some ABCs check structurally, like a runtime_checkable Protocol:
    # Countdown never inherits from Iterator, but has __iter__ and __next__.
    assert isinstance(Countdown(3), Iterator)
    assert isinstance(Countdown(3), Iterable)
    assert list(Countdown(3)) == [3, 2, 1]
    assert sum(Countdown(4)) == 10  # works with everything that takes an iterable

    print("Executing: ABC mixin methods\n")

    shelf = Shelf("Dune", "Emma", "Dune")
    assert "Emma" in shelf            # __contains__ from Sequence
    assert list(reversed(shelf)) == ["Dune", "Emma", "Dune"]
    assert shelf.index("Emma") == 1
    assert shelf.count("Dune") == 2

    class Incomplete(Sequence):
        pass

    try:
        Incomplete()  # abstract methods __getitem__ and __len__ are missing
        raise AssertionError("unreachable")
    except TypeError as error:
        assert "abstract" in str(error)
    print(f"Shelf: {list(shelf)}")
