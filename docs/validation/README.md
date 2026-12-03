# Índice de validações

- [Consolidação do projeto](project-consolidation.md)
- [Evidências históricas](evidence/README.md)

- [bronze-ingestion](bronze-ingestion.md)
- [databricks-environment](databricks-environment.md)
- [eda-results-validation](eda-results-validation.md)
- [exploratory-data-analysis](exploratory-data-analysis.md)
- [github-actions](github-actions.md)
- [gold-transformation](gold-transformation.md)
- [ingestion-manifest](ingestion-manifest.md)
- [local-environment](local-environment.md)
- [silver-transformation](silver-transformation.md)
- [source-profiling](source-profiling.md)
- [spark-session-factory](spark-session-factory.md)


## Validação do ambiente Databricks

| ID | Critério de aceitação | Status |
|---|---|---|
| DBX-001 | Disponibilidade do ambiente de execução | APROVADO |
| DBX-002 | Reutilização da SparkSession gerenciada | APROVADO |
| DBX-003 | Estrutura do Unity Catalog | APROVADO |
| DBX-004 | Escrita da tabela Delta | APROVADO |
| DBX-005 | Leitura da tabela Delta | APROVADO |
| DBX-006 | Integridade dos dados persistidos | APROVADO |
| DBX-007 | Histórico transacional | APROVADO |
| DBX-008 | Remoção dos recursos temporários | APROVADO |
| DBX-009 | Consolidação das evidências em JSON | APROVADO |
| DBX-010 | Documentação e versionamento | PENDENTE |

### Resultado consolidado

- Data da homologação: 29/11/2026.
- Validações técnicas executadas: 8.
- Validações técnicas aprovadas: 8.
- Validações técnicas reprovadas: 0.
- Taxa de aprovação: 100%.
- Duração total: 395,229 segundos.
- Resultado técnico: APROVADO.

### Evidências

- [Documentação da homologação](databricks-environment.md)
- [Relatório de execução](evidence/databricks/validation-report.json)

## Business Analytics

- [Procedimento](business-analytics.md)
- [Validação dos resultados](business-results-validation.md)

## Release

Homologação técnica local confirmada pelo responsável; XML registra 87 testes aprovados, sem falhas, erros ou ignorados (03/12/2026, 60,678 s). CI remoto e associação ao commit final ainda a confirmar.

- [Validação final](final-release-validation.md)
- [Aceite do contrato](contract-acceptance.md)
- [Recuperação de evidências](operational-evidence.md)
- [Dependências](dependency-reproducibility.md)

## Atualização FIN-002 e FIN-003 — 03/12/2026

Contrato v1.1.0 aprovado com ressalvas pelo responsável. [Aceite](contract-acceptance.md) e [validação R2](r2-evidence-validation.md). Integração e testes pós-aceite pendentes.

## Consolidação RC2

[Aceite dos ADRs](adr-acceptance.md), [auditoria atual](../delivery/final-audit.md) e [reprodutibilidade](dependency-reproducibility.md). Contrato aprovado presente no snapshot; CI final pendente.
