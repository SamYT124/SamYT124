from typing import Final
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN: Final = "8069667903:AAH3Dv-tNfjt6TnyBTUSFLLdh25H1gjei8Q"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! I'm server bomber. I bomb servers by spamming messages and ruining their group chat! Type (bomb_s) to activate!")

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if "bomb_s" in text:
        for i in range(1, 101):
            await update.message.reply_text("THIS IS A BOMB!")
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

    app.run_polling()

if __name__ == "__main__":
    main()