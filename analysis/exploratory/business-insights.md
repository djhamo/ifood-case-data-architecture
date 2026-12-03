# Insights de negócio — resultados exploratórios

| Insight | Evidência | Aplicação potencial |
|---|---|---|
| Demanda crescente no recorte | +14,57% de janeiro a maio | Planejamento de capacidade |
| Valor total crescente | +22,81% no mesmo recorte | Planejamento financeiro |
| Pico de viagens | 18h, cinco meses | Distribuição de capacidade |
| Viagens individuais | 75,48% das elegíveis | Perfil de ocupação |
| Concentração de registros | VendorID 2: 72,96% | Monitoramento da fonte |

## Preparação das perguntas obrigatórias

A média dos cinco totais mensais é US$ 90,114,287.78 (notação decimal internacional). O valor médio ponderado por viagem é US$ 27.84. São métricas distintas; o total_amount registrado não representa lucro líquido. A resposta oficial será reconciliada com a view Gold na etapa seguinte.

Para maio, a EDA registra 3.513.577 viagens, 3.411.840 elegíveis para passageiros e 4.636.014 passageiros contabilizados. O CSV horário atual agrega janeiro a maio e não permite obter isoladamente os 24 indicadores horários de maio. A próxima etapa deverá consultar `ifood_case.gold.vw_hourly_passengers` para maio e distinguir média por viagem elegível de média diária do total de passageiros por hora (31 dias).

Não há evidência para inferir número de veículos, causalidade, lucro ou tendência anual. As aplicações são hipóteses de uso, não recomendações operacionais validadas.
