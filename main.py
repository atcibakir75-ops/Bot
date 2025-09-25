import time
from flask import Flask

# Basit bir web sunucusu (Render 7/24 açık tutmak için)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot çalışıyor 🚀"

# Botun kendi döngüsü
def run_bot():
    while True:
        print("Bot aktif! ✅")
        time.sleep(10)

if __name__ == "__main__":
    import threading
    threading.Thread(target=run_bot).start()
    app.run(host="0.0.0.0", port=10000)
