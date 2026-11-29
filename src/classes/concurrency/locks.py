"""Class 34: Locks.

When threads read-modify-write the same data, updates can be lost (a race
condition). A `Lock` (Rust's `Mutex`, but separate from the data) makes the
critical section run one thread at a time.
"""

import threading

THREADS = 4
INCREMENTS = 50_000


class Counter:
    def __init__(self) -> None:
        self.value = 0

    def unsafe_increment(self) -> None:
        # `+=` is NOT atomic: read value, add 1, write back. Another thread
        # can run between the read and the write, and one update is lost.
        self.value += 1


class SafeCounter:
    def __init__(self) -> None:
        self.value = 0
        self._lock = threading.Lock()

    def increment(self) -> None:
        # `with lock:` acquires it and ALWAYS releases it, even on exceptions.
        # Rust releases the MutexGuard at the end of the scope; same idea.
        with self._lock:
            self.value += 1


def hammer(function, times: int) -> None:
    for _ in range(times):
        function()


def run_threads(function) -> None:
    threads = [threading.Thread(target=hammer, args=(function, INCREMENTS)) for _ in range(THREADS)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()


def run() -> None:
    expected = THREADS * INCREMENTS

    print("Executing: Race condition\n")

    counter = Counter()
    run_threads(counter.unsafe_increment)
    # It MAY be less than expected (lost updates) or happen to be correct:
    # it depends on when the interpreter switches threads. That is exactly why
    # races are dangerous: the bug does not show up every time.
    assert counter.value <= expected
    print(f"Without a lock: {counter.value} (expected {expected})")

    print("Executing: Lock\n")

    safe = SafeCounter()
    run_threads(safe.increment)
    assert safe.value == expected  # always correct
    print(f"With a lock: {safe.value}")

    print("Executing: acquire / release by hand\n")

    lock = threading.Lock()
    acquired = lock.acquire()      # blocks until acquired, returns True
    assert acquired
    assert lock.locked()
    acquired_again = lock.acquire(blocking=False)  # already held: a blocking 2nd acquire would deadlock
    assert not acquired_again
    lock.release()
    assert not lock.locked()

    # Same thing, but safe: prefer `with` so you never forget release().
    with lock:
        assert lock.locked()
    assert not lock.locked()

    # lock.release()  # RuntimeError: release unlocked lock
    try:
        lock.release()
        raise AssertionError("unreachable")
    except RuntimeError:
        pass

    print("Executing: RLock (reentrant lock)\n")

    # A Lock held by a thread cannot be acquired again by THE SAME thread.
    # An RLock can: it counts acquisitions and needs the same number of releases.
    # Useful when a locked method calls another locked method.
    class Account:
        def __init__(self) -> None:
            self.balance = 0
            self._lock = threading.RLock()

        def deposit(self, amount: int) -> None:
            with self._lock:
                self.balance += amount

        def deposit_twice(self, amount: int) -> None:
            with self._lock:
                self.deposit(amount)  # acquires the RLock again: fine
                self.deposit(amount)  # with a plain Lock this would deadlock

    account = Account()
    workers = [threading.Thread(target=account.deposit_twice, args=(10,)) for _ in range(5)]
    for t in workers:
        t.start()
    for t in workers:
        t.join()
    assert account.balance == 100

    print("Executing: Lock with timeout\n")

    held = threading.Lock()
    held.acquire()
    got_it: list[bool] = []
    t = threading.Thread(target=lambda: got_it.append(held.acquire(timeout=0.05)))
    t.start()
    t.join()
    assert got_it == [False]  # gave up after the timeout instead of waiting forever
    held.release()
