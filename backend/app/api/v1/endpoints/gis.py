"""GIS/Map endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.services import OpportunityService
from app.schemas import OpportunityFilter

router = APIRouter(prefix="/gis", tags=["gis"])


@router.get("/heatmap", response_model=dict)
async def get_heatmap_data(
    category: str = Query(None),
    region: str = Query(None),
    db: Session = Depends(get_db)
):
    """Get heatmap data for visualization."""
    filter_params = OpportunityFilter(
        category=category,
        region=region,
        limit=1000
    )
    
    opportunities, total = OpportunityService.get_opportunities(db, filter_params)
    
    heatmap_points = [
        {
            "lat": opp.latitude,
            "lng": opp.longitude,
            "intensity": 1,
            "category": opp.category
        }
        for opp in opportunities
    ]
    
    return {
        "points": heatmap_points,
        "total": len(heatmap_points)
    }


@router.get("/clusters", response_model=dict)
async def get_clusters(
    zoom_level: int = Query(10, ge=1, le=20),
    category: str = Query(None),
    db: Session = Depends(get_db)
):
    """Get clustered opportunities for map display."""
    filter_params = OpportunityFilter(
        category=category,
        limit=1000
    )
    
    opportunities, total = OpportunityService.get_opportunities(db, filter_params)
    
    clusters = [
        {
            "id": opp.id,
            "lat": opp.latitude,
            "lng": opp.longitude,
            "title": opp.title,
            "category": opp.category,
            "count": 1
        }
        for opp in opportunities
    ]
    
    return {
        "clusters": clusters,
        "total": len(clusters),
        "zoom_level": zoom_level
    }


@router.get("/regions-geojson", response_model=dict)
async def get_regions_geojson():
    """Get Cameroon regions as GeoJSON."""
    # This would normally be loaded from a GeoJSON file
    # For now, returning a minimal structure
    return {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {"name": region},
                "geometry": {"type": "Polygon", "coordinates": []}
            }
            for region in [
                "Adamawa", "Centre", "East", "Far North", "Littoral",
                "North", "Northwest", "West", "South", "Southwest"
            ]
        ]
    }
