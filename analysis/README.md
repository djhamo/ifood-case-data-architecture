# Análise exploratória

Execute `notebooks/15_exploratory_data_analysis.ipynb` no Databricks com a Gold homologada.
A lógica distribuída está em `src/analytics/exploratory.py`. Os resultados não são
pré-calculados neste pacote. Exporte CSVs agregados e PNGs em diretório autorizado.

## Interpretação a preencher após execução

- Volumetria e cobertura: meses, dias ausentes e mudanças de volume.
- Qualidade: reconciliação Bronze = Gold + quarentena; flags podem coexistir.
- Finanças: valores negativos elegíveis mantidos; total_amount não é lucro líquido.
- Passageiros: zeros elegíveis mantidos; nulos e negativos inelegíveis.
- Distância e duração: negativos excluídos apenas das respectivas estatísticas.
- Outliers: IQR aproximado, sem remoção; atenção a IQR zero em variáveis discretas.
- Correlação: Pearson por pares disponíveis, sem inferência causal.
- Sazonalidade: comparar volumes e denominadores; domingo=1 no Spark.
- VendorID: categoria nula ou inesperada não deve ser descartada silenciosamente.

Não confundir competência de origem com mês do evento. A análise de negócio usa
embarques no intervalo do contrato. A reconciliação inclui toda a Gold publicada.
