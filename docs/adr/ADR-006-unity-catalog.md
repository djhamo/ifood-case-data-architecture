# ADR-006 — Governança com Unity Catalog

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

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
