# ADR-019 — Evolução controlada de schema

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

## Contexto

Arquivos mensais podem variar em nomes e tipos.

## Decisão

Inspecionar cada arquivo, bloquear incompatibilidades não aprovadas e versionar contrato semanticamente; evitar mergeSchema indiscriminado.

## Alternativas consideradas

- Aceitar automaticamente qualquer alteração.
- schema fixo sem revisão.

## Justificativa e consequências positivas

Evita mudanças silenciosas.

## Limitações e consequências negativas

Requer análise e aprovação de aliases e conversões.

## Critérios de aceitação

Testar coluna ausente, inesperada, capitalização e tipo incompatível.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 013, 021.
