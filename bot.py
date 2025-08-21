from telegram.ext import Updater, CommandHandler

# Apna BOT TOKEN yaha paste karo (BotFather se mila hua)
TOKEN = "8454755219:AAHNPR1emfIcrOfCWZCrHHsB-clvXb7j2kg"


# /start command
def start(update, context):
    update.message.reply_text(
        "Hello Welcome To RAHUL OFFICIAL TASTING BOT👋!\n\nCommands:\n/photo → Ek photo bheje\n/video → Ek video bheje"
    )


# /photo command
def send_photo(update, context):
    chat_id = update.message.chat_id
    try:
        context.bot.send_photo(chat_id=chat_id, photo=open("photo.jpg", "rb"))
    except Exception as e:
        update.message.reply_text(f"❌ Error: {e}")


# /video command
def send_video(update, context):
    chat_id = update.message.chat_id
    try:
        context.bot.send_video(chat_id=chat_id, video=open("video.mp4", "rb"))
    except Exception as e:
        update.message.reply_text(f"❌ Error: {e}")


def main():
    # Bot setup
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    # Commands add karo
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("photo", send_photo))
    dp.add_handler(CommandHandler("video", send_video))

    # Bot start karo
    print("✅ Bot is running...")
    updater.start_polling()
    updater.idle()


if __name__ == "__main__":
    main()