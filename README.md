# FastAPI + Redis

Запуск:

    pip install -r requirements.txt
    python -m uvicorn main:app --reload

- http://127.0.0.1:8000/ - статус Redis и счётчик посещений (каждое открытие +1)
- http://127.0.0.1:8000/visits - текущее значение счётчика (JSON, без увеличения)

Логика работы с Redis лежит в `services/redis_service.py`.
Redis должен быть запущен на localhost:6379 без пароля.
