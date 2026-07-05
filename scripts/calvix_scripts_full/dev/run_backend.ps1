# Run this from Calvix project root
Set-Location .\backend
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
