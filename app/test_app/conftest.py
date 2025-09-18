from unittest.mock import AsyncMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.main import app


@pytest.fixture(scope="session")
def client():
    """
    Sync test client for FastAPI app.
    https://www.starlette.io/testclient/#testing-websocket-sessions
    """

    with TestClient(app) as app_client:
        yield app_client


@pytest.fixture(scope="session")
def mock_db_session():
    # Mock the session function in session manager
    mock_session = AsyncMock(spec=AsyncSession)

    # Mock the session context manager
    mock_session_context = AsyncMock()
    mock_session_context.__aenter__ = AsyncMock(return_value=mock_session)
    mock_session_context.__aexit__ = AsyncMock(return_value=None)

    with patch(
        "db.postgres.session.session_manager.session",
        return_value=mock_session_context,
    ) as mock_func:
        yield mock_func
