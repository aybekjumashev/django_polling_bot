from django.core.management.base import BaseCommand
from django.conf import settings
import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from .db_requests import create_user, get_all_users_count


bot = Bot(token=settings.BOT_TOKEN)
dp = Dispatcher()




@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    user_id = message.from_user.id
    username = message.from_user.username
    full_name = message.from_user.full_name

    user, created = await create_user(user_id, username, full_name)

    if created:
        text = f"Xosh keldińiz, {full_name}! Siz bazaǵa qosıldıńız."
    else:
        text = f"Qayta kóriskenimnen quwanıshlıman, {full_name}!"

    await message.answer(text)


@dp.message(F.text == "Statistika")
async def send_stats(message: types.Message):
    count = await get_all_users_count()
    await message.answer(f"Botta jámi {count} paydalanıwshı bar.")









class Command(BaseCommand):
    help = 'Telegram bottı Polling rejiminde iske túsiriw'

    def handle(self, *args, **kwargs):
        logging.basicConfig(level=logging.INFO)
        self.stdout.write(self.style.SUCCESS('Bot iske tústi...'))

        asyncio.run(dp.start_polling(bot))