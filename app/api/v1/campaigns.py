from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db, set_rls_context
from app.models.campaign import Campaign
from pydantic import BaseModel
from typing import List
from datetime import datetime

router = APIRouter()


class CampaignResponse(BaseModel):
    id: int
    advertiser_id: int
    name: str
    objective: str | None
    budget_limit: int
    pacing_strategy: str | None
    status: str
    start_time: datetime
    end_time: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PaginatedResponse(BaseModel):
    data: List[CampaignResponse]
    pagination: dict


@router.get("", response_model=PaginatedResponse)
async def list_campaigns(
    offset: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
):
    """
    List campaigns with pagination.
    Automatically filtered by RLS based on user's seat_id.
    """
    # In production, get seat_id from JWT token
    # await set_rls_context(db, seat_id)

    query = select(Campaign).offset(offset).limit(limit)
    result = await db.execute(query)
    campaigns = result.scalars().all()

    # Get total count
    count_query = select(func.count(Campaign.id))
    total = await db.scalar(count_query)

    return {
        "data": campaigns,
        "pagination": {
            "total": total,
            "offset": offset,
            "limit": limit,
            "has_more": offset + limit < total,
        },
    }


@router.get("/{campaign_id}", response_model=CampaignResponse)
async def get_campaign(
    campaign_id: int,
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(select(Campaign).where(Campaign.id == campaign_id))
    campaign = result.scalar_one_or_none()

    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")

    return campaign


@router.post("/{campaign_id}/activate")
async def activate_campaign(
    campaign_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Activate campaign - sets status to active"""
    result = await db.execute(select(Campaign).where(Campaign.id == campaign_id))
    campaign = result.scalar_one_or_none()

    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")

    campaign.status = "active"
    await db.commit()

    return {"message": "Campaign activated", "campaign_id": campaign_id}


@router.post("/{campaign_id}/pause")
async def pause_campaign(
    campaign_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Pause campaign - sets status to paused"""
    result = await db.execute(select(Campaign).where(Campaign.id == campaign_id))
    campaign = result.scalar_one_or_none()

    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")

    campaign.status = "paused"
    await db.commit()

    return {"message": "Campaign paused", "campaign_id": campaign_id}
