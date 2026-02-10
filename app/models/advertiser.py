from sqlalchemy import Column, Integer, String, DateTime, JSON, Enum
from sqlalchemy.sql import func
from app.core.database import Base
import enum


class AdvertiserStatus(str, enum.Enum):
    ACTIVE = "active"
    PAUSED = "paused"
    ARCHIVED = "archived"


class Advertiser(Base):
    __tablename__ = "advertisers"

    id = Column(Integer, primary_key=True, autoincrement=True)
    seat_id = Column(String, nullable=False, index=True)  # For RLS
    name = Column(String, nullable=False)
    
    # Budget and currency
    budget_cap = Column(Integer, nullable=True)  # in cents
    currency = Column(String(3), default="USD")
    
    # Defaults
    default_targeting = Column(JSON, default=list)
    
    # Status
    status = Column(Enum(AdvertiserStatus), default=AdvertiserStatus.ACTIVE, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    deleted_at = Column(DateTime(timezone=True), nullable=True)
