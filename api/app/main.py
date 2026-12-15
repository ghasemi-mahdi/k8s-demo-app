import os

from datetime import datetime, timezone
import socket

from fastapi import FastAPI, Request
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

@app.get("/health")
def health():
    return {
        "status": "running",
        "is_healthy": True
    }


@app.get("/info")
def info(request: Request):
    return {
        "hostname": socket.gethostname(),
        "ip": socket.gethostbyname(socket.gethostname()),
        "client_ip": request.client.host if request.client else None,
        "time": datetime.now(timezone.utc).isoformat(),
        "timezone": "UTC",
    }
