
import os
from flask import Flask, request
import telebot
from telebot import types

TOKEN = os.environ.get("TOKEN")
RENDER_URL = os.environ.get("RENDER_EXTERNAL_URL")

if not TOKEN:
    raise RuntimeError("TOKEN not found")

if not RENDER_URL:
    raise RuntimeError("RENDER_EXTERNAL_URL not found")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return "Berkana Study Bot is running!", 200


@app.route("/webhook", methods=["POST"])
def webhook():
    if not request.is_json:
        return "Invalid request", 400

    update = types.Update.de_json(request.get_json())
    bot.process_new_updates([update])
    return "OK", 200


@bot.message_handler(commands=["start"])
def start(message):
    keyboard = types.InlineKeyboardMarkup(row_width=1)

    keyboard.add(
        types.InlineKeyboardButton(
            "🌐 Наш сайт",
            url="https://berkana-study.netlify.app/"
        ),
        types.InlineKeyboardButton(
            "📅 Записаться",
            url="https://t.me/berkanastudy"
        ),
        types.InlineKeyboardButton(
            "⭐ Отзывы",
            callback_data="reviews"
        )
    )

    bot.send_message(
        message.chat.id,
        "🖤💗 Добро пожаловать в Berkana Study!\n\n"
        "Салон красоты. Выберите нужный раздел:",
        reply_markup=keyboard
    )


@bot.callback_query_handler(func=lambda call: call.data == "reviews")
def reviews(call):
    bot.answer_callback_query(
        call.id,
        "Раздел отзывов скоро появится! 💗"
    )


if __name__ == "__main__":
    bot.remove_webhook()
    bot.set_webhook(url=RENDER_URL.rstrip("/") + "/webhook")

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )

