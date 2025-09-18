import logging

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.managers.action.mapper import get_action_class_by_request_action_type
from app.managers.subscription import subscription_manager
from db.postgres.session import session_manager

logger = logging.getLogger(__name__)

router = APIRouter()


@router.websocket("/ws_quote")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    logger.info(f"New websocket client connected: {websocket}")

    try:
        while True:
            message = await websocket.receive_json()
            action_type = message["action"]
            action_class = get_action_class_by_request_action_type(action_type)

            async with session_manager.session() as session:
                action = action_class(session=session)
                await action.handle_message(websocket, message["message"])
    except WebSocketDisconnect:
        subscription_manager.unsubscribe(websocket)
        logger.info(f"Websocket client disconnected: {websocket}")
