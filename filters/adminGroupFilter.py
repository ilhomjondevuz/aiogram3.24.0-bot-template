from aiogram.enums import ChatMemberStatus
from aiogram.filters import BaseFilter
from aiogram.types import Message, CallbackQuery


class GroupAdminFilter(BaseFilter):
    async def __call__(self, event: Message | CallbackQuery) -> bool:
        if isinstance(event, Message):
            chat = event.chat
            user = event.from_user
        else:
            if not event.message:
                return False

            chat = event.message.chat
            user = event.from_user

        if not user:
            return False

        member = await event.bot.get_chat_member(
            chat_id=chat.id,
            user_id=user.id
        )

        return member.status in (
            ChatMemberStatus.CREATOR,
            ChatMemberStatus.ADMINISTRATOR
        )