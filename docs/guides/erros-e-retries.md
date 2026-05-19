# Erros e retries

## Hierarquia

```text
AbacaPayError
├── APIConnectionError
│   └── APITimeoutError
├── APIResponseError
│   ├── BadRequestError              (400)
│   ├── AuthenticationError          (401)
│   ├── PermissionDeniedError        (403)
│   ├── NotFoundError                (404)
│   ├── ConflictError                (409)
│   ├── UnprocessableEntityError     (422)
│   ├── RateLimitError               (429)
│   └── ServerError                  (5xx)
└── WebhookSignatureError
```

Capture o que faz sentido — ou `APIResponseError` para um catch-all que ainda
expõe `status_code` e `response_body`:

```python
from abacapython.exceptions import APIResponseError

try:
    client.checkouts.create({...})
except APIResponseError as exc:
    print(exc.status_code, exc.message, exc.response_body)
```

## Retries

A cada requisição, a `abacapython` retenta automaticamente para:

- Status `408`, `425`, `429`, `500`, `502`, `503`, `504`
- `httpx.TimeoutException`
- Demais `httpx.HTTPError` (DNS, conexão recusada, etc.)

O backoff é exponencial **com jitter** (`Full Jitter`, ver
[AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)),
para não causar tempestades sincronizadas após uma indisponibilidade curta.

Você pode customizar:

```python
client = AbacaPay(
    max_retries=4,
    backoff_factor=0.25,
    backoff_max=4.0,
    timeout=10.0,
)
```

Para desativar:

```python
client = AbacaPay(max_retries=0)
```
