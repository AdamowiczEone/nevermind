from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("love_app")

app = FastAPI()

# Эндпоинт для выбора еды
class FoodChoice(BaseModel):
    food: str

@app.post("/send_message")
async def send_message(choice: FoodChoice):
    message = f"Отлично, зайка! ты выбрала {choice.food} 😋"
    logger.info(message)
    print(message)
    return {"status": "ok", "message": message}

# Раздача статики (index.html) – монтируется после API, чтобы не перехватывать /send_message
app.mount("/", StaticFiles(directory="static", html=True), name="static")