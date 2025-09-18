import logging

from fastapi.websockets import WebSocket

from app.schemas import ResponseActionType
from db.postgres.crud import get_all_assets

from .base import BaseAction

logger = logging.getLogger(__name__)


class AssetsAction(BaseAction):
    async def handle_message(self, websocket: WebSocket, message: dict):
        """
        Get all assets from db and send to client.
        """

        db_assets = await get_all_assets(self._session)

        response = {
            "action": ResponseActionType.ASSETS,
            "message": {
                "assets": [
                    {"id": asset.id, "name": asset.symbol}
                    for asset in db_assets
                ],
            },
        }

        await websocket.send_json(response)

        logger.info(f"Websocket client {websocket} received asset list")
