import asyncio

from fastapi.websockets import WebSocket


async def ws_send_json_with_semaphore(
    semaphore: asyncio.Semaphore,
    websocket: WebSocket,
    message: dict,
):
    """Send json in websocket connection with semaphore limit."""

    async with semaphore:
        await websocket.send_json(message)
