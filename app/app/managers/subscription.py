import asyncio
from collections import defaultdict

from fastapi import WebSocket

from app.config import settings
from app.schemas import ResponseActionType
from app.utils.websocket import ws_send_json_with_semaphore
from db.redis.models import PointsCompactSub


class SubscriptionManager:
    def __init__(self):
        self._asset_id2ws_subs: dict[int, set[WebSocket]] = defaultdict(set)
        self._ws_sub2asset_id: dict[WebSocket, int] = {}

    def subscribe(
        self,
        websocket: WebSocket,
        asset_id: int,
    ):
        self.unsubscribe(websocket)
        self._asset_id2ws_subs[asset_id].add(websocket)
        self._ws_sub2asset_id[websocket] = asset_id

    def unsubscribe(self, websocket: WebSocket):
        asset_id = self._ws_sub2asset_id.pop(websocket, None)

        if asset_id is not None:
            self._asset_id2ws_subs[asset_id].discard(websocket)

    async def broadcast_points(self, points: PointsCompactSub):
        """
        Send new point to all clients subscribed to the corresponding asset
        """

        tasks = []
        semaphore = asyncio.Semaphore(  # avoid overwhelming the system
            settings.BROADCAST_CONCURRENCY_LIMIT,
        )

        for point in points.points:
            message = {
                "action": ResponseActionType.POINT,
                "message": {
                    "assetId": point.asset_id,
                    "assetName": point.symbol,
                    # Decimal is not JSON-serializable
                    "value": float(point.value),
                    "time": int(points.timestamp.timestamp()),
                },
            }

            for websocket in self._asset_id2ws_subs.get(point.asset_id, []):
                tasks.append(
                    ws_send_json_with_semaphore(
                        semaphore=semaphore,
                        websocket=websocket,
                        message=message,
                    )
                )

        await asyncio.gather(*tasks)


subscription_manager = SubscriptionManager()
