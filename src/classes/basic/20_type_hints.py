"""Class 20: Type Hints.

Annotations describe the expected types. Python does NOT enforce them at runtime:
they are read by tools (mypy, pyright, your editor) and by code that inspects them.
"""

import annotationlib
import typing
from collections.abc import Callable, Iterable
from typing import Final, Literal, NotRequired, Optional, TypedDict


# Basic annotations: parameters, return value and variables.
def greet(name: str, times: int = 1) -> str:
    return " ".join([f"hi {name}"] * times)


# Built-in generics: list[int], dict[str, float], tuple[int, ...]
def average(values: list[float]) -> float:
    return sum(values) / len(values)


def count_words(words: Iterable[str]) -> dict[str, int]:
    counter: dict[str, int] = {}

    for word in words:
        counter[word] = counter.get(word, 0) + 1

    return counter


# Optional values: `X | None` (preferred) is the same as `Optional[X]`.
def find(items: list[str], target: str) -> int | None:
    return items.index(target) if target in items else None


# Functions as values: Callable[[argument types], return type]
def apply(function: Callable[[int], int], value: int) -> int:
    return function(value)


# PEP 695 generics (3.12+): type parameters declared in brackets.
def first[T](items: list[T]) -> T:
    return items[0]


# Bounded type parameter: S must be a str or a subclass of it.
def shout[S: str](text: S) -> S:
    return text


class Stack[T]:
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        return self._items.pop()


# `type` statement: a (lazy, possibly generic) type alias.
type Vector = list[float]
type Pair[T] = tuple[T, T]
type Tree = dict[str, Tree] | None  # aliases can refer to themselves


def scale(vector: Vector, factor: float) -> Vector:
    return [x * factor for x in vector]


# TypedDict: the shape of a dict with known string keys.
class Movie(TypedDict):
    title: str
    year: int
    rating: NotRequired[float]


Mode = Literal["r", "w"]  # only these exact values are allowed (for the checker)
MAX_RETRIES: Final = 3  # Final: a checker reports any reassignment


class Node:
    # Since Python 3.14 annotations are evaluated lazily (PEP 649), so a class can
    # refer to itself without quotes or `from __future__ import annotations`.
    def __init__(self, value: int, next: Node | None = None) -> None:
        self.value = value
        self.next = next


def run() -> None:
    print("Executing: annotations are not enforced\n")

    assert greet("ana", 2) == "hi ana hi ana"
    assert average([1, 2, 3]) == 2

    # Passing the "wrong" type does not fail at runtime; a type checker would flag it.
    assert greet(42) == "hi 42"  # type: ignore[arg-type]

    # Annotations are stored on the function...
    assert greet.__annotations__ == {"name": str, "times": int, "return": str}

    # ...and on modules/classes for annotated variables.
    assert Movie.__annotations__["year"] is int

    print("Executing: generics and optionals\n")

    assert count_words(["a", "b", "a"]) == {"a": 2, "b": 1}
    assert find(["x", "y"], "y") == 1
    assert find(["x"], "z") is None
    assert (int | None) == Optional[int]
    assert apply(lambda x: x * 10, 4) == 40

    assert first([3, 2, 1]) == 3
    assert first(["a"]) == "a"
    assert shout("hey") == "hey"

    stack: Stack[int] = Stack()
    stack.push(1)
    stack.push(2)
    assert stack.pop() == 2

    # The type parameters are real objects you can inspect.
    (T,) = first.__type_params__
    assert T.__name__ == "T"
    assert Stack.__type_params__[0].__name__ == "T"
    assert shout.__type_params__[0].__bound__ is str

    print("Executing: type aliases\n")

    assert scale([1.0, 2.0], 2) == [2.0, 4.0]

    # A `type` alias is a TypeAliasType whose value is computed only when asked.
    assert isinstance(Vector, typing.TypeAliasType)
    assert Vector.__value__ == list[float]
    assert Pair.__type_params__[0].__name__ == "T"
    assert Pair[int].__args__ == (int,)
    assert Tree.__value__ == dict[str, Tree] | None

    print("Executing: TypedDict, Literal and Final\n")

    # At runtime a TypedDict is just a dict.
    movie: Movie = {"title": "Alien", "year": 1979}
    assert type(movie) is dict
    assert Movie.__required_keys__ == frozenset({"title", "year"})
    assert Movie.__optional_keys__ == frozenset({"rating"})

    assert typing.get_args(Mode) == ("r", "w")
    assert MAX_RETRIES == 3

    print("Executing: deferred annotations (3.14)\n")

    # Annotations are only evaluated when someone reads them. A name that doesn't
    # exist yet is fine at definition time:
    def later(item: NotDefinedYet) -> None:  # noqa: F821
        pass

    # Reading `__annotations__` evaluates them now, so the missing name fails...
    try:
        later.__annotations__
        raise AssertionError("evaluating the annotation should have failed")
    except NameError:
        pass

    # ...but `annotationlib` can read them without evaluating.
    as_strings = annotationlib.get_annotations(later, format=annotationlib.Format.STRING)
    assert as_strings == {"item": "NotDefinedYet", "return": "None"}

    as_refs = annotationlib.get_annotations(later, format=annotationlib.Format.FORWARDREF)
    assert isinstance(as_refs["item"], annotationlib.ForwardRef)

    # The self-referencing class resolves normally once the name exists.
    hints = typing.get_type_hints(Node.__init__)
    assert hints["next"] == Node | None
    assert Node(1, Node(2)).next.value == 2
