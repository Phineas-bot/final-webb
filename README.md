# YouthConnex GIS

## Overview

YouthConnex GIS is a production-quality **Geographic Information System** enabling young people in Cameroon to discover employment, training, entrepreneurship, agricultural, and public development opportunities geographically.

This is a **final-year Computer Science project** demonstrating:
- Full-stack web development
- GIS concepts and spatial databases
- Modern cloud-native architecture
- Professional software engineering practices

## 🌟 Features

### Interactive GIS Map
- Leaflet-based interactive map with OpenStreetMap
- Category-based marker colors
- Clickable markers with opportunity previews
- Zoom and pan controls
- Filter opportunities by region and category

### Opportunity Management
- Browse 2000+ synthetic opportunities
- Categories: Employment, Training, Entrepreneurship, Agriculture, Public Projects
- Spatial search (find opportunities within radius)
- Advanced filtering by skills, category, region
- Save opportunities for later

### AI Recommendation Engine
- **Explainable recommendations** (not black-box ML)
- Match scoring based on:
  - Skills (40%)
  - Interests (25%)
  - Location (25%)
  - Education (10%)
- Top 10 personalized recommendations
- Clear explanation of why each opportunity matches

### Analytics Dashboard
- Opportunities by region
- Opportunities by category
- Opportunity density visualization
- System-wide statistics

### User Profiles
- Education level, skills, interests
- Preferred region and search radius
- Personalization for recommendations

## 🏗️ Architecture

### Tech Stack

**Frontend**
- React 18 with TypeScript
- Vite (fast bundler)
- Leaflet (GIS mapping)
- Tailwind CSS (modern UI)
- React Query (data fetching)
- Zustand (state management)

**Backend**
- FastAPI (Python, async)
- SQLAlchemy ORM
- Pydantic (validation)

**Database**
- PostgreSQL with PostGIS
- Spatial indexing on coordinates
- Support for distance queries

**DevOps**
- Docker & Docker Compose
- Production-ready setup

## 📦 Quick Start

### Using Docker (Recommended)

