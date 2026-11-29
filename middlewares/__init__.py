import asyncio

from aiogram import Router

from middlewares.throttling import ThrottlingMiddleware

loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)  # fixing the garden
redis_url = "redis://localhost"  # Redis URL
router = Router()
router.message.middleware(ThrottlingMiddleware(redis_url))
