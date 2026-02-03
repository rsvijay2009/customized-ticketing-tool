#!/bin/bash
set -e
echo "Starting backend..."
mkdir -p /app/data
# Run optimized seeding
python -m seeds.initial_data
echo "Backend ready. Starting FastAPI..."
uvicorn app.main:app --host 0.0.0.0 --port 8000 --log-level info
