import asyncio


# Определение корутины для задачи
async def task_coroutine():
    print('Выполнение задачи')
    await asyncio.sleep(1)  # Блокировка на некоторое время
    print('Задача успешно завершилась')


# Главная корутина
async def main():
    print('Запуск главной корутины')
    task = asyncio.create_task(task_coroutine())
    try:
        await asyncio.wait_for(task, timeout=0.5)
    except asyncio.TimeoutError:
        print('Вышло время выполнения задачи')


asyncio.run(main())
