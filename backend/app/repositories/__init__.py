"""Repository layer for data access."""
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func, desc
from geoalchemy2.functions import ST_DWithin, ST_GeomFromText
from app.models import Opportunity, User, SavedOpportunity, Recommendation
from app.schemas import OpportunityFilter


class OpportunityRepository:
    """Opportunity data access repository."""
    
    @staticmethod
    def get_all(db: Session, filter_params: OpportunityFilter):
        """Get all opportunities with filtering."""
        query = db.query(Opportunity).filter(Opportunity.is_active == True)
        
        if filter_params.category:
            query = query.filter(Opportunity.category == filter_params.category)
        
        if filter_params.region:
            query = query.filter(Opportunity.region == filter_params.region)
        
        if filter_params.city:
            query = query.filter(Opportunity.city == filter_params.city)
        
        if filter_params.keyword:
            keyword = f"%{filter_params.keyword}%"
            query = query.filter(
                or_(
                    Opportunity.title.ilike(keyword),
                    Opportunity.description.ilike(keyword),
                    Opportunity.organization.ilike(keyword)
                )
            )
        
        if filter_params.latitude is not None and filter_params.longitude is not None:
            if filter_params.radius_km:
                # PostGIS spatial query: find opportunities within radius
                point = f"POINT({filter_params.longitude} {filter_params.latitude})"
                distance_m = filter_params.radius_km * 1000  # Convert to meters
                query = query.filter(
                    ST_DWithin(
                        Opportunity.location,
                        ST_GeomFromText(point, 4326),
                        distance_m
                    )
                )
        
        # Pagination
        total = query.count()
        opportunities = query.offset(filter_params.skip).limit(filter_params.limit).all()
        
        return opportunities, total
    
    @staticmethod
    def get_by_id(db: Session, opportunity_id: int):
        """Get opportunity by ID."""
        return db.query(Opportunity).filter(Opportunity.id == opportunity_id).first()
    
    @staticmethod
    def create(db: Session, opportunity_data):
        """Create new opportunity."""
        from geoalchemy2 import Geometry
        from shapely.geometry import Point
        
        opportunity = Opportunity(**opportunity_data)
        # Create geometry point
        opportunity.location = f"POINT({opportunity.longitude} {opportunity.latitude})"
        
        db.add(opportunity)
        db.commit()
        db.refresh(opportunity)
        return opportunity
    
    @staticmethod
    def update(db: Session, opportunity_id: int, opportunity_data):
        """Update opportunity."""
        opportunity = db.query(Opportunity).filter(Opportunity.id == opportunity_id).first()
        if not opportunity:
            return None
        
        for key, value in opportunity_data.items():
            if value is not None:
                setattr(opportunity, key, value)
        
        db.commit()
        db.refresh(opportunity)
        return opportunity
    
    @staticmethod
    def delete(db: Session, opportunity_id: int):
        """Delete opportunity."""
        opportunity = db.query(Opportunity).filter(Opportunity.id == opportunity_id).first()
        if opportunity:
            db.delete(opportunity)
            db.commit()
        return opportunity
    
    @staticmethod
    def get_stats(db: Session):
        """Get opportunity statistics."""
        total = db.query(func.count(Opportunity.id)).scalar()
        
        by_region = db.query(
            Opportunity.region,
            func.count(Opportunity.id).label('count')
        ).filter(Opportunity.is_active == True).group_by(Opportunity.region).all()
        
        by_category = db.query(
            Opportunity.category,
            func.count(Opportunity.id).label('count')
        ).filter(Opportunity.is_active == True).group_by(Opportunity.category).all()
        
        return {
            'total': total,
            'by_region': by_region,
            'by_category': by_category
        }


class UserRepository:
    """User data access repository."""
    
    @staticmethod
    def get_by_id(db: Session, user_id: int):
        """Get user by ID."""
        return db.query(User).filter(User.id == user_id).first()
    
    @staticmethod
    def get_by_username(db: Session, username: str):
        """Get user by username."""
        return db.query(User).filter(User.username == username).first()
    
    @staticmethod
    def get_by_email(db: Session, email: str):
        """Get user by email."""
        return db.query(User).filter(User.email == email).first()
    
    @staticmethod
    def create(db: Session, user_data):
        """Create new user."""
        user = User(**user_data)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user


class SavedOpportunityRepository:
    """Saved opportunity data access repository."""
    
    @staticmethod
    def save(db: Session, user_id: int, opportunity_id: int):
        """Save an opportunity."""
        existing = db.query(SavedOpportunity).filter(
            and_(
                SavedOpportunity.user_id == user_id,
                SavedOpportunity.opportunity_id == opportunity_id
            )
        ).first()
        
        if existing:
            return existing
        
        saved = SavedOpportunity(user_id=user_id, opportunity_id=opportunity_id)
        db.add(saved)
        db.commit()
        db.refresh(saved)
        return saved
    
    @staticmethod
    def unsave(db: Session, user_id: int, opportunity_id: int):
        """Unsave an opportunity."""
        saved = db.query(SavedOpportunity).filter(
            and_(
                SavedOpportunity.user_id == user_id,
                SavedOpportunity.opportunity_id == opportunity_id
            )
        ).first()
        
        if saved:
            db.delete(saved)
            db.commit()
        return saved
    
    @staticmethod
    def get_user_saved(db: Session, user_id: int, skip: int = 0, limit: int = 20):
        """Get user's saved opportunities."""
        saved = db.query(SavedOpportunity).filter(
            SavedOpportunity.user_id == user_id
        ).offset(skip).limit(limit).all()
        
        total = db.query(func.count(SavedOpportunity.id)).filter(
            SavedOpportunity.user_id == user_id
        ).scalar()
        
        return saved, total


class RecommendationRepository:
    """Recommendation data access repository."""
    
    @staticmethod
    def get_user_recommendations(db: Session, user_id: int, limit: int = 10):
        """Get user recommendations."""
        recommendations = db.query(Recommendation).filter(
            Recommendation.user_id == user_id
        ).order_by(desc(Recommendation.match_score)).limit(limit).all()
        
        return recommendations
    
    @staticmethod
    def create_or_update_recommendation(db: Session, recommendation_data):
        """Create or update a recommendation."""
        existing = db.query(Recommendation).filter(
            and_(
                Recommendation.user_id == recommendation_data['user_id'],
                Recommendation.opportunity_id == recommendation_data['opportunity_id']
            )
        ).first()
        
        if existing:
            for key, value in recommendation_data.items():
                setattr(existing, key, value)
            db.commit()
            db.refresh(existing)
            return existing
        
        recommendation = Recommendation(**recommendation_data)
        db.add(recommendation)
        db.commit()
        db.refresh(recommendation)
        return recommendation
