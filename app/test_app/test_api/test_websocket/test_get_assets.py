from unittest.mock import AsyncMock

from starlette.testclient import WebSocketTestSession

from .mock_data import MOCK_ASSETS


def test_get_assets(
    websocket: WebSocketTestSession,
    mock_get_all_assets: AsyncMock,
):
    request_message = {"action": "assets", "message": {}}
    websocket.send_json(request_message)

    response_message = websocket.receive_json()
    expected_message = {
        "action": "assets",
        "message": {
            "assets": [
                {
                    "id": asset.id,
                    "name": asset.symbol,
                }
                for asset in MOCK_ASSETS
            ],
        },
    }

    assert response_message == expected_message
    mock_get_all_assets.assert_called()
