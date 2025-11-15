import logging
import os

from dotenv import load_dotenv
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

# Configurar logs
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Cargar token del .env
load_dotenv()
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


def start(update, context):
    """Responde al comando /start"""
    update.message.reply_text(
        "👋 Hola, soy un bot de prueba (sin asyncio).\n"
        "Envíame cualquier mensaje y te lo devolveré."
    )


def echo(update, context):
    """Responde repitiendo el texto del usuario"""
    texto = update.message.text
    logger.info(f"Mensaje recibido: {texto}")
    update.message.reply_text(f"Eco: {texto}")


def main():
    if not TELEGRAM_BOT_TOKEN:
        raise RuntimeError("Falta TELEGRAM_BOT_TOKEN en el archivo .env")

    # Crear Updater y Dispatcher
    updater = Updater(token=TELEGRAM_BOT_TOKEN, use_context=True)
    dp = updater.dispatcher

    # Handlers
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, echo))

    logger.info("Bot eco (sync) iniciado. Esperando mensajes...")

    # Inicia el long polling (bloqueante, sin asyncio)
    updater.start_polling()
    updater.idle()


if __name__ == "__main__":
    main()
