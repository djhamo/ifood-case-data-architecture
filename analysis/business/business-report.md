# Relatório de Business Analytics — NYC Yellow Taxi

## Escopo e rastreabilidade

Notebook 16, execução exportada em 2026-12-03T17:09:28.857010+00:00 (UTC), tabela `ifood_case.gold.fact_yellow_taxi_trips`, versão Delta 12, contrato 1.1.0. Período financeiro janeiro–maio de 2023; passageiros exclusivamente maio de 2023. A versão registrada não equivale a leitura com snapshot fixado.

## Pergunta 1 — Qual a média de valor total (total_amount) recebido em um mês considerando todos os yellow táxis da frota?

**US$ 90.114.287,78 por mês**, média dos cinco totais mensais (450.571.438,91 / 5). A média ponderada por viagem é US$ 27,84 (16.185.487 viagens elegíveis). A interpretação alternativa, média por viagem em cada mês, está na tabela.

| Mês | Viagens | Elegíveis | Total (US$) | Média por viagem (US$) |
|---|---:|---:|---:|---:|
| 2023-01 | 3.066.723 | 3.066.723 | 82.863.536,11 | 27,02 |
| 2023-02 | 2.913.727 | 2.913.727 | 78.371.073,30 | 26,90 |
| 2023-03 | 3.403.303 | 3.403.303 | 94.620.580,83 | 27,80 |
| 2023-04 | 3.288.157 | 3.288.157 | 92.953.377,51 | 28,27 |
| 2023-05 | 3.513.577 | 3.513.577 | 101.762.871,16 | 28,96 |

![Total mensal](../figures/business/monthly_revenue.png)

## Pergunta 2 — Qual a média de passageiros (passenger_count) por cada hora do dia que pegaram táxi no mês de maio considerando todos os táxis da frota?

A resposta principal é passageiros / viagens elegíveis por hora; a alternativa é passageiros / 31 dias. Em maio: 3.513.577 viagens, 3.411.840 elegíveis, 4.636.014 passageiros contabilizados; média ponderada 1,3588. Média diária global: 149.548,84 passageiros.

| Hora | Viagens | Elegíveis | Passageiros | Média por viagem | Média diária |
|---|---:|---:|---:|---:|---:|
| 00h | 94.073 | 90.799 | 128.112 | 1,4109 | 4.132,65 |
| 01h | 61.343 | 59.037 | 83.857 | 1,4204 | 2.705,06 |
| 02h | 39.691 | 38.072 | 54.693 | 1,4366 | 1.764,29 |
| 03h | 26.083 | 24.833 | 35.650 | 1,4356 | 1.150,00 |
| 04h | 18.024 | 16.307 | 22.646 | 1,3887 | 730,52 |
| 05h | 20.302 | 18.754 | 23.719 | 1,2647 | 765,13 |
| 06h | 49.485 | 46.866 | 57.865 | 1,2347 | 1.866,61 |
| 07h | 99.577 | 94.473 | 118.318 | 1,2524 | 3.816,71 |
| 08h | 135.523 | 129.158 | 163.493 | 1,2658 | 5.273,97 |
| 09h | 150.166 | 144.965 | 186.022 | 1,2832 | 6.000,71 |
| 10h | 162.479 | 158.102 | 208.478 | 1,3186 | 6.725,10 |
| 11h | 176.552 | 172.196 | 229.629 | 1,3335 | 7.407,39 |
| 12h | 190.257 | 185.621 | 250.252 | 1,3482 | 8.072,65 |
| 13h | 194.818 | 190.153 | 257.836 | 1,3559 | 8.317,29 |
| 14h | 211.937 | 206.766 | 281.459 | 1,3612 | 9.079,32 |
| 15h | 216.562 | 211.184 | 290.038 | 1,3734 | 9.356,06 |
| 16h | 216.396 | 211.034 | 289.587 | 1,3722 | 9.341,52 |
| 17h | 236.201 | 230.220 | 314.257 | 1,3650 | 10.137,32 |
| 18h | 250.489 | 244.353 | 332.393 | 1,3603 | 10.722,35 |
| 19h | 224.288 | 219.288 | 300.485 | 1,3703 | 9.693,06 |
| 20h | 198.819 | 194.564 | 268.770 | 1,3814 | 8.670,00 |
| 21h | 203.316 | 198.448 | 278.204 | 1,4019 | 8.974,32 |
| 22h | 189.026 | 183.432 | 258.812 | 1,4109 | 8.348,77 |
| 23h | 148.170 | 143.215 | 201.439 | 1,4065 | 6.498,03 |

![Média por viagem](../figures/business/may_avg_passengers.png)

![Média diária](../figures/business/may_daily_passengers.png)

## Metodologia e limites

Consumo das views `vw_monthly_revenue` e `vw_hourly_passengers` da Gold. Mês e hora do embarque, não competência do arquivo; horário local de Nova York. Valores negativos elegíveis e passageiros zero elegíveis preservados; nulos e negativos de passageiros excluídos. WARNING não implica descarte. Sem exclusão arbitrária por fornecedor. `total_amount` é valor cobrado registrado, não lucro líquido. Médias arredondadas apenas na apresentação. Cobertura de 31 dias observados não prova completude da fonte. Não inferir indivíduos únicos a partir da soma de passageiros. Resultados exportados validados; testes, CI e SQL independente pendentes de confirmação.

[CSV e metadados](../results/business/) · [Validação](../../docs/validation/business-results-validation.md)
