# Installation and Setup Guide

## Prerequisites

- Docker and Docker Compose
- Node.js 18+ (for local frontend development)
- Python 3.12+ (for local backend development)
- PostgreSQL client tools

## Quick Start with Docker

1. **Clone the repository**
```bash
cd final-webb
```

2. **Create environment files**
```bash
# Backend
cp backend/.env.example backend/.env

# Frontend
cp frontend/.env.example frontend/.env
```

3. **Start the application**
```bash
docker-compose up -d
```

4. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

5. **Login with demo account**
- Username: `admin`
- Password: `admin123`

## Local Development Setup

### Backend Setup

1. **Create Python virtual environment**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**
```bash
cp .env.example .env
```

4. **Start PostgreSQL** (ensure it's running on port 5432)

5. **Seed the database**
```bash
python scripts/seed.py
```

6. **Run the server**
```bash
uvicorn app.main:app --reload
```

Backend will be available at: http://localhost:8000

### Frontend Setup

1. **Install dependencies**
```bash
cd frontend
npm install
```

2. **Start development server**
```bash
npm run dev
```

Frontend will be available at: http://localhost:3000

## Database Setup

The application uses PostgreSQL with PostGIS extension.

### Connection Details (Development)
- Host: localhost
- Port: 5432
- Database: youthconnex_gis
- User: youth
- Password: youthconnex123

### Creating Database (if not using Docker)

```bash
createdb -U postgres youthconnex_gis
psql -U postgres -d youthconnex_gis -c "CREATE EXTENSION postgis;"
```

### Seeding Data

```bash
python backend/scripts/seed.py
```

This will create:
- 1000 employment opportunities
- 300 training centers
- 300 agricultural cooperatives
- 250 public projects
- 150 entrepreneurship hubs
- 50 test users

## Building for Production

### Backend

```bash
docker build -t youthconnex-backend:latest -f backend/Dockerfile backend/
```

### Frontend

```bash
docker build -t youthconnex-frontend:latest -f frontend/Dockerfile frontend/
```

## Troubleshooting

### Database Connection Error
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env
- Verify PostGIS extension is installed

### Port Already in Use
```bash
# Find process using port
lsof -i :8000  # Backend
lsof -i :3000  # Frontend

# Kill process
kill -9 <PID>
```

### Module Not Found (Python)
```bash
pip install -r backend/requirements.txt --upgrade
```

### npm Dependencies Issues
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

## Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://youth:youthconnex123@localhost:5432/youthconnex_gis
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
ENVIRONMENT=development
API_V1_STR=/api/v1
```

### Frontend (.env)
```
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

## Running Tests

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## Documentation

- [API Documentation](./API_DOCUMENTATION.md)
- [Architecture Documentation](./ARCHITECTURE.md)
- [User Manual](./USER_MANUAL.md)
