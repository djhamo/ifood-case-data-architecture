# ADR-024 — Padronização de chaves de objetos

## Status

Implementado; execução reportada. Evidências históricas e aceite formal a consolidar.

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
