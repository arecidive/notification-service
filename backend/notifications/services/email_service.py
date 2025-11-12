from typing import Optional

from django.conf import settings
from django.core.mail import send_mail

from notifications.services.base import BaseNotificationService
from users.models import User


class EmailService(BaseNotificationService):
    """Сервис для отправки уведомлений по электронной почте."""

    # Ошибки при попытке отправить уведомление через почтовый сервис
    NOT_SET_EMAIL_USER_ERROR: str = "У пользователя отсутствует адрес электронной почты"

    @classmethod
    def send(cls, user: User, subject: str, message: str) -> tuple[bool, Optional[str]]:
        """Отправка уведомления пользователю на адрес электронной почты."""
        if not user.email:
            return False, cls.NOT_SET_EMAIL_USER_ERROR

        try:
            send_mail(
                subject=subject,
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
                fail_silently=False,
            )
            return True, None

        except Exception as e:
            return False, str(e)
