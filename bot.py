import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Render-এর Environment Variable থেকে টোকেন নেওয়া হবে (নিরাপত্তার জন্য)
# লোকাল টেস্টের জন্য নিচের "YOUR_BOT_TOKEN_HERE" এর জায়গায় আপনার টোকেন বসাতে পারেন
TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# /start কমান্ডের রিপ্লাই
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_first_name = update.effective_user.first_name
    await update.message.reply_text(
        f"আসসালামু আলাইকুম {user_first_name}! আমি আপনার টেলিগ্রাম বট।\n"
        f"আমি এখন অনলাইনে আছি। সাহায্য পেতে /help লিখুন।"
    )

# /help কমান্ডের রিপ্লাই
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ব্যবহারযোগ্য কমান্ডগুলো:\n"
        "/start - বট চালু করতে\n"
        "/help - সাহায্য পেতে\n"
        "অথবা আমাকে যেকোনো মেসেজ পাঠান!"
    )

# যেকোনো সাধারণ টেক্সট মেসেজের রিপ্লাই
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text(f"আপনি লিখেছেন: {text}")

if __name__ == '__main__':
    print("বট চালু হচ্ছে...")
    app = ApplicationBuilder().token(TOKEN).build()

    # কমান্ড ও মেসেজ হ্যান্ডলার যুক্ত করা
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # বট চালানো (Polling মোডে)
    app.run_polling()
