# Reprodutibilidade das dependências

Python 3.11 local, Java 17, Spark 3.5.3, Delta 3.2.1. Databricks gerenciado possui runtime próprio. Não instalar PySpark local sobre a sessão gerenciada.

Na venv homologada:

```powershell
python -m pip show boto3 databricks-sdk
python -m pip check
python -m pip freeze > data/dependencies-local.txt
```

Criar `data/` antes do comando se necessário. Revisar arquivo por URLs privadas e caminhos locais. Fixar `boto3==<versão real>` em requirements.txt e `databricks-sdk==<versão real>` em requirements-dev.txt, respeitando as restrições do pyproject. Reinstalar em venv limpa e executar testes/CI. Não escolher versões sem evidência. Registrar versões do runtime Databricks separadamente. Verificar origem dos binários Hadoop Windows e vulnerabilidades das dependências com ferramenta autorizada; não há auditoria completa registrada.

## Atualização RC2 — 03/12/2026

Fixados boto3==1.44.13 e databricks-sdk==0.171.0 nos arquivos de instalação; boto3 também no pyproject. Evidências históricas presentes, incluindo pip check e XML de 86 testes. O freeze não é lockfile: contém instalação editável e databricks-connect não declarado. Revisar antes de publicar. Instalação limpa com os pins e CI ainda pendentes; não houve nova execução nesta geração.
