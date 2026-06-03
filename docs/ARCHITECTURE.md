# YouthConnex GIS - Project Architecture

## System Overview

YouthConnex GIS is built as a modern, scalable web application using clean architecture principles.

```
┌─────────────────────────────────────────────────────┐
│              Web Browser / Client                    │
└──────────────────┬──────────────────────────────────┘
                   │
                   │ HTTP/REST
                   ▼
┌─────────────────────────────────────────────────────┐
│         React Frontend (Vite)                        │
│  - Interactive Map (Leaflet)                         │
│  - UI Components (Tailwind CSS)                      │
│  - State Management (Zustand)                        │
│  - Data Fetching (React Query)                       │
└──────────────────┬──────────────────────────────────┘
                   │
                   │ REST API
                   ▼
┌─────────────────────────────────────────────────────┐
│         FastAPI Backend                              │
│                                                      │
│  ┌──────────────────────────────────────────┐       │
│  │ API Layer (Endpoints)                    │       │
│  │ - Auth endpoints                         │       │
│  │ - Opportunity endpoints                  │       │
│  │ - Recommendation endpoints               │       │
│  │ - Analytics endpoints                    │       │
│  │ - GIS endpoints                          │       │
│  └──────────────────────────────────────────┘       │
│                    │                                 │
│  ┌────────────────▼───────────────────────┐        │
│  │ Service Layer (Business Logic)         │        │
│  │ - OpportunityService                   │        │
│  │ - UserService                          │        │
│  │ - RecommendationService                │        │
│  │ - AnalyticsService                     │        │
│  └──────────────────────────────────────────┘       │
│                    │                                 │
│  ┌────────────────▼───────────────────────┐        │
│  │ Repository Layer (Data Access)         │        │
│  │ - OpportunityRepository                │        │
│  │ - UserRepository                       │        │
│  │ - RecommendationRepository             │        │
│  └──────────────────────────────────────────┘       │
│                    │                                 │
│  ┌────────────────▼───────────────────────┐        │
│  │ ORM Layer (SQLAlchemy)                 │        │
│  │ - Models                               │        │
│  │ - Schemas                              │        │
│  └──────────────────────────────────────────┘       │
└──────────────────┬──────────────────────────────────┘
                   │
                   │ SQL
                   ▼
┌─────────────────────────────────────────────────────┐
│       PostgreSQL + PostGIS Database                 │
│                                                      │
│  ┌──────────────────────────────────────────┐       │
│  │ Core Tables                              │       │
│  │ - users                                  │       │
│  │ - user_profiles                          │       │
│  │ - opportunities (with geometry)          │       │
│  │ - saved_opportunities                    │       │
│  │ - recommendations                        │       │
│  │ - analytics_snapshots                    │       │
│  └──────────────────────────────────────────┘       │
│                                                      │
│  ┌──────────────────────────────────────────┐       │
│  │ PostGIS Extensions                       │       │
│  │ - Spatial indexing                       │       │
│  │ - Geometry operations                    │       │
│  │ - Distance queries                       │       │
│  └──────────────────────────────────────────┘       │
└─────────────────────────────────────────────────────┘
```

## Component Architecture

### Frontend Architecture

