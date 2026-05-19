"""Exemplo: receptor de webhook usando Flask.

Requer:
    pip install flask abacapython
    export ABACATEPAY_WEBHOOK_SECRET="o-mesmo-secret-do-webhook"

Rode com:
    python examples/04_webhook_flask.py
    # Em outro terminal, exponha via ngrok ou similar.
"""

from __future__ import annotations

import os

from flask import Flask, abort, request

from abacapython import webhooks

app = Flask(__name__)
SECRET = os.environ["ABACATEPAY_WEBHOOK_SECRET"]


@app.post("/abacatepay/webhook")
def receive():
    signature = webhooks.extract_signature(request.headers)
    try:
        event = webhooks.parse_event(request.data, signature, SECRET)
    except webhooks.WebhookSignatureError:
        abort(401)

    if event.event == "checkout.completed":
        print("Checkout pago:", event.data)
    elif event.event == "transparent.completed":
        print("PIX pago:", event.data)
    elif event.event.startswith("subscription."):
        print("Evento de assinatura:", event.event, event.data)
    else:
        print("Outro evento:", event.event)

    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=4000)
