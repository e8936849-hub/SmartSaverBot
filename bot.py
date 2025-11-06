import os
from telegram import Update
from telegram.ext import Updater, CommandHandler, CallbackContext

TOKEN = os.environ.get("TELEGRAM_TOKEN")
ADMIN_ID = os.environ.get("ADMIN_ID")
DEALS_FILE = "deals.txt"

if not os.path.exists(DEALS_FILE):
    with open(DEALS_FILE, "w", encoding="utf-8") as f:
        f.write("🔥 Скидка 20% на Amazon: https://amzn.to/example\n")

def start(update: Update, context: CallbackContext):
    update.message.reply_text(
        "👋 Привет! Я SmartSaverBot.\n\n"
        "Я собираю лучшие скидки и акции.\n"
        "Напиши /deals чтобы увидеть предложения 🔥"
    )

def deals(update: Update, context: CallbackContext):
    with open(DEALS_FILE, "r", encoding="utf-8") as f:
        all_deals = [line.strip() for line in f if line.strip()]
    if not all_deals:
        update.message.reply_text("Пока нет офферов 😢 Добавь их с помощью /adddeal")
        return
    import random
    random.shuffle(all_deals)
    reply = "\n\n".join(all_deals[:3])
    update.message.reply_text(f"💰 Горячие предложения:\n\n{reply}")

def adddeal(update: Update, context: CallbackContext):
    if str(update.effective_user.id) != str(ADMIN_ID):
        update.message.reply_text("⛔ Нет доступа.")
        return
    text = " ".join(context.args)
    if not text:
        update.message.reply_text("Используй формат: /adddeal текст_оффера")
        return
    with open(DEALS_FILE, "a", encoding="utf-8") as f:
        f.write(text + "\n")
    update.message.reply_text("✅ Оффер добавлен!")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("deals", deals))
    dp.add_handler(CommandHandler("adddeal", adddeal))

    port = int(os.environ.get("PORT", 8080))
    updater.start_webhook(
        listen="0.0.0.0",
        port=port,
        url_path=TOKEN,
        webhook_url=f"https://{os.environ.get('RAILWAY_STATIC_URL', '')}/{TOKEN}",
    )
    updater.idle()

if __name__ == "__main__":
    main()
