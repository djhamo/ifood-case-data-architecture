# Decisões e trade-offs

| Escolha | Justificativa | Limitação |
|---|---|---|
| Batch mensal | Fonte mensal e escopo histórico | Não atende streaming |
| R2 compartilhado | Storage comum aos ambientes | Staging e dependência de rede |
| Delta Lake | Histórico e substituição transacional por tabela | Sem transação multi-tabela |
| Medallion | Separar fidelidade, qualidade e consumo | Mais tabelas e manutenção |
| Contrato YAML | Schema e regras explícitos | Revisão de conversões exige aceite |
| Manifesto SHA-256 | Seleção e rastreabilidade de versões | Escritor único |
| Fato desnormalizada | Simplicidade de consumo | Dimensões conformadas não implementadas |
| Views Gold | Reuso das regras | Snapshot não fixado |
| PySpark | Processamento distribuído | Overhead local e dependências JVM |
| Exportação agregada | Auditoria sem coletar dados brutos | Não prova identidade de snapshot |

Alternativas não implementadas: streaming, DW dimensional completo, orquestrador externo e materialização de indicadores. Ver [ADRs](../adr/README.md).

## Aceite arquitetural

29 decisões aceitas em 03/12/2026. Ver [parecer individual](../validation/adr-acceptance.md). Limitações de concorrência, governança, benchmark e snapshot permanecem.
