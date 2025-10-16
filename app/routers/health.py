from fastapi import APIRouter

router = APIRouter(tags=["health"])
ROUTE_PREFIX = "/health"

@router.get("/live")
async def live():
    return {"status": "alive"}

@router.get("/ready")
async def ready():
    return {"status": "ready"}
