
# Homologação do Ambiente Databricks

## 1. Objetivo

Validar o ambiente de execução gerenciado do Databricks,
garantindo sua compatibilidade com a arquitetura Data
Lakehouse proposta para o desafio iFood.

A homologação contempla a Spark Session Factory,
Unity Catalog, operações Delta Lake, integridade dos
dados e gerenciamento dos recursos temporários.

## 2. Ambiente

| Componente | Configuração |
|---|---|
| Plataforma | Databricks Free Edition |
| Python | 3.12.3 |
| Apache Spark | 4.2.0 |
| Identificação do runtime reportada | client.6.6 |
| Processamento | Spark gerenciado |
| Governança de metadados | Unity Catalog |
| Formato de armazenamento | Delta Lake |
| Catálogo | ifood_case |
| Schema de validação | monitoring |
| Notebook | 02_databricks_validation |

## 3. Estratégia de homologação

A homologação utiliza dados sintéticos representativos
das viagens de táxi da NYC TLC, contemplando os cinco
campos obrigatórios definidos no desafio técnico.

Cada execução possui um identificador exclusivo,
permitindo a rastreabilidade dos resultados e dos
recursos temporários utilizados.

As validações são executadas de forma automatizada,
com registro de status, mensagens, horários e duração.

## 4. Identificação da execução

| Atributo | Resultado |
|---|---|
| Identificador da execução | bfa6248002dd4a6e823457916afc38b0 |
| Data da execução | 29/11/2026 |
| Início (UTC) | 21:11:37.466931 |
| Término (UTC) | 21:18:12.695974 |
| Duração total | 395,229 segundos |
| Tempo acumulado das validações | 14,401 segundos |
| Validações previstas | 8 |
| Validações aprovadas | 8 |
| Validações reprovadas | 0 |
| Validações pendentes | 0 |
| Taxa de aprovação | 100% |
| Resultado geral | APROVADO |

## 5. Resultados das validações

| ID | Validação | Duração (s) | Status |
|---|---|---:|---|
| DBX-001 | Disponibilidade do ambiente de execução | 0,825 | APROVADO |
| DBX-002 | Reutilização da sessão Spark gerenciada | 0,304 | APROVADO |
| DBX-003 | Estrutura do Unity Catalog | 1,447 | APROVADO |
| DBX-004 | Escrita da tabela Delta | 3,519 | APROVADO |
| DBX-005 | Leitura da tabela Delta | 1,433 | APROVADO |
| DBX-006 | Integridade dos dados persistidos | 2,910 | APROVADO |
| DBX-007 | Histórico transacional do Delta Lake | 3,237 | APROVADO |
| DBX-008 | Remoção dos recursos temporários | 0,726 | APROVADO |

## 6. Integridade dos dados

A validação DBX-006 foi aprovada, confirmando o
atendimento aos critérios de integridade definidos
no notebook de homologação.

| Indicador | Valor esperado pelo teste | Status |
|---|---:|---|
| Quantidade de viagens | 5 | APROVADO |
| Quantidade de passageiros | 9 | APROVADO |
| Valor total das viagens | US$ 131,00 | APROVADO |
| Correspondência entre registros de origem e destino | Integral | APROVADO |

A validação contempla a comparação dos registros
originais com os registros persistidos, considerando
também eventuais duplicidades.

Os valores apresentados são os critérios definidos
no notebook. O relatório JSON comprova a aprovação
da validação, mas não armazena os indicadores
individualmente.

## 7. Validação da Spark Session Factory

A Spark Session Factory reutilizou com sucesso
a sessão Spark gerenciada pelo Databricks.

A sessão retornada foi submetida a uma operação
de processamento, confirmando sua disponibilidade
e funcionamento.

### 7.1. Compatibilidade entre ambientes

| Componente | Local | Databricks |
|---|---|---|
| Python | 3.11.9 | 3.12.3 |
| Spark | 3.5.3 | 4.2.0 |
| Delta Lake | 3.2.1 | Gerenciado pela plataforma |
| Inicialização | Spark Session Factory | Reutilização da sessão gerenciada |

A validação demonstra a capacidade da Factory de
abstrair as configurações específicas de cada
ambiente para as operações homologadas.

A compatibilidade das futuras pipelines deverá
ser validada por meio de testes específicos.

## 8. Incidentes técnicos

