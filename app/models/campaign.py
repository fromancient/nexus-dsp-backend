from sqlalchemy import Column, Integer, String, DateTime, Enum, JSON, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base
import enum


class CampaignStatus(str, enum.Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"
    ARCHIVED = "archived"


class Campaign(Base):
    __tablename__ = "campaigns"

    id = Column(Integer, primary_key=True, autoincrement=True)
    advertiser_id = Column(Integer, ForeignKey("advertisers.id"), nullable=False)
    name = Column(String, nullable=False)
    
    # Optimization fields
    objective = Column(String, nullable=True)  # cpa, cpc, cpm, cpcv, roas
    kpi_target = Column(Integer, nullable=True)
    kpi_type = Column(String, default="primary")
    
    # Budget and limits
    budget_limit = Column(Integer, nullable=False)  # in cents
    budget_capping = Column(JSON, default=list)
    clicks_limit = Column(Integer, nullable=True)
    clicks_capping = Column(JSON, default=list)
    impressions_limit = Column(Integer, nullable=True)
    impressions_capping = Column(JSON, default=list)
    
    # Pacing and bidding
    pacing_strategy = Column(String, default="even")
    bid_strategy = Column(JSON, nullable=True)
    currency = Column(String(3), default="USD")
    
    # Scheduling
    start_time = Column(DateTime(timezone=True), nullable=False)
    end_time = Column(DateTime(timezone=True), nullable=False)
    
    # Status and versioning
    status = Column(Enum(CampaignStatus), default=CampaignStatus.DRAFT, nullable=False)
    version = Column(Integer, default=1, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    deleted_at = Column(DateTime(timezone=True), nullable=True)
