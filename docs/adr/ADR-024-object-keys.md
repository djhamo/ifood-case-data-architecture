# ADR-024 — Padronização de chaves de objetos

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Separadores de caminhos e versões de arquivos variam entre ambientes.

## Decisão

Gerar chaves POSIX landing/nyc_tlc/yellow_taxi/year=YYYY/month=MM/sha256=HASH/yellow_tripdata_YYYY-MM.parquet; validar competência e hash.

## Alternativas consideradas

- Caminhos absolutos.
- sobrescrever arquivo mensal.
- nomes aleatórios.

## Justificativa e consequências positivas

Preserva versões e facilita localização lógica.

## Limitações e consequências negativas

Seleção da versão ativa exige manifesto; chave por hash não garante imutabilidade por si só.

## Critérios de aceitação

Testar datas inválidas, hash inválido e chaves idênticas em ambos ambientes.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 007, 022, 023.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Implementado; execução reportada. Evidências históricas e aceite formal a consolidar.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Chave POSIX e SHA-256; testes de version_id não cobrem todos os casos de chave inválida.

Código: `src/storage/object_keys.py`

Testes relacionados (não reexecutados): `tests/unit/test_ingestion_manifest.py`

Evidência relacionada: `docs/validation/evidence/ingestion/ingestion_manifest.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
