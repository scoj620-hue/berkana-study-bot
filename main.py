
import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("TOKEN")

if not TOKEN:
    raise RuntimeError("Не найдена переменная TOKEN в настройках Render")

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    keyboard = InlineKeyboardMarkup(row_width=1)

    keyboard.add(
        InlineKeyboardButton(
            "🌐 Наш сайт",
            url="https://berkana-study.netlify.app/"
        ),
        InlineKeyboardButton(
            "📅 Записаться",
            url="https://t.me/berkanastudy"
        ),
        InlineKeyboardButton(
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
        "Раздел отзывов скоро появится!"
    )


print("Berkana Study bot is running!")
bot.infinity_polling(skip_pending=True)
