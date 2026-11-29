# learning-python

## Overview

This project is my hands-on guide to **reading and writing Python**. It's split
into small lessons ("classes"), each one focused on a single topic. Lessons live
under `src/classes/` and run one at a time from `src/main.py`, so you can open a
lesson, tweak the code, run it and see what happens.

Everything targets **Python 3.14** and uses the **standard library only**.

Lessons prove what they say with plain `assert` statements instead of prints, so
if the program runs without an `AssertionError`, every claim in the file is true.
(So don't run them with `python3 -O`: it strips every `assert`.)

This README is a **quick recap** of the lessons. Read it when you forget how
something works, then jump into the lesson file for the full example.

## Contents

**Basics**

1. [Variables and Mutability](#1-variables-and-mutability)
2. [Scopes](#2-scopes)
3. [Scalar Types](#3-scalar-types)
4. [Strings](#4-strings)
5. [Lists](#5-lists)
6. [Tuples](#6-tuples)
7. [Dicts](#7-dicts)
8. [Sets](#8-sets)
9. [Object Model](#9-object-model)
10. [Functions](#10-functions)
11. [Flow Control](#11-flow-control)
12. [Comprehensions](#12-comprehensions)
13. [Match](#13-match)
14. [Exceptions](#14-exceptions)
15. [Modules and Packages](#15-modules-and-packages)
16. [Classes](#16-classes)
17. [Inheritance](#17-inheritance)
18. [Dataclasses](#18-dataclasses)
19. [Enums](#19-enums)
20. [Type Hints](#20-type-hints)

**Functional**

21. [Lambdas](#21-lambdas)
22. [Closures](#22-closures)
23. [Decorators](#23-decorators)
24. [functools](#24-functools)

**Iterators**

25. [The Iterator Protocol](#25-the-iterator-protocol)
26. [Generators](#26-generators)
27. [yield from](#27-yield-from)
28. [itertools](#28-itertools)

**Data Model**

29. [Dunder Methods](#29-dunder-methods)
30. [Properties and Descriptors](#30-properties-and-descriptors)
31. [Protocols](#31-protocols)
32. [Context Managers](#32-context-managers)

**Concurrency**

33. [Threads](#33-threads)
34. [Locks](#34-locks)
35. [Queues](#35-queues)
36. [Synchronization Primitives](#36-synchronization-primitives)
37. [Thread Pool](#37-thread-pool)
38. [Multiprocessing](#38-multiprocessing)
39. [asyncio Basics](#39-asyncio-basics)
40. [asyncio Synchronization](#40-asyncio-synchronization)

**Extras**

- [Exercises](#exercises)
- [Which one do I use?](#which-one-do-i-use)
- [How to run](#how-to-run)

---

# Basics

## 1. Variables and Mutability

> Lesson file: [`src/classes/basic/1_variables_and_mutability.py`](src/classes/basic/1_variables_and_mutability.py)

A variable is a **name bound to an object**. There is no `let` or `mut`: any
name can be rebound, even to another type. Whether the *object* can change
depends on its type (mutable or immutable), not on the name.

```python
my_var = 23
my_var = "now I am a string"  # rebinding, dynamic typing

a, b = 1, 2
a, b = b, a                   # swap, no temp variable

MAX_USERS = 10                # constant by convention (UPPER_CASE)
APP_NAME: Final = "app"       # typing.Final: type checkers forbid rebinding
```

- `int`, `str`, `tuple` are immutable: `number += 1` builds a **new** object.
- `list`, `dict`, `set` are mutable: `numbers += [4]` changes the **same** object.
- `del name` removes the name, not necessarily the object.

[Back to top](#learning-python)

## 2. Scopes

> Lesson file: [`src/classes/basic/2_scopes.py`](src/classes/basic/2_scopes.py)

Names are looked up in **LEGB** order: Local, Enclosing, Global, Built-in.
Only functions, classes, modules and comprehensions create scopes, **blocks don't**.

```python
counter = 0

def increment_global():
    global counter      # rebind the module-level name
    counter += 1

def make_counter():
    count = 0
    def step():
        nonlocal count  # rebind the enclosing function's name
        count += 1
        return count
    return step

if True:
    inside_if = "still visible after the if"
```

- Assigning to a name anywhere in a function makes it **local to the whole
  function**: `counter += 1` without `global` raises `UnboundLocalError`.
- A `for` variable keeps its last value after the loop; a comprehension
  variable doesn't leak.

[Back to top](#learning-python)

## 3. Scalar Types

> Lesson file: [`src/classes/basic/3_scalar_types.py`](src/classes/basic/3_scalar_types.py)

| Type | Example | Notes |
| --- | --- | --- |
| `int` | `2**100`, `1_000`, `0xFF` | arbitrary precision, never overflows |
| `float` | `3.14`, `1e308` | IEEE 754 double (`f64`) |
| `complex` | `3 + 4j` | `.real`, `.imag`, `abs()` |
| `bool` | `True`, `False` | subclass of `int` (`True + True == 2`) |
| `None` | `None` | the single "no value" object, compare with `is` |

```python
7 / 2    # 3.5  true division, always float
7 // 2   # 3    floor division
-7 // 2  # -4   floors towards minus infinity
0.1 + 0.2 == 0.3              # False, use math.isclose
round(2.5)                    # 2, banker's rounding
Decimal("0.1") + Decimal("0.2") == Decimal("0.3")  # True, exact
```

Falsy values: `0`, `0.0`, `""`, `[]`, `{}`, `set()`, `None`. Everything else is truthy.
`and` / `or` return one of the operands: `"" or "default"` is `"default"`.

Conversions: `int("42")`, `int("ff", 16)`, `int(3.99) == 3`, `float("1.5")`,
`str(10)`. `int("4.2")` raises `ValueError`.

[Back to top](#learning-python)

## 4. Strings

> Lesson file: [`src/classes/basic/4_strings.py`](src/classes/basic/4_strings.py)

`str` is an **immutable** sequence of Unicode code points; methods always return
new strings.

```python
word = "learning"
word[0], word[-1]   # 'l', 'g'
word[:5], word[5:]  # 'learn', 'ing'
word[::-1]          # 'gninrael'

name, version = "Python", 3.14
f"{name} {version}"   # 'Python 3.14'
f"{3.14159:.2f}"      # '3.14'
f"{42:05d}"           # '00042'
f"{2 + 3 = }"         # '2 + 3 = 5' (debugging)
```

| Method | Result |
| --- | --- |
| `"  a  ".strip()` | `"a"` |
| `"a,b".split(",")` | `["a", "b"]` |
| `"-".join(["a", "b"])` | `"a-b"` |
| `"hi".replace("i", "o")` | `"ho"` |
| `"hello".find("z")` | `-1` (`.index` raises) |
| `"v1.2".removeprefix("v")` | `"1.2"` |

`bytes` are raw bytes. Move between them with `encode` / `decode`:

```python
"ação".encode("utf-8")  # b'a\xc3\xa7\xc3\xa3o' (6 bytes, 4 characters)
b"hello".decode()       # 'hello'
```

[Back to top](#learning-python)

## 5. Lists

> Lesson file: [`src/classes/basic/5_lists.py`](src/classes/basic/5_lists.py)

`list` is the growable, ordered, mutable sequence (Rust's `Vec`).

```python
items = [1, 2]
items.append(3)        # one item
items.extend([4, 5])   # many items
items.insert(0, 0)     # at an index

items.pop()            # removes and returns the last
items.pop(0)           # by index
items.remove(2)        # first occurrence by VALUE
del items[0]
```

### Sorting

```python
values.sort()                  # in place, returns None
sorted(values)                 # new list
sorted(words, key=str.lower)   # custom key
sorted(words, reverse=True)
```

Sorting is **stable**: items with equal keys keep their original order.

> Pitfall: `[[0] * 2] * 2` repeats the **same** inner list. Use
> `[[0] * 2 for _ in range(2)]`.

[Back to top](#learning-python)

## 6. Tuples

> Lesson file: [`src/classes/basic/6_tuples.py`](src/classes/basic/6_tuples.py)

A `tuple` is an **immutable** sequence, ideal for a fixed group of values. The
comma makes the tuple, not the parentheses.

```python
point = 1, 2
single = (1,)          # one-item tuple needs the comma
low, high = min_max([5, 3, 9])   # unpacking a returned tuple

head, *tail = [1, 2, 3, 4]       # 1, [2, 3, 4]
first, *middle, last = "abcde"   # middle == ['b', 'c', 'd']
```

Tuples (of hashable items) are hashable, so they work as dict keys.

### Named tuples

```python
class Point(NamedTuple):
    x: int
    y: int = 0

p = Point(3)
p.x, p[0]              # 3, 3
p._replace(y=5)        # Point(x=3, y=5), a new tuple
```

[Back to top](#learning-python)

## 7. Dicts

> Lesson file: [`src/classes/basic/7_dicts.py`](src/classes/basic/7_dicts.py)

`dict` maps hashable keys to values and keeps **insertion order**.

```python
ages = {"ana": 30, "bob": 25}
ages["ana"]              # 30, KeyError if missing
ages.get("zoe", 0)       # 0, never raises
ages.pop("bob")          # remove and return

for name, age in ages.items():
    ...

merged = defaults | custom   # right side wins
defaults |= custom           # in place

groups.setdefault(key, []).append(value)
```

### `defaultdict` and `Counter`

```python
by_letter = defaultdict(list)
by_letter["a"].append("apple")   # missing key -> list() created

letters = Counter("mississippi")
letters["s"]                     # 4
letters.most_common(2)           # [('i', 4), ('s', 4)]
```

> Changing a dict's size while iterating raises `RuntimeError`: iterate over
> `list(d)` instead.

[Back to top](#learning-python)

## 8. Sets

> Lesson file: [`src/classes/basic/8_sets.py`](src/classes/basic/8_sets.py)

A `set` holds **unique, hashable** items, unordered, with O(1) membership.

```python
empty = set()           # {} is an empty DICT
colors.add("red")
colors.remove("x")      # KeyError if missing
colors.discard("x")     # never raises

a | b   # union
a & b   # intersection
a - b   # difference
a ^ b   # symmetric difference
{1, 2} <= a             # subset
```

`frozenset` is the immutable (and hashable) version: usable as a dict key or
inside another set.

[Back to top](#learning-python)

## 9. Object Model

> Lesson file: [`src/classes/basic/9_object_model.py`](src/classes/basic/9_object_model.py)

Python's answer to Rust's copy/move: **assignment never copies**, it binds
another name to the same object.

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

a == b      # True:  same value
a is b      # False: different objects
a is c      # True:  two names, one object
```

| Operation | Outer object | Inner objects |
| --- | --- | --- |
| `b = a` | shared | shared |
| `copy.copy(a)` / `a[:]` / `a.copy()` | new | shared |
| `copy.deepcopy(a)` | new | new (recursively, like `.clone()`) |

- Functions receive the caller's object: mutating it is visible outside,
  rebinding the parameter isn't.
- Use `is` only for singletons (`None`, `True`, `False`).

[Back to top](#learning-python)

## 10. Functions

> Lesson file: [`src/classes/basic/10_functions.py`](src/classes/basic/10_functions.py)

```python
def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"

greet("Ana")                         # positional
greet(greeting="Hey", name="Bob")    # keywords, any order

def total(*numbers): ...             # extra positionals -> tuple
def build_tag(tag, **attributes): ...  # extra keywords -> dict

def markers(a, b, /, c, *, d): ...
# a, b: positional-only | c: either | d: keyword-only

total(*[1, 2, 3])                    # unpack at the call site
greet(**{"name": "Dan"})

def divide(a, b):
    return a // b, a % b             # "many values" = one tuple
```

> **Mutable default pitfall**: `def f(items=[])` creates the list **once**, when
> `def` runs, and every call shares it. Use `items=None` and create it inside.

[Back to top](#learning-python)

## 11. Flow Control

> Lesson file: [`src/classes/basic/11_flow_control.py`](src/classes/basic/11_flow_control.py)

```python
if x > 0:
    ...
elif x == 0:
    ...
else:
    ...

label = "even" if n % 2 == 0 else "odd"   # conditional expression

for i in range(0, 10, 2): ...             # 0, 2, 4, 6, 8
for index, item in enumerate(items): ...
for name, age in zip(names, ages, strict=True): ...  # strict: lengths must match
```

`else` on a loop runs when the loop **was not broken**, great for searches:

```python
for n in numbers:
    if n < 0:
        break
else:
    print("no negative number")
```

The walrus `:=` assigns inside an expression:

```python
while (line := next_line()) != "":
    ...
```

[Back to top](#learning-python)

## 12. Comprehensions

> Lesson file: [`src/classes/basic/12_comprehensions.py`](src/classes/basic/12_comprehensions.py)

```python
[n * n for n in range(5)]                  # list
[n for n in range(10) if n % 2 == 0]       # filter
["even" if n % 2 == 0 else "odd" for n in range(3)]  # transform
{word: len(word) for word in words}        # dict
{len(word) for word in words}              # set
[(x, y) for x in range(2) for y in range(2)]   # nested, left to right
[[0] * 3 for _ in range(2)]                # distinct rows
(n * n for n in range(5))                  # generator expression (lazy)
```

- `if` at the end **filters**; `if/else` before `for` **transforms**.
- The loop variable lives in the comprehension's own scope and doesn't leak.

[Back to top](#learning-python)

## 13. Match

> Lesson file: [`src/classes/basic/13_match.py`](src/classes/basic/13_match.py)

Structural pattern matching compares a value against patterns and binds names.

```python
match command:
    case []:
        return "empty"
    case ["go", direction]:          # sequence pattern, binds direction
        return f"going {direction}"
    case ["drop", *items]:           # star captures the rest
        return f"dropping {len(items)} items"
    case {"type": "click", "position": (x, y)}:   # mapping pattern
        return f"click at {x},{y}"
    case Point(x=0, y=0):            # class pattern
        return "origin"
    case Point(x=x, y=y) if x == y:  # guard
        return "diagonal"
    case 200 | 201:                  # literals with "or"
        return "ok"
    case _:                          # wildcard
        return "unknown"
```

> A bare name in a `case` **captures** (always matches). To compare against a
> constant use a dotted name: `case Color.RED:`.

[Back to top](#learning-python)

## 14. Exceptions

> Lesson file: [`src/classes/basic/14_exceptions.py`](src/classes/basic/14_exceptions.py)

```python
try:
    value = int(text)
except ValueError as error:   # only what you expect
    ...
else:                         # runs if nothing was raised
    ...
finally:                      # always runs (cleanup)
    ...
```

### Custom exceptions and chaining

```python
class AppError(Exception): ...
class NotFoundError(AppError): ...

try:
    config["missing"]
except KeyError as error:
    raise AppError("bad config") from error   # sets __cause__
```

`raise` alone re-raises; `raise X from None` hides the original context.

### Exception groups (3.11+)

```python
try:
    raise ExceptionGroup("many", [ValueError("a"), TypeError("b")])
except* ValueError:
    ...   # handles the ValueErrors
except* TypeError:
    ...   # and, separately, the TypeErrors
```

`error.add_note("extra context")` attaches notes shown in the traceback.

[Back to top](#learning-python)

## 15. Modules and Packages

> Lesson file: [`src/classes/basic/15_modules_and_packages.py`](src/classes/basic/15_modules_and_packages.py)
>
> Example package: [`src/modules/`](src/modules/)

Every `.py` file is a **module**; a folder with `__init__.py` is a **package**.

```python
import math                          # bind the module
from modules.helpers import describe # bind one name
from collections import Counter as Tally  # rename

importlib.import_module("classes.basic.15_modules_and_packages")  # by string
```

```text
src/modules/
├── __init__.py      # re-exports Apple, Orange; defines __all__
├── helpers.py
├── script.py        # has the if __name__ == "__main__": block
└── fruit/
    ├── __init__.py
    ├── apple.py     # from ..helpers import describe
    └── orange.py
```

- `from .x import y` = "next to me", `from ..x import y` = "one package up".
  Relative imports only work inside a package.
- Modules are imported **once** and cached in `sys.modules`.
- `if __name__ == "__main__":` runs only when the file is executed
  (`cd src && python3 -m modules.script`), not when imported.
- `_name` means "internal" by convention, not real privacy.

[Back to top](#learning-python)

## 16. Classes

> Lesson file: [`src/classes/basic/16_classes.py`](src/classes/basic/16_classes.py)

```python
class Dog:
    species = "canine"           # class attribute: shared

    def __init__(self, name):
        self.name = name         # instance attribute

    def speak(self):
        return f"{self.name} says woof"

    @classmethod
    def from_string(cls, text):  # alternative constructor, gets the class
        return cls(text.strip())

    @staticmethod
    def is_valid_name(name):     # plain function living in the class
        return name.isalpha()
```

- Setting `instance.species = ...` creates an instance attribute that
  **shadows** the class one.
- A **mutable** class attribute (`tricks = []`) is shared by every instance:
  create it in `__init__` instead.
- `__name` is name-mangled to `_Class__name` (avoids clashes, not privacy).

[Back to top](#learning-python)

## 17. Inheritance

> Lesson file: [`src/classes/basic/17_inheritance.py`](src/classes/basic/17_inheritance.py)

```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)    # call the parent
        self.breed = breed

isinstance(Dog("a", "b"), Animal)  # True
issubclass(Dog, Animal)            # True
```

With multiple inheritance, methods are looked up in the **MRO** (method
resolution order), `Class.__mro__`. In a diamond each class appears once and
`super()` follows the MRO, not just "the parent".

### Abstract base classes

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

# Shape()  # TypeError: can't instantiate abstract class
```

`Shape.register(Other)` makes a *virtual subclass* without inheriting.

[Back to top](#learning-python)

## 18. Dataclasses

> Lesson file: [`src/classes/basic/18_dataclasses.py`](src/classes/basic/18_dataclasses.py)

`@dataclass` generates `__init__`, `__repr__` and `__eq__` from annotations.

```python
from dataclasses import dataclass, field, replace

@dataclass
class Item:
    name: str
    price: float = 0.0
    tags: list[str] = field(default_factory=list)   # never `= []`

    def __post_init__(self):                        # validation after __init__
        if self.price < 0:
            raise ValueError("negative price")
```

| Option | Effect |
| --- | --- |
| `frozen=True` | immutable (assignment raises `FrozenInstanceError`), hashable; change with `replace()` |
| `order=True` | `<`, `>` comparing fields in order |
| `slots=True` | uses `__slots__`: less memory, no new attributes |
| `kw_only=True` | fields must be passed by keyword |

Helpers: `asdict`, `astuple`, `fields`, `replace`.

[Back to top](#learning-python)

## 19. Enums

> Lesson file: [`src/classes/basic/19_enums.py`](src/classes/basic/19_enums.py)

```python
from enum import Enum, IntEnum, StrEnum, Flag, auto

class Color(Enum):
    RED = 1
    GREEN = 2

Color.RED.name, Color.RED.value   # 'RED', 1
Color(1) is Color.RED              # lookup by value
Color["GREEN"]                     # lookup by name
list(Color)                        # iterable

class Level(IntEnum): LOW = 1      # compares with ints
class Mode(StrEnum): READ = auto() # value 'read', behaves like a str

class Perm(Flag):
    R = auto(); W = auto(); X = auto()
Perm.R | Perm.W                    # combinable bits
```

Members are singletons (compare with `is`). Two names with the same value are
**aliases**; `@unique` forbids that.

[Back to top](#learning-python)

## 20. Type Hints

> Lesson file: [`src/classes/basic/20_type_hints.py`](src/classes/basic/20_type_hints.py)

Annotations describe types for tools (mypy, pyright, the editor). Python does
**not** enforce them at runtime.

```python
def first[T](items: list[T]) -> T | None:   # PEP 695 generic function
    return items[0] if items else None

class Box[T]:                                # generic class
    def __init__(self, value: T): self.value = value

type Json = dict[str, Json] | list[Json] | str | int | None   # type alias

class Movie(TypedDict):
    title: str
    year: int
    rating: NotRequired[float]

Mode = Literal["r", "w"]
MAX_RETRIES: Final = 3
```

### Deferred annotations (3.14)

Annotations are evaluated only **when read**, so forward references need no
quotes. Reading `__annotations__` evaluates them (a missing name raises
`NameError`); `annotationlib` can read them without evaluating:

```python
def later(item: NotDefinedYet) -> None: ...

annotationlib.get_annotations(later, format=annotationlib.Format.STRING)
# {'item': 'NotDefinedYet', 'return': 'None'}
```

[Back to top](#learning-python)

---

# Functional

## 21. Lambdas

> Lesson file: [`src/classes/functional/lambdas.py`](src/classes/functional/lambdas.py)

Functions are objects: store them, pass them, return them. `lambda` builds a
small anonymous function made of **one expression**.

```python
square = lambda n: n * n
operations = {"add": lambda a, b: a + b, "mul": lambda a, b: a * b}

list(map(str.upper, ["a", "b"]))           # ['A', 'B']
list(filter(lambda n: n % 2, range(5)))    # [1, 3]
sorted(people, key=lambda p: p[1])         # sort by the 2nd item
max(words, key=len)
sorted(rows, key=itemgetter(1))            # operator.itemgetter
```

`map` and `filter` are **lazy** iterators and can be consumed only once.
A comprehension is usually clearer than `map` + `lambda`.

[Back to top](#learning-python)

## 22. Closures

> Lesson file: [`src/classes/functional/closures.py`](src/classes/functional/closures.py)

A closure remembers the variables of the scope where it was created.

```python
def make_multiplier(factor):
    def multiply(n):
        return n * factor     # factor is captured
    return multiply

double = make_multiplier(2)
double(5)                     # 10
double.__closure__[0].cell_contents  # 2
```

### Late binding pitfall

Closures capture **variables**, not values: they read them when they run.

```python
funcs = [lambda: i for i in range(3)]
[f() for f in funcs]                       # [2, 2, 2]

funcs = [lambda i=i: i for i in range(3)]  # fix: default argument
[f() for f in funcs]                       # [0, 1, 2]
```

To rebind a captured variable use `nonlocal` (without it: `UnboundLocalError`).

[Back to top](#learning-python)

## 23. Decorators

> Lesson file: [`src/classes/functional/decorators.py`](src/classes/functional/decorators.py)

A decorator receives a function and returns another. `@decorator` is sugar for
`func = decorator(func)`.

```python
import functools

def logged(func):
    @functools.wraps(func)          # keep __name__, __doc__, __wrapped__
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result
    return wrapper

def repeat(times):                  # decorator WITH arguments: a factory
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]
        return wrapper
    return decorator

@bold
@italic                             # applied bottom-up: bold(italic(f))
def text(): ...
```

Class decorators receive a **class** (e.g. to register it or add a `__repr__`),
and any class with `__call__` can be used as a decorator.

[Back to top](#learning-python)

## 24. functools

> Lesson file: [`src/classes/functional/functools_lesson.py`](src/classes/functional/functools_lesson.py)

```python
from functools import partial, reduce, lru_cache, cache, singledispatch

power_of_two = partial(pow, 2)          # fix arguments
reduce(lambda acc, n: acc * n, [1, 2, 3, 4], 1)   # 24, fold

@lru_cache(maxsize=128)                 # memoize (args must be hashable)
def fib(n): ...
fib.cache_info()                        # hits, misses, maxsize, currsize

@singledispatch                         # overload by the 1st argument's type
def describe(value): return "something"

@describe.register
def _(value: int): return "an int"
```

`reduce` of an empty sequence without an initial value raises `TypeError`.
`@cache` is `lru_cache(maxsize=None)`.

[Back to top](#learning-python)

---

# Iterators

## 25. The Iterator Protocol

> Lesson file: [`src/classes/iterators/iterator_protocol.py`](src/classes/iterators/iterator_protocol.py)

- **Iterable**: has `__iter__`, which returns an iterator (`list`, `str`, `dict`...).
- **Iterator**: has `__next__`, returns the next item or raises `StopIteration`.
  Its `__iter__` returns itself, so it can be consumed **only once**.

```python
it = iter([1, 2])
next(it), next(it)      # 1, 2
next(it, "done")        # 'done' instead of StopIteration

class Countdown:
    def __init__(self, start): self.current = start
    def __iter__(self): return self
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1
```

A `for` loop is just `it = iter(x)` + `next(it)` until `StopIteration`.
`iter(callable, sentinel)` calls the function until it returns the sentinel.

[Back to top](#learning-python)

## 26. Generators

> Lesson file: [`src/classes/iterators/generators.py`](src/classes/iterators/generators.py)

A function with `yield` returns a **generator**: an iterator that runs the body
step by step, pausing at each `yield`.

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

list(countdown(3))          # [3, 2, 1]

def naturals():             # infinite, fine because it's lazy
    n = 0
    while True:
        yield n
        n += 1

sum(n * n for n in range(1_000_000))   # generator expression: no big list
```

- Nothing runs until you ask for the next item.
- `gen.send(value)` resumes the generator and makes `yield` evaluate to `value`
  (prime it with `next()` first).
- `return value` ends it; the value travels in `StopIteration.value`.
- `gen.close()` raises `GeneratorExit` inside, so `finally` blocks run.

[Back to top](#learning-python)

## 27. yield from

> Lesson file: [`src/classes/iterators/yield_from.py`](src/classes/iterators/yield_from.py)

`yield from iterable` yields every item of another iterable or generator, and
evaluates to the inner generator's `return` value.

```python
def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)   # recursive delegation
        else:
            yield item

list(flatten([1, [2, [3]]]))           # [1, 2, 3]
```

### Pipelines

```python
lines = read_lines(text)
stripped = (line.strip() for line in lines)
non_empty = (line for line in stripped if line)
pairs = parse(non_empty)
```

Each stage pulls only what the next one asks for: nothing is processed ahead of time.

[Back to top](#learning-python)

## 28. itertools

> Lesson file: [`src/classes/iterators/itertools_lesson.py`](src/classes/iterators/itertools_lesson.py)

| Function | Example | Result |
| --- | --- | --- |
| `count(10, 5)` | `islice(count(10, 5), 3)` | `10, 15, 20` |
| `cycle` | `islice(cycle("ab"), 3)` | `a, b, a` |
| `chain` | `chain([1], [2, 3])` | `1, 2, 3` |
| `islice` | `islice(range(10), 2, 8, 2)` | `2, 4, 6` |
| `groupby` | `groupby("aabbbc")` | `a:2, b:3, c:1` (consecutive only) |
| `batched` | `batched("abcde", 2)` | `('a','b'), ('c','d'), ('e',)` |
| `pairwise` | `pairwise([1, 2, 3])` | `(1, 2), (2, 3)` |
| `accumulate` | `accumulate([1, 2, 3])` | `1, 3, 6` |
| `product` / `permutations` / `combinations` | `combinations("abc", 2)` | `ab, ac, bc` |
| `zip_longest` | `zip_longest("ab", "x", fillvalue="-")` | `(a, x), (b, -)` |

> `groupby` only groups **consecutive** items: sort by the same key first.
> `batched(..., strict=True)` raises `ValueError` if the last batch is short.

[Back to top](#learning-python)

---

# Data Model

## 29. Dunder Methods

> Lesson file: [`src/classes/data_model/dunder_methods.py`](src/classes/data_model/dunder_methods.py)

"Dunder" methods plug your objects into Python's syntax.

| Syntax | Calls |
| --- | --- |
| `repr(x)` / `str(x)` | `__repr__` / `__str__` |
| `a == b`, `hash(a)` | `__eq__`, `__hash__` |
| `a + b`, `2 * a` | `__add__`, `__rmul__` |
| `len(x)`, `x[i]`, `v in x` | `__len__`, `__getitem__`, `__contains__` |
| `bool(x)` | `__bool__` (fallback: `__len__`) |
| `a < b` | `__lt__` |

```python
from functools import total_ordering

@total_ordering            # define __eq__ and __lt__, get the rest
class Version:
    def __init__(self, major, minor): self.parts = (major, minor)
    def __eq__(self, other): return self.parts == other.parts
    def __lt__(self, other): return self.parts < other.parts
```

> Defining `__eq__` without `__hash__` makes instances **unhashable**. Return
> `NotImplemented` (not `False`) for types you don't support.

[Back to top](#learning-python)

## 30. Properties and Descriptors

> Lesson file: [`src/classes/data_model/properties_and_descriptors.py`](src/classes/data_model/properties_and_descriptors.py)

```python
class Temperature:
    def __init__(self, celsius): self.celsius = celsius

    @property
    def celsius(self): return self._celsius

    @celsius.setter
    def celsius(self, value):           # validation on assignment
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):               # read-only computed attribute
        return self._celsius * 9 / 5 + 32
```

A **descriptor** is a class attribute with `__get__` / `__set__`; `@property`
and methods are descriptors. `__set_name__` tells it the attribute's name, so
one `Positive()` validator can be reused for many fields.

`__slots__ = ("x", "y")` fixes the allowed attributes: less memory, and
`obj.z = 1` raises `AttributeError`.

[Back to top](#learning-python)

## 31. Protocols

> Lesson file: [`src/classes/data_model/protocols.py`](src/classes/data_model/protocols.py)

**Duck typing**: what matters is what an object can *do*. `typing.Protocol`
writes that down for type checkers (structural typing: like Go interfaces; unlike Rust
traits, no explicit `impl` is needed).

```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class Drawable(Protocol):
    def draw(self) -> str: ...

class Circle:                 # no inheritance needed
    def draw(self) -> str: return "circle"

isinstance(Circle(), Drawable)  # True (checks the method EXISTS, not its signature)
```

`collections.abc` describes the built-in protocols: `Iterable`, `Iterator`,
`Sized`, `Container`, `Sequence`, `Mapping`, `Hashable`... Inheriting from
`Sequence` and defining `__getitem__` + `__len__` gives you `__contains__`,
`__iter__`, `index` and `count` for free.

[Back to top](#learning-python)

## 32. Context Managers

> Lesson file: [`src/classes/data_model/context_managers.py`](src/classes/data_model/context_managers.py)

`with` guarantees setup and cleanup, even when the block raises (Python's take
on Rust's `Drop`).

```python
class Resource:
    def __enter__(self):
        return self                  # bound by `as`
    def __exit__(self, exc_type, exc, tb):
        ...                          # cleanup, always runs
        return False                 # True would swallow the exception

from contextlib import contextmanager, suppress, ExitStack

@contextmanager
def opened(name):
    print("setup")
    try:
        yield name                   # the block runs here
    finally:
        print("cleanup")

with suppress(FileNotFoundError):    # ignore one exception type
    ...

with ExitStack() as stack:           # a dynamic number of managers
    files = [stack.enter_context(opened(n)) for n in names]
```

`ExitStack` closes everything in **reverse** order. Several managers fit in one
`with a, b:`.

[Back to top](#learning-python)

---

# Concurrency

## 33. Threads

> Lesson file: [`src/classes/concurrency/threads.py`](src/classes/concurrency/threads.py)

```python
import threading

thread = threading.Thread(target=work, args=(1,))
thread.start()
thread.join()               # wait for it to finish

daemon = threading.Thread(target=forever, daemon=True)  # killed when the program exits
```

- Results don't come back from `join()`: write them to a shared structure (or
  use a [thread pool](#37-thread-pool)).
- **The GIL**: in the default CPython build only one thread runs Python code
  at a time. Threads speed up **I/O-bound** work (waiting), not CPU-bound work.
- Python 3.14 ships an officially supported **free-threaded** build
  (`python3.14t`) without the GIL; `sys._is_gil_enabled()` tells which one runs.

[Back to top](#learning-python)

## 34. Locks

> Lesson file: [`src/classes/concurrency/locks.py`](src/classes/concurrency/locks.py)

`counter += 1` is read-modify-write: two threads can interleave and **lose
updates** (a race). A `Lock` makes the critical section run one thread at a time.

```python
lock = threading.Lock()

def increment():
    global counter
    with lock:              # acquire ... release, even on exceptions
        counter += 1

lock.acquire(timeout=0.1)   # False if it couldn't get the lock in time

rlock = threading.RLock()   # the SAME thread may acquire it again (recursion)
```

Unlike Rust's `Mutex<T>`, a Python lock is **separate from the data**: nothing
stops code from touching the data without the lock.

[Back to top](#learning-python)

## 35. Queues

> Lesson file: [`src/classes/concurrency/queues.py`](src/classes/concurrency/queues.py)

`queue.Queue` is a thread-safe FIFO: the Python analog of Rust's channels.

```python
import queue

q = queue.Queue()
SENTINEL = None

def producer():
    for n in range(5):
        q.put(n)
    q.put(SENTINEL)         # "no more items" (like dropping the Sender)

def consumer():
    while (item := q.get()) is not SENTINEL:
        ...
```

- `q.task_done()` + `q.join()`: wait until every item was processed.
- `Queue(maxsize=2)`: `put` blocks when full (back-pressure).
- `LifoQueue` (stack) and `PriorityQueue` (smallest first).

[Back to top](#learning-python)

## 36. Synchronization Primitives

> Lesson file: [`src/classes/concurrency/sync_primitives.py`](src/classes/concurrency/sync_primitives.py)

| Primitive | Does | Rust analog |
| --- | --- | --- |
| `Event` | a flag: `set()`, `wait()` until set | - |
| `Condition` | sleep until a condition holds: `wait_for(predicate)`, `notify_all()` | `Condvar` |
| `Semaphore(n)` | at most `n` threads inside at once | - |
| `BoundedSemaphore(n)` | same, but releasing too often raises `ValueError` | - |
| `Barrier(n)` | everyone waits until `n` threads arrive | `Barrier` |

```python
condition = threading.Condition()

with condition:
    condition.wait_for(lambda: len(items) > 0)   # releases the lock while waiting

with condition:
    items.append(1)
    condition.notify_all()
```

[Back to top](#learning-python)

## 37. Thread Pool

> Lesson file: [`src/classes/concurrency/thread_pool.py`](src/classes/concurrency/thread_pool.py)

`ThreadPoolExecutor` reuses a few worker threads and gives you `Future`s.

```python
from concurrent.futures import ThreadPoolExecutor, as_completed

with ThreadPoolExecutor(max_workers=4) as pool:
    results = list(pool.map(fetch, urls))        # results in INPUT order

    futures = [pool.submit(fetch, url) for url in urls]
    for future in as_completed(futures):         # in COMPLETION order
        future.result()                          # re-raises the task's exception
```

- `future.exception()`, `future.add_done_callback(fn)`, `wait(futures)`.
- `future.cancel()` only works for tasks that haven't started yet.

[Back to top](#learning-python)

## 38. Multiprocessing

> Lesson file: [`src/classes/concurrency/multiprocessing_lesson.py`](src/classes/concurrency/multiprocessing_lesson.py)

Each process has its own interpreter and its own GIL, so **CPU-bound** Python
code really runs in parallel. The price: no shared memory, and arguments and
results are **pickled** (copied) between processes.

```python
from concurrent.futures import ProcessPoolExecutor

def sum_of_squares(limit):        # must live at MODULE level (picklable)
    return sum(n * n for n in range(limit))

if __name__ == "__main__":        # required: children re-import the main module
    with ProcessPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(sum_of_squares, [20_000, 30_000]))
```

- Lambdas and nested functions can't be pickled, so they can't be sent.
- A list passed to a child is a **copy**: changes there don't come back.
- The default start method on Linux is `forkserver` since 3.14 (`spawn` on
  macOS and Windows).

[Back to top](#learning-python)

## 39. asyncio Basics

> Lesson file: [`src/classes/concurrency/asyncio_basics.py`](src/classes/concurrency/asyncio_basics.py)

One thread, cooperative multitasking: `await` pauses a coroutine and lets the
event loop run others. Ideal for lots of concurrent I/O.

```python
import asyncio

async def fetch(n):
    await asyncio.sleep(0.1)
    return n

async def main():
    await fetch(1); await fetch(2)          # sequential: ~0.2s

    results = await asyncio.gather(fetch(1), fetch(2))   # concurrent: ~0.1s

    async with asyncio.TaskGroup() as tg:   # structured concurrency (3.11+)
        task = tg.create_task(fetch(3))
    task.result()

    await asyncio.to_thread(blocking_io)    # run blocking code off the loop

asyncio.run(main())
```

- Calling `fetch(1)` only creates a coroutine object; nothing runs until it is
  awaited or wrapped in a task.
- In a `TaskGroup`, one failure cancels the siblings and errors arrive as an
  `ExceptionGroup` (handle with `except*`).
- `time.sleep` inside a coroutine **blocks the whole loop**: use `await asyncio.sleep`.

[Back to top](#learning-python)

## 40. asyncio Synchronization

> Lesson file: [`src/classes/concurrency/asyncio_sync.py`](src/classes/concurrency/asyncio_sync.py)

asyncio has its own `Queue`, `Lock` and `Semaphore`. They are for coroutines on
one loop and are **not** thread-safe.

```python
queue = asyncio.Queue()
await queue.put(item)
item = await queue.get()

lock = asyncio.Lock()
async with lock:             # needed when the critical section has an await
    ...

semaphore = asyncio.Semaphore(3)
async with semaphore:        # at most 3 coroutines inside
    ...

try:
    async with asyncio.timeout(0.1):   # 3.11+
        await slow()
except TimeoutError:
    ...

task.cancel()                # raises CancelledError inside the task
```

When catching `asyncio.CancelledError` for cleanup, **re-raise it**.
`asyncio.shield(aw)` protects an awaitable from the caller's cancellation.

[Back to top](#learning-python)

---

# Extras

## Exercises

> Folder: [`src/exercises/`](src/exercises/)

Small programs to practice. They run when `CURRENT_CLASS` doesn't match any
class, and you pick one with `CURRENT_EXERCISE` in [`src/exercises/index.py`](src/exercises/index.py).

| Exercise | What it practices |
| --- | --- |
| [`factorial`](src/exercises/factorial.py) | `while`, `for`, `math.prod`, `functools.reduce`, recursion, `match` |
| [`prime_numbers`](src/exercises/prime_numbers.py) | `any`, `all`, comprehensions, sieve of Eratosthenes (and an odd-only version) |
| [`catch_typed_words`](src/exercises/catch_typed_words.py) | reading input with `input()`, `str.split`, lists |
| [`count_words`](src/exercises/count_words.py) | reading [a file](src/assets/random-text.txt) line by line, `Counter`, `most_common` |
| [`guess_the_number`](src/exercises/guess_the_number.py) | `random.randint`, `int()` with `ValueError`, `while True`, `match` |

The pure logic of the exercises is tested in [`tests/test_exercises.py`](tests/test_exercises.py).

Reading input, the pattern:

```python
typed = input().strip()

try:
    number = int(typed)
except ValueError:
    print("Please, type a valid number.")
```

[Back to top](#learning-python)

## Which one do I use?

A cheat sheet for when I forget everything again 😅

| I need to... | Use |
| --- | --- |
| An ordered collection that grows and changes | `list` |
| A fixed group of values / a dict key made of many values | `tuple` |
| Unique items, fast `in`, set math | `set` (`frozenset` if it must be hashable) |
| Look values up by key | `dict` |
| Count things | `collections.Counter` |
| Group things into lists by key | `collections.defaultdict(list)` |
| A record with behaviour, defaults, validation | `@dataclass` |
| A small immutable record that is also a tuple | `typing.NamedTuple` |
| Type a dict that comes from JSON | `TypedDict` |
| A fixed set of named constants | `Enum` / `StrEnum` / `IntEnum` |
| Share an object | plain assignment (`b = a`) |
| Copy the outer container only | `copy.copy` / `.copy()` / `[:]` |
| Copy everything inside too | `copy.deepcopy` |
| A lazy, possibly infinite sequence | a generator |
| Run code around a block, with guaranteed cleanup | `with` + a context manager |
| Wait on many I/O operations | `asyncio` (or threads) |
| Run CPU-heavy Python in parallel | `ProcessPoolExecutor` |
| Run a few blocking calls concurrently | `ThreadPoolExecutor` |
| Change shared data from many threads | `threading.Lock` (`RLock` if re-entered) |
| Send data from one thread to another | `queue.Queue` |
| Tell threads "go now" | `threading.Event` |
| Make a thread sleep until something is true | `threading.Condition` |
| Let at most N threads in at once | `threading.Semaphore` |
| Make threads wait for each other | `threading.Barrier` |
| The same inside asyncio | `asyncio.Queue` / `Lock` / `Semaphore` / `Event` |
| Stop waiting after a while (asyncio) | `asyncio.timeout` |

### Threads vs processes vs asyncio

| | Threads | Processes | asyncio |
| --- | --- | --- | --- |
| Best for | blocking I/O, simple concurrency | CPU-bound work | many concurrent I/O tasks |
| Parallel Python code | no (GIL), yes on `python3.14t` | yes | no (one thread) |
| Shared memory | yes (needs locks) | no (pickled copies) | yes (single thread) |
| Switches tasks | anywhere (preemptive) | - | only at `await` |

[Back to top](#learning-python)

## How to run

The Python version is pinned in [`mise.toml`](mise.toml) (`python = "3.14"`).
With [mise](https://mise.jdx.dev) you can run `mise install`, but any system
`python3` 3.14 works too.

Pick the lesson by changing `CURRENT_CLASS` in [`src/main.py`](src/main.py):

```python
CURRENT_CLASS: int = 40
```

Then run:

```bash
python3 src/main.py
```

Any number that isn't a class (like `0`) runs the exercise chosen by
`CURRENT_EXERCISE` in [`src/exercises/index.py`](src/exercises/index.py).

Run every lesson and the exercise tests:

```bash
python3 -m unittest discover -s tests
```

[Back to top](#learning-python)
