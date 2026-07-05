# Run this from Calvix project root
Set-Location .\backend
.\venv\Scripts\Activate.ps1
python -m app.database.test_connection
