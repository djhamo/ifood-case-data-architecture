# ADR-025 — Gerenciamento externo de credenciais

## Status

Implementado; execução reportada. Evidências históricas e aceite formal a consolidar.

## Contexto

Credenciais do bucket não podem integrar código ou evidências.

## Decisão

Usar cadeia de credenciais Boto3, variáveis externas ou secrets disponíveis no Databricks; .env local ignorado pelo Git; permissões restritas ao bucket.

## Alternativas consideradas

- Credenciais em YAML, notebooks ou repositório.
- bucket público.

## Justificativa e consequências positivas

Reduz exposição e permite rotação.

## Limitações e consequências negativas

Disponibilidade de secrets e permissões precisa ser confirmada; logs não devem expor tokens.

## Critérios de aceitação

Verificar ausência de segredos versionados e autenticação com permissões mínimas necessárias.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 022, 023.
