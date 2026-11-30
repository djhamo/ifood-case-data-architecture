# ADR-015 — Separação entre competência de origem e evento

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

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
