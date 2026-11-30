# Bronze Ingestion

Executar no Databricks com escritor único. Selecionar cinco versões no Manifest e confirmar a execução no notebook 10. O staging verifica SHA-256; o schema e a contagem são comparados com o Manifest. A origem R2 permanece imutável.

RatecodeID e passenger_count usam STRING intermediária: representação textual do BIGINT ou DOUBLE, sem conversão entre os dois. A Silver deverá interpretar conforme o schema de origem no Manifest (join por _batch_id), validar integralidade, faixa e valores não finitos. Não representa os bytes físicos do Parquet. Valores monetários permanecem DOUBLE. O hash de registro não é chave única e não remove duplicatas.

A escrita usa replaceWhere por competência de origem. Não existe atomicidade entre a tabela Bronze e o Manifest. Se ocorrer falha após a escrita, uma nova tentativa substitui a mesma competência. Se uma execução ficar RUNNING, verificar que não existe escritor ativo, inspecionar Bronze e histórico Delta e só então marcar FAILED manualmente para repetir. Não publicar Silver antes de reconciliar todas as competências. A seleção não equivale à publicação.

Validar cinco competências, total de 16186386 registros, status SUCCEEDED e contagem por competência igual ao Manifest. Reexecutar e verificar SKIPPED. Testar falha e reprocessamento em ambiente isolado. Não executar escritores concorrentes.
