import os
import google.generativeai as genai
from dotenv import load_dotenv

# Загружаем ключ из .env внутри генератора
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY не найден в .env")

genai.configure(api_key=GEMINI_API_KEY)

# --- Генератор заголовка для одного стиля ---
def generate_headline(text, style="нейтральный"):
    model = genai.GenerativeModel("models/gemini-2.5-flash")

    style_map = {
        "нейтральный": "Нейтральный, спокойный, информативный стиль",
        "яркий": "Яркий, кликбейтный, цепляющий стиль",
        "захватывающий": "Захватывающий, драматичный, напряжённый стиль",
    }

    selected_style = style_map.get(style, "Нейтральный стиль")

    prompt = f"""
Ты — журналист, который пишет короткие, выразительные заголовки.

Сгенерируй **один** заголовок в следующем стиле:
{selected_style}

Новость:
{text}

весь ответ выдай строго одним сообщением и один стиль одной строкой без списков и лишнего текста.
"""

    response = model.generate_content(prompt)
    headline = response.text.strip("-• 1234567890. *\n\t ")
    return headline
