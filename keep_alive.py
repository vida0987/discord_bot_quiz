from waitress import serve
from flask import Flask
from threading import Thread
import random

app = Flask('')

@app.route('/')
def home():
    return "✅ Discord Quiz Bot is alive and ready!"

def run():
    # Sử dụng Waitress thay vì Flask development server
    port = random.randint(2000, 9000)
    print(f"🌐 Server running on port {port}")
    serve(app, host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run)
    t.daemon = True  # Đặt thread là daemon để thoát khi main thread thoát
    t.start()