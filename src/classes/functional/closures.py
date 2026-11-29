"""Class 22: Closures.

A closure is a function that remembers the variables of the scope where it was
created, even after that scope has finished running.
"""


def make_multiplier(factor: int):
    # `factor` is a local variable of make_multiplier...
    def multiply(value: int) -> int:
        # ...and the inner function captures it.
        return value * factor

    return multiply


def make_counter():
    count = 0

    def increment() -> int:
        # Without `nonlocal`, `count += 1` would create a new local variable
        # and fail with UnboundLocalError (it reads before assigning).
        nonlocal count
        count += 1
        return count

    return increment


def make_broken_counter():
    count = 0

    def increment() -> int:
        count += 1  # noqa: F823 (this is the bug we're showing)
        return count

    return increment


def make_accumulator():
    # Mutating a captured object doesn't need `nonlocal`: the name `items`
    # is never rebound, only the list it points to changes.
    items: list[int] = []

    def add(value: int) -> list[int]:
        items.append(value)
        return items

    return add


def run() -> None:
    # Capturing variables

    print("Executing: Capturing variables\n")

    double = make_multiplier(2)
    triple = make_multiplier(3)

    # make_multiplier already returned, but each function remembers its factor.
    assert double(5) == 10
    assert triple(5) == 15

    # The captured variables live in "cells", visible in `__closure__`.
    assert double.__code__.co_freevars == ("factor",)
    assert double.__closure__[0].cell_contents == 2
    assert triple.__closure__[0].cell_contents == 3

    # A plain function without captured variables has no closure.
    assert make_multiplier.__closure__ is None

    # Closures capture variables, not values

    print("Executing: Closures capture variables, not values\n")

    message = "hello"

    def show() -> str:
        return message

    # The lookup happens when the function runs, not when it's created.
    message = "changed"
    assert show() == "changed"

    # The late binding pitfall

    print("Executing: The late binding pitfall\n")

    # Every lambda captures the same variable `i`. When they run, the loop has
    # ended and `i` is 2, so they all return 2.
    functions = [lambda: i for i in range(3)]
    assert [f() for f in functions] == [2, 2, 2]

    # Fix 1: a default argument is evaluated at definition time, so each
    # lambda keeps the value `i` had in that iteration.
    functions = [lambda i=i: i for i in range(3)]
    assert [f() for f in functions] == [0, 1, 2]

    # Fix 2: a factory function creates a new scope (a new `factor`) per call.
    functions = [make_multiplier(i) for i in range(3)]
    assert [f(10) for f in functions] == [0, 10, 20]

    # nonlocal counters

    print("Executing: nonlocal counters\n")

    counter = make_counter()
    other_counter = make_counter()

    assert counter() == 1
    assert counter() == 2
    assert counter() == 3

    # Each call to make_counter creates an independent `count`.
    assert other_counter() == 1

    # Forgetting `nonlocal` makes `count` local to increment, so it's read
    # before it has a value.
    broken = make_broken_counter()

    try:
        broken()
        raised = False
    except UnboundLocalError:
        raised = True

    assert raised

    # Mutating captured objects

    print("Executing: Mutating captured objects\n")

    add = make_accumulator()
    add(1)
    add(2)
    assert add(3) == [1, 2, 3]

    # Closures as lightweight objects

    print("Executing: Closures as lightweight objects\n")

    # A closure can keep private state, a little like an object with one method.
    def make_bank_account(balance: int):
        def deposit(amount: int) -> int:
            nonlocal balance
            balance += amount
            return balance

        def withdraw(amount: int) -> int:
            nonlocal balance

            if amount > balance:
                raise ValueError("insufficient funds")

            balance -= amount
            return balance

        # Both functions share the very same `balance` cell.
        return deposit, withdraw

    deposit, withdraw = make_bank_account(100)

    assert deposit(50) == 150
    assert withdraw(30) == 120

    try:
        withdraw(1_000)
    except ValueError as error:
        assert str(error) == "insufficient funds"

    assert deposit.__closure__[0] is withdraw.__closure__[0]
