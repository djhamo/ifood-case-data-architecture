# ADR-006 — Governança com Unity Catalog

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

É necessário organizar tabelas e recursos no Databricks.

## Decisão

Utilizar catálogo ifood_case e schemas landing, bronze, silver, gold e monitoring. Manter Volume para staging quando necessário.

## Alternativas consideradas

- Metastore local como plataforma principal.
- catálogo externo próprio.

## Justificativa e consequências positivas

Organização e controle centralizado de recursos gerenciados.

## Limitações e consequências negativas

Spark local não reproduz integralmente a governança do Unity Catalog.

## Critérios de aceitação

Validar catálogo, schemas, volume e tabela Delta gerenciada.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 002, 005, 022.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Catálogo e tabelas; RBAC e segregação não auditados.

Código: `src/pipelines/gold.py`

Testes relacionados (não reexecutados): `tests/integration/test_delta_environment.py`

Evidência relacionada: `docs/validation/evidence/databricks/validation-report.json`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
