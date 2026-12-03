# ADR-009 — Qualidade de dados com PySpark

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Registros inválidos podem distorcer indicadores.

## Decisão

Implementar regras declaradas em PySpark, flags, métricas e gates antes da publicação Gold.

## Alternativas consideradas

- Limpeza manual.
- framework externo obrigatório.

## Justificativa e consequências positivas

Regras testáveis e processamento distribuído.

## Limitações e consequências negativas

Limiares e semântica dependem de EDA.

## Critérios de aceitação

Testar regras críticas, registrar resultados e reconciliar registros.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 005, 018.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Regras e métricas presentes; cobertura exaustiva não demonstrada.

Código: `src/quality/rules.py`, `src/quality/validator.py`, `src/monitoring/data_quality_results.py`

Testes relacionados (não reexecutados): `tests/unit/test_silver_quality.py`

Evidência relacionada: `docs/validation/evidence/data-quality/data_quality_results.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
