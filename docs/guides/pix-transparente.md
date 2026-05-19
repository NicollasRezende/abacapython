# PIX Checkout Transparente

Diferente do Checkout hospedado, o Checkout Transparente gera um QR Code PIX
embutido no seu próprio site — sem redirecionar o usuário.

## Criando

```python
pix = client.pix_qrcodes.create({
    "amount": 2990,
    "description": "Pedido #1234",
    "expires_in": 600,
    "customer": {
        "email": "alice@example.com",
        "tax_id": "12345678900",
    },
})
```

Resposta:

| Campo            | Uso                                                         |
| ---------------- | ----------------------------------------------------------- |
| `pix.id`         | ID para consultas / webhook.                                |
| `pix.br_code`    | Texto "copia-e-cola" — mostre ao cliente.                   |
| `pix.br_code_base64` | Imagem PNG do QR Code em base64 (sem prefixo `data:`).  |
| `pix.expires_at` | ISO-8601 do momento de expiração.                           |
| `pix.status`     | `PENDING`, `PAID`, `EXPIRED`, `CANCELLED`, `REFUNDED`.      |

## Exibindo no HTML

```html
<img src="data:image/png;base64,{{ pix.br_code_base64 }}" alt="QR Code PIX">
<input value="{{ pix.br_code }}" readonly>
```

## Polling de status

```python
status = client.pix_qrcodes.check(id=pix.id)
if status.status == "PAID":
    ...
```

Mas o ideal é configurar um [webhook](webhooks.md) `transparent.completed`.

## Simulando pagamento em sandbox

```python
client.pix_qrcodes.simulate_payment(id=pix.id)
```
