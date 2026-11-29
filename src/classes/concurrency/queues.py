"""Class 35: Queues.

`queue.Queue` is a thread-safe FIFO: the Python analog of Rust's channels.
Producers `put()`, consumers `get()`, and all the locking is done for you.
"""

import queue
import threading

SENTINEL = None  # a special value that tells consumers "no more work"


def producer(q: queue.Queue, items: range) -> None:
    for item in items:
        q.put(item)


def consumer(q: queue.Queue, results: list[int]) -> None:
    while True:
        item = q.get()  # blocks until an item is available
        if item is SENTINEL:
            q.task_done()
            break
        results.append(item * item)
        q.task_done()  # tells the queue this item was fully processed


def run() -> None:
    print("Executing: Basic FIFO\n")

    q: queue.Queue[str] = queue.Queue()
    q.put("first")
    q.put("second")
    assert q.qsize() == 2
    first, second = q.get(), q.get()
    assert (first, second) == ("first", "second")  # first in, first out
    assert q.empty()

    # q.get()  # would block forever. Use a timeout or get_nowait():
    try:
        q.get_nowait()
        raise AssertionError("unreachable")
    except queue.Empty:
        pass

    print("Executing: One producer, one consumer (like mpsc::channel)\n")

    channel: queue.Queue = queue.Queue()
    received: list[int] = []

    sender = threading.Thread(target=producer, args=(channel, range(5)))
    receiver = threading.Thread(target=consumer, args=(channel, received))
    sender.start()
    receiver.start()
    sender.join()
    channel.put(SENTINEL)  # Rust closes a channel by dropping the sender; we send a sentinel
    receiver.join()

    # One producer + one consumer + FIFO: the order IS preserved here.
    assert received == [0, 1, 4, 9, 16]

    print("Executing: Many producers, many consumers\n")

    work: queue.Queue = queue.Queue()
    results: list[int] = []
    consumers = [threading.Thread(target=consumer, args=(work, results)) for _ in range(3)]
    producers = [
        threading.Thread(target=producer, args=(work, range(start, start + 10)))
        for start in (0, 10, 20)
    ]
    for t in consumers + producers:
        t.start()
    for t in producers:
        t.join()
    for _ in consumers:
        work.put(SENTINEL)  # one sentinel per consumer
    for t in consumers:
        t.join()

    # Who processed what (and in which order) varies; the totals do not.
    assert len(results) == 30
    assert sorted(results) == [n * n for n in range(30)]

    print("Executing: join() and task_done()\n")

    jobs: queue.Queue = queue.Queue()
    done: list[int] = []

    def worker() -> None:
        while True:
            job = jobs.get()
            done.append(job)
            jobs.task_done()

    # Daemon worker: it loops forever, so it must not keep the program alive.
    threading.Thread(target=worker, daemon=True).start()
    for job in range(5):
        jobs.put(job)
    jobs.join()  # blocks until task_done() was called for every put()
    assert sorted(done) == [0, 1, 2, 3, 4]

    print("Executing: Bounded queue (back-pressure)\n")

    bounded: queue.Queue[int] = queue.Queue(maxsize=2)
    bounded.put(1)
    bounded.put(2)
    assert bounded.full()
    try:
        bounded.put(3, timeout=0.01)  # a full queue makes producers wait
        raise AssertionError("unreachable")
    except queue.Full:
        pass

    print("Executing: LifoQueue and PriorityQueue\n")

    stack: queue.LifoQueue[int] = queue.LifoQueue()
    for n in (1, 2, 3):
        stack.put(n)
    assert [stack.get() for _ in range(3)] == [3, 2, 1]  # last in, first out

    priorities: queue.PriorityQueue[tuple[int, str]] = queue.PriorityQueue()
    priorities.put((3, "low"))
    priorities.put((1, "urgent"))
    priorities.put((2, "normal"))
    assert [priorities.get()[1] for _ in range(3)] == ["urgent", "normal", "low"]
    print("Queues done")
