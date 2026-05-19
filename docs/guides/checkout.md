# Checkout hospedado

O Checkout é uma página de pagamento hospedada pela AbacatePay onde o cliente
escolhe entre PIX e cartão. Use-o quando não quiser construir UI de pagamento
no seu próprio site.

## Pré-requisitos

- Pelo menos um produto criado em `client.products.create(...)`.
- Opcionalmente, um cliente em `client.customers.create(...)` para
  pré-preencher dados no checkout.

## Fluxo

```python
from abacapython import AbacaPay, CreateCheckoutParams

client = AbacaPay()

# 1. Crie ou recupere o produto.
produto = client.products.create({
    "external_id": "ebook-pro",
    "name": "E-book Pro",
    "price": 4990,
    "currency": "BRL",
})

# 2. (Opcional) Crie ou recupere o cliente.
cliente = client.customers.create({
    "email": "alice@example.com",
    "tax_id": "12345678900",
    "name": "Alice",
})

# 3. Crie o checkout.
checkout = client.checkouts.create(CreateCheckoutParams(
    items=[{"id": produto.id, "quantity": 1}],
    methods=["PIX", "CARD"],
    customer_id=cliente.id,
    completion_url="https://meusite.com/obrigado",
    return_url="https://meusite.com/cancelado",
    external_id="pedido-1234",
    metadata={"campanha": "lancamento"},
))

return redirect(checkout.url)  # exemplo Flask
```

## Reconciliação

Use `external_id` para casar o pagamento com o pedido do seu sistema.
Esse valor volta no webhook de conclusão.

## Listando

```python
for chk in client.checkouts.list():
    print(chk.id, chk.status, chk.url)
```
