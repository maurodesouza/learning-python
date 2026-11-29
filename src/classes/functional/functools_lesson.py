"""Class 24: functools.

The `functools` module holds tools to build and combine functions: partial
application, folding, caching and single dispatch (overloading by type).

(The file is named `functools_lesson.py` so it doesn't shadow the stdlib
`functools` module.)
"""

import functools
import operator


def power(base: int, exponent: int) -> int:
    return base ** exponent


@functools.lru_cache(maxsize=128)
def fibonacci(n: int) -> int:
    # Without the cache this recursion is exponential; with it, each n is
    # computed only once.
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


@functools.singledispatch
def describe(value) -> str:
    # The base function: used when no registered type matches.
    return f"something: {value!r}"


@describe.register
def _(value: int) -> str:
    # The type comes from the annotation of the first parameter.
    return f"int: {value}"


@describe.register
def _(value: list) -> str:
    return f"list with {len(value)} items"


@describe.register(str)
def _(value) -> str:
    # Or the type is passed explicitly to register().
    return f"str: {value!r}"


def run() -> None:
    # partial

    print("Executing: partial\n")

    # `partial` freezes some arguments and returns a new callable.
    square = functools.partial(power, exponent=2)
    cube = functools.partial(power, exponent=3)

    assert square(5) == 25
    assert cube(2) == 8

    # The frozen pieces are inspectable.
    assert square.func is power
    assert square.keywords == {"exponent": 2}

    # Positional arguments are frozen from the left.
    two_to_the = functools.partial(power, 2)
    assert two_to_the(10) == 1024

    # A handy real use: int with a fixed base.
    from_binary = functools.partial(int, base=2)
    assert from_binary("1010") == 10

    # reduce

    print("Executing: reduce\n")

    # reduce(function, iterable, initial) folds the items into one value:
    # ((((1 + 2) + 3) + 4) + 5)
    assert functools.reduce(lambda acc, n: acc + n, [1, 2, 3, 4, 5]) == 15

    # With operator functions instead of lambdas.
    assert functools.reduce(operator.mul, [1, 2, 3, 4, 5]) == 120

    # The initial value is used as the first accumulator...
    assert functools.reduce(operator.add, [1, 2, 3], 100) == 106

    # ...and is required for empty iterables.
    assert functools.reduce(operator.add, [], 0) == 0

    try:
        functools.reduce(operator.add, [])
    except TypeError:
        pass
    else:
        raise AssertionError("reduce() of an empty sequence needs an initial value")

    # Folding into something other than a number.
    words = ["a", "bb", "a", "ccc", "bb", "a"]
    counts = functools.reduce(lambda acc, w: acc | {w: acc.get(w, 0) + 1}, words, {})
    assert counts == {"a": 3, "bb": 2, "ccc": 1}

    # lru_cache and cache

    print("Executing: lru_cache and cache\n")

    fibonacci.cache_clear()
    assert fibonacci(30) == 832040

    info = fibonacci.cache_info()
    # 31 distinct inputs (0..30) were computed: every other call was a hit.
    assert info.misses == 31
    assert info.hits == 28
    assert info.maxsize == 128

    # Calling again is a pure cache hit.
    fibonacci(30)
    assert fibonacci.cache_info().hits == 29

    # `functools.cache` is an unbounded lru_cache (maxsize=None), simpler and
    # a bit faster when the inputs are limited.
    calls: list[str] = []

    @functools.cache
    def load(name: str) -> str:
        calls.append(name)
        return name.upper()

    assert load("a") == "A"
    assert load("a") == "A"
    assert load("b") == "B"
    assert calls == ["a", "b"]

    # Arguments must be hashable, because they become the cache key.
    try:
        load(["not", "hashable"])
    except TypeError:
        pass
    else:
        raise AssertionError("lists can't be cache keys")

    # singledispatch

    print("Executing: singledispatch\n")

    # The implementation is chosen by the type of the first argument.
    assert describe(42) == "int: 42"
    assert describe("hi") == "str: 'hi'"
    assert describe([1, 2, 3]) == "list with 3 items"
    assert describe(3.5) == "something: 3.5"

    # Subclasses use the closest registered parent: bool is a subclass of int.
    assert describe(True) == "int: True"

    assert describe.dispatch(float) is describe.registry[object]
