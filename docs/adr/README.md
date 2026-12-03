# Registros de decisões arquiteturais — Desafio iFood

Aceite formal em 03/12/2026 pelo responsável do projeto. ADRs 001–020 reconstruídos historicamente; preservar contexto original.

| ADR | Decisão | Status | Parecer |
|---|---|---|---|
| 001 | [Arquitetura Lakehouse](ADR-001-lakehouse.md) | Accepted | Limitações registradas |
| 002 | [Databricks como plataforma de processamento](ADR-002-databricks.md) | Accepted | Limitações registradas |
| 003 | [Delta Lake como formato transacional](ADR-003-delta-lake.md) | Accepted | Limitações registradas |
| 004 | [Processamento batch mensal](ADR-004-batch-processing.md) | Accepted | Limitações registradas |
| 005 | [Arquitetura Medallion](ADR-005-medallion.md) | Accepted | Limitações registradas |
| 006 | [Governança com Unity Catalog](ADR-006-unity-catalog.md) | Accepted | Ressalva destacada |
| 007 | [Reprocessamento incremental por competência](ADR-007-incremental-reprocessing.md) | Accepted | Ressalva destacada |
| 008 | [Modelo analítico com fato e views](ADR-008-analytical-model.md) | Accepted | Limitações registradas |
| 009 | [Qualidade de dados com PySpark](ADR-009-data-quality.md) | Accepted | Limitações registradas |
| 010 | [Otimização física orientada por evidências](ADR-010-physical-optimization.md) | Accepted | Ressalva destacada |
| 011 | [Spark Session Factory](ADR-011-spark-session-factory.md) | Accepted | Limitações registradas |
| 012 | [Testes automatizados e integração contínua](ADR-012-continuous-integration.md) | Accepted | Ressalva destacada |
| 013 | [Contrato de dados declarativo em YAML](ADR-013-declarative-contract.md) | Accepted | Limitações registradas |
| 014 | [Hash de conteúdo para rastreabilidade](ADR-014-record-hash.md) | Accepted | Limitações registradas |
| 015 | [Separação entre competência de origem e evento](ADR-015-source-event-month.md) | Accepted | Limitações registradas |
| 016 | [Precisão monetária com Decimal](ADR-016-monetary-precision.md) | Accepted | Limitações registradas |
| 017 | [Semântica temporal com TimestampNTZ](ADR-017-timestamp-ntz.md) | Accepted | Limitações registradas |
| 018 | [Quarentena e elegibilidade analítica](ADR-018-quarantine.md) | Accepted | Limitações registradas |
| 019 | [Evolução controlada de schema](ADR-019-schema-evolution.md) | Accepted | Limitações registradas |
| 020 | [Modelo desnormalizado para consumo](ADR-020-denormalized-model.md) | Accepted | Limitações registradas |
| 021 | [Profiling estrutural da fonte](ADR-021-source-schema-profiling.md) | Accepted | Limitações registradas |
| 022 | [Object Storage compartilhado compatível com S3](ADR-022-shared-object-storage.md) | Accepted | Limitações registradas |
| 023 | [Storage Factory e abstração de armazenamento](ADR-023-storage-factory.md) | Accepted | Ressalva destacada |
| 024 | [Padronização de chaves de objetos](ADR-024-object-keys.md) | Accepted | Limitações registradas |
| 025 | [Gerenciamento externo de credenciais](ADR-025-external-credentials.md) | Accepted | Ressalva destacada |
| 026 | [Inicialização centralizada e empacotamento do projeto](ADR-026-project-bootstrap.md) | Accepted | Limitações registradas |
| 028 | [Normalização controlada do schema](ADR-028-schema-normalization.md) | Accepted | Limitações registradas |
| 029 | [Análise exploratória integrada](ADR-029-exploratory-data-analysis.md) | Accepted | Limitações registradas |
| 030 | [Business Analytics integrada à Gold](ADR-030-business-analytics.md) | Accepted | Limitações registradas |

ADR-027 ausente; nenhuma decisão retroativa. ADR-022 altera a localização lógica da Landing; ADR-026 complementa factories; ADR-028 evolui o contrato após profiling. Ver [parecer](../validation/adr-acceptance.md).
