import asyncio


async def task1():
    print("Запуск task1")
    await asyncio.sleep(3)
    print("Завершение task1")


async def task2():
    print("Запуск task2")
    await asyncio.sleep(1)
    print("Завершение task2")


async def task3():
    print("Запуск task3")
    await asyncio.sleep(2)
    print("Завершение task3")


async def main():
    await asyncio.gather(task1(), task2(), task3())


asyncio.run(main())
