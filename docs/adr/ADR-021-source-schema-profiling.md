# ADR-021 — Profiling estrutural da fonte

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Dicionário oficial não garante correspondência física dos cinco Parquet.

## Decisão

Inspecionar metadados com PyArrow, schema com PySpark via Factory, SHA-256 e diferenças mensais; persistir JSON.

## Alternativas consideradas

- Inferência durante ingestão.
- leitura integral de registros.
- dicionário isolado.

## Justificativa e consequências positivas

Detecta divergências antes da Bronze.

## Limitações e consequências negativas

Nulabilidade declarada não mede nulos reais; hash lê todos os bytes.

## Critérios de aceitação

Inspecionar cinco arquivos, comparar ambientes e revisar contrato.

## Evidências e homologação

Cinco testes unitários relatados; profiling dos arquivos reais ainda pendente.

## Dependências e relações

ADRs 011, 013, 019, 022.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Profiles recuperados; nulabilidade estrutural não mede nulos reais.

Código: `src/ingestion/source_profiler.py`, `src/ingestion/profiling_comparison.py`

Testes relacionados (não reexecutados): `tests/unit/test_source_profiler.py`, `tests/unit/test_profiling_comparison.py`

Evidência relacionada: `docs/validation/evidence/profiling/comparison/e63255c4269e4ebc8fdc7417fa3dbbc1.json`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
