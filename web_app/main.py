import os
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import uvicorn

from web_app.headline_generator import generate_headlines  # абсолютный импорт

app = FastAPI(title="Генератор заголовков для новостей")  # название сайта

# Путь к шаблонам относительно main.py
templates = Jinja2Templates(directory=os.path.join(os.path.dirname(__file__), "templates"))


@app.get("/", response_class=HTMLResponse)
async def read_form(request: Request):
    # Пустые значения при первой загрузке страницы
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "headlines": {}, "news_text": ""}
    )


@app.post("/", response_class=HTMLResponse)
async def generate_headlines_endpoint(request: Request, news_text: str = Form(...)):
    # Генерируем заголовки сразу для всех 4 стилей
    headlines = generate_headlines(news_text)

    # Возвращаем словарь headlines для отображения на странице
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "headlines": headlines,  # {'Нейтральный': ..., 'Яркий': ..., ...}
            "news_text": news_text
        }
    )


if __name__ == "__main__":
    uvicorn.run(
        "web_app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
