from typing import Optional

from notifications.constants import NotificationType
from notifications.models import Notification
from notifications.services import EmailService, SMSService, TelegramService
from users.models import User


class NotificationService:
    """Сервис для отправки уведомлений."""

    # Порядок доставки уведомления
    NOTIFICATION_SENT_ORDER: tuple[str, ...] = (
        NotificationType.EMAIL,
        NotificationType.SMS,
        NotificationType.TELEGRAM,
    )

    @classmethod
    def send_notification(
        cls,
        notification: Notification,
        user: User,
    ) -> tuple[bool, Optional[str], Optional[str]]:
        """Отправка уведомления пользователю.

        Пробует отправить уведомление по порядку, заданном в атрибуте 'NOTIFICATION_SENT_ORDER'.
        Останавливается на первой успешной отправке.
        """
        error_messages: list[str] = []

        for notification_type in cls.NOTIFICATION_SENT_ORDER:
            success, error_message = cls._send(
                user=user,
                notification_type=notification_type,
                subject=notification.subject,
                message=notification.message,
            )

            if success:
                return True, None, notification_type

            error_messages.append(error_message)

        return False, "\n".join(error_messages), None

    @classmethod
    def _send(
        cls,
        user: User,
        notification_type: str,
        subject: str,
        message: str,
    ) -> tuple[bool, Optional[str]]:
        """Отправка уведомления переданным способом."""
        if notification_type == NotificationType.EMAIL:
            return EmailService.send(user, subject, message)

        if notification_type == NotificationType.SMS:
            return SMSService.send(user, subject, message)

        return TelegramService.send(user, subject, message)
