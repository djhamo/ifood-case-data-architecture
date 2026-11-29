# Validação do ambiente local

## Ambiente

Windows 11; Python 3.11.9; Eclipse Temurin 17.0.21.1; Spark/PySpark 3.5.3; Delta Lake 3.2.1; Hadoop 3.3.4; Git 2.49.0; VS Code; ambiente virtual `.venv`.

## Resultados

O desenvolvedor relatou sucesso na validação básica: JVM, NativeIO, workers Python, criação de DataFrame, escrita e leitura Delta, integridade dos dados e histórico transacional. As evidências brutas ainda estão pendentes, assim como a confirmação da suíte automatizada completa.

## Registro de incidentes

| ID | Sintoma | Resolução | Status |
|---|---|---|---|
| INC-001 | HADOOP_HOME não configurado | Configurar o diretório Hadoop e os binários nativos | Resolvido (relatado) |
| INC-002 | Classes Delta não encontradas | Carregar explicitamente os JARs Delta do cache | Resolvido (relatado) |
| INC-003 | UnsatisfiedLinkError em NativeIO.Windows.access0 | Corrigir o caminho das bibliotecas nativas e substituir os binários | Resolvido (relatado) |
| INC-004 | Executável python3 indisponível para os workers | Configurar o interpretador do ambiente virtual ativo | Resolvido (relatado) |

Foram utilizados binários nativos de terceiros; sua procedência não foi verificada de forma independente.

## Evidências

- `evidence/local/environment-versions.txt`
- `evidence/local/spark-validation.txt`
- `evidence/local/unit-tests.txt`
- `evidence/local/integration-tests.txt`
