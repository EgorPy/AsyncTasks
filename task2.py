""" Asynchronous database logic """

import aiosqlite
import aiofile
import asyncio
import os


class TransactionConnection:
    def __init__(self, connection: aiosqlite.Connection):
        self._conn = connection

    async def __aenter__(self):
        return self._conn

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            await self._conn.commit()
        else:
            await self._conn.rollback()


class AsyncDatabase:
    def __init__(self, db_path):
        self.db_path = db_path
        self.connection = None
        self._raw_connection = None

    async def connect(self):
        self._raw_connection = await aiosqlite.connect(self.db_path)
        self.connection = TransactionConnection(self._raw_connection)

    async def close(self):
        await self._raw_connection.close()

    async def create_table_users(self):
        async with self.connection:
            await self._raw_connection.execute(
                "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)"
            )

    async def add_user(self, name: str):
        async with self.connection:
            await self._raw_connection.execute(
                "INSERT INTO users (name) VALUES (?)", (name,)
            )

    async def get_users(self):
        cursor = await self._raw_connection.execute("SELECT * FROM users")
        return await cursor.fetchall()


async def write_file(file_path: str, content: str):
    async with aiofile.async_open(file_path, mode='w', encoding='utf-8') as file:
        await file.write(content)
        print(f"Содержимое записано в файл {file_path}")


async def compute_data():
    await asyncio.sleep(2)
    p = "Hello"
    os.makedirs(p, exist_ok=True)
    await write_file(f"{p}/world!", "Some content")


async def main():
    # await compute_data()

    await db.connect()

    # await db.add_user("Egor")
    await db.create_table_users()
    users = await db.get_users()
    print(users)

    await db.close()


db = AsyncDatabase("database.db")

asyncio.run(main())
