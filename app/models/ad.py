from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey, Enum
from sqlalchemy.sql import func
from app.core.database import Base
import enum


class AdStatus(str, enum.Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    PAUSED = "paused"
    REJECTED = "rejected"


class Ad(Base):
    __tablename__ = "ads"

    id = Column(Integer, primary_key=True, autoincrement=True)
    adset_id = Column(Integer, ForeignKey("adsets.id"), nullable=False)
    name = Column(String, nullable=False)
    
    # Creative data
    creative = Column(JSON, nullable=False)
    type = Column(String, nullable=False)  # ImageBanner, Video, etc.
    options = Column(JSON, nullable=True)
    
    # Overrides from adset defaults
    click_url = Column(String, nullable=True)
    pixels = Column(JSON, default=list)
    
    # Status and versioning
    status = Column(Enum(AdStatus), default=AdStatus.DRAFT, nullable=False)
    version = Column(Integer, default=1, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    deleted_at = Column(DateTime(timezone=True), nullable=True)
