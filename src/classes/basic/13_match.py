"""Class 13: Match.

Structural pattern matching (`match` / `case`, Python 3.10+): compares a value
against patterns of literals, sequences, mappings and classes, binding names.
"""

from dataclasses import dataclass


@dataclass
class Point:
    x: int
    y: int


def http_status(code: int) -> str:
    # Literal patterns. `|` means "or". `_` is the wildcard: matches anything.
    match code:
        case 200 | 201:
            return "ok"
        case 404:
            return "not found"
        case 500:
            return "server error"
        case _:
            return "unknown"


def describe_command(command: list[str]) -> str:
    # Sequence patterns: they match on length and contents, and bind names.
    match command:
        case []:
            return "empty"
        case ["quit"]:
            return "bye"
        case ["go", direction]:
            return f"going {direction}"
        case ["drop", *items]:  # star captures "the rest" as a list
            return f"dropping {len(items)} items"
        case _:
            return "unknown command"


def describe_event(event: dict) -> str:
    # Mapping patterns: only the listed keys must exist, extra keys are ignored.
    match event:
        case {"type": "click", "position": (x, y)}:
            return f"click at {x},{y}"
        case {"type": "key", "key": str(key)}:  # `str(key)` checks the type and binds
            return f"key {key}"
        case {"type": "resize", **rest}:  # `**rest` captures the remaining keys
            return f"resize with {sorted(rest)}"
        case _:
            return "ignored"


def where_is(point: Point) -> str:
    # Class patterns: check the type and match attributes by keyword...
    match point:
        case Point(x=0, y=0):
            return "origin"
        case Point(x=0, y=y):
            return f"on the y axis at {y}"
        # ...or by position (dataclasses define `__match_args__` = ("x", "y")).
        case Point(x, 0):
            return f"on the x axis at {x}"
        # A guard (`if ...`) adds an extra condition to the case.
        case Point(x, y) if x == y:
            return "on the diagonal"
        case Point():
            return "somewhere else"


def run() -> None:
    print("Executing: literal patterns\n")

    assert http_status(200) == "ok"
    assert http_status(201) == "ok"
    assert http_status(404) == "not found"
    assert http_status(418) == "unknown"

    print("Executing: sequence patterns\n")

    assert describe_command([]) == "empty"
    assert describe_command(["quit"]) == "bye"
    assert describe_command(["go", "north"]) == "going north"
    assert describe_command(["drop", "sword", "shield"]) == "dropping 2 items"
    assert describe_command(["dance", "a", "b", "c"]) == "unknown command"

    # Strings are NOT matched as sequences (that would be surprising).
    match "go":
        case [first, *_]:
            matched_as_sequence = True
        case _:
            matched_as_sequence = False

    assert matched_as_sequence is False

    print("Executing: mapping patterns\n")

    assert describe_event({"type": "click", "position": (3, 4)}) == "click at 3,4"
    assert describe_event({"type": "key", "key": "Enter", "shift": False}) == "key Enter"
    assert describe_event({"type": "key", "key": 13}) == "ignored"  # not a str
    assert describe_event({"type": "resize", "w": 10, "h": 5}) == "resize with ['h', 'w']"

    print("Executing: class patterns and guards\n")

    assert where_is(Point(0, 0)) == "origin"
    assert where_is(Point(0, 7)) == "on the y axis at 7"
    assert where_is(Point(3, 0)) == "on the x axis at 3"
    assert where_is(Point(2, 2)) == "on the diagonal"
    assert where_is(Point(1, 9)) == "somewhere else"

    # Built-in types work as class patterns too: `int(n)` matches any int.
    def kind(value: object) -> str:
        match value:
            case bool():  # must come before int: bool is a subclass of int
                return "bool"
            case int(n) if n < 0:
                return "negative int"
            case int():
                return "int"
            case str() | bytes():
                return "text"
            case _:
                return "other"

    assert kind(True) == "bool"
    assert kind(-5) == "negative int"
    assert kind(5) == "int"
    assert kind(b"x") == "text"
    assert kind(1.5) == "other"

    print("Executing: capture vs constant\n")

    # A bare name in a case CAPTURES (always matches). To compare against a constant,
    # use a dotted name (like `Color.RED` or `module.VALUE`).
    class Limits:
        MAX = 10

    def check(value: int) -> str:
        match value:
            case Limits.MAX:  # dotted name: compared with ==
                return "at max"
            case other:  # bare name: binds anything
                return f"got {other}"

    assert check(10) == "at max"
    assert check(3) == "got 3"

    # `as` binds the whole matched subpattern.
    match [1, [2, 3]]:
        case [1, [_, _] as inner]:
            assert inner == [2, 3]
