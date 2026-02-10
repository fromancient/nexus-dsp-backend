from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey, Enum
from sqlalchemy.sql import func
from app.core.database import Base
import enum


class AdsetStatus(str, enum.Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    PAUSED = "paused"
    ARCHIVED = "archived"


class Adset(Base):
    __tablename__ = "adsets"

    id = Column(Integer, primary_key=True, autoincrement=True)
    campaign_id = Column(Integer, ForeignKey("campaigns.id"), nullable=False)
    name = Column(String, nullable=False)
    
    # Limits and capping
    budget_limit = Column(Integer, nullable=True)
    budget_capping = Column(JSON, default=list)
    clicks_limit = Column(Integer, nullable=True)
    clicks_capping = Column(JSON, default=list)
    impressions_limit = Column(Integer, nullable=True)
    impressions_capping = Column(JSON, default=list)
    user_impressions_capping = Column(JSON, default=list)
    
    # Targeting and rotation
    targetings = Column(JSON, default=list, nullable=False)
    rotation_config = Column(JSON, nullable=True)
    schedule_config = Column(JSON, nullable=True)
    
    # Bid overrides
    cpc = Column(Integer, nullable=True)  # in cents
    cpm = Column(Integer, nullable=True)  # in cents
    
    # Creative defaults
    click_url = Column(String, nullable=True)
    pixels = Column(JSON, default=list)
    
    # Scheduling
    start_time = Column(DateTime(timezone=True), nullable=True)
    end_time = Column(DateTime(timezone=True), nullable=True)
    
    # Status and versioning
    status = Column(Enum(AdsetStatus), default=AdsetStatus.DRAFT, nullable=False)
    version = Column(Integer, default=1, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    deleted_at = Column(DateTime(timezone=True), nullable=True)
