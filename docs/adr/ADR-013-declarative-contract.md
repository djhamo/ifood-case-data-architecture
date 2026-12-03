# ADR-013 — Contrato de dados declarativo em YAML

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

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


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Contrato aprovado no pacote FIN-002; integração remota não confirmada.

Código: `src/utils/data_contract.py`

Testes relacionados (não reexecutados): `tests/unit/test_data_contract.py`

Evidência relacionada: `docs/validation/evidence/contracts/contract-acceptance-sources.json`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
