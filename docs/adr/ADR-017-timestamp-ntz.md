# ADR-017 — Semântica temporal com TimestampNTZ

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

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
