import asyncio
from unittest.mock import AsyncMock

import pytest
from starlette.testclient import WebSocketTestSession

from app.managers.subscription import subscription_manager
from db.redis.models import PointPartialSub, PointsCompactSub

from .mock_data import MOCK_ASSETS, MOCK_FRESH_POINTS


@pytest.mark.parametrize("asset_id", range(1, len(MOCK_ASSETS) + 1))
def test_broadcast(
    websocket: WebSocketTestSession,
    mock_get_points_in_interval_by_asset_id: AsyncMock,
    asset_id: int,
):
    request_message = {"action": "subscribe", "message": {"assetId": asset_id}}
    websocket.send_json(request_message)

    websocket.receive_json()  # Skip this response, it is asset history

    # Imitate receiving of fresh points and broadcast them to websockets
    fresh_points = PointsCompactSub(
        points=[
            PointPartialSub(
                asset_id=point.asset_id,
                symbol=point.asset.symbol,
                value=point.value,
            )
            for point in MOCK_FRESH_POINTS
        ],
        timestamp=MOCK_FRESH_POINTS[0].timestamp,
    )
    asyncio.run(subscription_manager.broadcast_points(fresh_points))

    response_message = websocket.receive_json()

    expected_point = next(
        point for point in MOCK_FRESH_POINTS if point.asset_id == asset_id
    )
    expected_message = {
        "action": "point",
        "message": {
            "assetId": expected_point.asset_id,
            "assetName": expected_point.asset.symbol,
            "value": float(expected_point.value),
            "time": int(expected_point.timestamp.timestamp()),
        },
    }

    assert response_message == expected_message
    mock_get_points_in_interval_by_asset_id.assert_called()
