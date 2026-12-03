# ADR-004 — Processamento batch mensal

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

A fonte publica arquivos mensais de janeiro a maio de 2023.

## Decisão

Processar por competência de origem, sem streaming.

## Alternativas consideradas

- Kafka e streaming.
- carga integral a cada execução.

## Justificativa e consequências positivas

Alinha processamento à frequência da fonte e reduz complexidade.

## Limitações e consequências negativas

Latência limitada à publicação e execução do lote.

## Critérios de aceitação

Processar cinco competências e permitir execução individual.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 001.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Cinco competências; execução individual prevista.

Código: `src/pipelines/bronze.py`, `src/monitoring/ingestion_manifest.py`

Testes relacionados (não reexecutados): `tests/unit/test_ingestion_manifest.py`

Evidência relacionada: `docs/validation/evidence/ingestion/ingestion_manifest.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
