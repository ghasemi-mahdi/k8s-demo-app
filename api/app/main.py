
from datetime import datetime, timezone
import socket

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="K8s Demo API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8080",
        "http://127.0.0.1:8080",
    ],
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
