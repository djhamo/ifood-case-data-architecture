# ADR-010 — Otimização física orientada por evidências

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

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
