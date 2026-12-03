# ADR-023 — Storage Factory e abstração de armazenamento

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Notebooks não devem conhecer detalhes do provedor ou caminhos físicos.

## Decisão

Centralizar cliente Boto3, endpoint, região, timeouts e retries; evoluir para interface de operações e staging encapsulado.

## Alternativas consideradas

- Boto3 configurado em cada notebook.
- acesso direto S3A obrigatório.

## Justificativa e consequências positivas

Reduz duplicação e facilita troca de provedor.

## Limitações e consequências negativas

Cliente inicial ainda não integra todo storage.yaml; staging Spark precisa de homologação.

## Critérios de aceitação

Testar inicialização, operações com Stubber e conectividade real separadamente.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 022.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Implementado; execução reportada. Evidências históricas e aceite formal a consolidar.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Factory centraliza cliente; interface completa e Stubber não demonstrados.

Código: `src/storage/storage_factory.py`

Testes relacionados (não reexecutados): `tests/unit/test_bootstrap.py`

Evidência relacionada: `docs/validation/evidence/ingestion/landing/53d07d0d25c742dc94d75d6ac43c44bc.json`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
