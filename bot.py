
import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
BASE_URL = f"https://api.telegram.org/bot{TOKEN}"


def enviar_mensagem(chat_id, texto):
    requests.post(
        f"{BASE_URL}/sendMessage",
        json={"chat_id": chat_id, "text": texto},
        timeout=15
    )


@app.route("/", methods=["GET"])
def inicio():
    return "TOP10 Signal está funcionando!"


@app.route("/webhook", methods=["POST"])
def webhook():
    dados = request.json or {}
    mensagem = dados.get("message", {})
    chat_id = mensagem.get("chat", {}).get("id")
    texto = mensagem.get("text", "")

    if chat_id and texto == "/start":
        enviar_mensagem(
            chat_id,
            "🚀 Bem-vindo ao TOP10 Signal!\n\n"
            "Sistema em configuração.\n"
            "Ainda não envia sinais reais."
        )

    return {"ok": True}
