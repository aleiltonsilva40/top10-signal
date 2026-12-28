import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
BASE_URL = f"https://api.telegram.org/bot{TOKEN}"


def enviar_mensagem(chat_id, texto, teclado=None):
    dados = {
        "chat_id": chat_id,
        "text": texto
    }

    if teclado:
        dados["reply_markup"] = teclado

    requests.post(
        f"{BASE_URL}/sendMessage",
        json=dados,
        timeout=15
    )


def menu(chat_id):
    teclado = {
        "inline_keyboard": [
            [{"text": "📊 Análise de mercado", "callback_data": "analise"}],
            [{"text": "🛡 Gestão de risco", "callback_data": "risco"}],
            [{"text": "🤖 Status do sistema", "callback_data": "status"}]
        ]
    }

    enviar_mensagem(
        chat_id,
        "🚀 TOP10 SIGNAL\n\nEscolha uma opção:",
        teclado
    )


@app.route("/", methods=["GET"])
def inicio():
    return "TOP10 Signal está funcionando!"


@app.route("/webhook", methods=["POST"])
def webhook():
    dados = request.get_json(silent=True) or {}

    mensagem = dados.get("message", {})
    chat_id = mensagem.get("chat", {}).get("id")
    texto = mensagem.get("text", "")

    if chat_id and texto in ["/start", "/menu"]:
        menu(chat_id)

    callback = dados.get("callback_query", {})

    if callback:
        callback_id = callback.get("id")
        chat_id = callback.get("message", {}).get("chat", {}).get("id")
        escolha = callback.get("data")

        respostas = {
            "analise": "📊 Análise de mercado\n\nÁrea de análise em desenvolvimento. Ainda não há sinais reais.",
            "risco": "🛡 Gestão de risco\n\nNunca arrisque dinheiro que não pode perder. Teste primeiro em conta demo.",
            "status": "🤖 TOP10 Signal está conectado!\n\nSistema online. Gerador de sinais ainda em desenvolvimento."
        }

        requests.post(
            f"{BASE_URL}/answerCallbackQuery",
            json={"callback_query_id": callback_id},
            timeout=15
        )

        if chat_id and escolha in respostas:
            enviar_mensagem(chat_id, respostas[escolha])

    return {"ok": True}
