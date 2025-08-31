# bot_main.py
import os
import logging
import requests
import telebot
from telebot.types import Message
from dotenv import load_dotenv

# --- логирование ---
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("dj07.bot")

# --- конфиг ---
load_dotenv()  # читает .env в корне
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/api").rstrip("/")

if not BOT_TOKEN:
    raise RuntimeError("TELEGRAM_BOT_TOKEN не найден в .env")

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")


def api_post(path: str, payload: dict) -> requests.Response:
    url = f"{API_URL}/{path.lstrip('/')}"
    return requests.post(url, json=payload, timeout=5)


def api_get(path: str) -> requests.Response:
    url = f"{API_URL}/{path.lstrip('/')}"
    return requests.get(url, timeout=5)


@bot.message_handler(commands=["start"])
def handle_start(message: Message):
    """Регистрация пользователя через API."""
    data = {"user_id": message.from_user.id, "username": message.from_user.username or ""}
    try:
        resp = api_post("/register/", data)
        if resp.status_code == 201:
            bot.send_message(message.chat.id, "✅ Вы успешно зарегистрированы!")
        elif resp.status_code == 200:
            bot.send_message(message.chat.id, "ℹ️ Вы уже зарегистрированы.")
        else:
            bot.send_message(message.chat.id, f"⚠️ Ошибка регистрации ({resp.status_code}).")
    except requests.exceptions.RequestException:
        bot.send_message(message.chat.id, "❌ API недоступен. Проверь, что Django запущен.")


@bot.message_handler(commands=["myinfo"])
def handle_myinfo(message: Message):
    """Получение данных о себе через API."""
    try:
        resp = api_get(f"/user/{message.from_user.id}/")
        if resp.status_code == 200:
            j = resp.json()
            text = (
                "🧾 Ваша регистрация:\n"
                f"• Telegram ID: <code>{j.get('user_id')}</code>\n"
                f"• username: <b>{j.get('username') or '—'}</b>\n"
                f"• created_at: <code>{j.get('created_at')}</code>"
            )
            bot.send_message(message.chat.id, text, parse_mode="HTML")
        elif resp.status_code == 404:
            bot.send_message(message.chat.id, "❗ Вы ещё не зарегистрированы. Введите /start.")
        else:
            bot.send_message(message.chat.id, f"⚠️ Ошибка API ({resp.status_code})")
    except requests.exceptions.RequestException:
        bot.send_message(message.chat.id, "🚨 Сервер недоступен. Проверь, что Django запущен.")



@bot.message_handler(commands=["help"])
def handle_help(message: Message):
    bot.send_message(message.chat.id, "Команды: /start — регистрация, /myinfo — мои данные")


if __name__ == "__main__":
    log.info("Запуск бота (long polling)...")
    bot.infinity_polling(skip_pending=True, allowed_updates=telebot.util.update_types)
