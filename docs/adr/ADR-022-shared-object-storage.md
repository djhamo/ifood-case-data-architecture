# ADR-022 — Object Storage compartilhado compatível com S3

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Caminhos Windows e Unity Catalog duplicam a lógica de localização.

## Decisão

Adotar bucket privado ifood-data-lake, propondo Cloudflare R2 para Landing e evidências; manter Delta gerenciado e staging quando necessário.

## Alternativas consideradas

- AWS S3.
- MinIO.
- Unity Catalog Volume via SDK.

## Justificativa e consequências positivas

Identidade lógica única dos objetos e portabilidade de cliente.

## Limitações e consequências negativas

Conectividade externa Free Edition não homologada; URI S3 não garante leitura Spark. Volume via SDK é alternativa se acesso falhar.

## Critérios de aceitação

Validar acesso, escrita, leitura, SHA-256 e remoção temporária nos dois ambientes.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 005.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Implementado; execução reportada. Evidências históricas e aceite formal a consolidar.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. R2 e staging; sem nova conexão nesta revisão.

Código: `src/storage/storage_factory.py`, `src/ingestion/landing_ingestion.py`

Testes relacionados (não reexecutados): `tests/unit/test_bootstrap.py`

Evidência relacionada: `docs/validation/evidence/ingestion/landing/4ffb451c75104a94bda97ddaca2eda90.json`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
