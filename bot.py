



import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    caminho_foto = "file_00000000355c820eaff8632dc19a87ef.png"

    with open(caminho_foto, "rb") as foto:
        await update.effective_message.reply_photo(
            photo=foto,
            caption="Olá! Seja muito bem-vindo(a)! ❤️"
        )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()
