from aiogram import Bot, Dispatcher, executor, types
import os

TOKEN = os.environ.get("BOT_TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer("Бот працює ✅")

if __name__ == "__main__":
    executor.start_polling(dp)
