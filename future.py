import asyncio


async def main(f: asyncio.Future):
    await asyncio.sleep(5)
    f.set_result("I have finished")


loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)

fut = asyncio.Future()
print(fut.done())

loop.create_task(main(fut))
loop.run_until_complete(fut)
print(fut.done())
print(fut.result())
