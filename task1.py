import aiofile
import asyncio


async def read_file(file_path):
    async with aiofile.async_open(file_path, 'r') as file:
        text = await file.read()
        return text


async def main():
    text = await read_file("example.txt")
    print(text)


asyncio.run(main())
