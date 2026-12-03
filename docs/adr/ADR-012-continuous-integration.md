# ADR-012 — Testes automatizados e integração contínua

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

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


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Workflow e XML histórico; CI do commit final pendente.

Código: `.github/workflows/ci.yml`

Testes relacionados (não reexecutados): `tests/integration/test_delta_environment.py`

Evidência relacionada: `docs/validation/evidence/ci/business-analytics-pytest.xml`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
