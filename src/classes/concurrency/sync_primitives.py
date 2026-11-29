"""Class 36: Synchronization Primitives.

Besides locks, `threading` has tools to coordinate WHEN threads run:
`Event` (a flag), `Condition` (Rust's Condvar), `Semaphore` (N at a time)
and `Barrier` (wait for everybody).
"""

import threading
import time


def run() -> None:
    print("Executing: Event\n")

    # An Event is a boolean flag threads can wait on.
    ready = threading.Event()
    seen: list[str] = []

    def waiter() -> None:
        ready.wait()  # sleeps until someone calls set()
        seen.append("go")

    threads = [threading.Thread(target=waiter) for _ in range(3)]
    for t in threads:
        t.start()
    assert not ready.is_set()
    ready.set()  # wakes up ALL waiters
    for t in threads:
        t.join()
    assert seen == ["go", "go", "go"]

    ready.clear()
    assert ready.wait(timeout=0.01) is False  # returns False on timeout

    print("Executing: Condition (like Rust's Condvar)\n")

    # A Condition = a lock + a way to sleep until notified.
    # Always wait inside a loop / with wait_for: wakeups can be spurious.
    condition = threading.Condition()
    items: list[int] = []
    consumed: list[int] = []

    def consumer() -> None:
        with condition:
            condition.wait_for(lambda: len(items) >= 3)  # releases the lock while waiting
            consumed.extend(items)

    def producer() -> None:
        for n in range(3):
            with condition:
                items.append(n)
                condition.notify_all()  # waiters re-check their predicate

    c = threading.Thread(target=consumer)
    p = threading.Thread(target=producer)
    c.start()
    p.start()
    p.join()
    c.join()
    assert consumed == [0, 1, 2]

    print("Executing: Semaphore\n")

    # A Semaphore allows at most N threads in a section (e.g. N connections).
    limit = threading.Semaphore(2)
    state_lock = threading.Lock()
    inside = 0
    max_inside = 0

    def limited_work() -> None:
        nonlocal inside, max_inside
        with limit:
            with state_lock:
                inside += 1
                max_inside = max(max_inside, inside)
            time.sleep(0.02)
            with state_lock:
                inside -= 1

    workers = [threading.Thread(target=limited_work) for _ in range(6)]
    for t in workers:
        t.start()
    for t in workers:
        t.join()
    assert 1 <= max_inside <= 2  # never more than 2 at once
    assert inside == 0
    print(f"Max threads inside the semaphore: {max_inside}")

    # BoundedSemaphore raises if released more times than acquired (catches bugs).
    bounded = threading.BoundedSemaphore(1)
    try:
        bounded.release()
        raise AssertionError("unreachable")
    except ValueError:
        pass

    print("Executing: Barrier\n")

    # Every thread waits at the barrier until all N arrive, then all continue.
    parties = 3
    barrier = threading.Barrier(parties)
    phase_one: list[int] = []
    snapshot_after_barrier: list[int] = []
    lock = threading.Lock()

    def staged(index: int) -> None:
        with lock:
            phase_one.append(index)
        barrier.wait()
        # Here every thread already finished phase one.
        with lock:
            snapshot_after_barrier.append(len(phase_one))

    threads = [threading.Thread(target=staged, args=(i,)) for i in range(parties)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert sorted(phase_one) == [0, 1, 2]
    assert snapshot_after_barrier == [parties] * parties  # nobody passed early
