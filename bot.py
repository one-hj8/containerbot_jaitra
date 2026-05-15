from flask import Flask
from threading import Thread

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    filters,
    ContextTypes
)

TOKEN = "8176066323:AAHVLT-EYGXwl7PVc0SGZH5igF9ZB2jOeQw" 

# -------- TELEGRAM BOT -------- #

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):

    container = update.message.text.strip().upper()

    reply = f"""
Container: {container}

Status: In Transit
ETA: 18 May 2026
Current Port: Singapore
"""

    await update.message.reply_text(reply)

def run_bot():

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(MessageHandler(filters.TEXT, handle))

    print("Telegram bot running...")

    app.run_polling()

# -------- FLASK SERVER -------- #

web_app = Flask(__name__)

@web_app.route("/")
def home():
    return "Bot is running!"

# -------- START BOTH -------- #

Thread(target=run_bot).start()

web_app.run(host="0.0.0.0", port=10000)
