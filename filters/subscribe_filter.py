from aiogram.enums import ChatType
from aiogram.filters import BaseFilter
from aiogram.types import Message, Update

from data.config import CHANNELS
from loader import bot


class SubscribeFilter(BaseFilter):
    async def __call__(self, obj) -> bool:
        # obj Message yoki CallbackQuery bo'lishi mumkin
        if hasattr(obj, "from_user"):  # CallbackQuery
            user_id = obj.from_user.id
        elif hasattr(obj, "message"):  # Message
            user_id = obj.message.from_user.id
        else:
            return False  # boshqa turlarni qo'llab-quvvatlamaymiz

        for channel in CHANNELS:
            chat = await bot.get_chat(channel)
            member = await bot.get_chat_member(chat.id, user_id)
            if member.status in ("left", "kicked"):
                return False
        return True



