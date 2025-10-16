from fastapi import FastAPI
from .utils.router_loader import discover_routers
from .config import settings
import logging

logging.basicConfig(level=logging.INFO)

def create_app() -> FastAPI:
    """
    Factory to create and configure the FastAPI application.
    """
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    routers = discover_routers(settings.router_package, settings.router_exclude)
    for prefix, router in routers:
        app.include_router(router, prefix=prefix)

    @app.get("/health")
    def health():
        return {"status": "ok", "routers": len(routers)}

    return app

app = create_app()
