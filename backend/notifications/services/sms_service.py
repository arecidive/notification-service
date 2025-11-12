from typing import Any, Optional

import requests
from django.conf import settings

from notifications.services.base import BaseNotificationService
from users.models import User


class SMSService(BaseNotificationService):
    """Сервис для отправки уведомлений по SMS."""

    # Статус успешной отправки СМС
    SUCCESS_STATUS: str = "OK"

    # Ошибки при попытке отправить уведомление через SMS
    NOT_SET_PHONE_USER: str = "У пользователя отсутствует номер телефона"
    NOT_SET_SMS_SETTINGS_ERROR: str = "Отсутствуют настройки для SMS-сервиса"
    SMS_SERVICE_ERROR: str = "При отправке SMS возникла ошибка со стороны сервиса"

    @classmethod
    def send(cls, user: User, subject: str, message: str) -> tuple[bool, Optional[str]]:
        """Отправка уведомления пользователю через SMS."""
        if not user.phone:
            return False, cls.NOT_SET_PHONE_USER

        if not settings.SMS_API_KEY or not settings.SMS_API_URL:
            return False, cls.NOT_SET_SMS_SETTINGS_ERROR

        try:
            response: requests.Response = requests.get(
                url=settings.SMS_API_URL,
                params={
                    "api_id": settings.SMS_API_KEY,
                    "to": user.phone,
                    "msg": f"{subject}\n{message}",
                    "json": 1,
                },
                timeout=10,
            )
            response.raise_for_status()

            response_data: dict[str, Any] = response.json()
            if response_data.get("status") == cls.SUCCESS_STATUS:
                return True, None

            return False, cls.SMS_SERVICE_ERROR

        except Exception as e:
            return False, str(e)
