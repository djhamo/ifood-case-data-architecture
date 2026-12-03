# ADR-028 — Normalização controlada do schema

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto
O relatório e63255c4269e4ebc8fdc7417fa3dbbc1 registrou equivalência estrutural dos cinco arquivos (16.186.386 registros) e variação Airport_fee/airport_fee e tipos numéricos.

## Decisão
Contrato 1.1.0 com aliases explícitos e tipos candidatos a conversão. Preservar Landing; normalizar nomes antes da consolidação Bronze. Não converter valores nesta etapa. Bloquear colisões, campos desconhecidos e tipos não autorizados. Reutilizar metadados brutos de profiles 1.0.0, registrando a versão original. Na Bronze, definir tipos comuns sem perda antes de unir competências; na Silver, validar limites, integralidade, finitude e arredondamento monetário antes de converter.

## Consequências
Não habilitar mergeSchema irrestrito. A aprovação estrutural não comprova qualidade dos valores. Manter contrato em draft até homologação.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Implementado; execução reportada. Evidências históricas e aceite formal a consolidar.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Normalização e conversão separadas; aceite FIN-002 com ressalvas.

Código: `src/quality/schema_normalizer.py`, `src/quality/type_converter.py`

Testes relacionados (não reexecutados): `tests/unit/test_schema_normalizer.py`, `tests/unit/test_silver_quality.py`

Evidência relacionada: `docs/validation/evidence/contracts/contract-acceptance-v1.1.0.csv`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
