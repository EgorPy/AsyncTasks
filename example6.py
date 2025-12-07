import aiofile  # для асинхронного доступа к файлам.


async def read_file_first(file_path):
    async with aiofile.async_open(file_path, 'r') as file:
        text = await file.read()
        print(text)
