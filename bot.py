import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

BOT_TOKEN = "9229681315:AAEOXLRLbbAIxIwYa-qqv9cmcW5j8OQs3zM"
MY_ID = 2094919343

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

is_sending = False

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
    global is_sending
    
    if is_sending:
        await message.answer("⏳ Секунду, я уже отправляю плейлист, подожди...")
        return

    is_sending = True
    
    try:
        await message.answer("Держи плейлист! Надеюсь, тебе зайдет. Слушай по порядку 🎧")
        
        message_ids = [
            2460120, 2460128, 2460121, 2460119,
            2460127, 2460125, 2460126, 2460129,
            2460122, 2460123, 2460124, 2460132,
            2460131, 2460130
        ]
        
        for msg_id in message_ids:
            try:
                await bot.copy_message(chat_id=message.chat.id, from_chat_id=MY_ID, message_id=msg_id)
                await asyncio.sleep(1.5)
            except Exception:
                await asyncio.sleep(1.5)
                
        await message.answer("С Новым годом! 🎄❤️")
        
    finally:
        is_sending = False

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
