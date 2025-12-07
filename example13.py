import asyncio


async def bad_function_second():
    await asyncio.sleep(1)
    raise ValueError("Текст ошибки")


async def main():
    task = asyncio.create_task(bad_function_second())
    await asyncio.sleep(2)  # Даем задаче время выполниться

    if task.done() and task.exception():
        try:
            task.result()  # Это вызовет повторную генерацию исключения
        except ValueError as e:
            print(f"Описание ошибки: {e}")


asyncio.run(main())
