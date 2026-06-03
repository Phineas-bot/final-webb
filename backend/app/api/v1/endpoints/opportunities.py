"""Opportunities endpoints."""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.services import OpportunityService, SavedOpportunityService
from app.schemas import (
    OpportunityCreate, OpportunityUpdate, OpportunityResponse,
    OpportunityFilter, SavedOpportunityResponse
)
from app.api.v1.endpoints.auth import get_current_user
from app.models import User

router = APIRouter(prefix="/opportunities", tags=["opportunities"])


@router.get("", response_model=dict)
async def list_opportunities(
    category: str = Query(None),
    region: str = Query(None),
    city: str = Query(None),
    keyword: str = Query(None),
    latitude: float = Query(None),
    longitude: float = Query(None),
    radius_km: int = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get opportunities with filtering."""
    filter_params = OpportunityFilter(
        category=category,
        region=region,
        city=city,
        keyword=keyword,
        latitude=latitude,
        longitude=longitude,
        radius_km=radius_km,
        skip=skip,
        limit=limit
    )
    
    opportunities, total = OpportunityService.get_opportunities(db, filter_params)
    return {
        "data": opportunities,
        "total": total,
        "skip": skip,
        "limit": limit
    }


@router.get("/{opportunity_id}", response_model=OpportunityResponse)
async def get_opportunity(opportunity_id: int, db: Session = Depends(get_db)):
    """Get single opportunity."""
    opportunity = OpportunityService.get_opportunity(db, opportunity_id)
    if not opportunity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Opportunity not found"
        )
    return opportunity


@router.post("", response_model=OpportunityResponse)
async def create_opportunity(
    opportunity_data: OpportunityCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create new opportunity (admin only)."""
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only administrators can create opportunities"
        )
    
    return OpportunityService.create_opportunity(db, opportunity_data)


@router.put("/{opportunity_id}", response_model=OpportunityResponse)
async def update_opportunity(
    opportunity_id: int,
    opportunity_data: OpportunityUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update opportunity (admin only)."""
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only administrators can update opportunities"
        )
    
    opportunity = OpportunityService.update_opportunity(db, opportunity_id, opportunity_data)
    if not opportunity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Opportunity not found"
        )
    return opportunity


@router.delete("/{opportunity_id}")
async def delete_opportunity(
    opportunity_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete opportunity (admin only)."""
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only administrators can delete opportunities"
        )
    
    opportunity = OpportunityService.delete_opportunity(db, opportunity_id)
    if not opportunity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Opportunity not found"
        )
    return {"message": "Opportunity deleted"}


@router.get("/nearby", response_model=dict)
async def get_nearby_opportunities(
    latitude: float = Query(...),
    longitude: float = Query(...),
    radius_km: int = Query(50, ge=1, le=500),
    db: Session = Depends(get_db)
):
    """Get opportunities within radius."""
    opportunities, total = OpportunityService.get_nearby_opportunities(
        db, latitude, longitude, radius_km
    )
    return {
        "data": opportunities,
        "total": total,
        "center": {"latitude": latitude, "longitude": longitude},
        "radius_km": radius_km
    }


@router.post("/saved/{opportunity_id}")
async def save_opportunity(
    opportunity_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Save opportunity."""
    opportunity = OpportunityService.get_opportunity(db, opportunity_id)
    if not opportunity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Opportunity not found"
        )
    
    SavedOpportunityService.save_opportunity(db, current_user.id, opportunity_id)
    return {"message": "Opportunity saved"}


@router.delete("/saved/{opportunity_id}")
async def unsave_opportunity(
    opportunity_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Unsave opportunity."""
    SavedOpportunityService.unsave_opportunity(db, current_user.id, opportunity_id)
    return {"message": "Opportunity unsaved"}


@router.get("/saved/", response_model=dict)
async def get_saved_opportunities(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's saved opportunities."""
    saved, total = SavedOpportunityService.get_user_saved_opportunities(
        db, current_user.id, skip, limit
    )
    return {
        "data": saved,
        "total": total,
        "skip": skip,
        "limit": limit
    }
