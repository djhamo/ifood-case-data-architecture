# ADR-003 — Delta Lake como formato transacional

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Reprocessamentos mensais precisam de consistência.

## Decisão

Utilizar Delta nas camadas Bronze, Silver e Gold.

## Alternativas consideradas

- Parquet sem log transacional.
- banco relacional.

## Justificativa e consequências positivas

Transações por tabela, histórico e substituição seletiva.

## Limitações e consequências negativas

Não oferece atomicidade automática entre tabelas; requer manutenção.

## Critérios de aceitação

Validar escrita, leitura, histórico e reprocessamento.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 001, 002.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Delta e replaceWhere presentes; atomicidade por tabela.

Código: `src/pipelines/bronze.py`, `src/pipelines/silver.py`

Testes relacionados (não reexecutados): `tests/integration/test_delta_environment.py`

Evidência relacionada: `docs/validation/evidence/databricks/validation-report.json`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