**src/pages/** - Page components
- LoginPage, RegisterPage
- DashboardPage
- MapPage
- OpportunitiesPage
- RecommendationsPage
- AnalyticsPage
- ProfilePage

**src/components/** - Reusable UI components
- Navbar
- Sidebar
- OpportunityCard
- RecommendationCard

**src/layouts/** - Layout wrapper components
- MainLayout
- AuthLayout

**src/services/** - API and utility services
- api.ts - Axios client and API endpoints
- store.ts - Zustand state management
- mapService.ts - Leaflet utilities

**src/hooks/** - Custom React hooks
- useApi.ts - React Query hooks

**src/types/** - TypeScript type definitions

### Backend Architecture

**app/api/v1/endpoints/** - API route handlers
- auth.py - Authentication endpoints
- opportunities.py - Opportunity endpoints
- users.py - User endpoints
- recommendations.py - Recommendation endpoints
- analytics.py - Analytics endpoints
- gis.py - GIS/Map endpoints

**app/services/** - Business logic layer
- OpportunityService
- UserService
- SavedOpportunityService
- RecommendationService

**app/repositories/** - Data access layer
- OpportunityRepository
- UserRepository
- SavedOpportunityRepository
- RecommendationRepository

**app/models/** - SQLAlchemy ORM models
- User
- UserProfile
- Opportunity
- SavedOpportunity
- Recommendation
- AnalyticsSnapshot

**app/schemas/** - Pydantic request/response schemas

**app/core/** - Configuration and utilities
- config.py - Settings management
- security.py - JWT and password utilities

## Data Models

### User Model
```
User {
  id: int
  username: string (unique)
  email: string (unique)
  hashed_password: string
  full_name: string?
  profile_picture: string?
  bio: string?
  is_active: boolean
  is_admin: boolean
  created_at: datetime
  updated_at: datetime
}
```

### User Profile Model
```
UserProfile {
  id: int
  user_id: int (FK)
  education_level: string
  preferred_sectors: string
  skills: string
  interests: string
  preferred_region: string
  preferred_distance_radius: int
  updated_at: datetime
}
```

### Opportunity Model
```
Opportunity {
  id: int
  title: string
  description: text
  category: string (enum)
  region: string
  city: string
  address: string?
  latitude: float
  longitude: float
  location: geometry (PostGIS POINT)
  contact_email: string?
  contact_phone: string?
  contact_name: string?
  start_date: datetime?
  end_date: datetime?
  required_skills: string?
  organization: string?
  salary_range: string?
  is_active: boolean
  created_at: datetime
  updated_at: datetime
}
```

### Recommendation Model
```
Recommendation {
  id: int
  user_id: int (FK)
  opportunity_id: int (FK)
  match_score: float (0-100)
  skill_match: float
  interest_match: float
  location_match: float
  education_match: float
  recommendation_reason: text
  created_at: datetime
}
```

## Spatial Features (PostGIS)

### Key Spatial Queries

1. **Find opportunities within radius**
```sql
SELECT * FROM opportunities
WHERE ST_DWithin(location, ST_GeomFromText('POINT(lat lng)', 4326), distance_m)
```

2. **Calculate distance between points**
```sql
SELECT id, ST_Distance(location, ST_GeomFromText('POINT(lat lng)', 4326)) as distance
FROM opportunities
ORDER BY distance
```

3. **Find opportunities in polygon (region)**
```sql
SELECT * FROM opportunities
WHERE ST_Intersects(location, region_geometry)
```

## API Design Principles

1. **RESTful**: Following REST conventions
2. **Versioning**: `/api/v1/` path prefix
3. **Authentication**: JWT tokens in Authorization header
4. **Pagination**: Skip/limit pattern
5. **Filtering**: Query parameters for filtering
6. **Consistency**: Uniform response format

## Security Features

1. **Authentication**
   - JWT tokens with expiration
   - Password hashing with bcrypt

2. **Authorization**
   - Role-based access control (Admin/User/Guest)
   - User data isolation

3. **Input Validation**
   - Pydantic schemas
   - SQLAlchemy ORM parameterization

4. **API Security**
   - CORS middleware
   - Rate limiting (when added)

## Data Flow

### User Registration Flow
1. User submits registration form
2. Frontend validates input
3. Frontend sends POST /auth/register
4. Backend creates user with hashed password
5. Backend creates user profile
6. Backend returns JWT token
7. Frontend stores token in localStorage
8. Frontend redirects to dashboard

### Opportunity Search Flow
1. User selects filters on map/opportunities page
2. Frontend sends GET /opportunities with filters
3. Backend queries database with filters
4. Backend returns paginated results
5. Frontend displays opportunities on map/cards

### Recommendation Generation Flow
1. User navigates to recommendations page
2. Frontend sends GET /recommendations
3. Backend retrieves user profile
4. Backend retrieves all active opportunities
5. Backend calculates match score for each opportunity
6. Backend sorts by score and returns top 10
7. Frontend displays recommendations

## Technology Stack Rationale

### Frontend
- **React**: Industry standard, large community
- **Vite**: Fast development, modern bundler
- **Leaflet**: Lightweight, GIS-focused mapping
- **Tailwind CSS**: Rapid UI development
- **React Query**: Efficient data fetching and caching
- **Zustand**: Simple state management

### Backend
- **FastAPI**: Modern, async, auto-generated docs
- **SQLAlchemy**: Powerful ORM with spatial support
- **PostgreSQL**: Robust relational database
- **PostGIS**: Spatial database extension

### Database
- **PostgreSQL**: Enterprise-grade relational database
- **PostGIS**: Spatial indexing and queries
- **SRID 4326**: WGS84 (standard GPS coordinates)

## Scalability Considerations

1. **Database**: Spatial indexing on location column
2. **API**: Stateless, horizontally scalable
3. **Caching**: React Query client-side caching
4. **Frontend**: CDN-compatible static assets
5. **Pagination**: Efficient data retrieval

## Future Enhancements

1. Machine learning recommendations
2. Real-time notifications
3. Advanced GIS features (heatmaps, clustering)
4. Mobile application
5. Internationalization (French, other languages)
6. Advanced analytics
7. Video tutorials
8. Job application tracking
