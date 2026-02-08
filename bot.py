import logging
from aiogram import Bot, Dispatcher, executor, types

# Bu yerga BotFather bergan tokenni qo'yamiz
API_TOKEN = "8283074958:AAFCa6VOh5FE7_gmb3LmV1MKA0V_AP7FO2I"

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# /start komandasi
@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer(
        "🎵 MP3 Tools Bot\n\n"
        "Video yoki audio yuboring.\n"
        "Men uni MP3 qilib beraman 😉"
    )

# Video qabul qilganda
@dp.message_handler(content_types=types.ContentType.VIDEO)
async def video_handler(message: types.Message):
    await message.answer("⏳ Video qabul qilindi. MP3 qilinmoqda...")

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
