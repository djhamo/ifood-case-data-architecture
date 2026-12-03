# Homologação EDA

Status: execução e análise concluídas; regressão e CI a confirmar. Consulte [evidências](eda-results-validation.md).

1. Executar Ruff check e format, testes unitários e integração.
2. Executar notebook 15 sem reprocessamentos concorrentes.
3. Conferir cinco competências de origem e total Bronze de referência 16.186.386.
4. Conferir diferenças zero, cobertura de janeiro a maio e registros fora do período.
5. Conferir totais mensais e médias com as views Gold; comparar denominadores.
6. Conferir quantis ordenados, limites IQR, contagens e correlações indefinidas.
7. Revisar gráficos, registrar insights reais em analysis/README.md e exportar evidências.
8. Aprovar CI e publicar tag somente após homologação.

Limitações: quantis aproximados, múltiplas leituras distribuídas, ausência de snapshot
transacional entre tabelas, ausência de inferência causal e de comprovação de cobertura
integral por dia. O notebook não modifica tabelas. Não executar junto com ingestões.
Os identificadores de execução exportados auxiliam rastreabilidade, mas não fixam
versões Delta para reprodução futura. A análise de flags considera apenas Gold atual.
