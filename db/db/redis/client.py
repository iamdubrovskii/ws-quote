import aiocache
from redis import asyncio as aioredis

from db.config import settings


@aiocache.cached()
async def get_redis_client() -> aioredis.Redis:
    return await aioredis.Redis(
        host=settings.REDIS_HOST,
        port=settings.REDIS_PORT,
        decode_responses=True,  # By default, Redis returns binary response
    )
