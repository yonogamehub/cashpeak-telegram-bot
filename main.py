import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")

JOIN_LINK = "https://t.me/CashPeak_bot?start=DEV73853295"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "🎁 Welcome to CASHPEAK Official Rewards!\n\n"
        "Hello! Welcome to CashPeak ❤️\n\n"
        "✨ Click the button below to continue.\n\n"
        "👇 Join Now!"
    )

    keyboard = [[
        InlineKeyboardButton("JOIN NOW ✨", url=JOIN_LINK)
    ]]

    await update.message.reply_text(
        message,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
  
