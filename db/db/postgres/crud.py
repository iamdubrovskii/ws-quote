import datetime as dt
from typing import Sequence

import sqlalchemy as sa
import sqlalchemy.orm as so
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from db.postgres.models import Asset, Point

# ------------------------------- ASSETS ------------------------------------ #


async def get_all_assets(session: AsyncSession) -> Sequence[Asset]:
    result = await session.execute(sa.select(Asset))
    return result.scalars().all()


# ------------------------------- POINTS ------------------------------------ #


async def safe_insert_points(session: AsyncSession, points: list[dict]):
    """Inserts points safely."""

    insert_stmt = (
        insert(Point)
        .values([point for point in points])
        .on_conflict_do_nothing()  # Ignore points that violate constraints
    )

    await session.execute(insert_stmt)


async def get_points_in_interval_by_asset_id(
    session: AsyncSession,
    asset_id: int,
    interval: int,  # seconds
) -> Sequence[Point]:
    stmt = (
        sa.select(Point)
        .options(so.joinedload(Point.asset, innerjoin=True))
        .where(
            Point.asset_id == asset_id,
            (
                Point.timestamp
                >= sa.func.now() - dt.timedelta(seconds=interval)
            ),
        )
        .order_by(Point.timestamp)
    )
    result = await session.execute(stmt)
    return result.scalars().all()
