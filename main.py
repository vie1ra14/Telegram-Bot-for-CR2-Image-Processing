from imagechanger import convertRAWtoJPG
from pathlib import Path
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler
from shutil import rmtree
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()


TOKEN = os.getenv("TOKEN")
PATH_IMAGE = Path(__file__).parent / "photos"


async def get_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id  # type: ignore
    print(f"Chat ID: {chat_id}")


async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.effective_chat.id  # type: ignore
    message_id = update.effective_message.message_id  # type: ignore

    await context.bot.delete_message(chat_id=chat_id,
                                     message_id=message_id)
    application.stop_running()


async def uploadJPG(update: Update, context: ContextTypes.DEFAULT_TYPE):
    folder = PATH_IMAGE
    os.makedirs(folder, exist_ok=True)
    chat_id = update.effective_chat.id  # type:ignore
    thread_id = update.effective_message.message_thread_id  # type:ignore
    message_id = update.effective_message.message_id  # type:ignore

    await context.bot.delete_message(chat_id=chat_id,
                                     message_id=message_id)

    for root, dirs, files in os.walk(folder):
        for file in files:
            if not file.lower().endswith((".jpg", ".png", ".jpeg")):
                continue
            input_path = Path(root) / file

            with open(input_path, 'rb') as f:
                await context.bot.send_document(chat_id=chat_id, document=f,
                                                read_timeout=60,
                                                write_timeout=60,
                                                message_thread_id=thread_id)
            Path.unlink(input_path)
            await asyncio.sleep(0.5)


async def upload(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pasta = PATH_IMAGE
    os.makedirs(pasta, exist_ok=True)
    chat_id = update.effective_chat.id  # type:ignore
    thread_id = update.effective_message.message_thread_id  # type:ignore
    message_id = update.effective_message.message_id  # type:ignore

    await context.bot.delete_message(chat_id=chat_id,
                                     message_id=message_id)

    for root, dirs, files in os.walk(pasta):
        for file in files:
            if not file.lower().endswith(".cr2"):
                continue

            input_path = Path(root) / file
            jpg_path = input_path.with_suffix(".jpg")

            print(jpg_path)
            with open(jpg_path, 'rb') as f:
                await context.bot.send_photo(chat_id=chat_id, photo=f,
                                             read_timeout=60, write_timeout=60,
                                             message_thread_id=thread_id)
            await asyncio.sleep(0.5)

            print(input_path)
            with open(input_path, 'rb') as f:
                await context.bot.send_document(chat_id=chat_id, document=f,
                                                read_timeout=60,
                                                write_timeout=60,
                                                message_thread_id=thread_id)

            Path.unlink(input_path)
            Path.unlink(jpg_path)

            await asyncio.sleep(0.5)

    await update.message.reply_text("✅ Upload finalizado!")  # type: ignore

    rmtree(pasta, ignore_errors=True)

if __name__ == '__main__':
    convertRAWtoJPG()
    application = ApplicationBuilder().token(TOKEN).build()  # type: ignore

    stop_handler = CommandHandler('stop', stop)
    application.add_handler(stop_handler)

    upload_handler = CommandHandler('upload', upload)
    application.add_handler(upload_handler)

    uploadJPG_handler = CommandHandler('upjpg', uploadJPG)
    application.add_handler(uploadJPG_handler)

    id_handler = CommandHandler('getid', get_id)
    application.add_handler(id_handler)

    print("Bot working... Press Ctrl + C to stop.")
    application.run_polling()
