
import os
import requests
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 مرحباً بك في Krypton FF\n\n"
        "أرسل /check لفحص حساب Free Fire."
    )

async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["waiting_id"] = True
    await update.message.reply_text(
        "🔎 أرسل الآن ID اللاعب:"
    )

async def receive_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.user_data.get("waiting_id"):
        return

    player_id = update.message.text.strip()
    context.user_data["waiting_id"] = False

    if not player_id.isdigit():
        await update.message.reply_text("❌ ID غير صالح، أرسل أرقامًا فقط.")
        return

    await update.message.reply_text(
        f"⏳ جارٍ البحث عن معلومات اللاعب:\n"
        f"🆔 ID: {player_id}\n\n"
        "⚠️ لم يتم ربط API الفحص بعد."
    )

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("check", check))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, receive_id))
    app.run_polling()

if __name__ == "__main__":
    main()
