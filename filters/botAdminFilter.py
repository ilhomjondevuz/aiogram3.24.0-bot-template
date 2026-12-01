from aiogram.filters import BaseFilter
from aiogram.types import Message, CallbackQuery

from data import config


class AdminMessageFilter(BaseFilter):
    async def __call__(self, event: Message| CallbackQuery) -> bool:
        if not event.from_user:
            return False
        return f'{event.from_user.id}' in config.ADMINS