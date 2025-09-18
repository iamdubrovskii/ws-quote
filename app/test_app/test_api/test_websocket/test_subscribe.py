from unittest.mock import AsyncMock

import pytest
from starlette.testclient import WebSocketTestSession

from .mock_data import MOCK_ASSETS, MOCK_POINTS


@pytest.mark.parametrize("asset_id", range(1, len(MOCK_ASSETS) + 1))
def test_subscribe(
    websocket: WebSocketTestSession,
    mock_get_points_in_interval_by_asset_id: AsyncMock,
    asset_id: int,
):
    request_message = {"action": "subscribe", "message": {"assetId": asset_id}}
    websocket.send_json(request_message)

    response_message = websocket.receive_json()
    expected_message = {
        "action": "asset_history",
        "message": {
            "points": [
                {
                    "assetId": asset_id,
                    "assetName": point.asset.symbol,
                    "value": float(point.value),
                    "time": int(point.timestamp.timestamp()),
                }
                for point in MOCK_POINTS
                if point.asset_id == asset_id
            ],
        },
    }

    assert response_message == expected_message
    mock_get_points_in_interval_by_asset_id.assert_called()
