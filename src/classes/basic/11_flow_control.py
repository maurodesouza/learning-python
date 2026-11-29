"""Class 11: Flow Control.

`if`/`elif`/`else`, `while`, `for` over anything iterable (`range`, `enumerate`,
`zip`), `break`/`continue`, the `else` clause on loops and the walrus `:=`.
"""


def classify(number: int) -> str:
    # `if` / `elif` / `else`: the first true branch wins, the rest are skipped.
    if number < 0:
        return "negative"
    elif number == 0:
        return "zero"
    elif number % 2 == 0:
        return "even"
    else:
        return "odd"


def run() -> None:
    print("Executing: if / elif / else\n")

    assert classify(-3) == "negative"
    assert classify(0) == "zero"
    assert classify(4) == "even"
    assert classify(7) == "odd"

    # Conditional expression (Python's "ternary"): value_if_true if cond else value_if_false
    age = 20
    status = "adult" if age >= 18 else "minor"
    assert status == "adult"

    # Any object has a truth value: 0, "", [], {}, set(), None and False are falsy.
    assert not 0 and not "" and not [] and not {} and not None
    assert 1 and "a" and [0] and {"k": 1}

    # Comparisons can be chained: `a < b < c` means `a < b and b < c`.
    x = 5
    assert 1 < x < 10
    assert not (1 < x > 10)

    print("Executing: while\n")

    # `while` repeats while the condition is true.
    countdown = 3
    steps = []

    while countdown > 0:
        steps.append(countdown)
        countdown -= 1

    assert steps == [3, 2, 1]

    # There is no `loop` keyword like Rust: use `while True` and `break`.
    total = 0

    while True:
        total += 10

        if total >= 30:
            break

    assert total == 30

    print("Executing: for with range\n")

    # `for` iterates over any iterable. `range(start, stop, step)` excludes `stop`.
    assert list(range(5)) == [0, 1, 2, 3, 4]
    assert list(range(2, 10, 3)) == [2, 5, 8]
    assert list(range(5, 0, -1)) == [5, 4, 3, 2, 1]

    squares = []

    for number in range(1, 4):
        squares.append(number * number)

    assert squares == [1, 4, 9]

    print("Executing: enumerate and zip\n")

    fruits = ["apple", "banana", "cherry"]

    # `enumerate` gives (index, item) pairs, no need for `range(len(...))`.
    indexed = []

    for index, fruit in enumerate(fruits, start=1):
        indexed.append(f"{index}. {fruit}")

    assert indexed == ["1. apple", "2. banana", "3. cherry"]

    # `zip` walks several iterables side by side and stops at the shortest one.
    prices = [1.5, 0.25, 3.0, 99.0]
    pairs = list(zip(fruits, prices))
    assert pairs == [("apple", 1.5), ("banana", 0.25), ("cherry", 3.0)]

    # `strict=True` raises if the lengths differ, instead of silently truncating.
    try:
        list(zip(fruits, prices, strict=True))
        raise AssertionError("zip(strict=True) should have raised")
    except ValueError:
        pass

    print("Executing: break and continue\n")

    odds = []

    for number in range(10):
        if number % 2 == 0:
            continue  # skip the rest of this iteration

        if number > 7:
            break  # leave the loop completely

        odds.append(number)

    assert odds == [1, 3, 5, 7]

    print("Executing: else on loops\n")

    # The `else` of a loop runs only when the loop was NOT stopped by `break`.
    # Think of it as "no break happened".
    def find(items: list[int], target: int) -> str:
        for item in items:
            if item == target:
                result = "found"
                break
        else:
            result = "not found"

        return result

    assert find([1, 2, 3], 2) == "found"
    assert find([1, 2, 3], 9) == "not found"

    # It works on `while` too.
    attempts = 0

    while attempts < 3:
        attempts += 1
    else:
        finished_normally = True

    assert finished_normally and attempts == 3

    print("Executing: walrus operator :=\n")

    # `:=` assigns AND returns the value, so you can use it inside an expression.
    data = [3, 8, 1, 9, 4]

    if (size := len(data)) > 3:
        message = f"list is long ({size} items)"

    assert message == "list is long (5 items)"
    assert size == 5  # the name stays available after the `if`

    # Classic use: read until a sentinel without repeating the read call.
    queue = ["a", "b", ""]
    read = []

    while (item := queue.pop(0)) != "":
        read.append(item)

    assert read == ["a", "b"]

    # Inside a comprehension, compute once and reuse.
    values = [1, 2, 3, 4]
    doubled_big = [double for value in values if (double := value * 2) > 4]
    assert doubled_big == [6, 8]
