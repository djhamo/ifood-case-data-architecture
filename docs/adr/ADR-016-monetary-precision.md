# ADR-016 — Precisão monetária com Decimal

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Valores monetários em ponto flutuante podem introduzir imprecisão.

## Decisão

Preservar tipo original na Bronze e converter valores monetários para DECIMAL(18,2) na Silver com regra de arredondamento explícita; investigar negativos.

## Alternativas consideradas

- Double em todas as camadas.
- inteiro em centavos.

## Justificativa e consequências positivas

Precisão decimal adequada para agregações financeiras.

## Limitações e consequências negativas

Conversão pode arredondar ou exceder precisão; validar antes de publicar.

## Critérios de aceitação

Testar centavos, negativos, nulos, overflow e reconciliação.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 013.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. DECIMAL(18,2) com retorno ao DOUBLE original; não é arredondamento indiscriminado.

Código: `src/quality/type_converter.py`

Testes relacionados (não reexecutados): `tests/unit/test_silver_quality.py`

Evidência relacionada: `docs/validation/evidence/contracts/contract-acceptance-v1.1.0.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
