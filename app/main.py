from fastapi import FastAPI
from app.core.config import get_settings
from app.api.routes.health import router as health_router

def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=settings.APP_NAME, 
        debug=settings.DEBUG,
        version=settings.VERSION,
        description=settings.DESCRIPTION,
    )
    app.include_router(health_router)
    return app

app = create_app()