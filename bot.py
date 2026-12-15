
import os
from pathlib import Path

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.environ["BOT_TOKEN"]

# Localização da imagem
PASTA = Path(__file__).parent
IMAGEM = PASTA / "welcome.png"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    mensagem = (
        "Olá! Seja bem-vindo(a)! ❤️\n\n"
        "É um prazer ter você por aqui!\n"
        "Aproveite nosso espaço!"
    )

    if IMAGEM.exists():
        with IMAGEM.open("rb") as foto:
            await update.effective_message.reply_photo(
                photo=foto,
                caption=mensagem
            )
    else:
        await update.effective_message.reply_text(
            "Não consegui encontrar a imagem welcome.png. "
            "Verifique os arquivos do projeto."
        )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    print("Bot iniciado com sucesso!")

    app.run_polling()


if __name__ == "__main__":
    main()

