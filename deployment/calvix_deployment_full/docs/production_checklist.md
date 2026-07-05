# Calvix Production Checklist

## Security

- [ ] Strong JWT secret key
- [ ] HTTPS enabled
- [ ] CORS restricted to frontend domain
- [ ] Database password secure
- [ ] `.env` not committed
- [ ] Input validation enabled
- [ ] Rate limiting planned

## Backend

- [ ] `/health` endpoint works
- [ ] Database connection works
- [ ] Auth APIs work
- [ ] Protected routes tested
- [ ] Swagger disabled or protected if needed

## Frontend

- [ ] Correct API base URL
- [ ] Login/register working
- [ ] Protected dashboard working
- [ ] Responsive layout checked

## Database

- [ ] Backups configured
- [ ] Tables created
- [ ] Seeds loaded
- [ ] User creation tested

## AI/Nutrition

- [ ] USDA API key configured
- [ ] Food import tested
- [ ] Recommendation module tested
- [ ] Safety disclaimer visible
