"""Pydantic schemas for request/response validation."""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, EmailStr, Field


# ============ User Schemas ============

class UserBase(BaseModel):
    """Base user schema."""
    username: str = Field(..., min_length=3, max_length=255)
    email: EmailStr
    full_name: Optional[str] = None
    bio: Optional[str] = None


class UserCreate(UserBase):
    """User creation schema."""
    password: str = Field(..., min_length=8)


class UserUpdate(BaseModel):
    """User update schema."""
    full_name: Optional[str] = None
    bio: Optional[str] = None
    profile_picture: Optional[str] = None


class UserProfile(BaseModel):
    """User profile schema."""
    education_level: Optional[str] = None
    preferred_sectors: Optional[str] = None
    skills: Optional[str] = None
    interests: Optional[str] = None
    preferred_region: Optional[str] = None
    preferred_distance_radius: int = 50


class UserResponse(UserBase):
    """User response schema."""
    id: int
    is_active: bool
    is_admin: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============ Opportunity Schemas ============

class OpportunityBase(BaseModel):
    """Base opportunity schema."""
    title: str = Field(..., max_length=255)
    description: str
    category: str = Field(..., description="employment, training, entrepreneurship, agriculture, public_project")
    region: str
    city: str
    address: Optional[str] = None
    latitude: float
    longitude: float
    contact_email: Optional[str] = None
    contact_phone: Optional[str] = None
    contact_name: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    required_skills: Optional[str] = None
    organization: Optional[str] = None
    salary_range: Optional[str] = None


class OpportunityCreate(OpportunityBase):
    """Opportunity creation schema."""
    pass


class OpportunityUpdate(BaseModel):
    """Opportunity update schema."""
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    region: Optional[str] = None
    city: Optional[str] = None
    address: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    contact_email: Optional[str] = None
    contact_phone: Optional[str] = None
    contact_name: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    required_skills: Optional[str] = None
    organization: Optional[str] = None
    salary_range: Optional[str] = None
    is_active: Optional[bool] = None


class OpportunityResponse(OpportunityBase):
    """Opportunity response schema."""
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============ Recommendation Schemas ============

class RecommendationReason(BaseModel):
    """Recommendation reason details."""
    skill_match: bool
    interest_match: bool
    location_match: bool
    education_match: bool


class RecommendationResponse(BaseModel):
    """Recommendation response schema."""
    id: int
    opportunity_id: int
    match_score: float = Field(..., ge=0, le=100)
    skill_match: float
    interest_match: float
    location_match: float
    education_match: float
    recommendation_reason: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class RecommendationDetail(RecommendationResponse):
    """Recommendation with opportunity details."""
    opportunity: OpportunityResponse


# ============ Saved Opportunity Schemas ============

class SavedOpportunityResponse(BaseModel):
    """Saved opportunity response schema."""
    id: int
    opportunity_id: int
    saved_at: datetime
    opportunity: OpportunityResponse
    
    class Config:
        from_attributes = True


# ============ Search & Filter Schemas ============

class OpportunityFilter(BaseModel):
    """Opportunity filter parameters."""
    category: Optional[str] = None
    region: Optional[str] = None
    city: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    radius_km: Optional[int] = Field(None, ge=1, le=500)
    keyword: Optional[str] = None
    skip: int = Field(0, ge=0)
    limit: int = Field(20, ge=1, le=100)


# ============ Analytics Schemas ============

class RegionStats(BaseModel):
    """Region statistics."""
    region: str
    count: int


class CategoryStats(BaseModel):
    """Category statistics."""
    category: str
    count: int


class AnalyticsResponse(BaseModel):
    """Analytics response schema."""
    total_opportunities: int
    total_users: int
    opportunities_by_region: List[RegionStats]
    opportunities_by_category: List[CategoryStats]
    date: datetime
    
    class Config:
        from_attributes = True


# ============ Auth Schemas ============

class TokenResponse(BaseModel):
    """Token response schema."""
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


class LoginRequest(BaseModel):
    """Login request schema."""
    username: str
    password: str
