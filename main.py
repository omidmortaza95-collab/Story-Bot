
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! به ربات استوری خوش آمدی 🌟\n"
        "لینک اینستاگرام را بفرست.\n"
        "این نسخه هنوز به API رسمی اینستاگرام متصل نیست."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "این نسخه آزمایشی است و هنوز امکان دانلود خودکار استوری ندارد."
    )


async def receive_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "پیامت دریافت شد ✅\n"
        "برای دریافت استوری باید اتصال رسمی Meta و مجوز لازم تنظیم شود."
    )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN تنظیم نشده است.")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, receive_message)
    )
    app.run_polling()


if __name__ == "__main__":
    main()
