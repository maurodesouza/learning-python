"""Class 21: Lambdas.

Functions are objects: they can be stored in variables, passed to other
functions and returned from them. `lambda` builds a small anonymous function.
"""

from operator import itemgetter


def double(value: int) -> int:
    return value * 2


def apply(function, value):
    # A higher-order function: it receives another function as an argument.
    return function(value)


def run() -> None:
    # Functions as values

    print("Executing: Functions as values\n")

    # A `def` creates a function object and binds it to a name, like `x = 1`.
    times_two = double  # no parentheses: we take the function, we don't call it

    assert times_two is double
    assert times_two(4) == 8
    assert apply(double, 5) == 10

    # Functions are objects, so they have attributes.
    assert double.__name__ == "double"
    assert callable(double)

    # They can live inside data structures.
    operations = {"double": double, "negate": lambda x: -x}
    assert operations["double"](3) == 6
    assert operations["negate"](3) == -3

    # Lambda syntax

    print("Executing: Lambda syntax\n")

    # `lambda <params>: <expression>` is a function with a single expression.
    # The value of the expression is returned automatically (no `return`).
    add = lambda a, b: a + b  # noqa: E731 (assigning a lambda is only for the demo)
    assert add(2, 3) == 5

    # Lambdas accept defaults, *args and **kwargs like any function.
    greet = lambda name, greeting="Hello": f"{greeting}, {name}!"  # noqa: E731
    assert greet("Ana") == "Hello, Ana!"
    assert greet("Ana", greeting="Hi") == "Hi, Ana!"

    total = lambda *numbers: sum(numbers)  # noqa: E731
    assert total(1, 2, 3) == 6

    # Every lambda is named "<lambda>", which makes tracebacks less clear.
    # That's why PEP 8 prefers `def` when the function gets a name.
    assert add.__name__ == "<lambda>"

    # A lambda can't hold statements (no `=`, `return`, `if:` blocks)...
    # bad = lambda x: y = x  # SyntaxError
    # ...but a conditional *expression* is fine.
    sign = lambda n: "positive" if n > 0 else "negative" if n < 0 else "zero"  # noqa: E731
    assert [sign(n) for n in (5, -2, 0)] == ["positive", "negative", "zero"]

    # Immediately invoked lambda (rare, but it shows a lambda is just a value).
    assert (lambda x: x ** 2)(7) == 49

    # map and filter

    print("Executing: map and filter\n")

    numbers = [1, 2, 3, 4, 5, 6]

    # `map(function, iterable)` applies the function to each item, lazily.
    doubled = map(lambda n: n * 2, numbers)
    assert not isinstance(doubled, list)  # it's a lazy `map` iterator
    assert list(doubled) == [2, 4, 6, 8, 10, 12]
    assert list(doubled) == []  # iterators are consumed only once

    # `map` with many iterables zips them together.
    assert list(map(lambda a, b: a + b, [1, 2], [10, 20])) == [11, 22]

    # `filter(function, iterable)` keeps the items where the function is truthy.
    evens = filter(lambda n: n % 2 == 0, numbers)
    assert list(evens) == [2, 4, 6]

    # `filter(None, ...)` keeps only the truthy items.
    assert list(filter(None, [0, 1, "", "a", None, [], [0]])) == [1, "a", [0]]

    # Comprehensions usually read better than map/filter with lambdas.
    assert [n * 2 for n in numbers if n % 2 == 0] == list(
        map(lambda n: n * 2, filter(lambda n: n % 2 == 0, numbers))
    )

    # sorted, min and max with key=

    print("Executing: sorted, min and max with key=\n")

    words = ["banana", "Apple", "cherry", "date"]

    # Default ordering for strings is by code point: uppercase comes first.
    assert sorted(words) == ["Apple", "banana", "cherry", "date"]

    # `key=` receives a function that turns each item into the value compared.
    assert sorted(words, key=len) == ["date", "Apple", "banana", "cherry"]
    assert sorted(words, key=str.lower) == ["Apple", "banana", "cherry", "date"]
    assert sorted(words, key=lambda w: w[-1]) == ["banana", "Apple", "date", "cherry"]

    # Sorting is stable: equal keys keep their original order ("banana" before
    # "cherry", both have 6 letters). `reverse=True` flips the result.
    assert sorted(words, key=len, reverse=True) == ["banana", "cherry", "Apple", "date"]

    people = [("Ana", 31), ("Bruno", 25), ("Carla", 31)]

    # Sort by age, then by name (ascending), using a tuple as the key.
    by_age = sorted(people, key=lambda p: (p[1], p[0]))
    assert by_age == [("Bruno", 25), ("Ana", 31), ("Carla", 31)]

    # `operator.itemgetter(1)` is a ready-made `lambda p: p[1]`.
    assert sorted(people, key=itemgetter(1)) == sorted(people, key=lambda p: p[1])

    # min / max accept the same key=.
    assert max(people, key=lambda p: p[1]) == ("Ana", 31)  # first of the ties
    assert min(words, key=len) == "date"
