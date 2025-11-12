from typing import Any, Optional

import requests
from django.conf import settings

from notifications.services.base import BaseNotificationService
from users.models import User


class TelegramService(BaseNotificationService):
    """Сервис для отправки уведомлений в Telegram."""

    # Ошибки при попытке отправить уведомление через Telegram
    NOT_SET_TELEGRAM_ID_USER: str = "У пользователя отсутствует идентификатор в Telegram"
    NOT_SET_TELEGRAM_SETTINGS_ERROR: str = "Отсутствуют настройки для Telegram-бота"
    TELEGRAM_SERVICE_ERROR: str = "При отправке сообщения возникла ошибка со стороны сервиса"

    @classmethod
    def send(cls, user: User, subject: str, message: str) -> tuple[bool, Optional[str]]:
        """Отправка уведомления пользователю в Telegram."""
        if not user.telegram_id:
            return False, cls.NOT_SET_TELEGRAM_ID_USER

        if not settings.TELEGRAM_BOT_TOKEN or not settings.TELEGRAM_URL:
            return False, cls.NOT_SET_TELEGRAM_SETTINGS_ERROR

        try:
            response: requests.Response = requests.get(
                url=settings.TELEGRAM_URL,
                params={
                    "chat_id": user.telegram_id,
                    "text": f"{subject}\n{message}",
                },
                timeout=10,
            )
            response.raise_for_status()

            response_data: dict[str, Any] = response.json()
            if response_data.get("ok"):
                return True, None

            return False, cls.TELEGRAM_SERVICE_ERROR

        except Exception as e:
            return False, str(e)
