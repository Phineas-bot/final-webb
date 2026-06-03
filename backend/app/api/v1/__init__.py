"""API v1 router."""
from fastapi import APIRouter
from app.api.v1.endpoints import auth, opportunities, users, recommendations, analytics, gis

router = APIRouter(prefix="/api/v1")

# Include endpoint routers
router.include_router(auth.router)
router.include_router(opportunities.router)
router.include_router(users.router)
router.include_router(recommendations.router)
router.include_router(analytics.router)
router.include_router(gis.router)
