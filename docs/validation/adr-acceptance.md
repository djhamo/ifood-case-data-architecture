# Aceite formal dos ADRs — v1.0.0

Data: 03/12/2026. Responsável: responsável do projeto, por aceite explícito nesta conversa. Escopo: desafio NYC TLC Yellow Taxi, janeiro a maio de 2023. 29 decisões Accepted; 23 favoráveis e 6 com ressalvas destacadas.

Base: snapshot main (2), sobreposto pelos pacotes release, R2 e FIN-002; CSVs operacionais lidos do ZIP exportado. Não representa branch remota atual. Checksums R2, EDA e Business conferidos; reconciliação EDA confirmada. Testes relacionados não reexecutados; referência não implica cobertura integral.

| ADR | Revisão individual |
|---|---|
| ADR-001 | Fluxo implementado; reconciliação agregada, não identidade de registros. |
| ADR-002 | Sessão gerenciada e local previstas; runtime distinto. |
| ADR-003 | Delta e replaceWhere presentes; atomicidade por tabela. |
| ADR-004 | Cinco competências; execução individual prevista. |
| ADR-005 | Reconciliação 16.186.386 = 16.185.591 + 795. |
| ADR-006 | Catálogo e tabelas; RBAC e segregação não auditados. |
| ADR-007 | replaceWhere e seleção por hash; teste ponta a ponta de versão corrigida não demonstrado; escritor único. |
| ADR-008 | Fato e views; denominadores alternativos documentados. |
| ADR-009 | Regras e métricas presentes; cobertura exaustiva não demonstrada. |
| ADR-010 | Sem particionamento explícito nos escritores examinados; teste indicado é funcional, não benchmark; desempenho ótimo não comprovado. |
| ADR-011 | Factory e reutilização de sessão; diferenças Windows/runtime. |
| ADR-012 | Workflow e XML histórico; CI do commit final pendente. |
| ADR-013 | Contrato aprovado no pacote FIN-002; integração remota não confirmada. |
| ADR-014 | sha2 sobre conteúdo; teste Bronze cobre tipos, não estabilidade do hash de registro; manifesto hash de arquivo não prova hash de linha. |
| ADR-015 | Competência de origem distinta do evento; substituição isolada não retestada. |
| ADR-016 | DECIMAL(18,2) com retorno ao DOUBLE original; não é arredondamento indiscriminado. |
| ADR-017 | TIMESTAMP_NTZ preservado; sem teste independente de horário de verão ou paridade de valores. |
| ADR-018 | Quarentena e elegibilidade; reconciliação agregada. |
| ADR-019 | Aliases e tipos compatíveis; histórico preservado. |
| ADR-020 | Fato desnormalizada; dimensões completas fora do escopo. |
| ADR-021 | Profiles recuperados; nulabilidade estrutural não mede nulos reais. |
| ADR-022 | R2 e staging; sem nova conexão nesta revisão. |
| ADR-023 | Factory centraliza cliente; interface completa e Stubber não demonstrados. |
| ADR-024 | Chave POSIX e SHA-256; testes de version_id não cobrem todos os casos de chave inválida. |
| ADR-025 | Carregamento externo presente; relatório de ambiente não prova permissões mínimas, rotação ou ausência de segredos no histórico. |
| ADR-026 | Bootstrap e pacote; instalação limpa final pendente. |
| ADR-028 | Normalização e conversão separadas; aceite FIN-002 com ressalvas. |
| ADR-029 | Agregados exportados e checksums conferidos; cobertura EDA parcial e snapshot não fixado. |
| ADR-030 | Views e agregados; checksums conferidos; snapshot não fixado. |

[Matriz CSV](evidence/architecture/adr-traceability.csv) e [registro JSON](evidence/architecture/adr-acceptance.json).

Pendências: CI final, FIN-006, integração dos pacotes, revisão de credenciais, testes de reprocessamento corrigido, benchmark e snapshot. Aceite arquitetural concluído; integração pendente.
