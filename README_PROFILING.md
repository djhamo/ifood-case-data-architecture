# Profiling estrutural da fonte

Copie os arquivos para os diretórios correspondentes do repositório, sem substituir outros módulos. O notebook usa a Factory e o contrato YAML existentes. Requer PyArrow no ambiente de execução.

## Preparação

Disponibilize os cinco arquivos originais em `data/landing/nyc_tlc/yellow_taxi/year=2023/month=MM/` localmente ou `/Volumes/ifood_case/landing/raw_files/nyc_tlc/yellow_taxi/year=2023/month=MM/` no Databricks. Subdiretórios por checksum são aceitos, desde que exista exatamente uma versão por mês. O download e a publicação imutável serão implementados na Landing Zone; nesta etapa a aquisição é manual.

Execute `python -m pytest tests/unit/test_source_profiler.py -v` e depois o notebook `04_source_schema_profiling.ipynb`. Localmente o JSON é salvo em docs/validation/evidence/contracts; no Databricks copie a saída JSON para esse diretório, com nome distinto por execução.

## Interpretação

Diferenças de tipo entre a origem e o destino Silver não implicam incompatibilidade automática. Revise capitalização, nulabilidade, tipos, precisão e semântica temporal antes de homologar o contrato. O checksum identifica conteúdo, mas não comprova autenticidade sem uma referência confiável. Contagem de linhas é declarada no footer, não uma leitura integral. O profiling não valida valores nem corrupção em todas as páginas Parquet.

## Evidências

Cinco testes unitários independentes do Spark aprovados no ambiente de preparação. Notebook validado estruturalmente e células compiladas. PyArrow e PySpark não estão instalados nesse ambiente; a inspeção real e a execução híbrida permanecem pendentes.
