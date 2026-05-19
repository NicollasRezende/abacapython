# Política de segurança

## Reportando vulnerabilidades

**Não abra issues públicas para vulnerabilidades de segurança.**

Em vez disso, envie um e-mail para
[nicollas.pereira@seatecnologia.com.br](mailto:nicollas.pereira@seatecnologia.com.br)
com:

1. Descrição do problema.
2. Passos para reproduzir.
3. Impacto estimado (perda de dados, escalonamento de privilégio, etc.).
4. Se possível, uma sugestão de correção.

Tentamos confirmar o recebimento em até 72 horas. Após a correção, daremos
crédito ao reporter (se quiser) no `CHANGELOG.md`.

## Escopo

A `abacapython` é uma biblioteca cliente. Vulnerabilidades válidas incluem:

- Erros que possam vazar chaves de API ou segredos de webhook em logs.
- Defeitos na verificação de assinatura HMAC.
- Falhas de validação que permitam injeção em URLs ou headers.

**Falhas no gateway da AbacatePay em si** devem ser reportadas para o time
deles através de [abacatepay.com](https://abacatepay.com).
