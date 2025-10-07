import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
NEWS_API_KEY = os.getenv("NEWSAPI_KEY")
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("T8013997009")

@app.route('/')
def home():
    return "✅ Bot server is running."

@app.route('/signal', methods=['POST'])
def signal():
    data = request.json
    symbol = data.get("symbol", "Unknown")
    prediction = f"📈 BUY {symbol} +120 pips (example)"
    send_telegram_message(prediction)
    return jsonify({"status": "sent", "message": prediction})

def send_telegram_message(msg):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": msg}
    requests.post(url, json=payload)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
