# Aplicação

Extraia na raiz da branch chore/project-consolidation com -Force após conferir git status.

Remova explicitamente os arquivos antigos com git rm:

```powershell
git rm -- "INTEGRACAO_EDA.md"
git rm -- "README_PROFILING.md"
git rm -- "docs/evidence/contracts/contract-validation-v1.1.0.json"
git rm -- "env.spark.example"
git rm -- "ms-python.python"
```

Revise git diff e execute Ruff e pytest. Não versione este guia temporário.
