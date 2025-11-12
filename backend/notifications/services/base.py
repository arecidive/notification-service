from abc import ABC, abstractmethod
from typing import Optional

from users.models import User


class BaseNotificationService(ABC):
    """Абстрактный базовый класс для сервисов отправки уведомлений."""

    @classmethod
    @abstractmethod
    def send(cls, user: User, subject: str, message: str) -> tuple[bool, Optional[str]]:
        """Отправка уведомления пользователю."""
        pass
