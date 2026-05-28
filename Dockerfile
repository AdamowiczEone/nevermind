FROM python:3.11-slim

WORKDIR /app

# Установка зависимостей
RUN pip install fastapi uvicorn aiofiles

# Копируем бэкенд
COPY backend/main.py ./main.py

# Копируем статику (фронтенд)
COPY static/ ./static/

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]