### INC-005 — Modo de escrita Delta não suportado

**Sintoma:**

`[UNSUPPORTED_OPERATION] errorifexists is not supported.`

**Contexto:**

Falha durante a criação de uma tabela Delta utilizando
DataFrameWriter.saveAsTable com o modo errorifexists.

**Causa identificada:**

O modo de escrita solicitado não era suportado pelo
ambiente de execução utilizado durante a validação.

**Resolução aplicada:**

- Geração de um identificador exclusivo utilizando UUID.
- Criação de um nome exclusivo para a tabela temporária.
- Verificação prévia da existência da tabela.
- Utilização do modo de escrita overwrite.
- Validação da leitura e da integridade dos registros.
- Consulta ao histórico transacional.
- Remoção da tabela após a homologação.

**Evidência da resolução:**

A validação DBX-004 foi aprovada em 29/11/2026,
com duração de 3,519 segundos.

As validações subsequentes de leitura, integridade,
histórico transacional e limpeza também foram aprovadas.

**Status:** Resolvido.

**Limitação conhecida:**

A verificação de existência e a escrita não constituem
uma operação atômica. Essa estratégia está restrita
aos recursos isolados de homologação e não representa
um mecanismo de controle de concorrência em produção.

## 9. Gestão dos recursos temporários

A tabela utilizada durante a homologação foi:

`ifood_case.monitoring.environment_test_bfa6248002dd4a6e823457916afc38b0`

A remoção da tabela foi realizada em um bloco finally,
com verificação posterior de sua inexistência.

| Critério | Resultado |
|---|---|
| Criação de tabela exclusiva | APROVADO |
| Remoção da tabela temporária | APROVADO |
| Verificação de inexistência da tabela | APROVADO |
| Duração da limpeza | 0,726 segundos |

A validação DBX-008 confirma que a tabela utilizada
durante a execução não permaneceu registrada no catálogo.

A remoção lógica da tabela não implica necessariamente
a eliminação física imediata dos arquivos subjacentes,
pois essa operação depende das políticas de retenção
e gerenciamento da plataforma.

## 10. Evidências de execução

### 10.1. Evidência estruturada

- [Relatório de homologação](evidence/databricks/validation-report.json)

O relatório JSON contém os resultados individuais,
identificadores, horários, duração e status das
validações realizadas.

### 10.2. Evidências visuais previstas

- runtime.png
- spark-session-factory.png
- unity-catalog.png
- delta-read.png
- data-integrity.png
- delta-history.png
- cleanup.png
- validation-summary.png

As evidências visuais deverão ser armazenadas no
diretório evidence/databricks/ após sua coleta.

### 10.3. Rastreabilidade

| Atributo | Referência |
|---|---|
| Identificador da execução | bfa6248002dd4a6e823457916afc38b0 |
| Notebook | 02_databricks_validation |
| Relatório | validation-report.json |
| Commit associado | Pendente de versionamento |

## 11. Considerações arquiteturais

A homologação demonstrou a viabilidade técnica da
utilização do Databricks como ambiente de execução
da arquitetura Data Lakehouse.

Os resultados sustentam as seguintes decisões:

- Utilização do Spark como mecanismo de processamento.
- Utilização do Delta Lake como formato de armazenamento.
- Utilização do Unity Catalog para organização e
  governança dos recursos.
- Centralização da inicialização das sessões Spark.
- Separação das configurações específicas de plataforma
  da lógica de negócio.
- Registro estruturado das evidências de validação.
- Gerenciamento dos recursos temporários.

Os tempos registrados representam uma validação
funcional com dados sintéticos e não constituem
um benchmark de desempenho ou escalabilidade.

## 12. Decisões arquiteturais relacionadas

- ADR-011 — Spark Session Factory centralizada.
- ADR-012 — Integração contínua.

## 13. Conclusão

A homologação técnica do ambiente Databricks foi
concluída com sucesso em 29/11/2026.

Todos os oito critérios técnicos de aceitação foram
aprovados, sem falhas ou validações pendentes.

A Spark Session Factory, o Unity Catalog e as operações
de escrita, leitura, integridade e histórico do Delta
Lake foram validados conforme o escopo definido.

A remoção da tabela temporária também foi confirmada.

**Resultado da homologação técnica: APROVADO.**

O encerramento documental permanece condicionado ao
armazenamento e versionamento das evidências.
