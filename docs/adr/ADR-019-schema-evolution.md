# ADR-019 — Evolução controlada de schema

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Arquivos mensais podem variar em nomes e tipos.

## Decisão

Inspecionar cada arquivo, bloquear incompatibilidades não aprovadas e versionar contrato semanticamente; evitar mergeSchema indiscriminado.

## Alternativas consideradas

- Aceitar automaticamente qualquer alteração.
- schema fixo sem revisão.

## Justificativa e consequências positivas

Evita mudanças silenciosas.

## Limitações e consequências negativas

Requer análise e aprovação de aliases e conversões.

## Critérios de aceitação

Testar coluna ausente, inesperada, capitalização e tipo incompatível.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 013, 021.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Aliases e tipos compatíveis; histórico preservado.

Código: `src/quality/schema_normalizer.py`, `src/ingestion/profiling_comparison.py`

Testes relacionados (não reexecutados): `tests/unit/test_schema_normalizer.py`

Evidência relacionada: `docs/validation/evidence/contracts/contract-validation-v1.1.0.json`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
