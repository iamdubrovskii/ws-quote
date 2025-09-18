from abc import ABC, abstractmethod

from fastapi.websockets import WebSocket
from sqlalchemy.ext.asyncio import AsyncSession


class BaseAction(ABC):
    def __init__(self, session: AsyncSession):
        self._session = session

    @abstractmethod
    async def handle_message(self, websocket: WebSocket, message: dict):
        """
        Method for handling message from user for the action.
        """
