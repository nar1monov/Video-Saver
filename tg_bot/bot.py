import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from downloader import download_video, download_audio

# TOKENNI O'ZGARTIR
bot = telebot.TeleBot("8529137903:AAHE44r-tkDVv6BiZZZBCjo0IrpwQXuqehs")

# Har bir userning oxirgi tashlagan linki shu yerda saqlanadi
user_links = {}


@bot.message_handler(commands=['start'])
def start(msg):
    bot.reply_to(msg,
                 "Salom! Menga Instagram / TikTok / YouTube / Facebook link tashlang.\n"
                 "Keyin Video yoki Qo‘shiq sifatida yuklab beraman 👇")


@bot.message_handler(content_types=['text'])
def get_link(msg):
    url = msg.text.strip()

    if not url.startswith("http"):
        bot.reply_to(msg, "❌ Bu URL emas. To‘g‘ri link tashlang.")
        return

    # user linkni vaqtincha saqlaymiz
    user_links[msg.chat.id] = url

    # tugmalar
    markup = InlineKeyboardMarkup()
    markup.add(
        InlineKeyboardButton("🎥 Video yuklash", callback_data="video"),
        InlineKeyboardButton("🎧 Qo‘shiq yuklash (MP3)", callback_data="audio")
    )

    bot.send_message(msg.chat.id, "Qaysi formatda yuklab beray?", reply_markup=markup)


@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    chat_id = call.message.chat.id

    if chat_id not in user_links:
        bot.answer_callback_query(call.id, "Avval link tashlang!")
        return

    url = user_links[chat_id]

    if call.data == "video":
        bot.answer_callback_query(call.id)
        bot.send_message(chat_id, "⏳ Video yuklab olinmoqda, biroz kuting...")

        try:
            filepath = download_video(url)
            with open(filepath, "rb") as f:
                bot.send_video(chat_id, f)
        except Exception as e:
            bot.send_message(chat_id, f"❌ Xato: {e}")

    elif call.data == "audio":
        bot.answer_callback_query(call.id)
        bot.send_message(chat_id, "⏳ Qo‘shiq yuklab olinmoqda...")

        try:
            filepath = download_audio(url)
            with open(filepath, "rb") as f:
                bot.send_audio(chat_id, f)
        except Exception as e:
            bot.send_message(chat_id, f"❌ Xato: {e}")


bot.infinity_polling()
