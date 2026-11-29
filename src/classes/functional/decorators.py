"""Class 23: Decorators.

A decorator is a function that receives a function and returns another one.
`@decorator` above a `def` is just sugar for `func = decorator(func)`.
"""

import functools


def shout(function):
    # The simplest decorator: wrap the call and change the result.
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs).upper()

    return wrapper


def count_calls(function):
    # functools.wraps copies __name__, __doc__, __module__, __qualname__ and
    # __wrapped__ from the original function to the wrapper.
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return function(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def repeat(times: int):
    # A decorator with arguments is a factory: repeat(3) returns the decorator.
    def decorator(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            return [function(*args, **kwargs) for _ in range(times)]

        return wrapper

    return decorator


def bold(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        return f"<b>{function(*args, **kwargs)}</b>"

    return wrapper


def italic(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        return f"<i>{function(*args, **kwargs)}</i>"

    return wrapper


REGISTRY: dict[str, type] = {}


def register(cls):
    # A class decorator receives the class. This one doesn't wrap it, it only
    # records it and returns the same class.
    REGISTRY[cls.__name__] = cls
    return cls


def add_repr(cls):
    # Class decorators can also add methods (this is how @dataclass works).
    def __repr__(self):
        fields = ", ".join(f"{key}={value!r}" for key, value in vars(self).items())
        return f"{cls.__name__}({fields})"

    cls.__repr__ = __repr__
    return cls


def run() -> None:
    # Decorators are just functions

    print("Executing: Decorators are just functions\n")

    def greet(name: str) -> str:
        return f"hello, {name}"

    # Manual decoration: exactly what @shout does.
    loud_greet = shout(greet)
    assert loud_greet("ana") == "HELLO, ANA"

    @shout
    def farewell(name: str) -> str:
        return f"bye, {name}"

    assert farewell("ana") == "BYE, ANA"

    # Without functools.wraps the wrapper hides the original identity.
    assert farewell.__name__ == "wrapper"

    # functools.wraps

    print("Executing: functools.wraps\n")

    @count_calls
    def add(a: int, b: int) -> int:
        """Add two numbers."""
        return a + b

    assert add(1, 2) == 3
    assert add(3, 4) == 7
    assert add.calls == 2

    # Thanks to wraps, the metadata belongs to the original function.
    assert add.__name__ == "add"
    assert add.__doc__ == "Add two numbers."

    # And the original is reachable through __wrapped__.
    assert add.__wrapped__(10, 20) == 30
    assert add.calls == 2  # calling __wrapped__ skips the wrapper

    # Decorators with arguments

    print("Executing: Decorators with arguments\n")

    @repeat(3)
    def roll() -> str:
        return "dice"

    # Equivalent to: roll = repeat(3)(roll)
    assert roll() == ["dice", "dice", "dice"]
    assert roll.__name__ == "roll"

    # Stacking decorators

    print("Executing: Stacking decorators\n")

    # Decorators apply bottom-up: text = bold(italic(text)).
    # So the call goes through bold first, which calls italic, which calls text.
    @bold
    @italic
    def text() -> str:
        return "hi"

    assert text() == "<b><i>hi</i></b>"

    @italic
    @bold
    def other_text() -> str:
        return "hi"

    assert other_text() == "<i><b>hi</b></i>"

    # Class decorators

    print("Executing: Class decorators\n")

    @register
    @add_repr
    class Point:
        def __init__(self, x: int, y: int) -> None:
            self.x = x
            self.y = y

    assert REGISTRY["Point"] is Point
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"

    # Classes as decorators

    print("Executing: Classes as decorators\n")

    # Anything callable works as a decorator. A class decorates by creating an
    # instance, and the instance must define __call__.
    class Memoize:
        def __init__(self, function) -> None:
            functools.update_wrapper(self, function)
            self.function = function
            self.cache: dict = {}

        def __call__(self, n):
            if n not in self.cache:
                self.cache[n] = self.function(n)
            return self.cache[n]

    @Memoize
    def square(n: int) -> int:
        return n * n

    assert square(4) == 16
    assert square(4) == 16
    assert square.cache == {4: 16}
    assert square.__name__ == "square"
