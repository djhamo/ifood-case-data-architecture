# ADR-013 — Contrato de dados declarativo em YAML

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

## Contexto

A estrutura de destino precisa ser explícita e versionada.

## Decisão

Definir yellow_taxi_v1.yaml com campos, tipos, obrigatoriedade e regras; gerar StructType e validar colunas e tipos.

## Alternativas consideradas

- Schema implícito.
- definições duplicadas em notebooks.

## Justificativa e consequências positivas

Fonte única de definição lógica.

## Limitações e consequências negativas

Contrato permanece draft até profiling; tipos de destino não equivalem aos físicos.

## Critérios de aceitação

Validar cinco campos obrigatórios e reconciliar 19 campos propostos com arquivos reais.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 005, 021.
