# ✅ ToDo Backend Task

> Telegram-бот для управления задачами с бекендом на Django.
> Включает **REST API**, асинхронные уведомления и **Docker-контейнеризацию**.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Django](https://img.shields.io/badge/Django-REST%20API-green?logo=django)
![Aiogram](https://img.shields.io/badge/Telegram-Aiogram-blue?logo=telegram)
![Docker](https://img.shields.io/badge/Docker-Compose-blue?logo=docker)

---

## 📋 Функциональность

### 🔗 Backend (Django)

* REST API для управления задачами и категориями
* Аутентификация через Telegram
* Snowflake ID для всех сущностей
* Админ-панель для управления данными
* Асинхронные уведомления через Celery
* Часовой пояс `America/Adak`

### 🤖 Telegram Bot (Aiogram)

* 📋 Просмотр задач с датами создания
* ➕ Создание задач через диалог
* 🏷 Управление категориями
* ⏰ Автоматические напоминания
* 👥 Мультипользовательская поддержка

---

## 🏗 Архитектура

```mermaid
flowchart TD
    A[Telegram Bot Aiogram] --> B[Django API REST]
    B --> C[PostgreSQL]
    B --> D[Redis]
    D --> E[Celery Worker]
```

---

## 🚀 Быстрый старт

### 🔧 Предварительные требования

* [Docker](https://www.docker.com/) и [Docker Compose](https://docs.docker.com/compose/)
* Telegram Bot Token от [@BotFather](https://t.me/BotFather)

### ⚡ Установка и запуск

1. **Клонируем проект:**

   ```bash
   git clone https://github.com/Stuspushka/todo_backend.git
   cd todo-backend-task
   cp .env.example .env
   ```

2. **Настраиваем `.env`:**

   ```env
   TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
   DB_NAME=todo_db
   DB_USER=postgres
   DB_PASSWORD=postgres
   SECRET_KEY=your-secret-key-here
   DEBUG=False
   ```

3. **Запускаем сервисы:**

   ```bash
   docker-compose up --build
   ```

4. **Применяем миграции:**

   ```bash
   docker-compose exec django python manage.py migrate
   ```

5. **Создаём суперпользователя (опционально):**

   ```bash
   docker-compose exec django python manage.py createsuperuser
   ```

---

## 📊 Доступ к сервисам

| Сервис       | URL                                                        | Описание              |
| ------------ | ---------------------------------------------------------- | --------------------- |
| Django Admin | [http://localhost:8000/admin](http://localhost:8000/admin) | Панель администратора |
| API          | [http://localhost:8000/api/](http://localhost:8000/api/)   | REST API endpoints    |
| PostgreSQL   | localhost:5432                                             | База данных           |
| Redis        | localhost:6379                                             | Кеш и брокер          |

---

## 🔧 API Endpoints

### 🔑 Аутентификация

* `POST /api/users/telegram-auth/` — вход через Telegram

### ✅ Задачи

* `GET /api/tasks/` — список задач
* `POST /api/tasks/` — создать задачу
* `GET /api/tasks/{id}/` — детали задачи
* `PUT /api/tasks/{id}/` — обновить задачу
* `DELETE /api/tasks/{id}/` — удалить задачу

### 🏷 Категории

* `GET /api/categories/` — список категорий
* `POST /api/categories/` — создать категорию

---

## 🤖 Использование бота

1. Найдите бота в Telegram
2. Отправьте `/start`
3. Используйте меню:

   * 📋 **Мои задачи**
   * ➕ **Новая задача**
   * 🏷 **Категории**
   * ℹ️ **Помощь**

**Пример:**

```
Пользователь: ➕ Новая задача
Бот: Введите название задачи:
Пользователь: Завершить проект
Бот: Введите описание задачи (или /skip):
Пользователь: /skip
Бот: ✅ Задача "Завершить проект" создана!
```

---

## ⚙️ Технические особенности

* ❄️ **Snowflake ID** — уникальные, сортируемые ID быстрее UUID
* 🌍 **Часовой пояс** America/Adak (автопереход на летнее время)
* ⏰ **Celery-уведомления**

  * каждые 5 минут — напоминания о приближающихся задачах
  * каждый час — проверка просроченных задач
  * мгновенные Telegram-уведомления

---

## 🐛 Разработка и отладка

### 📜 Логи

```bash
docker-compose logs           # все логи
docker-compose logs django    # только Django
docker-compose logs celery    # только Celery
```

### 💾 Работа с БД

```bash
docker-compose exec db psql -U postgres -d todo_db
```

### 🔄 Пересборка сервисов

```bash
docker-compose down
docker-compose up --build
```

### ⚙️ Django-команды

```bash
docker-compose exec django python manage.py shell
docker-compose exec django python manage.py createsuperuser
docker-compose exec django python manage.py collectstatic
```

---

## 📁 Структура проекта

```
todo-backend-task/
├── django_app/
│   ├── todo/
│   │   ├── core/        # Пользователи
│   │   ├── tasks/       # Задачи
│   │   ├── users/       # Аутентификация
│   │   └── utils/       # Snowflake ID
│   ├── Dockerfile
│   └── requirements.txt
├── telegram_bot/
│   ├── bot/
│   │   ├── handlers.py  # Обработчики
│   │   ├── keyboards.py # Клавиатуры
│   │   └── api_client.py# Django API клиент
│   ├── Dockerfile
│   └── requirements.txt
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## 🔒 Безопасность

* JWT-аутентификация для API
* Валидация входящих данных
* Защита от SQL-инъекций
* Секреты через `.env`

---

## 🚀 Production-развертывание

1. Настроить `.env`:

```env
DEBUG=False
SECRET_KEY=strong-production-secret
ALLOWED_HOSTS=your-domain.com
```

2. Настроить **Nginx**:

```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
    }
}
```

3. Настроить SSL-сертификаты

---

## 🤝 Разработка

### Добавление новых функций

* Создать миграции для моделей
* Добавить API endpoints
* Обновить логику бота
* Написать тесты

### Тестирование

```bash
docker-compose exec django python manage.py test
```

---

## 📞 Поддержка

* Проверить логи:

```bash
docker-compose logs
```

* Проверить сервисы:

```bash
docker-compose ps
```

* Проверить `.env`
