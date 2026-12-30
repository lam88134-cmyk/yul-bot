from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, filters, ContextTypes
)
from datetime import datetime

# Token của bạn
BOT_TOKEN = "9176197602:AAFT-t7c4lyGlLeW80_EJ29mzV9ujPPJuws"

# Mật khẩu
PASSWORD = "yuldz"

# Lưu danh sách user đã xác thực
authenticated_users = set()


def get_main_menu():
    keyboard = [
        [
            InlineKeyboardButton("🕐 Xem giờ", callback_data="time"),
            InlineKeyboardButton("📅 Xem ngày", callback_data="date"),
        ],
        [
            InlineKeyboardButton("👤 Thông tin bot", callback_data="info"),
            InlineKeyboardButton("🆔 Chat ID", callback_data="chatid"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id in authenticated_users:
        await update.message.reply_text(
            "✅ Bạn đã xác thực rồi!\nNhấn /help để xem thông tin.",
            parse_mode="HTML"
        )
        return

    await update.message.reply_text(
        "🔒 <b>Yêu cầu mật khẩu</b>\n\nVui lòng nhập mật khẩu để tiếp tục:",
        parse_mode="HTML"
    )


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id not in authenticated_users:
        await update.message.reply_text(
            "⛔ Bạn chưa xác thực!\nVui lòng nhấn /start và nhập mật khẩu trước."
        )
        return

    await update.message.reply_text(
        "📖 <b>Thông tin & Chức năng Yul Bot</b>\n\n"
        "Chọn một mục bên dưới 👇",
        parse_mode="HTML",
        reply_markup=get_main_menu()
    )


async def handle_password(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text.strip()

    # Nếu đã xác thực thì bỏ qua tin nhắn thường
    if user_id in authenticated_users:
        return

    if text == PASSWORD:
        authenticated_users.add(user_id)
        await update.message.reply_text(
            "✅ <b>Mật khẩu chính xác!</b>\n\n"
            "👉 Nhấn <b>/help</b> để xem thông tin.",
            parse_mode="HTML"
        )
    else:
        await update.message.reply_text(
            "❌ <b>Mật khẩu sai!</b>\nVui lòng nhập lại:",
            parse_mode="HTML"
        )


async def handle_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.from_user.id not in authenticated_users:
        await query.edit_message_text("⛔ Bạn chưa xác thực!")
        return

    data = query.data

    if data == "time":
        now = datetime.now()
        await query.edit_message_text(
            f"🕐 Bây giờ là: <b>{now.strftime('%H:%M:%S')}</b>",
            parse_mode="HTML",
            reply_markup=get_main_menu()
        )

    elif data == "date":
        now = datetime.now()
        await query.edit_message_text(
            f"📅 Hôm nay: <b>{now.strftime('%d/%m/%Y')}</b>",
            parse_mode="HTML",
            reply_markup=get_main_menu()
        )

    elif data == "info":
        bot = await context.bot.get_me()
        await query.edit_message_text(
            f"🤖 <b>Yul Bot</b>\n"
            f"Username: @{bot.username}\n"
            f"ID: <code>{bot.id}</code>",
            parse_mode="HTML",
            reply_markup=get_main_menu()
        )

    elif data == "chatid":
        await query.edit_message_text(
            f"🆔 Chat ID của bạn: <code>{query.from_user.id}</code>",
            parse_mode="HTML",
            reply_markup=get_main_menu()
        )


def main():
    print("🤖 Yul bot đang khởi động...")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CallbackQueryHandler(handle_button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_password))

    print("✅ Bot Yul sẵn sàng!")
    app.run_polling()


if __name__ == "__main__":
    main()