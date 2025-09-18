from fastapi import APIRouter

from . import page, websocket

root_router = APIRouter()

root_router.include_router(page.router)
root_router.include_router(websocket.router)
