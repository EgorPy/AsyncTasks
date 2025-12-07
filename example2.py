import asyncio
import httpx


async def httpx_fetch(url: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.text


async def main():
    urls = ['https://miet.ru', 'https://orioks.miet.ru']
    tasks = [httpx_fetch(url) for url in urls]
    results = await asyncio.gather(*tasks)
    for result in results:
        print(result)


asyncio.run(main())
