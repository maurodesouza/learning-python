"""Class 28: itertools.

`itertools` is a toolbox of fast, lazy iterator building blocks: infinite
iterators, combining, slicing, grouping and chunking.

(The file is named `itertools_lesson.py` so it doesn't shadow the stdlib
`itertools` module.)
"""

import itertools
import operator


def run() -> None:
    # Infinite iterators: count and cycle

    print("Executing: Infinite iterators: count and cycle\n")

    # count(start, step) counts forever; always limit it (zip, islice, break).
    assert list(zip("abc", itertools.count(1))) == [("a", 1), ("b", 2), ("c", 3)]
    assert list(itertools.islice(itertools.count(10, 5), 3)) == [10, 15, 20]

    # cycle repeats an iterable forever.
    turns = itertools.cycle(["red", "green"])
    assert [next(turns) for _ in range(5)] == ["red", "green", "red", "green", "red"]

    # repeat(value, times) repeats a value.
    assert list(itertools.repeat("x", 3)) == ["x", "x", "x"]
    assert list(map(pow, [2, 3, 4], itertools.repeat(2))) == [4, 9, 16]

    # chain

    print("Executing: chain\n")

    # chain glues iterables one after another.
    assert list(itertools.chain([1, 2], (3,), range(4, 6))) == [1, 2, 3, 4, 5]

    # chain.from_iterable flattens one level of nesting, lazily.
    nested = [[1, 2], [3], [], [4, 5]]
    assert list(itertools.chain.from_iterable(nested)) == [1, 2, 3, 4, 5]

    # islice

    print("Executing: islice\n")

    # islice(iterable, stop) / (iterable, start, stop, step): slicing for any
    # iterator (iterators don't support [a:b]).
    assert list(itertools.islice("abcdefg", 3)) == ["a", "b", "c"]
    assert list(itertools.islice("abcdefg", 2, 6, 2)) == ["c", "e"]

    # generator[0:3] raises TypeError: generators aren't subscriptable.
    squares = (n * n for n in itertools.count())
    try:
        squares[0:3]  # type: ignore[index]
    except TypeError:
        pass

    assert list(itertools.islice(squares, 4)) == [0, 1, 4, 9]

    # takewhile and dropwhile cut based on a condition.
    data = [1, 3, 5, 6, 7, 9]
    assert list(itertools.takewhile(lambda n: n % 2, data)) == [1, 3, 5]
    assert list(itertools.dropwhile(lambda n: n % 2, data)) == [6, 7, 9]

    # groupby

    print("Executing: groupby\n")

    # groupby groups *consecutive* items with the same key.
    groups = [(key, list(items)) for key, items in itertools.groupby("aaabbca")]
    assert groups == [("a", ["a", "a", "a"]), ("b", ["b", "b"]), ("c", ["c"]), ("a", ["a"])]

    # To group all equal keys together, sort by the same key first.
    words = ["apple", "bob", "avocado", "banana", "cherry"]
    by_letter = {
        letter: list(items)
        for letter, items in itertools.groupby(sorted(words), key=operator.itemgetter(0))
    }
    assert by_letter == {
        "a": ["apple", "avocado"],
        "b": ["banana", "bob"],
        "c": ["cherry"],
    }

    # Run-length encoding in one line.
    encoded = [(char, len(list(group))) for char, group in itertools.groupby("WWWBBW")]
    assert encoded == [("W", 3), ("B", 2), ("W", 1)]

    # batched

    print("Executing: batched\n")

    # batched(iterable, n) splits into tuples of size n (Python 3.12+).
    assert list(itertools.batched("abcdefg", 3)) == [("a", "b", "c"), ("d", "e", "f"), ("g",)]

    # strict=True (3.13+) refuses an incomplete last batch.
    try:
        list(itertools.batched("abcdefg", 3, strict=True))
    except ValueError:
        pass
    else:
        raise AssertionError("the last batch is incomplete")

    assert list(itertools.batched(range(6), 2, strict=True)) == [(0, 1), (2, 3), (4, 5)]

    # pairwise

    print("Executing: pairwise\n")

    # pairwise gives overlapping pairs: (a, b), (b, c), ...
    assert list(itertools.pairwise([1, 2, 3, 4])) == [(1, 2), (2, 3), (3, 4)]

    # Differences between consecutive values.
    readings = [10, 13, 13, 20]
    assert [b - a for a, b in itertools.pairwise(readings)] == [3, 0, 7]

    # accumulate, product, permutations, combinations

    print("Executing: accumulate and combinatorics\n")

    # accumulate: running totals (or any binary function).
    assert list(itertools.accumulate([1, 2, 3, 4])) == [1, 3, 6, 10]
    assert list(itertools.accumulate([3, 1, 4, 1, 5], max)) == [3, 3, 4, 4, 5]
    assert list(itertools.accumulate([1, 2, 3], initial=100)) == [100, 101, 103, 106]

    # product: nested loops in one call.
    assert list(itertools.product("ab", [1, 2])) == [("a", 1), ("a", 2), ("b", 1), ("b", 2)]
    assert len(list(itertools.product([0, 1], repeat=3))) == 8

    # permutations (order matters) vs combinations (order doesn't).
    assert len(list(itertools.permutations("abc", 2))) == 6
    assert list(itertools.combinations("abc", 2)) == [("a", "b"), ("a", "c"), ("b", "c")]

    # tee and zip_longest

    print("Executing: tee and zip_longest\n")

    # tee splits one iterator into independent copies.
    source = iter([1, 2, 3])
    first, second = itertools.tee(source)
    assert list(first) == [1, 2, 3]
    assert list(second) == [1, 2, 3]

    # zip stops at the shortest; zip_longest fills the gaps.
    assert list(zip("ab", [1, 2, 3])) == [("a", 1), ("b", 2)]
    assert list(itertools.zip_longest("ab", [1, 2, 3], fillvalue="-")) == [
        ("a", 1),
        ("b", 2),
        ("-", 3),
    ]
