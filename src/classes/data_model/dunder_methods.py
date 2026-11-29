"""Class 29: Dunder Methods.

"Dunder" (double underscore) methods are how your objects plug into Python's
syntax: `repr()`, `==`, `len()`, `[]`, `in`, `+`, `<` all call one of them.
"""

from functools import total_ordering


class Vector:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    # __repr__: unambiguous, for developers (shown in the REPL and in lists).
    # Good practice: it looks like the code that builds the object.
    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    # __str__: friendly, for end users (used by print() and str()).
    # Without it, str() falls back to __repr__.
    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    # __eq__: what `==` means. Without it, `==` compares identity (`is`).
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented  # let Python try the other side, then fall back
        return (self.x, self.y) == (other.x, other.y)

    # Defining __eq__ sets __hash__ to None (objects become unhashable),
    # because equal objects MUST have equal hashes. So we define it too.
    def __hash__(self) -> int:
        return hash((self.x, self.y))

    # Operator overloading: `+`, `*` and unary `-`.
    def __add__(self, other: "Vector") -> "Vector":
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar: float) -> "Vector":
        return Vector(self.x * scalar, self.y * scalar)

    # __rmul__ handles `3 * v`: int.__mul__(Vector) returns NotImplemented,
    # so Python tries the reflected method on the right operand.
    def __rmul__(self, scalar: float) -> "Vector":
        return self * scalar

    def __neg__(self) -> "Vector":
        return Vector(-self.x, -self.y)

    # __bool__: truthiness, used by `if v:`.
    def __bool__(self) -> bool:
        return bool(self.x or self.y)


class Playlist:
    """A container: len(), [], in and iteration."""

    def __init__(self, *songs: str) -> None:
        self._songs = list(songs)

    def __len__(self) -> int:
        return len(self._songs)

    # __getitem__ receives an int or a slice object.
    # It also makes the object iterable (Python calls it with 0, 1, 2... until IndexError).
    def __getitem__(self, index: int | slice) -> "str | Playlist":
        if isinstance(index, slice):
            return Playlist(*self._songs[index])
        return self._songs[index]

    def __contains__(self, song: str) -> bool:
        return song.lower() in (s.lower() for s in self._songs)


@total_ordering  # define __eq__ and ONE of <, <=, >, >= and get the rest for free
class Version:
    def __init__(self, text: str) -> None:
        self.parts = tuple(int(p) for p in text.split("."))

    def __repr__(self) -> str:
        return f"Version({'.'.join(map(str, self.parts))!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        return self.parts == other.parts

    def __lt__(self, other: "Version") -> bool:
        return self.parts < other.parts  # tuples compare element by element

    def __hash__(self) -> int:
        return hash(self.parts)


def run() -> None:
    print("Executing: __repr__ and __str__\n")

    v = Vector(1, 2)
    assert repr(v) == "Vector(1, 2)"
    assert str(v) == "(1, 2)"
    assert f"{v}" == "(1, 2)"      # f-strings use __str__ (well, __format__ -> __str__)
    assert f"{v!r}" == "Vector(1, 2)"
    assert str([v]) == "[Vector(1, 2)]"  # containers show the __repr__ of their items
    print(f"str: {v} | repr: {v!r}")

    print("Executing: __eq__ and __hash__\n")

    assert Vector(1, 2) == Vector(1, 2)
    assert Vector(1, 2) is not Vector(1, 2)  # equal, but different objects
    assert Vector(1, 2) != Vector(2, 1)      # != uses the opposite of __eq__ automatically
    assert Vector(1, 2) != "Vector(1, 2)"    # NotImplemented on both sides -> falls back to identity (`is not`) -> True

    # Hashable objects work as dict keys and set items; equal ones collapse.
    points = {Vector(1, 2), Vector(1, 2), Vector(3, 4)}
    assert len(points) == 2

    class OnlyEq:
        def __eq__(self, other: object) -> bool:
            return True

    assert OnlyEq.__hash__ is None
    try:
        {OnlyEq()}
        raise AssertionError("unreachable")
    except TypeError as error:
        assert "unhashable" in str(error)

    print("Executing: Operator overloading\n")

    assert Vector(1, 2) + Vector(3, 4) == Vector(4, 6)
    assert Vector(1, 2) * 3 == Vector(3, 6)
    assert 3 * Vector(1, 2) == Vector(3, 6)  # thanks to __rmul__
    assert -Vector(1, 2) == Vector(-1, -2)

    a = Vector(1, 1)
    before = a
    a += Vector(1, 1)  # no __iadd__, so this is `a = a + ...`: a NEW object
    assert a == Vector(2, 2) and before == Vector(1, 1) and a is not before

    assert not Vector(0, 0)
    assert Vector(0, 1)

    print("Executing: Containers (__len__, __getitem__, __contains__)\n")

    playlist = Playlist("Intro", "Song A", "Song B", "Outro")
    assert len(playlist) == 4
    assert playlist[0] == "Intro"
    assert playlist[-1] == "Outro"
    assert len(playlist[1:3]) == 2      # slicing returns a Playlist
    assert "song a" in playlist         # our __contains__ ignores case
    assert list(playlist) == ["Intro", "Song A", "Song B", "Outro"]  # iterable via __getitem__
    # playlist[10]  # IndexError, just like a list

    print("Executing: Ordering with total_ordering\n")

    assert Version("1.10.0") > Version("1.9.3")  # numeric, not alphabetical
    assert "1.10.0" < "1.9.3"                     # strings compare alphabetically!
    assert Version("2.0") >= Version("2.0")       # >= generated by total_ordering
    assert sorted([Version("1.2"), Version("1.10"), Version("1.1")]) == [
        Version("1.1"),
        Version("1.2"),
        Version("1.10"),
    ]
    assert max(Version("0.9"), Version("0.10")) == Version("0.10")
    print(sorted([Version("1.2"), Version("1.10"), Version("1.1")]))
