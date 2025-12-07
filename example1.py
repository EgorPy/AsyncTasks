import aiohttp
import asyncio


async def aiohttp_fetch(session, url):
    async with session.get(url) as response:
        return await response.text()


async def main():
    async with aiohttp.ClientSession() as session:
        html = await aiohttp_fetch(session, 'https://miet.ru')
        print(html)


asyncio.run(main())
