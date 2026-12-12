import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

BOT_TOKEN = "9229681315:AAEOXLRLbbAIxIwYa-qqv9cmcW5j8OQs3zM"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    welcome_text = (
        "Привет! 👋\n"
        "Этот бот создан специально для тебя.\n"
        "Тут тебя ждет небольшой музыкальный сюрприз. Нажми на кнопку ниже!"
    )
    
    keyboard = types.ReplyKeyboardMarkup(
        keyboard=[[types.KeyboardButton(text="🎵 Получить плейлист")]],
        resize_keyboard=True
    )
    await message.answer(welcome_text, reply_markup=keyboard)

@dp.message(lambda message: message.text == "🎵 Получить плейлист")
async def send_playlist(message: types.Message):
    await message.answer("Держи плейлист! Надеюсь, тебе зайдет. Слушай по порядку 🎧")
    
    await message.answer("С Новым годом! 🎄❤️")

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
