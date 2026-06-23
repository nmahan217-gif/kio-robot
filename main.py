from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = "8866385288:AAHQnytiD_amMgqLKpcW12oL3Sqf3UAaXSc"
CHANNEL_ID = "@WarHistoryX"


async def publish(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message

    if not msg:
        return

    # متن
    if msg.text:
        await context.bot.send_message(
            CHANNEL_ID,
            msg.text
        )

    # عکس
    elif msg.photo:
        await context.bot.send_photo(
            CHANNEL_ID,
            msg.photo[-1].file_id,
            caption=msg.caption or ""
        )

    # ویدیو
    elif msg.video:
        await context.bot.send_video(
            CHANNEL_ID,
            msg.video.file_id,
            caption=msg.caption or ""
        )

    # فایل
    elif msg.document:
        await context.bot.send_document(
            CHANNEL_ID,
            msg.document.file_id,
            caption=msg.caption or ""
        )

    # ویس
    elif msg.voice:
        await context.bot.send_voice(
            CHANNEL_ID,
            msg.voice.file_id
        )

    # استیکر
    elif msg.sticker:
        await context.bot.send_sticker(
            CHANNEL_ID,
            msg.sticker.file_id
        )


app = Application.builder().token(TOKEN).build()

app.add_handler(
    MessageHandler(filters.ALL, publish)
)

app.run_polling()