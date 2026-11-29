import asyncio
import logging
from datetime import datetime, timezone, timedelta

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message

BOT_TOKEN = ""
logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

BUSINESS_CONNECTION_ID = None

# Часовой пояс Екатеринбурга (UTC+5)
EKB_TZ = timezone(timedelta(hours=5))


def get_current_name() -> str:
    now = datetime.now(EKB_TZ).strftime("%H:%M")
    return f"Your Nick [{now}]" #your nick


async def update_name_loop():
    last_name = None
    while True:
        try:
            if BUSINESS_CONNECTION_ID is None:
                await asyncio.sleep(5)
                continue

            new_name = get_current_name()
            if new_name != last_name:
                await bot.set_business_account_name(
                    business_connection_id=BUSINESS_CONNECTION_ID,
                    first_name=new_name,
                )
                last_name = new_name
                logging.info(f"Имя обновлено: {new_name}")
        except Exception as e:
            logging.error(f"Ошибка обновления имени: {e}")
        await asyncio.sleep(60)


@dp.business_connection()
async def on_business_connection(connection):
    global BUSINESS_CONNECTION_ID
    if connection.is_enabled:
        BUSINESS_CONNECTION_ID = connection.id
        logging.info(f"Бизнес-подключение активно: {connection.id}")
    else:
        BUSINESS_CONNECTION_ID = None
        logging.info("Бизнес-подключение отключено")


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "Бот запущен.\n"
        "Подключите его в настройках Telegram Business → Чат-боты\n"
        "и разрешите право «Изменение имени» (can_change_name).\n"
        "После этого имя начнёт меняться каждую минуту по времени ЕКБ."
    )


async def main():
    asyncio.create_task(update_name_loop())
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())