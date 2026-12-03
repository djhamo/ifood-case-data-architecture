# ADR-030 — Business Analytics integrada à Gold

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto
O desafio requer indicadores financeiros mensais e passageiros por hora em maio, considerando toda a frota. A Gold já oferece views com regras de elegibilidade e calendário.

## Decisão
Consumir as views existentes via PySpark e SQL, sem duplicar regras nem persistir novas tabelas. Apresentar média dos totais mensais e média por viagem (mensal e ponderada); para passageiros, média por viagem elegível e média diária por hora. Exportar somente agregados e metadados no Volume existente; versionar evidências e checksums.

## Alternativas
Recalcular diretamente da Bronze/Silver duplicaria regras; materializar novas tabelas acrescentaria manutenção; usar EDA horária de cinco meses não responderia maio.

## Consequências
Consistência sem nova ingestão; dependência das views dinâmicas e da cobertura da Gold. A versão Delta registrada não fixa snapshot. Evitar concorrência e validar resultados antes de publicação. Evolução futura: snapshot explícito e reconciliação automatizada.

[Relatório](../../analysis/business/business-report.md)


## Revisão de rastreabilidade — 03/12/2026

Status anterior: proposta de registro retrospectivo; aceite formal pendente.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Views e agregados; checksums conferidos; snapshot não fixado.

Código: `src/analytics/business_metrics.py`, `src/pipelines/gold.py`

Testes relacionados (não reexecutados): `tests/integration/test_business_metrics.py`

Evidência relacionada: `analysis/results/business/SHA256SUMS.txt`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
