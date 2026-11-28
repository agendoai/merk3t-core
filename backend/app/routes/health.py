from fastapi import APIRouter, HTTPException, status
from app.database import check_database, check_redis

router = APIRouter(prefix="/api/v1", tags=["health"])

@router.get("/health")
def health_check():
    checks = {
        "api": "ok",
        "database": "ok" if check_database() else "unavailable",
        "redis": "ok" if check_redis() else "unavailable",
    }
    healthy = all(value == "ok" for value in checks.values())
    payload = {"status": "ok" if healthy else "degraded", "checks": checks}
    if not healthy:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=payload)
    return payload
