# Homologação estrutural da origem

Execute o notebook 06 nos dois ambientes caso não existam relatórios completos.
Execute o 07 em um ambiente com acesso ao bucket. Por padrão seleciona o relatório
completo mais recente de cada ambiente pela data do objeto; para reprodução, informe
as duas chaves explicitamente. Versões diferentes não são conciliadas automaticamente.
O relatório é gravado em `monitoring/profiling-comparison/` antes do bloqueio por divergência.
Copie sua chave para `COMPARISON_KEY` no notebook 08 e execute-o.

## Critérios

- Cinco competências únicas, sem erros, totais consistentes e checksums válidos.
- Igualdade de chave, checksum, tamanho, contagem, row groups e schemas nos dois ambientes.
- Versão do contrato igual à dos relatórios.
- Campos ausentes ou inesperados bloqueiam a revisão; tipos diferentes exigem análise.
- Igualdade de schema Spark é conservadora: diferenças de runtime exigem revisão explícita.

O contrato permanece draft. A inspeção de metadados não valida valores, nulabilidade
real, precisão de conversões ou semântica temporal. Não altera tabelas ou dados de origem.
Registre as chaves dos relatórios e o resultado antes de avançar ao manifesto.

## Execução local

```powershell
python -m ruff check src tests --fix
python -m ruff format src tests
python -m ruff check src tests
python -m pytest tests/unit/test_profiling_comparison.py -v
```

Cinco testes sintéticos passaram no ambiente de geração. Ruff e execução remota pendentes.
