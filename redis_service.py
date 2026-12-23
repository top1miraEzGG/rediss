import redis

r = redis.Redis(host="localhost", port=6379, db=0,
                decode_responses=True, socket_connect_timeout=2)

KEY = "visits"


def is_connected():
    try:
        return bool(r.ping())
    except redis.exceptions.RedisError:
        return False


def add_visit():
    # INCR сам создаёт ключ со значением 1, если его ещё нет
    return r.incr(KEY)


def get_visits():
    value = r.get(KEY)
    if value is None:
        return 0
    return int(value)
