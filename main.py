import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]
BASE_URL = os.environ["RENDER_EXTERNAL_URL"].rstrip("/")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "🎁 Welcome to CASHPEAK Official Rewards!\n\n"
        "Hello! Your account is ready. ❤️\n\n"
        "🎁 Thank you for joining CashPeak!\n\n"
        "👇 Click below to continue."
    )

    keyboard = [[
        InlineKeyboardButton(
            "JOIN NOW ✨",
            url="https://t.me/CashPeak_bot?start=DEV73853295"
        )
    ]]

    await update.message.reply_text(
        message,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    app.run_webhook(
        listen="0.0.0.0",
        port=int(os.environ.get("PORT", "10000")),
        url_path=TOKEN,
        webhook_url=f"{BASE_URL}/{TOKEN}",
        drop_pending_updates=True
    )

if __name__ == "__main__":
    main()
    
