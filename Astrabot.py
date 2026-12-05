import os
import logging
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(level=logging.INFO)
TOKEN = os.environ.get("BOT_TOKEN")
API_BASE = "https://deep-osint-api.noobster11001.workers.dev/v1/lookup"
API_KEY = os.environ.get("API_KEY")

async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Namaste! Query bhejo, main info nikaal dunga.")

async def lookup(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.message.text.strip()
    if not query:
        await update.message.reply_text("Kuch bhejo.")
        return
    try:
        r = requests.get(API_BASE, params={"key": API_KEY, "query": query}, timeout=15)
        data = r.json()
        await update.message.reply_text(f"Result:\n{data}")
    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, lookup))
    app.run_polling()

if __name__ == "__main__":
    main()
