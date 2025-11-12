from django.contrib import admin, messages
from django.forms import Form
from django.http import HttpRequest

from notifications.models import Notification
from notifications.tasks import send_notification_to_users


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    """Административная панель для работы с уведомлениями."""

    list_display: tuple[str, ...] = ("subject", "created_at")
    list_filter: tuple[str, ...] = ("created_at",)
    search_fields: tuple[str, ...] = ("subject", "message")
    filter_horizontal: tuple[str, ...] = ("users",)
    fields: tuple[str, ...] = ("subject", "message", "users", "created_at")
    readonly_fields: tuple[str, ...] = ("created_at",)

    def save_model(self, request: HttpRequest, obj: Notification, form: Form, change: bool) -> None:
        """Сохранение записи уведомления вместе с отправкой уведомлений пользователям."""
        super().save_model(request, obj, form, change)
        send_notification_to_users.delay(obj.id)
        messages.success(
            request=request,
            message="Отправка уведомления запущена для выбранных пользователей.",
        )

    def has_change_permission(self, request: HttpRequest, obj: Notification | None = None) -> bool:
        """Запрет на изменение уведомлений."""
        return False

    def has_delete_permission(self, request: HttpRequest, obj: Notification | None = None) -> bool:
        """Запрет на удаление уведомлений."""
        return False
