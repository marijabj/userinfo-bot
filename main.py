from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

BOT_NAME = "UserInfoBot"
TOKEN = os.getenv("BOT_TOKEN")

# ================= START COMMAND =================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = (
        f"Zdravo 👋 Dobrodošli u {BOT_NAME}\n\n"
        "📌 Dostupne komande:\n"
        "/help - Objašnjenje šta ovaj bot radi\n"
        "/get_user_info - Preuzmite svoj Telegram ID i korisničko ime"
    )

    await update.message.reply_text(text)


# ================= HELP COMMAND =================
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🤖 Ovo je BESPLATAN bot za informacije o korisniku.\n\n"
        "Vraća vaš Telegram ID i korisničko ime.\n"
        "Koristite /get_user_info da vidite svoje podatke."
    )
    await update.message.reply_text(text)


# ================= GET USER INFO =================
async def get_user_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    username = user.username if user.username else "N/A"

    # Copy-friendly ID message
    copy_text = f"👤 Username: @{username}\n🆔 Vaš Telegram ID: `{user.id}`"

    # Telegram supports click-to-copy for monospace code
    await update.message.reply_text(copy_text, parse_mode="Markdown")


# ================= MAIN =================
if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("get_user_info", get_user_info))

    print("Bot is running...")
    app.run_polling()
