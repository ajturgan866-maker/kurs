import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
from dotenv import load_dotenv

from headline_generator import generate_headline  # твоя функция генерации заголовков

load_dotenv()
BOT_TOKEN = os.getenv("TELEGRAM_TOKEN")
if not BOT_TOKEN:
    raise ValueError("TELEGRAM_TOKEN не задан в .env файле.")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

# Карта стилей + эмодзи + русские названия
STYLE_MAP = {
    "neutral": ("📘 Нейтральный", "нейтральный"),
    "bright": ("🔥 Яркий", "яркий"),
    "serious": ("⚡ Серьёзный", "захватывающий"),
}

# --- Приветствие при старте ---
@dp.message_handler(commands=["start"])
async def start(msg: types.Message):
    welcome_text = (
        "👋 Привет! Я бот для генерации заголовков.\n"
        "Отправь мне новость, и я сгенерирую заголовки в разных стилях:\n"
        "📘 Нейтральный\n"
        "🔥 Яркий\n"
        "⚡ Захватывающий\n"
    )
    await msg.answer(welcome_text)


# --- Обработка новости ---
@dp.message_handler(lambda m: len(m.text) > 20)
async def handle_news(msg: types.Message):
    # ⏳ Сообщение ожидания с "анимацией"
    wait_msg = await msg.answer("⏳ Новость принята. Заголовки скоро будут готовы... 3s")

    # Динамический таймер ожидания (например, 3 секунды)
    for i in range(2, 0, -1):
        await asyncio.sleep(1)
        try:
            await wait_msg.edit_text(f"⏳ Новость принята. Заголовки скоро будут готовы... {i}s")
        except:
            pass  # Если сообщение было удалено раньше

    # Генерация заголовков
    for style_key, (style_name_rus, style_prompt) in STYLE_MAP.items():
        headline = generate_headline(msg.text, style_prompt)
        text = f"**{style_name_rus}:** {headline}"
        await msg.answer(text, parse_mode="Markdown")
        await asyncio.sleep(0.3)  # небольшая задержка

    # Удаляем сообщение ожидания
    try:
        await bot.delete_message(chat_id=msg.chat.id, message_id=wait_msg.message_id)
    except:
        pass  # Если уже удалено


if __name__ == "__main__":
    print("Бот запущен...")
    executor.start_polling(dp, skip_updates=True)
