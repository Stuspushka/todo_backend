# ToDo Backend Task

Телеграм-бот для управления задачами с бекендом на Django.

## Запуск проекта

1. Скопируйте .env.example в .env:
```bash
cp .env.example .env

    Отредактируйте .env файл, добавьте ваш TELEGRAM_BOT_TOKEN

    Запустите проект:

bash

docker-compose up --build

    Примените миграции:

bash

docker-compose exec django python manage.py migrate

    Создайте суперпользователя (опционально):

bash

docker-compose exec django python manage.py createsuperuser

Доступ к сервисам

    Django Admin: http://localhost:8000/admin

    API: http://localhost:8000/api/

    Телеграм бот: найдите бота по username

Использование

    Найдите бота в Telegram

    Начните с команды /start

    Используйте меню для управления задачами

Особенности

    Snowflake ID для всех сущностей

    Часовой пояс America/Adak

    Уведомления через Celery

    Интеграция Django + Aiogram
    EOF

echo "✅ Проект успешно создан в директории $PROJECT_DIR!"
echo "📋 Следующие шаги:"
echo "1. cd $PROJECT_DIR
