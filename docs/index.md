# 🥑 abacapython

**SDK Python não-oficial para o gateway de pagamentos AbacatePay.**

!!! warning "Esta é uma biblioteca não-oficial"
    Todos os créditos do gateway, da API REST e dos produtos pertencem à
    [AbacatePay](https://abacatepay.com). Este projeto é open source,
    mantido pela comunidade, **não é vendido nem tem fins comerciais**, e
    existe apenas para facilitar a integração de aplicações Python com a
    API documentada em [docs.abacatepay.com](https://docs.abacatepay.com).

## Por que usar

- **Tipado de ponta a ponta**, validado com `mypy --strict`.
- **Sync e async** na mesma interface (`AbacaPay` / `AsyncAbacaPay`).
- **Cobre 100%** dos endpoints documentados.
- **Verificação de webhook** com HMAC pronta para uso.
- **Tratamento de erros** previsível, com exceções por status HTTP.
- **Retries automáticos** com backoff exponencial em 429/5xx.

## Instalação

```bash
pip install abacapython
```

## Hello, AbacatePay

```python
from abacapython import AbacaPay

client = AbacaPay(api_key="abc_dev_...")

loja = client.store.get()
print("Conectado em:", loja.name)
```

Continue em [Quickstart](guides/quickstart.md).
