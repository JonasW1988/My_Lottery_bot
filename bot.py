import os
import json
import logging
import telebot
from telebot import types

# Set TELEGRAM_BOT_TOKEN as an environment variable for safety.
# Fallback to placeholder only for local testing (replace before deploying).
TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "PUT_YOUR_BOT_TOKEN_HERE")

# Web app URL (must be https when used in production)
WEB_APP_URL = "https://yourusername.github.io/lottery-app/"

bot = telebot.TeleBot(TOKEN)

# Optional: configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    # Web App info that will open the hosted web app
    web_app_info = types.WebAppInfo(url=WEB_APP_URL)
    item1 = types.KeyboardButton("🚀 አፑን ክፈት", web_app=web_app_info)
    markup.add(item1)

    bot.send_message(
        message.chat.id,
        "ሰላም! ዕጣ ለመሳተፍ ከታች ያለውን በተን ይጫኑ።",
        reply_markup=markup
    )

# Handle data returned from the web app
@bot.message_handler(content_types=['web_app_data'])
def get_data_from_webapp(message):
    raw = message.web_app_data.data  # this is usually a string (often JSON)
    logger.info("Received web_app_data from %s: %s", message.chat.id, raw)

    # Try to parse JSON, otherwise treat as plain string
    try:
        payload = json.loads(raw)
        # Example: if your web app returns {"selected_num": 5}
        selected_num = payload.get("selected_num") or payload.get("number") or payload
    except (ValueError, TypeError):
        # Not JSON — use raw string
        selected_num = raw

    bot.send_message(
        message.chat.id,
        f"ተቀብለናል! የመረጡት ቁጥር: {selected_num} ነው። እባክዎ ክፍያ ይፈጽሙ።"
    )

if __name__ == "__main__":
    try:
        logger.info("Starting bot...")
        # Use infinity_polling so it continues after exceptions
        bot.infinity_polling()
    except Exception as e:
        logger.exception("Bot stopped with exception: %s", e)