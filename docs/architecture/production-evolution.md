# Evolução para produção (proposta)

Prioridade 1: identidade de serviço, IAM mínimo, secret rotation, storage gerenciado, ambientes DEV/HML/PRD e auditoria de acesso. Prioridade 2: orquestração com retries, locks por competência, checkpoints, recuperação de falhas parciais e alertas de SLA. Prioridade 3: fixar snapshots Delta para consumo, reconciliação automatizada, testes de contratos e observabilidade central. Prioridade 4: otimização de arquivos, custo e desempenho com métricas reais; dimensões conformadas quando novos casos de uso justificarem.

Critérios sugeridos: nenhuma divergência de reconciliação, rastreabilidade de cada versão, alertas para falhas, controle de acesso testado e recuperação exercitada. Metas de latência, RPO/RTO e custos precisam de requisitos do negócio; não foram medidas neste case.
