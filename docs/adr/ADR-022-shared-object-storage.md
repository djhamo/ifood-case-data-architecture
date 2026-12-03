# ADR-022 — Object Storage compartilhado compatível com S3

## Status

Implementado; execução reportada. Evidências históricas e aceite formal a consolidar.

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
