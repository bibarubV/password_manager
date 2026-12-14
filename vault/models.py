from django.conf import settings
from django.db import models

class Credential(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="credentials")
    title = models.CharField("Сервис", max_length=120)
    url = models.URLField("URL", blank=True)
    username = models.CharField("Логин / E-mail", max_length=150)
    encrypted_password = models.TextField("Зашифрованный пароль")
    encrypted_totp_secret = models.TextField("Зашифрованный TOTP-секрет", blank=True)
    notes = models.TextField("Заметки", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self):
        return f"{self.title} ({self.username})"
