# ADR-020 — Modelo desnormalizado para consumo

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

O escopo analítico não exige dimensões completas.

## Decisão

Manter fato de viagens com atributos necessários e campos derivados; adiar star schema completo.

## Alternativas consideradas

- Modelo estrela completo.
- tabela agregada exclusiva.

## Justificativa e consequências positivas

Simplicidade e flexibilidade no escopo do case.

## Limitações e consequências negativas

Dimensões podem ser necessárias em evolução futura.

## Critérios de aceitação

Responder às perguntas com SQL e documentar granularidade de um registro de origem aceito.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 008.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Fato desnormalizada; dimensões completas fora do escopo.

Código: `src/pipelines/gold.py`

Testes relacionados (não reexecutados): `tests/unit/test_gold.py`

Evidência relacionada: `analysis/results/business/monthly_revenue.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
