# Fluxo de dados e operação

1. Notebooks 00–04: setup, validação de ambientes, bootstrap e storage.
2. 05–06: download, SHA-256, Landing e profiling local/Databricks.
3. 07–08: comparação de estruturas e contrato; informar IDs reais dos relatórios.
4. 09: registrar e selecionar versões explicitamente.
5. 10: Bronze por competência; versão já reconciliada pode ser ignorada.
6. 11–12: Silver, quarentena, métricas e reconciliação.
7. 13–14: Gold, fato e views; validação de conteúdo.
8. 15–16: EDA e Business Analytics; exportar agregados.

Reprocessamento por `replaceWhere` de competência de origem, não por mês do evento. Operar com escritor único; verificar manifesto e contagens após falha antes de repetir. Não presumir atomicidade entre tabelas. Não reprocessar dados apenas para recuperar evidências históricas.

Reconciliação registrada: 16.186.386 Bronze = 16.185.591 aceitos + 795 rejeitados. Gold = 16.185.591; filtro de evento exclui 104 da população analítica, resultando em 16.185.487.
