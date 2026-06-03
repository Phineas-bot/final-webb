"""Recommendations endpoints."""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.services import RecommendationService
from app.schemas import RecommendationDetail
from app.api.v1.endpoints.auth import get_current_user
from app.models import User

router = APIRouter(prefix="/recommendations", tags=["recommendations"])


@router.get("", response_model=dict)
async def get_recommendations(
    limit: int = Query(10, ge=1, le=50),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get personalized recommendations for user."""
    recommendations = RecommendationService.get_user_recommendations(
        db, current_user.id, limit
    )
    return {
        "data": recommendations,
        "total": len(recommendations),
        "user_id": current_user.id
    }
