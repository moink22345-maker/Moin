import os
import asyncio
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# লগিং সেটআপ
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Environment variable থেকে BOT_TOKEN নেওয়া হচ্ছে
BOT_TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message:
        await update.message.reply_text("হ্যালো! আপনার বটটি সফলভাবে চালু হয়েছে।")


async def main() -> None:
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN environment variable সেট করা হয়নি!")

    application = ApplicationBuilder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))

    await application.initialize()
    await application.start()
    if application.updater:
        await application.updater.start_polling()
    logger.info("বটটি সফলভাবে চলছে...")

    stop_event = asyncio.Event()
    await stop_event.wait()


if __name__ == "__main__":
    asyncio.run(main())
