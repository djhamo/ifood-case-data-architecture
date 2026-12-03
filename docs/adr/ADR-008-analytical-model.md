# ADR-008 — Modelo analítico com fato e views

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

O desafio requer métricas de receita e passageiros.

## Decisão

Criar gold.fact_yellow_taxi_trips e views vw_monthly_revenue e vw_hourly_passengers, explicitando denominadores e competência do evento.

## Alternativas consideradas

- Agregações sem fato.
- cubo multidimensional completo.

## Justificativa e consequências positivas

Consultas reproduzíveis e flexíveis.

## Limitações e consequências negativas

Interpretações alternativas das perguntas precisam ser documentadas.

## Critérios de aceitação

Demonstrar soma mensal, média por viagem e médias horárias de maio com filtros de elegibilidade.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 005, 020.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Fato e views; denominadores alternativos documentados.

Código: `src/pipelines/gold.py`, `src/analytics/business_metrics.py`

Testes relacionados (não reexecutados): `tests/integration/test_business_metrics.py`

Evidência relacionada: `analysis/results/business/financial_summary.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
