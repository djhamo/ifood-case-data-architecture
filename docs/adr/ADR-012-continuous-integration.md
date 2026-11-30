# ADR-012 — Testes automatizados e integração contínua

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

## Contexto

Mudanças de infraestrutura podem introduzir regressões.

## Decisão

Utilizar Pytest, Ruff e GitHub Actions com jobs de qualidade e integração Spark/Delta em Linux; preservar evidências JUnit.

## Alternativas consideradas

- Testes exclusivamente manuais.
- acesso obrigatório ao bucket no CI.

## Justificativa e consequências positivas

Feedback reproduzível sem credenciais externas.

## Limitações e consequências negativas

CI Linux não substitui homologação Windows e Databricks.

## Critérios de aceitação

Executar jobs com sucesso e registrar resultados.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 011.
