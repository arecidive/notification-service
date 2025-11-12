from datetime import datetime

from django.db import models
from django.utils import timezone

from notifications.constants import NotificationStatus, NotificationType


class NotificationLog(models.Model):
    """Модель для хранения логов отправки уведомлений."""

    notification: models.Model = models.ForeignKey(
        verbose_name="Уведомление",
        to="notifications.Notification",
        on_delete=models.CASCADE,
        related_name="logs",
    )
    user: models.Model = models.ForeignKey(
        verbose_name="Пользователь",
        to="users.User",
        on_delete=models.CASCADE,
        related_name="notification_logs",
    )
    notification_type: str = models.CharField(
        verbose_name="Тип уведомления",
        choices=NotificationType.choices,
        blank=True,
        max_length=20,
    )
    status: str = models.CharField(
        verbose_name="Статус",
        choices=NotificationStatus.choices,
        default=NotificationStatus.PENDING,
        max_length=20,
    )
    error_message: str = models.TextField(verbose_name="Сообщение об ошибке", blank=True)
    created_at: datetime = models.DateTimeField(verbose_name="Дата создания", auto_now_add=True)
    sent_at: datetime = models.DateTimeField(verbose_name="Дата отправки", null=True, blank=True)

    class Meta:
        verbose_name: str = "Лог отправки уведомления"
        verbose_name_plural: str = "Логи отправки уведомлений"
        ordering: tuple[str, ...] = ("-created_at",)

    def __str__(self) -> str:
        return f"{self.notification.subject} / {self.user.username} / {self.get_status_display()}"

    def mark_as_sent(self, notification_type: str) -> None:
        """Отметка уведомления как отправленного."""
        self.status = NotificationStatus.SENT
        self.notification_type = notification_type
        self.sent_at = timezone.localtime()
        self.save(update_fields=("status", "notification_type", "sent_at"))

    def mark_as_failed(self, error_message: str = "") -> None:
        """Отметка уведомления как неудачного."""
        self.status = NotificationStatus.FAILED
        self.error_message = error_message
        self.save(update_fields=("status", "error_message"))
