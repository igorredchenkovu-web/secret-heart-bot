import os
import requests
from flask import Flask, request, abort

BOT_TOKEN = os.environ["BOT_TOKEN"]
SITE_URL = os.environ["SITE_URL"]
WEBHOOK_SECRET = os.environ["WEBHOOK_SECRET"]

API = f"https://api.telegram.org/bot{BOT_TOKEN}"
app = Flask(__name__)

def telegram(method, payload):
    response = requests.post(f"{API}/{method}", json=payload, timeout=20)
    response.raise_for_status()
    return response.json()

@app.get("/")
def health():
    return "Secret Heart bot is running."

@app.post("/webhook/" + WEBHOOK_SECRET)
def webhook():
    update = request.get_json(silent=True) or {}
    message = update.get("message") or {}
    chat = message.get("chat") or {}
    text = (message.get("text") or "").strip()

    if chat.get("id") and text.startswith("/start"):
        telegram("sendMessage", {
            "chat_id": chat["id"],
            "text": "кое-что важное 🤍",
            "reply_markup": {
                "inline_keyboard": [[
                    {"text": "ОТКРЫТЬ ❤️", "url": SITE_URL}
                ]]
            }
        })
    elif chat.get("id") and text:
        telegram("sendMessage", {
            "chat_id": chat["id"],
            "text": "Нажми /start, чтобы открыть секретное сообщение 🤍"
        })

    return "ok", 200

@app.get("/set-webhook")
def set_webhook():
    # Call this once after deployment, then remove or protect this route.
    service_url = os.environ.get("RENDER_EXTERNAL_URL", "").rstrip("/")
    if not service_url:
        return "RENDER_EXTERNAL_URL is not set", 500
    result = telegram("setWebhook", {
        "url": f"{service_url}/webhook/{WEBHOOK_SECRET}"
    })
    return result, 200
