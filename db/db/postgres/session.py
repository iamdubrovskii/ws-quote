from contextlib import asynccontextmanager
from typing import AsyncIterator

from sqlalchemy.ext.asyncio import (
    AsyncConnection,
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from db.config import settings


class SessionManager:
    def __init__(self, db_url: str):
        self._db_url = db_url
        self._engine: AsyncEngine | None = None
        self._session_maker: async_sessionmaker[AsyncSession] | None = None

    @property
    def db_url(self) -> str:
        return self._db_url

    @property
    def engine(self) -> AsyncEngine:
        if self._engine is None:
            raise Exception(
                "Engine is not initialized yet, "
                "call SessionManager.init_engine_and_session_maker first"
            )
        return self._engine

    @property
    def session_maker(self) -> async_sessionmaker[AsyncSession]:
        if self._session_maker is None:
            raise Exception(
                "Session maker is not initialized yet, "
                "call SessionManager.init_engine_and_session_maker first"
            )
        return self._session_maker

    def init_engine_and_session_maker(
        self,
        engine_kwargs: dict | None = None,
        session_maker_kwargs: dict | None = None,
    ) -> None:
        self._engine = create_async_engine(
            self.db_url,
            **(engine_kwargs if engine_kwargs is not None else {}),
        )
        self._session_maker = async_sessionmaker(
            self._engine,
            **(
                session_maker_kwargs
                if session_maker_kwargs is not None
                else {}
            ),
        )

    async def close(self):
        await self.engine.dispose()
        self._engine = None
        self._session_maker = None

    @asynccontextmanager
    async def connect(self) -> AsyncIterator[AsyncConnection]:
        async with self.engine.begin() as connection:
            try:
                yield connection
            except Exception:
                await connection.rollback()
                raise

    @asynccontextmanager
    async def session(self) -> AsyncIterator[AsyncSession]:
        async with self.session_maker() as session:
            session: AsyncSession
            try:
                yield session
                await session.commit()
            except Exception:
                await session.rollback()
                raise


session_manager = SessionManager(settings.POSTGRES_URI)
