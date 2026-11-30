# Homologação Gold

A fato preserva todos os registros aceitos da Silver, incluindo WARNING e duplicidades. O JSON `_raw_values` permanece na Silver; as 19 colunas do contrato e 17 colunas de rastreabilidade/qualidade são projetadas, mais dois metadados Gold. A granularidade é um registro da fonte, não uma viagem comprovadamente única.

## Execução

Executar Ruff e pytest unitários. Executar `python -m pytest tests/integration/test_gold_analytics.py -v` em processo separado. No Databricks, sincronizar o projeto, executar 13 com confirmação True e 14. Reexecutar 13 e 14 para validar idempotência lógica. Não executar pipelines concorrentes. O monitoramento Gold usa tabela separada com o mesmo schema e funções da Silver, sem migração destrutiva.

## Indicadores

As views filtram competência do embarque de janeiro a maio de 2023. A fato mantém também eventos fora do período. `total_amount` é valor registrado, não receita líquida. `avg_trip_amount` divide a soma elegível pelo número de viagens financeiramente elegíveis. A média dos totais mensais deve ser calculada somente após verificar cobertura dos cinco meses. `avg_passengers_per_trip` usa viagens elegíveis; `avg_daily_passengers` divide passageiros elegíveis pelos dias do calendário (31 em maio), incluindo dias sem registros. Ausência de viagens na faixa retorna zero passageiros; faixa com viagens mas sem valores elegíveis retorna NULL. Zero não prova cobertura da fonte. Valores negativos monetários e zero passageiros seguem a política Silver.

## Evidências

- Contagem e multiconjunto das colunas projetadas Silver = Gold, globalmente e por competência.
- Cinco tentativas Gold SUCCEEDED na primeira execução completa; nova execução gera cinco novas tentativas.
- Cinco linhas mensais e 120 linhas mês/hora, 24 em maio.
- Comparar métricas das views com agregações independentes da Silver; verificar cobertura de dias e elegibilidade antes de interpretar médias.
- Reexecutar e comparar indicadores; timestamps e IDs técnicos mudam.

## Limitações

Sem atomicidade entre competências, fato, views e auditoria. Em falha parcial, interromper consumo e reexecutar. Escritor único é requisito operacional, não lock implementado. A reconciliação com EXCEPT ALL preserva multiplicidade, mas pode ser custosa. A primeira versão reprocessa todas as competências selecionadas. Não há testes Delta executados no ambiente de geração. O teste de integração incluído verifica SQL, não persistência Delta. O contrato não é alterado.
