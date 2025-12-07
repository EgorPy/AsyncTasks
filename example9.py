import asyncio


async def my_coroutine_second():
    print("Задача началась")
    await asyncio.sleep(2)


async def main():
    task = asyncio.create_task(my_coroutine_second())
    task.cancel()  # Отменяем задачу

    try:
        await task
    except asyncio.CancelledError:
        print("Задача была отменена")


asyncio.run(main())
