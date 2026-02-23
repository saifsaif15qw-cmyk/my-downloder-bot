import os
import yt_dlp
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# التوكن الخاص بك
TOKEN = "8623010257:AAH1nyn2O-npB7Vsw_TTGQmXLjmKDawAsgI"

# دالة الترحيب عند الضغط على start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # إنشاء زر شفاف يظهر تحت الرسالة
    keyboard = [[InlineKeyboardButton("📥 ابدأ التحميل الآن", callback_data='dl_info')]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "👋 أهلاً بك في بوت تحميل الفيديوهات!\n\n"
        "🚀 كل ما عليك فعله هو إرسال رابط الفيديو من (TikTok أو Instagram أو YouTube) وسأقوم بتحميله لك فوراً.",
        reply_markup=reply_markup
    )

async def download_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    
    # التأكد أن الرسالة تبدأ بـ http (رابط)
    if not url.startswith("http"):
        return

    msg = await update.message.reply_text("⏳ جاري سحب الفيديو ومعالجته... انتظر قليلاً")

    # إعدادات التحميل (بدون علامة مائية وبأفضل جودة)
    ydl_opts = {
        'format': 'best',
        'outtmpl': 'video.mp4',
        'quiet': True,
        'no_warnings': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        # إرسال الفيديو للمستخدم
        await update.message.reply_video(video=open('video.mp4', 'rb'), caption="✅ تم التحميل بنجاح!")
        await msg.delete() # حذف رسالة الانتظار
        
        # حذف الملف من الحاسبة
        os.remove('video.mp4')

    except Exception as e:
        print(f"Error: {e}")
        await msg.edit_text("❌ عذراً، لم أستطع تحميل هذا الفيديو. تأكد من أن الحساب عام (Public) وليس خاصاً.")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    
    # إضافة معالج لأمر /start
    app.add_handler(CommandHandler("start", start))
    
    # إضافة معالج للروابط المرسلة
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), download_video))
    
    print("🚀 بوت التحميل مع زر البداية شغال الآن!")
    app.run_polling()
