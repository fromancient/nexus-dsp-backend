from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from pydantic import BaseModel

router = APIRouter()


class StatsResponse(BaseModel):
    total_spend: int
    total_impressions: int
    total_clicks: int
    active_campaigns: int


@router.get("/summary", response_model=StatsResponse)
async def get_summary_stats(
    db: AsyncSession = Depends(get_db),
):
    """
    Get summary statistics for dashboard.
    In production, this queries ATP service for aggregated stats.
    """
    # Placeholder data - in production, query ATP
    return {
        "total_spend": 0,
        "total_impressions": 0,
        "total_clicks": 0,
        "active_campaigns": 0,
    }
