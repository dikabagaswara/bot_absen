from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    PollAnswerHandler,
)
from datetime import datetime
import pytz

BOT_TOKEN = "ISI_TOKEN_BOT_KAMU"

poll_id_storage = {}

async def absen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    jakarta_tz = pytz.timezone("Asia/Jakarta")
    today_date = datetime.now(jakarta_tz).strftime("%d %b %Y")

    message = await update.message.reply_poll(
        question=f"DAFTAR HADIR EDDM {today_date}",
        options=["WFO", "WFH", "CUTI", "SAKIT", "IZIN"],
        type="regular",
        is_anonymous=False,
    )

    poll_id_storage[message.poll.id] = update.effective_chat.id

async def handle_poll_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    answer = update.poll_answer

    if answer.poll_id in poll_id_storage and answer.option_ids:
        user_name = answer.user.first_name
        chosen_option = answer.option_ids[0]
        chat_id = poll_id_storage[answer.poll_id]

        if chosen_option == 2:
            await context.bot.send_message(
                chat_id=chat_id,
                text=f"Enjoy your break, {user_name}!",
            )
        elif chosen_option == 3:
            await context.bot.send_message(
                chat_id=chat_id,
                text=f"Get well soon, {user_name}!",
            )

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("absen", absen))
    app.add_handler(PollAnswerHandler(handle_poll_answer))

    print("Bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()