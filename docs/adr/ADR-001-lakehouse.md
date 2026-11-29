# ADR-001 — Arquitetura Lakehouse

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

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
