import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

BOT_TOKEN = "9229681315:AAEOXLRLbbAIxIwYa-qqv9cmcW5j8OQs3zM"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

os.makedirs("music", exist_ok=True)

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

@dp.message(Command("upload"))
async def upload_song(message: types.Message):
    if message.audio:
        file_name = message.audio.file_name
        file = await bot.get_file(message.audio.file_id)
        await bot.download_file(file.file_path, f"music/{file_name}")
        await message.answer(f"✅ Песня {file_name} сохранена на сервере!")
    else:
        await message.answer("❌ Пришли песню с командой /upload")

@dp.message(lambda message: message.text == "🎵 Получить плейлист")
async def send_playlist(message: types.Message):
    await message.answer("Держи плейлист! Надеюсь, тебе зайдет. Слушай по порядку 🎧")
    
    songs = [
        "song1.mp3", "song2.mp3", "song3.mp3", "song4.mp3", "song5.mp3",
        "song6.mp3", "song7.mp3", "song8.mp3", "song9.mp3", "song10.mp3",
        "song11.mp3", "song12.mp3", "song13.mp3", "song14.mp3"
    ]
    
    for song in songs:
        if os.path.exists(f"music/{song}"):
            await message.answer_audio(types.FSInputFile(f"music/{song}"), title=song)
        else:
            await message.answer(f"⚠️ Файл {song} не найден на сервере")
    
    await message.answer("С Новым годом! 🎄❤️")

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
