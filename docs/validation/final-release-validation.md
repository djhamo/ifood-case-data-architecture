# Validação do candidato 1.0.0

Verificações realizadas na geração do patch: CRC dos ZIPs de evidência, comparação byte a byte, manifestos SHA-256, leitura do XML local, soma financeira e passageiros de maio.

- eda: 19 arquivos idênticos aos originais.
- business: 7 arquivos idênticos aos originais.
- XML local: 87 testes, zero falhas, erros ou ignorados.
- Total financeiro: US$ 450.571.438,91; passageiros maio: 4.636.014; 24 linhas horárias.

Não foram executados Ruff, Pytest, CI ou consultas remotas nesta geração. O candidato precisa de validação após aplicação. [Checklist](../delivery/release-checklist.md).

## Aceite contratual

Aceite formal registrado em 03/12/2026. Alteração YAML limitada ao status; equivalência dos demais campos verificada por leitura YAML. Testes pós-aceite e CI ainda não executados nesta geração.

## Consolidação RC2

Snapshot main (3): XMLs históricos de 87, 86 e 86 testes, sem falhas, erros ou ignorados. O teste tests.integration.test_business_metrics::test_business_metrics está no snapshot, mas ausente dos dois XMLs recentes; causa local não confirmada. FIN-010 aberto. O pacote restaura o JSON R2 original, com 8/8 hashes no conjunto virtual após aplicação. Nenhum XML histórico foi alterado. CI e testes pós-patch pendentes.
