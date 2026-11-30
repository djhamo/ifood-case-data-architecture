# ADR-018 — Quarentena e elegibilidade analítica

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

## Contexto

Nem toda anomalia invalida todas as métricas.

## Decisão

Quarentenar pickup/dropoff nulos ou duração negativa; sinalizar outras anomalias; manter elegibilidade independente para receita e passageiros.

## Alternativas consideradas

- Excluir toda linha com qualquer anomalia.
- aceitar tudo sem flags.

## Justificativa e consequências positivas

Preserva informação e explica exclusões.

## Limitações e consequências negativas

Regras definitivas dependem da EDA; não confundir flags com rejeições.

## Critérios de aceitação

Reconciliar Bronze = Silver + quarentena por lote e testar elegibilidade.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 009, 013.
