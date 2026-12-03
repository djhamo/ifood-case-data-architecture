# ADR-029 — Análise exploratória integrada

**Status:** proposta de registro retrospectivo; sujeita à aprovação e conferência da numeração no repositório atual.

## Contexto
A Gold homologada precisa suportar exploração reproduzível sem duplicação integral dos dados nem alterações nas regras de qualidade.

## Decisão
Utilizar PySpark para agregações, módulo reutilizável `src/analytics/exploratory.py`, notebook 15 para orquestração, Pandas e Matplotlib somente para resultados agregados. Separar competência de origem e evento; preservar elegibilidade e outliers. Exportar CSV, PNG e JSON para volume autorizado e versionar evidências agregadas selecionadas.

## Alternativas
Pandas sobre toda a Gold: maior pressão de memória. Consultas exclusivamente no notebook: menor reutilização e testabilidade. Nova camada física: duplicação sem necessidade demonstrada.

## Consequências
Rastreabilidade por lote e execução, consumo sem escrita nas tabelas, custo de múltiplas leituras e quantis aproximados. Não há snapshot transacional entre tabelas; evitar reprocessamentos concorrentes. A exportação de referência é documentada em [relatório](../../analysis/exploratory/eda-report.md).
