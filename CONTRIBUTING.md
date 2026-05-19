# Como contribuir

Obrigado por considerar contribuir com a `abacapython` 🥑

Esta biblioteca é mantida pela comunidade, sem fins comerciais. Qualquer
contribuição — bug report, melhoria de docs, novo teste, refactor, suporte
a um endpoint que ainda não cobrimos — é bem-vinda.

## Antes de abrir um PR

1. **Abra uma issue** descrevendo a mudança proposta. PRs grandes sem
   contexto têm chance maior de não serem aceitos.
2. **Concorde com o nosso [Código de Conduta](CODE_OF_CONDUCT.md).**
3. **Não comite chaves de API** — use `abc_dev_...` em exemplos, mas
   sempre via variável de ambiente.

## Setup local

```bash
git clone https://github.com/nicollasrezende/abacapython
cd abacapython

# Crie e ative um virtualenv
python -m venv .venv
source .venv/bin/activate   # ou .venv\Scripts\activate no Windows

# Instale o pacote em modo editável com dev deps
pip install -e ".[dev,docs]"
```

## Antes de commitar

Rode estes três:

```bash
ruff check . && ruff format --check .
mypy
pytest
```

Tudo precisa passar verde antes do PR. O CI roda os mesmos comandos.

## Estilo

- **Type hints obrigatórios.** Trabalhamos com `mypy --strict`.
- **Docstrings** em Google-style (PT-BR) para tudo público.
- **Sem emojis em código ou comentários** salvo se a feature explicitamente
  demandar.
- **Sem comentários óbvios** — se o código se explica, não comente.

## Suporte a novos endpoints

A AbacatePay evolui a API. Quando um novo endpoint sair:

1. Adicione (ou estenda) o modelo Pydantic em `src/abacapython/models/`.
2. Adicione o método correspondente no resource em
   `src/abacapython/resources/`. **Sempre crie a versão sync e async**.
3. Adicione testes com `respx` em `tests/`.
4. Atualize `docs/reference/resources.md` se for um resource novo.
5. Adicione um item no `CHANGELOG.md` em `[Não publicado]`.

## Versionamento e release

Seguimos [SemVer](https://semver.org/lang/pt-BR/). Releases são feitos via
GitHub Actions com OIDC Trusted Publishing — não há credenciais PyPI no repo.

Um maintainer fará o release ao mergear um PR de bump:

1. Atualizar `__version__` em `src/abacapython/_version.py`.
2. Mover seção `[Não publicado]` do CHANGELOG para uma versão datada.
3. Criar tag `vX.Y.Z` — o workflow `publish.yml` cuida do resto.

## Dúvidas

Abra uma [issue](https://github.com/nicollasrezende/abacapython/issues) com
a tag `question`. Não somos suporte da AbacatePay — para dúvidas sobre o
produto deles, use [docs.abacatepay.com](https://docs.abacatepay.com) ou o
canal de suporte oficial.
