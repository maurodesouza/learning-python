"""Class 39: asyncio Basics.

`async def` defines a coroutine; `await` pauses it until something is ready,
letting the event loop run other coroutines in the meantime. One thread,
cooperative multitasking: ideal for lots of concurrent I/O.
"""

import asyncio
import time


async def fetch(name: str, delay: float) -> str:
    await asyncio.sleep(delay)  # yields control to the loop while waiting
    return f"{name} done"


async def fail_after(delay: float) -> None:
    await asyncio.sleep(delay)
    raise ValueError("task failed")


async def main() -> None:
    print("Executing: Coroutines\n")

    # Calling an async function does NOT run it: it returns a coroutine object.
    coroutine = fetch("a", 0)
    assert asyncio.iscoroutine(coroutine)
    result = await coroutine  # await runs it and gives the result
    assert result == "a done"

    print("Executing: Awaiting in sequence\n")

    start = time.perf_counter()
    first = await fetch("first", 0.1)
    second = await fetch("second", 0.1)  # starts only after `first` finished
    sequential = time.perf_counter() - start
    assert (first, second) == ("first done", "second done")
    print(f"Sequential: {sequential:.2f}s")

    print("Executing: Tasks run concurrently\n")

    # create_task schedules the coroutine on the loop right away.
    start = time.perf_counter()
    task_a = asyncio.create_task(fetch("a", 0.1))
    task_b = asyncio.create_task(fetch("b", 0.1))
    assert isinstance(task_a, asyncio.Task)
    results = (await task_a, await task_b)
    concurrent = time.perf_counter() - start
    assert results == ("a done", "b done")
    print(f"Two tasks: {concurrent:.2f}s (both waited at the same time)")

    print("Executing: gather\n")

    # gather runs awaitables concurrently and returns results IN ARGUMENT ORDER.
    results = await asyncio.gather(fetch("slow", 0.1), fetch("fast", 0.01))
    assert results == ["slow done", "fast done"]

    # return_exceptions=True puts exceptions in the list instead of raising.
    results = await asyncio.gather(fetch("ok", 0), fail_after(0), return_exceptions=True)
    assert results[0] == "ok done"
    assert isinstance(results[1], ValueError)

    print("Executing: TaskGroup\n")

    # TaskGroup (3.11+) is the structured way: leaving the `async with`
    # waits for every task, and if one fails the others are cancelled.
    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(fetch(f"job{n}", 0.01 * n)) for n in range(3)]
    assert [task.result() for task in tasks] == ["job0 done", "job1 done", "job2 done"]

    # Failures come out as an ExceptionGroup, handled with except*.
    caught: list[str] = []
    try:
        async with asyncio.TaskGroup() as group:
            slow = group.create_task(fetch("slow", 1))
            group.create_task(fail_after(0.01))
    except* ValueError as group_error:
        caught = [str(error) for error in group_error.exceptions]
    assert caught == ["task failed"]
    assert slow.cancelled()  # the sibling was cancelled, we did not wait 1s

    print("Executing: Blocking code inside async\n")

    # time.sleep() would freeze the whole loop (no other task runs).
    # Run blocking functions in a thread with asyncio.to_thread.
    value = await asyncio.to_thread(sum, range(10))
    assert value == 45


def run() -> None:
    # asyncio.run creates the event loop, runs the coroutine and closes the loop.
    # It is the single entry point from normal (sync) code into async code.
    asyncio.run(main())
