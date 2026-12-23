import redis
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from services import redis_service

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
def index():
    try:
        redis_service.add_visit()
        visits = redis_service.get_visits()
    except redis.exceptions.RedisError:
        return "<h1 style='color:red'>Redis недоступен</h1>"

    return (
        "<h1 style='color:green'>Redis подключён</h1>"
        f"<h2>Число посещений: {visits}</h2>"
    )


@app.get("/visits")
def visits():
    try:
        return {"visits": redis_service.get_visits()}
    except redis.exceptions.RedisError:
        return {"error": "Redis недоступен"}
