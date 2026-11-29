"""Class 5: Lists.

`list` is Python's growable, ordered and mutable sequence (like Rust's `Vec`),
but it can hold objects of any type.
"""


def run() -> None:
    print("Executing: Creating lists\n")

    empty: list[int] = []
    assert empty == list()
    assert len(empty) == 0

    numbers = [1, 2, 3, 4, 5]
    mixed = [1, "two", 3.0, None]  # allowed, though usually a sign to use a tuple/class
    assert len(mixed) == 4

    assert list("abc") == ["a", "b", "c"]
    assert list(range(3)) == [0, 1, 2]

    # Beware: `*` repeats the SAME inner object.
    grid = [[0] * 2] * 2
    grid[0][0] = 9
    assert grid == [[9, 0], [9, 0]]  # both rows changed!

    grid = [[0] * 2 for _ in range(2)]  # a comprehension creates distinct rows
    grid[0][0] = 9
    assert grid == [[9, 0], [0, 0]]

    print("Executing: Indexing and slicing\n")

    assert numbers[0] == 1
    assert numbers[-1] == 5
    assert numbers[1:3] == [2, 3]
    assert numbers[::-1] == [5, 4, 3, 2, 1]

    # Slices are copies...
    copy = numbers[:]
    copy[0] = 100
    assert numbers[0] == 1

    # ...but assigning TO a slice replaces part of the list in place.
    letters = ["a", "b", "c", "d"]
    letters[1:3] = ["X"]
    assert letters == ["a", "X", "d"]

    print("Executing: Adding\n")

    items = [1, 2]
    items.append(3)  # one item at the end
    items.extend([4, 5])  # every item of an iterable
    items.insert(0, 0)  # at an index (O(n))
    assert items == [0, 1, 2, 3, 4, 5]

    assert [1, 2] + [3] == [1, 2, 3]  # `+` builds a new list

    print("Executing: Removing\n")

    items = [10, 20, 30, 20, 40]
    last = items.pop()  # removes and returns the last item
    assert last == 40
    first = items.pop(0)  # by index
    assert first == 10
    items.remove(20)  # first occurrence by VALUE
    assert items == [30, 20]
    del items[0]
    assert items == [20]
    items.clear()
    assert items == []

    try:
        [].pop()
    except IndexError:
        empty_pop = True
    else:
        empty_pop = False

    assert empty_pop

    print("Executing: Searching\n")

    colors = ["red", "green", "blue", "green"]
    assert "blue" in colors
    assert colors.index("green") == 1
    assert colors.count("green") == 2

    print("Executing: Sorting\n")

    values = [3, 1, 2]
    result = values.sort()  # in place, returns None
    assert result is None
    assert values == [1, 2, 3]

    values = [3, 1, 2]
    ordered = sorted(values)  # new list, the original stays untouched
    assert ordered == [1, 2, 3]
    assert values == [3, 1, 2]

    words = ["banana", "Apple", "cherry"]
    assert sorted(words) == ["Apple", "banana", "cherry"]  # uppercase sorts first
    assert sorted(words, key=str.lower) == ["Apple", "banana", "cherry"]
    assert sorted(words, key=len) == ["Apple", "banana", "cherry"]
    assert sorted(words, reverse=True) == ["cherry", "banana", "Apple"]

    # Sorting is stable: equal keys keep their original order.
    people = [("ana", 30), ("bob", 25), ("carl", 30)]
    by_age = sorted(people, key=lambda person: person[1])
    assert by_age == [("bob", 25), ("ana", 30), ("carl", 30)]

    values = [1, 2, 3]
    values.reverse()
    assert values == [3, 2, 1]

    print("Executing: Useful built-ins\n")

    numbers = [4, 8, 15, 16, 23, 42]
    assert sum(numbers) == 108
    assert min(numbers) == 4 and max(numbers) == 42
    assert any(n > 40 for n in numbers)
    assert all(n > 0 for n in numbers)
