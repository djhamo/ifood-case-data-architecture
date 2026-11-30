# ADR-011 — Spark Session Factory

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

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
