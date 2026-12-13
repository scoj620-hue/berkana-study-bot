
import os
from flask import Flask, request
import telebot
from telebot import types

TOKEN = os.environ.get("TOKEN")
if not TOKEN:
    raise RuntimeError("TOKEN не найден в переменных окружения")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Berkana Study Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    if request.headers.get("content-type") == "application/json":
        json_string = request.get_data().decode("utf-8")
        update = types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return "OK", 200
    return "Invalid request", 400

@bot.message_handler(commands=["start"])
def start(message):
    keyboard = types.InlineKeyboardMarkup()

    keyboard.add(
        types.InlineKeyboardButton(
            "🌐 Сайт",
            url="https://berkana-study.netlify.app/"
        )
    )

    keyboard.add(
        types.InlineKeyboardButton(
            "📩 Записаться",
            url="https://t.me/berkanastudy"
        )
    )

    keyboard.add(
        types.InlineKeyboardButton(
            "⭐ Отзывы",
            callback_data="reviews"
        )
    )

    bot.send_message(
        message.chat.id,
        "Добро пожаловать в Berkana Study! 💗\n\nВыберите нужный раздел:",
        reply_markup=keyboard
    )

@bot.callback_query_handler(func=lambda call: call.data == "reviews")
def reviews(call):
    bot.answer_callback_query(
        call.id,
        "Раздел отзывов скоро появится! 💗"
    )

if __name__ == "__main__":
    render_url = os.environ.get("RENDER_EXTERNAL_URL")

    if not render_url:
        raise RuntimeError("RENDER_EXTERNAL_URL не найден")

    bot.remove_webhook()
    bot.set_webhook(url=render_url.rstrip("/") + "/webhook")

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
