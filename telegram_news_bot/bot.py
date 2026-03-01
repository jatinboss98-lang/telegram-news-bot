import schedule
import time
import asyncio
from telegram import Update, Bot
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8783141755:AAENHrdezwd3Uuwi8YW1vvUT38VCTd1LTUE"
CHANNEL_ID = "@hirone_mh39"

bot = Bot(token=TOKEN)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Namaste 🙏\n/news likho aur newspaper pao")

async def news(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📰 Lokmat\nhttps://example.com/lokmat.pdf")
    await update.message.reply_text("📰 Sakal\nhttps://example.com/sakal.pdf")
    await update.message.reply_text("📰 Pudhari\nhttps://example.com/pudhari.pdf")

def auto_news():
    asyncio.run(bot.send_message(chat_id=CHANNEL_ID, text="📰 Good Morning\nAaj ka newspaper"))

schedule.every().day.at("07:00").do(auto_news)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("news", news))

print("Bot chal raha hai...")

import threading
def run_schedule():
    while True:
        schedule.run_pending()
        time.sleep(1)

threading.Thread(target=run_schedule).start()

app.run_polling()