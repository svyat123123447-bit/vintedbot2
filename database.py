import aiosqlite

DB = "bot.db"


async def init_db():

    async with aiosqlite.connect(DB) as db:

        await db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY
        )
        """)

        await db.execute("""
        CREATE TABLE IF NOT EXISTS searches (
            user_id INTEGER,
            url TEXT
        )
        """)

        await db.execute("""
        CREATE TABLE IF NOT EXISTS seen (
            item_id TEXT PRIMARY KEY
        )
        """)

        await db.commit()


async def add_user(user_id):

    async with aiosqlite.connect(DB) as db:

        await db.execute(
            "INSERT OR IGNORE INTO users VALUES (?)",
            (user_id,)
        )

        await db.commit()


async def remove_user(user_id):

    async with aiosqlite.connect(DB) as db:

        await db.execute(
            "DELETE FROM users WHERE user_id=?",
            (user_id,)
        )

        await db.commit()


async def is_allowed(user_id):

    async with aiosqlite.connect(DB) as db:

        cursor = await db.execute(
            "SELECT user_id FROM users WHERE user_id=?",
            (user_id,)
        )

        return await cursor.fetchone()


async def add_search(user_id, url):

    async with aiosqlite.connect(DB) as db:

        await db.execute(
            "INSERT INTO searches VALUES (?, ?)",
            (user_id, url)
        )

        await db.commit()


async def get_searches():

    async with aiosqlite.connect(DB) as db:

        cursor = await db.execute(
            "SELECT user_id, url FROM searches"
        )

        return await cursor.fetchall()


async def is_seen(item_id):

    async with aiosqlite.connect(DB) as db:

        cursor = await db.execute(
            "SELECT item_id FROM seen WHERE item_id=?",
            (item_id,)
        )

        return await cursor.fetchone()


async def save_item(item_id):

    async with aiosqlite.connect(DB) as db:

        await db.execute(
            "INSERT OR IGNORE INTO seen VALUES (?)",
            (item_id,)
        )

        await db.commit()