# ADR-010 — Otimização física orientada por evidências

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Particionamento prematuro pode gerar arquivos pequenos.

## Decisão

Não impor particionamento físico inicial; avaliar volume, consultas e suporte do runtime antes de otimizar.

## Alternativas consideradas

- Particionar por hora ou mês desde o início.
- otimizar indiscriminadamente.

## Justificativa e consequências positivas

Evita complexidade sem benefício medido.

## Limitações e consequências negativas

Pode exigir revisão após crescimento.

## Critérios de aceitação

Medir tamanho de arquivos e desempenho antes de escolher otimização.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 003, 008.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Sem particionamento explícito nos escritores examinados; teste indicado é funcional, não benchmark; desempenho ótimo não comprovado.

Código: `src/pipelines/bronze.py`, `src/pipelines/silver.py`, `src/pipelines/gold.py`

Testes relacionados (não reexecutados): `tests/unit/test_gold.py`

Evidência relacionada: `analysis/results/eda/quality.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
