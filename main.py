import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
import telebot
import google.generativeai as genai

# --- هذا اللي يخلي Render يشوف بورت مفتوح ---
def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Bot is alive")
        def log_message(self, *a):
            pass
    HTTPServer(("0.0.0.0", port), H).serve_forever()

threading.Thread(target=keep_alive, daemon=True).start()

# --- البوت ---
BOT_TOKEN = os.environ.get("BOT_TOKEN")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, "هلا! انا شغال ✅ ارسل لي اي شي")

@bot.message_handler(func=lambda m: True)
def answer(m):
    try:
        res = model.generate_content(m.text)
        bot.reply_to(m, res.text)
    except Exception as e:
        bot.reply_to(m, f"صار خطأ: {e}")

print("Bot started...")
bot.infinity_polling()
