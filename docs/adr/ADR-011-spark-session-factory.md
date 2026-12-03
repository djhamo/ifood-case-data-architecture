# ADR-011 — Spark Session Factory

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Windows e Databricks possuem dependências e inicialização diferentes.

## Decisão

Centralizar get_spark_session, reutilizar sessão gerenciada, configurar Java/Hadoop/Delta apenas no ambiente local e respeitar overrides.

## Alternativas consideradas

- Configurar Spark em cada notebook.
- instalar Spark no Databricks.

## Justificativa e consequências positivas

Portabilidade e menor duplicação.

## Limitações e consequências negativas

Dependências nativas Windows exigem instalação confiável; versões distintas precisam de testes.

## Critérios de aceitação

Validar workers, Delta e identidade da sessão gerenciada.

## Evidências e homologação

Smoke local e reutilização da sessão Databricks relatados; revisar caminhos internos após empacotamento.

## Dependências e relações

ADRs 002, 003.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Factory e reutilização de sessão; diferenças Windows/runtime.

Código: `src/utils/spark_session.py`

Testes relacionados (não reexecutados): `tests/unit/test_spark_session.py`, `tests/integration/test_factory_environment.py`

Evidência relacionada: `docs/validation/evidence/databricks/validation-report.json`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
