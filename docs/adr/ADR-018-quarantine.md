# ADR-018 — Quarentena e elegibilidade analítica

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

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


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Quarentena e elegibilidade; reconciliação agregada.

Código: `src/quality/quarantine.py`, `src/quality/validator.py`

Testes relacionados (não reexecutados): `tests/unit/test_silver_quality.py`

Evidência relacionada: `analysis/results/eda/quality.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
