# ADR-017 — Semântica temporal com TimestampNTZ

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Horários de viagem representam tempo local de Nova York, hipótese a confirmar na fonte.

## Decisão

Propor TIMESTAMP_NTZ para eventos após validar metadados e semântica; manter instantes técnicos em UTC.

## Alternativas consideradas

- Converter tudo automaticamente para UTC.
- armazenar strings.

## Justificativa e consequências positivas

Preserva hora civil para análises horárias.

## Limitações e consequências negativas

Ambiguidade de horário de verão e diferenças de interpretação entre runtimes.

## Critérios de aceitação

Inspecionar metadados Parquet e validar horas e datas nos dois ambientes.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 013, 021.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Aceito como estratégia — implementação/homologação conforme evidências.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. TIMESTAMP_NTZ preservado; sem teste independente de horário de verão ou paridade de valores.

Código: `src/utils/data_contract.py`, `src/pipelines/bronze.py`

Testes relacionados (não reexecutados): `tests/unit/test_bronze.py`

Evidência relacionada: `docs/validation/evidence/contracts/contract-validation-v1.1.0.json`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
