from datetime import datetime

from django.db import models


class Notification(models.Model):
    """Модель для хранения уведомлений."""

    users: list[models.Model] = models.ManyToManyField(
        verbose_name="Пользователи",
        to="users.User",
        related_name="notifications",
    )
    subject: str = models.CharField(verbose_name="Тема", max_length=255)
    message: str = models.TextField(verbose_name="Сообщение")
    created_at: datetime = models.DateTimeField(verbose_name="Дата создания", auto_now_add=True)

    class Meta:
        verbose_name: str = "Уведомление"
        verbose_name_plural: str = "Уведомления"
        ordering: tuple[str, ...] = ("-created_at",)

    def __str__(self) -> str:
        return self.subject
