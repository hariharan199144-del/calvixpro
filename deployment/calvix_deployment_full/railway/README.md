# Railway Deployment Notes

## Backend

1. Push backend code to GitHub.
2. Create new Railway project.
3. Add PostgreSQL plugin.
4. Add backend service from GitHub.
5. Add environment variables:
   - DATABASE_HOST
   - DATABASE_PORT
   - DATABASE_NAME
   - DATABASE_USER
   - DATABASE_PASSWORD
   - SECRET_KEY
   - ALGORITHM
   - ACCESS_TOKEN_EXPIRE_MINUTES
   - USDA_API_KEY
6. Start command:

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

## Frontend

Use Vercel for frontend, or create a separate Railway frontend service.
