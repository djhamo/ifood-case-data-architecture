# ADR-023 — Storage Factory e abstração de armazenamento

## Status

Implementado; execução reportada. Evidências históricas e aceite formal a consolidar.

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
