import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

from apscheduler.schedulers.asyncio import AsyncIOScheduler

from database import *
from vinted import get_items
from config import *

bot = Bot(BOT_TOKEN)

dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):

    await message.answer(
        "🔥 VINTED BOT WORKING\n\n"
        "Скинь URL пошуку."
    )


@dp.message()
async def add_search_handler(message: Message):

    url = message.text

    if "vinted" not in url:
        return

    await add_search(
        message.from_user.id,
        url
    )

    await message.answer(
        "✅ Пошук додано"
    )


async def process_item(user_id, item):

    item_id = str(item["id"])

    if await is_seen(item_id):
        return

    await save_item(item_id)

    text = f"""
🔥 НОВА РІЧ

🧥 {item['title']}

🔗 {item['url']}
"""

    try:

        await bot.send_message(
            chat_id=user_id,
            text=text
        )

    except Exception as e:

        print("SEND ERROR:", e)


async def check_items():

    print("🔍 CHECKING...")

    searches = await get_searches()

    for user_id, url in searches:

        try:

            items = await get_items(url)

            print("FOUND:", len(items))

            for item in items[:5]:

                await process_item(
                    user_id,
                    item
                )

                await asyncio.sleep(1)

        except Exception as e:

            print("CHECK ERROR:", e)


async def main():

    await init_db()

    scheduler = AsyncIOScheduler()

    scheduler.add_job(
        check_items,
        trigger="interval",
        seconds=60,
        max_instances=1
    )

    scheduler.start()

    print("🔥 BOT STARTED")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())