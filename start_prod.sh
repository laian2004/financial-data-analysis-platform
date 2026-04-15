#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
HOST="${FDP_HOST:-0.0.0.0}"
PORT="${FDP_PORT:-8000}"
WORKERS="${FDP_WORKERS:-2}"

cd "$ROOT_DIR"
source backend/venv/bin/activate
exec uvicorn backend.main:app --host "$HOST" --port "$PORT" --workers "$WORKERS" --proxy-headers
