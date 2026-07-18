from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

TOKEN ="8304132962:AAH8nPoB15RKNPfLUv3Q3sQ4IW0AtlbidTI"


users = {}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_id = user.id

    if user_id not in users:
        users[user_id] = {
            "name": user.first_name,
            "points": 0,
            "xp": 0,
            "level": 1,
            "bug_name": "مورچه",
            "bug_type": "🐜 مورچه",
            "power": 5,
            "defense": 5,
            "energy": 100,
            "path": None
        }

    bug = users[user_id]

    await update.message.reply_text(
        f"""🐜 به InsectDex خوش اومدی!

اولین همراهت آماده است.

🐜 نام: {bug['bug_name']}
⭐ سطح: {bug['level']}
🪙 ویزویز پوینت: {bug['points']}

برای شروع فقط بنویس:

ویز"""
    )


# سیستم ویز
async def buzz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id in users:
        users[user_id]["points"] += 10
        users[user_id]["xp"] += 5

        await update.message.reply_text(
            f"🐝 ویززززز...\n\n"
            f"🪙 +10 ویزویز پوینت گرفتی!\n"
            f"✨ +5 XP\n\n"
            f"🪙 موجودی: {users[user_id]['points']}\n"
            f"⭐ XP: {users[user_id]['xp']}"
        )


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, buzz))


print("Bot is running...")

app.run_polling()
