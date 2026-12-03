# Matriz de rastreabilidade

Base: enunciado Case iFood — Data Architecture, páginas 1–3, fornecido pelo responsável.

| ID | Requisito | Evidência | Situação |
|---|---|---|---|
| REQ-001 | Ingestão NYC TLC | [Bronze](../validation/bronze-ingestion.md) | Implementado |
| REQ-002 | Jan–Mai 2023 | [Contrato](../../config/contracts/yellow_taxi_v1.yaml) | Implementado |
| REQ-003 | Data Lake | [Arquitetura](../architecture/solution-architecture.md) | Implementado |
| REQ-004 | PySpark | [Pipelines](../../src/pipelines/) | Implementado |
| REQ-005 | Consumo SQL | [SQL](../../analysis/business/) | Implementado |
| REQ-006 | Modelagem e tabelas | [Modelo](../architecture/data-model.md) | Implementado |
| REQ-007 | Cinco colunas obrigatórias | [Contrato](../../config/contracts/yellow_taxi_v1.yaml) | Implementado |
| REQ-008 | Média financeira | [Relatório](../../analysis/business/business-report.md) | Respondido |
| REQ-009 | Passageiros por hora em maio | [CSV](../../analysis/results/business/may_hourly_passengers.csv) | Respondido |
| REQ-010 | src | [Código](../../src/) | Presente |
| REQ-011 | analysis | [Análises](../../analysis/) | Presente |
| REQ-012 | requirements.txt | [Dependências](../../requirements.txt) | Presente |
| REQ-013 | README com execução | [README](../../README.md) | Presente |
| REQ-014 | GitHub | Conferir acesso do avaliador | Pendente |
| REQ-015 | Envio do link | Confirmação de envio | Pendente |

Critérios qualitativos: código modular e testes; EDA documentada; justificativas nos ADRs; criatividade no manifesto e storage compartilhado; comunicação por relatórios e gráficos. Não constitui nota oficial.
