# Business Analytics

Notebook 16 executado no Databricks; resultados exportados e reconciliados com a EDA. Homologação técnica local confirmada pelo responsável; XML registra 87 testes aprovados, sem falhas, erros ou ignorados (03/12/2026, 60,678 s). CI remoto e associação ao commit final ainda a confirmar.

- [Respostas oficiais e metodologia](business-report.md)
- [Insights](business-insights.md)
- [SQL financeiro](monthly_revenue.sql) e [SQL de passageiros](hourly_passengers.sql)
- [Evidências](../results/business/) e [gráficos](../figures/business/)
- [Validação](../../docs/validation/business-results-validation.md)

Executar notebook 16 após Gold homologada, sem reprocessamento concorrente. As consultas são somente leitura; comparar seus resultados com os CSVs. Exportar com `EXPORT = True` para o Volume autorizado. Não substituir evidências históricas sem revisão.
