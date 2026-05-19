# Uso assíncrono

A `abacapython` traz `AsyncAbacaPay` para ambientes async (FastAPI, aiohttp,
scripts com `asyncio`, etc.). A API é idêntica à versão síncrona — tudo que
faz `client.x.y(...)` no sync é `await client.x.y(...)` no async.

```python
import asyncio
from abacapython import AsyncAbacaPay

async def main() -> None:
    async with AsyncAbacaPay() as client:
        loja, customers = await asyncio.gather(
            client.store.get(),
            client.customers.list(),
        )
        print(loja.name, len(customers))

asyncio.run(main())
```

## Boas práticas

- **Reuse o cliente.** Não crie um por requisição — instancie no startup do
  app e injete via dependência.
- Use `async with` ou chame `await client.aclose()` no shutdown para liberar
  a conexão do `httpx`.
- Compartilhe um `httpx.AsyncClient` próprio se quiser tunar pool de
  conexões, proxies, etc.:

```python
import httpx
from abacapython import AsyncAbacaPay

http = httpx.AsyncClient(
    limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
    timeout=15.0,
)
client = AsyncAbacaPay(http_client=http)
```
