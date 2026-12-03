# ADR-005 — Arquitetura Medallion

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Dados brutos e dados de consumo possuem requisitos distintos.

## Decisão

Separar Landing imutável, Bronze fiel à origem, Silver normalizada e Gold analítica.

## Alternativas consideradas

- Tabela única.
- transformação direta da fonte para Gold.

## Justificativa e consequências positivas

Facilita auditoria, isolamento e evolução.

## Limitações e consequências negativas

Aumenta número de etapas e armazenamento.

## Critérios de aceitação

Demonstrar linhagem e reconciliação entre camadas.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 001, 003.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Reconciliação 16.186.386 = 16.185.591 + 795.

Código: `src/pipelines/bronze.py`, `src/pipelines/silver.py`, `src/pipelines/gold.py`

Testes relacionados (não reexecutados): `tests/integration/test_gold_analytics.py`

Evidência relacionada: `analysis/results/eda/quality.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
