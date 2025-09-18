import logging

from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from db.postgres.models import Asset
from db.postgres.session import session_manager
from task.config import settings

logger = logging.getLogger(__name__)


async def init_db_data():
    """
    Task to add initial assets to db.
    """

    logger.info("Initializing database data...")

    async with session_manager.session() as session:
        await _init_db_data(session)


async def _init_db_data(session: AsyncSession):
    insert_stmt = (
        insert(Asset)
        .values(
            [{Asset.symbol: asset} for asset in settings.INIT_ASSETS],
        )
        .on_conflict_do_nothing(
            index_elements=[Asset.symbol],
        )
    )
    await session.execute(insert_stmt)
