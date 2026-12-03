# Integração do pacote

Aplicar na branch feat/business-analytics após revisar git status. Extrair em pasta temporária e comparar os quatro índices/README e os dois documentos Business existentes antes de substituir; foram baseados nos pacotes anteriores, não na main atual. Preservar alterações locais. Não modificar pipelines, SQL ou notebook 16. SHA256SUMS usa caminhos relativos à raiz do repositório; verificar com Python ou sha256sum -c analysis/results/business/SHA256SUMS.txt (Git Bash). Revisar ADR-030 disponível. Não versionar este guia temporário se desnecessário.

Executar Ruff e Pytest, comparar SQL, confirmar CI e INC-018. Commit sugerido: `docs: consolidar resultados e evidências da Business Analytics`. Tag v0.7.0-business-analytics somente após homologação e merge; não mover tags existentes.
