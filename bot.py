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
    
    await message.answer_audio("CQACAgIAAxkBAAElg_hrHYSlAaPftM-3t4WzTWODGzPtrQAC_KoAArC_8UgsLAZySCVWtz0E", title="Zoloto - непроизошло")
    await message.answer_audio("CQACAgIAAxkBAAElg_5rHYVsx9547QUIGqP_B8rZ5vGQ6AACCasAArC_8UiZ790YonWg-T0E", title="Монеточка - Селфхарм")
    await message.answer_audio("CQACAgIAAxkBAAElhAJrHYWvgQa5Oh4sE_SRrwe5bSLyIQACC6sAArC_8UgvkW3TRaeXGj0E", title="Дайте танк - Люди")
    await message.answer_audio("CQACAgIAAxkBAAElhARrHYX7PitSmz3RcV9ZpqpL259MjgACDqsAArC_8Ui7adX0iAZaVz0E", title="Дайте танк - Смешно")
    await message.answer_audio("CQACAgIAAxkBAAElhAhrHYY00B6cXn62X7UfteukDCHDowACEqsAArC_8Uj5v17FG2eJrT0E", title="Noize MC - Эгоизм")
    await message.answer_audio("CQACAgIAAxkBAAElhAxrHYZezDrt_lZ-r9VH-mmZz6o6bgACFKsAArC_8Ujiv08p-CoTIz0E", title="KSB muzic - Но я то же")
    await message.answer_audio("CQACAgIAAxkBAAElhA5rHYZ6KPAxiC8wZL6NAqVfaeOWjgACFqsAArC_8UgXYmqJYTZ-gD0E", title="KSB muzic - Я вытащу тебя со дна")
    await message.answer_audio("CQACAgIAAxkBAAElhBZrHYaaiiINNBc4-ImMOD8YUbuAAAMYqwACsL_xSHvC1IzItHa7PQQ", title="Валентин Стрыкало - Всё решено")
    await message.answer_audio("CQACAgIAAxkBAAElhDJrHYhrNJRUQiL8kEM6Qh3JtML7SwACO6sAArC_8UhYaFUalPlYmj0E", title="Валентин Стрыкало - Кладбище самолётов")
    await message.answer_audio("CQACAgIAAxkBAAElhBhrHYa0c0zGUz6QbWQbwXxkf8tEDwACGqsAArC_8UiBJE0F_t0rHT0E", title="Cheekface - I Feel So Weird")
    await message.answer_audio("CQACAgIAAxkBAAElhBprHYbTnn2g0h0M4SEB5GYMbT0ozAACHasAArC_8UiZgngbni_xUD0E", title="Waitress - Never Ever Getting Rid Of Me")
    await message.answer_audio("CQACAgIAAxkBAAElhB9rHYb7zpX_BHCaG8TgM_SmdS8JHwACIasAArC_8UiBoZsChiHxRT0E", title="Wolf Parade - I'll Believe in Anything")
    await message.answer_audio("CQACAgIAAxkBAAElhCRrHYcbD2RvujPefeZrgHOl0hZIgAACI6sAArC_8UhjAY1obVxwsT0E", title="Måneskin - Chosen")
    await message.answer_audio("CQACAgIAAxkBAAElhChrHYcsT2Ge3IMTNTBxs5AUhrb0-wACJasAArC_8Ui-e1cSQ5pJPD0E", title="Twenty One Pilots - Stressed Out")
    
    await message.answer("С Новым годом! 🎄❤️")

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
