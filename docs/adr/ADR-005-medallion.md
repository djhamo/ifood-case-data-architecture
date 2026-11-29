# ADR-005 — Arquitetura Medallion

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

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
