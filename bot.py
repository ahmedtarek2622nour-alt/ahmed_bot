import os, json, urllib.request, urllib.parse
from flask import Flask, request

TOKEN = "8840334976:AAEEv_NwZ4dATK5elN2elWVffWm2zmkAScg"
OWNER = 7726466737
API = "https://api.telegram.org/bot" + TOKEN + "/"
REPLY = "أهلاً بيك! لو عايز تتعلم أي حاجة، ابعت لـ @Ahmed0_099 وهيرد عليك. وكل حاجة بالحب."

app = Flask(__name__)

def call(method, **params):
    url = API + method + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=20) as r:
        return json.load(r)

@app.route("/")
def home():
    return "bot is alive"

@app.route("/webhook", methods=["POST"])
def webhook():
    u = request.get_json(force=True, silent=True) or {}
    msg = u.get("message") or {}
    chat = (msg.get("chat") or {}).get("id")
    text = msg.get("text", "")
    name = (msg.get("from") or {}).get("first_name", "")
    if chat:
        call("sendMessage", chat_id=chat, text=REPLY)
        call("sendMessage", chat_id=OWNER, text="رسالة جديدة من " + name + ":\n" + text)
    return "ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
