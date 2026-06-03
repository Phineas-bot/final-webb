"""Service layer for business logic."""
from typing import Optional, List, Dict
from sqlalchemy.orm import Session
from app.models import Opportunity, User, SavedOpportunity, Recommendation, UserProfile
from app.schemas import (
    OpportunityCreate, OpportunityUpdate, OpportunityFilter,
    UserCreate, UserUpdate, RecommendationResponse
)
from app.repositories import (
    OpportunityRepository, UserRepository, SavedOpportunityRepository,
    RecommendationRepository
)
from app.core.security import get_password_hash, verify_password


class OpportunityService:
    """Service for opportunity operations."""
    
    @staticmethod
    def get_opportunities(db: Session, filter_params: OpportunityFilter):
        """Get opportunities with filtering."""
        opportunities, total = OpportunityRepository.get_all(db, filter_params)
        return opportunities, total
    
    @staticmethod
    def get_opportunity(db: Session, opportunity_id: int):
        """Get single opportunity."""
        return OpportunityRepository.get_by_id(db, opportunity_id)
    
    @staticmethod
    def create_opportunity(db: Session, opportunity_data: OpportunityCreate):
        """Create new opportunity."""
        opp_dict = opportunity_data.model_dump()
        return OpportunityRepository.create(db, opp_dict)
    
    @staticmethod
    def update_opportunity(db: Session, opportunity_id: int, opportunity_data: OpportunityUpdate):
        """Update opportunity."""
        opp_dict = opportunity_data.model_dump(exclude_unset=True)
        return OpportunityRepository.update(db, opportunity_id, opp_dict)
    
    @staticmethod
    def delete_opportunity(db: Session, opportunity_id: int):
        """Delete opportunity."""
        return OpportunityRepository.delete(db, opportunity_id)
    
    @staticmethod
    def get_nearby_opportunities(db: Session, latitude: float, longitude: float, radius_km: int):
        """Get opportunities within radius."""
        filter_params = OpportunityFilter(
            latitude=latitude,
            longitude=longitude,
            radius_km=radius_km,
            limit=100
        )
        return OpportunityService.get_opportunities(db, filter_params)
    
    @staticmethod
    def get_statistics(db: Session):
        """Get opportunity statistics."""
        return OpportunityRepository.get_stats(db)


class UserService:
    """Service for user operations."""
    
    @staticmethod
    def create_user(db: Session, user_data: UserCreate):
        """Create new user."""
        # Check if user exists
        existing_user = UserRepository.get_by_email(db, user_data.email)
        if existing_user:
            raise ValueError("Email already registered")
        
        existing_username = UserRepository.get_by_username(db, user_data.username)
        if existing_username:
            raise ValueError("Username already taken")
        
        # Hash password
        hashed_password = get_password_hash(user_data.password)
        
        user_dict = user_data.model_dump(exclude={'password'})
        user_dict['hashed_password'] = hashed_password
        
        return UserRepository.create(db, user_dict)
    
    @staticmethod
    def authenticate_user(db: Session, username: str, password: str):
        """Authenticate user."""
        user = UserRepository.get_by_username(db, username)
        if not user:
            return None
        
        if not verify_password(password, user.hashed_password):
            return None
        
        return user
    
    @staticmethod
    def get_user(db: Session, user_id: int):
        """Get user by ID."""
        return UserRepository.get_by_id(db, user_id)
    
    @staticmethod
    def update_user(db: Session, user_id: int, user_data: UserUpdate):
        """Update user."""
        user = UserRepository.get_by_id(db, user_id)
        if not user:
            return None
        
        for key, value in user_data.model_dump(exclude_unset=True).items():
            setattr(user, key, value)
        
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def get_user_profile(db: Session, user_id: int):
        """Get user profile."""
        return db.query(UserProfile).filter(UserProfile.user_id == user_id).first()
    
    @staticmethod
    def update_user_profile(db: Session, user_id: int, profile_data: Dict):
        """Update user profile."""
        profile = UserService.get_user_profile(db, user_id)
        
        if not profile:
            profile = UserProfile(user_id=user_id, **profile_data)
            db.add(profile)
        else:
            for key, value in profile_data.items():
                if value is not None:
                    setattr(profile, key, value)
        
        db.commit()
        db.refresh(profile)
        return profile


