import asyncio
import logging
from contextlib import asynccontextmanager
from functools import cache

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import root_router
from app.config import settings
from app.utils.task import redis_channel_reader
from db.postgres.session import session_manager

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(application: FastAPI):
    # --------------------------- STARTUP ----------------------------------- #
    logger.info("Initializing db engine and session maker...")
    session_manager.init_engine_and_session_maker(
        session_maker_kwargs={"expire_on_commit": False},
    )

    logger.info("Creating redis channel reader task...")
    redis_channel_task = asyncio.create_task(redis_channel_reader())

    yield

    # --------------------------- SHUTDOWN ---------------------------------- #
    logger.info("Cancelling redis channel reader task...")
    redis_channel_task.cancel()

    logger.info("Closing db engine and session maker...")
    await session_manager.close()


@cache
def get_application() -> FastAPI:
    application = FastAPI(lifespan=lifespan)

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.ALLOWED_HOSTS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(root_router)

    return application


app = get_application()
