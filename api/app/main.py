import os

from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
import socket
import redis

from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="K8s Demo API")
site_url = os.getenv("SITE_URL", "http://localhost:8080")

# Support comma-separated list if you ever need multiple origins
allowed_origins = [origin.strip() for origin in site_url.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

APP_TIMEZONE = ZoneInfo(os.getenv("APP_TIMEZONE", "Asia/Tehran"))
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

redis_client = redis.Redis.from_url(
    REDIS_URL,
    decode_responses=True,
)

@app.get("/health")
def health():
    return {
        "status": "running",
        "is_healthy": True
    }


@app.get("/info")
def info(request: Request):
    try:
        return {
            "hostname": socket.gethostname(),
            "ip": socket.gethostbyname(socket.gethostname()),
            "client_ip": request.client.host if request.client else None,
            "time": datetime.now(timezone.utc).isoformat(),
            "timezone": "UTC",
            "clicks": get_click_stats(),
        }

    except redis.RedisError:
        raise HTTPException(
            status_code=503,
            detail="Could not retrieve click statistics",
        )


@app.post("/click")
def register_click():
    today = datetime.now(APP_TIMEZONE).date()
    key = f"clicks:{today.isoformat()}"

    try:
        count = redis_client.incr(key)
        redis_client.expire(key, 2 * 365 * 24 * 60 * 60)

        return {"status": "success", "today": count}

    except redis.RedisError:
        raise HTTPException(
            status_code=503,
            detail="Redis is unavailable",
        )

def get_click_stats():
    today = datetime.now(APP_TIMEZONE).date()
    yesterday = today - timedelta(days=1)

    # Generate keys for every day from the 1st of this month through today.
    month_start = today.replace(day=1)
    days_in_month = (today - month_start).days + 1

    dates = [
        month_start + timedelta(days=i)
        for i in range(days_in_month)
    ]

    keys = [f"clicks:{date.isoformat()}" for date in dates]
    values = redis_client.mget(keys)

    counts = [ int(value or 0) for value in values ]

    return {
        "today": counts[-1],
        "yesterday": int(
            redis_client.get(f"clicks:{yesterday.isoformat()}") or 0
        ),
        "month": sum(counts),
    }
