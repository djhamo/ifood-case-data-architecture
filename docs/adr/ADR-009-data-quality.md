# ADR-009 — Qualidade de dados com PySpark

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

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
