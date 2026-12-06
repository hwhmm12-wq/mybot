import os
import asyncio
import requests
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
GEMINI_KEY = os.getenv("GEMINI_API_KEY")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("هلا فيك! انا بوت هارون الذكي 🤖\nارسل لي اي سؤال!")

async def ai_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    if user_text.startswith("/"):
        return
    await update.message.reply_text("جالس افكر... 🤔")
    try:
        url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-lite:generateContent"
        headers = {"x-goog-api-key": GEMINI_KEY, "Content-Type": "application/json"}
        data = {"contents": [{"parts": [{"text": f"انت بوت هارون، رد بالعربي العامي السعودي، جوابك قصير. سؤال المستخدم: {user_text}"}]}]}
        res = requests.post(url, headers=headers, json=data, timeout=30)
        j = res.json()
        print("رد قوقل:", j)
        if "candidates" not in j:
            await update.message.reply_text(f"خطأ من قوقل: {j}")
            return
        answer = j["candidates"][0]["content"]["parts"][0]["text"]
        await update.message.reply_text(answer)
    except Exception as e:
        print("خطأ:", e)
        await update.message.reply_text("صار خطأ، حاول مرة ثانية!")

async def main_async():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, ai_chat))
    print("بوت هارون الذكي شغال...")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()

def main():
    asyncio.run(main_async())

if __name__ == "__main__":
    main()
