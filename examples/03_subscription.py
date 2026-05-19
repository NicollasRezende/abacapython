"""Exemplo: cria um plano de assinatura mensal e inicia a cobrança."""

from __future__ import annotations

from abacapython import (
    AbacaPay,
    CreateProductParams,
    CreateSubscriptionParams,
    ProductCycle,
)


def main() -> None:
    client = AbacaPay()

    plano = client.products.create(
        CreateProductParams(
            external_id="premium-mensal",
            name="Premium Mensal",
            price=4990,
            currency="BRL",
            cycle=ProductCycle.MONTHLY,
        )
    )
    print("Plano:", plano.id)

    sub = client.subscriptions.create(
        CreateSubscriptionParams(
            items=[{"id": plano.id, "quantity": 1}],
            completion_url="https://meusite.com/bem-vindo",
        )
    )
    print("Assinatura criada:", sub.id)
    print("URL do checkout de assinatura:", sub.url)


if __name__ == "__main__":
    main()
