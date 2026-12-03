# Arquitetura Lakehouse

Objetivo: ingestão de cinco competências NYC TLC Yellow Taxi e consumo confiável por SQL/PySpark. R2 privado guarda Parquet original versionado por SHA-256; Databricks gerencia tabelas Delta no Unity Catalog. O ambiente local valida infraestrutura e profiling; não replica integralmente as tabelas gerenciadas.

```mermaid
flowchart TD
 A[NYC TLC] --> B[R2 Landing]
 B --> C[Profiling e contrato]
 C --> D[Manifesto]
 D --> E[Bronze Delta]
 E --> F[Silver: conversão e qualidade]
 F --> Q[Quarentena]
 F --> G[Gold: fato e views]
 G --> H[EDA]
 G --> I[Business Analytics e SQL]
 H --> J[Evidências agregadas]
 I --> J
 D -.-> M[Monitoramento]
 F -.-> M
 G -.-> M
```

A Storage Factory usa API compatível com S3; staging em disco local ou Volume permite leitura Spark. Não é acesso distribuído direto ao R2. Bootstrap centraliza configurações e secrets; Spark Session Factory reutiliza sessão gerenciada. CI e testes verificam componentes, não substituem monitoramento de produção.

Segurança: credenciais externas, bucket privado, permissões no catálogo e exportação de agregados. Não há comprovação de auditoria completa de segurança, IAM granular ou SLA.
