from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8998001512:AAGU6GFfatGX3sH8Fa4h9TPYe0v6H4mDwZY"

SPECIALTIES = {
    "MCS": "ماجستير علوم الحاسوب",
    "MWS": "ماجستير ويب",
    "MIT": "ماجستير  المعلومات",
    "EXIT" : "رجوع"
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton(name, callback_data=key)]
        for key, name in SPECIALTIES.items()
    ]

    await update.message.reply_text(
        "اختار اختصاصك 👇",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    key = query.data
    name = SPECIALTIES.get(key)

    await query.edit_message_text(
        f"📘 {name}\n\nهنا رح نحط لاحقاً: الاختبارات + PDF + الشرح"
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(handle))

app.run_polling()