# Quickstart

Este guia leva você de zero até o primeiro pagamento PIX em poucos minutos.

## 1. Instale

```bash
pip install abacapython
```

## 2. Pegue sua API key

Crie uma conta em [abacatepay.com](https://abacatepay.com) e pegue sua chave
de desenvolvimento (`abc_dev_...`) no painel.

## 3. Configure o cliente

A forma recomendada é via variável de ambiente:

```bash
export ABACATEPAY_API_KEY="abc_dev_..."
```

```python
from abacapython import AbacaPay

client = AbacaPay()  # lê ABACATEPAY_API_KEY do ambiente
```

Ou explicitamente:

```python
client = AbacaPay(api_key="abc_dev_...")
```

## 4. Cobre alguém via PIX (Checkout Transparente)

```python
pix = client.pix_qrcodes.create({
    "amount": 1990,                  # R$ 19,90 em centavos
    "description": "Pedido #42",
    "expires_in": 600,               # 10 minutos
    "customer": {
        "email": "alice@example.com",
        "tax_id": "12345678900",
    },
})

print("Copia-e-cola:", pix.br_code)
print("QR Code (base64):", pix.br_code_base64[:60], "...")
```

Mostre `pix.br_code` ou a imagem `pix.br_code_base64` para o cliente.
Quando o pagamento for confirmado, você recebe um webhook
`transparent.completed` ou pode consultar manualmente:

```python
status = client.pix_qrcodes.check(id=pix.id)
print(status.status)  # 'PAID', 'PENDING', 'EXPIRED', ...
```

## 5. Simule pagamento em sandbox

Enquanto estiver em chaves `abc_dev_*`, você pode simular o pagamento:

```python
client.pix_qrcodes.simulate_payment(id=pix.id)
```

Pronto. Continue por:

- [Checkouts hospedados](checkout.md)
- [Assinaturas](assinaturas.md)
- [Webhooks](webhooks.md)
- [Erros e retries](erros-e-retries.md)
