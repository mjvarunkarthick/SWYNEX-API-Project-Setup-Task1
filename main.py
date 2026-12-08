import os
import time
from datetime import datetime, timezone
from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "SWYNEX-API-Project-Setup")
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
START_TIME = time.time()

app = FastAPI(title=APP_NAME)


@app.get("/")
def read_root():
    return {
        "message": f"Welcome to {APP_NAME}",
        "health_check": "/health",
        "docs": "/docs",
    }


@app.get("/health")
def health_check():
    uptime_seconds = int(time.time() - START_TIME)
    return {
        "status": "ok",
        "service": APP_NAME,
        "environment": ENVIRONMENT,
        "uptime": f"{uptime_seconds}s",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }