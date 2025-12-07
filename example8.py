import asyncio


async def my_coroutine_first():
    print("Задача началась")
    await asyncio.sleep(2)


async def main():
    task = asyncio.create_task(my_coroutine_first())
    await task  # Ожидание завершения задачи
    print("Задача завершена")


asyncio.run(main())