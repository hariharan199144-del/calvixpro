# Calvix Deployment Folder

This folder contains deployment-ready configuration files for the Calvix full-stack web application.

## Contents

- `docker/` - Dockerfiles and compose setup for local/production containers
- `nginx/` - Nginx reverse proxy configuration
- `render/` - Render deployment blueprint
- `railway/` - Railway deployment notes
- `vercel/` - Vercel frontend configuration
- `github-actions/` - CI/CD workflow examples
- `scripts/` - Deployment helper scripts
- `monitoring/` - Basic health check and monitoring notes
- `docs/` - Deployment guide and checklist

## Recommended Deployment Plan

For first production deployment:

1. Backend: Render / Railway / VPS
2. Frontend: Vercel / Netlify
3. Database: Supabase PostgreSQL / Render PostgreSQL / Railway PostgreSQL
4. File Storage: Cloudinary / AWS S3 later
5. Domain: Namecheap / GoDaddy / Cloudflare
6. HTTPS: Provided by hosting provider or Nginx + Certbot

## Local Docker Quick Start

From project root:

```bash
docker compose -f deployment/docker/docker-compose.yml up --build
```

## Environment Variables

Backend requires:

```env
APP_NAME=Calvix
APP_VERSION=1.0.0
DATABASE_HOST=localhost
DATABASE_PORT=5432
DATABASE_NAME=calvix_db
DATABASE_USER=postgres
DATABASE_PASSWORD=your_password
SECRET_KEY=change_this_secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
USDA_API_KEY=your_usda_api_key
```

Frontend requires:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```
