"""Class 4: Strings.

`str` is an immutable sequence of Unicode code points. `bytes` is an immutable
sequence of raw bytes. You move between them with `encode` / `decode`.
"""


def run() -> None:
    print("Executing: Creating strings\n")

    single = 'hello'
    double = "hello"
    assert single == double

    multi_line = """line 1
line 2"""
    assert multi_line.count("\n") == 1

    raw = r"C:\new\folder"  # raw string: backslashes are not escapes
    assert len(raw) == 13

    # Adjacent literals are joined at compile time.
    joined = "learning" "-" "python"
    assert joined == "learning-python"

    print("Executing: Immutability\n")

    text = "python"
    # text[0] = "P"  # TypeError: 'str' object does not support item assignment
    upper = text.upper()  # methods always return NEW strings
    assert text == "python"
    assert upper == "PYTHON"

    print("Executing: Indexing and slicing\n")

    word = "learning"
    assert word[0] == "l"
    assert word[-1] == "g"  # negative indexes count from the end
    assert word[0:5] == "learn"  # start included, end excluded
    assert word[:5] == "learn"
    assert word[5:] == "ing"
    assert word[::2] == "lann"  # step
    assert word[::-1] == "gninrael"  # reversed copy
    assert word[100:] == ""  # slices never raise IndexError

    try:
        word[100]
    except IndexError:
        out_of_range = True
    else:
        out_of_range = False

    assert out_of_range

    print("Executing: f-strings\n")

    name, version = "Python", 3.14
    assert f"{name} {version}" == "Python 3.14"
    assert f"{name!r}" == "'Python'"  # !r uses repr()
    assert f"{3.14159:.2f}" == "3.14"  # format spec after the colon
    assert f"{42:05d}" == "00042"
    assert f"{1234567:,}" == "1,234,567"
    assert f"{'left':<6}|" == "left  |"
    assert f"{'right':>6}|" == " right|"
    assert f"{2 + 3 = }" == "2 + 3 = 5"  # self-documenting expression (debugging)

    print("Executing: Common methods\n")

    assert "  spaced  ".strip() == "spaced"
    assert "a,b,c".split(",") == ["a", "b", "c"]
    assert "one two  three".split() == ["one", "two", "three"]  # any whitespace
    assert "-".join(["a", "b", "c"]) == "a-b-c"
    assert "hello world".replace("world", "there") == "hello there"
    assert "hello".startswith("he") and "hello".endswith("lo")
    assert "hello".find("l") == 2
    assert "hello".find("z") == -1  # `.index` would raise ValueError instead
    assert "Hello World".title() == "Hello World"
    assert "hello".capitalize() == "Hello"
    assert "abc123".isalnum() and "123".isdigit() and "abc".isalpha()
    assert "ell" in "hello"  # substring test
    assert "ha" * 3 == "hahaha"
    assert "v1.2.3".removeprefix("v") == "1.2.3"

    print("Executing: Unicode, bytes and encodings\n")

    # len() counts code points, not bytes.
    accented = "ação"
    assert len(accented) == 4

    encoded = accented.encode("utf-8")
    assert isinstance(encoded, bytes)
    assert len(encoded) == 6  # "ç" and "ã" take two bytes each in UTF-8
    assert encoded.decode("utf-8") == accented

    assert ord("A") == 65 and chr(65) == "A"

    raw_bytes = b"hello"
    assert raw_bytes[0] == 104  # indexing bytes gives an int
    # "hello" + b"hello"  # TypeError: can only concatenate str (not "bytes") to str
    assert raw_bytes.decode() == "hello"

    # bytearray is the mutable version of bytes.
    buffer = bytearray(b"hello")
    buffer[0] = ord("H")
    assert buffer == b"Hello"
