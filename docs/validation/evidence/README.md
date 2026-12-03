# Evidências históricas

Use `python -m scripts.export_evidence data/audit-r2` na raiz com credenciais locais. Revise os JSONs e copie somente evidências pertinentes e sem secrets para este diretório. No Databricks, importe `export_databricks` de `scripts.export_evidence` a partir da raiz do repositório e informe um diretório novo e autorizado. Exporte em janela sem reprocessamento. Os CSVs não são snapshot transacional.

O relatório `contracts/source-profile-14ccf56c91394ed48c08484b6e725283.json` é histórico e incompleto. O contrato v1.1.0 registra equivalência estrutural e revisão de conversões. Evidências EDA permanecem em `analysis/results/eda` e `analysis/figures/eda`.

[Procedimento detalhado de recuperação](../operational-evidence.md). [XML local de 87 testes](ci/business-analytics-pytest.xml). Não confundir XML local com CI remoto.
