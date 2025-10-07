from telegram import Bot
import os

bot = Bot(token=os.getenv("TELEGRAM_TOKEN"))
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def enviar_mensagem(texto):
    bot.send_message(chat_id=CHAT_ID, text=texto)