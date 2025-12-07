import aiohttp
import asyncio


async def aiohttp_fetch(session, url):
    try:
        async with session.get(url) as response:
            print(url, response.status)
    except (
            aiohttp.client_exceptions.ClientConnectorCertificateError,
            aiohttp.ClientError,
            aiohttp.ClientPayloadError,
            aiohttp.InvalidURL,
            aiohttp.InvalidUrlClientError,
            aiohttp.RedirectClientError,
            aiohttp.NonHttpUrlClientError,
            aiohttp.InvalidUrlRedirectClientError,
            aiohttp.NonHttpUrlRedirectClientError,
            aiohttp.ClientConnectionResetError,
            aiohttp.ClientConnectorDNSError,
            aiohttp.ClientSSLError,
            aiohttp.ClientConnectorSSLError,
            aiohttp.ClientConnectorCertificateError
    ):
        print(f"Не достучались до {url}")


async def main():
    tasks = []
    async with aiohttp.ClientSession() as session:
        for url in urls:
            task = asyncio.create_task(aiohttp_fetch(session, url))
            task.set_name(f"{url}")
            tasks.append(task)

        done, pending = await asyncio.wait(tasks, timeout=2)

    for t in pending:
        print(f"Не достучались до {t.get_name()}")
        t.cancel()


urls = [
    "https://hh.ru",
    "https://youtube.com",
    "https://google.com",
    "https://miet.ru",
    "https://orioks.miet.ru",
    "https://roblox.com",
    "https://tiktok.com",
    "https://instagram.com",
    "https://itch.io",
    "https://chatgpt.com",
]

asyncio.run(main())
