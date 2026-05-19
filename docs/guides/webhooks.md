# Webhooks

A AbacatePay notifica seu servidor sobre eventos via HTTP POST com payloads
JSON assinados via HMAC-SHA256.

## Registrando

```python
client.webhooks.create({
    "name": "production",
    "endpoint": "https://meusite.com/abacatepay/webhook",
    "secret": "um-segredo-bem-aleatorio",
    "events": [
        "checkout.completed",
        "transparent.completed",
        "subscription.renewed",
    ],
})
```

A URL precisa ser **HTTPS pública**.

## Eventos disponíveis

| Família        | Eventos                                                                            |
| -------------- | ----------------------------------------------------------------------------------- |
| Checkout       | `checkout.completed`, `checkout.refunded`, `checkout.disputed`, `checkout.lost`     |
| PIX (Transp.)  | `transparent.completed`, `transparent.refunded`, `transparent.disputed`, `transparent.lost` |
| Assinaturas    | `subscription.completed`, `subscription.cancelled`, `subscription.renewed`, `subscription.trial_started` |
| Payouts        | `payout.completed`, `payout.failed`                                                 |
| Transferências | `transfer.completed`, `transfer.failed`                                             |

## Verificando assinatura

=== "Flask"

    ```python
    import os
    from flask import Flask, request, abort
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
        # ... despache event.event ...
        return "", 204
    ```

=== "FastAPI"

    ```python
    import os
    from fastapi import FastAPI, Request, HTTPException
    from abacapython import webhooks

    app = FastAPI()
    SECRET = os.environ["ABACATEPAY_WEBHOOK_SECRET"]

    @app.post("/abacatepay/webhook")
    async def receive(request: Request):
        body = await request.body()
        signature = webhooks.extract_signature(request.headers)
        try:
            event = webhooks.parse_event(body, signature, SECRET)
        except webhooks.WebhookSignatureError:
            raise HTTPException(401)
        return {"ok": True}
    ```

=== "Django"

    ```python
    import os
    from django.http import HttpResponse, HttpResponseForbidden
    from django.views.decorators.csrf import csrf_exempt
    from abacapython import webhooks

    SECRET = os.environ["ABACATEPAY_WEBHOOK_SECRET"]

    @csrf_exempt
    def abacatepay_webhook(request):
        signature = webhooks.extract_signature(request.headers)
        try:
            event = webhooks.parse_event(request.body, signature, SECRET)
        except webhooks.WebhookSignatureError:
            return HttpResponseForbidden()
        # ...
        return HttpResponse(status=204)
    ```

## Idempotência

Eventos podem chegar mais de uma vez. Guarde `event.id` e ignore duplicatas.

## Replays / testes

Para ambiente local, use `ngrok`, `cloudflared` ou similar para expor seu
servidor com HTTPS público.
