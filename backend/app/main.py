import logging
from fastapi import FastAPI
from app.config import settings
from app.routes.health import router as health_router

logging.basicConfig(level=settings.log_level.upper())
app = FastAPI(title=settings.app_name, version="0.1.0")
app.include_router(health_router)

@app.get("/")
def root():
    return {"service": settings.app_name, "environment": settings.app_env}
