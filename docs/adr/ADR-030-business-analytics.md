# ADR-030 — Business Analytics integrada à Gold

Status: proposta de registro retrospectivo; aceite formal pendente.

## Contexto
O desafio requer indicadores financeiros mensais e passageiros por hora em maio, considerando toda a frota. A Gold já oferece views com regras de elegibilidade e calendário.

## Decisão
Consumir as views existentes via PySpark e SQL, sem duplicar regras nem persistir novas tabelas. Apresentar média dos totais mensais e média por viagem (mensal e ponderada); para passageiros, média por viagem elegível e média diária por hora. Exportar somente agregados e metadados no Volume existente; versionar evidências e checksums.

## Alternativas
Recalcular diretamente da Bronze/Silver duplicaria regras; materializar novas tabelas acrescentaria manutenção; usar EDA horária de cinco meses não responderia maio.

## Consequências
Consistência sem nova ingestão; dependência das views dinâmicas e da cobertura da Gold. A versão Delta registrada não fixa snapshot. Evitar concorrência e validar resultados antes de publicação. Evolução futura: snapshot explícito e reconciliação automatizada.

[Relatório](../../analysis/business/business-report.md)