```bash
# Clone and navigate
cd final-webb

# Start everything
docker-compose up -d

# Access the app
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Local Development

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python scripts/seed.py
uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## 🔐 Demo Credentials

**Admin Account:**
- Username: `admin`
- Password: `admin123`

**Test User:**
- Username: `user0`
- Password: `password123`

## 📊 Dataset

The system includes 2,000 synthetic opportunities:
- **1,000** Employment opportunities
- **300** Training centers
- **300** Agricultural cooperatives
- **250** Public projects
- **150** Entrepreneurship hubs

Covering all **10 regions of Cameroon**:
- Adamawa, Centre, East, Far North, Littoral, North, Northwest, West, South, Southwest

## 🎯 Core Modules

| Module | Status | Description |
|--------|--------|-------------|
| Interactive Map | ✅ Complete | Leaflet-based GIS visualization |
| Opportunity Management | ✅ Complete | CRUD operations with filtering |
| Advanced Search | ✅ Complete | Spatial queries with PostGIS |
| Nearby Search | ✅ Complete | Find opportunities within radius |
| Analytics Dashboard | ✅ Complete | Statistics and visualizations |
| Recommendations | ✅ Complete | Explainable AI engine |
| User Profiles | ✅ Complete | Personalization support |
| Authentication | ✅ Complete | JWT tokens, password hashing |

## 📚 Documentation

- [API Documentation](./docs/API_DOCUMENTATION.md)
- [Architecture Documentation](./docs/ARCHITECTURE.md)
- [Setup Guide](./docs/SETUP_GUIDE.md)
- [User Manual](./docs/USER_MANUAL.md)

## 📁 Project Structure

```
final-webb/
├── backend/
│   ├── app/
│   │   ├── api/v1/endpoints/    # API routes
│   │   ├── services/            # Business logic
│   │   ├── repositories/        # Data access
│   │   ├── models/              # SQLAlchemy models
│   │   ├── schemas/             # Pydantic schemas
│   │   ├── core/                # Config & security
│   │   ├── database/            # DB setup
│   │   └── seeders/             # Data generation
│   ├── Dockerfile
│   ├── requirements.txt
│   └── pyproject.toml
├── frontend/
│   ├── src/
│   │   ├── pages/               # Page components
│   │   ├── components/          # UI components
│   │   ├── services/            # API & utilities
│   │   ├── hooks/               # Custom hooks
│   │   ├── types/               # TypeScript types
│   │   ├── layouts/             # Layout components
│   │   └── App.tsx
│   ├── Dockerfile
│   ├── package.json
│   └── vite.config.ts
├── docs/
│   ├── API_DOCUMENTATION.md
│   ├── ARCHITECTURE.md
│   ├── SETUP_GUIDE.md
│   └── USER_MANUAL.md
├── docker-compose.yml
└── README.md
```

## 🎓 Academic Value

This project demonstrates:

✅ **Full-Stack Development**
- Frontend: Modern React with TypeScript
- Backend: Async Python with FastAPI
- Database: Spatial queries with PostGIS

✅ **GIS Concepts**
- Spatial indexing
- Distance calculations
- Coordinate systems (WGS84)
- Geospatial filtering

✅ **Software Engineering**
- Clean architecture (API → Service → Repository)
- Separation of concerns
- API design best practices
- Type safety with TypeScript/Pydantic

✅ **Production Readiness**
- Docker containerization
- Environment configuration
- Error handling
- Data validation

✅ **Recommendation Systems**
- Explainable scoring algorithm
- Multi-factor matching
- User personalization

## 🚀 Deployment

### AWS EC2 / DigitalOcean / Heroku

1. **Build Docker images**
```bash
docker build -t youthconnex-backend -f backend/Dockerfile backend/
docker build -t youthconnex-frontend -f frontend/Dockerfile frontend/
```

2. **Push to registry**
```bash
docker tag youthconnex-backend:latest your-registry/youthconnex-backend:latest
docker push your-registry/youthconnex-backend:latest
```

3. **Deploy using docker-compose**
```bash
docker-compose -f docker-compose.prod.yml up -d
```

## 📝 API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register user
- `POST /api/v1/auth/login` - Login user

### Opportunities
- `GET /api/v1/opportunities` - List opportunities
- `GET /api/v1/opportunities/{id}` - Get opportunity
- `GET /api/v1/opportunities/nearby` - Find nearby

### Recommendations
- `GET /api/v1/recommendations` - Get recommendations

### Analytics
- `GET /api/v1/analytics/summary` - System stats
- `GET /api/v1/analytics/regions` - By region
- `GET /api/v1/analytics/categories` - By category

### GIS
- `GET /api/v1/gis/heatmap` - Heatmap data
- `GET /api/v1/gis/clusters` - Clustered markers

See [API Documentation](./docs/API_DOCUMENTATION.md) for complete reference.

## 🔧 Configuration

### Environment Variables

**Backend** (`.env`)
```
DATABASE_URL=postgresql://youth:youthconnex123@localhost:5432/youthconnex_gis
SECRET_KEY=your-super-secret-key-change-in-production
ENVIRONMENT=production
```

**Frontend** (`.env`)
```
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

## 🧪 Testing

```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

## 📈 Performance

- **Database**: PostGIS spatial indexing for fast queries
- **Frontend**: Vite for optimized build
- **Caching**: React Query for smart data caching
- **Pagination**: Efficient data retrieval with skip/limit

## 🛡️ Security

- ✅ JWT authentication
- ✅ Password hashing with bcrypt
- ✅ Input validation with Pydantic
- ✅ CORS middleware
- ✅ Role-based access control

## 📞 Support

For issues or questions:
- Check [Setup Guide](./docs/SETUP_GUIDE.md)
- Review [API Documentation](./docs/API_DOCUMENTATION.md)
- Read [Architecture Documentation](./docs/ARCHITECTURE.md)

## 📄 License

This project is part of a final-year Computer Science project. Academic use is permitted.

## 👨‍💻 Author

**YouthConnex GIS Development Team**
- Final-Year Computer Science Project
- Cameroon GIS Initiative

---

**Built with ❤️ using modern open-source technologies**

### Key Technologies
![Python](https://img.shields.io/badge/Python-3.12+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green)
![React](https://img.shields.io/badge/React-18.2-blue)
![TypeScript](https://img.shields.io/badge/TypeScript-5.2-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791)
![PostGIS](https://img.shields.io/badge/PostGIS-3.4-blue)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED)
