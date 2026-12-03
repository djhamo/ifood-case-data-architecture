# ADR-029 — Análise exploratória integrada

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto
A Gold homologada precisa suportar exploração reproduzível sem duplicação integral dos dados nem alterações nas regras de qualidade.

## Decisão
Utilizar PySpark para agregações, módulo reutilizável `src/analytics/exploratory.py`, notebook 15 para orquestração, Pandas e Matplotlib somente para resultados agregados. Separar competência de origem e evento; preservar elegibilidade e outliers. Exportar CSV, PNG e JSON para volume autorizado e versionar evidências agregadas selecionadas.

## Alternativas
Pandas sobre toda a Gold: maior pressão de memória. Consultas exclusivamente no notebook: menor reutilização e testabilidade. Nova camada física: duplicação sem necessidade demonstrada.

## Consequências
Rastreabilidade por lote e execução, consumo sem escrita nas tabelas, custo de múltiplas leituras e quantis aproximados. Não há snapshot transacional entre tabelas; evitar reprocessamentos concorrentes. A exportação de referência é documentada em [relatório](../../analysis/exploratory/eda-report.md).


## Revisão de rastreabilidade — 03/12/2026

Status anterior: proposta de registro retrospectivo; sujeita à aprovação e conferência da numeração no repositório atual.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Agregados exportados e checksums conferidos; cobertura EDA parcial e snapshot não fixado.

Código: `src/analytics/exploratory.py`

Testes relacionados (não reexecutados): `tests/integration/test_exploratory.py`

Evidência relacionada: `analysis/results/eda/SHA256SUMS.txt`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
