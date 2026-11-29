"""Class 27: yield from.

`yield from <iterable>` delegates to another iterable or generator: every item
it produces is yielded by the outer generator. It's the glue for pipelines.
"""

import io
from collections.abc import Generator, Iterable, Iterator


def chain_manual(*iterables: Iterable[int]) -> Iterator[int]:
    for iterable in iterables:
        for item in iterable:
            yield item


def chain_delegating(*iterables: Iterable[int]) -> Iterator[int]:
    for iterable in iterables:
        # Same as the inner for loop above.
        yield from iterable


def flatten(nested: list) -> Iterator:
    # Recursion with yield from: each sub-list is flattened by another
    # generator and its items pass straight through.
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


def sub_task(name: str) -> Generator[str, None, int]:
    yield f"{name}: step 1"
    yield f"{name}: step 2"
    return len(name)


def main_task() -> Generator[str, None, list[int]]:
    # yield from also *returns* the sub-generator's return value.
    first = yield from sub_task("alpha")
    second = yield from sub_task("be")
    return [first, second]


def echo() -> Generator[str, str, None]:
    received = yield "ready"
    while True:
        received = yield f"echo: {received}"


def delegator() -> Generator[str, str, None]:
    # send() values pass through yield from to the inner generator.
    yield from echo()


# Pipeline stages: each one takes an iterator and returns another.

def read_lines(text: str) -> Iterator[str]:
    # io.StringIO iterates line by line lazily (splitlines() would build a full list).
    yield from io.StringIO(text)


def strip(lines: Iterable[str]) -> Iterator[str]:
    for line in lines:
        yield line.strip()


def skip_comments(lines: Iterable[str]) -> Iterator[str]:
    for line in lines:
        if line and not line.startswith("#"):
            yield line


def parse(lines: Iterable[str]) -> Iterator[tuple[str, int]]:
    for line in lines:
        name, value = line.split("=")
        yield name.strip(), int(value)


def run() -> None:
    # Delegation

    print("Executing: Delegation\n")

    assert list(chain_manual([1, 2], (3,), range(4, 6))) == [1, 2, 3, 4, 5]
    assert list(chain_delegating([1, 2], (3,), range(4, 6))) == [1, 2, 3, 4, 5]

    # Works with any iterable, strings included.
    def letters() -> Iterator[str]:
        yield from "abc"

    assert list(letters()) == ["a", "b", "c"]

    # Recursive delegation

    print("Executing: Recursive delegation\n")

    assert list(flatten([1, [2, [3, [4]], 5], [], 6])) == [1, 2, 3, 4, 5, 6]

    # Return values

    print("Executing: Return values\n")

    generator = main_task()

    steps = []
    try:
        while True:
            steps.append(next(generator))
    except StopIteration as stop:
        result = stop.value

    assert steps == ["alpha: step 1", "alpha: step 2", "be: step 1", "be: step 2"]
    assert result == [5, 2]

    # send passes through

    print("Executing: send passes through\n")

    channel = delegator()
    assert next(channel) == "ready"
    assert channel.send("hi") == "echo: hi"
    assert channel.send("there") == "echo: there"

    # Generator pipelines

    print("Executing: Generator pipelines\n")

    config = """
        # database settings
        port = 5432
        timeout = 30

        # retries
        retries = 3
    """

    # Each stage pulls one item at a time from the previous one: the whole
    # text is never copied into intermediate lists.
    pipeline = parse(skip_comments(strip(read_lines(config))))

    assert dict(pipeline) == {"port": 5432, "timeout": 30, "retries": 3}

    # Laziness in a pipeline: nothing runs until the end is consumed.
    seen: list[int] = []

    def numbers() -> Iterator[int]:
        for n in range(1, 100):
            seen.append(n)
            yield n

    evens = (n for n in numbers() if n % 2 == 0)
    squares = (n * n for n in evens)

    assert seen == []

    assert next(squares) == 4  # needed 1 and 2 only
    assert seen == [1, 2]

    assert next(squares) == 16
    assert seen == [1, 2, 3, 4]
