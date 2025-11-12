from django.db.models import TextChoices


class NotificationType(TextChoices):
    """Класс для хранения констант типов уведомлений."""

    EMAIL: tuple[str, str] = "email", "Адрес электронной почты"
    SMS: tuple[str, str] = "sms", "SMS"
    TELEGRAM: tuple[str, str] = "telegram", "Telegram"


class NotificationStatus(TextChoices):
    """Класс для хранения констант статусов уведомлений."""

    PENDING: tuple[str, str] = "pending", "Ожидает отправки"
    SENT: tuple[str, str] = "sent", "Отправлено"
    FAILED: tuple[str, str] = "failed", "Не удалось отправить"
