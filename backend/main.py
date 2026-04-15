"""FastAPI 主应用"""

from __future__ import annotations

import os
import time
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api.routes import router


START_TIME = time.time()


def parse_origins() -> list[str]:
    raw = os.getenv("FDP_CORS_ORIGINS", "http://localhost:5173,http://localhost:3000")
    return [origin.strip() for origin in raw.split(",") if origin.strip()]


app = FastAPI(title="金融数据分析平台", version="1.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=parse_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")


@app.get("/")
def root():
    return {"message": "金融数据分析平台 API", "docs": "/docs"}


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "finance-data-platform", "version": app.version}


@app.get("/metrics")
def metrics():
    return {
        "service": "finance-data-platform",
        "version": app.version,
        "uptime_seconds": round(time.time() - START_TIME, 2),
        "cors_origins": parse_origins(),
    }
