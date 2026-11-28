
import os
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    BotCommand,
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

def main_menu():
    keyboard = [
        [
            InlineKeyboardButton("🤖 الذكاء الاصطناعي", callback_data="ai"),
            InlineKeyboardButton("🎨 البحث عن الصور", callback_data="images"),
        ],
        [
            InlineKeyboardButton("🔗 فحص الروابط", callback_data="links"),
            InlineKeyboardButton("📱 معلومات الجهاز", callback_data="device"),
        ],
        [
            InlineKeyboardButton("🧠 لعبة الذكاء", callback_data="games"),
            InlineKeyboardButton("🎵 الأغاني", callback_data="music"),
        ],
        [
            InlineKeyboardButton("🌙 تفسير الأحلام", callback_data="dreams"),
            InlineKeyboardButton("⚙️ الخدمات", callback_data="services"),
        ],
        [
            InlineKeyboardButton("📞 التواصل مع الإدارة", callback_data="contact"),
            InlineKeyboardButton("ℹ️ حول REFO", callback_data="about"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🖤 أهلاً بك في REFO BOT\n\n"
        "مرحباً بك في عالم الخدمات الذكية والإبداع.\n"
        "اختر الخدمة التي تريدها من القائمة الرئيسية 👇"
    )

    await update.message.reply_text(
        text,
        reply_markup=main_menu()
    )


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🖤 القائمة الرئيسية - REFO",
        reply_markup=main_menu()
    )


async def button_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query
    await query.answer()

    sections = {
        "ai": "🤖 الذكاء الاصطناعي\nهذه الخدمة قيد التجهيز.",
        "images": "🎨 البحث عن الصور\nهذه الخدمة قيد التجهيز.",
        "links": "🔗 فحص الروابط\nأرسل رابطاً لفحصه عندما تتوفر خدمة الفحص.",
        "device": "📱 معلومات الجهاز\nهذه الخدمة قيد التجهيز.",
        "games": "🧠 الألعاب والتحديات\nهذه الخدمة قيد التجهيز.",
        "music": "🎵 معلومات الأغاني\nهذه الخدمة قيد التجهيز.",
        "dreams": "🌙 تفسير الأحلام\nهذه الخدمة قيد التجهيز.",
        "services": "⚙️ جميع خدمات REFO قيد التجهيز.",
        "contact": "📞 للتواصل مع إدارة REFO، يرجى الانتظار حتى إضافة بيانات التواصل.",
        "about": "🖤 REFO BOT\nOfficial REFO Design Project.",
    }

    if query.data == "home":
        await query.edit_message_text(
            "🖤 القائمة الرئيسية - REFO",
            reply_markup=main_menu()
        )
        return

    message = sections.get(query.data, "الخدمة غير متاحة حالياً.")

    keyboard = [[
        InlineKeyboardButton(
            "🏠 القائمة الرئيسية",
            callback_data="home"
        )
    ]]

    await query.edit_message_text(
        message,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "أوامر REFO:\n"
        "/start - تشغيل البوت\n"
        "/menu - القائمة الرئيسية\n"
        "/help - المساعدة\n"
        "/about - حول البوت"
    )


async def about_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "🖤 REFO BOT\n"
        "Official REFO Design Project."
    )


async def unknown_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "من فضلك اختر خدمة من القائمة الرئيسية 👇",
        reply_markup=main_menu()
    )


async def post_init(application):
    await application.bot.set_my_commands([
        BotCommand("start", "تشغيل بوت REFO"),
        BotCommand("menu", "القائمة الرئيسية"),
        BotCommand("help", "المساعدة"),
        BotCommand("about", "حول البوت"),
    ])


def main():
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is missing!")

    application = (
        Application.builder()
        .token(TOKEN)
        .post_init(post_init)
        .build()
    )

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("menu", menu))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("about", about_command))

    application.add_handler(
        CallbackQueryHandler(button_handler)
    )

    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, unknown_message)
    )

    print("REFO BOT is running!")

    application.run_polling()


if __name__ == "__main__":
    main()
