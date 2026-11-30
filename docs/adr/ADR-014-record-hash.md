# ADR-014 — Hash de conteúdo para rastreabilidade

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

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
