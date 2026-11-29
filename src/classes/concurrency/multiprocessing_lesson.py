"""Class 38: Multiprocessing.

Each process has its own interpreter and its own GIL, so processes run
CPU-bound Python code truly in parallel. The price: no shared memory, and
every argument and result is pickled and copied between processes.

(The file is named `multiprocessing_lesson.py` so it does not shadow the
standard `multiprocessing` module.)
"""

import multiprocessing
import os
from concurrent.futures import ProcessPoolExecutor

# Worker functions MUST live at module level: child processes receive them
# by pickling their NAME ("module.function") and importing the module again.
# Lambdas and functions defined inside run() cannot be pickled.


def sum_of_squares(limit: int) -> int:
    return sum(n * n for n in range(limit))


def worker_pid(_: int) -> int:
    return os.getpid()


def append_and_return(items: list[int]) -> list[int]:
    items.append(99)  # changes the CHILD's copy only
    return items


def run() -> None:
    print("Executing: The __main__ guard\n")

    # With the "spawn" and "forkserver" start methods (forkserver is the
    # default on Linux since 3.14, spawn on macOS/Windows), each child
    # process IMPORTS the main module again. Code at the top level of the
    # script would run again in every child, so the entry point must be inside
    #
    #     if __name__ == "__main__":
    #         main()
    #
    # as src/main.py does. Without it, the children would start pools of
    # their own, again and again (or fail with a RuntimeError).
    method = multiprocessing.get_start_method()
    assert method in ("fork", "forkserver", "spawn")
    print(f"Start method: {method}")

    print("Executing: ProcessPoolExecutor\n")

    limits = [20_000, 30_000, 40_000, 50_000]

    # Same API as ThreadPoolExecutor: only the executor class changes.
    with ProcessPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(sum_of_squares, limits))
        pids = set(pool.map(worker_pid, range(4)))

    assert results == [sum_of_squares(limit) for limit in limits]  # same answers, input order
    assert os.getpid() not in pids  # the work ran in OTHER processes
    assert 1 <= len(pids) <= 2      # at most max_workers processes
    print(f"Results: {results}")

    print("Executing: No shared memory\n")

    data = [1, 2, 3]
    with ProcessPoolExecutor(max_workers=1) as pool:
        from_child = pool.submit(append_and_return, data).result()

    # The child got a pickled COPY: our list is untouched.
    assert from_child == [1, 2, 3, 99]
    assert data == [1, 2, 3]

    print("Executing: What cannot be sent\n")

    with ProcessPoolExecutor(max_workers=1) as pool:
        try:
            pool.submit(lambda n: n * 2, 21).result()  # lambdas cannot be pickled
            raise AssertionError("unreachable")
        except Exception as error:  # PicklingError (its exact type varies)
            print(f"Lambda rejected: {type(error).__name__}")

    print("Executing: Threads or processes?\n")

    # - I/O-bound (network, disk, sleep): threads or asyncio, cheap and simple.
    # - CPU-bound pure Python: processes (or the free-threaded build).
    # - Starting a process costs milliseconds, so give each one real work.
    assert os.cpu_count() is None or os.cpu_count() >= 1  # type: ignore[operator]
