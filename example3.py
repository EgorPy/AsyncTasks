import asyncio
import aiofile


async def read_file(file_path: str):
    async with aiofile.async_open(file_path, mode='r', encoding='utf-8') as file:
        content = await file.read()
        print(f"Содержимое файла {file_path}:\n{content}")


async def write_file(file_path: str, content: str):
    async with aiofile.async_open(file_path, mode='w', encoding='utf-8') as file:
        await file.write(content)
        print(f"Содержимое записано в файл {file_path}")


async def main():
    file_path = 'example.txt'
    content_to_write = "Пример асинхронной записи в файл."

    # Асинхронная запись в файл
    await write_file(file_path, content_to_write)

    # Асинхронное чтение из файла
    await read_file(file_path)


asyncio.run(main())
