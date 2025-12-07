import asyncio


async def print_hello(name: str):
    await asyncio.sleep(2)
    print(f"Hello, {name}")


async def main():
    names = ["Egor", "Max", "Greg", "Robin"]

    await asyncio.gather(*[print_hello(i) for i in names])


asyncio.run(main())
