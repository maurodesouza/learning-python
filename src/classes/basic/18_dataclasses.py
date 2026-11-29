"""Class 18: Dataclasses.

`@dataclass` writes the boring methods for you (`__init__`, `__repr__`,
`__eq__`, ordering, hashing) from annotated class attributes.
"""

import dataclasses
from dataclasses import dataclass, field


@dataclass
class Point:
    x: int
    y: int = 0  # default value: fields with defaults must come after those without


@dataclass
class Inventory:
    owner: str
    # A mutable default must use `default_factory` (a function called per instance).
    # items: list[str] = []  # ValueError: mutable default <class 'list'> for field items is not allowed
    items: list[str] = field(default_factory=list)
    # `repr=False` hides a field from repr; `compare=False` ignores it in ==.
    secret: str = field(default="", repr=False, compare=False)
    # `init=False`: not a constructor parameter; computed in `__post_init__`.
    size: int = field(init=False)

    def __post_init__(self) -> None:
        # Runs right after the generated `__init__`: validation and derived fields.
        if not self.owner:
            raise ValueError("owner is required")

        self.size = len(self.items)


@dataclass(frozen=True)
class Color:
    # frozen=True: instances are immutable and hashable.
    red: int
    green: int
    blue: int


@dataclass(order=True)
class Version:
    # order=True generates <, <=, >, >= comparing fields as a tuple, in order.
    major: int
    minor: int
    patch: int = 0


@dataclass(slots=True)
class Pixel:
    # slots=True: uses `__slots__` (less memory, no new attributes allowed).
    x: int
    y: int


@dataclass(kw_only=True)
class Options:
    # kw_only=True: every field must be passed by keyword.
    verbose: bool = False
    retries: int = 3


def run() -> None:
    print("Executing: generated methods\n")

    point = Point(1, 2)

    # __init__ was generated from the annotations.
    assert point.x == 1 and point.y == 2
    assert Point(5).y == 0

    # __repr__ shows the class name and the fields.
    assert repr(point) == "Point(x=1, y=2)"

    # __eq__ compares field by field (a normal class would compare identity).
    assert Point(1, 2) == Point(1, 2)
    assert Point(1, 2) is not Point(1, 2)

    # Regular (non-frozen) dataclasses are mutable.
    point.x = 10
    assert point == Point(10, 2)

    print("Executing: field() and __post_init__\n")

    first = Inventory("ana")
    second = Inventory("bob")
    first.items.append("sword")
    assert second.items == []  # each instance got its own list

    full = Inventory("carl", ["a", "b"], secret="hunter2")
    assert full.size == 2
    assert "secret" not in repr(full)
    assert Inventory("carl", ["a", "b"], secret="other") == full  # secret not compared

    try:
        Inventory("")
        raise AssertionError("an empty owner should have raised")
    except ValueError:
        pass

    print("Executing: frozen\n")

    red = Color(255, 0, 0)

    try:
        red.red = 0  # type: ignore[misc]
        raise AssertionError("frozen instances should not change")
    except dataclasses.FrozenInstanceError:
        pass

    # Frozen + eq => hashable: usable in sets and as dict keys.
    assert len({Color(255, 0, 0), Color(255, 0, 0), Color(0, 0, 0)}) == 2

    # Plain dataclasses set __hash__ to None (mutable objects shouldn't be hashed).
    assert Point.__hash__ is None

    # To "change" a frozen instance, create a copy with `replace`.
    pink = dataclasses.replace(red, green=128, blue=128)
    assert pink == Color(255, 128, 128) and red == Color(255, 0, 0)

    print("Executing: ordering\n")

    assert Version(1, 2) < Version(1, 10) < Version(2, 0)
    assert sorted([Version(2, 0), Version(1, 0, 1), Version(1, 0)]) == [
        Version(1, 0),
        Version(1, 0, 1),
        Version(2, 0),
    ]
    assert max(Version(0, 9), Version(0, 10)) == Version(0, 10)

    print("Executing: slots and kw_only\n")

    pixel = Pixel(1, 1)
    assert not hasattr(pixel, "__dict__")

    try:
        pixel.z = 3  # type: ignore[attr-defined]
        raise AssertionError("slots should block new attributes")
    except AttributeError:
        pass

    options = Options(retries=5)
    assert options == Options(verbose=False, retries=5)
    # Options(True, 5)  # TypeError: Options.__init__() takes 1 positional argument but 3 were given

    print("Executing: helpers\n")

    # asdict / astuple convert recursively; fields() describes them.
    assert dataclasses.asdict(Point(1, 2)) == {"x": 1, "y": 2}
    assert dataclasses.astuple(Version(1, 2, 3)) == (1, 2, 3)
    assert [f.name for f in dataclasses.fields(Inventory)] == ["owner", "items", "secret", "size"]
    assert dataclasses.is_dataclass(point) and not dataclasses.is_dataclass(object())
