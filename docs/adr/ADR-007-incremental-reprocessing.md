# ADR-007 — Reprocessamento incremental por competência

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Arquivos podem ser republicados ou uma execução pode falhar.

## Decisão

Identificar versão por competência e SHA-256; ignorar versão concluída idêntica; substituir seletivamente _source_month com replaceWhere após validação.

## Alternativas consideradas

- Append indiscriminado.
- recarga total.
- merge por identificador inexistente.

## Justificativa e consequências positivas

Idempotência e menor custo de reprocessamento.

## Limitações e consequências negativas

Manifesto e recuperação por etapa necessários; sem transação entre tabelas.

## Critérios de aceitação

Reexecutar mesmo arquivo sem duplicar e substituir versão corrigida preservando outras competências.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 003, 004, 015.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. replaceWhere e seleção por hash; teste ponta a ponta de versão corrigida não demonstrado; escritor único.

Código: `src/pipelines/bronze.py`, `src/pipelines/silver.py`, `src/monitoring/ingestion_manifest.py`

Testes relacionados (não reexecutados): `tests/unit/test_bronze.py`, `tests/unit/test_ingestion_manifest.py`

Evidência relacionada: `docs/validation/evidence/silver/pipeline_runs.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
