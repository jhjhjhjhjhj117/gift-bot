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
    
    file_ids = [
        "CQACAgIAAxkBAAElhJJrHZXG-SalsTShdPaRIIPQmPI67gACM6cAAtD98EirrX6xh7gMtD0E",
        "CQACAgIAAxkBAAElhJFrHZXGHzFaJyIdCBqq5YkKswYE7QACP6cAAtD98EgzRCxOEUAwyz0E",
        "CQACAgIAAxkBAAElhJBrHZXGL67x9_EIo2TDiXoMweh_fAACQKcAAtD98EhPRmDToYiJ6T0E",
        "CQACAgIAAxkBAAElhJNrHZXGEzf4m3u_NgbuGIG1DBCOKwACQacAAtD98EiWqEdARywe7j0E",
        "CQACAgIAAxkBAAElhI5rHZXGQcWEaMckoi3nLN_3ymYr_QACQqcAAtD98EhXKe8XpKw5YD0E",
        "CQACAgIAAxkBAAElhI9rHZXGo_J55UWvNec1E0422WTKCQACQ6cAAtD98EhrKVxGW0CWJz0E",
        "CQACAgIAAxkBAAElhJRrHZXGDPRA_XwFVZGZG74oqMFE3QACRKcAAtD98EhPYv5dpYz70z0E",
        "CQACAgIAAxkBAAElhJZrHZXGuGlPmOWfIwNgUamBQPUd7QACRacAAtD98EirmruzLCYrUD0E",
        "CQACAgIAAxkBAAElhJhrHZXGCXELDViscqgmOGXtpHW6zQACRqcAAtD98EgNqy_U-LdY3j0E",
        "CQACAgIAAxkBAAElhJdrHZXGFZ8zUGXEBZVjZxA077F5OAACR6cAAtD98EjUzfaZVTdYnj0E",
        "CQACAgIAAxkBAAElhJlrHZXG2cXlY0icTuvbGmVvnjm96wACSKcAAtD98EgasFjaKLYDSz0E",
        "CQACAgIAAxkBAAElhJprHZXG-rOKLdxofJ6rS7-zT_ACPAACSacAAtD98EhVh-UdfomK0j0E",
        "CQACAgIAAxkBAAElhJtrHZXGY46s9LXAigHVGRWEKy8eJwACSqcAAtD98EhiEUrsBt7g7D0E",
        "CQACAgIAAxkBAAElhJVrHZXGxdr8p5pz5EOEHw9W64KFywACN6cAAtD98Eg2Vjy9P0APvj0E"
    ]
    
    for file_id in file_ids:
        try:
            await message.answer_audio(file_id)
            await asyncio.sleep(2.5)
        except Exception:
            pass
            
    await message.answer("С Новым годом! 🎄❤️")

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
