from sqlalchemy import Column, Integer, String, DateTime, Float, Enum
from sqlalchemy.sql import func
from app.core.database import Base
import enum


class PublisherState(str, enum.Enum):
    REGISTERED = "registered"
    PENDING_REVIEW = "pending_review"
    ACTIVE = "active"
    DEGRADED = "degraded"
    SUSPENDED = "suspended"
    REVOKED = "revoked"


class Publisher(Base):
    __tablename__ = "publishers"

    id = Column(Integer, primary_key=True, autoincrement=True)
    seat_id = Column(String, nullable=False, index=True)  # For RLS
    name = Column(String, nullable=False)
    domain = Column(String, nullable=False)
    
    # State and trust
    state = Column(Enum(PublisherState), default=PublisherState.REGISTERED, nullable=False)
    trust_score = Column(Float, nullable=True)
    
    # Limits
    rate_limit = Column(Integer, default=100)  # requests per second
    daily_budget = Column(Integer, nullable=True)  # in cents
    
    # Monitoring
    last_heartbeat = Column(DateTime(timezone=True), nullable=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    deleted_at = Column(DateTime(timezone=True), nullable=True)
    revoked_at = Column(DateTime(timezone=True), nullable=True)
    revoked_reason = Column(String, nullable=True)
