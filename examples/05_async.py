"""Exemplo: uso assíncrono — busca loja, produtos e clientes em paralelo."""

from __future__ import annotations

import asyncio

from abacapython import AsyncAbacaPay


async def main() -> None:
    async with AsyncAbacaPay() as client:
        store, produtos, clientes = await asyncio.gather(
            client.store.get(),
            client.products.list(),
            client.customers.list(),
        )
        print("Loja:", store.name)
        print(f"Produtos cadastrados: {len(produtos)}")
        print(f"Clientes cadastrados: {len(clientes)}")


if __name__ == "__main__":
    asyncio.run(main())
