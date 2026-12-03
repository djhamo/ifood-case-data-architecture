# ADR-002 — Databricks como plataforma de processamento

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

O desafio exige PySpark e recomenda Databricks.

## Decisão

Utilizar Databricks Free Edition para execução gerenciada e Spark local para desenvolvimento.

## Alternativas consideradas

- Spark exclusivamente local.
- infraestrutura AWS própria.

## Justificativa e consequências positivas

Reduz esforço operacional e facilita demonstração.

## Limitações e consequências negativas

Free Edition possui restrições de compute e conectividade; versões locais diferem.

## Critérios de aceitação

Validar processamento, catálogo e operações Delta nos ambientes.

## Evidências e homologação

Validação Databricks relatada: 8/8 testes aprovados; não implica paridade completa com Spark local.

## Dependências e relações

ADRs 001.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Sessão gerenciada e local previstas; runtime distinto.

Código: `src/utils/spark_session.py`

Testes relacionados (não reexecutados): `tests/integration/test_factory_environment.py`

Evidência relacionada: `docs/validation/evidence/databricks/validation-report.json`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
