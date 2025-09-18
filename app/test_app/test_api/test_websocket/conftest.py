from unittest.mock import AsyncMock, patch

import pytest
from starlette.testclient import TestClient

from db.postgres.models import Point

from .mock_data import MOCK_ASSETS, MOCK_POINTS


@pytest.fixture(scope="module")
def mock_get_all_assets():
    """Mocking get_all_assets db function."""

    with patch(
        "app.managers.action.assets.get_all_assets",
        return_value=MOCK_ASSETS,
    ) as mock_func:
        yield mock_func


@pytest.fixture(scope="module")
def mock_get_points_in_interval_by_asset_id():
    """Mocking get_points_in_interval_by_asset_id db function."""

    async def side_effect_func(**kwargs) -> list[Point]:
        asset_id = kwargs.pop("asset_id")
        return [point for point in MOCK_POINTS if point.asset_id == asset_id]

    with patch(
        "app.managers.action.subscribe.get_points_in_interval_by_asset_id",
        side_effect=side_effect_func,
    ) as mock_func:
        yield mock_func


@pytest.fixture(scope="function")
def websocket(
    client: TestClient,
    mock_db_session: AsyncMock,
):
    """Fixture for WebSocket connection using TestClient."""

    with client.websocket_connect("/ws_quote") as ws:
        yield ws
