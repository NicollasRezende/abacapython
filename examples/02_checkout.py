"""Exemplo: cria um produto e um Checkout hospedado para um cliente."""

from __future__ import annotations

from abacapython import (
    AbacaPay,
    CreateCheckoutParams,
    CreateCustomerParams,
    CreateProductParams,
)


def main() -> None:
    client = AbacaPay()

    produto = client.products.create(
        CreateProductParams(
            external_id="ebook-pro",
            name="E-book Pro",
            price=4990,
            currency="BRL",
        )
    )
    print("Produto:", produto.id, produto.name)

    cliente = client.customers.create(
        CreateCustomerParams(
            email="alice@example.com",
            tax_id="12345678900",
            name="Alice",
        )
    )
    print("Cliente:", cliente.id, cliente.email)

    checkout = client.checkouts.create(
        CreateCheckoutParams(
            items=[{"id": produto.id, "quantity": 1}],
            customer_id=cliente.id,
            methods=["PIX", "CARD"],
            completion_url="https://meusite.com/obrigado",
            return_url="https://meusite.com/cancelado",
            external_id="pedido-1234",
        )
    )
    print("Checkout criado:", checkout.id)
    print("Redirecione o cliente para:", checkout.url)


if __name__ == "__main__":
    main()
