"""Class 8: Sets.

A `set` is an unordered collection of unique, hashable items with fast
membership tests (Rust's `HashSet`). `frozenset` is its immutable version.
"""


def run() -> None:
    print("Executing: Creating sets\n")

    numbers = {1, 2, 3, 2, 1}
    assert numbers == {1, 2, 3}  # duplicates are dropped

    empty = set()  # `{}` is an empty DICT, not a set
    assert isinstance({}, dict)
    assert len(empty) == 0

    assert set("hello") == {"h", "e", "l", "o"}
    assert len(set([1, 1, 1])) == 1

    # Removing duplicates while keeping order: use dict.fromkeys, not set.
    assert list(dict.fromkeys([3, 1, 3, 2, 1])) == [3, 1, 2]

    print("Executing: Adding and removing\n")

    colors = {"red"}
    colors.add("green")
    colors.add("red")  # already there: nothing happens
    colors.update(["blue", "yellow"])
    assert colors == {"red", "green", "blue", "yellow"}

    colors.remove("yellow")  # raises KeyError if missing
    colors.discard("purple")  # never raises
    assert colors == {"red", "green", "blue"}

    try:
        colors.remove("purple")
    except KeyError:
        missing = True
    else:
        missing = False

    assert missing

    print("Executing: Membership\n")

    # `in` on a set is O(1) on average, on a list it is O(n).
    allowed = {"admin", "editor"}
    assert "admin" in allowed
    assert "guest" not in allowed

    # Sets have no order and no indexes.
    # allowed[0]  # TypeError: 'set' object is not subscriptable

    print("Executing: Set operations\n")

    a = {1, 2, 3, 4}
    b = {3, 4, 5}

    assert a | b == {1, 2, 3, 4, 5}  # union
    assert a & b == {3, 4}  # intersection
    assert a - b == {1, 2}  # difference
    assert a ^ b == {1, 2, 5}  # symmetric difference (in one, not both)

    # Method versions accept any iterable, operators need sets.
    assert a.union([9]) == {1, 2, 3, 4, 9}
    assert a.intersection(range(3)) == {1, 2}

    assert {1, 2} <= a  # subset
    assert a >= {1, 2}  # superset
    assert {1, 2} < a  # proper subset
    assert a.isdisjoint({7, 8})

    # In-place operators.
    c = {1, 2}
    c |= {3}
    c -= {1}
    assert c == {2, 3}

    print("Executing: frozenset\n")

    frozen = frozenset([1, 2, 3])
    # frozen.add(4)  # AttributeError: 'frozenset' object has no attribute 'add'
    assert not hasattr(frozen, "add")

    # Being immutable, it is hashable: usable as dict key or inside another set.
    pairs = {frozenset({"ana", "bob"}): "friends"}
    assert pairs[frozenset({"bob", "ana"})] == "friends"  # order does not matter

    nested = {frozenset({1}), frozenset({2})}
    assert len(nested) == 2

    # Operations between set and frozenset return the type of the left operand.
    assert type(frozen | {4}) is frozenset
    assert type({4} | frozen) is set

    print("Executing: Set comprehension\n")

    lengths = {len(word) for word in ["hi", "hey", "yo", "hello"]}
    assert lengths == {2, 3, 5}
