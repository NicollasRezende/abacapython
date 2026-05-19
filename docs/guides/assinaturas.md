# Assinaturas

## Regras

- O produto precisa ter `cycle` definido (`WEEKLY`, `MONTHLY`, `SEMIANNUALLY`, `ANNUALLY`).
- O array `items` aceita **exatamente** 1 produto.
- Método padrão: cartão (`["CARD"]`).

## Criando

```python
from abacapython import CreateProductParams, CreateSubscriptionParams, ProductCycle

plano = client.products.create(CreateProductParams(
    external_id="premium",
    name="Premium Mensal",
    price=4990,
    currency="BRL",
    cycle=ProductCycle.MONTHLY,
))

sub = client.subscriptions.create(CreateSubscriptionParams(
    items=[{"id": plano.id, "quantity": 1}],
    completion_url="https://meusite.com/bem-vindo",
))

return redirect(sub.url)
```

## Cancelando

```python
client.subscriptions.cancel(id="sub_xxx")
```

## Eventos relevantes

- `subscription.completed` — primeira cobrança aprovada.
- `subscription.renewed` — renovação confirmada.
- `subscription.cancelled` — assinatura cancelada.
- `subscription.trial_started` — trial iniciado (quando configurado).
