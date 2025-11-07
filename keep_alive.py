from flask import Flask
from threading import Thread
import os
import time

app = Flask('')

@app.route('/')
def home():
    return "✅ Telegram Bot is Alive!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

if __name__ == '__main__':
    keep_alive()
    time.sleep(3)
    os.system("python3 telegram_bot2.py")
