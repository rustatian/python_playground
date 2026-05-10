import asyncio


async def f() -> int:
    try:
        while True: await asyncio.sleep(0)
    except asyncio.CancelledError:
        print("Cancelled")
        while True: await asyncio.sleep(0)
    else:
        return 111


coro = f()
coro.send(None)
coro.throw(asyncio.CancelledError)


async def f2() -> int:
    await asyncio.sleep(2)
    return 111


loop = asyncio.get_event_loop()
coro2 = f2()
loop.run_until_complete(coro2)

asyncio.get_running_loop()
