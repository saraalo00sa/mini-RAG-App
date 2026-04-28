from fastapi import APIRouter, Depends
from helper.config import get_settings



base_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"],
)

@base_router.get("/")
async def welcome(settings=Depends(get_settings)):
   
    return {
        "app_name": settings.APP_NAME,
        "app_version": settings.APP_VERSION,
    }
