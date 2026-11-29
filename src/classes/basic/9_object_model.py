"""Class 9: Object Model.

Python's answer to Rust's copy/move: assignment NEVER copies. It only binds
another name to the same object. Copies happen only when you ask for them.
"""

import copy


def append_item(items: list[int]) -> None:
    # The parameter is a new name for the caller's object (pass by object reference).
    items.append(99)


def rebind(items: list[int]) -> None:
    # Rebinding the local name does not affect the caller.
    items = [0]  # noqa: F841


def run() -> None:
    print("Executing: Identity vs equality\n")

    a = [1, 2, 3]
    b = [1, 2, 3]
    c = a

    assert a == b  # same VALUE (calls __eq__)
    assert a is not b  # different OBJECTS
    assert a is c  # same object, two names
    assert id(a) == id(c)

    # Use `is` only for singletons: None, True, False.
    value = None
    assert value is None

    # Small ints and some strings are cached by CPython, so `is` may look like
    # it works for them. It is an implementation detail: always compare with ==.
    assert 256 == int("256")

    print("Executing: Aliasing\n")

    original = [1, 2]
    alias = original  # NOT a copy
    alias.append(3)
    assert original == [1, 2, 3]  # changed through the other name

    # Functions receive the same object.
    append_item(original)
    assert original == [1, 2, 3, 99]

    rebind(original)
    assert original == [1, 2, 3, 99]

    print("Executing: Mutable vs immutable\n")

    # With immutable objects aliasing is harmless: "changing" creates a new object.
    x = 10
    y = x
    y += 1
    assert x == 10 and y == 11

    s = "abc"
    t = s
    t += "d"
    assert s == "abc"

    # With mutable objects `+=` changes the shared object.
    first = [1]
    second = first
    second += [2]
    assert first == [1, 2]

    print("Executing: Shallow copy\n")

    nested = [[1, 2], [3, 4]]

    shallow = copy.copy(nested)  # same as nested.copy(), list(nested) or nested[:]
    assert shallow == nested
    assert shallow is not nested  # new outer list...
    assert shallow[0] is nested[0]  # ...but the inner lists are shared

    shallow.append([5])
    assert len(nested) == 2  # the outer lists are independent

    shallow[0].append(99)
    assert nested[0] == [1, 2, 99]  # the inner list is shared!

    print("Executing: Deep copy\n")

    nested = [[1, 2], [3, 4]]
    deep = copy.deepcopy(nested)  # copies recursively, like Rust's .clone()
    deep[0].append(99)
    assert nested[0] == [1, 2]
    assert deep[0] == [1, 2, 99]

    # deepcopy handles cycles too.
    cycle: list = [1]
    cycle.append(cycle)
    cloned = copy.deepcopy(cycle)
    assert cloned[1] is cloned

    print("Executing: Copying dicts\n")

    config = {"name": "app", "tags": ["a"]}
    shallow_config = config.copy()
    shallow_config["name"] = "other"
    shallow_config["tags"].append("b")
    assert config == {"name": "app", "tags": ["a", "b"]}

    print("Executing: Garbage collection\n")

    # An object lives while something references it (reference counting).
    # `del` removes a name; the object goes away when no names/references remain.
    data = [1, 2, 3]
    keep = data
    del data
    assert keep == [1, 2, 3]  # still alive through `keep`
