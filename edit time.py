# pip install aiogram
import asyncio
from datetime import datetime
from zoneinfo import ZoneInfo

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, BusinessConnection
from aiogram.methods import SetBusinessAccountName

BOT_TOKEN = ""
CITY_TZ = "Europe/Moscow"
BASE_NICK = "БизнесМэн"

EXCLUDE_USERNAMES = {"durov", "telegram"}

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

connections: dict[int, str] = {}


def make_nick() -> str:
    now = datetime.now(ZoneInfo(CITY_TZ))
    return f"{BASE_NICK} [{now.hour}:{now.minute:02d}]"


async def update_nick_for(user_id: int):
    conn_id = connections.get(user_id)
    if not conn_id:
        return
    try:
        await bot(SetBusinessAccountName(
            business_connection_id=conn_id,
            first_name=make_nick()[:64],
        ))
        print(f"[✓] Ник обновлён для user_id={user_id}: {make_nick()}")
    except Exception as e:
        print(f"[!] Ошибка для {user_id}: {e}")


@dp.business_connection()
async def on_business_connection(conn: BusinessConnection):
    if conn.is_enabled:
        connections[conn.user.id] = conn.id
        username = (conn.user.username or "").lower()
        if username in EXCLUDE_USERNAMES:
            print(f"[skip] @{username} в исключениях")
            return
        print(f"[+] Подключён: @{username} (id={conn.user.id})")
        await update_nick_for(conn.user.id)
    else:
        connections.pop(conn.user.id, None)
        print(f"[-] Отключён: user_id={conn.user.id}")


async def ticker():
    last = -1
    while True:
        now = datetime.now(ZoneInfo(CITY_TZ))
        if now.minute != last:
            last = now.minute
            print(f"Обновляю ники: {make_nick()}")
            for uid in list(connections.keys()):
                await update_nick_for(uid)
        await asyncio.sleep(10)


async def main():
    asyncio.create_task(ticker())
    print("Бот запущен. Жду подключений...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())