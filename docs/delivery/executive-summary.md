# Resumo executivo

A solução disponibiliza viagens NYC TLC Yellow Taxi de janeiro a maio de 2023 em Lakehouse Medallion, com versionamento da fonte, contrato, manifesto, qualidade e consumo SQL/PySpark.

| Indicador | Resultado |
|---|---:|
| Bronze | 16.186.386 |
| Gold | 16.185.591 |
| Quarentena | 795 |
| Aproveitamento | 99,9951% |
| População analítica | 16.185.487 |
| Valor acumulado | US$ 450.571.438,91 |
| Média dos totais mensais | US$ 90.114.287,78 |
| Média ponderada por viagem | US$ 27,84 |
| Passageiros em maio | 4.636.014 |
| Média por viagem elegível em maio | 1,3588 |

Pergunta 1: média dos cinco totais mensais; relatório inclui média por viagem em cada mês. Pergunta 2: média por viagem elegível em cada hora de maio; relatório inclui média diária da frota por hora. `total_amount` é valor cobrado registrado, não receita líquida. As 24 horas estão no [relatório de negócio](../../analysis/business/business-report.md).

87 testes locais aprovados no XML registrado. Evidências analíticas preservadas. CI remoto, evidências operacionais e publicação final ainda dependem de confirmação. Não há necessidade identificada de reprocessamento para a entrega.
