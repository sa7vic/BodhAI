from fastapi import FastAPI
from bodhai_api.core.config import settings
from bodhai_api.core.logging import setup_logging
from bodhai_api.routers.health import router as health_router
from bodhai_api.routers.datasets import router as datasets_router
from bodhai_api.routers.analyze import router as analyze_router


def create_app() -> FastAPI:
    setup_logging()
    app = FastAPI(title=settings.app_name)

    app.include_router(health_router, tags=["health"])
    app.include_router(datasets_router, prefix="/datasets", tags=["datasets"])
    app.include_router(analyze_router, prefix="/analyze", tags=["analyze"])
    return app


app = create_app()