# Django + Telegram Bot (DJ07)

Учебный проект: REST API на Django + Telegram-бот на `pyTelegramBotAPI` (telebot).
Бот регистрирует пользователя в БД и по команде `/myinfo` возвращает его данные.

## Стек
- Python 3.11+ / 3.13
- Django 5.x
- Django REST Framework
- python-dotenv
- pyTelegramBotAPI (`telebot`)
- (опционально) django-cors-headers

## Функции
- `POST /api/register/` — регистрирует Telegram-пользователя (user_id + username).
- `GET  /api/user/<user_id>/` — возвращает данные пользователя.
- Бот:
  - `/start` — регистрирует пользователя через API;
  - `/myinfo` — присылает в чат данные пользователя.

---

## Установка и запуск (локально)

### 1) Клонирование и окружение
```bash
git clone <ваш-репозиторий> djangobot
cd djangobot
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
