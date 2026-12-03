# ADR-028 — Normalização controlada do schema

Status: Implementado; execução reportada. Evidências históricas e aceite formal a consolidar.

## Contexto
O relatório e63255c4269e4ebc8fdc7417fa3dbbc1 registrou equivalência estrutural dos cinco arquivos (16.186.386 registros) e variação Airport_fee/airport_fee e tipos numéricos.

## Decisão
Contrato 1.1.0 com aliases explícitos e tipos candidatos a conversão. Preservar Landing; normalizar nomes antes da consolidação Bronze. Não converter valores nesta etapa. Bloquear colisões, campos desconhecidos e tipos não autorizados. Reutilizar metadados brutos de profiles 1.0.0, registrando a versão original. Na Bronze, definir tipos comuns sem perda antes de unir competências; na Silver, validar limites, integralidade, finitude e arredondamento monetário antes de converter.

## Consequências
Não habilitar mergeSchema irrestrito. A aprovação estrutural não comprova qualidade dos valores. Manter contrato em draft até homologação.
