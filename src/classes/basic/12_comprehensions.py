"""Class 12: Comprehensions.

A compact way to build lists, dicts and sets from another iterable:
`[expression for item in iterable if condition]`.
"""


def run() -> None:
    print("Executing: list comprehension\n")

    # The long way...
    squares = []

    for number in range(5):
        squares.append(number**2)

    # ...and the same thing as a comprehension.
    assert squares == [number**2 for number in range(5)] == [0, 1, 4, 9, 16]

    print("Executing: conditional comprehension\n")

    # A trailing `if` FILTERS items.
    evens = [number for number in range(10) if number % 2 == 0]
    assert evens == [0, 2, 4, 6, 8]

    # An `if/else` BEFORE the `for` is a conditional expression: it TRANSFORMS every item.
    labels = ["even" if number % 2 == 0 else "odd" for number in range(4)]
    assert labels == ["even", "odd", "even", "odd"]

    # Both together.
    words = ["Python", "is", "a", "fun", "language"]
    long_upper = [word.upper() for word in words if len(word) > 2]
    assert long_upper == ["PYTHON", "FUN", "LANGUAGE"]

    print("Executing: dict comprehension\n")

    # {key: value for ...}
    lengths = {word: len(word) for word in words}
    assert lengths["Python"] == 6 and lengths["a"] == 1

    # Swap keys and values.
    codes = {"BR": "Brazil", "PT": "Portugal"}
    by_name = {name: code for code, name in codes.items()}
    assert by_name == {"Brazil": "BR", "Portugal": "PT"}

    print("Executing: set comprehension\n")

    # {value for ...} removes duplicates automatically.
    first_letters = {word[0].lower() for word in ["apple", "avocado", "banana", "blueberry"]}
    assert first_letters == {"a", "b"}

    # Careful: `{}` alone is an empty DICT, not a set.
    assert type({}) is dict
    assert type(set()) is set

    print("Executing: nested comprehensions\n")

    # Several `for`s read left to right, exactly like nested loops.
    pairs = [(x, y) for x in range(3) for y in range(2)]
    # Same as:
    # for x in range(3):
    #     for y in range(2):
    #         pairs.append((x, y))
    assert pairs == [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1)]

    # Flatten a matrix.
    matrix = [[1, 2, 3], [4, 5, 6]]
    flat = [cell for row in matrix for cell in row]
    assert flat == [1, 2, 3, 4, 5, 6]

    # A comprehension INSIDE another one builds nested structures (transpose).
    transposed = [[row[column] for row in matrix] for column in range(3)]
    assert transposed == [[1, 4], [2, 5], [3, 6]]

    print("Executing: scope of the loop variable\n")

    # The loop variable of a comprehension does not leak to the outer scope.
    item = "outside"
    _ = [item for item in range(3)]
    assert item == "outside"

    print("Executing: generator expression (preview)\n")

    # With parentheses you get a lazy generator, not a list (see the iterators lessons).
    lazy = (number * 2 for number in range(3))
    assert not isinstance(lazy, list)
    assert list(lazy) == [0, 2, 4]

    # Functions that consume iterables accept it without extra parentheses.
    assert sum(number for number in range(101)) == 5050
