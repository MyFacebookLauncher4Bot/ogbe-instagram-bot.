
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")
INSTAGRAM_URL = "https://www.instagram.com/"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📸 Open Instagram", url=INSTAGRAM_URL)]
    ]

    await update.message.reply_text(
        "Welcome to OgbeInstagramBot! ❤️\n\n"
        "Open Instagram directly from Telegram "
        "with just one tap.\n\n"
        "Tap the button below to continue.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def instagram(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📸 Open Instagram", url=INSTAGRAM_URL)]
    ]
    await update.message.reply_text(
        "Tap below to open Instagram:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "OgbeInstagramBot Help ❤️\n\n"
        "/start - Start the bot\n"
        "/instagram - Open Instagram\n"
        "/help - Get help\n"
        "/about - About this bot"
    )

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "OgbeInstagramBot 📸\n"
        "Your quick link to Instagram inside Telegram."
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN environment variable is missing")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("instagram", instagram))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("about", about))

    print("OgbeInstagramBot is running!")
    app.run_polling()

if __name__ == "__main__":
    main()
    
