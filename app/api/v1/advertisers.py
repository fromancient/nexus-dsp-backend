from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.core.database import get_db
from app.models.advertiser import Advertiser
from pydantic import BaseModel
from typing import List

router = APIRouter()


class AdvertiserResponse(BaseModel):
    id: int
    seat_id: str
    name: str
    budget_cap: int | None
    currency: str
    status: str

    class Config:
        from_attributes = True


class PaginatedResponse(BaseModel):
    data: List[AdvertiserResponse]
    pagination: dict


@router.get("", response_model=PaginatedResponse)
async def list_advertisers(
    offset: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
):
    query = select(Advertiser).offset(offset).limit(limit)
    result = await db.execute(query)
    advertisers = result.scalars().all()

    count_query = select(func.count(Advertiser.id))
    total = await db.scalar(count_query)

    return {
        "data": advertisers,
        "pagination": {
            "total": total,
            "offset": offset,
            "limit": limit,
            "has_more": offset + limit < total,
        },
    }
