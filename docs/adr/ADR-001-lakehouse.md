# ADR-001 — Arquitetura Lakehouse

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

O desafio exige ingestão e consumo analítico de viagens NYC TLC.

## Decisão

Adotar Lakehouse com arquivos originais preservados e tabelas Delta para consumo SQL.

## Alternativas consideradas

- Data warehouse isolado.
- data lake sem camada transacional.

## Justificativa e consequências positivas

Integra armazenamento e processamento analítico com rastreabilidade.

## Limitações e consequências negativas

Exige governança de schemas e manutenção das tabelas.

## Critérios de aceitação

Demonstrar fluxo da fonte até consultas SQL.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

—.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Fluxo implementado; reconciliação agregada, não identidade de registros.

Código: `src/pipelines/bronze.py`, `src/pipelines/gold.py`

Testes relacionados (não reexecutados): `tests/integration/test_gold_analytics.py`

Evidência relacionada: `analysis/results/eda/quality.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
