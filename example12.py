import asyncio


async def task_coroutine_third(task_number: int, seconds: int):
    print(f'Выполнение задачи №{task_number}')
    await asyncio.sleep(seconds)  # Блокировка на некоторое время
    print(f'Задача №{task_number} успешно завершилась')

    return f"RESULT_VALUE_{task_number}"


async def main():
    tasks = []
    for i in range(1, 6):
        task = asyncio.create_task(task_coroutine_third(i, i))
        task.set_name(f'Task №{i}')  # Устанавливаем имя для задачи
        tasks.append(task)

    done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)

    for task in done:
        print(f"{task.get_name()}: {task.result()}")

    for task in pending:
        print(f"{task.get_name()} - не успела завершиться")


asyncio.run(main())
