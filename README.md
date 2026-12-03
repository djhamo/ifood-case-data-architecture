# Desafio iFood — Data Architecture

Lakehouse de viagens NYC TLC Yellow Taxi, janeiro a maio de 2023. Objetivo: disponibilizar dados confiáveis para consumo SQL e PySpark e responder às perguntas financeiras e de passageiros do desafio. EDA e Business Analytics executadas e documentadas. Release 1.0.0 em preparação.

## Arquitetura

```mermaid
flowchart LR
 A[NYC TLC Parquet] --> B[R2 Landing SHA-256]
 B --> C[Profiling e contrato]
 C --> D[Manifesto]
 D --> E[Bronze Delta]
 E --> F[Silver Delta]
 F --> Q[Quarantine]
 F --> G[Gold fato e views]
 G --> H[EDA e SQL]
```

Python, PySpark, Delta Lake, Databricks, Unity Catalog, Cloudflare R2, Pandas e Matplotlib. Ingestão batch por competência de origem, seleção explícita de versão e reprocessamento por `replaceWhere`. A Gold usa mês do evento para consumo. Valores monetários em Decimal; timestamps de evento sem conversão de fuso. Hash de conteúdo não é identificador único. Alertas não implicam descarte.

## Estrutura

- `src/`: bootstrap, storage, ingestion, monitoring, pipelines, quality, analytics e utils.
- `config/`: contrato YAML, Spark e storage.
- `notebooks/`: orquestração e homologação.
- `tests/`: testes unitários e integração; `.github/workflows/ci.yml`: CI.
- [Análises](analysis/README.md), [ADRs](docs/adr/README.md), [Validações](docs/validation/README.md).

## Ambiente local (PowerShell)

Requer Python 3.11, Java 17 e Git. No Windows, configure JAVA_HOME e os binários Hadoop compatíveis conforme [validação local](docs/validation/local-environment.md).

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m pip install -e .
Copy-Item .env.example .env
```

Preencha `.env` com endpoint R2 HTTPS, bucket e credenciais autorizadas. Nunca versione secrets. Consulte `config/spark.yaml` e `.env.spark.example` para ajustes locais. O ambiente local valida infraestrutura e profiling; as transformações gerenciadas são executadas no Databricks.

## Databricks

Importe o repositório, execute `00_project_setup` na pasta notebooks, configure o Secret Scope `ifood-case` (chaves `storage-bucket`, `storage-endpoint-url`, `aws-access-key-id`, `aws-secret-access-key`) por interface ou CLI autorizada. Execute `00_setup_environment` como SQL com permissão para catálogo, schemas e volumes. Não instale PySpark/Delta local sobre o runtime gerenciado. Garanta disponibilidade de boto3, PyYAML, python-dotenv, requests, databricks-sdk, pandas, pyarrow e matplotlib.

## Ordem de execução

| Notebooks | Finalidade |
|---|---|
| 00–04 | Setup e validação dos ambientes, bootstrap e storage |
| 05–06 | Landing e profiling nos ambientes autorizados |
| 07–08 | Comparação e revisão do contrato |
| 09 | Registro e seleção explícita das versões |
| 10–12 | Bronze, Silver e qualidade |
| 13–14 | Gold e validação |
| 15 | EDA e exportação de evidências |
| 16 | Business Analytics e exportação de resultados |

Informe as chaves reais de relatórios nos notebooks 07–09. Revise as flags de confirmação antes de escrever tabelas. Não execute ingestões concorrentes. Em ambiente novo, gere novas evidências; IDs históricos não são universais.

## Testes

```powershell
python -m ruff check src tests scripts
python -m ruff format --check src tests scripts
python -m pytest tests/unit
python -m pytest tests/integration
```

## Resultados

[Relatório EDA](analysis/exploratory/eda-report.md): 16.186.386 registros Bronze, 795 rejeitados, 16.185.591 Gold e 16.185.487 no período analítico. Evidências agregadas e checksums estão versionados. [Business Analytics](analysis/business/business-report.md): média mensal da frota US$ 90.114.287,78; média ponderada por viagem US$ 27,84. Maio: 4.636.014 passageiros contabilizados; 24 médias horárias no relatório. Resultados exportados validados. Homologação técnica local confirmada pelo responsável; XML registra 87 testes aprovados, sem falhas, erros ou ignorados (03/12/2026, 60,678 s). CI remoto e associação ao commit final ainda a confirmar.

## Limitações e versionamento

Sem transação entre tabelas ou snapshot fixado da EDA; quantis aproximados; dados de origem sujeitos a inconsistências. Dependências parcialmente fixadas. Tags Git representam marcos do projeto, independentes da versão do pacote Python. Não mover tags existentes. Dados brutos e tabelas Delta não integram o Git.

## Entrega e arquitetura

- [Arquitetura definitiva](docs/architecture/README.md)
- [Resumo executivo](docs/delivery/executive-summary.md)
- [Rastreabilidade](docs/delivery/requirements-traceability.md)
- [Auditoria final](docs/delivery/final-audit.md)
- [Checklist de release](docs/delivery/release-checklist.md)
- [Histórico de mudanças](CHANGELOG.md)
- [Incidentes](docs/incidents/README.md)

## Referências

- [NYC TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)
- [Dicionário Yellow Taxi](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf)

## Homologação contratual

Data Contract v1.1.0 aprovado com ressalvas em 03/12/2026 para janeiro a maio de 2023. Consulte o [parecer e aceite](docs/validation/contract-acceptance.md). A validação pós-alteração e o CI final permanecem pendentes.

## Estado da release

Candidato v1.0.0, não publicado. Consulte a [auditoria consolidada](docs/delivery/final-audit.md), [checklist](docs/delivery/release-checklist.md) e [aceite arquitetural](docs/validation/adr-acceptance.md). A aprovação dos ADRs e do contrato não substitui o CI final.
