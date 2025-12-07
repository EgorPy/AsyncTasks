import asyncio


async def async_generator():
    for i in range(5):
        await asyncio.sleep(1)  # Имитация асинхронной задержки
        yield i
        print(f"Отправлено {i}")


async def main():
    async for number in async_generator():
        print(f"Получено {number}")


asyncio.run(main())
