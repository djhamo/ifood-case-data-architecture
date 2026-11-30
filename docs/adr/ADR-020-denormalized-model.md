# ADR-020 — Modelo desnormalizado para consumo

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

## Contexto

O escopo analítico não exige dimensões completas.

## Decisão

Manter fato de viagens com atributos necessários e campos derivados; adiar star schema completo.

## Alternativas consideradas

- Modelo estrela completo.
- tabela agregada exclusiva.

## Justificativa e consequências positivas

Simplicidade e flexibilidade no escopo do case.

## Limitações e consequências negativas

Dimensões podem ser necessárias em evolução futura.

## Critérios de aceitação

Responder às perguntas com SQL e documentar granularidade de um registro de origem aceito.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 008.
