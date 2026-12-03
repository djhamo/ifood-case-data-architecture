# Histórico de incidentes

| ID | Ocorrência | Tratamento / situação |
|---|---|---|
| INC-001 | Hadoop_HOME | Configuração local; resolvido conforme documentação |
| INC-002 | Classes Delta ausentes | JARs Ivy; resolvido conforme documentação |
| INC-003 | NativeIO Windows | Binários compatíveis; resolvido conforme documentação |
| INC-004 | Python worker | Interpretador da venv; resolvido conforme documentação |
| INC-005 | errorifexists no Databricks | Tabela temporária única e overwrite; resolvido conforme documentação |
| INC-014 | Ruff | Correção relatada durante Silver |
| INC-015 | Spark worker | Correção relatada durante Silver |
| INC-016 | Sessão Spark compartilhada encerrada | Fixture compartilhada; correção relatada |
| INC-017 | Java no CI | Setup Java 17 no workflow; resolução relatada |
| INC-018 | Falha de limpeza de JAR no Windows | Provável handle aberto; não bloqueante para suíte registrada de 87 testes; eliminação do aviso não comprovada |

INC-006 a INC-013: registros completos não localizados na base auditada; recuperar histórico original antes de atribuir detalhes ou status. Não inventar incidentes.

Fontes versionadas: [ambiente local](../validation/local-environment.md), [Databricks](../validation/databricks-environment.md), [workflow](../../.github/workflows/ci.yml), [XML](../validation/evidence/ci/business-analytics-pytest.xml). INC-014 a INC-018 incluem relatos anteriores do desenvolvimento, não logs completos.
