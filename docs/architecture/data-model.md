# Modelo de dados

| Camada | Objeto | Grão |
|---|---|---|
| Landing | Parquet R2 | Arquivo por competência e checksum |
| Monitoring | ingestion_manifest | Versão de arquivo por competência |
| Bronze | yellow_taxi_trips | Registro original normalizado estruturalmente |
| Silver | yellow_taxi_trips | Registro aceito, tipado e classificado |
| Silver | quarantined_trips | Registro rejeitado com motivos |
| Gold | fact_yellow_taxi_trips | Registro aceito de viagem |
| Gold | vw_monthly_revenue | Mês do evento |
| Gold | vw_hourly_passengers | Mês do evento e hora de embarque |

Modelo analítico desnormalizado; não é esquema estrela completo. VendorID e demais atributos permanecem na fato. Não há identificador único de viagem fornecido; `_record_hash` não é chave única. `_source_month` identifica competência de origem; `reference_month` identifica mês do evento. Valores monetários Decimal(18,2), horários de evento TIMESTAMP_NTZ (contexto Nova York), metadados técnicos separados.

Colunas obrigatórias: VendorID, passenger_count, total_amount, tpep_pickup_datetime, tpep_dropoff_datetime. A elegibilidade financeira e de passageiros é independente da classificação WARNING. Rejeições críticas seguem para quarentena. Zero passageiros e valores monetários negativos elegíveis são preservados.

[Contrato](../../config/contracts/yellow_taxi_v1.yaml) · [Gold](../validation/gold-transformation.md)
