"""Class 19: Enums.

`enum.Enum` defines a fixed set of named constants. Members are singletons,
iterable, and can be looked up by value or by name.
"""

from enum import Enum, Flag, IntEnum, StrEnum, auto, unique


class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3


class Direction(Enum):
    # `auto()` picks the value for you (1, 2, 3... for a plain Enum).
    NORTH = auto()
    SOUTH = auto()
    EAST = auto()
    WEST = auto()

    # Enums can have methods and properties like any class.
    def opposite(self) -> "Direction":
        opposites = {
            Direction.NORTH: Direction.SOUTH,
            Direction.SOUTH: Direction.NORTH,
            Direction.EAST: Direction.WEST,
            Direction.WEST: Direction.EAST,
        }
        return opposites[self]

    @property
    def is_vertical(self) -> bool:
        return self in (Direction.NORTH, Direction.SOUTH)


class Planet(Enum):
    # Values can be tuples; `__init__` unpacks them into attributes.
    MERCURY = (3.303e23, 2.4397e6)
    EARTH = (5.976e24, 6.37814e6)

    def __init__(self, mass: float, radius: float) -> None:
        self.mass = mass
        self.radius = radius


class Priority(IntEnum):
    # IntEnum members ARE ints: they compare and do math with numbers.
    LOW = 1
    MEDIUM = 2
    HIGH = 3


class Status(StrEnum):
    # StrEnum members ARE strings; with auto() the value is the lowercase name.
    ACTIVE = auto()
    BLOCKED = auto()


class Permission(Flag):
    # Flag members combine with bitwise operators. auto() gives 1, 2, 4...
    READ = auto()
    WRITE = auto()
    EXECUTE = auto()
    ALL = READ | WRITE | EXECUTE


@unique  # raises ValueError at class creation if two members share a value
class Http(IntEnum):
    OK = 200
    NOT_FOUND = 404


class Shape(Enum):
    SQUARE = 1
    QUADRILATERAL = 1  # same value: becomes an ALIAS of SQUARE (no @unique here)


def run() -> None:
    print("Executing: basics\n")

    color = Color.RED

    assert color.name == "RED" and color.value == 1
    assert repr(color) == "<Color.RED: 1>"
    assert str(color) == "Color.RED"

    # Lookup by value (call) and by name (indexing).
    assert Color(2) is Color.GREEN
    assert Color["BLUE"] is Color.BLUE

    try:
        Color(99)
        raise AssertionError("Color(99) should have raised")
    except ValueError:
        pass

    # Members are singletons: compare with `is` (== works too).
    assert Color.RED is Color(1)

    # Plain Enum members are NOT equal to their values.
    assert Color.RED != 1

    # Iterating gives the members in definition order; len works.
    assert list(Color) == [Color.RED, Color.GREEN, Color.BLUE]
    assert len(Color) == 3
    assert isinstance(Color.RED, Color)

    # Members can't be reassigned.
    # Color.RED = 5  # AttributeError: cannot reassign member 'RED'

    print("Executing: auto, methods and rich values\n")

    assert [d.value for d in Direction] == [1, 2, 3, 4]
    assert Direction.NORTH.opposite() is Direction.SOUTH
    assert Direction.EAST.is_vertical is False
    assert Planet.EARTH.mass > Planet.MERCURY.mass

    # Enums work very well with match (dotted names are compared, not captured).
    def turn(direction: Direction) -> str:
        match direction:
            case Direction.NORTH | Direction.SOUTH:
                return "vertical"
            case _:
                return "horizontal"

    assert turn(Direction.SOUTH) == "vertical"
    assert turn(Direction.WEST) == "horizontal"

    print("Executing: IntEnum and StrEnum\n")

    assert Priority.HIGH == 3
    assert Priority.LOW < Priority.HIGH
    assert Priority.MEDIUM + 1 == 3
    assert sorted([Priority.HIGH, Priority.LOW]) == [Priority.LOW, Priority.HIGH]

    assert Status.ACTIVE == "active"
    assert Status.BLOCKED.upper() == "BLOCKED"  # it's a real str
    assert f"user is {Status.ACTIVE}" == "user is active"  # str() is the value
    assert Status("blocked") is Status.BLOCKED

    print("Executing: Flag\n")

    rw = Permission.READ | Permission.WRITE

    assert Permission.READ in rw
    assert Permission.EXECUTE not in rw
    assert rw.value == 3
    assert Permission.ALL & Permission.WRITE == Permission.WRITE
    assert Permission.ALL == Permission.READ | Permission.WRITE | Permission.EXECUTE
    assert list(rw) == [Permission.READ, Permission.WRITE]  # iterating a Flag gives its parts
    assert not Permission(0)  # the empty flag is falsy

    print("Executing: aliases and unique\n")

    assert Shape.QUADRILATERAL is Shape.SQUARE
    assert list(Shape) == [Shape.SQUARE]  # aliases are not iterated
    assert "QUADRILATERAL" in Shape.__members__

    try:

        @unique
        class Broken(Enum):
            A = 1
            B = 1

        raise AssertionError("@unique should have raised")
    except ValueError as error:
        assert "duplicate" in str(error)

    assert Http(404) is Http.NOT_FOUND
