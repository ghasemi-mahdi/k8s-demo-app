
from datetime import datetime, timezone
import socket

from fastapi import FastAPI, Request

app = FastAPI(title="K8s Demo API")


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
