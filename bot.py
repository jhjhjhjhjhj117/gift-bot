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
    
    await message.answer_audio(types.FSInputFile("song1.mp3"), title="Селфхарм", performer="Монеточка")
    await message.answer_audio(types.FSInputFile("song2.mp3"), title="Люди", performer="Дайте танк (!)")
    await message.answer_audio(types.FSInputFile("song3.mp3"), title="Смешно", performer="Дайте танк (!)")
    await message.answer_audio(types.FSInputFile("song4.mp3"), title="Эгоизм", performer="poize Ms")
    await message.answer_audio(types.FSInputFile("song5.mp3"), title="Но я то тоже", performer="КСБ мьюзик")
    await message.answer_audio(types.FSInputFile("song6.mp3"), title="Я вытащу тебя со дна", performer="КСБ мьюзик")
    await message.answer_audio(types.FSInputFile("song7.mp3"), title="Всё решено", performer="Валентино Стрыкало")
    await message.answer_audio(types.FSInputFile("song8.mp3"), title="Кладбище самолётов", performer="Валентино Стрыкало")
    await message.answer_audio(types.FSInputFile("song9.mp3"), title="i feel so weird", performer="Неизвестно")
    await message.answer_audio(types.FSInputFile("song10.mp3"), title="Never Ever Getting Rid Of Me", performer="Waitress")
    await message.answer_audio(types.FSInputFile("song11.mp3"), title="ill believe in anything", performer="Неизвестно")
    await message.answer_audio(types.FSInputFile("song12.mp3"), title="chosen", performer="maneskin")
    await message.answer_audio(types.FSInputFile("song13.mp3"), title="my name blurryface slowed", performer="Неизвестно")
    await message.answer_audio(types.FSInputFile("song14.mp3"), title="Zoloto не произошло", performer="ZOLOTO")
    
    await message.answer("С Новым годом! 🎄❤️")

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())