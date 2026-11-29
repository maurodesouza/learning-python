"""Class 3: Scalar Types.

Python's simple types: `int`, `float`, `complex`, `bool` and `None`. There is
no `i32`/`u8` zoo like in Rust: one `int` with arbitrary precision.
"""

import math
import sys
from decimal import Decimal
from fractions import Fraction


def run() -> None:
    print("Executing: int\n")

    # Integers never overflow: they grow as needed.
    big = 2**100
    assert big == 1267650600228229401496703205376
    assert isinstance(big, int)

    # Literals: underscores for readability, other bases.
    assert 1_000_000 == 1000000
    assert 0b1010 == 10
    assert 0o17 == 15
    assert 0xFF == 255

    # `/` is always true division (float), `//` floors, `%` is the remainder.
    assert 7 / 2 == 3.5
    assert 7 // 2 == 3
    assert -7 // 2 == -4  # floors towards minus infinity, not towards zero
    assert 7 % 3 == 1
    assert divmod(7, 3) == (2, 1)
    assert 2**10 == 1024

    print("Executing: float\n")

    # Floats are IEEE 754 doubles (like Rust's f64).
    assert 0.1 + 0.2 != 0.3  # classic binary rounding error
    assert math.isclose(0.1 + 0.2, 0.3)  # compare floats with a tolerance
    assert sys.float_info.max > 1e308

    assert math.isinf(float("inf"))
    assert math.isnan(float("nan"))
    assert float("nan") != float("nan")  # NaN is not equal to anything, even itself

    # round() uses banker's rounding (half to even).
    assert round(2.5) == 2
    assert round(3.5) == 4
    assert round(3.14159, 2) == 3.14

    # Exact alternatives from the standard library.
    assert Decimal("0.1") + Decimal("0.2") == Decimal("0.3")
    assert Fraction(1, 3) + Fraction(1, 6) == Fraction(1, 2)

    print("Executing: complex\n")

    z = 3 + 4j
    assert z.real == 3.0
    assert z.imag == 4.0
    assert abs(z) == 5.0
    assert z * 1j == -4 + 3j

    print("Executing: bool\n")

    # `bool` is a subclass of `int`: True == 1, False == 0.
    assert issubclass(bool, int)
    assert True + True == 2
    assert sum([True, False, True]) == 2  # handy to count matches

    # Truthiness: empty/zero values are falsy, everything else is truthy.
    assert not 0 and not 0.0 and not "" and not [] and not {} and not None
    assert 1 and "a" and [0] and {"k": 1}

    # `and` / `or` return one of the operands, not necessarily a bool.
    assert ("" or "default") == "default"
    assert (0 and 10) == 0

    print("Executing: None\n")

    # `None` is the single "no value" object (like Rust's `None`/unit, but untyped).
    result = print("functions without return give None")
    assert result is None  # compare with `is`, there is only one None

    print("Executing: Conversions\n")

    assert int("42") == 42
    assert int("ff", 16) == 255
    assert int(3.99) == 3  # truncates towards zero
    assert float("1.5") == 1.5
    assert str(10) == "10"
    assert bool("False") is True  # non-empty string!
    assert int(True) == 1

    try:
        int("4.2")
    except ValueError:
        invalid = True
    else:
        invalid = False

    assert invalid

    # Mixed arithmetic widens: int -> float -> complex.
    assert type(1 + 1.0) is float
    assert type(1 + 1j) is complex
