
import os
import tempfile
import subprocess
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.environ["BOT_TOKEN"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎬 NURSULTAN AI EDIT\n\n"
        "Маған видео жібер!\n"
        "Мен оның алғашқы 30 секундын қиып беремін."
    )

async def edit_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = await update.message.reply_text("⏳ Видео өңделіп жатыр...")
    with tempfile.TemporaryDirectory() as folder:
        source = os.path.join(folder, "input.mp4")
        output = os.path.join(folder, "edited.mp4")

        video = await update.message.video.get_file()
        await video.download_to_drive(source)

        subprocess.run([
            "ffmpeg", "-y", "-i", source,
            "-t", "30", "-c:v", "libx264",
            "-c:a", "aac", output
        ], check=True, capture_output=True)

        await update.message.reply_video(
            video=open(output, "rb"),
            caption="✅ Дайын видео!"
        )

        await msg.delete()

async def main_error(update, context):
    if update and update.message:
        await update.message.reply_text("Қате шықты. Басқа видео жіберіп көр.")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.VIDEO, edit_video))
app.add_error_handler(main_error)
app.run_polling()
