from django.contrib import admin
from django.http import HttpRequest

from notifications.models import NotificationLog


@admin.register(NotificationLog)
class NotificationLogAdmin(admin.ModelAdmin):
    """Административная панель для работы с логами уведомлений."""

    list_select_related: tuple[str, ...] = ("notification", "user")
    list_filter: tuple[str, ...] = ("status", "notification_type", "created_at")
    raw_id_fields: tuple[str, ...] = ("notification", "user")
    list_display: tuple[str, ...] = (
        "notification",
        "user",
        "notification_type",
        "status",
        "created_at",
    )
    search_fields: tuple[str, ...] = (
        "notification__subject",
        "user__username",
        "user__email",
        "error_message",
    )

    def has_add_permission(self, request: HttpRequest) -> bool:
        """Запрет на добавление уведомлений."""
        return False

    def has_change_permission(
        self,
        request: HttpRequest,
        obj: NotificationLog | None = None,
    ) -> bool:
        """Запрет на изменение уведомлений."""
        return False

    def has_delete_permission(
        self,
        request: HttpRequest,
        obj: NotificationLog | None = None,
    ) -> bool:
        """Запрет на удаление уведомлений."""
        return False
