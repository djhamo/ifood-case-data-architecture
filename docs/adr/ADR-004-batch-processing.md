# ADR-004 — Processamento batch mensal

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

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
