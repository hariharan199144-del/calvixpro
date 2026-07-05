#!/usr/bin/env bash
set -e

echo "Starting Calvix backend deployment..."
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m app.database.init_db
uvicorn app.main:app --host 0.0.0.0 --port 8000
