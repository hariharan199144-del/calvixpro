# Calvix Health Check

Backend health endpoint:

```text
GET /health
```

Expected response:

```json
{
  "status": "Healthy",
  "database": "Connected",
  "ai_engine": "Initializing",
  "version": "1.0.0"
}
```

Recommended monitoring tools:

- UptimeRobot
- Better Stack
- Render health checks
- Railway service metrics
- Cloudflare monitoring
