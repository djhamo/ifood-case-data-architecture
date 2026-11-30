# ADR-007 — Reprocessamento incremental por competência

## Status

Aceito como estratégia — implementação/homologação conforme evidências.

## Contexto

Arquivos podem ser republicados ou uma execução pode falhar.

## Decisão

Identificar versão por competência e SHA-256; ignorar versão concluída idêntica; substituir seletivamente _source_month com replaceWhere após validação.

## Alternativas consideradas

- Append indiscriminado.
- recarga total.
- merge por identificador inexistente.

## Justificativa e consequências positivas

Idempotência e menor custo de reprocessamento.

## Limitações e consequências negativas

Manifesto e recuperação por etapa necessários; sem transação entre tabelas.

## Critérios de aceitação

Reexecutar mesmo arquivo sem duplicar e substituir versão corrigida preservando outras competências.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 003, 004, 015.
