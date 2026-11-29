"""Class 1: Variables and Mutability.

In Python a variable is a *name* bound to an object. There is no `let` or
`mut`: any name can be rebound, and whether you can change the object itself
depends on the object's type (mutable or immutable), not on the name.
"""

from typing import Final

# Constants are a naming convention: UPPER_CASE says "please do not rebind me".
# Python does not stop you; only `Final` (below) makes a type checker complain.
MAX_USERS = 10

# `Final` makes the intention explicit for type checkers (mypy, pyright).
# At runtime it is still a normal name.
APP_NAME: Final = "learning-python"


def run() -> None:
    print("Executing: Binding names\n")

    # `=` binds the name on the left to the object on the right.
    my_var = 23
    print(f"my_var = {my_var}")
    assert my_var == 23

    # Rebinding: the same name now points to another object.
    # Nothing is "mutated", the old object 23 is simply not referenced by my_var anymore.
    my_var = 5
    assert my_var == 5

    # A name can even be rebound to an object of another type (dynamic typing).
    my_var = "now I am a string"
    assert isinstance(my_var, str)

    # Multiple assignment and swapping, no temporary variable needed.
    a, b = 1, 2
    a, b = b, a
    assert (a, b) == (2, 1)

    # Chained assignment: both names point to the SAME object.
    x = y = 0
    assert x is y

    print("Executing: Mutable vs immutable objects\n")

    # `int`, `str`, `tuple` are immutable: operations create NEW objects.
    number = 10
    before = id(number)
    number += 1  # builds the object 11 and rebinds `number`
    assert id(number) != before

    text = "hello"
    # text[0] = "H"  # TypeError: 'str' object does not support item assignment
    text = "H" + text[1:]  # build a new string instead
    assert text == "Hello"

    # `list`, `dict`, `set` are mutable: the object changes in place.
    numbers = [1, 2, 3]
    before = id(numbers)
    numbers += [4]  # for lists `+=` extends the same object
    assert id(numbers) == before
    assert numbers == [1, 2, 3, 4]

    print("Executing: Constants\n")

    assert MAX_USERS == 10
    assert APP_NAME == "learning-python"

    # Nothing prevents rebinding them at module level, it is only a convention:
    #     APP_NAME = "x"  # runs fine, but a type checker reports it (Final)

    print("Executing: Deleting names\n")

    temporary = "bye"
    del temporary  # removes the NAME, not necessarily the object

    try:
        print(temporary)  # noqa: F821
    except UnboundLocalError:
        # The name exists in this function's scope but has no value anymore.
        deleted = True
    else:
        deleted = False

    assert deleted
