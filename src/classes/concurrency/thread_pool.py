"""Class 37: Thread Pool.

Creating a thread per task is wasteful. `ThreadPoolExecutor` keeps a few
worker threads and hands you `Future`s: objects that will hold the result.
"""

import threading
import time
from concurrent.futures import Future, ThreadPoolExecutor, as_completed, wait


def download(url: str) -> str:
    time.sleep(0.05)  # pretend to wait for the network
    return f"<html of {url}>"


def fail(message: str) -> None:
    raise ValueError(message)


def run() -> None:
    urls = [f"https://site{n}.com" for n in range(6)]

    print("Executing: map\n")

    # `with` shuts the pool down at the end (waits for running tasks).
    with ThreadPoolExecutor(max_workers=3) as pool:
        start = time.perf_counter()
        pages = list(pool.map(download, urls))
        elapsed = time.perf_counter() - start

    # map returns results IN INPUT ORDER, whatever order they finished in.
    assert pages == [f"<html of {url}>" for url in urls]
    print(f"6 downloads with 3 workers: {elapsed:.2f}s (sequential would be ~0.30s)")

    print("Executing: submit and Future\n")

    with ThreadPoolExecutor(max_workers=2) as pool:
        future: Future[str] = pool.submit(download, "https://python.org")
        assert isinstance(future, Future)
        result = future.result()  # blocks until done (like JoinHandle::join)
        assert future.done()
    assert result == "<html of https://python.org>"

    print("Executing: as_completed\n")

    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(download, url): url for url in urls}
        finished: dict[str, str] = {}
        # Yields each future as soon as it finishes (order not guaranteed).
        for future in as_completed(futures):
            finished[futures[future]] = future.result()
    assert set(finished) == set(urls)

    print("Executing: Exceptions in futures\n")

    with ThreadPoolExecutor(max_workers=1) as pool:
        bad = pool.submit(fail, "boom")
        # The exception is stored in the future and re-raised by result().
        try:
            bad.result()
            raise AssertionError("unreachable")
        except ValueError as error:
            assert str(error) == "boom"
        assert isinstance(bad.exception(), ValueError)

    print("Executing: wait and callbacks\n")

    collected: list[str] = []
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(download, url) for url in urls[:3]]
        for future in futures:
            # Runs when the future finishes (in the worker thread),
            # or immediately in the calling thread if it already finished.
            future.add_done_callback(lambda f: collected.append(f.result()))
        done, not_done = wait(futures)  # wait for all (or FIRST_COMPLETED...)
    assert len(done) == 3 and not not_done
    assert sorted(collected) == sorted(f"<html of {url}>" for url in urls[:3])

    print("Executing: Cancelling pending work\n")

    with ThreadPoolExecutor(max_workers=1) as pool:
        # The only worker is kept busy until `gate` is set, so `queued` cannot start.
        gate = threading.Event()
        running = pool.submit(gate.wait)
        queued = pool.submit(download, "never")
        # Only futures that have not started yet can be cancelled.
        cancelled = queued.cancel()
        assert cancelled
        assert queued.cancelled()
        gate.set()
    assert running.done() and not running.cancelled()
