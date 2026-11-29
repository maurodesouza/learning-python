"""Class 40: asyncio Synchronization.

asyncio has its own Queue, Lock and Semaphore (NOT thread-safe: they are for
coroutines on one loop), plus timeouts and cancellation.
"""

import asyncio

SENTINEL = None


async def producer(queue: asyncio.Queue, count: int) -> None:
    for n in range(count):
        await queue.put(n)  # waits only if the queue is full


async def consumer(queue: asyncio.Queue, results: list[int]) -> None:
    while (item := await queue.get()) is not SENTINEL:
        results.append(item * 10)
        queue.task_done()
    queue.task_done()


async def main() -> None:
    print("Executing: asyncio.Queue\n")

    queue: asyncio.Queue = asyncio.Queue(maxsize=3)
    results: list[int] = []
    consumers = [asyncio.create_task(consumer(queue, results)) for _ in range(2)]
    await producer(queue, 10)
    for _ in consumers:
        await queue.put(SENTINEL)
    await asyncio.gather(*consumers)
    assert sorted(results) == [n * 10 for n in range(10)]

    print("Executing: asyncio.Lock\n")

    # Coroutines only switch at `await`, so `counter += 1` alone is safe.
    # A lock is needed when the critical section has an await in the middle.
    balance = 0
    lock = asyncio.Lock()

    async def deposit(amount: int) -> None:
        nonlocal balance
        async with lock:
            current = balance
            await asyncio.sleep(0)  # another coroutine could run here...
            balance = current + amount  # ...but none touches balance: we hold the lock

    await asyncio.gather(*(deposit(10) for _ in range(20)))
    assert balance == 200

    print("Executing: asyncio.Semaphore\n")

    limit = asyncio.Semaphore(3)
    active = 0
    peak = 0

    async def limited(n: int) -> int:
        nonlocal active, peak
        async with limit:
            active += 1
            peak = max(peak, active)
            await asyncio.sleep(0.01)
            active -= 1
        return n

    assert await asyncio.gather(*(limited(n) for n in range(10))) == list(range(10))
    assert peak <= 3 and active == 0
    print(f"Peak concurrency: {peak}")

    print("Executing: Timeouts\n")

    # asyncio.timeout (3.11+) cancels the block if it takes too long.
    try:
        async with asyncio.timeout(0.05):
            await asyncio.sleep(1)
        raise AssertionError("unreachable")
    except TimeoutError:  # the built-in TimeoutError
        pass

    async with asyncio.timeout(1):
        await asyncio.sleep(0)  # finished in time: nothing happens

    # wait_for is the function form.
    try:
        await asyncio.wait_for(asyncio.sleep(1), timeout=0.05)
        raise AssertionError("unreachable")
    except TimeoutError:
        pass

    print("Executing: Cancellation\n")

    cleanup: list[str] = []

    async def long_job() -> str:
        try:
            await asyncio.sleep(10)
            return "finished"
        except asyncio.CancelledError:
            cleanup.append("cleaned up")
            raise  # always re-raise: swallowing CancelledError breaks cancellation

    task = asyncio.create_task(long_job())
    await asyncio.sleep(0)  # let it start and reach its await
    requested = task.cancel()  # requests cancellation: CancelledError is raised inside the task
    assert requested
    try:
        await task
        raise AssertionError("unreachable")
    except asyncio.CancelledError:
        pass
    assert task.cancelled()
    assert cleanup == ["cleaned up"]

    # asyncio.shield protects an inner awaitable from an outer timeout.
    inner = asyncio.create_task(asyncio.sleep(0.05, result="shielded"))
    try:
        async with asyncio.timeout(0.01):
            await asyncio.shield(inner)
    except TimeoutError:
        pass
    assert await inner == "shielded"  # it kept running and finished


def run() -> None:
    asyncio.run(main())
