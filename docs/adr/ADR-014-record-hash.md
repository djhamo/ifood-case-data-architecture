# ADR-014 — Hash de conteúdo para rastreabilidade

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

A fonte não oferece identificador único confiável de viagem.

## Decisão

Gerar _record_hash por serialização determinística dos atributos originais e SHA-256; não tratá-lo como chave única nem remover duplicatas automaticamente.

## Alternativas consideradas

- ID aleatório como identidade de origem.
- deduplicação indiscriminada.

## Justificativa e consequências positivas

Permite comparar conteúdo e investigar repetições.

## Limitações e consequências negativas

Registros legítimos podem compartilhar conteúdo; canonicalização precisa ser especificada.

## Critérios de aceitação

Testar estabilidade, tratamento de nulos e preservação de registros repetidos.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 013.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. sha2 sobre conteúdo; teste Bronze cobre tipos, não estabilidade do hash de registro; manifesto hash de arquivo não prova hash de linha.

Código: `src/pipelines/bronze.py`

Testes relacionados (não reexecutados): `tests/unit/test_bronze.py`

Evidência relacionada: `docs/validation/evidence/ingestion/ingestion_manifest.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
