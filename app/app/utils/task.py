import asyncio
import logging

from app.config import settings
from app.managers.subscription import subscription_manager
from db.config import settings as db_settings
from db.redis.client import get_redis_client
from db.redis.models import PointsCompactSub

logger = logging.getLogger(__name__)


async def redis_channel_reader():
    """Listen redis quotes channel and submit broadcast to websockets."""

    redis = await get_redis_client()

    # Subscribe to redis quotes channel for receiving fresh points
    pubsub = redis.pubsub()
    await pubsub.subscribe(db_settings.REDIS_QUOTE_CHANNEL)

    logger.info(
        f"Start listening redis channel '{db_settings.REDIS_QUOTE_CHANNEL}'..."
    )

    # Listen process
    while True:
        # Waiting for points in redis channel
        try:
            async with asyncio.timeout(settings.PUBSUB_TIMEOUT):
                message = await pubsub.get_message(
                    ignore_subscribe_messages=True,
                )
        except asyncio.TimeoutError:
            continue

        # Process points and broadcast to subscribed websockets
        try:
            if message is not None:
                points_compact = PointsCompactSub.model_validate_json(
                    message["data"],
                )

                await subscription_manager.broadcast_points(points_compact)

                await asyncio.sleep(0.01)
        except Exception:
            logger.exception("Cannot broadcast points to websockets")
