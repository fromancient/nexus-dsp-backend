from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.core.security import verify_password, create_access_token, create_refresh_token
from app.models.user import User
from pydantic import BaseModel

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: dict


class UserResponse(BaseModel):
    id: str
    email: str
    role: str
    seat_id: str | None
    seat_type: str | None
    permissions: list


@router.post("/login", response_model=LoginResponse)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
):
    # Find user by email
    result = await db.execute(select(User).where(User.email == form_data.username))
    user = result.scalar_one_or_none()

    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
        )

    # Create tokens
    token_data = {"sub": str(user.id), "email": user.email, "seat_id": user.seat_id}
    access_token = create_access_token(token_data)

    return {
        "access_token": access_token,
        "user": {
            "id": str(user.id),
            "email": user.email,
            "role": user.role,
            "seat_id": user.seat_id,
            "seat_type": user.seat_type,
            "permissions": user.permissions,
        },
    }


@router.post("/refresh")
async def refresh_token():
    # Simplified - in production, validate refresh token from cookie
    raise HTTPException(status_code=501, detail="Not implemented")


@router.get("/me", response_model=UserResponse)
async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db),
):
    # Simplified - in production, decode token and fetch user
    raise HTTPException(status_code=501, detail="Not implemented")
