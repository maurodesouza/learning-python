"""Class 7: Dicts.

`dict` maps hashable keys to values (Rust's `HashMap`). Since Python 3.7 a
dict remembers insertion order.
"""

from collections import Counter, defaultdict


def run() -> None:
    print("Executing: Creating dicts\n")

    empty: dict[str, int] = {}
    assert empty == dict()

    ages = {"ana": 30, "bob": 25}
    assert ages == dict(ana=30, bob=25)
    assert dict([("ana", 30), ("bob", 25)]) == ages
    assert dict.fromkeys(["a", "b"], 0) == {"a": 0, "b": 0}
    assert dict(zip(["x", "y"], [1, 2])) == {"x": 1, "y": 2}

    # Keys must be hashable (immutable): str, int, tuple... not list.
    try:
        {[1, 2]: "nope"}
    except TypeError:
        unhashable = True
    else:
        unhashable = False

    assert unhashable

    print("Executing: Reading\n")

    assert ages["ana"] == 30

    try:
        ages["zoe"]
    except KeyError:
        missing = True
    else:
        missing = False

    assert missing

    # .get never raises: returns None or a default.
    assert ages.get("zoe") is None
    assert ages.get("zoe", 0) == 0
    assert "ana" in ages  # membership checks KEYS
    assert 30 not in ages

    print("Executing: Changing\n")

    ages["carl"] = 40  # insert
    ages["ana"] = 31  # update
    assert ages == {"ana": 31, "bob": 25, "carl": 40}

    removed = ages.pop("carl")
    assert removed == 40
    assert ages.pop("zoe", None) is None  # default avoids KeyError

    del ages["bob"]
    assert ages == {"ana": 31}

    ages.update({"bob": 26, "dan": 19})
    assert list(ages) == ["ana", "bob", "dan"]  # insertion order is kept

    print("Executing: Iterating\n")

    prices = {"apple": 3, "banana": 1, "cherry": 5}

    assert [key for key in prices] == ["apple", "banana", "cherry"]
    assert list(prices.keys()) == ["apple", "banana", "cherry"]
    assert list(prices.values()) == [3, 1, 5]

    total = 0
    for fruit, price in prices.items():
        total += price
    assert total == 9

    # Views are live: they reflect later changes.
    keys = prices.keys()
    prices["date"] = 4
    assert "date" in keys

    # Changing the size while iterating raises; iterate over a copy instead.
    for fruit in list(prices):
        if prices[fruit] < 2:
            del prices[fruit]
    assert "banana" not in prices

    cheapest = min(prices, key=prices.get)
    assert cheapest == "apple"

    print("Executing: Merging with | and |=\n")

    defaults = {"color": "blue", "size": 10}
    custom = {"size": 12}
    merged = defaults | custom  # right side wins on conflicts
    assert merged == {"color": "blue", "size": 12}
    assert defaults == {"color": "blue", "size": 10}  # untouched

    defaults |= custom  # in place
    assert defaults["size"] == 12

    assert {**{"a": 1}, **{"b": 2}} == {"a": 1, "b": 2}  # older unpacking style

    print("Executing: setdefault\n")

    # Returns the value if the key exists, otherwise inserts the default and returns it.
    groups: dict[str, list[str]] = {}
    for word in ["apple", "avocado", "banana"]:
        groups.setdefault(word[0], []).append(word)
    assert groups == {"a": ["apple", "avocado"], "b": ["banana"]}

    print("Executing: defaultdict\n")

    # Calls the factory to create missing values automatically.
    by_letter: defaultdict[str, list[str]] = defaultdict(list)
    for word in ["apple", "avocado", "banana"]:
        by_letter[word[0]].append(word)
    assert by_letter == {"a": ["apple", "avocado"], "b": ["banana"]}

    counts: defaultdict[str, int] = defaultdict(int)  # int() == 0
    for letter in "hello":
        counts[letter] += 1
    assert counts["l"] == 2
    assert counts["z"] == 0  # reading a missing key INSERTS it
    assert "z" in counts

    print("Executing: Counter\n")

    # A dict specialised in counting hashable things.
    letters = Counter("mississippi")
    assert letters["s"] == 4
    assert letters["z"] == 0  # missing keys count as 0 (without inserting)
    assert letters.most_common(2) == [("i", 4), ("s", 4)]

    letters.update("ss")
    assert letters["s"] == 6
    assert Counter("aab") + Counter("b") == Counter({"a": 2, "b": 2})
    assert letters.total() == 13
