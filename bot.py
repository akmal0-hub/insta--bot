import os
import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler

TOKEN = "8672114822:AAHUPS661kpqsNy-1yx4t8ZU-_PSy65xg-w"

CHANNELS = [
    "@my_life_0812",
    "@Englishlife06_07",
    "@ingilisgramatikasi"
]

async def check_subscription(user_id, bot):
    for channel in CHANNELS:
        member = await bot.get_chat_member(channel, user_id)
        if member.status in ["left", "kicked"]:
            return False
    return True

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not await check_subscription(user_id, context.bot):
        buttons = [
            [InlineKeyboardButton("1-kanal", url="https://t.me/my_life_0812")],
            [InlineKeyboardButton("2-kanal", url="https://t.me/Englishlife06_07")],
            [InlineKeyboardButton("3-kanal", url="https://t.me/ingilisgramatikasi")],
            [InlineKeyboardButton("✅ Tekshirish", callback_data="check")]
        ]
        await update.message.reply_text(
            "Botdan foydalanish uchun barcha kanallarga obuna bo‘ling:",
            reply_markup=InlineKeyboardMarkup(buttons)
        )
        return
    await update.message.reply_text("Instagram link yuboring 📥")

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if await check_subscription(query.from_user.id, context.bot):
        await query.message.reply_text("Instagram link yuboring 📥")
    else:
        await query.message.reply_text("Hali ham obuna bo‘lmagansiz ❌")

async def download(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not await check_subscription(user_id, context.bot):
        await update.message.reply_text("Avval kanallarga obuna bo‘ling ❌")
        return
    url = update.message.text
    if "instagram.com" not in url:
        return
    await update.message.reply_text("⏳ Yuklanmoqda...")
    try:
        api = f"https://api.sssinstagram.com/download?url={url}"
        r = requests.get(api)
        data = r.json()
        video_url = data["video"]
        await update.message.reply_video(video_url)
    except:
        await update.message.reply_text("❌ Video yuklab bo‘lmadi.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download))
app.add_handler(CallbackQueryHandler(button))
app.run_polling()
