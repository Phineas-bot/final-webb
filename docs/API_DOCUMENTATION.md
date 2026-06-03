# YouthConnex GIS - API Documentation

Base URL: `http://localhost:8000/api/v1`

## Authentication Endpoints

### Register User
- **POST** `/auth/register`
- Request body:
  ```json
  {
    "username": "user123",
    "email": "user@example.com",
    "password": "securepassword"
  }
  ```
- Response: User object + access token

### Login
- **POST** `/auth/login`
- Request body:
  ```json
  {
    "username": "user123",
    "password": "securepassword"
  }
  ```
- Response: User object + access token

## Opportunities Endpoints

### List Opportunities
- **GET** `/opportunities`
- Query Parameters:
  - `category` - Filter by category
  - `region` - Filter by region
  - `city` - Filter by city
  - `keyword` - Search keyword
  - `latitude` - For spatial search
  - `longitude` - For spatial search
  - `radius_km` - Search radius in kilometers
  - `skip` - Pagination offset
  - `limit` - Results limit (max 100)

### Get Opportunity Details
- **GET** `/opportunities/{id}`

### Get Nearby Opportunities
- **GET** `/opportunities/nearby`
- Query Parameters:
  - `latitude` **(required)**
  - `longitude` **(required)**
  - `radius_km` - Default: 50

### Save Opportunity
- **POST** `/opportunities/saved/{id}`
- Requires authentication

### Get Saved Opportunities
- **GET** `/opportunities/saved/`
- Requires authentication

## Recommendations Endpoints

### Get Personalized Recommendations
- **GET** `/recommendations`
- Query Parameters:
  - `limit` - Max results (default: 10)
- Requires authentication

## Analytics Endpoints

### Get Analytics Summary
- **GET** `/analytics/summary`

### Get Region Statistics
- **GET** `/analytics/regions`

### Get Category Statistics
- **GET** `/analytics/categories`

## GIS Endpoints

### Get Heatmap Data
- **GET** `/gis/heatmap`
- Query Parameters:
  - `category` - Optional filter
  - `region` - Optional filter

### Get Clusters
- **GET** `/gis/clusters`
- Query Parameters:
  - `zoom_level` - Map zoom level
  - `category` - Optional filter

### Get Regions GeoJSON
- **GET** `/gis/regions-geojson`

## Users Endpoints

### Get Current User
- **GET** `/users/me`
- Requires authentication

### Update Current User
- **PUT** `/users/me`
- Requires authentication

### Get User Profile
- **GET** `/users/profile`
- Requires authentication

### Update User Profile
- **PUT** `/users/profile`
- Requires authentication
- Request body:
  ```json
  {
    "education_level": "Bachelor",
    "preferred_sectors": "employment, technology",
    "skills": "Python, JavaScript",
    "interests": "employment, training",
    "preferred_region": "Centre",
    "preferred_distance_radius": 50
  }
  ```

## Response Format

All responses follow this format:

### Success Response
```json
{
  "data": [...],
  "total": 100,
  "message": "Success message"
}
```

### Error Response
```json
{
  "detail": "Error message"
}
```

## Authentication

Include the access token in the Authorization header:

```
Authorization: Bearer {access_token}
```

## Categories

- `employment` - Job opportunities
- `training` - Training centers
- `entrepreneurship` - Business hubs
- `agriculture` - Agricultural cooperatives
- `public_project` - Public development projects

## Regions

Cameroon regions:
- Adamawa
- Centre
- East
- Far North
- Littoral
- North
- Northwest
- West
- South
- Southwest
