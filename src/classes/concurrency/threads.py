"""Class 33: Threads.

`threading.Thread` runs a function concurrently with the rest of the program.
In the default CPython build the GIL lets only one thread run Python code at a
time, so threads help with waiting (I/O), not with pure computation.
"""

import sys
import threading
import time


def count_up_to(limit: int, results: list[int]) -> None:
    total = 0
    for number in range(limit):
        total += number
    results.append(total)  # in CPython a single list.append is thread-safe (an implementation detail, not a language guarantee)


def fake_io(seconds: float) -> None:
    time.sleep(seconds)  # sleeping (like waiting for a socket) releases the GIL


def run() -> None:
    print("Executing: Creating and joining threads\n")

    results: list[int] = []

    # target = the function, args = its positional arguments (a tuple!)
    thread = threading.Thread(target=count_up_to, args=(1_000, results), name="worker-1")
    assert not thread.is_alive()  # created, but not started yet

    thread.start()  # starts running concurrently
    thread.join()   # waits until it finishes (like `handle.join()` in Rust)

    assert not thread.is_alive()
    assert results == [sum(range(1_000))]
    assert thread.name == "worker-1"

    # thread.start()  # RuntimeError: threads can only be started once

    print("Executing: Many threads\n")

    results.clear()
    threads = [threading.Thread(target=count_up_to, args=(n, results)) for n in (10, 20, 30)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    # The ORDER of results depends on scheduling, so compare sorted values only.
    assert sorted(results) == sorted([sum(range(10)), sum(range(20)), sum(range(30))])
    assert threading.current_thread() is threading.main_thread()

    print("Executing: Subclassing Thread\n")

    class Greeter(threading.Thread):
        def __init__(self, who: str) -> None:
            super().__init__()
            self.who = who
            self.message = ""

        def run(self) -> None:  # run() is what start() calls in the new thread
            self.message = f"hello {self.who}"

    greeter = Greeter("thread")
    greeter.start()
    greeter.join()
    assert greeter.message == "hello thread"  # threads share memory with the main thread

    print("Executing: Daemon threads\n")

    # A daemon thread does not keep the program alive: when only daemon threads
    # remain, the interpreter exits and kills them (no cleanup!).
    # Non-daemon threads (the default) are joined automatically at exit.
    daemon = threading.Thread(target=fake_io, args=(0.05,), daemon=True)
    assert daemon.daemon
    daemon.start()
    daemon.join()  # we join anyway so the lesson stays deterministic

    print("Executing: The GIL (I/O-bound vs CPU-bound)\n")

    # I/O-bound: 5 threads sleeping 0.2s take ~0.2s total, not 1s,
    # because a waiting thread releases the GIL.
    start = time.perf_counter()
    sleepers = [threading.Thread(target=fake_io, args=(0.2,)) for _ in range(5)]
    for t in sleepers:
        t.start()
    for t in sleepers:
        t.join()
    io_elapsed = time.perf_counter() - start
    print(f"5 x sleep(0.2) with threads: {io_elapsed:.2f}s")

    # CPU-bound: with the GIL, 4 threads computing take about as long as
    # doing the same work sequentially (timings are printed, never asserted).
    work = 200_000
    start = time.perf_counter()
    for _ in range(4):
        count_up_to(work, [])
    sequential = time.perf_counter() - start

    start = time.perf_counter()
    cpu_threads = [threading.Thread(target=count_up_to, args=(work, [])) for _ in range(4)]
    for t in cpu_threads:
        t.start()
    for t in cpu_threads:
        t.join()
    threaded = time.perf_counter() - start
    print(f"CPU work sequential: {sequential:.3f}s | threaded: {threaded:.3f}s")

    # Python 3.13+ has an optional free-threaded build (`python3.14t`) with
    # no GIL, where CPU-bound threads really run in parallel.
    # sys._is_gil_enabled() exists since 3.13; guard it for older versions.
    is_gil_enabled = getattr(sys, "_is_gil_enabled", lambda: True)
    gil = is_gil_enabled()
    assert isinstance(gil, bool)
    print(f"GIL enabled in this interpreter: {gil}")
