# Calvix Deployment Guide

## Local Development

Backend:

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: .\venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

## Production Recommendation

For beginners:

- Frontend: Vercel
- Backend: Render
- Database: Supabase PostgreSQL or Render PostgreSQL

## Production Checklist

- Use strong `SECRET_KEY`
- Do not commit `.env`
- Set CORS to frontend domain only
- Use HTTPS
- Create database backups
- Enable logging
- Monitor `/health`
- Rotate API keys if exposed
