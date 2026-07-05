#!/usr/bin/env bash
# Run this from Calvix project root
cd backend || exit 1
source venv/bin/activate
python -m app.database.init_db
