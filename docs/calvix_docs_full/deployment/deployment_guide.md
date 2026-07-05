# Calvix Deployment Guide

## Local Development

Backend:
```powershell
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload
```

Frontend:
```powershell
cd frontend
npm install
npm run dev
```

## Production Deployment Options

- Render
- Railway
- DigitalOcean
- AWS EC2
- Docker + Nginx

## Required Environment Variables

- DATABASE_HOST
- DATABASE_PORT
- DATABASE_NAME
- DATABASE_USER
- DATABASE_PASSWORD
- SECRET_KEY
- USDA_API_KEY
