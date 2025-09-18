import asyncio
import logging

from coroutine.fetch_and_store_quotes import fetch_and_store_quotes
from coroutine.init_db_data import init_db_data

from db.postgres.session import session_manager

logger = logging.getLogger(__name__)


async def main():
    logger.info("Initializing db engine and session maker...")

    session_manager.init_engine_and_session_maker(
        session_maker_kwargs={"expire_on_commit": False},
    )

    await asyncio.gather(
        init_db_data(),
        fetch_and_store_quotes(),
    )


if __name__ == "__main__":
    asyncio.run(main())
