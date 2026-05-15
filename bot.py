from flask import Flask
from threading import Thread
import asyncio

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    filters,
    ContextTypes
)

from playwright.async_api import async_playwright

TOKEN = "8176066323:AAHVLT-EYGXwl7PVc0SGZH5igF9ZB2jOeQw" 

# ---------- TRACK CONTAINER ---------- #

async def track_container(container):

    prefix = container[:4].upper()

    async with async_playwright() as p:

        browser = await p.chromium.launch(headless=True)

        page = await browser.new_page()

        # MSC
        if prefix == "MSCU":

            url = f"https://www.msc.com/en/track-a-shipment?search={container}"

        # CMA CGM
        elif prefix == "CGMU":

            url = f"https://www.cma-cgm.com/ebusiness/tracking/search?SearchBy=Container&Reference={container}"

        # Maersk
        elif prefix == "MAEU":

            url = f"https://www.maersk.com/tracking/{container}"

        else:

            await browser.close()

            return "Shipping line not supported yet."

        await page.goto(url, timeout=60000)

        await page.wait_for_timeout(7000)

        text = await page.locator("body").inner_text()

        await browser.close()

        return text[:3000]

# ---------- TELEGRAM HANDLER ---------- #

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):

    container = update.message.text.strip().upper()

    await update.message.reply_text("Tracking container...")

    try:

        result = await track_container(container)

        await update.message.reply_text(result)

    except Exception as e:

        await update.message.reply_text(f"Error: {str(e)}")

# ---------- RUN TELEGRAM BOT ---------- #

async def run_bot():

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle)
    )

    print("Telegram bot running...")

    await app.initialize()
    await app.start()

    await app.bot.delete_webhook(drop_pending_updates=True)

    await app.updater.start_polling()

    while True:
        await asyncio.sleep(1000)

def start_bot():
    asyncio.run(run_bot())

# ---------- FLASK SERVER ---------- #

web_app = Flask(__name__)

@web_app.route("/")
def home():
    return "Bot is running!"

# ---------- START EVERYTHING ---------- #

Thread(target=start_bot).start()

web_app.run(host="0.0.0.0", port=10000)
