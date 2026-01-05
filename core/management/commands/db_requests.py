from asgiref.sync import sync_to_async
from core.models import TelegramUser


@sync_to_async
def create_user(telegram_id, username, full_name):
    user, created = TelegramUser.objects.get_or_create(
        telegram_id=telegram_id,
        defaults={
            'username': username,
            'full_name': full_name
        }
    )
    return user, created

@sync_to_async
def get_all_users_count():
    return TelegramUser.objects.count()