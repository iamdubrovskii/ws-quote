import logging

from fastapi.websockets import WebSocket

from app.config import settings
from app.managers.subscription import subscription_manager
from app.schemas import ResponseActionType
from db.postgres.crud import get_points_in_interval_by_asset_id

from .base import BaseAction

logger = logging.getLogger(__name__)


class SubscribeAction(BaseAction):
    async def handle_message(self, websocket: WebSocket, message: dict):
        """
        Send points for last N seconds and subscribe client to asset quotes.
        """

        asset_id = message["assetId"]
        db_points = await get_points_in_interval_by_asset_id(
            session=self._session,
            asset_id=asset_id,
            interval=settings.QUOTES_HISTORY_PERIOD,
        )

        response = {
            "action": ResponseActionType.ASSET_HISTORY,
            "message": {
                "points": [
                    {
                        "assetId": point.asset_id,
                        "assetName": point.asset.symbol,
                        # Decimal is not JSON-serializable
                        "value": float(point.value),
                        "time": int(point.timestamp.timestamp()),
                    }
                    for point in db_points
                ],
            },
        }

        await websocket.send_json(response)

        subscription_manager.subscribe(websocket, asset_id)

        logger.info(
            f"Websocket client {websocket} subscribed to asset "
            f"'{db_points[0].asset.symbol}'"
        )
