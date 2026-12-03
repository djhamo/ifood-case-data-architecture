# Registros de decisões arquiteturais — Desafio iFood

Consolidação das decisões discutidas no projeto. Status arquitetural não equivale à homologação da implementação. Os ADRs 001–020 foram reconstruídos a partir das decisões anteriores; os demais consolidam as propostas recentes. Não representa inspeção do repositório atual.

| ADR | Decisão | Status |
|---|---|---|
| 001 | [Arquitetura Lakehouse](ADR-001-lakehouse.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 002 | [Databricks como plataforma de processamento](ADR-002-databricks.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 003 | [Delta Lake como formato transacional](ADR-003-delta-lake.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 004 | [Processamento batch mensal](ADR-004-batch-processing.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 005 | [Arquitetura Medallion](ADR-005-medallion.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 006 | [Governança com Unity Catalog](ADR-006-unity-catalog.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 007 | [Reprocessamento incremental por competência](ADR-007-incremental-reprocessing.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 008 | [Modelo analítico com fato e views](ADR-008-analytical-model.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 009 | [Qualidade de dados com PySpark](ADR-009-data-quality.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 010 | [Otimização física orientada por evidências](ADR-010-physical-optimization.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 011 | [Spark Session Factory](ADR-011-spark-session-factory.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 012 | [Testes automatizados e integração contínua](ADR-012-continuous-integration.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 013 | [Contrato de dados declarativo em YAML](ADR-013-declarative-contract.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 014 | [Hash de conteúdo para rastreabilidade](ADR-014-record-hash.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 015 | [Separação entre competência de origem e evento](ADR-015-source-event-month.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 016 | [Precisão monetária com Decimal](ADR-016-monetary-precision.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 017 | [Semântica temporal com TimestampNTZ](ADR-017-timestamp-ntz.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 018 | [Quarentena e elegibilidade analítica](ADR-018-quarantine.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 019 | [Evolução controlada de schema](ADR-019-schema-evolution.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 020 | [Modelo desnormalizado para consumo](ADR-020-denormalized-model.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 021 | [Profiling estrutural da fonte](ADR-021-source-schema-profiling.md) | Aceito como estratégia — implementação/homologação conforme evidências |
| 022 | [Object Storage compartilhado compatível com S3](ADR-022-shared-object-storage.md) | Implementado; aceite formal a confirmar |
| 023 | [Storage Factory e abstração de armazenamento](ADR-023-storage-factory.md) | Implementado; aceite formal a confirmar |
| 024 | [Padronização de chaves de objetos](ADR-024-object-keys.md) | Implementado; aceite formal a confirmar |
| 025 | [Gerenciamento externo de credenciais](ADR-025-external-credentials.md) | Implementado; aceite formal a confirmar |
| 026 | [Project Bootstrap e empacotamento](ADR-026-project-bootstrap.md) | Implementado; aceite formal a confirmar |

| 028 | [Normalização de schema](ADR-028-schema-normalization.md) | Implementado; aceite formal a confirmar |
| 029 | [EDA integrada](ADR-029-exploratory-data-analysis.md) | Executado; aceite formal a confirmar |
| 030 | [Business Analytics integrada](ADR-030-business-analytics.md) | Executado; aceite formal a confirmar |

ADR-027 reservado, sem decisão registrada.

## Evolução

ADR-022 altera a localização lógica da Landing prevista nos ADRs 005 e 006, sem migrar automaticamente as tabelas Delta. ADR-026 complementa as factories existentes. ADR-013 permanece sujeito à revisão após ADR-021. Novas decisões devem preservar o histórico e indicar substituições explicitamente.

## Revisão para release

A implementação e as evidências não substituem o aceite formal. Registrar responsável, data e ressalvas no checklist da release. ADR-027 permanece sem decisão registrada.
