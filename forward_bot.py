from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# 🔑 توکن رباتت رو از BotFather اینجا بذار
TOKEN = "8238653443:AAFN31PYntcBMGRjkqlMpfcbgHNW8PSZFkk"
# شروع ربات
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! 👋 من ماشین حساب ساده‌ام.\nفقط بنویس مثل: 5+7*2")

# محاسبه
async def calculate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    expr = update.message.text.replace(' ', '')  # حذف فاصله‌ها
    try:
        if all(c in "0123456789+-*/()." for c in expr):
            result = eval(expr)
            await update.message.reply_text(f"✅ نتیجه: {result}")
        else:
            await update.message.reply_text("⚠️ فقط از اعداد و عملگرهای + - * / استفاده کن.")
    except Exception:
        await update.message.reply_text("❌ فرمول اشتباهه. دوباره امتحان کن.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, calculate))

print("🤖 Bot is running...")
app.run_polling()
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)
import logging

# ===== تنظیمات =====
TOKEN = "8238653443:AAFN31PYntcBMGRjkqlMpfcbgHNW8PSZFkk"  # توکن ربات از @BotFather
ADMIN_ID = 7016224361            # آیدی عددی تلگرام خودت (بدون @)
# ====================

# فعال کردن لاگ برای خطاها
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# دستور /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! 👋\nپیامی که اینجا می‌فرستی برای ادمین (مالک ربات) ارسال خواهد شد."
    )

# فوروارد کردن همه پیام‌ها
async def forward_all(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        msg = update.message
        if not msg:
            return  # اگر پیام معتبر نبود

        # فوروارد پیام اصلی به ادمین
        await context.bot.forward_message(
            chat_id=ADMIN_ID,
            from_chat_id=msg.chat.id,
            message_id=msg.message_id,
        )

        # تائید به فرستنده
        await msg.reply_text("پیام شما ثبت شد ✅")

    except Exception as e:
        logging.exception("خطا هنگام فوروارد پیام:")
        # ارسال خطا به ادمین
        try:
            await context.bot.send_message(
                chat_id=ADMIN_ID,
                text=f"⚠️ خطا هنگام فوروارد پیام از {update.effective_user.id}:\n{e}",
            )
        except Exception:
            pass

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    # هندلرها
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, forward_all))

    print("🤖 Bot is running...")
    app.run_polling()

# نقطه ورود برنامه
if __name__ == "__main__":
    main()
    from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# 🔑 توکن رباتت
TOKEN = "8238653443:AAFN31PYntcBMGRjkqlMpfcbgHNW8PSZFkk"

# آیدی تلگرام خودت که میخوای اطلاعات بره اونجا
ADMIN_ID = 7016224361# <-- این عدد آیدی خودت باشه

# دستور /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_info = f"کاربر جدید:\n🆔 آیدی: {user.id}\n👤 نام: {user.first_name}\n📛 یوزرنیم: @{user.username}"
    
    # ارسال به کاربر خودش
    await update.message.reply_text("سلام! اطلاعاتت ثبت شد ✅")
    
    # ارسال به تو
    await context.bot.send_message(chat_id=ADMIN_ID, text=user_info)

# ساخت ربات
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("🤖 Bot is running...")
app.run_polling()