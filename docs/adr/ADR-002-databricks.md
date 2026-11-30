# ADR-002 — Databricks como plataforma de processamento

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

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
