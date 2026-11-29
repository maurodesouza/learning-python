"""Class 10: Functions.

`def` creates a function object. Parameters can be passed by position or by
name, have defaults, collect extras with `*args` / `**kwargs`, and be forced
to be positional-only (`/`) or keyword-only (`*`).
"""


def greet(name: str, greeting: str = "Hello") -> str:
    """Docstrings document a function and are available at runtime."""
    return f"{greeting}, {name}!"


def no_return():
    pass  # a function without `return` returns None


def bad_append(item: int, items: list[int] = []) -> list[int]:  # noqa: B006
    # PITFALL: the default list is created ONCE, when `def` runs,
    # and shared by every call that does not pass `items`.
    items.append(item)
    return items


def good_append(item: int, items: list[int] | None = None) -> list[int]:
    # Fix: use None as the default and create the list inside.
    if items is None:
        items = []
    items.append(item)
    return items


def total(*numbers: int) -> int:
    # *args collects extra positional arguments into a tuple.
    assert isinstance(numbers, tuple)
    return sum(numbers)


def build_tag(tag: str, **attributes: str) -> str:
    # **kwargs collects extra keyword arguments into a dict.
    attrs = "".join(f' {key}="{value}"' for key, value in attributes.items())
    return f"<{tag}{attrs}>"


def markers(a, b, /, c, *, d):
    # a, b: positional-only (before /)
    # c: positional or keyword
    # d: keyword-only (after *)
    return a, b, c, d


def divide(a: int, b: int) -> tuple[int, int]:
    # "Multiple return values" is a tuple.
    return a // b, a % b


def run() -> None:
    print("Executing: Calling functions\n")

    assert greet("Ana") == "Hello, Ana!"
    assert greet("Ana", "Hi") == "Hi, Ana!"  # positional
    assert greet(greeting="Hey", name="Bob") == "Hey, Bob!"  # keywords, any order
    assert no_return() is None

    # Functions are objects: they have attributes and can be passed around.
    assert greet.__name__ == "greet"
    assert greet.__doc__ is not None
    say = greet
    assert say("Carl") == "Hello, Carl!"

    print("Executing: Mutable default pitfall\n")

    assert bad_append(1) == [1]
    assert bad_append(2) == [1, 2]  # surprise: the same list again!
    assert bad_append.__defaults__ == ([1, 2],)

    assert good_append(1) == [1]
    assert good_append(2) == [2]

    print("Executing: *args and **kwargs\n")

    assert total() == 0
    assert total(1, 2, 3) == 6
    assert build_tag("a", href="/home", id="link") == '<a href="/home" id="link">'

    # Unpacking at the call site.
    numbers = [1, 2, 3]
    assert total(*numbers) == 6
    options = {"name": "Dan", "greeting": "Yo"}
    assert greet(**options) == "Yo, Dan!"

    print("Executing: / and * markers\n")

    assert markers(1, 2, 3, d=4) == (1, 2, 3, 4)
    assert markers(1, 2, c=3, d=4) == (1, 2, 3, 4)

    try:
        markers(a=1, b=2, c=3, d=4)  # a and b cannot be passed by name
    except TypeError as error:
        print(f"TypeError: {error}")
        positional_only = True
    else:
        positional_only = False

    assert positional_only

    try:
        markers(1, 2, 3, 4)  # type: ignore[misc]  d must be passed by name
    except TypeError:
        keyword_only = True
    else:
        keyword_only = False

    assert keyword_only

    print("Executing: Returning multiple values\n")

    quotient, remainder = divide(17, 5)
    assert (quotient, remainder) == (3, 2)
    assert divide(17, 5) == (3, 2)

    print("Executing: Nested functions and recursion\n")

    def factorial(n: int) -> int:
        return 1 if n <= 1 else n * factorial(n - 1)

    assert factorial(5) == 120

    # Annotations are just metadata: Python does not enforce them at runtime.
    assert greet(42) == "Hello, 42!"  # type: ignore[arg-type]
    assert greet.__annotations__["return"] is str
