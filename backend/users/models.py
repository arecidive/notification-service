from django.apps import apps
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import UserManager as BaseUserManager
from django.db import models


class UserManager(BaseUserManager):
    """Класс представляет менеджер для работы с пользователем."""

    def _create_user(self, username: str, password: str, **extra_fields) -> AbstractUser:
        """Создание и сохранение пользователя с указанным именем пользователя и паролем."""
        if not username:
            raise ValueError("Необходимо указать имя пользователя")

        GlobalUserModel: AbstractUser = apps.get_model(
            self.model._meta.app_label,
            self.model._meta.object_name,
        )

        username: str = GlobalUserModel.normalize_username(username)
        user: AbstractUser = self.model(username=username, **extra_fields)
        user.password = make_password(password)

        user.save(using=self._db)
        return user

    def create_user(
        self,
        username: str,
        password: str | None = None,
        **extra_fields,
    ) -> AbstractUser:
        """Создание и сохранение обычного пользователя."""
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        return self._create_user(username, password, **extra_fields)

    def create_superuser(
        self,
        username: str,
        password: str | None = None,
        **extra_fields,
    ) -> AbstractUser:
        """Создание и сохранение суперпользователя."""
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Суперпользователь должен иметь is_staff = True")

        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Суперпользователь должен иметь is_superuser = True")

        return self._create_user(username, password, **extra_fields)


class User(AbstractUser):
    """Модель для хранения пользователя."""

    email: str = models.EmailField(verbose_name="Адрес электронной почты", blank=True)
    phone: str = models.CharField(verbose_name="Номер телефона", blank=True, max_length=20)
    telegram_id: int = models.PositiveBigIntegerField(
        verbose_name="Идентификатор в Telegram",
        blank=True,
        null=True,
        unique=True,
    )

    REQUIRED_FIELDS: list[str] = []

    objects: models.Manager = UserManager()

    class Meta:
        verbose_name: str = "Пользователь"
        verbose_name_plural: str = "Пользователи"

    def __str__(self) -> str:
        return self.username
