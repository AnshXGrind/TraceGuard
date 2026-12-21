"""Health and readiness endpoints."""

from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/live")
def liveness() -> dict[str, str]:
    """Confirm that the API process is responding."""
    return {"status": "alive"}


@router.get("/ready")
def readiness() -> dict[str, object]:
    """Report initial application readiness.

    External dependency checks will be added when database and
    other infrastructure integrations are implemented.
    """
    return {
        "status": "ready",
        "checks": {
            "application": "ok",
        },
    }
