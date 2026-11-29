# ADR-016 — Precisão monetária com Decimal

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

## Contexto

Valores monetários em ponto flutuante podem introduzir imprecisão.

## Decisão

Preservar tipo original na Bronze e converter valores monetários para DECIMAL(18,2) na Silver com regra de arredondamento explícita; investigar negativos.

## Alternativas consideradas

- Double em todas as camadas.
- inteiro em centavos.

## Justificativa e consequências positivas

Precisão decimal adequada para agregações financeiras.

## Limitações e consequências negativas

Conversão pode arredondar ou exceder precisão; validar antes de publicar.

## Critérios de aceitação

Testar centavos, negativos, nulos, overflow e reconciliação.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 013.
