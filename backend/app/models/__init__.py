"""Database models for YouthConnex GIS."""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Text, Enum, ForeignKey
from sqlalchemy.orm import relationship
from geoalchemy2 import Geometry
from app.database.session import Base
import enum


class User(Base):
    """User model."""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(255), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=True)
    profile_picture = Column(String(500), nullable=True)
    bio = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    saved_opportunities = relationship("SavedOpportunity", back_populates="user", cascade="all, delete-orphan")
    recommendations = relationship("Recommendation", back_populates="user", cascade="all, delete-orphan")


class UserProfile(Base):
    """User profile model for personalization."""
    __tablename__ = "user_profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    education_level = Column(String(100), nullable=True)
    preferred_sectors = Column(String(500), nullable=True)  # comma-separated
    skills = Column(String(1000), nullable=True)  # comma-separated
    interests = Column(String(1000), nullable=True)  # comma-separated
    preferred_region = Column(String(100), nullable=True)
    preferred_distance_radius = Column(Integer, default=50)  # kilometers
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class OpportunityCategory(enum.Enum):
    """Opportunity categories."""
    EMPLOYMENT = "employment"
    TRAINING = "training"
    ENTREPRENEURSHIP = "entrepreneurship"
    AGRICULTURE = "agriculture"
    PUBLIC_PROJECT = "public_project"


class Opportunity(Base):
    """Opportunity model."""
    __tablename__ = "opportunities"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=False)
    category = Column(String(50), nullable=False, index=True)
    region = Column(String(100), nullable=False, index=True)
    city = Column(String(100), nullable=False, index=True)
    address = Column(String(255), nullable=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    location = Column(Geometry('POINT', srid=4326), nullable=False, index=True)
    contact_email = Column(String(255), nullable=True)
    contact_phone = Column(String(20), nullable=True)
    contact_name = Column(String(255), nullable=True)
    start_date = Column(DateTime, nullable=True)
    end_date = Column(DateTime, nullable=True)
    required_skills = Column(String(1000), nullable=True)  # comma-separated
    organization = Column(String(255), nullable=True)
    salary_range = Column(String(100), nullable=True)
    is_active = Column(Boolean, default=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    saved_by = relationship("SavedOpportunity", back_populates="opportunity", cascade="all, delete-orphan")


class SavedOpportunity(Base):
    """Saved opportunity model (bookmarks)."""
    __tablename__ = "saved_opportunities"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    opportunity_id = Column(Integer, ForeignKey("opportunities.id"), nullable=False, index=True)
    saved_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="saved_opportunities")
    opportunity = relationship("Opportunity", back_populates="saved_by")


class Recommendation(Base):
    """Recommendation model."""
    __tablename__ = "recommendations"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    opportunity_id = Column(Integer, ForeignKey("opportunities.id"), nullable=False, index=True)
    match_score = Column(Float, nullable=False)
    skill_match = Column(Float, default=0)
    interest_match = Column(Float, default=0)
    location_match = Column(Float, default=0)
    education_match = Column(Float, default=0)
    recommendation_reason = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="recommendations")


class AnalyticsSnapshot(Base):
    """Analytics snapshot for dashboards."""
    __tablename__ = "analytics_snapshots"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime, default=datetime.utcnow, index=True)
    total_opportunities = Column(Integer, default=0)
    total_users = Column(Integer, default=0)
    total_recommendations = Column(Integer, default=0)
    opportunities_by_region = Column(String(2000), nullable=True)  # JSON
    opportunities_by_category = Column(String(2000), nullable=True)  # JSON
    employment_density = Column(String(2000), nullable=True)  # JSON
    training_density = Column(String(2000), nullable=True)  # JSON
