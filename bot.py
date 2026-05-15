from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = "8176066323:AAHVLT-EYGXwl7PVc0SGZH5igF9ZB2jOeQw" 

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):

    container = update.message.text.strip().upper()

    reply = f"""
Container: {container}

Status: In Transit
ETA: 18 May 2026
Current Port: Singapore
"""

    await update.message.reply_text(reply)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT, handle))

print("Bot running...")

app.run_polling()