"""Exemplo: cria um PIX QR Code (Checkout Transparente) e simula o pagamento.

Pré-requisitos:
    pip install abacapython
    export ABACATEPAY_API_KEY="abc_dev_..."

Uso:
    python examples/01_pix_qrcode.py
"""

from __future__ import annotations

from abacapython import AbacaPay


def main() -> None:
    client = AbacaPay()

    pix = client.pix_qrcodes.create(
        {
            "amount": 1990,
            "description": "Pedido de teste",
            "expires_in": 600,
            "customer": {
                "email": "alice@example.com",
                "tax_id": "12345678900",
                "name": "Alice",
            },
        }
    )

    print("PIX criado:", pix.id)
    print("Copia-e-cola:")
    print(pix.br_code)
    print()
    print("Status:", pix.status)
    print()

    # Em sandbox (chave abc_dev_*), conseguimos simular o pagamento.
    pago = client.pix_qrcodes.simulate_payment(id=pix.id)
    print("Após simulate-payment:", pago.status)


if __name__ == "__main__":
    main()
