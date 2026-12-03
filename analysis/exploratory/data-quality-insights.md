# Qualidade e reconciliação

## Reconciliação por competência de origem

| _source_month | bronze_records | gold_records | valid_records | warning_records | rejected_records | difference |
| --- | --- | --- | --- | --- | --- | --- |
| 2023-01-01 | 3066766 | 3066763 | 2884463 | 182300 | 3 | 0 |
| 2023-02-01 | 2913955 | 2913679 | 2732866 | 180813 | 276 | 0 |
| 2023-03-01 | 3403766 | 3403409 | 3190894 | 212515 | 357 | 0 |
| 2023-04-01 | 3288250 | 3288159 | 3078018 | 210141 | 91 | 0 |
| 2023-05-01 | 3513649 | 3513581 | 3281997 | 231584 | 68 | 0 |

Total: 15.168.238 VALID, 1.017.353 WARNING, 795 REJECTED. Sobre Bronze: 93.7098%, 6.2852% e 0.0049%, respectivamente. Fevereiro e março concentram 633/795 rejeições (79,62%). Diferença zero comprova reconciliação de contagens, não identidade individual de registros.

## Flags na Gold completa

| rule_id | count |
| --- | --- |
| DQ-006 | 427918 |
| DQ-008 | 273478 |
| DQ-010 | 141407 |
| DQ-012 | 222613 |
| DQ-013 | 437 |
| DQ-015 | 3237 |
| DQ-016 | 5386 |

DQ-006 passageiros nulos; DQ-008 zero passageiros; DQ-010 valor negativo; DQ-012 distância zero; DQ-013 competência divergente; DQ-015 VendorID fora do domínio atual; DQ-016 duração zero. Flags podem coexistir. Não somar como registros únicos.

## Anomalias no período analítico

| trips | negative_amounts | zero_passengers | negative_distances | zero_duration | source_event_mismatch |
| --- | --- | --- | --- | --- | --- |
| 16185487 | 141407 | 273478 | 0 | 5385 | 333 |

A diferença de 104 registros entre Gold e população analítica explica a diferença de escopo: 437 divergências de competência na Gold e 333 no período; 5.386 flags de duração zero na Gold e 5.385 ocorrências no período. Não há evidência de distância negativa no recorte. Passageiros inelegíveis: 427.918 (2,64%).

## Recomendações futuras

Investigar distâncias e durações extremas; validar domínio VendorID 6 na documentação histórica; avaliar regras de domínio para passageiros; investigar negativos monetários sem presumir estorno. Nenhuma alteração de contrato ou reprocessamento é proposta como requisito para este checkpoint.
