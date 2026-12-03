# ADR-025 — Gerenciamento externo de credenciais

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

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


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Implementado; execução reportada. Evidências históricas e aceite formal a consolidar.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Carregamento externo presente; relatório de ambiente não prova permissões mínimas, rotação ou ausência de segredos no histórico.

Código: `src/core/secrets.py`, `src/core/settings.py`

Testes relacionados (não reexecutados): `tests/unit/test_secrets.py`

Evidência relacionada: `docs/validation/evidence/databricks/validation-report.json`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
