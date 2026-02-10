from sqlalchemy import Column, String, DateTime, JSON, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
import enum
import uuid


class UserRole(str, enum.Enum):
    SUPER_ADMIN = "super_admin"
    TENANT_ADMIN = "tenant_admin"
    ADVERTISER = "advertiser"
    PUBLISHER = "publisher"
    VIEWER = "viewer"


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=False)
    
    # Role and permissions
    role = Column(Enum(UserRole), nullable=False)
    seat_id = Column(String, nullable=True, index=True)  # For RLS, null for super_admin
    seat_type = Column(String, nullable=True)  # buyer, publisher, hybrid
    permissions = Column(JSON, default=list)
    
    # Profile
    full_name = Column(String, nullable=True)
    is_active = Column(String, default=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    last_login = Column(DateTime(timezone=True), nullable=True)
