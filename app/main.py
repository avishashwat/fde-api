from fastapi import FastAPI
from .routers.v1 import router as v1_router
from .logger import get_logger
from .config import settings

logger = get_logger("fde-api")

# 1. Create the FastAPI app FIRST
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION
)

# 2. THEN include routers
app.include_router(v1_router)
