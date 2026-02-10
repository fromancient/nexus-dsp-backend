from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.core.database import get_db
from app.models.publisher import Publisher
from pydantic import BaseModel
from typing import List

router = APIRouter()


class PublisherResponse(BaseModel):
    id: int
    seat_id: str
    name: str
    domain: str
    state: str
    trust_score: float | None
    rate_limit: int

    class Config:
        from_attributes = True


class PaginatedResponse(BaseModel):
    data: List[PublisherResponse]
    pagination: dict


@router.get("", response_model=PaginatedResponse)
async def list_publishers(
    offset: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
):
    query = select(Publisher).offset(offset).limit(limit)
    result = await db.execute(query)
    publishers = result.scalars().all()

    count_query = select(func.count(Publisher.id))
    total = await db.scalar(count_query)

    return {
        "data": publishers,
        "pagination": {
            "total": total,
            "offset": offset,
            "limit": limit,
            "has_more": offset + limit < total,
        },
    }
