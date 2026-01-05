from django.contrib import admin
from .models import TelegramUser

@admin.register(TelegramUser)
class TelegramUserAdmin(admin.ModelAdmin):
    list_display = ('telegram_id', 'username', 'full_name', 'created_at')
    search_fields = ('username', 'full_name')
    readonly_fields = ('created_at',)