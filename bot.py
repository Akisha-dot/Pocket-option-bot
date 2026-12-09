import os
import time
import requests

TOKEN = os.environ["BOT_TOKEN"]
URL = f"https://api.telegram.org/bot{TOKEN}/"

offset = 0

def send(chat_id, text):
    requests.post(URL + "sendMessage", json={
        "chat_id": chat_id,
        "text": text
    })

while True:
    try:
        data = requests.get(
            URL + "getUpdates",
            params={"offset": offset, "timeout": 30},
            timeout=30
        ).json()

        for update in data.get("result", []):
            offset = update["update_id"] + 1
            message = update.get("message", {})
            chat = message.get("chat", {})
            text = message.get("text", "")

            if text == "/start":
                send(chat.get("id"),
                     "Бот запущен! Напиши /signal")

            elif text == "/signal":
                send(chat.get("id"),
                     "Пока подключаем источник")

    except Exception:
        time.sleep(5)
