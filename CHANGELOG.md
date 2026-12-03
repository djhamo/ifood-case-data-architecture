# Histórico de mudanças

## 1.0.0 — candidato à release (não publicado)
- Consolidação de arquitetura, modelo, fluxo, decisões e evolução para produção.
- Matriz de requisitos, resumo executivo, auditoria e procedimentos de entrega.
- Versão do pacote alinhada à release; CI inclui scripts no Ruff.
- Preservação dos resultados e pipelines existentes.
- Aceite formal do contrato v1.1.0 em 03/12/2026, sem mudança de schema; evidências R2 e Databricks recuperadas.

## Marcos anteriores (nomes de tags a conferir no Git)
- Fundação: Spark Session Factory, bootstrap, storage compartilhado e validações local/Databricks.
- Ingestão: Landing versionada, profiling, contrato 1.1.0 e manifesto.
- Medallion: Bronze incremental, Silver com quarentena e Gold com fato e views.
- EDA: cobertura, qualidade, estatísticas, correlações e anomalias.
- Business Analytics: respostas financeiras e de passageiros; notebook 16 e evidências; 87 testes locais registrados.

O histórico acima descreve entregas, não comprova a publicação de tags anteriores.

## Consolidação RC2 (não publicada)

- Integração documental dos 29 ADRs aceitos; preservação da lacuna ADR-027.
- Restauração byte a byte do relatório R2 divergente; manifesto original preservado.
- Fixação das duas dependências diretas e gatilho CI para release/**.
- FIN-010 registrado; validação final e publicação pendentes.
