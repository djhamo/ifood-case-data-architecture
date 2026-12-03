# Aceite do Data Contract v1.1.0 — FIN-002

**Parecer técnico:** favorável ao aceite com ressalvas, para NYC TLC Yellow Taxi, janeiro a maio de 2023. **Decisão formal:** aprovado com ressalvas pelo responsável em 03/12/2026. Status YAML proposto neste pacote: `approved`.

## Evidências e verificações

- Relatório histórico `fab78f753cb642c08bd132b939b651ef`: EQUIVALENTE / REVISAR CONVERSÕES; 40/40 checks registrados, dez revisões sem ausências, inesperadas, colisões ou incompatibilidades; 126 ocorrências de conversão (63 por ambiente).
- Profiles `88b3effc8a1e4d7fbc636a206cad651d` (local) e `0322c988f4954dac84109a5f68779306` (Databricks), versões 1.0.0 compatíveis.
- Manifesto: cinco competências selecionadas, SUCCEEDED, contrato 1.1.0, IDs de validação e profiling correspondentes, contagem escrita igual à esperada.
- Silver: dez execuções SUCCEEDED; 33 regras por execução, 19 TYPE e 14 DQ. Todas as 190 métricas TYPE registram zero ocorrências. Denominadores e IDs reconciliados. Última execução por competência: 95 métricas TYPE, 16.186.386 registros avaliados, 795 rejeitados e 16.185.591 aceitos. Gold: cinco execuções SUCCEEDED com batch_id e volumes correspondentes.
- Código: conversões controladas de inteiros, decimais e doubles, alias Airport_fee, preservação dos valores Bronze em _raw_values e flags TYPE. Cinco campos obrigatórios previstos no contrato e na projeção Gold.

## Ressalvas

Zero ocorrências TYPE não prova ausência de nulos, anomalias ou perda anterior à Silver. O monitoramento agrega flags, não constitui comparação independente valor a valor com o Parquet. Não houve consulta direta às tabelas Delta nem reexecução dos testes. A equivalência estrutural aqui utiliza os checks registrados no relatório histórico. O aceite não altera os status históricos, nem aprova outros períodos ou versões.

## Registro de decisão

- Responsável: titular do projeto (aceite explícito nesta conversa).
- Data: 03/12/2026.
- Decisão: aprovado com ressalvas.
- Escopo: contrato 1.1.0, janeiro a maio de 2023.
- Ressalvas: conforme seção anterior.

Aceite formal concluído. O pacote altera exclusivamente o status YAML. Encerramento documental do FIN-002 aprovado; integração, testes pós-alteração e CI ainda precisam ser comprovados. Não reprocessar dados apenas pela mudança administrativa.

## Referências

- [Relatório histórico](evidence/contracts/contract-validation-v1.1.0.json)
- [Manifesto](evidence/ingestion/ingestion_manifest.csv)
- [Silver](evidence/silver/pipeline_runs.csv)
- [Gold](evidence/gold/gold_pipeline_runs.csv)
- [Qualidade](evidence/data-quality/data_quality_results.csv)
- [Reconciliação derivada](evidence/contracts/contract-acceptance-v1.1.0.csv)
- [Proveniência](evidence/contracts/contract-acceptance-sources.json)
