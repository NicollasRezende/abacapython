# Autenticação

A AbacatePay usa Bearer Token. A `abacapython` resolve a chave nesta ordem:

1. Argumento `api_key=...` no construtor.
2. Variável de ambiente `ABACATEPAY_API_KEY`.

Se nenhum dos dois existir, `AbacaPay()` levanta `ValueError`.

## Boas práticas

- **Nunca** comite chaves no repositório. Use `.env` + `python-dotenv`,
  ou secret managers (GitHub Actions secrets, AWS Secrets Manager, etc.).
- Chaves de desenvolvimento começam com `abc_dev_...` e operam contra um
  ambiente sandbox; chaves de produção, `abc_live_...`.
- Para CI, exporte a chave via secret e nunca em texto plano.

## Trocando a base URL

Útil para mocks em testes ou eventuais ambientes futuros:

```python
client = AbacaPay(base_url="https://staging.exemplo.com/v2")
```

Ou via env:

```bash
export ABACATEPAY_BASE_URL="https://staging.exemplo.com/v2"
```
