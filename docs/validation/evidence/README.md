# Evidências históricas

Use `python -m scripts.export_evidence data/audit-r2` na raiz com credenciais locais. Revise os JSONs e copie somente evidências pertinentes e sem secrets para este diretório. No Databricks, importe `export_databricks` de `scripts.export_evidence` a partir da raiz do repositório e informe um diretório novo e autorizado. Exporte em janela sem reprocessamento. Os CSVs não são snapshot transacional.

O relatório `contracts/source-profile-14ccf56c91394ed48c08484b6e725283.json` é histórico e incompleto. O contrato v1.1.0 registra equivalência estrutural e revisão de conversões. Evidências EDA permanecem em `analysis/results/eda` e `analysis/figures/eda`.

[Procedimento detalhado de recuperação](../operational-evidence.md). [XML local de 87 testes](ci/business-analytics-pytest.xml). Não confundir XML local com CI remoto.

## Evidências recuperadas

- [R2](../r2-evidence-validation.md) e [manifesto SHA-256](SHA256SUMS-R2.txt).
- [Manifesto](ingestion/ingestion_manifest.csv), [Silver](silver/pipeline_runs.csv), [Gold](gold/gold_pipeline_runs.csv), [qualidade](data-quality/data_quality_results.csv).
- [Aceite formal](../contract-acceptance.md), [reconciliação](contracts/contract-acceptance-v1.1.0.csv) e [proveniência](contracts/contract-acceptance-sources.json).

Relatórios históricos mantêm seus status originais. Confirmar integração e revisão de informações sensíveis.
