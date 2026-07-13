from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery
from loader import bot
from data.config import CHANNELS


class SubscribeMessageMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):

        # Message yoki CallbackQuery aniqlash
        if isinstance(event, Message):
            obj = event
            user_id = obj.from_user.id
        elif isinstance(event, CallbackQuery):
            obj = event
            user_id = obj.from_user.id
        else:
            return await handler(event, data)

        for channel in CHANNELS:
            try:
                chat = await bot.get_chat(channel)
                member = await bot.get_chat_member(chat.id, user_id)

                # Agar foydalanuvchi obuna bo‘lmagan bo‘lsa
                if member.status in ("left", "kicked"):

                    # Kanal linki (username bo‘lsa to‘g‘ridan-to‘g‘ri, bo‘lmasa doimiy invite link)
                    if chat.username:
                        link = f"https://t.me/{chat.username}"
                    else:
                        # doimiy link olish
                        link = await bot.export_chat_invite_link(chat.id)

                    text = (
                        f"❌ Siz <a href=\"{link}\">{chat.title}</a> "
                        f"kanaliga obuna bo‘lishingiz kerak!"
                    )

                    # Xabar yuborish
                    if isinstance(obj, Message):
                        await obj.answer(text, parse_mode="HTML")
                    else:  # CallbackQuery
                        await obj.message.answer(text, parse_mode="HTML")

                    return  # handler ishlamaydi

            except Exception as e:
                print(f"[SUBSCRIBE ERROR] {channel}: {e}")
                continue

        # Agar barcha kanallarga obuna bo‘lsa
        return await handler(event, data)
