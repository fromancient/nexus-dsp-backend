from fastapi import APIRouter
from app.api.v1 import auth, campaigns, advertisers, publishers, stats

router = APIRouter()

router.include_router(auth.router, prefix="/auth", tags=["auth"])
router.include_router(campaigns.router, prefix="/campaigns", tags=["campaigns"])
router.include_router(advertisers.router, prefix="/advertisers", tags=["advertisers"])
router.include_router(publishers.router, prefix="/publishers", tags=["publishers"])
router.include_router(stats.router, prefix="/stats", tags=["stats"])
