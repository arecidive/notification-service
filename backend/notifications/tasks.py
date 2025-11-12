from typing import Optional

from celery import shared_task
from django.db.models import QuerySet

from notifications.constants import NotificationStatus
from notifications.models import Notification, NotificationLog
from notifications.services import NotificationService
from users.models import User


@shared_task
def send_notification_to_user(user_id: int, notification_id: int) -> None:
    """Отправка уведомления пользователю.

    Если для пользователя с указанным уведомлением существует лог отправки уведомления с успешным
    статусом, то отправка не производится.
    """
    user: Optional[User] = User.objects.filter(id=user_id).first()
    if not user:
        return

    notification: Optional[Notification] = Notification.objects.filter(id=notification_id).first()
    if not notification:
        return

    notification_log, created = NotificationLog.objects.get_or_create(
        notification=notification,
        user=user,
    )
    if not created and notification_log.status == NotificationStatus.SENT:
        return

    success, error_message, notification_type = (
        NotificationService.send_notification(notification, user)
    )

    if success:
        notification_log.mark_as_sent(notification_type)
    else:
        notification_log.mark_as_failed(error_message)


@shared_task
def send_notification_to_users(notification_id: int) -> None:
    """Отправка уведомлений пользователям, которые были выбраны получателями в уведомлении."""
    notification: Optional[Notification] = Notification.objects.filter(id=notification_id).first()
    if not notification:
        return

    for user in notification.users.all():
        send_notification_to_user.delay(user.id, notification_id)


@shared_task
def retry_failed_notifications() -> None:
    """Повторная отправка неудачно отправленных уведомлений пользователям."""
    notification_logs: QuerySet[NotificationLog] = (
        NotificationLog.objects.filter(status=NotificationStatus.FAILED)
        .select_related("notification", "user")
        .values_list("notification__id", "user__id")
    )

    for notification_id, user_id in notification_logs:
        send_notification_to_user.delay(user_id, notification_id)
