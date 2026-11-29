"""Class 2: Scopes.

Python looks names up in four scopes, in order: Local, Enclosing, Global,
Built-in (LEGB). Only functions (and classes, modules, comprehensions) create
scopes; `if`, `for`, `while` and `with` blocks do not.
"""

counter = 0  # global: lives in this module's namespace
color = "blue"


def read_global() -> str:
    # No assignment to `color` here, so the lookup goes L -> E -> G and finds the global.
    return color


def shadow_global() -> str:
    # Assigning creates a LOCAL name that hides (shadows) the global one.
    color = "red"
    return color


def increment_global() -> None:
    # To rebind a global from inside a function you must declare it.
    global counter
    counter += 1


def broken_increment() -> None:
    # Without `global`, the assignment makes `counter` local to the whole function,
    # so reading it before the assignment fails.
    counter += 1  # noqa: F823  UnboundLocalError


def make_counter():
    count = 0  # enclosing scope for `step`

    def step() -> int:
        # `nonlocal` rebinds the name in the nearest enclosing function scope.
        nonlocal count
        count += 1
        return count

    return step


def run() -> None:
    global counter

    print("Executing: LEGB lookup\n")

    assert read_global() == "blue"
    assert shadow_global() == "red"
    assert color == "blue"  # the global was never touched

    # Built-in scope: `len`, `print`, `max`... are found last.
    assert len("abc") == 3

    def shadow_builtin() -> int:
        # A local name hides the built-in inside this function only.
        # Please don't do this in real code.
        len = lambda value: -1  # noqa: E731
        return len("abc")

    assert shadow_builtin() == -1
    assert len("abc") == 3  # outside, the built-in is still there

    print("Executing: global\n")

    counter = 0
    increment_global()
    increment_global()
    assert counter == 2

    try:
        broken_increment()
    except UnboundLocalError as error:
        print(f"UnboundLocalError: {error}")
        failed = True
    else:
        failed = False

    assert failed

    print("Executing: nonlocal\n")

    step = make_counter()
    assert step() == 1
    assert step() == 2

    # Each call to make_counter creates a fresh enclosing scope.
    other = make_counter()
    assert other() == 1

    print("Executing: Blocks do not create scopes\n")

    if True:
        inside_if = "visible after the if"

    assert inside_if == "visible after the if"

    for index in range(3):
        pass

    # The loop variable keeps its last value after the loop.
    assert index == 2

    # Comprehensions DO have their own scope: `item` does not leak.
    squares = [item * item for item in range(3)]
    assert squares == [0, 1, 4]
    assert "item" not in locals()

    print("Executing: Inspecting scopes\n")

    def show_locals():
        local_value = 42
        return locals()

    assert show_locals() == {"local_value": 42}
    assert "counter" in globals()