class SavedOpportunityService:
    """Service for saved opportunities."""
    
    @staticmethod
    def save_opportunity(db: Session, user_id: int, opportunity_id: int):
        """Save opportunity."""
        return SavedOpportunityRepository.save(db, user_id, opportunity_id)
    
    @staticmethod
    def unsave_opportunity(db: Session, user_id: int, opportunity_id: int):
        """Unsave opportunity."""
        return SavedOpportunityRepository.unsave(db, user_id, opportunity_id)
    
    @staticmethod
    def get_user_saved_opportunities(db: Session, user_id: int, skip: int = 0, limit: int = 20):
        """Get user's saved opportunities."""
        saved, total = SavedOpportunityRepository.get_user_saved(db, user_id, skip, limit)
        return saved, total


class RecommendationService:
    """Service for recommendations."""
    
    @staticmethod
    def calculate_match_score(opportunity: Opportunity, user_profile: UserProfile) -> Dict:
        """Calculate match score for opportunity-user pair."""
        
        skill_match = 0
        interest_match = 0
        location_match = 0
        education_match = 0
        
        # Skill Match (40%)
        if user_profile and user_profile.skills and opportunity.required_skills:
            user_skills = set(s.strip().lower() for s in user_profile.skills.split(','))
            opp_skills = set(s.strip().lower() for s in opportunity.required_skills.split(','))
            if user_skills and opp_skills:
                matching_skills = user_skills.intersection(opp_skills)
                skill_match = (len(matching_skills) / len(opp_skills)) * 100 if opp_skills else 0
        
        # Interest Match (25%)
        if user_profile and user_profile.interests:
            user_interests = set(s.strip().lower() for s in user_profile.interests.split(','))
            category = opportunity.category.lower()
            if category in user_interests:
                interest_match = 100
            elif category.replace('_', ' ') in ' '.join(user_interests):
                interest_match = 100
        
        # Location Match (25%)
        if user_profile and user_profile.preferred_region:
            if user_profile.preferred_region.lower() == opportunity.region.lower():
                location_match = 100
        
        # Education Match (10%)
        if user_profile and user_profile.education_level:
            education_match = 50  # Default partial match
        
        # Calculate weighted score
        match_score = (
            (skill_match * 0.40) +
            (interest_match * 0.25) +
            (location_match * 0.25) +
            (education_match * 0.10)
        )
        
        return {
            'skill_match': skill_match,
            'interest_match': interest_match,
            'location_match': location_match,
            'education_match': education_match,
            'match_score': min(100, max(0, match_score))
        }
    
    @staticmethod
    def generate_recommendation_reason(match_data: Dict) -> str:
        """Generate human-readable recommendation reason."""
        reasons = []
        
        if match_data['skill_match'] > 50:
            reasons.append("✓ Matches your skills")
        
        if match_data['interest_match'] > 50:
            reasons.append("✓ Matches your interests")
        
        if match_data['location_match'] > 50:
            reasons.append("✓ Located in your preferred region")
        
        if match_data['education_match'] > 50:
            reasons.append("✓ Fits your education level")
        
        return "\n".join(reasons) if reasons else "Potential match for your profile"
    
    @staticmethod
    def get_user_recommendations(db: Session, user_id: int, limit: int = 10):
        """Get personalized recommendations for user."""
        user = UserRepository.get_by_id(db, user_id)
        if not user:
            return []
        
        user_profile = UserService.get_user_profile(db, user_id)
        
        # Get all active opportunities
        all_opportunities = db.query(Opportunity).filter(
            Opportunity.is_active == True
        ).all()
        
        recommendations = []
        
        for opportunity in all_opportunities:
            match_data = RecommendationService.calculate_match_score(opportunity, user_profile)
            
            # Only include if match score is above threshold
            if match_data['match_score'] >= 30:
                recommendation_reason = RecommendationService.generate_recommendation_reason(match_data)
                
                recommendation = RecommendationRepository.create_or_update_recommendation(
                    db,
                    {
                        'user_id': user_id,
                        'opportunity_id': opportunity.id,
                        'match_score': match_data['match_score'],
                        'skill_match': match_data['skill_match'],
                        'interest_match': match_data['interest_match'],
                        'location_match': match_data['location_match'],
                        'education_match': match_data['education_match'],
                        'recommendation_reason': recommendation_reason
                    }
                )
                recommendations.append(recommendation)
        
        # Sort by match score and limit
        recommendations.sort(key=lambda x: x.match_score, reverse=True)
        return recommendations[:limit]
