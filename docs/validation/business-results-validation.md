# Validação dos resultados — Business Analytics

Status: resultados exportados aprovados nas verificações abaixo; Homologação técnica local confirmada pelo responsável; XML registra 87 testes aprovados, sem falhas, erros ou ignorados (03/12/2026, 60,678 s). CI remoto e associação ao commit final ainda a confirmar.

Fontes: `business_1b5fdd062c3a436dabeddb81b7de0eeb.zip` e `eda_results_8bf920016fd241218e0177c15ae8235c_e4b05c1b.zip`. Ambos reabertos e CRC verificado. Evidências Business preservadas byte a byte.

| ID | Verificação | Resultado |
|---|---|---|
| VAL-BIZ-001 | CRC dos ZIPs | Aprovado |
| VAL-BIZ-002 | Sete arquivos Business | Aprovado |
| VAL-BIZ-003 | Cinco meses consecutivos | Aprovado |
| VAL-BIZ-004 | Soma e médias financeiras Decimal (tolerância 0,0000005 nas médias exportadas) | Aprovado |
| VAL-BIZ-005 | 24 horas únicas, maio, 31 dias | Aprovado |
| VAL-BIZ-006 | Viagens maio = 3.513.577 | Aprovado |
| VAL-BIZ-007 | Elegíveis = 3.411.840; passageiros = 4.636.014 | Aprovado |
| VAL-BIZ-008 | Médias por viagem nas 24 horas (tolerância relativa 1e-12) | Aprovado |
| VAL-BIZ-009 | Médias diárias nas 24 horas (tolerância relativa 1e-12) | Aprovado |
| VAL-BIZ-010 | Integridade estrutural dos PNGs | Aprovado |
| VAL-BIZ-011 | Metadados: Delta 12, contrato 1.1.0 | Presente |
| VAL-BIZ-012 | Totais, elegíveis e médias financeiras dos cinco meses iguais à EDA | Aprovado |

A EDA não registra versão Delta comparável; igualdade dos agregados não prova identidade de snapshot. Não houve consulta direta à Gold nem inspeção visual individual dos PNGs.

## Pendências
- Pytest local comprovado pelo XML; registrar Ruff e CI do candidato final. INC-018 não bloqueante para a suíte registrada; eliminação do aviso não comprovada.
- Executar SQL independente e comparar CSVs; confirmar cobertura temporal.
- CI, aceite dos ADRs, merge e tag. Não declarar homologação completa antes dessas evidências.

[Resultados](../../analysis/results/business/) · [Relatório](../../analysis/business/business-report.md)
