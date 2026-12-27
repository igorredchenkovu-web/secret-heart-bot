Secret Heart Telegram Bot

Files:
- app.py
- requirements.txt

Deploy as a Render Web Service:
- Build command: pip install -r requirements.txt
- Start command: gunicorn app:app

Environment variables:
- BOT_TOKEN: your token from BotFather (keep private)
- SITE_URL: your published GitHub Pages URL, including https://
- WEBHOOK_SECRET: make up a long random string; do not share it

After the Render service is live, open:
https://YOUR-SERVICE.onrender.com/set-webhook

Then open your Telegram bot and send /start.
