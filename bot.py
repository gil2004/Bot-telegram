import os

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, ContextTypes, MessageHandler, filters

from pathlib import Path
from datetime import datetime

load_dotenv()                          # lê o .env e põe o token nas variáveis de ambiente
TOKEN = os.environ["TELEGRAM_TOKEN"]
MEU_ID = int(os.environ["MEU_ID"])
pasta_notas = Path(os.environ["PASTA_NOTAS"])  # lê a variável de ambiente PASTA_NOTAS e cria um objeto Path com o caminho da pasta onde as notas serão guardadas

pasta_notas.mkdir(parents=True, exist_ok=True)  # cria a pasta de notas se ela não existir


async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:  ## função assincrona (uma função que pode ser pausada e retomada) que responde a mensagens de texto
    texto = update.message.text
    user_id = update.effective_user.id
    if user_id != MEU_ID:  # verifica se o ID do utilizador que enviou a mensagem é diferente do meu ID
        print(f"Mensagem recebida de um utilizador não autorizado: {user_id}")
        return

    agora = datetime.now()  # obtém a data e hora atual
    nome_arquivo = f"{agora:%Y-%m-%d_%H-%M}.md"  # cria um nome de arquivo com a data e hora atual
    ficheiro = pasta_notas / nome_arquivo  # cria um objeto Path com o caminho completo do arquivo de notas

    ficheiro.write_text(f"---\ncriado: {agora:%Y-%m-%d %H:%M}\norigem: telegram\ntags: [inbox]\n---\n\n{texto}", encoding="utf-8")  # escreve o texto da mensagem no arquivo de notas

    await update.message.reply_text("Nota guardada com sucesso!")  # envia uma mensagem de confirmação ao utilizador


def main() -> None:                                            ## função principal que cria o bot e adiciona o handler para responder a mensagens de texto
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))
    print("Bot a correr. Ctrl+C para parar.")
    app.run_polling()


if __name__ == "__main__":
    main()
