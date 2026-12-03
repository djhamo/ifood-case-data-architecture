# ADR-015 — Separação entre competência de origem e evento

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Um arquivo mensal pode conter viagens de outros meses.

## Decisão

Manter _source_month para ingestão e reference_month derivado do pickup para análise.

## Alternativas consideradas

- Usar apenas mês do arquivo.
- descartar automaticamente divergências.

## Justificativa e consequências positivas

Reprocessamento e métricas com semânticas independentes.

## Limitações e consequências negativas

Exige flags e filtros explícitos.

## Critérios de aceitação

Testar viagem fora da competência e substituição apenas do lote de origem.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 004, 007.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Competência de origem distinta do evento; substituição isolada não retestada.

Código: `src/quality/validator.py`, `src/pipelines/gold.py`

Testes relacionados (não reexecutados): `tests/integration/test_gold_analytics.py`

Evidência relacionada: `analysis/results/eda/anomalies.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
