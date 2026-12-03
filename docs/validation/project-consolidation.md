# Consolidação do projeto

Base: ZIP da main enviado para auditoria. README, índices, setup e organização revisados. Nenhum pipeline ou evidência EDA alterado.

## Pendências externas

- Recuperar profiles completos local e Databricks, comparação e validação do contrato a partir do R2. O profile incompleto existente é histórico, não evidência de sucesso.
- Exportar manifesto e execuções Bronze/Silver/Gold, métricas de qualidade e relatórios CI. Não fabricar evidências ausentes.
- Confirmar aceite formal dos ADRs e contrato (mantido draft; revisão de conversões não equivale a aprovação integral).
- Executar Ruff, testes e notebooks de setup no ambiente autorizado. Business Analytics executada e documentada. Homologação técnica local confirmada pelo responsável; XML registra 87 testes aprovados, sem falhas, erros ou ignorados (03/12/2026, 60,678 s). CI remoto e associação ao commit final ainda a confirmar.

O script `scripts/export_evidence.py` exporta JSONs de monitoramento para diretório local e tabelas de monitoramento para CSV agregado/operacional no Databricks. Revise conteúdo antes de versionar. Não exporta registros individuais de viagens. Evidências de CI devem ser baixadas dos jobs reais do GitHub Actions.
