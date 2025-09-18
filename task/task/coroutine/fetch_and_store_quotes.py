import asyncio
import json
import logging
from datetime import datetime, timezone

import aiohttp
from sqlalchemy.ext.asyncio import AsyncSession

from db.config import settings as db_settings
from db.postgres.crud import get_all_assets, safe_insert_points
from db.postgres.session import session_manager
from db.redis.client import get_redis_client
from db.redis.models import PointPartialPub, PointsCompactPub
from task.config import settings

logger = logging.getLogger(__name__)


async def fetch_and_store_quotes():
    """
    Task to fetch fresh quotes every second, broadcast them to subscribers
    and store in db.
    """

    logger.info("Fetching and storing quotes...")

    async with aiohttp.ClientSession() as http_session:
        while True:
            try:
                async with session_manager.session() as db_session:
                    await _fetch_and_store_quotes(
                        http_session=http_session,
                        db_session=db_session,
                    )
            except Exception:
                logger.exception("Error when fetching and storing quotes")

            await asyncio.sleep(  # rest between fetches
                settings.QUOTES_FETCH_TIME_PERIOD
            )


async def _fetch_and_store_quotes(
    http_session: aiohttp.ClientSession,
    db_session: AsyncSession,
):
    # Get assets from db
    db_assets = await get_all_assets(db_session)

    # If we don't have assets to track, we don't do anything
    if len(db_assets) == 0:
        return

    # Get quotes data from 3-rd party source
    try:
        async with http_session.get(settings.QUOTES_URL) as resp:
            raw_data = await resp.text()
            data = json.loads(raw_data[5:-3])
    except aiohttp.ClientError:
        logger.exception("Cannot fetch quotes")
        raise

    # Get timestamp for all received quotes
    timestamp = datetime.now(timezone.utc)

    symbol2db_asset = {asset.symbol: asset for asset in db_assets}
    points_compact = PointsCompactPub(
        points=[
            PointPartialPub(
                asset_id=symbol2db_asset[quote["Symbol"]].id,
                **quote,
            )
            for quote in data["Rates"]
            if quote["Symbol"] in symbol2db_asset
        ],
        timestamp=timestamp,
    )

    await asyncio.gather(
        handle_redis_publish(points_compact),
        handle_db_insert(db_session, points_compact),
    )


async def handle_redis_publish(points_compact: PointsCompactPub):
    """Publish fresh points to redis quotes channel."""

    redis = await get_redis_client()
    await redis.publish(
        db_settings.REDIS_QUOTE_CHANNEL,
        points_compact.model_dump_json(),
    )


async def handle_db_insert(
    session: AsyncSession,
    points_compact: PointsCompactPub,
):
    """Insert fresh points to db."""

    points = [
        {
            "asset_id": point.asset_id,
            "value": point.value,
            "timestamp": points_compact.timestamp,
        }
        for point in points_compact.points
    ]

    await safe_insert_points(session, points)
