# Business Analytics

Execute o notebook 16 no Databricks após homologar a Gold. As consultas SQL desta pasta
são alternativas de consumo das mesmas views. Não alteram dados.

## Pergunta 1

Média dos totais mensais da frota: soma dos valores elegíveis de janeiro a maio dividida
por cinco. A EDA registrou US$ 450.571.438,91, resultando em US$ 90.114.287,78 por mês
(arredondado). Resultado preliminar, a reconciliar com a execução do notebook 16.
Também apresentamos a média por viagem de cada mês e a média ponderada global.
Valores negativos elegíveis são mantidos. Total registrado não equivale a lucro líquido.

## Pergunta 2

Para cada hora de maio, a resposta principal é a soma de passageiros elegíveis dividida
pela quantidade de viagens elegíveis naquela hora. A alternativa é a soma dividida pelos
31 dias do mês. Zeros elegíveis permanecem; nulos e negativos são excluídos.
Hora sem viagens: média por viagem nula, média diária zero. Hora com viagens mas sem
passageiros elegíveis: ambas nulas. A EDA agregada dos cinco meses não responde esta pergunta.
Os 24 valores de maio dependem da execução real do notebook.

## Evidências

Exportar os três CSVs, três PNGs e metadata.json; revisar antes de versionar em
`analysis/results/business/` e `analysis/figures/business/`.
