from fastapi import APIRouter
from starlette.responses import FileResponse

from app.config import settings

router = APIRouter()


@router.get("/")
async def index_html():
    return FileResponse(settings.RESOURCE_DIR / "index.html")
