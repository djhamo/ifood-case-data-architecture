# ADR-003 — Delta Lake como formato transacional

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

## Contexto

Reprocessamentos mensais precisam de consistência.

## Decisão

Utilizar Delta nas camadas Bronze, Silver e Gold.

## Alternativas consideradas

- Parquet sem log transacional.
- banco relacional.

## Justificativa e consequências positivas

Transações por tabela, histórico e substituição seletiva.

## Limitações e consequências negativas

Não oferece atomicidade automática entre tabelas; requer manutenção.

## Critérios de aceitação

Validar escrita, leitura, histórico e reprocessamento.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 001, 002.
