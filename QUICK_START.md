# YouthConnex GIS - Quick Start Commands

## One-Line Docker Start

```bash
docker-compose up -d && sleep 10 && echo "Open http://localhost:3000 in your browser"
```

## Stop Everything

```bash
docker-compose down
```

## View Logs

```bash
docker-compose logs -f
```

## Access Database

```bash
docker-compose exec postgres psql -U youth -d youthconnex_gis
```

## Seed Database Manually

```bash
docker-compose exec backend python scripts/seed.py
```

## Rebuild Images

```bash
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

## Clean Everything

```bash
docker-compose down -v  # Remove volumes too
```

## Local Development (No Docker)

### Terminal 1 - Backend
```bash
cd backend
source venv/bin/activate
python -m uvicorn app.main:app --reload
```

### Terminal 2 - Frontend
```bash
cd frontend
npm run dev
```

### Terminal 3 - Database (if running locally)
```bash
# Ensure PostgreSQL is running
postgres -D /usr/local/var/postgres
```

## Useful URLs

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |
| API Redoc | http://localhost:8000/redoc |
| Database | localhost:5432 |

## Database Credentials

- **Host:** localhost (or "postgres" in Docker)
- **Port:** 5432
- **User:** youth
- **Password:** youthconnex123
- **Database:** youthconnex_gis

## Demo Accounts

| Account | Username | Password |
|---------|----------|----------|
| Admin | admin | admin123 |
| Test User | user0 | password123 |

## Troubleshooting Commands

```bash
# Check if ports are in use
lsof -i :8000  # Backend
lsof -i :3000  # Frontend
lsof -i :5432  # Database

# Kill process on port
kill -9 <PID>

# Rebuild specific service
docker-compose build --no-cache backend
docker-compose build --no-cache frontend

# SSH into running container
docker-compose exec backend bash
docker-compose exec frontend sh

# View container resource usage
docker stats

# Clean up unused Docker resources
docker system prune -a
```

## Common Issues & Solutions

### Port Already in Use
```bash
# Find and kill process
lsof -i :8000 | grep -v COMMAND | awk '{print $2}' | xargs kill -9
```

### Database Connection Error
```bash
# Check if postgres container is running
docker-compose ps

# Restart postgres
docker-compose restart postgres

# Check logs
docker-compose logs postgres
```

### Frontend not connecting to API
```bash
# Verify backend is running
curl http://localhost:8000/health

# Check CORS configuration in backend/app/core/config.py
```

### Dependencies out of date
```bash
# Backend
pip install --upgrade -r backend/requirements.txt

# Frontend
cd frontend && npm update
```
