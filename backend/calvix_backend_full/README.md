# Calvix Backend

Complete FastAPI backend for Calvix MVP: authentication, health profile, foods, USDA importer, recommendations, meal plan, logs, chat, notifications.

## Setup
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```
Update `.env` with your PostgreSQL password and USDA API key.

## Run
```powershell
python -m app.database.init_db
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000/docs`.

## Import USDA foods
```powershell
python -m app.scripts.import_foods
```
