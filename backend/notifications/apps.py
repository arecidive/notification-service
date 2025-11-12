from django.apps import AppConfig


class NotificationsConfig(AppConfig):
    """Конфигурация для приложения уведомлений."""

    default_auto_field: str = "django.db.models.BigAutoField"
    name: str = "notifications"
    verbose_name: str = "Уведомления"
