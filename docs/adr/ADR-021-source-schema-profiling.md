# ADR-021 — Profiling estrutural da fonte

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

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
