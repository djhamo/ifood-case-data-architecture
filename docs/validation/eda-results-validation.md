# Evidência de validação da EDA

## Identificação

- Run ID (nome do diretório exportado): `8bf920016fd241218e0177c15ae8235c`.
- Geração UTC: `2026-12-03T15:07:35.360999+00:00`.
- Catálogo: `ifood_case`; contrato: 1.1.0.
- ZIP de origem: `eda_results_8bf920016fd241218e0177c15ae8235c_e4b05c1b.zip`; 194707 bytes.
- SHA-256: `635f9eed09baa4f619b76c3c89634751e122bb06d40dc6bf66ea1a90dacc5267`.

## Verificações

| Verificação | Resultado |
|---|---|
| CRC ZIP, 19 arquivos | Aprovado |
| 13 CSV, 5 PNG, 1 JSON | Aprovado |
| Estrutura PNG (Pillow verify) | Aprovado; sem inspeção visual |
| Bronze = Gold + Quarantine por mês | Aprovado |
| Gold = VALID + WARNING por mês | Aprovado |
| Totais de viagens, elegibilidade, valores e passageiros entre mensal, diário, horário, dia/hora e fornecedor | Aprovado, soma decimal exata |
| Distribuição de passageiros soma população analítica | Aprovado |
| Cobertura 151 dias | Evidenciada pelo CSV |
| Ruff local, notebook 15, tag gerada | Confirmados pelo usuário |
| Pytest, CI da EDA e publicação remota da tag | Não verificados |
| Comparação direta com views Gold | Pendente |

## Rastreabilidade

| Competência | Gold run ID | Batch ID |
|---|---|---|
| 2023-01-01 | `0367e70f7ee44c808578c76e11140bb4` | `9e00f4b89744324942a8c0b24ac3f2053a6a718d62a2de36884ac1a6cf828fb1` |
| 2023-02-01 | `8e3495fe986a4afe9bf1077c55d97f73` | `681ec90b75e2daa7d0a74ab8da60a80b5f510685d563b593a527a123683e4dca` |
| 2023-03-01 | `f20408bd2188458285eba6ed6056f236` | `6e73946312bc26824fba7f1e37fce0fce191b1d2ef958c46110b20c1d9dc7280` |
| 2023-04-01 | `0b726c5fb3284661a31363a9887eac34` | `0db3d2744b46c099d3b8aedef422acdcd4e840ac5482d620667407b6347ec9ed` |
| 2023-05-01 | `a832e085e53f41b2b6c5913dd3552b7d` | `1eb98f8ec356c0483986c2636be3c19eac0ccda3018a8aaa58f8562dc4831a16` |

## Reprodução
Executar notebook 15 com Gold homologada, sem reprocessamento concorrente. Exportar para `/Volumes/ifood_case/analytics/eda_results` se autorizado. Compactar no disco temporário local, copiar sequencialmente e verificar SHA-256. Conferir agregados e registrar divergências. Os arquivos originais estão em `analysis/results/eda/` e `analysis/figures/eda/`. O manifesto SHA-256 acompanha as evidências.

Este registro complementa, sem substituir, o procedimento existente `exploratory-data-analysis.md`. A validação documental não equivale à execução de testes Spark nem à homologação do CI.
