# Validação do ambiente Databricks

Ambiente alvo: Databricks Free Edition, Spark gerenciado, Unity Catalog e Delta Lake. Notebook: `02_databricks_validation`. Catálogo: `ifood_case`; schemas: `landing`, `bronze`, `silver`, `gold`, `monitoring`.

| ID | Validação | Status |
|---|---|---|
| DBX-001 | Runtime | A confirmar |
| DBX-002 | Reutilização da sessão gerenciada | A confirmar |
| DBX-003 | Catálogo | A confirmar |
| DBX-004 | Criação de tabela Delta | Novo teste necessário |
| DBX-005 | Leitura | Pendente |
| DBX-006 | Integridade | Pendente |
| DBX-007 | Histórico | Pendente |
| DBX-008 | Limpeza dos recursos | Pendente |

## INC-005 — Modo de escrita não suportado

**Erro observado:** `[UNSUPPORTED_OPERATION] errorifexists is not supported.` durante a operação `saveAsTable`.

**Correção proposta:** gerar um nome de tabela com UUID, verificar sua existência, utilizar `overwrite`, validar os dados e remover a tabela de teste.

**Status:** novo teste pendente. A verificação de existência e a sobrescrita não são atômicas; a solução é restrita a recursos de teste isolados.

## Evidências

Capturas de tela em `evidence/databricks/`:

- `runtime.png`
- `unity-catalog.png`
- `delta-write.png`
- `delta-read.png`
- `delta-history.png`
- `cleanup.png`
