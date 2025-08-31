from django.db import models

class TelegramUser(models.Model):
    user_id = models.BigIntegerField(unique=True)              # Telegram ID
    username = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)       # когда зарегистрировали

    def __str__(self):
        return f"{self.username or 'no_username'} ({self.user_id})"
