"""Analytics endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.services import OpportunityService
from app.schemas import AnalyticsResponse
from app.api.v1.endpoints.auth import get_current_user
from app.models import User
from datetime import datetime

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/summary", response_model=dict)
async def get_analytics_summary(db: Session = Depends(get_db)):
    """Get analytics summary."""
    stats = OpportunityService.get_statistics(db)
    
    by_region = [{"region": region, "count": count} for region, count in stats['by_region']]
    by_category = [{"category": category, "count": count} for category, count in stats['by_category']]
    
    return {
        "total_opportunities": stats['total'],
        "opportunities_by_region": by_region,
        "opportunities_by_category": by_category,
        "date": datetime.utcnow()
    }


@router.get("/regions", response_model=dict)
async def get_region_statistics(db: Session = Depends(get_db)):
    """Get statistics by region."""
    stats = OpportunityService.get_statistics(db)
    
    by_region = [{"region": region, "count": count} for region, count in stats['by_region']]
    
    return {
        "data": by_region,
        "total": stats['total']
    }


@router.get("/categories", response_model=dict)
async def get_category_statistics(db: Session = Depends(get_db)):
    """Get statistics by category."""
    stats = OpportunityService.get_statistics(db)
    
    by_category = [{"category": category, "count": count} for category, count in stats['by_category']]
    
    return {
        "data": by_category,
        "total": stats['total']
    }
