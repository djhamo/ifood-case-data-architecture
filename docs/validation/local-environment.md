# Validação do Ambiente Local

## 1. Objetivo

Validar o ambiente de desenvolvimento local necessário para implementar e executar a solução Data Lakehouse do iFood utilizando PySpark e Delta Lake.

## 2. Ambiente

| Componente | Versão |
|---|---|
| Sistema Operacional | Windows 11 |
| Python | 3.11.9 |
| Java | Eclipse Temurin 17.0.21.1 |
| Apache Spark | 3.5.3 |
| PySpark | 3.5.3 |
| Delta Lake | 3.2.1 |
| Hadoop | 3.3.4 |
| Git | 2.49.0 |
| IDE | Visual Studio Code |
| Ambiente Python | Ambiente Virtual (.venv) |

## 3. Resultados da Validação

| Validação | Status |
|---|---|
| Ambiente Python | APROVADO |
| Ambiente Java | APROVADO |
| Inicialização do Spark | APROVADO |
| Execução da JVM | APROVADO |
| Hadoop NativeIO | APROVADO |
| Execução dos Python Workers | APROVADO |
| Criação de DataFrame | APROVADO |
| Escrita no Delta Lake | APROVADO |
| Leitura no Delta Lake | APROVADO |
| Integridade dos dados no Delta Lake | APROVADO |
| Histórico transacional do Delta Lake | APROVADO |

Os resultados apresentados acima são baseados na validação bem-sucedida do ambiente, conforme relatado pelo desenvolvedor. As evidências originais de execução devem ser anexadas separadamente.

## 4. Problemas Identificados e Resolvidos

### INC-001 — Configuração do Ambiente Hadoop

**Sintoma:** A inicialização do Spark falhou devido à ausência de configuração das propriedades `HADOOP_HOME` e `hadoop.home.dir`.

**Resolução:** Configurar o diretório de instalação do Hadoop e disponibilizar os binários nativos do Windows para o ambiente de execução do Spark.

**Status:** Resolvido.

### INC-002 — Dependências Java do Delta Lake

**Sintoma:** Ocorrência da exceção `ClassNotFoundException` envolvendo as classes `DeltaSparkSessionExtension` e `DeltaCatalog`.

**Resolução:** Carregar explicitamente os arquivos JAR necessários do Delta Lake a partir do cache local de dependências do Ivy.

**Status:** Resolvido.

### INC-003 — Hadoop NativeIO

**Sintoma:** Ocorrência da exceção `UnsatisfiedLinkError` envolvendo o método `NativeIO.Windows.access0` durante operações de leitura de arquivos Parquet e tabelas Delta Lake.

**Resolução:** Corrigir a configuração das bibliotecas nativas, atualizar os binários do Hadoop e garantir que o diretório `bin` do Hadoop esteja disponível para o ambiente de execução Java.

**Status:** Resolvido.

### INC-004 — Inicialização dos Python Workers

**Sintoma:** O Spark tentou inicializar os Python Workers utilizando o executável `python3`, que não estava disponível no ambiente Windows.

**Resolução:** Configurar a variável de ambiente `PYSPARK_PYTHON` e a propriedade `spark.pyspark.python` utilizando o interpretador Python do ambiente virtual ativo.

**Status:** Resolvido.

## 5. Resultados Arquiteturais

Os problemas identificados durante a validação do ambiente motivaram a implementação de uma Spark Session Factory centralizada.

As configurações específicas de cada plataforma são isoladas da lógica de negócio, proporcionando maior facilidade de manutenção e reprodutibilidade da solução.

## 6. Evidências

- evidence/local/environment-versions.txt
- evidence/local/spark-validation.txt
- evidence/local/unit-tests.txt
- evidence/local/integration-tests.txt

Os arquivos de evidências devem ser gerados a partir de execuções reais.

## 7. Conclusão

O ambiente local básico de Spark e Delta Lake foi validado com sucesso, conforme os resultados relatados pelo desenvolvedor.

A validação completa da suíte de testes automatizados permanece condicionada à sua execução e à coleta das respectivas evidências.

