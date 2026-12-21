"""TraceGuard FastAPI application factory."""

from fastapi import FastAPI

from traceguard import __version__
from traceguard.api.routes.health import router as health_router
from traceguard.core.config import Settings, get_settings
from traceguard.core.logging import configure_logging


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create and configure the TraceGuard API application."""

    app_settings = settings or get_settings()

    configure_logging(app_settings.log_level)

    application = FastAPI(
        title=app_settings.app_name,
        version=__version__,
        description=(
            "Evidence-driven reliability monitoring and "
            "diagnostics for data and ML systems."
        ),
    )

    @application.get("/", tags=["metadata"])
    def root() -> dict[str, str]:
        """Return basic application metadata."""
        return {
            "name": app_settings.app_name,
            "version": __version__,
            "environment": app_settings.environment,
        }

    application.include_router(
        health_router,
        prefix=app_settings.api_v1_prefix,
    )

    return application


app = create_app()
