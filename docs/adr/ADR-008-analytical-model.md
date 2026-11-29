# ADR-008 — Modelo analítico com fato e views

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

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
