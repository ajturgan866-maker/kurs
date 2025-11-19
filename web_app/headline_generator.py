import os
from dotenv import load_dotenv
import google.generativeai as genai
from flask import Flask, render_template, request, jsonify

# Загружаем .env из той же папки
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("API ключ GEMINI_API_KEY не найден в .env файле.")

# Настройка Gemini
genai.configure(api_key=api_key)

# ---- Генератор заголовков (4 стиля сразу) ----

def generate_headlines(text: str):
    """
    Генерирует 1 заголовок в каждом стиле:
      - нейтральный
      - яркий (кликбейтный)
      - захватывающий
      - молодёжный
    Возвращает словарь: {style: headline}
    """

    styles = {
        "neutral": "Нейтральный, спокойный, информативный",
        "bright": "Очень яркий, кликбейтный, цепляющий",
        "exciting": "Захватывающий, драматичный, интригующий",
        "youth": "Молодёжный, со сленгом (база, кринж, чилл, краш)"
    }

    # Формируем один запрос, чтобы модель вернула 4 заголовка
    prompt = """
Ты — профессиональный редактор новостей.
Создай 4 заголовка в разных стилях:
1) Нейтральный
2) Яркий кликбейтный
3) Захватывающий
4) Молодёжный сленговый

Каждый заголовок выдай строго в формате:
neutral: ...
bright: ...
exciting: ...
youth: ...

Новость:
""" + text

    try:
        model = genai.GenerativeModel("models/gemini-2.5-flash")
        response = model.generate_content(prompt)

        lines = response.text.split("\n")
        results = {}

        for line in lines:
            line = line.strip()
            if line.startswith("neutral:"):
                results["Нейтральный"] = line.replace("neutral:", "").strip()
            elif line.startswith("bright:"):
                results["яркий"] = line.replace("bright:", "").strip()
            elif line.startswith("exciting:"):
                results["захватывающий"] = line.replace("exciting:", "").strip()
            elif line.startswith("youth:"):
                results["Нейтральный"] = line.replace("youth:", "").strip()

        return results

    except Exception as e:
        print("Ошибка Gemini API:", e)
        return {
            "neutral": "Ошибка генерации",
            "bright": "Ошибка генерации",
            "exciting": "Ошибка генерации",
            "youth": "Ошибка генерации",
        }



app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/api/generate_headlines", methods=["POST"])
def api_generate_headlines():
    try:
        data = request.get_json()
        text = data.get("text", "")

        if not text:
            return jsonify({"error": "Пустой текст"}), 400

        result = generate_headlines(text)
        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
