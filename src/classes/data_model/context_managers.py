"""Class 32: Context Managers.

`with` guarantees setup and cleanup around a block, even when the block
raises. It is Python's take on Rust's `Drop` / RAII, but explicit and scoped.
"""

from contextlib import ExitStack, contextmanager, suppress


class Resource:
    """A context manager class: __enter__ and __exit__."""

    def __init__(self, name: str, log: list[str]) -> None:
        self.name = name
        self.log = log

    def __enter__(self) -> "Resource":
        self.log.append(f"open {self.name}")
        return self  # this is what `as` receives

    # Receives the exception (or three Nones). Returning True swallows it.
    def __exit__(self, exc_type, exc, traceback) -> bool:
        self.log.append(f"close {self.name}")
        return False  # do not swallow: let the exception propagate


class IgnoreKeyError:
    def __enter__(self) -> None:
        return None

    def __exit__(self, exc_type, exc, traceback) -> bool:
        return exc_type is not None and issubclass(exc_type, KeyError)


# The same thing, written as a generator: code before `yield` is __enter__,
# code after it is __exit__. try/finally makes the cleanup always run.
@contextmanager
def tag(name: str, output: list[str]):
    output.append(f"<{name}>")
    try:
        yield name
    finally:
        output.append(f"</{name}>")


def run() -> None:
    print("Executing: with and __enter__ / __exit__\n")

    log: list[str] = []
    with Resource("db", log) as resource:
        assert resource.name == "db"
        log.append("use db")
    assert log == ["open db", "use db", "close db"]

    # The cleanup runs even when the block fails.
    log.clear()
    try:
        with Resource("file", log):
            raise RuntimeError("boom")
    except RuntimeError:
        pass
    assert log == ["open file", "close file"]

    # Files are context managers: closed at the end of the block.
    with open(__file__) as source:
        first_line = source.readline()
    assert first_line.startswith('"""Class 32')
    assert source.closed

    print("Executing: Swallowing exceptions in __exit__\n")

    data: dict[str, int] = {}
    with IgnoreKeyError():
        data["missing"]  # KeyError, swallowed because __exit__ returned True
    reached = True
    assert reached

    print("Executing: contextlib.contextmanager\n")

    html: list[str] = []
    with tag("div", html):
        with tag("p", html) as name:
            html.append(f"inside {name}")
    assert html == ["<div>", "<p>", "inside p", "</p>", "</div>"]

    html.clear()
    with suppress(ValueError):
        with tag("span", html):
            raise ValueError("bad")
    assert html == ["<span>", "</span>"]  # finally closed the tag anyway

    print("Executing: contextlib.suppress\n")

    # A shortcut for try/except: pass.
    numbers = [1, 2, 3]
    with suppress(ValueError):
        numbers.remove(99)  # ValueError: not in list, ignored
    assert numbers == [1, 2, 3]

    print("Executing: ExitStack\n")

    # When the number of context managers is only known at runtime.
    log.clear()
    names = ["a", "b", "c"]
    with ExitStack() as stack:
        opened = [stack.enter_context(Resource(n, log)) for n in names]
        assert len(opened) == 3
        stack.callback(log.append, "callback")  # any function can be a cleanup
    # Cleanups run in REVERSE order (last in, first out), like nested `with`s.
    assert log == ["open a", "open b", "open c", "callback", "close c", "close b", "close a"]

    # Several managers in one `with` (parentheses allowed since 3.10).
    log.clear()
    with (
        Resource("x", log),
        Resource("y", log),
    ):
        pass
    assert log == ["open x", "open y", "close y", "close x"]
    print(log)
