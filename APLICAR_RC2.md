# Aplicação segura do RC2

Extraia fora do repositório ou em data/rc2. Não copie indiscriminadamente. PATCH-MANIFEST.json contém hashes da base e destino. Compare cada arquivo existente; se divergir da base e do destino, faça merge manual. Para o JSON R2 divergente, guarde uma cópia fora do Git antes de restaurar o original. Não altere SHA256SUMS-R2.txt. Os XMLs históricos não fazem parte do patch.

Após integrar, remova APLICAR_CONSOLIDACAO.md e INTEGRACAO_BUSINESS.md somente se já aplicados. Não versione este guia nem PATCH-MANIFEST.json. Confira git diff --check e git status.

No Git Bash: `sha256sum -c docs/validation/evidence/SHA256SUMS-R2.txt`.

No PowerShell, na raiz, com ambiente limpo: `python -m pip install -r requirements-dev.txt`; `python -m pip check`; `python -m ruff check src tests scripts`; `python -m ruff format --check src tests scripts`; `python -m pytest tests --collect-only -q`; `python -m pytest tests -v --junitxml=docs/validation/evidence/ci/rc2-pytest.xml` (use nome único se já existir). Verifique cada exit code. FIN-010: confira Test-Path tests/integration/test_business_metrics.py e git branch --show-current; o arquivo existe na base, não foi modificado pelo patch. Não declare 87 testes sem nova coleta e execução.

Commit sugerido: chore: consolidar correções finais da release v1.0.0. CI remoto e revisão de credenciais pendentes. Não criar tag antes do aceite final.
