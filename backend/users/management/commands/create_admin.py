from django.core.management.base import BaseCommand, CommandParser

from users.models import User


class Command(BaseCommand):
    """Команда для создания суперпользователя (администратора)."""

    help: str = "Создает суперпользователя с указанным именем и паролем"

    def add_arguments(self, parser: CommandParser) -> None:
        """Определяет аргументы командной строки."""
        parser.add_argument("--username", type=str, required=True, help="Имя администратора")
        parser.add_argument("--password", type=str, required=True, help="Пароль администратора")

    def handle(self, *args, **options) -> None:
        """Выполняет команду создания суперпользователя."""
        username: str = options.get("username")
        password: str = options.get("password")

        if User.objects.filter(username=username).exists():
            self.stdout.write(self.style.WARNING(f"Пользователь с именем {username} уже существует"))
            return

        User.objects.create_superuser(username=username, password=password)
        self.stdout.write(self.style.SUCCESS(f"Администратор {username} успешно создан"))
