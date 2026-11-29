# Validação da Spark Session Factory

Implementação concluída; aceitação pendente. Decisão arquitetural relacionada: ADR-011.

| ID | Critério de aceitação | Status |
|---|---|---|
| FAC-001 | Detecção do ambiente | Pendente |
| FAC-002 | Carregamento do YAML | Pendente |
| FAC-003 | Sobrescrita por variáveis de ambiente | Pendente |
| FAC-004 | Bibliotecas nativas do Windows | Pendente |
| FAC-005 | Dependências Delta | Pendente |
| FAC-006 | Workers Python | Pendente |
| FAC-007 | Reutilização da sessão | Pendente |
| FAC-008 | Tratamento de dependências ausentes | Pendente |
| FAC-009 | Reutilização da sessão gerenciada | Pendente |

O Windows utiliza JARs em cache; Linux/CI utiliza Maven; Databricks reutiliza a sessão Spark gerenciada. Dependências não armazenadas em cache podem exigir acesso à rede. Reinicie o processo local após encerrar o Spark.

## Comandos de validação

```powershell
python -m pytest tests/unit -v
python -m pytest tests/integration -v
```
