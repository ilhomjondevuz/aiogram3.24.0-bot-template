from aiogram.filters import BaseFilter
from aiogram.types import Message, CallbackQuery


class GroupFilter(BaseFilter):
    async def __call__(self, event: Message| CallbackQuery) -> bool:
        return event.chat.type in ("group", "supergroup")