# Relatório técnico de análise exploratória

## 1. Objetivo e escopo

Caracterizar os registros NYC Yellow Taxi de janeiro a maio de 2023 e preparar a etapa de Business Analytics. Fonte: `ifood_case.gold.fact_yellow_taxi_trips`; reconciliação com Bronze e Quarantine. O grão é um registro de viagem, não um veículo identificado. O notebook 15 usa `src/analytics/exploratory.py` para agregações PySpark e coleta apenas resultados agregados para visualização.

## 2. Metodologia

A reconciliação usa `_source_month` sem filtro de evento. A análise usa `pickup_date` no intervalo [2023-01-01, 2023-06-01), com `reference_month` para agregação mensal. Valores financeiros e passageiros respeitam os flags de elegibilidade da Gold; zeros e valores monetários negativos elegíveis são mantidos. Distância e duração não negativas são usadas nas respectivas estatísticas. Quantis aproximados P01/P25/P50/P75/P99 (accuracy 10000); desvio padrão amostral; Pearson por pares não nulos; IQR com multiplicador 1,5, sem exclusão de registros. `weekday` segue Spark: domingo=1, sábado=7.

## 3. Indicadores consolidados

| Indicador | Resultado |
|---|---:|
| Bronze | 16.186.386 |
| Gold | 16.185.591 |
| Quarantine | 795 |
| Fora do período de eventos | 104 |
| População analítica | 16.185.487 |
| Dias observados | 151/151 |
| Total monetário | US$ 450.571.438,91 |
| Média ponderada por viagem | US$ 27.84 |
| Passageiros contabilizados | 21.458.038 |
| Viagens elegíveis para passageiros | 15.757.569 |
| Média de passageiros por viagem elegível | 1.361761 |

## 4. Volumetria e finanças

| reference_month | trips | revenue_eligible_trips | total_amount | avg_amount | passenger_eligible_trips | total_passengers | avg_passengers |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2023-01-01 | 3066723 | 3066723 | 82863536.11 | 27.020222 | 2994980 | 4080769 | 1.362536310760005 |
| 2023-02-01 | 2913727 | 2913727 | 78371073.30 | 26.897192 | 2837167 | 3838248 | 1.3528452854555266 |
| 2023-03-01 | 3403303 | 3403303 | 94620580.83 | 27.802573 | 3316030 | 4481339 | 1.3514169051546578 |
| 2023-04-01 | 3288157 | 3288157 | 92953377.51 | 28.269142 | 3197552 | 4421668 | 1.3828291142724185 |
| 2023-05-01 | 3513577 | 3513577 | 101762871.16 | 28.962755 | 3411840 | 4636014 | 1.3588017023072594 |

![Viagens mensais](../figures/eda/monthly_trips.png)

![Evolução diária](../figures/eda/daily_trips.png)

![Valor total mensal](../figures/eda/monthly_total_amount.png)

Maio tem o maior volume; janeiro a maio apresentam crescimento de 14,57% no volume e 22,81% no valor total. Fevereiro tem menos dias; a média diária supera janeiro. Extremos diários: 65.777 em 02/01 e 134.666 em 18/05. Cobertura de dias não comprova completude de todas as viagens.

## 5. Passageiros e temporalidade

| passenger_group | count |
| --- | --- |
| 0 | 273478 |
| 1 | 11893984 |
| 2 | 2356669 |
| 3 | 577603 |
| 4 | 300125 |
| 5 | 217068 |
| 6 | 138530 |
| 7+ | 112 |
| Inelegível | 427918 |

![Distribuição de passageiros](../figures/eda/passenger_distribution_count.png)

![Média horária](../figures/eda/hourly_avg_passengers.png)

Uma pessoa representa 73,49% de todos os registros analíticos e 75,48% dos elegíveis. Pico de viagens às 18h (1.152.124); mínimo às 04h (86.808). Maior média por viagem às 02h (1,4364), menor às 06h (1,2415). Esses resultados horários abrangem cinco meses, não apenas maio. As 168 combinações dia da semana/hora estão disponíveis no CSV `weekday_hour.csv`.

## 6. Estatística descritiva

| Variável | Mín. | P01 | P25 | P50 | P75 | P99 | Máx. | Média | Desvio padrão |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Valor USD | -982,95 | 4,50 | 15,70 | 20,60 | 29,80 | 102,70 | 6.304,90 | 27,84 | 22,94 |
| Passageiros | 0 | 0 | 1 | 1 | 1 | 5 | 9 | 1,36 | 0,89 |
| Distância (mi) | 0 | 0 | 1,07 | 1,80 | 3,40 | 20,13 | 342.344,85 | 4,02 | 253,84 |
| Duração (min) | 0 | 0,75 | 7,42 | 12,17 | 19,67 | 64,70 | 10.029,18 | 16,83 | 43,02 |

Médias acima das medianas sugerem assimetria à direita. Distância máxima e duração máxima (aprox. 6,96 dias) são sinais para investigação, não evidência de causa determinada.

## 7. Outliers

| Variável | Limites IQR aproximados | Ocorrências | % elegível |
|---|---|---:|---:|
| Valor | -5,45 a 50,95 | 1.999.079 | 12.35 |
| Passageiros | 1 a 1 | 3.863.585 | 24.52 |
| Distância | -2,425 a 6,895 | 2.103.876 | 13.00 |
| Duração | -10,9583 a 38,0417 | 969.080 | 5.99 |

IQR zero para passageiros torna qualquer quantidade diferente de 1 um outlier; isso não equivale a erro de domínio. Nenhum extremo foi removido por este método.

## 8. Fornecedores

| VendorID | trips | revenue_eligible_trips | total_amount | avg_amount | passenger_eligible_trips | total_passengers | avg_passengers |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 4372560 | 4372560 | 116558487.20 | 26.656807 | 4260202 | 5184211.0 | 1.2168932365178928 |
| 2 | 11809690 | 11809690 | 333860946.91 | 28.270086 | 11497367 | 16273827.0 | 1.4154394654010785 |
| 6 | 3237 | 3237 | 152004.80 | 46.958542 | 0 | N/D | N/D |

VendorID 2 concentra 72,96% dos registros. VendorID 6 tem 3.237 registros, todos inelegíveis para passageiros. A regra atual sinaliza esse código; a validade histórica do domínio requer verificação documental. VendorID identifica fornecedor, não táxi individual.

## 9. Correlações

| Par | Pearson | Pares |
|---|---:|---:|
| Valor × passageiros | 0,035481 | 15.757.569 |
| Valor × distância | 0,015996 | 16.185.487 |
| Valor × duração | 0,229087 | 16.185.487 |
| Passageiros × distância | 0,004962 | 15.757.569 |
| Passageiros × duração | 0,021094 | 15.757.569 |
| Distância × duração | 0,004862 | 16.185.487 |

Associações lineares fracas. A influência de extremos é hipótese; análise de sensibilidade P01–P99 e Spearman são propostas não executadas.

## 10. Limitações

Não há inferência causal, garantia de completude da fonte, identificação individual da frota ou generalização anual. Metadados registram lotes e execuções Gold, mas não versões Delta fixadas. As métricas foram conferidas nos agregados exportados, não recalculadas nas tabelas. Ver [qualidade](data-quality-insights.md) e [insights](business-insights.md).
