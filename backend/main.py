from fastapi import FastAPI
from pydantic import BaseModel
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("love_app")

app = FastAPI()

class FoodChoice(BaseModel):
    food: str

@app.post("/send_message")
async def send_message(choice: FoodChoice):
    message = f"Отлично, зайка! ты выбрала {choice.food} 😋"
    # Выводим в логи контейнера
    logger.info(message)
    print(message)  # дополнительно в stdout
    return {"status": "ok", "message": message}