import asyncio

import aiofile  # для асинхронного доступа к файлам.


async def read_file_second(file_path):
    async with aiofile.async_open(file_path, 'r') as file:
        async for line in file:
            print(line)


asyncio.run(read_file_second("example.txt"))
