
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        with open("welcome.png", "rb") as foto:
            await update.effective_message.reply_photo(
                photo=foto,
                caption="Olá! Seja bem-vindo(a)! 🤖"
            )
    except FileNotFoundError:
        await update.effective_message.reply_text(
            "Olá! Seja bem-vindo safadinho😈
        )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

port = int(os.environ.get("PORT", 10000))
url = os.environ["RENDER_EXTERNAL_URL"]

app.run_webhook(
    listen="0.0.0.0",
    port=port,
    url_path=TOKEN,
    webhook_url=f"{url}/{TOKEN}"
)
